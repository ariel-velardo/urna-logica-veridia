"""Prepara uma demonstração identificada, somente por ações legítimas da sessão.

Não modifica a partida do usuário. Caminhos vêm dos solvers existentes e
classificações são calculadas consultando a AVL, como na demo de terminal.
"""
from __future__ import annotations

from veridia.fases.base import ResultadoAcao
from veridia.fases.fase1_arquivo import CRITERIO_OBJETIVO
from veridia.jogo.sessao import SessaoJogo


def preparar_demonstracao() -> SessaoJogo:
    sessao = SessaoJogo(inspecao=True)

    def agir(numero: int, acao: str, *args) -> ResultadoAcao:
        entrada = sessao.ir_para_fase(numero)
        if not entrada.sucesso:
            raise RuntimeError(entrada.mensagem)
        resultado = sessao.executar(acao, *args)
        if not resultado.sucesso:
            raise RuntimeError(f"Demonstração interrompida: {resultado.mensagem}")
        return resultado

    agir(1, "selecionar_algoritmo", "merge_sort")
    agir(1, "selecionar_criterio", CRITERIO_OBJETIVO)
    agir(1, "executar_ordenacao")
    plano_triagem = agir(2, "sugerir_solucao", "BFS")
    for acao in plano_triagem.dados["acoes"]:
        agir(2, acao)
    plano_mapa = agir(3, "solicitar_solucao", "BFS")
    for destino in plano_mapa.dados["caminho"]:
        agir(3, "mover", destino)

    cofre = sessao.fases[4]
    while cofre.candidato_atual() is not None:
        candidato = cofre.candidato_atual()
        resposta = "repetido" if cofre.avl.contem(candidato.estado.chave()) else "novo"
        agir(4, "classificar", resposta)

    # A sessão concede os selos pelos objetivos; a auditoria fica para o avaliador.
    sessao.ir_para_fase(5)
    return sessao
