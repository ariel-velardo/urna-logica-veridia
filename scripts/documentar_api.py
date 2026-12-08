"""Gera referência estática do código, sem importar ou executar o jogo.

Uso: .venv/Scripts/python.exe scripts/documentar_api.py
Somente docs/REFERENCIA_API.md e docs/CATALOGO_TESTES.md são escritos.
"""
from __future__ import annotations

import ast
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
COMMIT = "5fe2d344b3b30e80efae4f64cf1ca636e26f7221"
GITHUB = f"https://github.com/ariel-velardo/urna-logica-veridia/blob/{COMMIT}"


def ler(caminho):
    return ast.parse(caminho.read_text(encoding="utf-8-sig"))


def dependencias(arvore):
    nomes = set()
    for no in ast.walk(arvore):
        if isinstance(no, ast.ImportFrom):
            nomes.add(no.module or ".")
        elif isinstance(no, ast.Import):
            nomes.update(item.name for item in no.names)
    return sorted(nomes)


def metodos(no):
    return [n for n in no.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]


def assinatura(no):
    retorno = f" -> {ast.unparse(no.returns)}" if no.returns else ""
    return f"{no.name}({ast.unparse(no.args)}){retorno}"


def main():
    testes = []
    for caminho in sorted((RAIZ / "tests").glob("test_*.py")):
        arvore = ler(caminho)
        nomes = [n.name for n in ast.walk(arvore)
                 if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
        testes.append((caminho.relative_to(RAIZ).as_posix(), dependencias(arvore), nomes))
    linhas = ["# Referência estática dos módulos e APIs", "",
              "Atualização: 08/12/2026. Gerada por `scripts/documentar_api.py` com `ast`.",
              f"Base de código: `{COMMIT}`. Nenhum módulo do jogo foi executado.", "",
              "Assinaturas preservam os parâmetros, defaults e retornos anotados no código.",
              "Ausência de anotação não implica ausência de retorno. Exceções abaixo são",
              "`raise` explícitos; chamadas podem propagar outras exceções. A lista de",
              "testes decorre de imports diretos e é um ponto de navegação, não cobertura.",
              "Contratos de domínio: [modelagem](MODELAGEM.md), [funcionalidades](FUNCIONALIDADES.md)",
              "e [algoritmos](ALGORITMOS_E_ESTRUTURAS.md). Rotas/eventos: [arquitetura](ARQUITETURA.md).", ""]
    for caminho in sorted((RAIZ / "veridia").rglob("*.py")):
        arvore = ler(caminho)
        relativo = caminho.relative_to(RAIZ).as_posix()
        modulo = relativo[:-3].replace("/", ".")
        doc = ast.get_docstring(arvore) or "Pacote de organização/importação."
        linhas += [f"## `{modulo}`", "", f"[Arquivo publicado]({GITHUB}/{relativo})", "", doc, "",
                   "Dependências declaradas: " + ", ".join(f"`{d}`" for d in dependencias(arvore)) + ".", ""]
        relacionados = [p for p, deps, _ in testes if modulo in deps or
                        (caminho.name == "__init__.py" and any(d.startswith(modulo[:-9]) for d in deps))]
        linhas += ["Testes por import direto: " + (", ".join(f"[{p}](../{p})" for p in relacionados) or
                   "ver catálogo para cobertura por integração/encaminhamento") + ".", ""]
        for no in arvore.body:
            if isinstance(no, ast.ClassDef):
                bases = ", ".join(ast.unparse(b) for b in no.bases)
                linhas += [f"### Classe `{no.name}` ({bases or 'sem base explícita'})", "",
                           ast.get_docstring(no) or "Contrato definido pelos campos e métodos a seguir.", ""]
                campos = [f"`{ast.unparse(n)}`" for n in no.body if isinstance(n, ast.AnnAssign)]
                if campos:
                    linhas += ["Campos declarados: " + "; ".join(campos) + ".", ""]
                funcoes = metodos(no)
            elif isinstance(no, (ast.FunctionDef, ast.AsyncFunctionDef)):
                funcoes = [no]
            else:
                continue
            for funcao in funcoes:
                linha = funcao.lineno
                linhas += [f"#### `{assinatura(funcao)}`", "",
                           f"[Linhas {linha}–{funcao.end_lineno}]({GITHUB}/{relativo}#L{linha}-L{funcao.end_lineno})", ""]
                doc = ast.get_docstring(funcao)
                if doc:
                    linhas += [doc, ""]
                lancadas = sorted({ast.unparse(n.exc.func if isinstance(n.exc, ast.Call) else n.exc)
                                   for n in ast.walk(funcao) if isinstance(n, ast.Raise) and n.exc is not None})
                retornos = sorted({ast.unparse(n.value) for n in ast.walk(funcao)
                                   if isinstance(n, ast.Return) and n.value is not None})
                atributos = sorted({ast.unparse(n.targets[0]) for n in ast.walk(funcao)
                                    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Attribute)
                                    and ast.unparse(n.targets[0]).startswith("self.")})
                linhas += ["Exceções explícitas: " + (", ".join(f"`{n}`" for n in lancadas) or "nenhuma") + ".",
                           "Retorno anotado: " + (f"`{ast.unparse(funcao.returns)}`" if funcao.returns else
                           "não declarado; consultar implementação vinculada") + "."]
                if atributos:
                    linhas += ["Atribuições em atributos da instância: " + ", ".join(f"`{a}`" for a in atributos) + "."]
                if retornos and len(retornos) <= 3 and all(len(r) < 170 for r in retornos):
                    linhas += ["Expressões de retorno: " + "; ".join(f"`{r}`" for r in retornos) + "."]
                linhas += [""]
    (RAIZ / "docs/REFERENCIA_API.md").write_text("\n".join(linhas), encoding="utf-8")
    linhas = ["# Catálogo estático dos testes", "", "Atualização: 08/12/2026.", "",
              "Nomes extraídos por AST, sem execução. Funções parametrizadas podem gerar",
              "vários casos; a contagem de funções não substitui os 220 casos reportados.", ""]
    for caminho, deps, nomes in testes:
        linhas += [f"## [{caminho}](../{caminho})", "", "Componentes importados: " +
                   ", ".join(f"`{d}`" for d in deps if d.startswith("veridia")) + ".", ""]
        linhas.extend(f"- `{n}`" for n in nomes)
        linhas.append("")
    (RAIZ / "docs/CATALOGO_TESTES.md").write_text("\n".join(linhas), encoding="utf-8")
    print(f"Referência: {len(list((RAIZ / 'veridia').rglob('*.py')))} módulos; catálogo: {len(testes)} arquivos de testes.")


if __name__ == "__main__":
    main()
