# Referência estática dos módulos e APIs

Atualização: 08/12/2026. Gerada por `scripts/documentar_api.py` com `ast`.
Base de código: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`. Nenhum módulo do jogo foi executado.

Assinaturas preservam os parâmetros, defaults e retornos anotados no código.
Ausência de anotação não implica ausência de retorno. Exceções abaixo são
`raise` explícitos; chamadas podem propagar outras exceções. A lista de
testes decorre de imports diretos e é um ponto de navegação, não cobertura.
Contratos de domínio: [modelagem](MODELAGEM.md), [funcionalidades](FUNCIONALIDADES.md)
e [algoritmos](ALGORITMOS_E_ESTRUTURAS.md). Rotas/eventos: [arquitetura](ARQUITETURA.md).

## `veridia.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/__init__.py)

VERÍDIA — O Enigma da Urna.

Fundação técnica do EP "Urna Lógica" (Estruturas de Dados e Análise de
Algoritmos — Mestrado Profissional em Computação Aplicada, IPT).

Subpacotes:
- modelos:     entidades do domínio (registro, evidência, estado, mapa).
- dados:       geração reproduzível de registros e o mapa fictício de Verídia.
- estruturas:  fila, pilha, lista ligada, árvore AVL e grafo (implementação própria).
- algoritmos:  Bubble Sort, Merge Sort e Quick Sort com métricas.
- jogo:        regras do jogo (movimentos, coleta de pistas, vitória).
- busca:       motor de busca em espaço de estados (BFS e DFS) com AVL de visitados.
- interface:   ponto de entrada reservado para a futura interface NiceGUI.
- demos:       scripts de demonstração executáveis via ``python -m``.

Dependências declaradas: .

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_demos.py](../tests/test_demos.py), [tests/test_docente_estado.py](../tests/test_docente_estado.py), [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_fase2_triagem.py](../tests/test_fase2_triagem.py), [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py), [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py), [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py), [tests/test_fila_pilha.py](../tests/test_fila_pilha.py), [tests/test_grafo.py](../tests/test_grafo.py), [tests/test_inspecao.py](../tests/test_inspecao.py), [tests/test_interface_app.py](../tests/test_interface_app.py), [tests/test_interface_docente.py](../tests/test_interface_docente.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_lista_ligada.py](../tests/test_lista_ligada.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py), [tests/test_producao.py](../tests/test_producao.py), [tests/test_regras.py](../tests/test_regras.py), [tests/test_sessao.py](../tests/test_sessao.py), [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

## `veridia.algoritmos.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/__init__.py)

Algoritmos de ordenação implementados manualmente, com métricas.

Dependências declaradas: .

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

## `veridia.algoritmos.ordenacao`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py)

Bubble Sort, Merge Sort e Quick Sort implementados manualmente, com métricas.

Interface comum:
    ordenado, metricas = merge_sort(registros, chave=CRITERIOS["zona_secao_horario"])

- ``registros`` nunca é modificado: os algoritmos trabalham em uma CÓPIA
  rasa da lista (os registros são imutáveis, então só as referências mudam
  de lugar).
- ``chave`` é uma função registro -> valor comparável. Para chave composta
  basta devolver uma tupla, comparada lexicograficamente pelo Python:
  primeiro a zona; em empate, a seção; em novo empate, o horário.
- ``decrescente=True`` inverte o sentido.

Definição das métricas (iguais para os três algoritmos, para comparação justa):
- comparações: número de vezes que duas chaves são comparadas;
- movimentações: número de ESCRITAS de um elemento em uma posição de
  memória do algoritmo — vetor principal ou vetor auxiliar do Merge Sort
  (uma troca = 2 escritas; cada cópia para/do auxiliar = 1 escrita);
- tempo: segundos medidos com ``time.perf_counter`` (inclui o overhead da
  contagem, por isso serve para comparar os algoritmos entre si, não para
  comparar com ``sorted``).

Dependências declaradas: `__future__`, `dataclasses`, `time`, `typing`, `veridia.modelos.registro`.

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

#### `_identidade(x: Any) -> Any`

[Linhas 43–44](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L43-L44)

Exceções explícitas: nenhuma.
Retorno anotado: `Any`.
Expressões de retorno: `x`.

### Classe `MetricasOrdenacao` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `algoritmo: str`; `n: int = 0`; `comparacoes: int = 0`; `movimentacoes: int = 0`; `tempo_segundos: float = 0.0`.

### Classe `_Comparador` (sem base explícita)

Compara chaves contando as comparações.

#### `__init__(self, chave: FuncaoChave, decrescente: bool, metricas: MetricasOrdenacao) -> None`

[Linhas 59–62](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L59-L62)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.chave`, `self.decrescente`, `self.metricas`.

#### `menor(self, a: Any, b: Any) -> bool`

[Linhas 64–68](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L64-L68)

True se ``a`` deve vir estritamente antes de ``b``.

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `kb < ka if self.decrescente else ka < kb`.

#### `_executar(nome: str, dados: Sequence[T], chave: FuncaoChave | None, decrescente: bool, nucleo) -> tuple[list[T], MetricasOrdenacao]`

[Linhas 71–78](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L71-L78)

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[list[T], MetricasOrdenacao]`.
Expressões de retorno: `(vetor, metricas)`.

#### `_bubble(vetor: list, cmp: _Comparador, metricas: MetricasOrdenacao) -> None`

[Linhas 84–95](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L84-L95)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `bubble_sort(dados: Sequence[T], chave: FuncaoChave | None=None, decrescente: bool=False)`

[Linhas 98–99](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L98-L99)

Exceções explícitas: nenhuma.
Retorno anotado: não declarado; consultar implementação vinculada.
Expressões de retorno: `_executar('bubble_sort', dados, chave, decrescente, _bubble)`.

#### `_merge(vetor: list, cmp: _Comparador, metricas: MetricasOrdenacao) -> None`

[Linhas 105–138](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L105-L138)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `merge_sort(dados: Sequence[T], chave: FuncaoChave | None=None, decrescente: bool=False)`

[Linhas 141–142](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L141-L142)

Exceções explícitas: nenhuma.
Retorno anotado: não declarado; consultar implementação vinculada.
Expressões de retorno: `_executar('merge_sort', dados, chave, decrescente, _merge)`.

#### `_quick(vetor: list, cmp: _Comparador, metricas: MetricasOrdenacao) -> None`

[Linhas 160–197](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L160-L197)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Expressões de retorno: `j`.

#### `quick_sort(dados: Sequence[T], chave: FuncaoChave | None=None, decrescente: bool=False)`

[Linhas 200–201](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L200-L201)

Exceções explícitas: nenhuma.
Retorno anotado: não declarado; consultar implementação vinculada.
Expressões de retorno: `_executar('quick_sort', dados, chave, decrescente, _quick)`.

#### `ordenar_registros(registros: Sequence[RegistroVotacao], algoritmo: str='merge_sort', criterio: str='zona_secao_horario', decrescente: bool=False) -> tuple[list[RegistroVotacao], MetricasOrdenacao]`

[Linhas 207–218](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/algoritmos/ordenacao.py#L207-L218)

Atalho usado pelo jogo: escolhe algoritmo e critério pelo nome.

Exceções explícitas: `ValueError`.
Retorno anotado: `tuple[list[RegistroVotacao], MetricasOrdenacao]`.
Expressões de retorno: `ALGORITMOS[algoritmo](registros, chave=CRITERIOS[criterio], decrescente=decrescente)`.

## `veridia.busca.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/__init__.py)

Motor de busca em espaço de estados (BFS e DFS) com controle de visitados por AVL.

Dependências declaradas: .

Testes por import direto: [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

## `veridia.busca.solver`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py)

Motor de busca em espaço de estados: BFS (fila) e DFS (pilha).

O motor é GENÉRICO: recebe um estado inicial e três funções —
``sucessores(estado)``, ``objetivo(estado)`` e ``chave(estado)`` — e não sabe
nada sobre mapas ou pistas. Assim ele poderá ser reaproveitado nas fases
3, 4 e 5 com outras regras. ``resolver_mapa`` liga o motor às regras de
``veridia.jogo.regras``.

Controle de visitados com ÁRVORE AVL:
    chave canônica do estado  →  (chave do estado pai, ação que levou até ele, estado)

A mesma AVL serve para duas coisas:
1. impedir que um estado já visto seja processado de novo (busca O(log V));
2. reconstruir o caminho, seguindo os ponteiros de pai até o estado inicial.

Complexidade (V = estados alcançáveis, E = transições entre eles):
    BFS e DFS visitam cada estado no máximo uma vez → O(V + E) expansões,
    cada uma com consulta/inserção na AVL O(log V): O((V + E) log V) no total.

Três buscas estão disponíveis:
- ``busca_largura``                BFS com a Fila do projeto;
- ``busca_profundidade``           DFS iterativa com a Pilha do projeto;
- ``busca_profundidade_recursiva`` DFS recursiva (demonstração de recursão).
As duas DFS visitam os estados exatamente na mesma ordem.

Dependências declaradas: `__future__`, `dataclasses`, `time`, `typing`, `veridia.estruturas.arvore_avl`, `veridia.estruturas.fila`, `veridia.estruturas.pilha`, `veridia.jogo`, `veridia.modelos.mapa`.

Testes por import direto: [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

### Classe `ResultadoBusca` (Generic[E, A])

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `algoritmo: str`; `encontrou: bool`; `estado_final: E | None = None`; `acoes: list[A] = field(default_factory=list)`; `estados_caminho: list[E] = field(default_factory=list)`; `ordem_visita: list[E] = field(default_factory=list)`; `estados_explorados: int = 0`; `estados_gerados: int = 0`; `repetidos_descartados: int = 0`; `visitados: ArvoreAVL | None = None`; `tempo_segundos: float = 0.0`; `tamanho_max_fronteira: int = 0`; `rastro_recursao: list['PassoRecursao'] = field(default_factory=list)`.

#### `comprimento(self) -> int`

[Linhas 62–63](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L62-L63)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `len(self.acoes)`.

#### `custo_caminho(self) -> int`

[Linhas 66–68](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L66-L68)

Soma dos custos das ações (energia consumida no mapa). Ação sem ``custo`` vale 1.

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `sum((getattr(acao, 'custo', 1) for acao in self.acoes))`.

#### `arvore_busca(self) -> list[tuple[Any, Any, Any]]`

[Linhas 70–83](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L70-L83)

Relações pai -> filho da árvore de busca: lista de (chave_pai, chave_filho, ação).

Derivada da AVL de visitados (cada estado guarda seu pai), sem memória
extra durante a busca. A raiz (estado inicial) não tem pai e não
aparece como filho. Ordem: crescente pela chave do filho.

Exceções explícitas: nenhuma.
Retorno anotado: `list[tuple[Any, Any, Any]]`.
Expressões de retorno: `[(chave_pai, chave_filho, acao) for chave_filho, (chave_pai, acao, _estado) in self.visitados.em_ordem() if chave_pai is not None]`; `[]`.

### Classe `PassoRecursao` (sem base explícita)

Um evento do rastreamento da DFS recursiva.

Eventos:
  "chamada"            entrou em explorar(estado) pela primeira vez;
  "caso_base_repetido" estado já visitado: retorna fracasso sem expandir;
  "caso_base_objetivo" estado é objetivo: retorna sucesso;
  "retorno_sucesso"    um filho achou o objetivo: propaga o sucesso para cima;
  "sem_saida"          todos os filhos falharam: retorna fracasso (backtracking).

Campos declarados: `profundidade: int`; `evento: str`; `estado: Any`.

#### `_reconstruir_caminho(visitados: ArvoreAVL, chave_final: Any) -> tuple[list, list]`

[Linhas 103–116](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L103-L116)

Segue os ponteiros de pai na AVL, do estado final até o inicial. O(L log V).

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[list, list]`.
Expressões de retorno: `(acoes, estados)`.

#### `busca_largura(inicial: E, sucessores: FuncaoSucessores, objetivo: Callable[[E], bool], chave: Callable[[E], Any]=lambda e: e.chave()) -> ResultadoBusca`

[Linhas 119–157](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L119-L157)

BFS: explora em camadas usando FILA. Encontra o caminho com MENOS AÇÕES.

O estado é marcado como visitado ao ENTRAR na fila, para que nunca haja
duas cópias do mesmo estado na fronteira.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoBusca`.
Expressões de retorno: `resultado`.

#### `busca_profundidade(inicial: E, sucessores: FuncaoSucessores, objetivo: Callable[[E], bool], chave: Callable[[E], Any]=lambda e: e.chave()) -> ResultadoBusca`

[Linhas 160–203](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L160-L203)

DFS iterativa com PILHA. Encontra UM caminho (não necessariamente o mais curto).

A pilha guarda trios (estado, chave do pai, ação). O estado só é marcado
como visitado ao SAIR da pilha — isso reproduz a ordem da DFS recursiva e
garante que o pai registrado é o do ramo que realmente o expandiu.
Sucessores são empilhados em ordem inversa para que o primeiro vizinho
da lista de adjacência seja explorado primeiro.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoBusca`.
Expressões de retorno: `resultado`.

#### `busca_profundidade_recursiva(inicial: E, sucessores: FuncaoSucessores, objetivo: Callable[[E], bool], chave: Callable[[E], Any]=lambda e: e.chave()) -> ResultadoBusca`

[Linhas 206–269](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L206-L269)

DFS RECURSIVA — demonstração explícita de recursão.

A função interna ``explorar(estado)`` resolve o problema "existe caminho
deste estado até um objetivo?" reduzindo-o ao MESMO problema para cada
sucessor:

- CASO-BASE 1 (repetido): o estado já está na AVL -> devolve fracasso sem
  expandir. Cada chamada que passa daqui insere um estado NOVO; como o
  espaço de estados é finito, a recursão sempre termina.
- CASO-BASE 2 (objetivo): o estado satisfaz ``objetivo`` -> devolve sucesso.
- PASSO RECURSIVO (redução): chama ``explorar`` para cada sucessor.
- CONDIÇÃO DE RETORNO: o primeiro sucessor que devolve sucesso faz a
  chamada atual devolver sucesso imediatamente (propagação até a raiz).
  Se todos falharem, devolve fracasso e a chamada anterior tenta o
  próximo irmão (backtracking).

A pilha de chamadas do Python faz o papel da Pilha explícita da DFS
iterativa; por isso as duas visitam os estados na MESMA ordem.
``tamanho_max_fronteira`` registra a profundidade máxima da recursão e
``rastro_recursao`` cada chamada/retorno, para demonstrar o rastreamento.
Limite prático: a profundidade não pode passar do limite de recursão do
Python (~1000), folgado para os mapas do jogo (cerca de 20 níveis).

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoBusca`.

#### `resolver_mapa(mapa: Mapa, algoritmo: str='BFS', inicial=None) -> ResultadoBusca`

[Linhas 279–292](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/busca/solver.py#L279-L292)

Resolve uma fase usando as MESMAS regras do modo manual.

``algoritmo``: "BFS", "DFS" (iterativa) ou "DFS_RECURSIVA".

Exceções explícitas: `ValueError`.
Retorno anotado: `ResultadoBusca`.
Expressões de retorno: `BUSCAS[algoritmo.upper()](inicial, sucessores=lambda estado: regras.gerar_sucessores(mapa, estado), objetivo=lambda estado: regras.verificar_vitoria(mapa, estado))`.

## `veridia.dados.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/__init__.py)

Dados fictícios: geração de registros com seed fixa e mapa de Verídia.

Dependências declaradas: .

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py), [tests/test_regras.py](../tests/test_regras.py), [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

## `veridia.dados.gerador_registros`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/gerador_registros.py)

Geração reproduzível de registros de votação FICTÍCIOS.

Usa ``random.Random(seed)`` — um gerador próprio, isolado do estado global
do módulo ``random`` — para que a mesma seed produza sempre os mesmos
registros, em qualquer máquina e em qualquer ordem de execução dos testes.

Dependências declaradas: `__future__`, `datetime`, `random`, `veridia.modelos.registro`.

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

#### `_segundos(horario: time) -> int`

[Linhas 27–28](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/gerador_registros.py#L27-L28)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `horario.hour * 3600 + horario.minute * 60 + horario.second`.

#### `gerar_registros(quantidade: int, seed: int=SEED_PADRAO, num_zonas: int=5, secoes_por_zona: int=4) -> list[RegistroVotacao]`

[Linhas 31–62](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/gerador_registros.py#L31-L62)

Gera ``quantidade`` registros com IDs únicos (R00001, R00002, ...).

Os registros são produzidos em ordem de ID, e não ordenados por zona,
seção ou horário — servindo de entrada para os algoritmos de ordenação.

Exceções explícitas: `ValueError`.
Retorno anotado: `list[RegistroVotacao]`.
Expressões de retorno: `registros`.

## `veridia.dados.mapa_veridia`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/mapa_veridia.py)

Mapa fictício de Verídia usado na fundação técnica.

9 locais e 12 conexões, com bifurcações (Praça, Escola, Mercado, Ponte),
caminhos alternativos até o Tribunal e quatro PORTAS condicionadas a pistas:

    PRACA      — BIBLIOTECA, ESCOLA, MERCADO
    BIBLIOTECA — CARTORIO
    ESCOLA     — CARTORIO, ARQUIVO [porta_arquivo: lacre_rompido]
    MERCADO    — TORRE, PONTE
    TORRE      — PONTE
    ARQUIVO    — PONTE [passagem_ponte: lacre_rompido]
    PONTE      — TRIBUNAL [portao_tribunal: log_urna + registro_horario]
    CARTORIO   — TRIBUNAL [porta_lateral: ata_secao + log_urna + registro_horario]

Para vencer, o jogador precisa chegar ao Tribunal com as pistas
``ata_secao``, ``log_urna`` e ``registro_horario``. O ``lacre_rompido`` não é
exigido na vitória, mas é necessário para entrar no Arquivo (pelas duas
portas). O ``testemunho_feirante`` é uma pista irrelevante (distrator), que
cria estados na mesma posição com conjuntos de pistas diferentes.

Nenhum caminho de solução está codificado aqui: a solução é encontrada pelo
motor de busca a partir das regras.

Dependências declaradas: `__future__`, `veridia.estruturas.grafo`, `veridia.modelos.evidencia`, `veridia.modelos.mapa`.

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_regras.py](../tests/test_regras.py), [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

#### `construir_mapa_veridia(energia_inicial: int=ENERGIA_INICIAL_VERIDIA) -> Mapa`

[Linhas 34–94](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/dados/mapa_veridia.py#L34-L94)

Exceções explícitas: nenhuma.
Retorno anotado: `Mapa`.

## `veridia.demos.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/__init__.py)

Demonstrações em linha de comando (sem interface gráfica).

Dependências declaradas: .

Testes por import direto: [tests/test_demos.py](../tests/test_demos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

## `veridia.demos.demo_busca`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_busca.py)

Demonstração em terminal: o desafio de Verídia resolvido por BFS e por DFS.

Execução (com a .venv do projeto ativada, na pasta do projeto):
    python -m veridia.demos.demo_busca
    python -m veridia.demos.demo_busca --energia 14     # cenário sem solução

Mostra, para cada algoritmo: caminho encontrado, estados explorados,
repetidos descartados pela AVL, tamanho/altura da AVL e as primeiras
entradas da ordem de visita. No fim, demonstra a AVL distinguindo estados
na mesma posição com pistas diferentes e reconhecendo estados equivalentes.

Dependências declaradas: `__future__`, `argparse`, `math`, `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.estruturas.arvore_avl`, `veridia.jogo`, `veridia.modelos.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `descrever(resultado: ResultadoBusca, mostrar_visitas: int=8) -> str`

[Linhas 25–46](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_busca.py#L25-L46)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `'\n'.join(linhas)`.

#### `demonstrar_avl_de_estados() -> str`

[Linhas 49–62](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_busca.py#L49-L62)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.

#### `main(argv: list[str] | None=None) -> None`

[Linhas 65–78](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_busca.py#L65-L78)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.demos.demo_fases`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_fases.py)

Demonstração em terminal das cinco fases jogadas pela sessão.

Execução (com a .venv do projeto ativada, na pasta do projeto):
    python -m veridia.demos.demo_fases

Joga a partida inteira usando somente ações válidas da sessão — incluindo
alguns erros propositais para mostrar o feedback e o DESFAZER. As sequências
das fases 2 e 3 são descobertas pelo solver (nada é codificado), e a
classificação da Fase 4 é respondida consultando a própria AVL. Ao final,
imprime o relatório da auditoria e um trecho do rastro da DFS recursiva.

Dependências declaradas: `__future__`, `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.fases.base`, `veridia.jogo.sessao`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_mostrar(rotulo: str, resultado: ResultadoAcao) -> None`

[Linhas 21–23](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_fases.py#L21-L23)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `main() -> None`

[Linhas 26–80](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/demo_fases.py#L26-L80)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.demos.experimento_ordenacao`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/experimento_ordenacao.py)

Experimento reproduzível: Bubble x Merge x Quick em registros fictícios.

Execução (com a .venv do projeto ativada, na pasta do projeto):
    python -m veridia.demos.experimento_ordenacao
    python -m veridia.demos.experimento_ordenacao --tamanhos 100 500 1000 --seed 2026

Para cada tamanho n e cada cenário de entrada (aleatório, já ordenado,
ordem inversa), ordena pela chave composta (zona, seção, horário) e imprime
comparações, movimentações e tempo. Também confere que os três algoritmos
produzem a mesma sequência de chaves.

Dependências declaradas: `__future__`, `argparse`, `veridia.algoritmos.ordenacao`, `veridia.dados.gerador_registros`.

Testes por import direto: [tests/test_ordenacao.py](../tests/test_ordenacao.py).

#### `preparar_entrada(n: int, cenario: str, seed: int) -> list`

[Linhas 23–32](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/experimento_ordenacao.py#L23-L32)

Exceções explícitas: `ValueError`.
Retorno anotado: `list`.
Expressões de retorno: `registros`; `sorted(registros, key=chave)`; `sorted(registros, key=chave, reverse=True)`.

#### `executar_experimento(tamanhos: list[int], seed: int=SEED_PADRAO) -> list[tuple[str, MetricasOrdenacao]]`

[Linhas 35–47](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/experimento_ordenacao.py#L35-L47)

Exceções explícitas: `AssertionError`.
Retorno anotado: `list[tuple[str, MetricasOrdenacao]]`.
Expressões de retorno: `resultados`.

#### `formatar_tabela(resultados: list[tuple[str, MetricasOrdenacao]]) -> str`

[Linhas 50–57](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/experimento_ordenacao.py#L50-L57)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `'\n'.join(linhas)`.

#### `main(argv: list[str] | None=None) -> None`

[Linhas 60–67](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/demos/experimento_ordenacao.py#L60-L67)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.estruturas.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/__init__.py)

Estruturas de dados implementadas manualmente para o jogo.

Dependências declaradas: `veridia.estruturas.erros`.

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_fila_pilha.py](../tests/test_fila_pilha.py), [tests/test_grafo.py](../tests/test_grafo.py), [tests/test_lista_ligada.py](../tests/test_lista_ligada.py).

## `veridia.estruturas.arvore_avl`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py)

Árvore AVL (árvore binária de busca autobalanceada).

Cada nó guarda uma CHAVE única e comparável (por exemplo, a chave canônica
de um ``EstadoJogo`` ou o id de uma ``Evidencia``) e um VALOR associado.

Invariante AVL: para todo nó, |altura(esq) - altura(dir)| <= 1.
Garante altura O(log n), logo busca e inserção O(log n) no pior caso —
diferente de uma BST comum, que degenera em lista (O(n)) quando as chaves
chegam ordenadas.

Convenções:
- altura de árvore vazia = 0; altura de uma folha = 1.
- fator de balanceamento = altura(esquerda) - altura(direita).
  fator > 1  → pesada à esquerda; fator < -1 → pesada à direita.

Casos de rebalanceamento após inserção no nó desbalanceado ``z``:
- Esquerda-Esquerda (LL): rotação simples à direita em z.
- Direita-Direita  (RR): rotação simples à esquerda em z.
- Esquerda-Direita (LR): rotação à esquerda no filho esquerdo, depois à direita em z.
- Direita-Esquerda (RL): rotação à direita no filho direito, depois à esquerda em z.

Dependências declaradas: `__future__`, `typing`, `veridia.estruturas.pilha`.

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py).

### Classe `NoAVL` (Generic[K, V])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, chave: K, valor: V) -> None`

[Linhas 36–41](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L36-L41)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.altura`, `self.chave`, `self.valor`.

### Classe `ArvoreAVL` (Generic[K, V])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self) -> None`

[Linhas 45–49](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L45-L49)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._tamanho`.

#### `altura_no(no: NoAVL | None) -> int`

[Linhas 55–56](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L55-L56)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `0 if no is None else no.altura`.

#### `altura(self) -> int`

[Linhas 58–60](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L58-L60)

Altura da árvore inteira. O(1) (fica armazenada na raiz).

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self.altura_no(self.raiz)`.

#### `fator_balanceamento(cls, no: NoAVL | None) -> int`

[Linhas 63–66](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L63-L66)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `0`; `cls.altura_no(no.esquerda) - cls.altura_no(no.direita)`.

#### `_atualizar_altura(cls, no: NoAVL) -> None`

[Linhas 69–70](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L69-L70)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `rotacionar_direita(self, z: NoAVL[K, V]) -> NoAVL[K, V]`

[Linhas 75–93](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L75-L93)

Rotação simples à direita.

    z               y
   / \            / \
  y   T4   →     x    z
 / \                / \
x   T3             T3  T4

Exceções explícitas: `ValueError`.
Retorno anotado: `NoAVL[K, V]`.
Expressões de retorno: `y`.

#### `rotacionar_esquerda(self, z: NoAVL[K, V]) -> NoAVL[K, V]`

[Linhas 95–106](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L95-L106)

Rotação simples à esquerda (espelho da rotação à direita).

Exceções explícitas: `ValueError`.
Retorno anotado: `NoAVL[K, V]`.
Expressões de retorno: `y`.

#### `rotacionar_esquerda_direita(self, z: NoAVL[K, V]) -> NoAVL[K, V]`

[Linhas 108–113](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L108-L113)

Rotação dupla (caso LR): esquerda no filho esquerdo, depois direita em z.

Exceções explícitas: nenhuma.
Retorno anotado: `NoAVL[K, V]`.
Expressões de retorno: `self.rotacionar_direita(z)`.

#### `rotacionar_direita_esquerda(self, z: NoAVL[K, V]) -> NoAVL[K, V]`

[Linhas 115–120](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L115-L120)

Rotação dupla (caso RL): direita no filho direito, depois esquerda em z.

Exceções explícitas: nenhuma.
Retorno anotado: `NoAVL[K, V]`.
Expressões de retorno: `self.rotacionar_esquerda(z)`.

#### `_rebalancear(self, no: NoAVL[K, V]) -> NoAVL[K, V]`

[Linhas 122–133](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L122-L133)

Exceções explícitas: nenhuma.
Retorno anotado: `NoAVL[K, V]`.

#### `inserir(self, chave: K, valor: Any=None) -> bool`

[Linhas 138–150](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L138-L150)

Insere ``chave`` com ``valor``. O(log n).

Retorna True se inseriu e False se a chave já existia (chaves são
únicas: o valor existente NÃO é sobrescrito).

Exceções explícitas: `ValueError`.
Retorno anotado: `bool`.
Atribuições em atributos da instância: `self._inseriu`, `self.raiz`.
Expressões de retorno: `self._inseriu`.

#### `_inserir(self, no: NoAVL[K, V] | None, chave: K, valor: Any) -> NoAVL[K, V]`

[Linhas 152–162](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L152-L162)

Exceções explícitas: nenhuma.
Retorno anotado: `NoAVL[K, V]`.
Atribuições em atributos da instância: `self._inseriu`.
Expressões de retorno: `NoAVL(chave, valor)`; `no`; `self._rebalancear(no)`.

#### `_buscar_no(self, chave: K) -> NoAVL[K, V] | None`

[Linhas 164–173](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L164-L173)

Exceções explícitas: nenhuma.
Retorno anotado: `NoAVL[K, V] | None`.
Expressões de retorno: `None`; `atual`.

#### `contem(self, chave: K) -> bool`

[Linhas 175–177](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L175-L177)

True se a chave está na árvore. O(log n).

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._buscar_no(chave) is not None`.

#### `buscar(self, chave: K) -> V`

[Linhas 179–184](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L179-L184)

Valor associado à chave. O(log n). KeyError se não existir.

Exceções explícitas: `KeyError`.
Retorno anotado: `V`.
Expressões de retorno: `no.valor`.

#### `__contains__(self, chave: object) -> bool`

[Linhas 186–187](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L186-L187)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.contem(chave)`.

#### `__len__(self) -> int`

[Linhas 189–190](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L189-L190)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._tamanho`.

#### `esta_vazia(self) -> bool`

[Linhas 192–193](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L192-L193)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._tamanho == 0`.

#### `em_ordem(self) -> Iterator[tuple[K, V]]`

[Linhas 198–208](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L198-L208)

Percurso em ordem (chaves crescentes), iterativo com a Pilha do projeto.

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[tuple[K, V]]`.

#### `chaves(self) -> list[K]`

[Linhas 210–211](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L210-L211)

Exceções explícitas: nenhuma.
Retorno anotado: `list[K]`.
Expressões de retorno: `[chave for chave, _ in self.em_ordem()]`.

#### `esta_balanceada(self) -> bool`

[Linhas 213–236](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/arvore_avl.py#L213-L236)

Verifica (do zero) a propriedade AVL, a ordenação e as alturas armazenadas.

Exceções explícitas: `AssertionError`.
Retorno anotado: `bool`.

## `veridia.estruturas.erros`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/erros.py)

Exceções compartilhadas pelas estruturas de dados.

Dependências declaradas: .

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

### Classe `EstruturaVaziaError` (IndexError)

Operação de leitura/remoção solicitada em uma estrutura vazia.

## `veridia.estruturas.fila`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py)

Fila FIFO (primeiro a entrar, primeiro a sair).

Implementada com nós encadeados e ponteiros para início e fim, de modo que
enfileirar e desenfileirar custam O(1). (Usar ``list.pop(0)`` do Python
custaria O(n), pois desloca todos os elementos.)

No jogo, a fila é a fronteira da Busca em Largura (BFS).

Dependências declaradas: `__future__`, `typing`, `veridia.estruturas.erros`.

Testes por import direto: [tests/test_fila_pilha.py](../tests/test_fila_pilha.py).

### Classe `_No` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, valor: T) -> None`

[Linhas 22–24](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L22-L24)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.valor`.

### Classe `Fila` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self) -> None`

[Linhas 28–31](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L28-L31)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._tamanho`.

#### `enfileirar(self, valor: T) -> None`

[Linhas 33–41](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L33-L41)

enqueue: insere no fim. O(1).

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._fim`, `self._fim.proximo`, `self._inicio`.

#### `desenfileirar(self) -> T`

[Linhas 43–52](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L43-L52)

dequeue: remove e devolve o elemento do início. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Atribuições em atributos da instância: `self._fim`, `self._inicio`.
Expressões de retorno: `no.valor`.

#### `frente(self) -> T`

[Linhas 54–58](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L54-L58)

front/peek: consulta o início sem remover. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `self._inicio.valor`.

#### `esta_vazia(self) -> bool`

[Linhas 60–62](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L60-L62)

isEmpty. O(1).

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._tamanho == 0`.

#### `__len__(self) -> int`

[Linhas 64–65](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L64-L65)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._tamanho`.

#### `__iter__(self) -> Iterator[T]`

[Linhas 67–71](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L67-L71)

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[T]`.

#### `__repr__(self) -> str`

[Linhas 73–74](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/fila.py#L73-L74)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `f'Fila({list(self)!r})'`.

## `veridia.estruturas.grafo`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py)

Grafo representado por lista de adjacência.

Para cada vértice guardamos uma ``ListaLigada`` com as arestas que saem dele.
Vantagens sobre a matriz de adjacência para o mapa do jogo (grafo esparso):
- memória O(V + E) em vez de O(V²);
- percorrer os vizinhos de v custa O(grau(v)), que é exatamente o que BFS e
  DFS fazem a cada expansão; no total, O(V + E).

Cada aresta pode ter uma PORTA, que exige um conjunto de pistas para ser
aberta. Conexões bidirecionais compartilham o mesmo id de porta: abrir em um
sentido abre nos dois.

Dependências declaradas: `__future__`, `dataclasses`, `typing`, `veridia.estruturas.lista_ligada`.

Testes por import direto: [tests/test_grafo.py](../tests/test_grafo.py).

### Classe `Aresta` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `origem: str`; `destino: str`; `custo: int = 1`; `porta: str | None = None`; `pistas_exigidas: frozenset[str] = field(default_factory=frozenset)`.

#### `__post_init__(self) -> None`

[Linhas 30–31](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L30-L31)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `condicionada(self) -> bool`

[Linhas 34–35](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L34-L35)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.porta is not None`.

### Classe `Grafo` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self) -> None`

[Linhas 39–41](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L39-L41)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._num_conexoes`.

#### `adicionar_vertice(self, vertice: str) -> None`

[Linhas 43–46](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L43-L46)

Exceções explícitas: `ValueError`.
Retorno anotado: `None`.

#### `adicionar_aresta(self, origem: str, destino: str, custo: int=1, porta: str | None=None, pistas_exigidas: frozenset[str] | set[str]=frozenset(), bidirecional: bool=True) -> None`

[Linhas 48–74](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L48-L74)

Exceções explícitas: `KeyError`, `ValueError`.
Retorno anotado: `None`.

#### `vizinhos(self, vertice: str) -> Iterator[Aresta]`

[Linhas 76–80](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L76-L80)

Arestas que saem de ``vertice``, na ordem de inserção. O(grau).

Exceções explícitas: `KeyError`.
Retorno anotado: `Iterator[Aresta]`.
Expressões de retorno: `iter(self._adjacencia[vertice])`.

#### `aresta(self, origem: str, destino: str) -> Aresta | None`

[Linhas 82–85](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L82-L85)

Exceções explícitas: nenhuma.
Retorno anotado: `Aresta | None`.
Expressões de retorno: `None`; `self._adjacencia[origem].buscar_por(lambda a: a.destino == destino)`.

#### `existe_aresta(self, origem: str, destino: str) -> bool`

[Linhas 87–88](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L87-L88)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.aresta(origem, destino) is not None`.

#### `contem_vertice(self, vertice: str) -> bool`

[Linhas 90–91](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L90-L91)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `vertice in self._adjacencia`.

#### `vertices(self) -> list[str]`

[Linhas 93–94](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L93-L94)

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `list(self._adjacencia)`.

#### `grau(self, vertice: str) -> int`

[Linhas 96–97](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L96-L97)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `len(self._adjacencia[vertice])`.

#### `num_vertices(self) -> int`

[Linhas 100–101](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L100-L101)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `len(self._adjacencia)`.

#### `num_conexoes(self) -> int`

[Linhas 104–106](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/grafo.py#L104-L106)

Conexões cadastradas (uma bidirecional conta uma vez).

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._num_conexoes`.

## `veridia.estruturas.lista_ligada`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py)

Lista duplamente ligada.

Escolha: DUPLAMENTE ligada. Cada nó guarda referência ao anterior e ao
próximo, e a lista mantém ponteiros para início e fim. Com isso:

- inserir/remover no início ou no fim custa O(1) (na simplesmente ligada,
  remover no fim custaria O(n), pois seria preciso achar o penúltimo nó);
- o percurso pode ser feito nos dois sentidos (útil para "voltar" no
  histórico de ações do jogador).

O custo é um ponteiro extra por nó, irrelevante para o tamanho do jogo.

No jogo, a lista ligada é usada como lista de adjacência do grafo e pode
servir para o histórico de ações e o inventário de evidências.

Dependências declaradas: `__future__`, `typing`, `veridia.estruturas.erros`.

Testes por import direto: [tests/test_lista_ligada.py](../tests/test_lista_ligada.py).

### Classe `_No` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, valor: T) -> None`

[Linhas 29–32](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L29-L32)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.valor`.

### Classe `ListaLigada` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, valores: Any=None) -> None`

[Linhas 36–42](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L36-L42)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._tamanho`.

#### `__len__(self) -> int`

[Linhas 45–46](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L45-L46)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._tamanho`.

#### `esta_vazia(self) -> bool`

[Linhas 48–49](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L48-L49)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._tamanho == 0`.

#### `primeiro(self) -> T`

[Linhas 51–55](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L51-L55)

Valor do início. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `self._inicio.valor`.

#### `ultimo(self) -> T`

[Linhas 57–61](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L57-L61)

Valor do fim. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `self._fim.valor`.

#### `buscar(self, valor: T) -> int`

[Linhas 63–68](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L63-L68)

Índice da primeira ocorrência de ``valor`` ou -1. O(n).

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `-1`; `indice`.

#### `buscar_por(self, predicado: Callable[[T], bool]) -> T | None`

[Linhas 70–75](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L70-L75)

Primeiro valor que satisfaz ``predicado`` ou None. O(n).

Exceções explícitas: nenhuma.
Retorno anotado: `T | None`.
Expressões de retorno: `None`; `atual`.

#### `__contains__(self, valor: object) -> bool`

[Linhas 77–78](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L77-L78)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.buscar(valor) != -1`.

#### `obter(self, indice: int) -> T`

[Linhas 80–81](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L80-L81)

Exceções explícitas: nenhuma.
Retorno anotado: `T`.
Expressões de retorno: `self._no_em(indice).valor`.

#### `percorrer(self) -> Iterator[T]`

[Linhas 84–89](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L84-L89)

Percorre do início ao fim. O(n).

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[T]`.

#### `percorrer_reverso(self) -> Iterator[T]`

[Linhas 91–96](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L91-L96)

Percorre do fim ao início. O(n).

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[T]`.

#### `__iter__(self) -> Iterator[T]`

[Linhas 98–99](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L98-L99)

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[T]`.
Expressões de retorno: `self.percorrer()`.

#### `para_lista(self) -> list[T]`

[Linhas 101–102](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L101-L102)

Exceções explícitas: nenhuma.
Retorno anotado: `list[T]`.
Expressões de retorno: `list(self.percorrer())`.

#### `__repr__(self) -> str`

[Linhas 104–105](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L104-L105)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `f'ListaLigada({self.para_lista()!r})'`.

#### `inserir_inicio(self, valor: T) -> None`

[Linhas 108–116](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L108-L116)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._fim`, `self._inicio`, `self._inicio.anterior`.

#### `inserir_fim(self, valor: T) -> None`

[Linhas 118–126](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L118-L126)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._fim`, `self._fim.proximo`, `self._inicio`.

#### `inserir_em(self, indice: int, valor: T) -> None`

[Linhas 128–145](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L128-L145)

Insere de modo que ``valor`` passe a ocupar ``indice`` (0..len).

Exceções explícitas: `IndexError`.
Retorno anotado: `None`.

#### `remover_inicio(self) -> T`

[Linhas 148–153](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L148-L153)

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `no.valor`.

#### `remover_fim(self) -> T`

[Linhas 155–160](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L155-L160)

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `no.valor`.

#### `remover(self, valor: T) -> bool`

[Linhas 162–170](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L162-L170)

Remove a primeira ocorrência de ``valor``. Retorna False se não existir.

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `False`; `True`.

#### `remover_em(self, indice: int) -> T`

[Linhas 172–175](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L172-L175)

Exceções explícitas: nenhuma.
Retorno anotado: `T`.
Expressões de retorno: `no.valor`.

#### `_no_em(self, indice: int) -> _No[T]`

[Linhas 178–191](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L178-L191)

Exceções explícitas: `IndexError`.
Retorno anotado: `_No[T]`.
Expressões de retorno: `atual`.

#### `_desligar(self, no: _No[T]) -> None`

[Linhas 193–203](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/lista_ligada.py#L193-L203)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._fim`, `self._inicio`.

## `veridia.estruturas.pilha`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py)

Pilha LIFO (último a entrar, primeiro a sair).

Implementada com nós encadeados: o topo é o primeiro nó. Empilhar e
desempilhar custam O(1).

No jogo, a pilha é a fronteira da Busca em Profundidade (DFS) e pode ser
usada para "desfazer" a última ação no modo manual.

Dependências declaradas: `__future__`, `typing`, `veridia.estruturas.erros`.

Testes por import direto: [tests/test_fila_pilha.py](../tests/test_fila_pilha.py).

### Classe `_No` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, valor: T, abaixo: '_No[T] | None') -> None`

[Linhas 22–24](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L22-L24)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.abaixo`, `self.valor`.

### Classe `Pilha` (Generic[T])

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self) -> None`

[Linhas 28–30](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L28-L30)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._tamanho`.

#### `empilhar(self, valor: T) -> None`

[Linhas 32–35](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L32-L35)

push. O(1).

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._topo`.

#### `desempilhar(self) -> T`

[Linhas 37–44](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L37-L44)

pop: remove e devolve o topo. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Atribuições em atributos da instância: `self._topo`.
Expressões de retorno: `no.valor`.

#### `topo(self) -> T`

[Linhas 46–50](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L46-L50)

peek/top: consulta o topo sem remover. O(1).

Exceções explícitas: `EstruturaVaziaError`.
Retorno anotado: `T`.
Expressões de retorno: `self._topo.valor`.

#### `esta_vazia(self) -> bool`

[Linhas 52–54](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L52-L54)

isEmpty. O(1).

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._tamanho == 0`.

#### `__len__(self) -> int`

[Linhas 56–57](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L56-L57)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._tamanho`.

#### `__iter__(self) -> Iterator[T]`

[Linhas 59–64](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L59-L64)

Percorre do topo para a base.

Exceções explícitas: nenhuma.
Retorno anotado: `Iterator[T]`.

#### `__repr__(self) -> str`

[Linhas 66–67](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/estruturas/pilha.py#L66-L67)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `f'Pilha(topo→base {list(self)!r})'`.

## `veridia.fases.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/__init__.py)

As cinco fases de Verídia (lógica dos enigmas, sem interface).

1. fase1_arquivo   — O Arquivo Embaralhado   (ordenação de registros)
2. fase2_triagem   — A Central de Triagem    (fila, pilha, lista ligada, desfazer)
3. fase3_mapa      — O Mapa das Seções       (grafo, BFS/DFS, pistas e portas)
4. fase4_cofre     — O Cofre dos Estados     (AVL e estados repetidos)
5. fase5_auditoria — A Auditoria Final       (integração, solver, ordenação, métricas)

A progressão (selos, fase atual, histórico) fica em ``veridia.jogo.sessao``.

Dependências declaradas: `veridia.fases.base`.

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_fase2_triagem.py](../tests/test_fase2_triagem.py), [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py), [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py), [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py), [tests/test_interface_app.py](../tests/test_interface_app.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

## `veridia.fases.base`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py)

Contrato mínimo comum às cinco fases.

Cada fase é um CONTROLADOR em memória: guarda o progresso do enigma e expõe
ações (métodos) que devolvem um ``ResultadoAcao``. A interface futura
(NiceGUI) só precisa chamar essas ações e exibir ``mensagem`` e ``dados``.

Regras comuns:
- ação inválida → ``ResultadoAcao(sucesso=False, mensagem=explicação)`` e o
  estado da fase NÃO muda;
- ``reiniciar()`` volta a fase ao estado inicial sem afetar as outras fases;
- ``esta_concluida()`` é o objetivo verificável da fase (recalculado a
  partir do estado atual — não é um flag que se possa "forçar").

Dependências declaradas: `__future__`, `abc`, `dataclasses`, `typing`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

### Classe `ResultadoAcao` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `sucesso: bool`; `mensagem: str`; `dados: dict[str, Any] = field(default_factory=dict)`.

#### `ok(cls, mensagem: str, **dados: Any) -> 'ResultadoAcao'`

[Linhas 29–30](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py#L29-L30)

Exceções explícitas: nenhuma.
Retorno anotado: `'ResultadoAcao'`.
Expressões de retorno: `cls(True, mensagem, dados)`.

#### `falha(cls, mensagem: str, **dados: Any) -> 'ResultadoAcao'`

[Linhas 33–34](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py#L33-L34)

Exceções explícitas: nenhuma.
Retorno anotado: `'ResultadoAcao'`.
Expressões de retorno: `cls(False, mensagem, dados)`.

### Classe `Fase` (ABC)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `numero: int`; `titulo: str`; `objetivo: str`; `ACOES: tuple[str, ...] = ()`.

#### `reiniciar(self) -> None`

[Linhas 45–46](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py#L45-L46)

Volta ao estado inicial da fase.

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `esta_concluida(self) -> bool`

[Linhas 49–50](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py#L49-L50)

Objetivo verificável da fase.

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 53–54](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/base.py#L53-L54)

Retrato do estado atual em tipos simples (para exibição).

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

## `veridia.fases.fase1_arquivo`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py)

Fase 1 — O Arquivo Embaralhado (ordenação de registros).

Enigma: os registros de votação fictícios de Verídia chegaram embaralhados.
O jogador escolhe um algoritmo (Bubble, Merge ou Quick Sort) e um critério
de ordenação e executa a ordenação. A fase é concluída quando o resultado
está ordenado pela chave composta (zona, seção, horário) e nenhum registro
foi perdido, duplicado ou alterado.

A verificação NÃO compara com uma resposta guardada: ela confere, par a par,
se cada registro tem chave <= à do seguinte e se o conjunto de registros é
exatamente o do lote original (usando a árvore AVL para detectar ids
repetidos ou ausentes).

Dependências declaradas: `__future__`, `random`, `typing`, `veridia.algoritmos.ordenacao`, `veridia.dados.gerador_registros`, `veridia.estruturas.arvore_avl`, `veridia.fases.base`, `veridia.modelos.registro`.

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py).

#### `_formatar(chave: Any) -> str`

[Linhas 30–33](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L30-L33)

Chave legível: (5, 2, 08:13:51) em vez de (5, 2, datetime.time(8, 13, 51)).

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `'(' + ', '.join((str(p) for p in partes)) + ')'`.

#### `verificar_ordenacao(original: Sequence[RegistroVotacao], resultado: Sequence[RegistroVotacao], criterio: str=CRITERIO_OBJETIVO) -> list[str]`

[Linhas 36–75](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L36-L75)

Lista de inconsistências entre ``original`` e ``resultado`` (vazia = correto).

Confere: (1) mesma quantidade; (2) nenhum id duplicado, ausente ou
estranho; (3) registros não alterados; (4) ordem não decrescente pela chave.
Custo: O(n log n) pelas operações na AVL.

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `problemas`.

### Classe `FaseArquivoEmbaralhado` (Fase)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, quantidade: int=TAMANHO_LOTE_PADRAO, seed: int=SEED_PADRAO) -> None`

[Linhas 95–98](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L95-L98)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.quantidade`, `self.seed`.

#### `reiniciar(self) -> None`

[Linhas 101–105](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L101-L105)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `_limpar_execucao(self) -> None`

[Linhas 107–112](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L107-L112)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `esta_concluida(self) -> bool`

[Linhas 114–115](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L114-L115)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.resultado is not None and (not self.inconsistencias)`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 117–127](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L117-L127)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

#### `carregar_lote(self, registros: Sequence[RegistroVotacao]) -> ResultadoAcao`

[Linhas 130–140](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L130-L140)

Substitui o lote atual por outro (validado). Lote inválido não é carregado.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.lote`.
Expressões de retorno: `ResultadoAcao.falha('Lote vazio: nada para ordenar.')`; `ResultadoAcao.falha(f'Lote inválido ({len(erros)} problema(s)): {erros[0]}', erros=erros)`; `ResultadoAcao.ok(f'Lote com {len(registros)} registros carregado.')`.

#### `selecionar_algoritmo(self, nome: str) -> ResultadoAcao`

[Linhas 142–146](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L142-L146)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.algoritmo`.
Expressões de retorno: `ResultadoAcao.falha(f"Algoritmo desconhecido: {nome!r}. Opções: {', '.join(sorted(ALGORITMOS))}.")`; `ResultadoAcao.ok(f'Algoritmo selecionado: {nome}.')`.

#### `selecionar_criterio(self, nome: str) -> ResultadoAcao`

[Linhas 148–152](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L148-L152)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.criterio`.
Expressões de retorno: `ResultadoAcao.falha(f"Critério desconhecido: {nome!r}. Opções: {', '.join(sorted(CRITERIOS))}.")`; `ResultadoAcao.ok(f'Critério selecionado: {nome}.')`.

#### `executar_ordenacao(self) -> ResultadoAcao`

[Linhas 154–181](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L154-L181)

Ordena o lote com o algoritmo e critério escolhidos e verifica o objetivo.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.inconsistencias`.

#### `verificar(self) -> ResultadoAcao`

[Linhas 183–190](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L183-L190)

Reconfere o resultado atual (sem reordenar).

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Nenhuma ordenação executada ainda.')`; `ResultadoAcao.falha(f'{len(problemas)} inconsistência(s): {problemas[0]}', inconsistencias=problemas)`; `ResultadoAcao.ok('Ordenação conferida: ordem correta e nenhum registro perdido ou duplicado.')`.

#### `comparar_algoritmos(self) -> ResultadoAcao`

[Linhas 192–200](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase1_arquivo.py#L192-L200)

Roda os três algoritmos no lote atual pelo critério objetivo (não altera a fase).

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok('Comparação dos três algoritmos no lote atual.', tabela=tabela)`.

## `veridia.fases.fase2_triagem`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py)

Fase 2 — A Central de Triagem (fila, pilha, lista ligada e desfazer).

Seis evidências (E1..E6) chegam pela FILA de entrada, nessa ordem. O jogador
precisa montar a LISTA DE CUSTÓDIA exatamente na sequência E2 → E4 → E1 → E6.

Estruturas (todas implementadas no projeto):
- fila de entrada   (Fila)        — só se acessa a evidência da FRENTE;
- pilha temporária  (Pilha)       — capacidade 2; só se acessa o TOPO;
- lista de custódia (ListaLigada) — só recebe evidências no FIM;
- arquivo           (ListaLigada) — evidências que não entram na custódia
                                    ficam registradas aqui (nada desaparece);
- histórico         (Pilha)       — retrato das estruturas antes de cada
                                    ação, usado pelo DESFAZER.

Ações de movimentação:
    receber_na_custodia  frente da fila  → fim da custódia
    guardar_na_pilha     frente da fila  → topo da pilha (se houver espaço)
    custodiar_da_pilha   topo da pilha   → fim da custódia
    arquivar_da_fila     frente da fila  → arquivo
    arquivar_da_pilha    topo da pilha   → arquivo
    desfazer             restaura o retrato do topo do histórico

Objetivo verificável: custódia == E2, E4, E1, E6; fila e pilha vazias; as
seis evidências contabilizadas uma única vez (custódia + arquivo).

Por que é um enigma: E1 chega antes de E2 mas precisa entrar DEPOIS dela,
então tem de esperar na pilha; E3 e E5 precisam ser arquivadas no momento
certo; arquivar ou custodiar fora de ordem só se corrige com DESFAZER.
A solução não está programada: ``sugerir_solucao`` a descobre com a BFS do
motor de busca, aplicando estas mesmas ações.

Dependências declaradas: `__future__`, `typing`, `veridia.busca.solver`, `veridia.estruturas.fila`, `veridia.estruturas.lista_ligada`, `veridia.estruturas.pilha`, `veridia.fases.base`.

Testes por import direto: [tests/test_fase2_triagem.py](../tests/test_fase2_triagem.py), [tests/test_interface_app.py](../tests/test_interface_app.py).

### Classe `FaseCentralTriagem` (Fase)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, chegada: tuple[str, ...]=EVIDENCIAS_CHEGADA, alvo: tuple[str, ...]=SEQUENCIA_ALVO, capacidade_pilha: int=CAPACIDADE_PILHA) -> None`

[Linhas 65–78](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L65-L78)

Exceções explícitas: `ValueError`.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.alvo`, `self.capacidade_pilha`, `self.chegada`.

#### `reiniciar(self) -> None`

[Linhas 83–90](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L83-L90)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `instantaneo(self) -> Instantaneo`

[Linhas 92–98](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L92-L98)

Exceções explícitas: nenhuma.
Retorno anotado: `Instantaneo`.
Expressões de retorno: `(tuple(self.fila), tuple(reversed(list(self.pilha))), tuple(self.custodia), tuple(self.arquivo))`.

#### `restaurar(self, retrato: Instantaneo) -> None`

[Linhas 100–110](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L100-L110)

Reconstrói fila, pilha, custódia e arquivo a partir de um retrato (não mexe no histórico).

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.arquivo`, `self.custodia`, `self.fila`, `self.pilha`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 112–125](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L112-L125)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

#### `_problemas(self) -> list[str]`

[Linhas 130–142](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L130-L142)

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `problemas`.

#### `esta_concluida(self) -> bool`

[Linhas 144–145](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L144-L145)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `not self._problemas()`.

#### `validar(self) -> ResultadoAcao`

[Linhas 147–151](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L147-L151)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Custódia ainda inválida: ' + '; '.join(problemas) + '.', problemas=problemas)`; `ResultadoAcao.ok('Cadeia de custódia válida: E2 → E4 → E1 → E6, demais evidências arquivadas.')`.

#### `_registrar(self, descricao: str) -> None`

[Linhas 156–157](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L156-L157)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `receber_na_custodia(self) -> ResultadoAcao`

[Linhas 159–165](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L159-L165)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A fila de entrada está vazia.')`; `ResultadoAcao.ok(f'{evidencia} entrou na custódia.', evidencia=evidencia)`.

#### `guardar_na_pilha(self) -> ResultadoAcao`

[Linhas 167–175](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L167-L175)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A fila de entrada está vazia.')`; `ResultadoAcao.falha(f'A pilha temporária está cheia (capacidade {self.capacidade_pilha}).')`; `ResultadoAcao.ok(f'{evidencia} guardada no topo da pilha.', evidencia=evidencia)`.

#### `custodiar_da_pilha(self) -> ResultadoAcao`

[Linhas 177–183](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L177-L183)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A pilha temporária está vazia.')`; `ResultadoAcao.ok(f'{evidencia} saiu da pilha e entrou na custódia.', evidencia=evidencia)`.

#### `arquivar_da_fila(self) -> ResultadoAcao`

[Linhas 185–191](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L185-L191)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A fila de entrada está vazia.')`; `ResultadoAcao.ok(f'{evidencia} arquivada.', evidencia=evidencia)`.

#### `arquivar_da_pilha(self) -> ResultadoAcao`

[Linhas 193–199](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L193-L199)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A pilha temporária está vazia.')`; `ResultadoAcao.ok(f'{evidencia} arquivada a partir da pilha.', evidencia=evidencia)`.

#### `desfazer(self) -> ResultadoAcao`

[Linhas 201–206](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L201-L206)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Nada para desfazer.')`; `ResultadoAcao.ok(f'Desfeito: {descricao}.', desfeita=descricao)`.

#### `_copia_em(self, retrato: Instantaneo) -> 'FaseCentralTriagem'`

[Linhas 211–214](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L211-L214)

Exceções explícitas: nenhuma.
Retorno anotado: `'FaseCentralTriagem'`.
Expressões de retorno: `copia`.

#### `resolver(self, algoritmo: str='BFS') -> ResultadoBusca`

[Linhas 216–236](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L216-L236)

Executa a busca (BFS, DFS ou DFS_RECURSIVA) a partir do estado ATUAL, sem aplicá-la.

Os sucessores de cada retrato são obtidos chamando os MESMOS métodos de
ação do modo manual em uma cópia da fase.

Exceções explícitas: `ValueError`.
Retorno anotado: `ResultadoBusca`.
Expressões de retorno: `BUSCAS[algoritmo.upper()](self.instantaneo(), sucessores=sucessores, objetivo=lambda retrato: self._copia_em(retrato).esta_concluida(), chave=lambda retrato: retrato)`.

#### `sugerir_solucao(self, algoritmo: str='BFS') -> ResultadoAcao`

[Linhas 238–252](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase2_triagem.py#L238-L252)

Descobre uma sequência de ações a partir do estado ATUAL (não a aplica). BFS dá a menor.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.

## `veridia.fases.fase3_mapa`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py)

Fase 3 — O Mapa das Seções (grafo, BFS, DFS, pistas e portas).

Controlador do modo manual sobre o mapa de Verídia. Ele NÃO tem regras
próprias: todo movimento passa por ``veridia.jogo.regras`` — as mesmas
funções usadas pelo solver (``veridia.busca.solver.resolver_mapa``).

Objetivo verificável: ``regras.verificar_vitoria`` — estar no Tribunal com
as pistas necessárias. Pistas são coletadas automaticamente ao chegar a um
local. A energia faz parte do estado (e da chave canônica).

O histórico de movimentos é uma Pilha de pares (movimento, estado anterior),
o que permite DESFAZER o último movimento.

Dependências declaradas: `__future__`, `typing`, `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.estruturas.pilha`, `veridia.fases.base`, `veridia.jogo`, `veridia.jogo.regras`, `veridia.modelos.estado`, `veridia.modelos.mapa`.

Testes por import direto: [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py).

### Classe `FaseMapaSecoes` (Fase)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, mapa: Mapa | None=None) -> None`

[Linhas 45–47](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L45-L47)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.mapa`.

#### `reiniciar(self) -> None`

[Linhas 49–52](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L49-L52)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `esta_concluida(self) -> bool`

[Linhas 54–55](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L54-L55)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `regras.verificar_vitoria(self.mapa, self.estado)`.

#### `trilha(self) -> list[Movimento]`

[Linhas 57–59](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L57-L59)

Movimentos manuais desde o início, em ordem cronológica.

Exceções explícitas: nenhuma.
Retorno anotado: `list[Movimento]`.
Expressões de retorno: `[movimento for movimento, _ in reversed(list(self.historico))]`.

#### `local_atual(self) -> ResultadoAcao`

[Linhas 64–66](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L64-L66)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f'Você está em {vertice.nome}.', id=vertice.id, nome=vertice.nome)`.

#### `_conexoes(self) -> list[dict[str, Any]]`

[Linhas 68–84](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L68-L84)

Exceções explícitas: nenhuma.
Retorno anotado: `list[dict[str, Any]]`.
Expressões de retorno: `conexoes`.

#### `conexoes_disponiveis(self) -> ResultadoAcao`

[Linhas 86–89](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L86-L89)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f"Destinos possíveis: {', '.join(livres) or 'nenhum'}.", conexoes=conexoes)`.

#### `portas_bloqueadas(self) -> ResultadoAcao`

[Linhas 91–104](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L91-L104)

Portas ainda trancadas em TODO o mapa, com as pistas que faltam para cada uma.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f'{len(lista)} porta(s) ainda fechada(s).', portas=lista)`.

#### `pistas_coletadas(self) -> ResultadoAcao`

[Linhas 106–113](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L106-L113)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f"Pistas: {', '.join(pistas) or 'nenhuma'}. Faltam para a vitória: {', '.join(faltando) or 'nenhuma'}.", pistas=pistas, faltando=faltando)`.

#### `energia_restante(self) -> ResultadoAcao`

[Linhas 115–116](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L115-L116)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f'Energia restante: {self.estado.energia}.', energia=self.estado.energia)`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 118–127](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L118-L127)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

#### `mover(self, destino: str) -> ResultadoAcao`

[Linhas 132–147](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L132-L147)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha(f'Movimento bloqueado: {mensagem}.')`; `ResultadoAcao.ok(' '.join(partes), movimento=str(movimento), pistas_novas=novas)`.

#### `desfazer(self) -> ResultadoAcao`

[Linhas 149–154](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L149-L154)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.estado`.
Expressões de retorno: `ResultadoAcao.falha('Nenhum movimento para desfazer.')`; `ResultadoAcao.ok(f'Movimento desfeito: {movimento}.')`.

#### `solicitar_solucao(self, algoritmo: str='BFS') -> ResultadoAcao`

[Linhas 156–179](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase3_mapa.py#L156-L179)

Pede ao solver um caminho a partir do estado ATUAL (não o aplica).

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.ultima_solucao`.

## `veridia.fases.fase4_cofre`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py)

Fase 4 — O Cofre dos Estados (árvore AVL e estados repetidos).

Uma sequência de estados de investigação chega ao cofre. Para cada um, o
jogador decide se é NOVO ou REPETIDO (equivalente a um estado já guardado).
O sistema confere a resposta consultando a árvore AVL do projeto pela chave
canônica do estado (posição, pistas, portas, energia):

- resposta correta e estado novo  → o estado é inserido na AVL;
- resposta correta e repetido     → o sistema mostra a qual estado ele equivale;
- resposta errada                 → feedback explicativo, nada muda.

Estados didáticos: A (Praça, sem autenticação), B (Praça, com autenticação)
e C (idêntico a A) — A e B são diferentes, A e C são equivalentes. Os demais
mostram que energia e portas também fazem parte da chave e que a ordem das
pistas não importa. A ordem de chegada foi escolhida para provocar rotações
(D causa uma rotação simples à esquerda; G, uma simples à direita); a fase
guarda a árvore ANTES e DEPOIS de cada rotação para a interface exibir.

Objetivo verificável: todos os estados classificados corretamente, a AVL
balanceada e pelo menos uma rotação observada.

Dependências declaradas: `__future__`, `dataclasses`, `typing`, `veridia.estruturas.arvore_avl`, `veridia.fases.base`, `veridia.modelos.estado`.

Testes por import direto: [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py), [tests/test_interface_app.py](../tests/test_interface_app.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

### Classe `EstadoCandidato` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `rotulo: str`; `estado: EstadoJogo`; `descricao: str`.

#### `serializar_arvore(no: NoAVL | None, rotulos: dict[Any, str] | None=None) -> dict[str, Any] | None`

[Linhas 56–68](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L56-L68)

Converte a AVL em dicionários aninhados (rótulo, chave, altura, fator) para exibição.

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any] | None`.

### Classe `FaseCofreEstados` (Fase)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, candidatos: tuple[EstadoCandidato, ...]=CANDIDATOS_PADRAO) -> None`

[Linhas 77–82](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L77-L82)

Exceções explícitas: `ValueError`.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.candidatos`.

#### `reiniciar(self) -> None`

[Linhas 84–89](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L84-L89)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.erros`, `self.indice`.

#### `_rotulos(self) -> dict[Any, str]`

[Linhas 91–92](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L91-L92)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[Any, str]`.
Expressões de retorno: `{chave: rotulo for chave, rotulo in self.avl.em_ordem()}`.

#### `esta_concluida(self) -> bool`

[Linhas 94–95](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L94-L95)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.indice == len(self.candidatos) and bool(self.rotacoes_observadas) and self.avl.esta_balanceada()`.

#### `candidato_atual(self) -> EstadoCandidato | None`

[Linhas 97–98](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L97-L98)

Exceções explícitas: nenhuma.
Retorno anotado: `EstadoCandidato | None`.
Expressões de retorno: `self.candidatos[self.indice] if self.indice < len(self.candidatos) else None`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 100–113](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L100-L113)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

#### `fatores(self) -> list[dict[str, Any]]`

[Linhas 115–127](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L115-L127)

Altura e fator de balanceamento de cada nó, em ordem de chave.

Exceções explícitas: nenhuma.
Retorno anotado: `list[dict[str, Any]]`.
Expressões de retorno: `resultado`.

#### `classificar(self, resposta: str) -> ResultadoAcao`

[Linhas 130–173](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L130-L173)

Classifica o estado atual como "novo" ou "repetido".

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.

#### `buscar(self, estado: EstadoJogo) -> ResultadoAcao`

[Linhas 175–182](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L175-L182)

Procura um estado (qualquer, não só candidatos) no cofre. O(log n).

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok('Estado não está no cofre.', encontrado=False)`; `ResultadoAcao.ok(f'Estado encontrado no cofre: {self.avl.buscar(chave)}.', encontrado=True, rotulo=self.avl.buscar(chave))`.

#### `comparar(self, rotulo_a: str, rotulo_b: str) -> ResultadoAcao`

[Linhas 184–196](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L184-L196)

Compara dois candidatos atributo por atributo.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha(f"Rótulos válidos: {', '.join(por_rotulo)}.")`; `ResultadoAcao.ok(f"{rotulo_a} e {rotulo_b} são diferentes em: {', '.join(diferencas)}.", equivalentes=False, diferencas=diferencas)`; `ResultadoAcao.ok(f'{rotulo_a} e {rotulo_b} são equivalentes (mesma chave).', equivalentes=True, diferencas=[])`.

#### `estrutura(self) -> ResultadoAcao`

[Linhas 198–203](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase4_cofre.py#L198-L203)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.ok(f'Cofre com {len(self.avl)} estados, altura {self.avl.altura()}.', arvore=serializar_arvore(self.avl.raiz, self._rotulos()), fatores=self.fatores())`.

## `veridia.fases.fase5_auditoria`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py)

Fase 5 — A Auditoria Final (integração, solver, ordenação e métricas).

A auditoria reconfere, a partir do estado ATUAL das fases anteriores (nada é
lido de respostas guardadas), se a investigação é consistente:

1. ordenacao_registros  — o lote da Fase 1 está ordenado e íntegro; o lote é
                          reordenado com o algoritmo escolhido e o resultado
                          precisa coincidir (reuso explícito da Fase 1);
2. custodia             — a cadeia de custódia da Fase 2 é E2 → E4 → E1 → E6;
3. trilha               — a trilha manual da Fase 3 é reexecutada pelas regras;
                          o solver é executado para conferir que existe
                          caminho e para fornecer métricas;
4. evidencias_necessarias — o estado final tem as pistas exigidas;
5. estado_final         — o estado final é vitorioso segundo as regras;
6. cofre                — a Fase 4 foi concluída com a AVL balanceada;
7. selos                — os selos 1 a 4 foram obtidos.

O relatório (``RelatorioAuditoria``) organiza as evidências coletadas com um
algoritmo de ordenação da Fase 1 e pode ser convertido em dicionário de
tipos simples (``relatorio_para_dict``) para exibição ou exportação (JSON).
Objetivo verificável: um relatório consistente (nenhuma inconsistência).

Dependências declaradas: `__future__`, `dataclasses`, `time`, `typing`, `veridia.algoritmos.ordenacao`, `veridia.busca.solver`, `veridia.fases.base`, `veridia.fases.fase1_arquivo`, `veridia.fases.fase2_triagem`, `veridia.fases.fase3_mapa`, `veridia.fases.fase4_cofre`, `veridia.jogo`, `veridia.jogo.regras`.

Testes por import direto: [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

### Classe `RelatorioAuditoria` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `consistente: bool`; `selos: list[int]`; `algoritmo_busca: str`; `algoritmo_ordenacao: str`; `origem_trilha: str`; `caminho: list[str]`; `movimentos: int`; `energia_consumida: int`; `estados_explorados: int`; `tempo_busca_segundos: float`; `tempo_total_segundos: float`; `registros_conferidos: int`; `metricas_ordenacao: dict[str, Any]`; `custodia: list[str]`; `evidencias_ordenadas: list[dict[str, str]]`; `verificacoes: list[dict[str, Any]] = field(default_factory=list)`; `inconsistencias: list[str] = field(default_factory=list)`.

#### `relatorio_para_dict(relatorio: RelatorioAuditoria) -> dict[str, Any]`

[Linhas 65–67](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L65-L67)

Dicionário só com tipos simples (str, int, float, bool, list, dict, None) — pronto para JSON.

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.
Expressões de retorno: `asdict(relatorio)`.

### Classe `FaseAuditoriaFinal` (Fase)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, fase1: 'FaseArquivoEmbaralhado', fase2: 'FaseCentralTriagem', fase3: 'FaseMapaSecoes', fase4: 'FaseCofreEstados', obter_selos: Callable[[], set[int]]) -> None`

[Linhas 76–86](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L76-L86)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.obter_selos`.

#### `reiniciar(self) -> None`

[Linhas 88–89](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L88-L89)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `esta_concluida(self) -> bool`

[Linhas 91–92](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L91-L92)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self.relatorio is not None and self.relatorio.consistente`.

#### `consultar(self) -> dict[str, Any]`

[Linhas 94–98](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L94-L98)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.
Expressões de retorno: `{'relatorio': None if self.relatorio is None else relatorio_para_dict(self.relatorio), 'concluida': self.esta_concluida()}`.

#### `executar_auditoria(self, algoritmo_busca: str='BFS', algoritmo_ordenacao: str='merge_sort') -> ResultadoAcao`

[Linhas 101–224](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/fases/fase5_auditoria.py#L101-L224)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.relatorio`.

## `veridia.interface.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/__init__.py)

Interface gráfica NiceGUI do VERÍDIA.

Execução: ``python -m veridia.interface.app`` (abre http://127.0.0.1:8080).

Regra de arquitetura: a interface apenas CHAMA o motor — ações das fases
pela ``SessaoJogo`` (via ``ContextoTela.agir``), regras e solver — e exibe os
resultados. Ela não reimplementa regras nem concede selos. Assim, o modo
manual e o solver usam exatamente a mesma lógica.

Módulos:
- app.py         página raiz, rotas e ``main()``;
- estado.py      uma ``SessaoJogo`` por navegador e o contexto de cada aba;
- componentes.py trilho de selos, cabeçalho de fase, feedback, métricas;
- svg.py         desenho do mapa e da árvore AVL a partir dos dados reais;
- exportacao.py  relatório final em JSON e HTML imprimível;
- estilos.css    identidade visual;
- telas/         uma tela por rota (início, jogar, fases 1–5, resolver,
                 instruções, resultados, sair).

Dependências declaradas: .

Testes por import direto: [tests/test_docente_estado.py](../tests/test_docente_estado.py), [tests/test_inspecao.py](../tests/test_inspecao.py), [tests/test_interface_app.py](../tests/test_interface_app.py), [tests/test_interface_docente.py](../tests/test_interface_docente.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_producao.py](../tests/test_producao.py).

## `veridia.interface.app`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/app.py)

Aplicação NiceGUI do VERÍDIA; execução local e Web Service Python.

Dependências declaradas: `__future__`, `argparse`, `nicegui`, `os`, `pathlib`, `veridia.interface`, `veridia.interface.estado`, `veridia.interface.svg`, `veridia.interface.telas`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `health() -> dict[str, str]`

[Linhas 26–28](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/app.py#L26-L28)

Sondagem sem criar ou renovar partidas.

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, str]`.
Expressões de retorno: `{'status': 'ok'}`.

#### `registrar_endpoints() -> None`

[Linhas 31–34](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/app.py#L31-L34)

Registra rotas também em bootstraps que reinicializam o NiceGUI.

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `raiz() -> None`

[Linhas 37–144](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/app.py#L37-L144)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Expressões de retorno: `desenhar`.

#### `main(argv: list[str] | None=None) -> None`

[Linhas 147–168](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/app.py#L147-L168)

Exceções explícitas: `ValueError`.
Retorno anotado: `None`.

## `veridia.interface.componentes`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py)

Componentes visuais reutilizados pelas telas.

Dependências declaradas: `__future__`, `nicegui`, `typing`, `veridia.fases.base`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `trilho_selos(ctx: ContextoTela) -> None`

[Linhas 21–46](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L21-L46)

Os cinco selos: bloqueado, liberado, conquistado; a fase atual tem um anel.

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `metrica(rotulo: str, valor: Any) -> None`

[Linhas 49–52](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L49-L52)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `botao(texto: str, ao_clicar: Callable[[], Any], *, tipo: str='secundario', icone: str | None=None, marca: str | None=None)`

[Linhas 55–62](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L55-L62)

Exceções explícitas: nenhuma.
Retorno anotado: não declarado; consultar implementação vinculada.
Expressões de retorno: `b`.

### Classe `PainelFeedback` (sem base explícita)

Mostra a resposta da última ação e um pequeno histórico desta tela.

#### `__init__(self, ctx: ContextoTela, numero_fase: int | None=None, mensagem_inicial: str='') -> None`

[Linhas 68–77](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L68-L77)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.caixa`, `self.ctx`, `self.extra`, `self.lista`, `self.numero_fase`, `self.texto`.

#### `mostrar(self, resultado: ResultadoAcao) -> None`

[Linhas 79–98](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L79-L98)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `fase_bloqueada(ctx: ContextoTela, numero: int) -> bool`

[Linhas 101–116](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L101-L116)

Se a fase estiver bloqueada, desenha o aviso e devolve True. Caso contrário posiciona a sessão nela.

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `False`; `True`.

#### `cabecalho_fase(ctx: ContextoTela, numero: int, ao_reiniciar: Callable[[], None], explicacao: str) -> None`

[Linhas 119–140](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/componentes.py#L119-L140)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.estado`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py)

Sessões em memória: partida normal e laboratórios separados por navegador.

Dependências declaradas: `__future__`, `dataclasses`, `os`, `time`, `typing`, `veridia.fases.base`, `veridia.jogo.inspecao`, `veridia.jogo.sessao`.

Testes por import direto: [tests/test_docente_estado.py](../tests/test_docente_estado.py), [tests/test_interface_app.py](../tests/test_interface_app.py), [tests/test_interface_docente.py](../tests/test_interface_docente.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

### Classe `LimiteExecucao` (RuntimeError)

Limite operacional atingido, sem alterar a partida.

### Classe `GerenciadorSessoes` (sem base explícita)

Uma partida normal por navegador, com até dois laboratórios isolados.

#### `__init__(self, *, max_sessoes: int=100, expirar_apos: float=7200, intervalo_busca: float | None=None, limite_acoes: int=2000, relogio: Callable[[], float]=time.monotonic) -> None`

[Linhas 26–47](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L26-L47)

Exceções explícitas: `ValueError`.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._sequencia`, `self.intervalo_busca`.

#### `_mudar_modo(self, identificador: str, modo: str) -> None`

[Linhas 49–52](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L49-L52)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `obter(self, identificador: str) -> SessaoJogo`

[Linhas 54–66](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L54-L66)

Obtém a partida normal; nunca devolve um laboratório por engano.

Exceções explícitas: `LimiteExecucao`, `ValueError`.
Retorno anotado: `SessaoJogo`.
Expressões de retorno: `self._sessoes[identificador]`.

#### `obter_ativa(self, identificador: str) -> SessaoJogo`

[Linhas 68–75](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L68-L75)

Exceções explícitas: nenhuma.
Retorno anotado: `SessaoJogo`.
Expressões de retorno: `normal`; `self._demonstracoes[identificador]`; `self._inspecoes[identificador]`.

#### `modo(self, identificador: str) -> str`

[Linhas 77–78](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L77-L78)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `self._modos.get(identificador, 'normal')`.

#### `revisao(self, identificador: str) -> int`

[Linhas 80–81](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L80-L81)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `self._revisoes.get(identificador, -1)`.

#### `memoria_ativa(self, identificador: str) -> dict[str, Any]`

[Linhas 83–85](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L83-L85)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.
Expressões de retorno: `self._memorias[identificador].setdefault(self.modo(identificador), {})`.

#### `entrar_inspecao(self, identificador: str, codigo: str) -> ResultadoAcao`

[Linhas 87–94](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L87-L94)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Código acadêmico incorreto.')`; `ResultadoAcao.ok('Inspeção docente iniciada, sem selos concedidos.')`.

#### `inspecionar_do_zero(self, identificador: str) -> ResultadoAcao`

[Linhas 96–99](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L96-L99)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Entre primeiro na inspeção docente.')`; `self.entrar_inspecao(identificador, '000')`.

#### `demonstrar(self, identificador: str) -> ResultadoAcao`

[Linhas 101–108](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L101-L108)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Entre primeiro na inspeção docente.')`; `ResultadoAcao.ok('Cenário demonstrativo preparado por ações reais do motor.')`.

#### `sair_inspecao(self, identificador: str) -> ResultadoAcao`

[Linhas 110–118](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L110-L118)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('A partida normal já está ativa.')`; `ResultadoAcao.ok('Partida normal restaurada; progresso preservado.')`.

#### `conectar(self, identificador: str) -> None`

[Linhas 120–122](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L120-L122)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `desconectar(self, identificador: str) -> None`

[Linhas 124–127](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L124-L127)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `limpar_inativas(self) -> None`

[Linhas 129–135](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L129-L135)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `executar_busca(self, identificador: str, operacao: Callable[[], Any]) -> Any`

[Linhas 137–150](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L137-L150)

Trava no servidor e intervalo comum a todos os modos do navegador.

Exceções explícitas: `LimiteExecucao`.
Retorno anotado: `Any`.
Expressões de retorno: `operacao()`.

#### `existe(self, identificador: str) -> bool`

[Linhas 152–153](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L152-L153)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `identificador in self._sessoes`.

#### `descartar(self, identificador: str) -> bool`

[Linhas 155–161](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L155-L161)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `existia`.

#### `__len__(self) -> int`

[Linhas 163–164](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L163-L164)

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `len(self._sessoes)`.

### Classe `ContextoTela` (sem base explícita)

Contexto de uma aba, invalidado se outra aba trocar o laboratório.

Campos declarados: `identificador: str`; `gerenciador: GerenciadorSessoes = field(default_factory=lambda: GERENCIADOR)`; `atualizar_selos: Callable[[], None] = lambda: None`; `ao_mudar_modo: Callable[[str], None] = lambda destino: None`; `ao_clicar_local: Callable[[str], None] | None = None`; `_revisao: int = field(init=False, default=-1)`; `_memoria: dict[str, Any] = field(init=False, default_factory=dict)`.

#### `__post_init__(self) -> None`

[Linhas 181–182](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L181-L182)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `sincronizar(self) -> None`

[Linhas 184–188](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L184-L188)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self._memoria`, `self._revisao`, `self.ao_clicar_local`.

#### `modo(self) -> str`

[Linhas 191–192](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L191-L192)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `self.gerenciador.modo(self.identificador)`.

#### `sessao(self) -> SessaoJogo`

[Linhas 195–196](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L195-L196)

Exceções explícitas: nenhuma.
Retorno anotado: `SessaoJogo`.
Expressões de retorno: `self.gerenciador.obter_ativa(self.identificador)`.

#### `memoria(self) -> dict[str, Any]`

[Linhas 199–201](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L199-L201)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.
Expressões de retorno: `self._memoria if self.atual() else {}`.

#### `atual(self) -> bool`

[Linhas 203–205](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L203-L205)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `self._revisao == self.gerenciador.revisao(self.identificador)`.

#### `_recusado(self) -> ResultadoAcao`

[Linhas 207–208](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L207-L208)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Modo alterado ou sessão expirada. Reabra a missão.')`.

#### `_trocar(self, operacao: Callable[[], ResultadoAcao]) -> ResultadoAcao`

[Linhas 210–219](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L210-L219)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha(str(erro))`; `resultado`; `self._recusado()`.

#### `entrar_inspecao(self, codigo: str) -> ResultadoAcao`

[Linhas 221–222](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L221-L222)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `self._trocar(lambda: self.gerenciador.entrar_inspecao(self.identificador, codigo))`.

#### `voltar_normal(self) -> ResultadoAcao`

[Linhas 224–225](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L224-L225)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `self._trocar(lambda: self.gerenciador.sair_inspecao(self.identificador))`.

#### `inspecionar_do_zero(self) -> ResultadoAcao`

[Linhas 227–228](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L227-L228)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `self._trocar(lambda: self.gerenciador.inspecionar_do_zero(self.identificador))`.

#### `demonstrar(self) -> ResultadoAcao`

[Linhas 230–231](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L230-L231)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `self._trocar(lambda: self.gerenciador.demonstrar(self.identificador))`.

#### `_limite_historico(self) -> bool`

[Linhas 233–234](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L233-L234)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `len(self.sessao.historico) >= self.gerenciador.limite_acoes`.

#### `agir(self, numero_fase: int, acao: str, *args: Any, **kwargs: Any) -> ResultadoAcao`

[Linhas 236–256](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L236-L256)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.

#### `reiniciar_fase(self, numero: int) -> ResultadoAcao`

[Linhas 258–266](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L258-L266)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha('Limite de ações atingido. Abra nova inspeção ou encerre a sessão.')`; `resultado`; `self._recusado()`.

#### `buscar(self, operacao: Callable[[], Any]) -> ResultadoAcao`

[Linhas 268–275](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L268-L275)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha(str(erro))`; `ResultadoAcao.ok('Busca executada.', valor=valor)`; `self._recusado()`.

#### `encerrar(self) -> ResultadoAcao`

[Linhas 277–284](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/estado.py#L277-L284)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.ao_clicar_local`.
Expressões de retorno: `ResultadoAcao.ok('Partida encerrada.')`; `self._recusado()`; `self.voltar_normal()`.

## `veridia.interface.exportacao`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/exportacao.py)

Exportação do relatório da Auditoria Final (JSON e HTML imprimível).

Recebe o dicionário de ``fase5_auditoria.relatorio_para_dict`` — nenhum dado
é recalculado aqui. O HTML é autocontido (CSS embutido, sem fontes ou
scripts externos) e pode ser salvo em PDF pela opção "Imprimir" do navegador.

Dependências declaradas: `__future__`, `datetime`, `html`, `json`, `typing`.

Testes por import direto: [tests/test_inspecao.py](../tests/test_inspecao.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

#### `identificar_origem(relatorio: dict[str, Any], modo: str) -> dict[str, Any]`

[Linhas 26–30](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/exportacao.py#L26-L30)

Identifica a exportação sem modificar o relatório do motor.

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.
Expressões de retorno: `{**relatorio, 'origem': nomes[modo]}`.

#### `relatorio_json(relatorio: dict[str, Any]) -> str`

[Linhas 33–34](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/exportacao.py#L33-L34)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `json.dumps(relatorio, ensure_ascii=False, indent=2)`.

#### `relatorio_html(relatorio: dict[str, Any], gerado_em: datetime | None=None) -> str`

[Linhas 37–101](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/exportacao.py#L37-L101)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.

## `veridia.interface.svg`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py)

Desenho em SVG do mapa (Fase 3 / Resolver) e da árvore AVL (Fase 4).

Funções puras: recebem os dados REAIS do motor (grafo, estado, árvore
serializada pela Fase 4) e devolvem texto SVG. Nada aqui decide regras: o
mapa pergunta a ``regras.motivo_bloqueio`` se cada conexão está liberada.

Somente as coordenadas de desenho dos locais são definidas aqui, porque o
modelo ``Mapa`` não tem posição geométrica (é um grafo abstrato).

Dependências declaradas: `__future__`, `html`, `typing`, `veridia.jogo`, `veridia.modelos.estado`, `veridia.modelos.mapa`.

Testes por import direto: [tests/test_interface_modulos.py](../tests/test_interface_modulos.py).

#### `_rotulo_curto(nome: str) -> str`

[Linhas 48–49](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py#L48-L49)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `nome.split(' (')[0]`.

#### `posicoes_para(mapa: Mapa) -> dict[str, tuple[int, int]]`

[Linhas 52–58](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py#L52-L58)

Coordenadas de todos os vértices; vértices desconhecidos vão para uma faixa inferior.

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, tuple[int, int]]`.
Expressões de retorno: `posicoes`.

#### `svg_mapa(mapa: Mapa, estado: EstadoJogo, *, caminho: Iterable[str] | None=None, explorados: Iterable[str] | None=None, foco: str | None=None, clicavel: bool=True) -> str`

[Linhas 61–163](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py#L61-L163)

SVG do mapa no ``estado`` atual.

- caminho: sequência de destinos sugerida pelo solver (desenhada a partir da posição atual);
- explorados: locais já visitados pela busca (modo passo a passo);
- foco: local do estado que a busca está expandindo agora;
- clicavel: locais adjacentes e liberados emitem o evento de clique.

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `''.join(partes)`.

#### `_nos_em_ordem(no: dict[str, Any] | None, profundidade: int, saida: list[tuple[dict[str, Any], int]]) -> None`

[Linhas 169–174](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py#L169-L174)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `svg_arvore(arvore: dict[str, Any] | None, *, destaque: str | None=None, titulo: str='Árvore AVL') -> str`

[Linhas 177–223](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/svg.py#L177-L223)

SVG de uma árvore serializada por ``fase4_cofre.serializar_arvore``.

Posição horizontal = ordem em-ordem (chaves crescentes da esquerda para a
direita); vertical = profundidade. Cada nó mostra rótulo, altura (h) e
fator de balanceamento (f).

Exceções explícitas: nenhuma.
Retorno anotado: `str`.

## `veridia.interface.telas.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/__init__.py)

Telas da interface: uma função ``tela(ctx)`` por rota.

Dependências declaradas: .

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

## `veridia.interface.telas.fase1`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase1.py)

Fase 1 — O Arquivo Embaralhado: terminal de conferência de registros.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_linhas(registros) -> list[dict]`

[Linhas 28–40](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase1.py#L28-L40)

Exceções explícitas: nenhuma.
Retorno anotado: `list[dict]`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 43–137](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase1.py#L43-L137)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.fase2`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase2.py)

Fase 2 — A Central de Triagem: fila, pilha, lista de custódia e arquivo.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_ficha(texto: str, classe: str='', marca: str | None=None) -> None`

[Linhas 21–24](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase2.py#L21-L24)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 27–148](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase2.py#L27-L148)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.fase3`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase3.py)

Fase 3 — O Mapa das Seções: grafo interativo, movimentos manuais e assistente do solver.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`, `veridia.interface.svg`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_limpar_solver(ctx: ContextoTela) -> None`

[Linhas 15–18](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase3.py#L15-L18)

A sugestão vale para o estado em que foi calculada; muda o estado, some a sugestão.

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `legenda() -> None`

[Linhas 21–42](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase3.py#L21-L42)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 45–177](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase3.py#L45-L177)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.fase4`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase4.py)

Fase 4 — O Cofre dos Estados: estados equivalentes × distintos na árvore AVL.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`, `veridia.interface.svg`, `veridia.modelos.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_descrever_rotacoes(rotacoes: dict[str, int]) -> str`

[Linhas 21–22](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase4.py#L21-L22)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `', '.join((f'{NOMES_ROTACOES.get(tipo, tipo)} ({n}x)' for tipo, n in rotacoes.items()))`.

#### `_atributos(estado: EstadoJogo) -> None`

[Linhas 25–36](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase4.py#L25-L36)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 39–149](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase4.py#L39-L149)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.fase5`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase5.py)

Fase 5 — A Auditoria Final: consolidação das fases em um relatório visual e exportável.

Dependências declaradas: `__future__`, `nicegui`, `typing`, `veridia.fases.fase5_auditoria`, `veridia.interface.componentes`, `veridia.interface.estado`, `veridia.interface.exportacao`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `relatorio_visual(relatorio: dict[str, Any]) -> None`

[Linhas 19–56](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase5.py#L19-L56)

Desenha o relatório (dicionário de ``relatorio_para_dict``). Reutilizado pela tela Resultados.

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `botoes_exportacao(relatorio: dict[str, Any], *, modo: str='normal') -> None`

[Linhas 59–76](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase5.py#L59-L76)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 79–114](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/fase5.py#L79-L114)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.inicio`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/inicio.py)

Tela inicial: narrativa curta, missão e as cinco opções do menu.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_opcao(titulo: str, descricao: str, destino: str, marca: str) -> None`

[Linhas 17–23](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/inicio.py#L17-L23)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 26–51](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/inicio.py#L26-L51)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.instrucoes`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/instrucoes.py)

Instruções: história, controles, como vencer cada fase e o que cada uma demonstra.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `_secao(titulo: str, *paragrafos: str) -> None`

[Linhas 52–56](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/instrucoes.py#L52-L56)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 59–97](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/instrucoes.py#L59-L97)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.jogar`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/jogar.py)

Visão geral das cinco fases: liberadas, bloqueadas e conquistadas.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `proxima_fase(ctx: ContextoTela) -> int`

[Linhas 19–25](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/jogar.py#L19-L25)

Primeira fase liberada ainda sem selo (ou a 5, se tudo estiver conquistado).

Exceções explícitas: nenhuma.
Retorno anotado: `int`.
Expressões de retorno: `5`; `numero`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 28–56](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/jogar.py#L28-L56)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.resolver`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py)

Modo Resolver: os algoritmos de busca reais resolvendo os desafios, com exploração passo a passo.

Os desafios são instâncias NOVAS (não mexem na partida do jogador). Cada
execução chama o solver real uma vez; o passo a passo apenas percorre
``ResultadoBusca.ordem_visita`` já registrado, sem recalcular a busca.

Dependências declaradas: `__future__`, `dataclasses`, `nicegui`, `typing`, `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.fases.fase2_triagem`, `veridia.interface.componentes`, `veridia.interface.estado`, `veridia.interface.svg`, `veridia.interface.telas.fase2`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

### Classe `Desafio` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `chave: str`; `nome: str`; `descricao: str`; `tipo: str`; `energia: int | None = None`.

#### `executar_desafio(chave: str, algoritmo: str) -> tuple[ResultadoBusca, Any]`

[Linhas 46–52](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py#L46-L52)

Roda o solver real no desafio. Devolve (resultado, mapa ou None).

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[ResultadoBusca, Any]`.
Expressões de retorno: `(FaseCentralTriagem().resolver(algoritmo), None)`; `(resolver_mapa(mapa, algoritmo), mapa)`.

#### `descrever_acao(acao: Any) -> str`

[Linhas 55–56](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py#L55-L56)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `NOMES_ACOES.get(acao, str(acao)) if isinstance(acao, str) else str(acao)`.

#### `comparar(chaves: tuple[str, ...]=('mapa_18', 'mapa_15', 'triagem')) -> list[dict[str, Any]]`

[Linhas 59–76](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py#L59-L76)

Exceções explícitas: nenhuma.
Retorno anotado: `list[dict[str, Any]]`.
Expressões de retorno: `linhas`.

#### `_retrato_triagem(retrato) -> None`

[Linhas 79–87](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py#L79-L87)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 90–222](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resolver.py#L90-L222)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.resultados`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resultados.py)

Resultados: progresso da sessão, histórico de ações, métricas por fase e relatório final.

Dependências declaradas: `__future__`, `nicegui`, `veridia.fases.fase5_auditoria`, `veridia.interface.componentes`, `veridia.interface.estado`, `veridia.interface.telas.fase5`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 13–87](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/resultados.py#L13-L87)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.interface.telas.sair`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/sair.py)

Sair: encerra somente a partida deste navegador; o servidor continua no ar.

Dependências declaradas: `__future__`, `nicegui`, `veridia.interface.componentes`, `veridia.interface.estado`.

Testes por import direto: ver catálogo para cobertura por integração/encaminhamento.

#### `tela(ctx: ContextoTela) -> None`

[Linhas 11–50](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/interface/telas/sair.py#L11-L50)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

## `veridia.jogo.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/__init__.py)

Regras do jogo, compartilhadas pelo modo manual (futuro) e pelo solver.

Dependências declaradas: .

Testes por import direto: [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py), [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py), [tests/test_inspecao.py](../tests/test_inspecao.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_regras.py](../tests/test_regras.py), [tests/test_sessao.py](../tests/test_sessao.py), [tests/test_solver.py](../tests/test_solver.py), [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py).

## `veridia.jogo.inspecao`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/inspecao.py)

Prepara uma demonstração identificada, somente por ações legítimas da sessão.

Não modifica a partida do usuário. Caminhos vêm dos solvers existentes e
classificações são calculadas consultando a AVL, como na demo de terminal.

Dependências declaradas: `__future__`, `veridia.fases.base`, `veridia.fases.fase1_arquivo`, `veridia.jogo.sessao`.

Testes por import direto: [tests/test_inspecao.py](../tests/test_inspecao.py).

#### `preparar_demonstracao() -> SessaoJogo`

[Linhas 13–43](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/inspecao.py#L13-L43)

Exceções explícitas: `RuntimeError`.
Retorno anotado: `SessaoJogo`.
Expressões de retorno: `resultado`; `sessao`.

## `veridia.jogo.regras`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py)

Regras do jogo — fonte ÚNICA de verdade para o modo manual e para o solver.

Todas as funções são puras: recebem um ``EstadoJogo`` e devolvem um NOVO
estado (o original nunca é alterado). Isso permite que o solver explore
vários futuros a partir do mesmo estado sem efeitos colaterais.

Regras desta fundação:
1. O jogador começa em ``mapa.inicio`` com ``mapa.energia_inicial``.
2. Um movimento percorre UMA conexão a partir da posição atual e consome o
   custo dessa conexão em energia. Sem energia suficiente, não há movimento.
3. Conexões com porta exigem as pistas indicadas na primeira passagem.
   Depois de aberta, a porta fica registrada em ``portas_liberadas`` e não
   exige mais as pistas.
4. Ao chegar a um local com pista, ela é coletada automaticamente.
5. Vitória: estar no destino com todas as ``pistas_necessarias``.

Dependências declaradas: `__future__`, `dataclasses`, `veridia.estruturas.grafo`, `veridia.modelos.estado`, `veridia.modelos.mapa`.

Testes por import direto: [tests/test_regras.py](../tests/test_regras.py).

### Classe `MovimentoInvalidoError` (ValueError)

Tentativa de executar um movimento que as regras não permitem.

### Classe `Movimento` (sem base explícita)

Ação "ir de ``origem`` até ``destino``".

Campos declarados: `origem: str`; `destino: str`; `custo: int`; `porta_aberta: str | None = None`.

#### `__str__(self) -> str`

[Linhas 40–42](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L40-L42)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `f'{self.origem} -> {self.destino} [custo {self.custo}]{porta}'`.

#### `coletar_pista(mapa: Mapa, estado: EstadoJogo) -> EstadoJogo`

[Linhas 45–50](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L45-L50)

Coleta a pista do local atual, se houver e ainda não tiver sido coletada.

Exceções explícitas: nenhuma.
Retorno anotado: `EstadoJogo`.
Expressões de retorno: `estado`; `estado.com(pistas=estado.pistas | {pista})`.

#### `estado_inicial(mapa: Mapa) -> EstadoJogo`

[Linhas 53–55](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L53-L55)

Estado de partida (já coleta a pista do local inicial, se existir).

Exceções explícitas: nenhuma.
Retorno anotado: `EstadoJogo`.
Expressões de retorno: `coletar_pista(mapa, EstadoJogo(posicao=mapa.inicio, energia=mapa.energia_inicial))`.

#### `motivo_bloqueio(estado: EstadoJogo, aresta: Aresta) -> str | None`

[Linhas 58–66](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L58-L66)

Explica por que a conexão não pode ser usada agora (None = permitido).

Exceções explícitas: nenhuma.
Retorno anotado: `str | None`.
Expressões de retorno: `None`; `f'energia insuficiente: precisa de {aresta.custo}, tem {estado.energia}'`; `f'porta {aresta.porta!r} trancada: faltam as pistas {sorted(faltando)}'`.

#### `validar_movimento(mapa: Mapa, estado: EstadoJogo, destino: str) -> tuple[bool, str]`

[Linhas 69–79](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L69-L79)

Valida o movimento para ``destino``. Retorna (permitido, mensagem).

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[bool, str]`.

#### `_aplicar(mapa: Mapa, estado: EstadoJogo, aresta: Aresta) -> tuple[Movimento, EstadoJogo]`

[Linhas 82–91](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L82-L91)

Aplica uma aresta já validada.

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[Movimento, EstadoJogo]`.
Expressões de retorno: `(Movimento(aresta.origem, aresta.destino, aresta.custo, porta_aberta), novo)`.

#### `mover(mapa: Mapa, estado: EstadoJogo, destino: str) -> tuple[Movimento, EstadoJogo]`

[Linhas 94–101](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L94-L101)

Executa o movimento (usado pelo modo manual). Levanta erro se inválido.

Exceções explícitas: `MovimentoInvalidoError`.
Retorno anotado: `tuple[Movimento, EstadoJogo]`.
Expressões de retorno: `_aplicar(mapa, estado, aresta)`.

#### `gerar_sucessores(mapa: Mapa, estado: EstadoJogo) -> list[tuple[Movimento, EstadoJogo]]`

[Linhas 104–114](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L104-L114)

Todos os pares (movimento, novo estado) permitidos a partir de ``estado``.

A ordem segue a lista de adjacência do grafo, o que torna BFS e DFS
determinísticas. Custo: O(grau(posição)).

Exceções explícitas: nenhuma.
Retorno anotado: `list[tuple[Movimento, EstadoJogo]]`.
Expressões de retorno: `sucessores`.

#### `verificar_vitoria(mapa: Mapa, estado: EstadoJogo) -> bool`

[Linhas 117–118](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L117-L118)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `estado.posicao == mapa.destino and mapa.pistas_necessarias <= estado.pistas`.

#### `reproduzir_caminho(mapa: Mapa, destinos: list[str], inicial: EstadoJogo | None=None) -> EstadoJogo`

[Linhas 121–126](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/regras.py#L121-L126)

Aplica uma sequência de destinos com as regras (útil para validar soluções).

Exceções explícitas: nenhuma.
Retorno anotado: `EstadoJogo`.
Expressões de retorno: `estado`.

## `veridia.jogo.sessao`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py)

Sessão do jogo: progressão, selos e histórico (separados das regras dos enigmas).

A sessão não sabe COMO cada enigma funciona; ela só:
- cria as cinco fases;
- encaminha ações para a fase atual (``executar``), por nome;
- registra o histórico de ações relevantes (lista ligada, em ordem);
- concede o selo da fase quando ``fase.esta_concluida()`` se torna verdadeiro;
- controla a fase atual e o desbloqueio (fase N exige o selo N-1);
- reinicia fases individualmente.

Decisão: selos são conquistas permanentes da sessão. Reiniciar uma fase NÃO
remove selos. A Auditoria Final (Fase 5), porém, reconfere o estado ATUAL
de cada fase — se uma fase concluída for reiniciada, a auditoria acusa a
inconsistência mesmo com o selo guardado.

Dependências declaradas: `__future__`, `dataclasses`, `typing`, `veridia.dados.gerador_registros`, `veridia.estruturas.lista_ligada`, `veridia.fases.base`, `veridia.fases.fase1_arquivo`, `veridia.fases.fase2_triagem`, `veridia.fases.fase3_mapa`, `veridia.fases.fase4_cofre`, `veridia.fases.fase5_auditoria`.

Testes por import direto: [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py), [tests/test_inspecao.py](../tests/test_inspecao.py), [tests/test_interface_modulos.py](../tests/test_interface_modulos.py), [tests/test_sessao.py](../tests/test_sessao.py).

### Classe `RegistroHistorico` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `ordem: int`; `fase: int`; `acao: str`; `argumentos: str`; `sucesso: bool`; `mensagem: str`.

### Classe `SessaoJogo` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

#### `__init__(self, seed: int=SEED_PADRAO, *, inspecao: bool=False) -> None`

[Linhas 63–66](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L63-L66)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.inspecao`, `self.seed`.

#### `reiniciar_jogo(self) -> None`

[Linhas 68–77](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L68-L77)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.
Atribuições em atributos da instância: `self.fase_atual`.

#### `fase(self) -> Fase`

[Linhas 81–82](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L81-L82)

Exceções explícitas: nenhuma.
Retorno anotado: `Fase`.
Expressões de retorno: `self.fases[self.fase_atual]`.

#### `fase_liberada(self, numero: int) -> bool`

[Linhas 84–85](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L84-L85)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `numero in self.fases and (self.inspecao or numero == 1 or numero - 1 in self.selos)`.

#### `jogo_concluido(self) -> bool`

[Linhas 87–88](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L87-L88)

Exceções explícitas: nenhuma.
Retorno anotado: `bool`.
Expressões de retorno: `len(self.selos) == TOTAL_FASES`.

#### `_registrar(self, fase: int, acao: str, argumentos: str, resultado: ResultadoAcao) -> None`

[Linhas 90–93](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L90-L93)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `ir_para_fase(self, numero: int) -> ResultadoAcao`

[Linhas 95–102](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L95-L102)

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.fase_atual`.
Expressões de retorno: `ResultadoAcao.falha(f'Fase inexistente: {numero}. Use 1 a {TOTAL_FASES}.')`; `ResultadoAcao.falha(f'Fase {numero} bloqueada: conquiste antes o selo da fase {numero - 1}.')`; `ResultadoAcao.ok(f'Fase {numero} — {fase.titulo}. Objetivo: {fase.objetivo}')`.

#### `executar(self, acao: str, *args: Any, **kwargs: Any) -> ResultadoAcao`

[Linhas 104–129](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L104-L129)

Executa uma ação da fase atual, registra no histórico e concede o selo se o objetivo for atingido.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Atribuições em atributos da instância: `self.fase_atual`.
Expressões de retorno: `ResultadoAcao.falha(f"Argumentos inválidos para '{acao}': {erro}.")`; `ResultadoAcao.falha(f"Ação '{acao}' não existe na fase {numero}. Ações: {', '.join(fase.ACOES)}.")`; `resultado`.

#### `reiniciar_fase(self, numero: int | None=None) -> ResultadoAcao`

[Linhas 131–139](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L131-L139)

Reinicia uma fase (a atual, por padrão) sem afetar as demais nem os selos.

Exceções explícitas: nenhuma.
Retorno anotado: `ResultadoAcao`.
Expressões de retorno: `ResultadoAcao.falha(f'Fase inexistente: {numero}.')`; `resultado`.

#### `resumo(self) -> dict[str, Any]`

[Linhas 141–157](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/jogo/sessao.py#L141-L157)

Exceções explícitas: nenhuma.
Retorno anotado: `dict[str, Any]`.

## `veridia.modelos.__init__`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/__init__.py)

Modelos do domínio: registros de votação, evidências, estado do jogo e mapa.

Dependências declaradas: .

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

## `veridia.modelos.estado`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/estado.py)

Estado do jogo e sua representação canônica.

O estado é a *configuração completa* do jogo em um instante — não apenas a
posição. Dois estados na mesma sala, mas com pistas diferentes, são estados
diferentes: o jogador com mais pistas pode abrir portas que o outro não pode.

A chave canônica (``EstadoJogo.chave``) é uma tupla de tipos simples, com os
conjuntos convertidos em tuplas ORDENADAS. Isso garante que:

1. estados equivalentes produzem chaves iguais, independentemente da ordem em
   que as pistas foram coletadas;
2. chaves são totalmente comparáveis com ``<``, requisito da árvore AVL.

Dependências declaradas: `__future__`, `dataclasses`.

Testes por import direto: [tests/test_arvore_avl.py](../tests/test_arvore_avl.py), [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py), [tests/test_modelos.py](../tests/test_modelos.py).

### Classe `EstadoJogo` (sem base explícita)

Configuração imutável do jogo.

Atributos:
    posicao: id do vértice onde o jogador está.
    pistas: ids das evidências coletadas.
    portas_liberadas: ids das portas já abertas (permanecem abertas).
    energia: energia restante; cada movimento consome o custo da conexão.

Campos declarados: `posicao: str`; `pistas: frozenset[str] = field(default_factory=frozenset)`; `portas_liberadas: frozenset[str] = field(default_factory=frozenset)`; `energia: int = 0`.

#### `__post_init__(self) -> None`

[Linhas 38–41](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/estado.py#L38-L41)

Exceções explícitas: nenhuma.
Retorno anotado: `None`.

#### `chave(self) -> ChaveEstado`

[Linhas 43–55](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/estado.py#L43-L55)

Representação canônica, hashable e comparável do estado.

A energia faz parte da chave: dois estados idênticos exceto pela
energia não são equivalentes, pois o de menor energia pode não
conseguir completar o mesmo caminho.

Exceções explícitas: nenhuma.
Retorno anotado: `ChaveEstado`.
Expressões de retorno: `(self.posicao, tuple(sorted(self.pistas)), tuple(sorted(self.portas_liberadas)), self.energia)`.

#### `com(self, **alteracoes) -> 'EstadoJogo'`

[Linhas 57–59](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/estado.py#L57-L59)

Cria um novo estado alterando apenas os campos informados.

Exceções explícitas: nenhuma.
Retorno anotado: `'EstadoJogo'`.
Expressões de retorno: `replace(self, **alteracoes)`.

#### `__str__(self) -> str`

[Linhas 61–64](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/estado.py#L61-L64)

Exceções explícitas: nenhuma.
Retorno anotado: `str`.
Expressões de retorno: `f'[{self.posicao} | pistas={pistas} | portas={portas} | energia={self.energia}]'`.

## `veridia.modelos.evidencia`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/evidencia.py)

Evidências (pistas) que o jogador investiga em Verídia.

Dependências declaradas: `__future__`, `dataclasses`, `enum`.

Testes por import direto: [tests/test_modelos.py](../tests/test_modelos.py).

### Classe `TipoEvidencia` (str, Enum)

Contrato definido pelos campos e métodos a seguir.

### Classe `EstadoEvidencia` (str, Enum)

Contrato definido pelos campos e métodos a seguir.

### Classe `Evidencia` (sem base explícita)

Pista identificada por ``id`` único (usado como chave na AVL).

Campos declarados: `id: str`; `tipo: TipoEvidencia`; `descricao: str`; `estado: EstadoEvidencia = EstadoEvidencia.OCULTA`.

#### `com_estado(self, novo_estado: EstadoEvidencia) -> 'Evidencia'`

[Linhas 33–35](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/evidencia.py#L33-L35)

Devolve uma cópia com outro estado (a evidência original não muda).

Exceções explícitas: nenhuma.
Retorno anotado: `'Evidencia'`.
Expressões de retorno: `replace(self, estado=novo_estado)`.

#### `validar_evidencia(evidencia: Evidencia) -> list[str]`

[Linhas 38–48](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/evidencia.py#L38-L48)

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `erros`.

## `veridia.modelos.mapa`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/mapa.py)

Mapa de uma fase: vértices (locais), conexões, pistas, portas e destino.

Dependências declaradas: `__future__`, `dataclasses`, `veridia.estruturas.grafo`, `veridia.modelos.evidencia`.

Testes por import direto: [tests/test_modelos.py](../tests/test_modelos.py).

### Classe `Vertice` (sem base explícita)

Contrato definido pelos campos e métodos a seguir.

Campos declarados: `id: str`; `nome: str`; `pista: str | None = None`.

### Classe `Mapa` (sem base explícita)

Configuração estática de uma fase.

O mapa NÃO muda durante o jogo; o que muda é o ``EstadoJogo``.

Atributos:
    vertices: locais por id.
    grafo: conexões (lista de adjacência) com custos e portas.
    evidencias: catálogo de evidências por id.
    inicio / destino: ids dos vértices de partida e de chegada.
    pistas_necessarias: pistas que o jogador precisa ter para vencer.
    energia_inicial: energia disponível no começo da fase.

Campos declarados: `vertices: dict[str, Vertice]`; `grafo: Grafo`; `evidencias: dict[str, Evidencia]`; `inicio: str`; `destino: str`; `pistas_necessarias: frozenset[str] = field(default_factory=frozenset)`; `energia_inicial: int = 10`.

#### `pista_em(self, vertice_id: str) -> str | None`

[Linhas 41–42](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/mapa.py#L41-L42)

Exceções explícitas: nenhuma.
Retorno anotado: `str | None`.
Expressões de retorno: `self.vertices[vertice_id].pista`.

#### `validar_mapa(mapa: Mapa) -> list[str]`

[Linhas 45–71](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/mapa.py#L45-L71)

Checa a consistência interna do mapa. Lista vazia = mapa válido.

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `erros`.

## `veridia.modelos.registro`

[Arquivo publicado](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/registro.py)

Registro de votação fictício.

Cada registro representa um evento de votação em uma urna de uma eleição
FICTÍCIA de Verídia. Não há candidatos, partidos ou resultados reais: a
opção votada é apenas um código como ``"OPC-A"``.

Dependências declaradas: `__future__`, `dataclasses`, `datetime`, `enum`, `typing`.

Testes por import direto: [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py), [tests/test_modelos.py](../tests/test_modelos.py), [tests/test_ordenacao.py](../tests/test_ordenacao.py).

### Classe `StatusRegistro` (str, Enum)

Situação do registro após a apuração do jogo.

### Classe `RegistroVotacao` (sem base explícita)

Um evento de votação.

``frozen=True`` torna o registro imutável: os algoritmos de ordenação
reorganizam *referências* para registros, sem nunca alterar o conteúdo.

Campos declarados: `id: str`; `zona: int`; `secao: int`; `codigo_opcao: str`; `horario: time`; `status: StatusRegistro = StatusRegistro.VALIDO`.

#### `chave_zona_secao_horario(self) -> tuple[int, int, time]`

[Linhas 47–49](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/registro.py#L47-L49)

Chave composta principal do jogo: (zona, seção, horário).

Exceções explícitas: nenhuma.
Retorno anotado: `tuple[int, int, time]`.
Expressões de retorno: `(self.zona, self.secao, self.horario)`.

#### `validar_registro(registro: RegistroVotacao) -> list[str]`

[Linhas 52–69](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/registro.py#L52-L69)

Retorna a lista de problemas encontrados (lista vazia = registro válido).

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `erros`.

#### `validar_registros(registros: Iterable[RegistroVotacao]) -> list[str]`

[Linhas 72–82](https://github.com/ariel-velardo/urna-logica-veridia/blob/5fe2d344b3b30e80efae4f64cf1ca636e26f7221/veridia/modelos/registro.py#L72-L82)

Valida cada registro e a unicidade dos IDs do conjunto.

Exceções explícitas: nenhuma.
Retorno anotado: `list[str]`.
Expressões de retorno: `erros`.
