"""Aceitação da interface docente com usuário simulado do NiceGUI."""
import httpx2
import pytest
from nicegui import core
from nicegui.testing.user import User
from nicegui.testing.user_simulation import user_simulation
from veridia.interface import app as aplicacao
from veridia.interface.estado import GerenciadorSessoes

pytestmark = pytest.mark.asyncio


@pytest.fixture
def gerenciador(monkeypatch):
    g = GerenciadorSessoes(intervalo_busca=0)
    monkeypatch.setattr(aplicacao, "GERENCIADOR", g)
    return g


def selecionar(user, marca, valor):
    next(iter(user.find(marker=marca).elements)).set_value(valor)


async def entrar(user):
    user.find(marker="inspecao-docente").click()
    await user.should_see(marker="codigo-docente")
    selecionar(user, "codigo-docente", "000")
    user.find(marker="entrar-inspecao").click()
    await user.should_see(marker="modo-docente")


async def test_codigo_incorreto_correto_e_cinco_missoes(gerenciador):
    async with user_simulation(root=aplicacao.raiz) as user:
        await user.open("/")
        user.find(marker="inspecao-docente").click()
        await user.should_see(marker="codigo-docente")
        selecionar(user, "codigo-docente", "123")
        user.find(marker="entrar-inspecao").click()
        await user.should_see("Código acadêmico incorreto.")
        assert not next(iter(gerenciador._sessoes.values())).selos
        selecionar(user, "codigo-docente", "000")
        user.find(marker="entrar-inspecao").click()
        await user.should_see(marker="modo-docente")
        for numero in range(1, 6):
            await user.should_see(marker=f"entrar-fase-{numero}")
        for numero in range(1, 6):
            await user.open(f"/fase/{numero}")
            await user.should_see(f"Fase {numero}:")
            await user.should_not_see(marker="fase-bloqueada")
        identificador = next(iter(gerenciador._sessoes))
        assert not gerenciador.obter_ativa(identificador).selos


async def test_auditoria_zero_demo_e_retorno_preservam_normal(gerenciador):
    async with user_simulation(root=aplicacao.raiz) as user:
        await user.open("/")
        normal = next(iter(gerenciador._sessoes.values()))
        normal.executar("selecionar_algoritmo", "quick_sort")
        antes, historico = normal.resumo(), normal.historico.para_lista()
        await entrar(user)
        await user.open("/fase/5")
        user.find(marker="executar-auditoria").click()
        await user.should_see("Auditoria inconsistente")
        user.find(marker="docente-demonstrar").click()
        await user.should_see("Cenário demonstrativo", retries=10)
        await user.should_see(marker="executar-auditoria")
        user.find(marker="executar-auditoria").click()
        await user.should_see("Auditoria consistente")
        await user.open("/resultados")
        await user.should_see("Resultados da demonstração")
        user.find(marker="voltar-normal").click()
        await user.should_see("Fases da investigação")
        await user.should_not_see(marker="modo-docente")
        assert normal.resumo() == antes and normal.historico.para_lista() == historico


async def test_reinicio_isolado_e_saida_nao_descartam_normal(gerenciador):
    async with user_simulation(root=aplicacao.raiz) as user:
        await user.open("/")
        normal = next(iter(gerenciador._sessoes.values()))
        await entrar(user)
        await user.open("/fase/3")
        user.find(marker="mover-ESCOLA").click()
        await user.should_see("Você está em Escola")
        identificador = next(iter(gerenciador._sessoes))
        fase = gerenciador.obter_ativa(identificador).fases[3]
        assert fase.estado.posicao == "ESCOLA"
        user.find(marker="reiniciar-fase").click()
        await user.should_see("Fase 3 reiniciada")
        assert fase.estado.posicao == fase.mapa.inicio
        await user.open("/sair")
        await user.should_see(marker="sair-inspecao")
        await user.should_not_see(marker="encerrar-partida")
        user.find(marker="sair-inspecao").click()
        await user.should_see("Fases da investigação")
        assert gerenciador.obter(identificador) is normal and not normal.selos


async def test_inspecao_de_um_navegador_nao_libera_outro(gerenciador):
    async with user_simulation(root=aplicacao.raiz) as primeiro:
        await primeiro.open("/")
        await entrar(primeiro)
        segundo = User(httpx2.AsyncClient(transport=httpx2.ASGITransport(core.app), base_url="http://test"))
        await segundo.open("/fase/5")
        await segundo.should_see("Fase 5 bloqueada")
        await primeiro.open("/fase/5")
        await primeiro.should_see(marker="executar-auditoria")
        assert len(gerenciador) == 2


async def test_health_check_nao_cria_sessoes(gerenciador):
    async with user_simulation(root=aplicacao.raiz):
        # O simulador limpa rotas customizadas; usa o mesmo bootstrap do main.
        aplicacao.registrar_endpoints()
        async with httpx2.AsyncClient(transport=httpx2.ASGITransport(core.app), base_url="http://test") as cliente:
            for _ in range(3):
                resposta = await cliente.get("/health")
                assert resposta.status_code == 200 and resposta.json() == {"status": "ok"}
        assert len(gerenciador) == 0


async def test_limite_de_usuarios_tem_mensagem_e_nao_substitui_partida(gerenciador):
    gerenciador.max_sessoes = 1
    existente = gerenciador.obter("existente")
    async with user_simulation(root=aplicacao.raiz) as user:
        await user.open("/")
        await user.should_see("Limite de sessões atingido")
        assert gerenciador.obter("existente") is existente and len(gerenciador) == 1
