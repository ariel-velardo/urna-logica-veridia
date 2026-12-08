# Desempenho e experimentos históricos

Consolidação: 08/12/2026. Medições originais: **06/11/2026**, preservadas em
[METRICAS_RODADA4.json](METRICAS_RODADA4.json). Nenhum experimento foi repetido.

## Ambiente e método

Python 3.11.9, Windows build 26200, AMD64 Family 25 Model 80 Stepping 0,
NiceGUI 4.0.0, pytest 9.2.0, pytest-asyncio 1.4.1.post1. Seed 2026. Não há
registro de RAM, frequência efetiva, temperatura ou isolamento de processos;
esses atributos não foram inferidos. Não houve aquecimento nem randomização
da ordem. Cinco repetições por combinação, perf_counter e mediana em ms.

Ordenações: n=100/500/1000, aleatório/ordenado/inverso, três algoritmos:
27 combinações e 135 execuções. Buscas: energias 18/15/14, três algoritmos:
9 combinações e 45 execuções. Contagens estruturais iguais nas repetições
segundo o registro histórico. A conferência desta rodada recalculou
medianas/mínimos/máximos dos tempos armazenados, sem executar algoritmos.
As 36 séries têm cinco observações e os resumos coincidem com os dados.

## Ordenação

Uma comparação é comparação de chaves; escrita é movimentação, troca=2.
Tempo inclui núcleo e instrumentação, após cópia da entrada. Não inclui
toda a latência da API nem UI. Escritas do Merge incluem cópia ao auxiliar.

| n | Cenário | Algoritmo | Comparações | Escritas | Mediana ms |
|---|---|---|---|---|---|
| 100 | aleatorio | bubble_sort | 4914 | 5312 | 4.296 |
| 100 | aleatorio | merge_sort | 531 | 1282 | 0.658 |
| 100 | aleatorio | quick_sort | 1122 | 380 | 1.105 |
| 100 | ordenado | bubble_sort | 99 | 0 | 0.093 |
| 100 | ordenado | merge_sort | 316 | 988 | 0.565 |
| 100 | ordenado | quick_sort | 1068 | 0 | 1.107 |
| 100 | inverso | bubble_sort | 4950 | 9900 | 5.012 |
| 100 | inverso | merge_sort | 356 | 1344 | 0.708 |
| 100 | inverso | quick_sort | 1069 | 104 | 0.847 |
| 500 | aleatorio | bubble_sort | 124540 | 133444 | 126.370 |
| 500 | aleatorio | merge_sort | 3847 | 8670 | 5.297 |
| 500 | aleatorio | quick_sort | 7005 | 2544 | 6.677 |
| 500 | ordenado | bubble_sort | 499 | 0 | 0.492 |
| 500 | ordenado | merge_sort | 2216 | 6704 | 3.416 |
| 500 | ordenado | quick_sort | 6484 | 0 | 5.442 |
| 500 | inverso | bubble_sort | 124750 | 249500 | 120.880 |
| 500 | inverso | merge_sort | 2272 | 8976 | 3.083 |
| 500 | inverso | quick_sort | 6485 | 504 | 4.906 |
| 1000 | aleatorio | bubble_sort | 497222 | 515162 | 411.683 |
| 1000 | aleatorio | merge_sort | 8686 | 19283 | 11.812 |
| 1000 | aleatorio | quick_sort | 15146 | 5292 | 11.668 |
| 1000 | ordenado | bubble_sort | 999 | 0 | 0.645 |
| 1000 | ordenado | merge_sort | 4932 | 14908 | 7.311 |
| 1000 | ordenado | quick_sort | 13975 | 4 | 10.247 |
| 1000 | inverso | bubble_sort | 499500 | 998996 | 450.159 |
| 1000 | inverso | merge_sort | 5045 | 19951 | 5.894 |
| 1000 | inverso | quick_sort | 13976 | 1008 | 9.369 |

Em n=1000 aleatório, Bubble aproxima n²/2 comparações, enquanto Merge e
Quick têm contagens compatíveis com n log n. No ordenado, Bubble faz n−1
comparações e nenhuma escrita, pela parada antecipada. Isso não altera seu
pior caso quadrático. Custos de comparação/escrita não são ciclos de CPU
equivalentes. Quick não é estável; Bubble/Merge são. Complexidade da API
inclui a cópia O(n), mesmo nos núcleos in-place.

## Buscas

| Energia | Algoritmo | Encontrou | Movimentos | Custo | Expandidos | Fronteira | Mediana ms |
|---|---|---|---|---|---|---|---|
| 18 | BFS | True | 8 | 15 | 308 | 135 | 22.593 |
| 18 | DFS | True | 10 | 17 | 188 | 15 | 7.171 |
| 18 | DFS_RECURSIVA | True | 10 | 17 | 188 | 12 | 9.165 |
| 15 | BFS | True | 8 | 15 | 259 | 82 | 17.173 |
| 15 | DFS | True | 8 | 15 | 139 | 12 | 5.602 |
| 15 | DFS_RECURSIVA | True | 8 | 15 | 139 | 10 | 7.533 |
| 14 | BFS | False | — | — | 249 | 66 | 16.640 |
| 14 | DFS | False | — | — | 249 | 14 | 14.307 |
| 14 | DFS_RECURSIVA | False | — | — | 249 | 15 | 16.085 |

Energia 18: BFS usa 8 movimentos/custo 15; DFS usa 10/custo 17. As DFS
expandem menos estados nesta ordem de vizinhos. Energia 15: três buscas
acham 8/custo 15. Energia 14: as três esgotam 249 estados sem solução.
BFS minimiza movimentos, não energia. DFS não garante mínimo. A fronteira
recursiva mede profundidade de chamada, diferente da fila/pilha explícita.
Todos os caminhos encontrados foram reexecutados pelas regras no experimento
histórico, conforme registro da rodada 4; essa execução não foi repetida.

## Índice AVL das buscas

| Energia | Busca | Nós AVL | Altura | Rot. esquerda | Rot. direita | Dupla E-D | Dupla D-E |
|---|---|---|---|---|---|---|---|
| 18 | BFS | 425 | 11 | 132 | 170 | 48 | 41 |
| 18 | DFS | 188 | 9 | 75 | 53 | 11 | 25 |
| 18 | DFS_RECURSIVA | 188 | 9 | 75 | 53 | 11 | 25 |
| 15 | BFS | 302 | 10 | 94 | 115 | 32 | 26 |
| 15 | DFS | 139 | 8 | 61 | 43 | 9 | 25 |
| 15 | DFS_RECURSIVA | 139 | 8 | 61 | 43 | 9 | 25 |
| 14 | BFS | 249 | 9 | 78 | 100 | 32 | 22 |
| 14 | DFS | 249 | 9 | 128 | 99 | 30 | 43 |
| 14 | DFS_RECURSIVA | 249 | 9 | 128 | 99 | 30 | 43 |

Na BFS, fronteira é marcada ao enfileirar; por isso AVL n pode superar
expandidos quando a busca para no objetivo. As rotações duplas também
incrementam suas simples componentes. Não somar as quatro colunas como
eventos independentes. No cofre A–H, C equivale A e F equivale D; seis chaves
únicas, com árvores reais antes/depois armazenadas no JSON.

## Limitações e interpretação

As tabelas são análise **descritiva** do experimento local. Não há modelo
preditivo ou inferência causal; nenhuma significância estatística foi
calculada. Cinco repetições, entradas pequenas e ordem fixa não permitem
declarar superioridade universal ou estimar desempenho do Render. Tempos
de Windows não são latência em produção. Quantidade de estados depende
de pistas/portas/energia e da ordem dos vizinhos, não apenas dos nove locais.

AVL acrescenta log V às operações de visitados e reconstrução. Custo de
montar/comparar chaves e callbacks cresce com pistas/portas e retratos.
Manter dados e protocolo originais; novos experimentos devem usar outro
arquivo/versionamento e explicitar alteração de ambiente. Consulte
[algoritmos](ALGORITMOS_E_ESTRUTURAS.md) para hipóteses das complexidades.
