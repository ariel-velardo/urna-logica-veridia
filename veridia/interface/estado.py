"""Sessões em memória: partida normal e laboratórios separados por navegador."""
from __future__ import annotations

import os
import time
from dataclasses import dataclass, field
from typing import Any, Callable

from veridia.fases.base import ResultadoAcao
from veridia.jogo.inspecao import preparar_demonstracao
from veridia.jogo.sessao import CONSULTAS, SessaoJogo

ACOES_CUSTOSAS = frozenset({
    "sugerir_solucao", "solicitar_solucao", "executar_auditoria",
    "comparar_algoritmos", "executar_ordenacao",
})


class LimiteExecucao(RuntimeError):
    """Limite operacional atingido, sem alterar a partida."""


class GerenciadorSessoes:
    """Uma partida normal por navegador, com até dois laboratórios isolados."""

    def __init__(self, *, max_sessoes: int = 100, expirar_apos: float = 7200,
                 intervalo_busca: float | None = None, limite_acoes: int = 2000,
                 relogio: Callable[[], float] = time.monotonic) -> None:
        if max_sessoes < 1 or expirar_apos <= 0 or limite_acoes < 1:
            raise ValueError("Limites de sessões, tempo e ações devem ser positivos.")
        self.max_sessoes, self.expirar_apos = max_sessoes, expirar_apos
        self.limite_acoes, self.relogio = limite_acoes, relogio
        producao = os.environ.get("VERIDIA_ENV", "").strip().lower() == "production"
        self.intervalo_busca = (1.0 if producao else 0.0) if intervalo_busca is None else intervalo_busca
        if self.intervalo_busca < 0:
            raise ValueError("Intervalo de busca não pode ser negativo.")
        self._sessoes: dict[str, SessaoJogo] = {}
        self._inspecoes: dict[str, SessaoJogo] = {}
        self._demonstracoes: dict[str, SessaoJogo] = {}
        self._modos: dict[str, str] = {}
        self._memorias: dict[str, dict[str, dict[str, Any]]] = {}
        self._atividade: dict[str, float] = {}
        self._conexoes: dict[str, int] = {}
        self._revisoes: dict[str, int] = {}
        self._sequencia = 0
        self._ultima_busca: dict[str, float] = {}
        self._buscas_em_curso: set[str] = set()

    def _mudar_modo(self, identificador: str, modo: str) -> None:
        self._sequencia += 1
        self._revisoes[identificador] = self._sequencia
        self._modos[identificador] = modo

    def obter(self, identificador: str) -> SessaoJogo:
        """Obtém a partida normal; nunca devolve um laboratório por engano."""
        if not identificador:
            raise ValueError("identificador de sessão vazio")
        self.limpar_inativas()
        if identificador not in self._sessoes:
            if len(self) >= self.max_sessoes:
                raise LimiteExecucao("Limite de sessões atingido. Tente novamente mais tarde.")
            self._sessoes[identificador] = SessaoJogo()
            self._memorias[identificador] = {"normal": {}}
            self._mudar_modo(identificador, "normal")
        self._atividade[identificador] = self.relogio()
        return self._sessoes[identificador]

    def obter_ativa(self, identificador: str) -> SessaoJogo:
        normal = self.obter(identificador)
        modo = self.modo(identificador)
        if modo == "inspecao":
            return self._inspecoes[identificador]
        if modo == "demonstracao":
            return self._demonstracoes[identificador]
        return normal

    def modo(self, identificador: str) -> str:
        return self._modos.get(identificador, "normal")

    def revisao(self, identificador: str) -> int:
        return self._revisoes.get(identificador, -1)

    def memoria_ativa(self, identificador: str) -> dict[str, Any]:
        self.obter(identificador)
        return self._memorias[identificador].setdefault(self.modo(identificador), {})

    def entrar_inspecao(self, identificador: str, codigo: str) -> ResultadoAcao:
        if codigo != "000":
            return ResultadoAcao.falha("Código acadêmico incorreto.")
        self.obter(identificador)
        self._inspecoes[identificador] = SessaoJogo(inspecao=True)
        self._memorias[identificador]["inspecao"] = {}
        self._mudar_modo(identificador, "inspecao")
        return ResultadoAcao.ok("Inspeção docente iniciada, sem selos concedidos.")

    def inspecionar_do_zero(self, identificador: str) -> ResultadoAcao:
        if self.modo(identificador) == "normal":
            return ResultadoAcao.falha("Entre primeiro na inspeção docente.")
        return self.entrar_inspecao(identificador, "000")

    def demonstrar(self, identificador: str) -> ResultadoAcao:
        if self.modo(identificador) == "normal":
            return ResultadoAcao.falha("Entre primeiro na inspeção docente.")
        sessao = self.executar_busca(identificador, preparar_demonstracao)
        self._demonstracoes[identificador] = sessao
        self._memorias[identificador]["demonstracao"] = {}
        self._mudar_modo(identificador, "demonstracao")
        return ResultadoAcao.ok("Cenário demonstrativo preparado por ações reais do motor.")

    def sair_inspecao(self, identificador: str) -> ResultadoAcao:
        if self.modo(identificador) == "normal":
            return ResultadoAcao.falha("A partida normal já está ativa.")
        self._inspecoes.pop(identificador, None)
        self._demonstracoes.pop(identificador, None)
        for modo in ("inspecao", "demonstracao"):
            self._memorias[identificador].pop(modo, None)
        self._mudar_modo(identificador, "normal")
        return ResultadoAcao.ok("Partida normal restaurada; progresso preservado.")

    def conectar(self, identificador: str) -> None:
        self.obter(identificador)
        self._conexoes[identificador] = self._conexoes.get(identificador, 0) + 1

    def desconectar(self, identificador: str) -> None:
        if self.existe(identificador):
            self._conexoes[identificador] = max(0, self._conexoes.get(identificador, 0) - 1)
            self._atividade[identificador] = self.relogio()

    def limpar_inativas(self) -> None:
        agora = self.relogio()
        for identificador, ultima in list(self._atividade.items()):
            if (not self._conexoes.get(identificador, 0)
                    and identificador not in self._buscas_em_curso
                    and agora - ultima >= self.expirar_apos):
                self.descartar(identificador)

    def executar_busca(self, identificador: str, operacao: Callable[[], Any]) -> Any:
        """Trava no servidor e intervalo comum a todos os modos do navegador."""
        self.obter(identificador)
        if self._buscas_em_curso:
            raise LimiteExecucao("Uma busca já está em andamento. Aguarde.")
        ultima = self._ultima_busca.get(identificador)
        if ultima is not None and self.relogio() - ultima < self.intervalo_busca:
            raise LimiteExecucao("Aguarde um segundo antes de executar outra busca.")
        self._buscas_em_curso.add(identificador)
        try:
            return operacao()
        finally:
            self._ultima_busca[identificador] = self.relogio()
            self._buscas_em_curso.discard(identificador)

    def existe(self, identificador: str) -> bool:
        return identificador in self._sessoes

    def descartar(self, identificador: str) -> bool:
        existia = self.existe(identificador)
        for registro in (self._sessoes, self._inspecoes, self._demonstracoes,
                         self._modos, self._memorias, self._atividade,
                         self._conexoes, self._revisoes, self._ultima_busca):
            registro.pop(identificador, None)
        return existia

    def __len__(self) -> int:
        return len(self._sessoes)


GERENCIADOR = GerenciadorSessoes()


@dataclass
class ContextoTela:
    """Contexto de uma aba, invalidado se outra aba trocar o laboratório."""
    identificador: str
    gerenciador: GerenciadorSessoes = field(default_factory=lambda: GERENCIADOR)
    atualizar_selos: Callable[[], None] = lambda: None
    ao_mudar_modo: Callable[[str], None] = lambda destino: None
    ao_clicar_local: Callable[[str], None] | None = None
    _revisao: int = field(init=False, default=-1)
    _memoria: dict[str, Any] = field(init=False, default_factory=dict)

    def __post_init__(self) -> None:
        self.sincronizar()

    def sincronizar(self) -> None:
        self.gerenciador.obter(self.identificador)
        self._revisao = self.gerenciador.revisao(self.identificador)
        self._memoria = self.gerenciador.memoria_ativa(self.identificador)
        self.ao_clicar_local = None

    @property
    def modo(self) -> str:
        return self.gerenciador.modo(self.identificador)

    @property
    def sessao(self) -> SessaoJogo:
        return self.gerenciador.obter_ativa(self.identificador)

    @property
    def memoria(self) -> dict[str, Any]:
        # Callback de aba antiga não escreve na memória da partida preservada.
        return self._memoria if self.atual() else {}

    def atual(self) -> bool:
        self.gerenciador.limpar_inativas()
        return self._revisao == self.gerenciador.revisao(self.identificador)

    def _recusado(self) -> ResultadoAcao:
        return ResultadoAcao.falha("Modo alterado ou sessão expirada. Reabra a missão.")

    def _trocar(self, operacao: Callable[[], ResultadoAcao]) -> ResultadoAcao:
        if not self.atual():
            return self._recusado()
        try:
            resultado = operacao()
        except LimiteExecucao as erro:
            return ResultadoAcao.falha(str(erro))
        if resultado.sucesso:
            self.sincronizar()
        return resultado

    def entrar_inspecao(self, codigo: str) -> ResultadoAcao:
        return self._trocar(lambda: self.gerenciador.entrar_inspecao(self.identificador, codigo))

    def voltar_normal(self) -> ResultadoAcao:
        return self._trocar(lambda: self.gerenciador.sair_inspecao(self.identificador))

    def inspecionar_do_zero(self) -> ResultadoAcao:
        return self._trocar(lambda: self.gerenciador.inspecionar_do_zero(self.identificador))

    def demonstrar(self) -> ResultadoAcao:
        return self._trocar(lambda: self.gerenciador.demonstrar(self.identificador))

    def _limite_historico(self) -> bool:
        return len(self.sessao.historico) >= self.gerenciador.limite_acoes

    def agir(self, numero_fase: int, acao: str, *args: Any, **kwargs: Any) -> ResultadoAcao:
        if not self.atual():
            return self._recusado()
        if acao not in CONSULTAS and self._limite_historico():
            return ResultadoAcao.falha("Limite de ações atingido. Encerre a sessão ou abra nova inspeção.")

        def executar() -> ResultadoAcao:
            sessao = self.sessao
            if sessao.fase_atual != numero_fase:
                entrada = sessao.ir_para_fase(numero_fase)
                if not entrada.sucesso:
                    return entrada
            return sessao.executar(acao, *args, **kwargs)

        try:
            resultado = (self.gerenciador.executar_busca(self.identificador, executar)
                         if acao in ACOES_CUSTOSAS else executar())
        except LimiteExecucao as erro:
            return ResultadoAcao.falha(str(erro))
        self.atualizar_selos()
        return resultado

    def reiniciar_fase(self, numero: int) -> ResultadoAcao:
        if not self.atual():
            return self._recusado()
        if self._limite_historico():
            return ResultadoAcao.falha("Limite de ações atingido. Abra nova inspeção ou encerre a sessão.")
        resultado = self.sessao.reiniciar_fase(numero)
        self.memoria.pop(f"fase{numero}_ultimo", None)
        self.atualizar_selos()
        return resultado

    def buscar(self, operacao: Callable[[], Any]) -> ResultadoAcao:
        if not self.atual():
            return self._recusado()
        try:
            valor = self.gerenciador.executar_busca(self.identificador, operacao)
        except LimiteExecucao as erro:
            return ResultadoAcao.falha(str(erro))
        return ResultadoAcao.ok("Busca executada.", valor=valor)

    def encerrar(self) -> ResultadoAcao:
        if not self.atual():
            return self._recusado()
        if self.modo != "normal":
            return self.voltar_normal()
        self.gerenciador.descartar(self.identificador)
        self.ao_clicar_local = None
        return ResultadoAcao.ok("Partida encerrada.")
