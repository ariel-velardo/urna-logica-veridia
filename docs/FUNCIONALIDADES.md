# Funcionalidades e regras das cinco missões

Atualização: 08/12/2026. Código-base:
`5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
As ações listadas são nomes reais do motor. Assinaturas e retornos:
[REFERENCIA_API.md](REFERENCIA_API.md). A interface utiliza rótulos amigáveis.

## Fluxo transversal

Início oferece Jogar, Resolver, Instruções, Resultados e Sair. Na partida
normal, fase N requer selo N−1. A sessão só concede selo ao verificar o
objetivo; abrir telas não basta. `reiniciar_fase` afeta uma fase e preserva
selos; `reiniciar_jogo` recria tudo. Consultas em `CONSULTAS` não entram no
histórico da sessão. Ações de desfazer são locais às fases 2/3; não existe
desfazer universal ou transação de todas as fases.

```mermaid
flowchart LR
    A[Arquivo íntegro e ordenado] --> B[Custódia válida]
    B --> C[Tribunal e pistas]
    C --> D[Cofre classificado e balanceado]
    D --> E[Auditoria consistente]
```

Inspeção libera navegação, preservando objetivos. Demonstração prepara
fases 1–4 por ações reais, não preenche um relatório pronto. Resultados e
downloads mostram a sessão ativa e sua origem. Ações em contexto de aba
antiga são recusadas após troca de modo. Os limites operacionais estão em
[ARQUITETURA.md](ARQUITETURA.md).

## Missão 1 — O Arquivo Embaralhado

Controlador: `FaseArquivoEmbaralhado`, `fases/fase1_arquivo.py`; tela:
`interface/telas/fase1.py`. Estado inicial: 30 registros gerados com seed
2026 e embaralhados; algoritmo, critério, resultado e métricas não definidos.
Entradas: lote validado, nome do algoritmo e critério.

| Ação | Regra e transição |
|---|---|
| `carregar_lote(registros)` | Recusa vazio, ids repetidos ou registros inválidos. Lote válido vira tuple e limpa execução anterior |
| `selecionar_algoritmo(nome)` | Aceita bubble_sort, merge_sort, quick_sort; desconhecido não substitui seleção |
| `selecionar_criterio(nome)` | Aceita zona_secao_horario, horario, id, status_horario |
| `executar_ordenacao()` | Exige duas seleções; ordena cópia; guarda resultado/métricas e verifica critério objetivo |
| `verificar()` | Reconfere resultado atual sem ordenar; sem resultado recusa |
| `comparar_algoritmos()` | Executa três algoritmos no lote com critério objetivo; devolve tabela sem substituir execução ativa |
| `consultar()` | Tamanho, seleções, disponibilidade, inconsistências e conclusão |

Conclusão: resultado presente e inconsistências vazias. O alvo é ordem
não decrescente por `(zona, secao, horario)` e conservação exata dos registros.
Duas AVLs por id detectam repetição, ausência, item estranho ou conteúdo
alterado; pares vizinhos detectam primeira inversão. O jogo valida a ordem
obtida, não simplesmente o nome do critério: em um lote particular outro
critério pode coincidir com o alvo. A seleção posterior não limpa sozinha
um resultado previamente calculado; métricas descrevem a última execução.

Ordenar com critério inadequado é uma operação executada que pode retornar
falha de objetivo, preservando o resultado para feedback. Métricas: n,
comparações, escritas e tempo do núcleo. Dependências: gerador, modelos,
ordenações e AVL. Manutenção: critérios em `ordenacao.py`, objetivo/tamanho
na fase, campos no modelo. Testes: `test_modelos.py`, `test_ordenacao.py`,
`test_fase1_arquivo.py`, `test_interface_app.py`.

## Missão 2 — A Central de Triagem

Controlador: `FaseCentralTriagem`, `fases/fase2_triagem.py`; tela `fase2.py`.
Inicial: fila E1,E2,E3,E4,E5,E6; pilha temporária vazia, capacidade 2;
custódia/arquivo vazios e histórico de retratos vazio. Alvo: E2,E4,E1,E6.
Construtor recusa ids de chegada repetidos e alvo com ids inexistentes;
não realiza validação exaustiva de todo cenário customizado.

| Ação | Origem → destino / restrição |
|---|---|
| `receber_na_custodia` | Frente da fila → fim da custódia; exige fila não vazia |
| `guardar_na_pilha` | Frente → topo; exige fila e espaço na pilha |
| `custodiar_da_pilha` | Topo → fim da custódia; exige pilha não vazia |
| `arquivar_da_fila` | Frente → fim do arquivo |
| `arquivar_da_pilha` | Topo → fim do arquivo |
| `desfazer` | Restaura último snapshot anterior a movimentação; exige histórico |
| `validar` | Lista problemas de ordem, itens pendentes e conservação |
| `sugerir_solucao(algoritmo)` | Calcula ações a partir do snapshot atual; não aplica |
| `consultar` | Coleções, frente/topo, capacidade, alvo e histórico |

Movimentos localmente permitidos podem tornar o objetivo inalcançável, por
exemplo arquivar E1. Não existe trava para impedir toda escolha ruim;
desfaça ou reinicie. Conclusão exige custódia exata, fila e pilha vazias e
contabilização de todas as evidências uma vez. Arquivo recebe E3/E5 no
cenário vitorioso, sem descartá-las do sistema.

`instantaneo` guarda quatro tuplas; `restaurar` recria estruturas próprias.
O solver genérico usa callbacks que criam cópias e chamam os mesmos cinco
métodos de movimento. BFS minimiza quantidade de ações; não há sequência
fixa codificada. A solução histórica padrão tem 7 ações. Sugestão informa
estados explorados; `resolver` devolve ResultadoBusca completo. Manutenção:
chegada/alvo/capacidade e métodos nesta fase; alterar regra exige testar
manual e solver. Testes: `test_fase2_triagem.py`, `test_fila_pilha.py`,
`test_lista_ligada.py`, `test_interface_app.py`.

## Missão 3 — O Mapa das Seções

Controlador: `FaseMapaSecoes`, `fases/fase3_mapa.py`; dados
`dados/mapa_veridia.py`; regras `jogo/regras.py`; tela `fase3.py`.
Inicial: PRACA, energia 18, pistas/portas vazias e pilha de movimentos vazia.

| Vértice | Nome | Pista coletada na chegada |
|---|---|---|
| PRACA | Praça Central | — |
| BIBLIOTECA | Biblioteca Municipal | ata_secao |
| CARTORIO | Cartório Eleitoral | lacre_rompido |
| ESCOLA | Escola (local de votação) | — |
| MERCADO | Mercado Público | testemunho_feirante |
| ARQUIVO | Arquivo Lacrado | log_urna |
| TORRE | Torre do Relógio | registro_horario |
| PONTE | Ponte Velha | — |
| TRIBUNAL | Tribunal de Verídia | — |

| Conexão bidirecional | Custo | Porta | Pistas exigidas na primeira passagem |
|---|---:|---|---|
| PRACA–BIBLIOTECA | 2 | — | — |
| PRACA–ESCOLA | 1 | — | — |
| PRACA–MERCADO | 1 | — | — |
| BIBLIOTECA–CARTORIO | 2 | — | — |
| ESCOLA–CARTORIO | 3 | — | — |
| ESCOLA–ARQUIVO | 2 | porta_arquivo | lacre_rompido |
| MERCADO–TORRE | 3 | — | — |
| MERCADO–PONTE | 2 | — | — |
| TORRE–PONTE | 1 | — | — |
| ARQUIVO–PONTE | 2 | passagem_ponte | lacre_rompido |
| PONTE–TRIBUNAL | 2 | portao_tribunal | log_urna, registro_horario |
| CARTORIO–TRIBUNAL | 4 | porta_lateral | ata_secao, log_urna, registro_horario |

Movimento atravessa uma conexão, exige energia suficiente, abre porta se
necessário e coleta pista automaticamente no destino. Uma porta aberta
permanece registrada nos dois sentidos por id compartilhado. Vitória:
TRIBUNAL com ata_secao, log_urna e registro_horario. Lacre não é condição
final direta, mas necessário para entrar no Arquivo; testemunho é distrator.

Ações: `mover(destino)`, `desfazer`, `solicitar_solucao(algoritmo)`,
`local_atual`, `conexoes_disponiveis`, `portas_bloqueadas`, `pistas_coletadas`,
`energia_restante`, `consultar`. Desfazer restaura estado anterior completo,
incluindo energia/pistas/portas. Destino inexistente, sem conexão, porta
sem pistas e falta de energia recusam sem movimento. Solver parte do estado
atual, registra `ultima_solucao` e não move. A tela invalida sugestão visual
após mudanças; o retrato interno da última busca não é uma solução sempre atual.

Caminhos alternativos existem pelas bifurcações Escola/Biblioteca e
Ponte/Cartório. Não se fixa solução no controlador. Métricas: energia,
trilha, custo, expansões, tempo e fronteira; histórico 18/15/14 em
[DESEMPENHO.md](DESEMPENHO.md). Alterar conexões afeta ordem de vizinhos e
resultados de DFS. Testes: `test_regras.py`, `test_grafo.py`,
`test_fase3_mapa.py`, `test_solver.py`, `test_solver_recursivo.py` e UI.

## Missão 4 — O Cofre dos Estados

`FaseCofreEstados`, `fases/fase4_cofre.py`; tela `fase4.py`; uma única
`ArvoreAVL`. Inicial: índice 0, árvore vazia, erros/buscas/rotações vazios.
Candidatos usam pistas didáticas próprias; não precisam ser estados
alcançáveis no mapa da missão 3.

| Rótulo | Configuração | Classificação esperada |
|---|---|---|
| A | PRACA, sem pistas/portas, energia 18 | Novo |
| B | PRACA, autenticacao, energia 18 | Novo |
| C | Igual A | Repetido de A |
| D | TORRE, autenticacao/lacre, energia 15 | Novo; provoca rotação esquerda |
| E | PRACA, sem pistas/portas, energia 17 | Novo |
| F | Igual D, ordem de pistas invertida | Repetido de D |
| G | ESCOLA, sem pistas/portas, energia 17 | Novo; provoca rotação direita |
| H | PRACA, autenticacao, porta_arquivo, energia 18 | Novo |

`classificar('novo'|'repetido')` consulta chave completa e mantém o primeiro
rótulo associado. Resposta semântica errada incrementa `erros`, sem avançar
índice ou alterar AVL. Resposta fora das opções ou após fim é recusada.
`comparar(rotulo_a,rotulo_b)` aponta atributos diferentes;
`buscar(estado)` registra a tentativa e retorna encontrado bool, sem tratar
ausência como falha operacional. `estrutura` serializa raiz/filhos,
altura/fator; `fatores` percorre em ordem. `consultar` reúne contadores.

Conclusão: todos os candidatos classificados, AVL balanceada e pelo menos
uma rotação observada. Cenários novos sem rotação podem jamais concluir:
isso é pré-condição de desenho do desafio, não defeito a contornar na UI.
Retratos antes/depois são árvores efetivas; o estado transitório sem
balancear no relatório acadêmico é reconstrução didática identificada.
Ao final há seis estados distintos. Testes: `test_fase4_cofre.py`,
`test_arvore_avl.py` e `test_interface_modulos.py`. Manutenção: candidatos,
objetivo, serialização e SVG, sem duplicar a AVL.

## Missão 5 — A Auditoria Final

`FaseAuditoriaFinal`, `fases/fase5_auditoria.py`; tela `fase5.py`. Recebe
referências às quatro fases e callback `obter_selos`. Inicial: relatório None.
`executar_auditoria(algoritmo_busca='BFS', algoritmo_ordenacao='merge_sort')`
recusa nomes inválidos antes de calcular; `consultar` expõe último relatório.

| Verificação | Condição |
|---|---|
| ordenacao_registros | Resultado presente, íntegro e com mesmas chaves da reordenação |
| custodia | Objetivo atual da fase 2 satisfeito |
| trilha | Trilha manual reexecutada e vitoriosa pelas regras |
| evidencias_necessarias | Estado final contém pistas exigidas |
| estado_final | Vitória pelas regras e energia não negativa |
| cofre | Objetivo atual da fase 4 satisfeito |
| selos | Selos 1–4 obtidos |

Solver sempre executado desde o início do mapa, mesmo havendo trilha manual.
Sem trilha manual válida, usa caminho de referência na apresentação e
mantém `trilha=False`: resolver não completa a missão manual. Ordena
evidências finais por `(tipo.value,id)` com o algoritmo selecionado, reutilizando
a API da fase 1. Relatório informa consistência, algoritmos, origem_trilha,
caminho, movimentos, energia, expansões, tempos, integridade, custódia,
verificações e inconsistências. A ordenação de evidências não possui
contador separado exportado; `metricas_ordenacao` corresponde aos registros.

Conclusão: último relatório consistente. Auditoria incompleta retorna
`sucesso=False` e guarda relatório negativo. Reiniciar predecessora não
retira selo; executar novamente a auditoria identifica estado atual
inconsistente. Um relatório já calculado é snapshot e não é atualizado
automaticamente ao modificar outra fase. Selos no relatório são obtidos
antes da concessão do quinto selo pela sessão.

Exportação: `relatorio_para_dict` → `identificar_origem` → JSON ou HTML;
não há gerador PDF do motor, importação de relatório para partida ou envio
externo. Os PDFs acadêmicos desta entrega são ferramentas documentais.
Testes: `test_fase5_auditoria.py`, `test_sessao.py`, `test_inspecao.py`,
`test_interface_app.py`, `test_interface_docente.py`. Manutenção: verificações
e dataclass na fase, serialização e telas de resultados/exportação.

## Instruções, resultados e saída

`telas/instrucoes.py` explica narrativa/controles; `resultados.py` exibe
resumo e histórico da sessão ativa e exporta somente relatório existente.
`resolver.py` cria desafios próprios, compara três algoritmos em três
energias e mostra passos já registrados. `sair.py` chama contexto: no modo
normal descarta a partida desse navegador; no laboratório retorna ao normal.
Não encerra o servidor para os demais jogadores.
