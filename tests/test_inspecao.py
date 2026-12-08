"""Aceitação do laboratório docente e da demonstração por ações reais."""
import pytest

from veridia.jogo.sessao import SessaoJogo


def test_inspecao_libera_so_fases_validas_sem_selos():
    sessao = SessaoJogo(inspecao=True)
    for numero in range(1, 6):
        assert sessao.ir_para_fase(numero).sucesso
        assert sessao.selos == set()
        assert not sessao.fases[numero].esta_concluida()
    for numero in (0, 6, -1):
        assert not sessao.fase_liberada(numero)
        assert not sessao.ir_para_fase(numero).sucesso


def test_partida_normal_continua_bloqueada():
    sessao = SessaoJogo()
    assert not sessao.ir_para_fase(5).sucesso
    assert sessao.fase_atual == 1 and not sessao.selos


def test_auditoria_direta_registra_inconsistencias_reais():
    sessao = SessaoJogo(inspecao=True)
    assert sessao.ir_para_fase(5).sucesso
    resultado = sessao.executar("executar_auditoria")
    assert not resultado.sucesso
    relatorio = resultado.dados["relatorio"]
    assert not relatorio["consistente"] and relatorio["inconsistencias"]
    assert relatorio["estados_explorados"] > 0
    assert "selos" in [v["nome"] for v in relatorio["verificacoes"] if not v["ok"]]
    assert sessao.selos == set()


def test_demonstracao_usa_motor_e_nao_conclui_auditoria_antecipadamente():
    from veridia.jogo.inspecao import preparar_demonstracao
    sessao = preparar_demonstracao()
    assert sessao.inspecao and sessao.selos == {1, 2, 3, 4}
    assert sessao.fase_atual == 5 and sessao.fases[5].relatorio is None
    assert all(sessao.fases[n].esta_concluida() for n in range(1, 5))
    assert all(r.sucesso for r in sessao.historico)
    assert any(r.fase == 3 and r.acao == "mover" for r in sessao.historico)
    assert any(r.fase == 4 and r.acao == "classificar" for r in sessao.historico)
    resultado = sessao.executar("executar_auditoria")
    assert resultado.sucesso and resultado.dados["relatorio"]["consistente"]
    assert sessao.selos == {1, 2, 3, 4, 5}


@pytest.mark.parametrize("modo,rotulo", [
    ("normal", "Partida normal"), ("inspecao", "Inspeção docente"),
    ("demonstracao", "Cenário demonstrativo"),
])
def test_exportacao_identifica_origem_sem_modificar_resultado(modo, rotulo):
    from veridia.interface.exportacao import identificar_origem, relatorio_html
    relatorio = {"consistente": False}
    dados = identificar_origem(relatorio, modo)
    assert dados["origem"] == rotulo and relatorio == {"consistente": False}
    assert rotulo in relatorio_html(dados)


def test_reiniciar_demo_invalida_auditoria_sem_mudar_predecessoras():
    from veridia.jogo.inspecao import preparar_demonstracao
    sessao = preparar_demonstracao()
    outras = [sessao.fases[n] for n in (1, 2, 4)]
    assert sessao.reiniciar_fase(3).sucesso
    assert outras == [sessao.fases[n] for n in (1, 2, 4)]
    assert sessao.ir_para_fase(5).sucesso
    assert not sessao.executar("executar_auditoria").sucesso
