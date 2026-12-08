# Guia de inspeção docente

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
