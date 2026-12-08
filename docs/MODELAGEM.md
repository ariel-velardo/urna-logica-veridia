# Modelagem do domínio e dos dados

Atualização: 08/12/2026. Base: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
Tipos e assinaturas completos: [REFERENCIA_API.md](REFERENCIA_API.md).

## Entidades e contratos

| Entidade/local | Campos e tipos | Restrições, validação e ciclo de vida |
|---|---|---|
| `RegistroVotacao`, modelos/registro.py | id:str, zona:int, secao:int, codigo_opcao:str, horario:datetime.time, status:StatusRegistro | Dataclass frozen. Validador exige id não vazio, zona/seção inteiros positivos (bool recusado), opção conhecida, horário 08:00–17:00 e enum. Unicidade em validar_registros. Nasce no gerador e permanece no lote/resultado sem mutação |
| `StatusRegistro` | VALIDO, SUSPEITO, DUPLICADO, ANULADO | Status DUPLICADO é atributo fictício; não implica id duplicado no lote |
| `Evidencia`, modelos/evidencia.py | id:str, tipo:TipoEvidencia, descricao:str, estado:EstadoEvidencia=OCULTA | Frozen; validar_evidencia confere textos/enums. com_estado cria cópia. Tipos DOCUMENTO, LOG_URNA, LACRE, TESTEMUNHO, REGISTRO_HORARIO. Estados OCULTA, COLETADA, ANALISADA, DESCARTADA |
| `Vertice`, modelos/mapa.py | id:str, nome:str, pista:str ou None | Frozen; pista referencia catálogo. Mapa valida coincidência do id e existência da pista |
| `Aresta`, estruturas/grafo.py | origem:str, destino:str, custo:int=1, porta:str ou None, pistas_exigidas:frozenset[str] | Frozen; converte conjunto. Grafo exige vértices existentes, custo positivo, sem laço/duplicata, id de porta quando há exigências. Validação não é de esquema completo de tipos arbitrários |
| `Mapa`, modelos/mapa.py | vertices:dict, grafo:Grafo, evidencias:dict, inicio/destino:str, pistas_necessarias:frozenset, energia_inicial:int | Dataclass mutável, tratada como configuração estática pelas regras. validar_mapa confere ids, pistas, portas, início/destino e energia não negativa. Não prova existência de solução |
| `EstadoJogo`, modelos/estado.py | posicao:str, pistas:frozenset[str], portas_liberadas:frozenset[str], energia:int | Frozen; converte pistas/portas em frozenset. Não valida sozinho energia ou pertinência ao mapa. Transições válidas vêm das regras. com cria substituição |
| `Movimento`, jogo/regras.py | origem/destino:str, custo:int, porta_aberta:str ou None | Frozen; produzido ao aplicar aresta válida. Representa ação, não nova conexão física |
| `Instantaneo`, fases/fase2_triagem.py | tupla de quatro tuplas de ids | Fila frente→fim, pilha base→topo, custódia e arquivo. Comparável, usado como chave; restaurar reconstrói coleções, não o histórico |
| `EstadoCandidato`, fase4_cofre.py | rotulo:str, estado:EstadoJogo, descricao:str | Frozen; rótulos únicos no construtor da fase. A–H são exemplos didáticos, com pistas próprias de autenticação/lacre, distintos do catálogo do mapa |
| `ResultadoAcao`, fases/base.py | sucesso:bool, mensagem:str, dados:dict[str,Any] | Frozen superficialmente: o dict não se torna imutável. ok/falha são fábricas. Consulta crua é encapsulada pela sessão em dados['estado'] |
| `RegistroHistorico`, jogo/sessao.py | ordem:int, fase:int, acao:str, argumentos:str, sucesso:bool, mensagem:str | Frozen; anexado à lista ligada em ações não classificadas como consulta e reinícios. Ações rejeitadas antes do despacho podem não gerar registro |
| `SessaoJogo` | seed:int, inspecao:bool, fases:dict[int,Fase], selos:set[int], fase_atual:int, historico:ListaLigada | Cria cinco controladores; fase N exige selo N−1, salvo inspeção. Selos 1–5 permanentes até reiniciar_jogo. Reiniciar fase preserva demais e selos |
| `MetricasOrdenacao` | algoritmo:str, n/comparacoes/movimentacoes:int, tempo_segundos:float | Mutável durante núcleo; tempo começa após cópia inicial; não mede total da chamada |
| `ResultadoBusca`, busca/solver.py | algoritmo:str, encontrou:bool, estado_final:E ou None, acoes:list, estados_caminho:list, ordem_visita:list, contadores:int, visitados:ArvoreAVL, tempo:float, fronteira:int, rastro:list[PassoRecursao] | Criado por busca. comprimento=len(acoes); custo soma atributo custo ou 1. Visitados associa chave a (pai,ação,estado). Sem solução, caminho vazio; não confundir custo 0 do vazio com solução gratuita |
| `PassoRecursao` | profundidade:int, evento:str, estado:Any | Frozen; eventos chamada, caso_base_repetido, caso_base_objetivo, retorno_sucesso, sem_saida. Retido no ResultadoBusca |
| `RelatorioAuditoria`, fase5_auditoria.py | consistente:bool, selos:list[int], algoritmos:str, origem_trilha:str, caminho:list[str], contagens:int, tempos:float, metricas_ordenacao:dict, custodia:list, evidencias_ordenadas:list[dict], verificacoes:list[dict], inconsistencias:list[str] | Snapshot da última auditoria, substituído na execução seguinte. Sete verificações com nome/ok/detalhe. consistente significa ausência de inconsistências nessa execução |
| `GerenciadorSessoes`, interface/estado.py | dicionários por identificador, modos, memórias, atividade, conexões, revisões e última busca | Estado volátil de um processo. Descartar remove referências do identificador. Normal e dois laboratórios independentes |
| `ContextoTela` | identificador:str, gerenciador, callbacks, _revisao:int, _memoria:dict | Contexto de aba, sincronizado na rota; callbacks antigos recusados. Não é uma partida persistente |

Dataclasses frozen protegem atribuições de campos, não validam automaticamente
todos os tipos em runtime. Os validadores são funções explícitas e nem todos
os construtores os chamam. Código de manutenção deve chamar os validadores
nos pontos de entrada apropriados, sem prometer validação inexistente.

## Relações

```mermaid
classDiagram
    SessaoJogo "1" *-- "5" Fase
    SessaoJogo --> RegistroHistorico
    FaseMapaSecoes --> Mapa
    FaseMapaSecoes --> EstadoJogo
    Mapa --> Grafo
    Mapa --> Vertice
    Mapa --> Evidencia
    Grafo --> Aresta
    Grafo --> ListaLigada
    FaseCofreEstados --> ArvoreAVL
    FaseCofreEstados --> EstadoCandidato
    EstadoCandidato --> EstadoJogo
    ResultadoBusca --> ArvoreAVL
    ResultadoBusca --> PassoRecursao
    FaseAuditoriaFinal --> RelatorioAuditoria
    GerenciadorSessoes --> SessaoJogo
    ContextoTela --> GerenciadorSessoes
```

## Chave canônica e identidade

`(posicao, tuple(sorted(pistas)), tuple(sorted(portas_liberadas)), energia)`
é a identidade computacional do estado. Ordem de coleta não muda a identidade.
Mesma posição com pistas, portas ou energia diferentes é outro estado.
Energia permite distinguir retornos com menos recursos. Ordenar p pistas e d
portas custa O(p log p + d log d), com saída O(p+d); comparar tuplas não é
constante em geral. O(log V) de AVL pressupõe comparações de custo limitado.

Exemplo: `EstadoJogo('PRACA', {'b','a'}, set(), 18).chave()` produz
`('PRACA', ('a','b'), (), 18)`. A chave com energia 17 é distinta.
Não há tabela de banco ou id persistente dessa configuração.

## Dados reproduzíveis e exemplos

`gerar_registros(quantidade, seed=2026, num_zonas=5, secoes_por_zona=4)`
cria ids R00001… e horários por segundos na janela inclusiva. O gerador
local `random.Random(seed)` não altera a seed global. Os pesos de status
são 85/8/4/3. A fase 1 gera 30 registros e embaralha com outra instância
isolada da mesma seed. Não são probabilidades de anomalias reais.

Exemplo representativo, não transcrição da primeira linha do gerador:
`RegistroVotacao('R00001', 1, 2, 'OPC-A', time(9,30))`. O estado de
evidências no catálogo é OCULTA; as pistas efetivamente possuídas são ids
em `EstadoJogo.pistas`. Não se deve assumir que todo movimento modifica
`Evidencia.estado` do catálogo.

O mapa tem 9 locais, 12 conexões bidirecionais, 5 pistas e energia 18.
O grafo físico permanece o mesmo; o espaço de estados combina posição,
coleções e energia. Detalhes de cada conexão: [FUNCIONALIDADES.md](FUNCIONALIDADES.md).

## Ciclo de vida e relatórios

Iniciar servidor cria o gerenciador; abrir navegador cria a normal; entrar
na inspeção cria laboratório vazio; demonstração cria outro laboratório;
retornar restaura normal. Reiniciar servidor perde tudo. O cookie identifica
o navegador, mas não serializa a partida inteira. JSON/HTML são cópias para
inspeção e não possuem importação de partida implementada.

Histórico de sessão e pilhas de desfazer têm propósitos diferentes. Desfazer
triagem restaura o snapshot; desfazer mapa restaura Movimento/EstadoJogo.
O registro cronológico da sessão preserva a ação de desfazer. A auditoria
contém os selos antes da concessão do selo 5; estado posterior pode mudar
sem atualizar automaticamente um relatório já gerado. Execute nova auditoria.
