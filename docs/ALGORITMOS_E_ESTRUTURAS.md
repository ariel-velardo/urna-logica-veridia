# Algoritmos e estruturas de dados

Atualização: 08/12/2026. Base publicada:
`5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
[Assinaturas e links permanentes por símbolo](REFERENCIA_API.md),
[matriz com linhas do código](entrega/MATRIZ_INSPECAO_CODIGO.xlsx).
As referências específicas a aulas/Cormen aguardam conferência dos originais;
não se atribuem páginas, capítulos ou slides não verificados.

Notação: n elementos; V estados alcançáveis; E transições geradas; L ações
do caminho; p pistas; d portas. Quando indicado, comparações de chaves e
geração de sucessores têm custo constante. Os pseudocódigos resumem o
controle real; a fonte Python vinculada preserva todos os contadores.

## Vetores, registros e chave composta

Python `list` é o vetor indexável usado nas ordenações e saídas. Não há
implementação própria de vetor dinâmico. `RegistroVotacao` é um registro
frozen; ordenações movimentam referências, sem modificar campos. A chave
`(zona, secao, horario)` é lexicográfica. Não inclui id: empates podem
preservar ordem em Bubble/Merge e mudar no Quick.

Entrada: sequência com elementos e função de chave mutuamente comparável.
Saída pública: nova lista e `MetricasOrdenacao`. Pós-condição: permutação
ordenada pelos parâmetros. A integridade do lote é verificada separadamente
por `verificar_ordenacao` usando duas AVLs por id e pares vizinhos.
Vazio e unitário são válidos nos algoritmos; a fase recusa carregar lote
vazio. Critérios/algoritmos inexistentes em `ordenar_registros` geram
ValueError. Comparadores de tipos incompatíveis podem propagar TypeError.

## Fila encadeada

`estruturas/fila.py`: `_No(valor, proximo)` e `Fila`, usada na triagem e
fronteira BFS. Mantém início/fim/tamanho. Invariante: vazia tem ambos os
ponteiros None; último próximo é None; tamanho corresponde aos nós.
`enfileirar` recebe valor e não retorna item; `desenfileirar` devolve a frente;
`frente` apenas consulta. Remoção/consulta vazia lançam `EstruturaVaziaError`.

```text
enfileirar(x): novo = Nó(x)
  se fim é vazio: início = novo
  senão: fim.próximo = novo
  fim = novo; tamanho += 1
desenfileirar(): exigir início não vazio
  nó = início; início = nó.próximo
  se início vazio: fim = vazio
  tamanho -= 1; retornar nó.valor
```

Operações de extremidade O(1) em todos os casos válidos, percurso O(n),
armazenamento O(n). Não usa `list.pop(0)`. A fila não limita capacidade;
a capacidade 2 pertence à pilha temporária da fase 2. Exemplo:
`f=Fila(); f.enfileirar('E1'); f.desenfileirar()` retorna E1.
Testes: `test_fila_pilha.py` (FIFO, vazia e aliases), `test_solver.py`.

## Pilha encadeada

`estruturas/pilha.py`: `_No(valor, abaixo)` e `Pilha`. Topo é primeiro nó;
empilhar cria nó apontando para o topo anterior, desempilhar avança topo.
Invariante: cadeia termina em None e tamanho conta seus nós. `topo` consulta
sem remover; consulta/remoção vazias lançam `EstruturaVaziaError`.

```text
empilhar(x): topo = Nó(x, topo); tamanho += 1
desempilhar(): exigir topo
  nó = topo; topo = nó.abaixo; tamanho -= 1; retornar nó.valor
```

Empilhar/desempilhar/topo/len O(1); iterar O(n), topo→base; memória O(n).
Usada na DFS, percursos AVL e desfazer. Exemplo: empilhar E1 e E2 faz
desempilhar devolver E2. `test_fila_pilha.py` e testes de desfazer das fases
2/3 verificam LIFO e restauração. A iteração da pilha é invertida ao formar
snapshot base→topo na triagem.

## Lista duplamente ligada

`estruturas/lista_ligada.py`: nós com valor/anterior/próximo; início/fim e
tamanho armazenados. Usada em custódia, arquivo, histórico e adjacência.
Pré-condição de operações indexadas: intervalo válido (inserir aceita n;
obter/remover exige índice <n). Pós-condição: ligações simétricas e extremos
coerentes. Nós internos não são expostos como API de remoção.

```text
inserir_fim(x): novo.anterior = fim
  se vazia: início = novo
  senão: fim.próximo = novo
  fim = novo; tamanho += 1
desligar(nó): conectar anterior e próximo entre si
  atualizar início/fim se nó era extremo; tamanho -= 1
no_em(i): validar i; caminhar a partir do extremo mais próximo
```

Inserção/remoção nas extremidades O(1); acesso/inserção/remoção por índice
O(n) no pior caso, apesar da caminhada pelo lado mais próximo. Busca por
valor/predicado O(n), melhor O(1). Percursos nos dois sentidos O(n), memória
O(n) e um ponteiro adicional por nó. `buscar` retorna índice ou −1;
`buscar_por` valor ou None; `remover(valor)` bool. Índice inválido: IndexError;
extremo vazio: EstruturaVaziaError. Exemplo: `ListaLigada(['E2','E4'])`.
Testes: `test_lista_ligada.py` e triagem. Não é lista nativa disfarçada.

## Grafo por listas de adjacência

`estruturas/grafo.py`: dict de ids para `ListaLigada[Aresta]`. Entrada de
`adicionar_aresta` inclui origem/destino, custo, porta, pistas e direção.
Invariantes: vértices conhecidos, sem laços ou duplicatas, custo positivo;
duas direções partilham porta. `_num_conexoes` conta cadastro bidirecional
uma vez, apesar de armazenar duas arestas.

```text
adicionar_aresta(u,v): validar vértices, custo, laço e duplicata u->v
  validar pistas exigidas e porta
  se bidirecional: validar duplicata v->u ANTES de qualquer inserção
  anexar u->v; se bidirecional anexar v->u; conexões += 1
```

Memória O(V+E) no grafo físico. Vizinhos O(grau), consulta de aresta
O(grau(origem)); adicionar vértice usa dict O(1) médio, inserir conexão tem
validação linear nas adjacências (não O(1) integral). Vértice inexistente
gera KeyError, dados de conexão inválidos ValueError. `aresta` retorna
None se ausente. Exemplo e dados concretos em `dados/mapa_veridia.py`.
`test_grafo.py` cobre atomicidade e conexões; `test_regras.py` aplica portas.

## BST e árvore AVL

O projeto implementa **uma AVL**, que é uma árvore binária de busca
balanceada. Não existe segunda classe BST simples ou versão paralela.
`estruturas/arvore_avl.py`: `NoAVL` contém chave, valor, esquerda, direita,
altura; `ArvoreAVL` guarda raiz, tamanho e contadores. Chaves são únicas,
não None e totalmente comparáveis. Duplicata retorna False sem sobrescrever
valor; inserir nova retorna True; buscar ausente lança KeyError.

Invariantes: esquerda < nó < direita; altura vazia 0, folha 1;
altura=1+max(filhos); fator=altura(esq)−altura(dir), em [−1,1].

```text
inserir_rec(nó,k,v):
  se vazio: marcar inseriu; retornar Nó(k,v)
  se k < chave: esquerda = inserir_rec(esquerda,k,v)
  senão se chave < k: direita = inserir_rec(direita,k,v)
  senão: retornar nó sem substituir valor
  atualizar altura e rebalancear; retornar nova raiz local
buscar(k): descer à esquerda/direita por comparação até chave igual ou vazio
```

| Desbalanceamento | Condição no filho | Operação |
|---|---|---|
| LL, fator >1 | fator filho esquerdo >=0 | Rotação direita |
| LR, fator >1 | fator filho esquerdo <0 | Esquerda no filho e direita no nó |
| RR, fator <−1 | fator filho direito <=0 | Rotação esquerda |
| RL, fator <−1 | fator filho direito >0 | Direita no filho e esquerda no nó |

Cada rotação reconecta ponteiros e atualiza as duas alturas de baixo para
cima: O(1) local. Dupla rotação conta também as simples componentes;
não somar como eventos independentes. Rotação simples sem filho necessário
gera ValueError. Inserção/busca O(log n) pior/médio, melhor O(1) para raiz;
armazenamento O(n), pilha de inserção O(log n). Altura total O(1), em_ordem
O(n) com Pilha própria O(log n), esta_balanceada O(n) revalidando ordem e
alturas. Esse último custo não deve ser atribuído a cada operação básica.

Exemplo: inserir 1,2,3 provoca RR/rotação esquerda e raiz 2. Testes reais:
`test_arvore_avl.py` cobre quatro casos, duplicatas, None, muitas inserções
e corrupção detectada; `test_fase4_cofre.py` cobre classificação e retratos.
A fase serializa árvore inteira antes de inserir, portanto sua ação pode
custar O(n), ainda que a inserção AVL isolada seja O(log n).

## Ordenações instrumentadas

`algoritmos/ordenacao.py`: `bubble_sort`, `merge_sort`, `quick_sort` chamam
`_executar`, que copia a sequência, cria métricas, cronometra o núcleo e
retorna `(lista, metricas)`. Entrada nunca é reordenada no local pela API.
Exemplo: `merge_sort(registros, chave=CRITERIOS['zona_secao_horario'])`.

Uma comparação conta uma chamada de comparação entre duas chaves. A chave
é recalculada, não armazenada em cache. Uma movimentação é uma escrita de
elemento no vetor principal/auxiliar; troca=2, não=3. As escritas da cópia
pública inicial não entram no contador nem no tempo. Preparação de pivô
no Quick também usa comparador e pode trocar. O tempo inclui instrumentação.

### Bubble Sort

```text
para passada de 0 a n−2:
  houve_troca = falso
  para j de 0 a n−2−passada:
    se vetor[j+1] estritamente antes de vetor[j]: trocar; contar 2 escritas
  se não houve troca: parar
```

Invariante: sufixo final contém os maiores elementos já posicionados.
Só troca estrita, preservando empates: estável, inclusive com sentido
decrescente. Melhor O(n), n−1 comparações na entrada ordenada com n>=2;
médio/pior O(n²), núcleo O(1), chamada pública O(n) extra pela cópia.
Limitação: quadrático para lotes grandes. Vazio/unitário não compara.

### Merge Sort

```text
ordenar([inicio,fim)):
  se tamanho <=1: retornar
  ordenar metade esquerda e direita; intercalar
intercalar:
  copiar intervalo ao auxiliar e contar escritas
  enquanto ambas metades têm itens: comparar direita com esquerda
    se direita estritamente menor: escrever direita
    senão: escrever esquerda, inclusive empate
  copiar resto da esquerda; resto da direita já está na posição
```

Invariante: prefixo de saída contém os menores itens das duas metades;
consome cada item uma vez. Estável pela escolha da esquerda no empate.
Melhor/médio/pior O(n log n) para n>=2; auxiliar O(n) e pilha O(log n),
total O(n). Não há atalho que dispense merge de metades já ordenadas.

### Quick Sort

```text
particionar([inicio,fim]): ordenar início/meio/fim pelo comparador
  pivô = elemento do meio; i=inicio−1; j=fim+1
  avançar i enquanto item < pivô; recuar j enquanto pivô < item
  se i>=j: retornar j
  trocar itens e continuar
ordenar(inicio,fim): enquanto inicio<fim
  corte = particionar
  recorrer SOMENTE no lado menor
  atualizar limites para percorrer o lado maior no laço
```

Partição de Hoare distribui empates nos lados. Não é estável. O pivô por
mediana de três reduz patologias usuais de ordenado/inverso, sem eliminar
pior caso O(n²). Melhor/médio O(n log n); pilha O(log n) por recorrer no
menor intervalo, inclusive com partições ruins; API adiciona O(n) de cópia.
Não confundir esta estratégia com quicksort ingênuo recursivo nos dois lados.

`test_ordenacao.py` cobre vazio, um item, repetidos, sentido, preservação da
entrada, estabilidade Bubble/Merge, equivalência de chaves e contagens.
`test_fase1_arquivo.py` verifica integridade e critério objetivo. Tempos e
contagens históricos estão em [DESEMPENHO.md](DESEMPENHO.md).

## Busca em espaço de estados

`busca/solver.py`: callbacks recebem estado e produzem `(ação, próximo)`;
`objetivo` devolve bool; `chave` devolve chave comparável e não None.
Pré-condição de terminação: espaço alcançável finito e geração finita de
sucessores. Grafo físico do mapa não é o espaço de estados: voltar ao
mesmo local com outra energia/pistas/portas é outro estado.

A AVL associa `chave → (chave_pai, acao, estado)`, evitando expansão repetida
e reconstruindo caminhos. Não se usa uma AVL só de vértices físicos.
Saída `ResultadoBusca` contém caminho, ordem de expansão, contadores,
fronteira, tempo, AVL e, na recursiva, rastro. Sem objetivo, encontrou=False.

### BFS

```text
marcar inicial na AVL com pai None; enfileirar inicial
enquanto fila não vazia:
  atualizar máximo da fila; retirar frente; registrar expansão
  se objetivo: reconstruir e parar
  para cada sucessor: contar gerado
    se inserir chave nova na AVL: enfileirar
    senão: contar repetido
```

Invariante: fronteira em camadas e uma entrada por chave; pai definido ao
enfileirar. Garante menor quantidade de ações em grafo de estados com
transições unitárias em termos de movimentos. Custos de energia variam;
não garante menor soma de custos. Objetivo inicial devolve caminho vazio
vitorioso; sem solução esgota fronteira.

### DFS iterativa

```text
empilhar (inicial,None,None)
enquanto pilha não vazia:
  retirar (estado,pai,acao)
  se AVL já contém chave: contar repetido; continuar
  inserir e registrar expansão
  se objetivo: reconstruir e parar
  materializar sucessores e percorrer ordem inversa
    contar gerado; se não visitado: empilhar (filho,chave_atual,acao)
```

Marca ao retirar para reproduzir o ramo da DFS recursiva; podem existir
duplicatas pendentes na pilha, descartadas posteriormente. Ordem inversa
preserva a prioridade original dos vizinhos. Não garante menor caminho/custo.

### DFS recursiva

```text
explorar(estado,pai,acao,profundidade):
  se inserir chave na AVL falhar: registrar caso_base_repetido; retornar None
  registrar chamada e expansão; atualizar profundidade máxima
  se objetivo: registrar caso_base_objetivo; retornar chave
  para cada sucessor:
    achado = explorar(filho,chave,acao,profundidade+1)
    se achado não é None: registrar retorno_sucesso; retornar achado
  registrar sem_saida; retornar None
```

Retorna chave ou None, testando explicitamente `is not None`. Casos-base:
repetido e objetivo. O primeiro sucesso propaga pela pilha; todos os filhos
sem saída causam backtracking. Espaço finito implica terminação abstrata,
mas o limite de recursão Python pode produzir RecursionError antes disso
em cenários maiores. O código não aumenta esse limite nem implementa timeout.

### Reconstrução e custo

Seguir pais na AVL do final ao inicial, acumular ações/estados e inverter:
O(L log V), espaço O(L). A AVL acrescenta log V ao custo usual de exploração:
O((V+E) log V), com callbacks/chaves constantes. Se o estado é objetivo
inicial, a expansão é constante; espaço/tempo crescem até o esgotamento no
pior caso. Memória BFS: índice/visita/fronteira O(V), além da materialização
de sucessores de um estado. DFS iterativa: limite conservador O(V+E), por
duplicatas pendentes. Recursiva: pilha de profundidade até V e rastro que
pode ter O(V+E) eventos, além de listas de sucessores mantidas nas chamadas.

Chaves reais acrescentam ordenação de pistas/portas e comparação de tuplas.
Na triagem, copiar/restaurar coleções e verificar objetivo também tem custo
dependente do número de evidências. Não transferir a fórmula simplificada
para cenários arbitrários sem contabilizar callbacks e materializações.

Testes: `test_solver.py` (ordem conhecida, ciclo, ótimos em movimentos,
estados distintos e AVL), `test_solver_recursivo.py` (rastro, árvore de
busca, métricas e comparação), `test_fase3_mapa.py` (aplicar soluções pelas
regras), `test_fase2_triagem.py` (mesmos métodos). Exemplos reais de uso:
`resolver_mapa(construir_mapa_veridia(), 'BFS')` e `fase2.resolver('DFS')`.

## Instrumentação e limites de interpretação

`estados_explorados` conta expansões; `estados_gerados` inclui sucessores
repetidos; fronteira é fila/pilha explícita ou profundidade recursiva.
A árvore AVL de índices difere da árvore pai/filho retornada por
`arvore_busca`. Na BFS a AVL pode ter mais estados que expansões ao parar
no objetivo, porque já marcou a fronteira. Contadores de repetidos das
estratégias têm momentos diferentes e não são intercambiáveis.

Tempos locais incluem instrumentação e não medem latência de usuário ou
capacidade de hospedagem. Busca de menor custo por Dijkstra ou A* não está
implementada neste projeto.
