# Guia de inspeção docente

Atualização: 08/12/2026. Aplicação: https://urna-logica-veridia.onrender.com.
Código de referência: 5fe2d344b3b30e80efae4f64cf1ca636e26f7221.

Clique em **Inspeção docente** e informe **000**, conveniência acadêmica sem
autenticação. A faixa indica que a partida normal está preservada.
Abrir uma missão não concede selo. Cartões e trilho dão acesso às cinco.

| Missão | Conceito e código | Ações | Resultado esperado |
|---|---|---|---|
| 1 — O Arquivo Embaralhado | Ordenações, vetor e chave composta; `veridia/algoritmos/ordenacao.py`, `veridia/fases/fase1_arquivo.py` | Escolha algoritmo/critério, ordene e compare; use zona/seção/horário | Integridade e ordem verificadas, contadores e tempos reais; critério inadequado explicado |
| 2 — A Central de Triagem | Fila, pilha, lista dupla; `veridia/estruturas/`, `veridia/fases/fase2_triagem.py` | Tente retirar da pilha vazia; mova evidência; desfaça; peça sugestão | FIFO/LIFO, recusa sem mover evidência, restauração e sequência calculada |
| 3 — O Mapa das Seções | Grafo e estado; `veridia/jogo/regras.py`, `veridia/busca/solver.py` | Clique em destino conectado; desfaça; tente porta bloqueada; calcule BFS/DFS | Energia e pistas coerentes; manual e solver usam as mesmas regras |
| 4 — O Cofre dos Estados | AVL e chave canônica; `veridia/estruturas/arvore_avl.py`, `veridia/fases/fase4_cofre.py` | Compare A/B e A/C; classifique; busque existente/inexistente | Equivalência, altura e rotações reais; erro registra tentativa sem alterar AVL |
| 5 — A Auditoria Final | Integração; `veridia/fases/fase5_auditoria.py` | Execute do zero; prepare demonstração e execute novamente | Caso negativo inconsistente; positivo aprovado se as verificações atuais forem satisfeitas |

Telas: `veridia/interface/telas/fase1.py` a `fase5.py`.
Os dados do mapa ficam em `veridia/dados/mapa_veridia.py`; a chave em
`veridia/modelos/estado.py`.

## Dois cenários da missão 5

**Inspecionar do zero:** laboratório novo, sem selos ou respostas.
A auditoria calcula o solver e verifica predecessoras incompletas. Um
caminho de referência não mascara a falta de trilha manual validada.

**Preparar cenário demonstrativo:** cria outra sessão por
`veridia/jogo/inspecao.py::preparar_demonstracao`. A ordenação é executada,
os solvers calculam triagem/caminho e a AVL orienta a classificação dos
candidatos. Todas as ações passam pela sessão, que concede selos somente
após objetivos satisfeitos. Não há atribuição direta de selos ou métricas
prontas. Clique em **Executar auditoria**; faixa e relatórios identificam
a demonstração. Reiniciar uma predecessora torna a auditoria inconsistente
mesmo com selo permanente, pois ela reconfere o estado atual.

## Solver, métricas e retorno

**Solver e métricas** oferece triagem e mapas com energia 18/15/14,
BFS, DFS iterativa e recursiva, caminho, estados, fronteira/profundidade,
custo e tempo. Energia 14 não admite solução no cenário atual. BFS minimiza
movimentos, não necessariamente energia. AVL de visitados difere da árvore
de exploração; relações pai/filho estão em `ResultadoBusca.arvore_busca()`.

**Resultados** mostra a sessão ativa. Baixe JSON ou HTML; o HTML permite
impressão pelo navegador. Ausência de execução não gera números fictícios.

**Reiniciar fase** preserva as demais fases ativas. **Voltar à partida
normal** restaura o mesmo jogo, histórico e mensagens. Navegadores são
isolados; aba antiga precisa reabrir a missão após mudança de modo.

## Conferência humana

Teste código incorreto, cinco acessos sem selos, desfazer/reinício,
auditoria negativa/positiva, downloads e retorno ao jogo. Confira clique
físico no SVG, impressão e legibilidade. Testes simulados não substituem
essas validações por avaliadores.

## Roteiro detalhado e evidências de teste

| Missão/acesso | Operação de inspeção | Resultado e métricas esperados | Testes associados |
|---|---|---|---|
| 1, /fase/1 | Selecionar Bubble/Merge/Quick, critério zona_secao_horario e executar | Ordem não decrescente e integridade; comparações, escritas e tempo. Comparar não muda o lote/resultado ativo | test_ordenacao.py, test_fase1_arquivo.py, test_interface_app.py |
| 2, /fase/2 | Retirar da pilha vazia, guardar evidência, desfazer e pedir sugestão | Recusa vazia; pilha capacidade 2; retrato anterior restaurado; BFS calcula ações, sem aplicá-las | test_fila_pilha.py, test_lista_ligada.py, test_fase2_triagem.py |
| 3, /fase/3 | Consultar conexões, tentar bloqueio, mover, desfazer e pedir busca | Estado sem movimento inválido; consumo e pistas coerentes; caminho/estados/fronteira/tempo do solver | test_grafo.py, test_regras.py, test_fase3_mapa.py, test_solver.py |
| 4, /fase/4 | Comparar A/B e A/C, classificar A–H, buscar A e estado inexistente | C equivale A, F equivale D; seis estados únicos; D/G provocam rotações; altura/fatores e antes/depois reais | test_arvore_avl.py, test_fase4_cofre.py, test_interface_docente.py |
| 5, /fase/5 | Auditar laboratório vazio, preparar demonstração e auditar | Sete verificações; inconsistências no vazio; caso preparado consistente; origem identificada e evidências ordenadas | test_fase5_auditoria.py, test_inspecao.py, test_interface_docente.py |
| Resolver, /resolver | Selecionar desafio/algoritmo, executar e avançar passos | Uma busca por execução; passos da ordem_visita registrada; energia 14 sem solução | test_solver_recursivo.py, test_interface_app.py |
| Resultados, /resultados | Conferir histórico, baixar JSON/HTML | Origem da sessão explícita, conteúdo do relatório e HTML imprimível | test_interface_modulos.py, test_interface_app.py |

As rotas são subpáginas NiceGUI. Abrir uma rota diretamente no modo normal
não dispensa as restrições de progressão. Para código, linhas e links
permanentes, use [MATRIZ_INSPECAO_CODIGO.xlsx](entrega/MATRIZ_INSPECAO_CODIGO.xlsx).
Contratos e operações completas: [FUNCIONALIDADES.md](FUNCIONALIDADES.md).

## Situação da homologação

O autor relatou aprovação da abertura pública, bloqueio normal, códigos
123/000, cinco acessos, entrada direta na missão 4 e contador 0/5 em
08/12/2026. Isso não equivale à execução completa deste roteiro.
Registre os procedimentos ainda pendentes em
[HOMOLOGACAO_MANUAL.md](HOMOLOGACAO_MANUAL.md). A revisão acadêmica pessoal
e a demonstração em sala continuam pendentes.

PDF para a entrega: [guia docente](entrega/GUIA_INSPECAO_DOCENTE.pdf).
