"""Prepara dados rastreáveis da matriz; biblioteca padrão, sem executar o jogo."""
import ast
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SHA = "5fe2d344b3b30e80efae4f64cf1ca636e26f7221"
URL = f"https://github.com/ariel-velardo/urna-logica-veridia/blob/{SHA}"

# missão, conceito, arquivo, símbolo, teste, tempo, espaço, finalidade
ITENS = [
 ("1", "Vetor e registro imutável", "modelos/registro.py", "RegistroVotacao", "test_modelos.py", "acesso O(1); validação O(n)", "O(n)", "Representar eventos fictícios com id e chave composta"),
 ("1", "Geração por seed", "dados/gerador_registros.py", "gerar_registros", "test_modelos.py", "O(n)", "O(n)", "Reproduzir lotes com random.Random isolado"),
 ("1 e 5", "Bubble Sort", "algoritmos/ordenacao.py", "_bubble", "test_ordenacao.py", "melhor O(n); médio/pior O(n²)", "núcleo O(1); API O(n)", "Ordenação estável com parada antecipada"),
 ("1 e 5", "Merge Sort", "algoritmos/ordenacao.py", "_merge", "test_ordenacao.py", "O(n log n)", "O(n)", "Ordenação estável com vetor auxiliar"),
 ("1 e 5", "Quick Sort", "algoritmos/ordenacao.py", "_quick", "test_ordenacao.py", "melhor/médio O(n log n); pior O(n²)", "núcleo O(log n); API O(n)", "Hoare e mediana de três; recursão no lado menor"),
 ("1", "Integridade do lote", "fases/fase1_arquivo.py", "verificar_ordenacao", "test_fase1_arquivo.py", "O(n log n)", "O(n)", "Detectar perda, duplicação, alteração e inversão"),
 ("2 e busca", "Fila encadeada", "estruturas/fila.py", "Fila", "test_fila_pilha.py", "operações O(1); percurso O(n)", "O(n)", "FIFO na triagem e na fronteira BFS"),
 ("2, 3 e busca", "Pilha encadeada", "estruturas/pilha.py", "Pilha", "test_fila_pilha.py", "operações O(1); percurso O(n)", "O(n)", "LIFO, desfazer e DFS iterativa"),
 ("2 e transversal", "Lista duplamente ligada", "estruturas/lista_ligada.py", "ListaLigada", "test_lista_ligada.py", "extremidades O(1); busca/índice O(n)", "O(n)", "Custódia, arquivo, histórico e adjacências"),
 ("2", "Solver da triagem", "fases/fase2_triagem.py", "resolver", "test_fase2_triagem.py", "BFS com AVL e custo dos retratos", "dependente do espaço de estados", "Gerar sucessores pelos mesmos métodos de ação"),
 ("3", "Grafo por adjacência", "estruturas/grafo.py", "Grafo", "test_grafo.py", "vizinhos O(grau); aresta O(grau)", "O(V+E)", "Representar conexões, custos e portas"),
 ("3", "Regras compartilhadas", "jogo/regras.py", "mover", "test_regras.py", "O(grau + cópia dos conjuntos)", "cópia de pistas/portas", "Validar movimento e produzir estado imutável"),
 ("3, 4 e busca", "Chave canônica", "modelos/estado.py", "chave", "test_modelos.py", "O(p log p + d log d)", "O(p+d)", "Comparar posição, pistas, portas e energia"),
 ("3 e busca", "BFS", "busca/solver.py", "busca_largura", "test_solver.py", "O((V+E) log V), chaves constantes", "O(V+E) conservador incluindo saídas", "Minimizar número de movimentos"),
 ("3 e busca", "DFS iterativa", "busca/solver.py", "busca_profundidade", "test_solver.py", "O((V+E) log V), chaves constantes", "O(V+E)", "Explorar em profundidade, marca na retirada"),
 ("3 e busca", "DFS recursiva", "busca/solver.py", "busca_profundidade_recursiva", "test_solver_recursivo.py", "O((V+E) log V), chaves constantes", "O(V+E) com rastro/sucessores", "Demonstrar casos-base e retorno com backtracking"),
 ("busca", "Reconstrução de caminho", "busca/solver.py", "_reconstruir_caminho", "test_solver_recursivo.py", "O(L log V)", "O(L)", "Seguir pais na AVL e inverter caminho"),
 ("4 e busca", "BST balanceada (AVL)", "estruturas/arvore_avl.py", "ArvoreAVL", "test_arvore_avl.py", "busca/inserção O(log n)", "O(n); inserção O(log n) de pilha", "Índice de chaves únicas; não existe BST separada"),
 ("4", "Quatro rotações", "estruturas/arvore_avl.py", "_rebalancear", "test_arvore_avl.py", "O(1) por rebalanceamento local", "O(1) local", "Restaurar fator em [-1,1] e alturas"),
 ("4", "Classificação e duplicatas", "fases/fase4_cofre.py", "classificar", "test_fase4_cofre.py", "O(n) por serialização, além da AVL", "O(n) retratos", "Distinguir estados e exibir rotações reais"),
 ("5", "Auditoria integrada", "fases/fase5_auditoria.py", "executar_auditoria", "test_fase5_auditoria.py", "busca + ordenação + verificações", "saídas das fases e solver", "Revalidar estado atual, trilha, selos e evidências"),
 ("transversal", "Progressão e selos", "jogo/sessao.py", "executar", "test_sessao.py", "dependente da ação e objetivo", "histórico O(a)", "Centralizar ações e concessão de selos"),
 ("transversal", "Inspeção e demonstração", "jogo/inspecao.py", "preparar_demonstracao", "test_inspecao.py", "buscas e ações reais", "sessão e solvers", "Preparar laboratório sem sequência fixa de solução"),
 ("interface", "Isolamento por navegador", "interface/estado.py", "GerenciadorSessoes", "test_docente_estado.py", "lookup médio O(1); limpeza O(s)", "O(s) sessões, cada uma com estado", "Preservar normal e separar laboratórios"),
]


def localizar(arquivo, simbolo):
    arvore = ast.parse((RAIZ / arquivo).read_text(encoding="utf-8-sig"))
    no = next(n for n in ast.walk(arvore) if isinstance(n, (ast.ClassDef, ast.FunctionDef)) and n.name == simbolo)
    return no.lineno, no.end_lineno


def tabela_md(nome):
    linhas = (RAIZ / nome).read_text(encoding="utf-8-sig").splitlines()
    return [[c.strip().replace("`", "") for c in l.strip().strip("|").split("|")]
            for l in linhas if l.startswith("| ") and not l.startswith("|---")]


def main():
    rastreio = []
    for indice, (missao, conceito, caminho, simbolo, teste, tempo, espaco, finalidade) in enumerate(ITENS, 1):
        arquivo = f"veridia/{caminho}"
        inicio, fim = localizar(arquivo, simbolo)
        classe = simbolo if simbolo[0].isupper() else "ver referência de APIs"
        rastreio.append([f"ALG-{indice:02}", missao, conceito,
                        conceito if any(p in conceito.lower() for p in ("fila", "pilha", "lista", "grafo", "avl", "vetor")) else "ver conceito",
                        conceito, "Pendente: materiais de aula não acessíveis nesta rodada",
                        "Enunciado: conferência histórica de 06/11/2026; aulas/Cormen pendentes",
                        "Pendente de conferência", "REQUISITOS_EP.md (páginas históricas)",
                        arquivo, classe, simbolo, f"{inicio}–{fim}", f"{URL}/{arquivo}#L{inicio}-L{fim}",
                        finalidade, finalidade, tempo, espaco, f"tests/{teste}",
                        "Código no commit de referência e testes existentes; resultado histórico de suíte",
                        "Implementado; teste automatizado histórico; homologação pessoal pendente",
                        "Sem nota oficial. V/E de busca representam estados/transições, não locais físicos."])
    testes = []
    for p in sorted((RAIZ / "tests").glob("test_*.py")):
        arvore = ast.parse(p.read_text(encoding="utf-8-sig"))
        nomes = [n.name for n in ast.walk(arvore) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_")]
        testes.append([p.stem, p.relative_to(RAIZ).as_posix(), len(nomes), "; ".join(nomes),
                       "220 casos na suíte histórica total; funções não equivalem a casos parametrizados",
                       f"{URL}/tests/{p.name}", "Homologação humana separada em HOMOLOGACAO_MANUAL.md"])
    requisitos_originais = tabela_md("docs/REQUISITOS_EP.md")[1:]
    requisitos = []
    for i,r in enumerate(requisitos_originais,1):
        identificador=r[0].split(':')[0] if r[0].startswith('RF') else f'EP-{i:02}'
        requisitos.append([identificador,r[0],'Enunciado: '+r[1]+' (conferência histórica)',
                           r[2],'Ver símbolos/linhas na aba Rastreabilidade e REFERENCIA_API.md',
                           r[4],r[4],r[3],'Parcial somente HM-01 a HM-07; demais procedimentos pendentes',
                           r[5],r[0],r[5]])
    for r in tabela_md('docs/REQUISITOS_ENGENHARIA.md'):
        if len(r)==5 and r[0].startswith('ENG-'):
            requisitos.append([r[0].split(',')[0],r[1],'Código e requisitos de engenharia consolidados',r[2],r[2],
                               r[3],r[3],'Implementado e testado historicamente',r[4],r[4],
                               'Ver critério correspondente em REQUISITOS_ENGENHARIA.md',r[4]])
    rubrica = [["RUB-01", "Corretude funcional e jogabilidade", 20, "0 / 30 / 60 / 80 / 100%", "Fases 1–5, testes de integração e homologação manual"],
               ["RUB-02", "Estruturas de dados", 20, "0 / 30 / 60 / 80 / 100%", "Fila, pilha, lista e grafo próprios"],
               ["RUB-03", "Algoritmos", 20, "0 / 30 / 60 / 80 / 100%", "Três ordenações e três buscas instrumentadas"],
               ["RUB-04", "Grafo, estados e AVL", 20, "0 / 30 / 60 / 80 / 100%", "Mapa, chave canônica, rotações, visitados"],
               ["RUB-05", "Testes e análise técnica", 15, "0 / 30 / 60 / 80 / 100%", "220 casos históricos, CI e métricas"],
               ["RUB-06", "Criatividade, narrativa e experiência", 15, "0 / 30 / 60 / 80 / 100%", "Cinco missões fictícias e interface; julgamento humano pendente"],
               ["RUB-07", "Relatório e curadoria de IAG", 10, "0 / 30 / 60 / 80 / 100%", "Relatórios e registro IAG; curadoria pessoal pendente"]]
    dados = {
      "Visão geral": {"title": "Inspeção do código — VERÍDIA", "headers": ["Campo", "Valor"], "rows": [
          ["Autor", "Ariel Velardo Paternostre da Silva"], ["Consolidação", "08/12/2026"], ["Código de referência", SHA],
          ["Como inspecionar", "Filtre Rastreabilidade por missão. Abra hyperlinks permanentes de código e confira testes."],
          ["Legenda: implementado", "Localizado no código publicado"], ["Legenda: automatizado", "Comportamento coberto por teste existente, com aprovação histórica da suíte"],
          ["Legenda: humano", "Somente o que consta em HOMOLOGACAO_MANUAL.md; demais itens pendentes"],
          ["Aulas e referências", "Materiais originais não acessíveis nesta rodada. Páginas/slides pendentes, sem citações inventadas."],
          ["Peso total da rubrica", 120], ["Notas", "Não há nota atribuída nem bônus confirmado por hospedagem."],
          ["Atualização", "Após mudanças de código, regenerar linhas/links e revisar os conceitos. Homologação exige observação humana."],
          ["Documentação", "https://github.com/ariel-velardo/urna-logica-veridia/blob/main/docs/README.md"]]},
      "Rastreabilidade": {"title": "Algoritmos, estruturas e implementações", "headers": ["ID", "Missão", "Conceito", "Estrutura de dados", "Algoritmo", "Aula relacionada", "Material didático", "Página ou slide", "Referência ao enunciado", "Arquivo", "Classe", "Função", "Linhas", "Link permanente GitHub", "Finalidade", "Justificativa técnica", "Complexidade temporal", "Complexidade espacial", "Teste associado", "Evidência", "Situação", "Observações"], "rows": rastreio},
      "Requisitos": {"title": "Rastreabilidade acadêmica e de engenharia", "headers": ["ID", "Descrição", "Origem", "Missão ou módulo e arquivo", "Classe ou função", "Teste automatizado", "Evidência", "Implementação", "Validação humana", "Limitações", "Critério de aceitação", "Dependência ou ação pendente"], "rows": requisitos},
      "Testes": {"title": "Catálogo de arquivos de testes", "headers": ["ID", "Arquivo", "Funções definidas", "Comportamentos pelos nomes", "Resultado", "Link permanente", "Validação humana"], "rows": testes},
      "Rubrica": {"title": "Rubrica proposta — sem atribuição de nota", "headers": ["ID", "Critério", "Peso", "Escala informada", "Evidências relacionadas"], "rows": rubrica + [["TOTAL", "Soma dos pesos informados", 120, "Sem normalização", "Fonte: pedido do autor e conferência histórica; XLSX original pendente"]]},
      "Referências acadêmicas": {"title": "Fontes e pendências de conferência", "headers": ["ID", "Fonte", "Disponibilidade", "Localização confirmada", "Limitação"], "rows": [
          ["REF-01", "EP Urna Lógica.pdf", "Conferência histórica integral em 06/11/2026", "REQUISITOS_EP.md; SHA-256 registrado", "Original externo não relido nesta rodada"],
          ["REF-02", "EDA001_Avaliacao_por_Pares_Rubrica.xlsx", "Não acessível nesta rodada", "Pesos/escala fornecidos pelo autor", "A conferir contra original"],
          ["REF-03", "Materiais de aula de Estruturas de Dados e Análise de Algoritmos", "Autor informa projeto Algoritmos no ChatGPT", "Sem arquivo original acessível no repositório", "Não atribuir aula, página ou slide sem conferência"],
          ["REF-04", "Cormen et al., Algoritmos — Teoria e Prática", "Livro não acessível nesta rodada", "Obra indicada pelo autor", "Edição, capítulo e páginas pendentes"],
          ["REF-05", "Código publicado VERÍDIA", "Conferido por inspeção estática", SHA, f"https://github.com/ariel-velardo/urna-logica-veridia/tree/{SHA}/veridia"],
          ["REF-06", "METRICAS_RODADA4.json", "Arquivo local preservado", "06/11/2026; seed 2026", "Medições Windows não representam Render"]]}
    }
    destino = RAIZ / "dist/documentacao/matriz_dados.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Matriz: {len(rastreio)} conceitos; {len(requisitos)} requisitos; {len(testes)} arquivos de testes.")


if __name__ == "__main__":
    main()
