"""Isolamento, retorno ao jogo normal e limites de recursos."""
import pytest
from veridia.interface.estado import ContextoTela, GerenciadorSessoes


def test_codigo_incorreto_nao_cria_inspecao():
    g = GerenciadorSessoes()
    normal = g.obter("a")
    assert not g.entrar_inspecao("a", "123").sucesso
    assert g.modo("a") == "normal" and g.obter_ativa("a") is normal
    assert not normal.selos


def test_codigo_correto_retorno_e_memorias_independentes():
    g = GerenciadorSessoes()
    ctx = ContextoTela("a", gerenciador=g)
    normal = ctx.sessao
    ctx.agir(1, "selecionar_algoritmo", "merge_sort")
    ctx.memoria["mensagem"] = "normal"
    antes = normal.resumo()
    historico = normal.historico.para_lista()
    assert ctx.entrar_inspecao("000").sucesso
    laboratorio = ctx.sessao
    assert laboratorio is not normal and ctx.modo == "inspecao"
    assert ctx.memoria == {} and not laboratorio.selos
    ctx.memoria["mensagem"] = "laboratorio"
    assert ctx.agir(3, "mover", "ESCOLA").sucesso
    assert ctx.reiniciar_fase(3).sucesso
    assert ctx.voltar_normal().sucesso
    assert ctx.sessao is normal and ctx.memoria["mensagem"] == "normal"
    assert normal.resumo() == antes and normal.historico.para_lista() == historico


def test_duas_sessoes_e_contexto_antigo_nao_alteram_partida():
    g = GerenciadorSessoes()
    antigo = ContextoTela("a", gerenciador=g)
    outra_aba = ContextoTela("a", gerenciador=g)
    outro_usuario = ContextoTela("b", gerenciador=g)
    normal = antigo.sessao
    assert outra_aba.entrar_inspecao("000").sucesso
    assert not antigo.agir(1, "selecionar_algoritmo", "quick_sort").sucesso
    assert not antigo.reiniciar_fase(1).sucesso
    assert normal.fases[1].algoritmo is None and not normal.historico.para_lista()
    assert outro_usuario.modo == "normal" and not outro_usuario.sessao.fase_liberada(5)
    assert ContextoTela("a", gerenciador=g).modo == "inspecao"


def test_demo_e_zero_sao_distintos_da_partida_e_da_inspecao_anterior():
    g = GerenciadorSessoes(intervalo_busca=0)
    ctx = ContextoTela("a", gerenciador=g)
    normal = ctx.sessao
    assert not ctx.demonstrar().sucesso
    ctx.entrar_inspecao("000")
    laboratorio = ctx.sessao
    assert ctx.demonstrar().sucesso
    assert ctx.modo == "demonstracao" and ctx.sessao is not laboratorio
    assert ctx.sessao.selos == {1, 2, 3, 4} and not normal.selos
    assert ctx.agir(5, "executar_auditoria").sucesso
    assert ctx.inspecionar_do_zero().sucesso
    assert ctx.modo == "inspecao" and not ctx.sessao.selos
    assert not ctx.agir(5, "executar_auditoria").sucesso
    assert ctx.voltar_normal().sucesso and ctx.sessao is normal


def test_limite_de_sessoes_preserva_ativas_e_expira_so_inativas():
    from veridia.interface.estado import LimiteExecucao
    tempo = [0.0]
    g = GerenciadorSessoes(max_sessoes=2, expirar_apos=10, relogio=lambda: tempo[0])
    ativo = g.obter("ativo")
    g.conectar("ativo")
    g.obter("inativo")
    with pytest.raises(LimiteExecucao):
        g.obter("terceiro")
    tempo[0] = 11
    g.obter("terceiro")
    assert g.obter("ativo") is ativo and not g.existe("inativo")
    assert len(g) == 2
    g.desconectar("ativo")
    tempo[0] = 22
    g.limpar_inativas()
    assert len(g) == 0


def test_intervalo_e_trava_no_servidor_nao_reexecutam_solver():
    from veridia.interface.estado import LimiteExecucao
    tempo = [0.0]
    g = GerenciadorSessoes(intervalo_busca=1, relogio=lambda: tempo[0])
    chamadas = []
    assert g.executar_busca("a", lambda: chamadas.append("primeira")) is None
    with pytest.raises(LimiteExecucao):
        g.executar_busca("a", lambda: chamadas.append("repetida"))
    assert chamadas == ["primeira"]
    tempo[0] = 1
    def operacao():
        with pytest.raises(LimiteExecucao):
            g.executar_busca("a", lambda: chamadas.append("aninhada"))
        return 42
    assert g.executar_busca("a", operacao) == 42
    assert chamadas == ["primeira"]


def test_falha_da_operacao_libera_trava_sem_apagar_cooldown():
    from veridia.interface.estado import LimiteExecucao
    tempo = [0.0]
    g = GerenciadorSessoes(intervalo_busca=1, relogio=lambda: tempo[0])
    def falhar():
        raise ValueError("falha controlada")
    with pytest.raises(ValueError):
        g.executar_busca("a", falhar)
    with pytest.raises(LimiteExecucao):
        g.executar_busca("a", lambda: 1)
    tempo[0] = 1
    assert g.executar_busca("a", lambda: 2) == 2


@pytest.mark.parametrize("numero,acao,args", [
    (2, "sugerir_solucao", ()), (3, "solicitar_solucao", ("BFS",)),
    (5, "executar_auditoria", ()),
])
def test_acoes_pesadas_compartilham_limite(numero, acao, args):
    tempo = [0.0]
    g = GerenciadorSessoes(intervalo_busca=1, relogio=lambda: tempo[0])
    ctx = ContextoTela("a", gerenciador=g)
    ctx.entrar_inspecao("000")
    ctx.agir(numero, acao, *args)
    repetida = ctx.agir(numero, acao, *args)
    assert not repetida.sucesso and "Aguarde" in repetida.mensagem


def test_historico_tem_limite_sem_perder_acoes_anteriores():
    g = GerenciadorSessoes(limite_acoes=2)
    ctx = ContextoTela("a", gerenciador=g)
    assert ctx.agir(1, "selecionar_algoritmo", "merge_sort").sucesso
    assert ctx.agir(1, "selecionar_criterio", "zona_secao_horario").sucesso
    antes = ctx.sessao.historico.para_lista()
    assert not ctx.agir(1, "executar_ordenacao").sucesso
    assert ctx.sessao.historico.para_lista() == antes
    assert ctx.agir(1, "consultar").sucesso


def test_descartar_limpa_laboratorios_e_invalida_contexto_antigo():
    g = GerenciadorSessoes(intervalo_busca=0)
    ctx = ContextoTela("a", gerenciador=g)
    ctx.entrar_inspecao("000")
    ctx.demonstrar()
    assert g.descartar("a")
    assert not g.existe("a") and g.modo("a") == "normal"
    assert not ctx.agir(1, "selecionar_algoritmo", "merge_sort").sucesso
    novo = ContextoTela("a", gerenciador=g)
    assert not novo.sessao.selos and novo.modo == "normal"
