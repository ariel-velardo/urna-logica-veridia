"""Contrato de inicialização local/Render, sem abrir servidor nestes testes."""
import pytest
from nicegui import ui
from veridia.interface import app as aplicacao


@pytest.fixture
def ambiente(monkeypatch):
    for chave in ("VERIDIA_ENV", "VERIDIA_STORAGE_SECRET", "PORT"):
        monkeypatch.delenv(chave, raising=False)
    valores = {}
    monkeypatch.setattr(ui, "run", lambda raiz, **kwargs: valores.update(kwargs))
    return valores


def test_producao_sem_segredo_falha_antes_de_iniciar(monkeypatch, ambiente):
    monkeypatch.setenv("VERIDIA_ENV", "production")
    with pytest.raises(ValueError, match="VERIDIA_STORAGE_SECRET"):
        aplicacao.main([])
    assert not ambiente


def test_producao_le_port_e_segredo_e_nao_abre_navegador(monkeypatch, ambiente):
    segredo_de_teste = "segredo-ficticio-usado-apenas-no-teste"
    monkeypatch.setenv("VERIDIA_ENV", "production")
    monkeypatch.setenv("VERIDIA_STORAGE_SECRET", segredo_de_teste)
    monkeypatch.setenv("PORT", "10000")
    aplicacao.main([])
    assert ambiente["storage_secret"] == segredo_de_teste
    assert ambiente["host"] == "0.0.0.0" and ambiente["port"] == 10000
    assert ambiente["show"] is False and ambiente["reload"] is False


def test_argumentos_explicitos_preservam_execucao_local(monkeypatch, ambiente):
    monkeypatch.setenv("PORT", "10000")
    aplicacao.main(["--host", "127.0.0.1", "--porta", "8099", "--sem-navegador"])
    assert ambiente["host"] == "127.0.0.1" and ambiente["port"] == 8099
    assert ambiente["show"] is False


@pytest.mark.parametrize("valor", ["", "000", "veridia-ep-urna-logica-local", "   "])
def test_producao_rejeita_segredo_vazio_ou_publico(monkeypatch, ambiente, valor):
    monkeypatch.setenv("VERIDIA_ENV", "production")
    monkeypatch.setenv("VERIDIA_STORAGE_SECRET", valor)
    with pytest.raises(ValueError, match="VERIDIA_STORAGE_SECRET"):
        aplicacao.main([])


def test_porta_invalida_falha_explicitamente(monkeypatch, ambiente):
    monkeypatch.setenv("PORT", "abc")
    with pytest.raises(ValueError, match="PORT"):
        aplicacao.main([])
