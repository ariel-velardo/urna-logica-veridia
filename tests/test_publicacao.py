"""Contrato do pacote acadêmico e da seleção para publicação."""
import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_pacote_inclui_guias_constraints_e_workflow():
    spec = importlib.util.spec_from_file_location("pacote_publicacao", RAIZ / "scripts/exportar_projeto.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    nomes = {p.as_posix() for p in modulo.listar_arquivos()}
    assert {
        "COMECE_AQUI.md", "constraints.txt", "MANIFESTO_PUBLICACAO.txt",
        "docs/GUIA_INSPECAO_DOCENTE.md", "docs/DEPLOY_RENDER.md",
        ".github/workflows/pytest.yml",
    } <= nomes
    assert not any("AUDITORIA_PRE_ENTREGA" in n or n.startswith(".venv") for n in nomes)
