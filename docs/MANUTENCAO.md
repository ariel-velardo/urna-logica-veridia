# Manual de manutenção e evolução

Atualização: 08/12/2026. Base publicada:
`5fe2d344b3b30e80efae4f64cf1ca636e26f7221`. Os procedimentos descrevem como
manter o projeto; as evoluções propostas **não foram implementadas** nesta
rodada. [Arquitetura](ARQUITETURA.md), [APIs](REFERENCIA_API.md) e
[catálogo de testes](CATALOGO_TESTES.md) são os pontos de navegação.

## Assumir o projeto

Leia README, COMECE_AQUI, índice, checkpoint e continuidade. Confira branch,
HEAD e mudanças locais antes de editar. Reutilize `.venv` Python 3.11.9;
não atualize dependências implicitamente. A fonte de verdade da regra está
no motor, não no rótulo da tela. Localize texto com `rg`, depois siga
`tela → ContextoTela.agir → SessaoJogo.executar → fase → regra/estrutura`.
Os nomes de ações permitidos estão em `Fase.ACOES` de cada controlador.

## Diagnosticar uma falha

1. Registre ambiente, modo normal/inspeção/demonstração, fase, seed,
   operação, argumentos, estado anterior e mensagem observada.
2. Reproduza com teste existente ou caso mínimo, usando implementações reais.
   Separe regra, estado, UI, transporte e infraestrutura.
3. Para mapa, consulte `validar_movimento`, `motivo_bloqueio` e chave completa.
   Para triagem, capture `instantaneo`; para AVL, verifique alturas/fatores.
4. Compare esperado com resultado, altere a causa e mantenha regressão.
5. Execute o teste afetado e suíte completa em mudança de comportamento.
   Não descarte teste porque falhou nem atribua usuário simulado a clique real.

## Procedimentos por área

| Objetivo | Arquivos e contratos a preservar | Testes e verificação necessários |
|---|---|---|
| Alterar regra da missão 1 | fase1_arquivo.py, CRITERIO_OBJETIVO, ordenacao.py e tela fase1.py; resultado/métricas referem-se à execução | test_fase1_arquivo.py, test_ordenacao.py e UI |
| Alterar regra de triagem | fase2_triagem.py: métodos de ação, ACOES_MOVIMENTO, snapshot e objetivo; solver usa esses mesmos métodos | test_fase2_triagem.py, estruturas e solver; aplicar solução manualmente |
| Alterar regra de movimento | jogo/regras.py; não criar versão de regra na tela/solver | test_regras.py, test_fase3_mapa.py, test_solver.py e recursivo |
| Alterar equivalência de estados | modelos/estado.py::chave e consumidor AVL/solver/cofre | test_modelos.py, AVL, fase4 e todos os solvers; revisar explosão de estados |
| Alterar objetivo/auditoria | fase5_auditoria.py, verificações, RelatorioAuditoria, exportacao.py e telas fase5/resultados | test_fase5_auditoria.py e exportações; verificar reinício de predecessoras |
| Alterar dados e acrescentar registros | gerador_registros.py, modelo/validador e quantidade na fase 1; ids únicos e seed isolada | test_modelos.py, fase1 e ordenação; não sobrescrever métricas históricas |
| Acrescentar vértices/conexões | dados/mapa_veridia.py, Grafo e validar_mapa; atualizar coordenadas SVG quando necessário | test_grafo.py, test_regras.py e solver; conferir clique e legibilidade |
| Alterar pistas/portas | Catálogo, Vertice.pista, pistas_necessarias e pistas_exigidas no mapa; compartilhar id por sentido | validar_mapa, test_regras.py, caminhos e auditoria; nova energia pode mudar solução |
| Adicionar ordenação (proposta) | Função com contrato lista+métricas em ordenacao.py, ALGORITMOS e seletores da UI | casos vazio/unitário/repetidos/inverso, entrada preservada, contagens e equivalência de chaves |
| Adicionar busca (proposta) | solver.py, BUSCAS e adaptadores/seletores; manter callbacks e ResultadoBusca | objetivo inicial, ciclo, sem solução, reconstrução e validação pelas regras; promessas de mínimo precisam prova específica |
| Mudar desenho de estruturas | interface/svg.py e componentes.py; consumir árvore/mapa reais | test_interface_modulos.py, UI e inspeção visual real |
| Acrescentar missão (proposta ampla) | Subclasse de Fase com ACOES, reiniciar, consultar e esta_concluida; sessao.py, TOTAL_FASES, dependências da auditoria, app.py, componentes, telas, instruções, demos/exportações | nova fase unitária, progressão, auditoria, UI e suíte completa; revisar escopo acadêmico antes da implementação |
| Acrescentar teste | tests/test_*.py, auxiliares e padrão do grupo | observar estado/resultado; gerenciador novo na UI; incluir inválido e caso-limite |
| Mudar gestão de sessões | interface/estado.py, ciclo connect/disconnect e bootstrap app.py | contexto antigo, modos, retorno, limites, expiração e navegadores; não compartilhar instância de jogo global |
| Atualizar dependência | requirements.txt, requirements-interface.txt, constraints.txt e .python-version quando justificado | autorização de instalação, pip check, suíte Windows/Linux, smoke e verificação visual NiceGUI |

Adicionar algoritmo/mission não significa que o projeto já tenha esse recurso.
Esta rodada só documenta. Mudanças do mapa devem preservar a ordem de
adjacência intencional, pois ela altera visita e caminho DFS. Energia na
chave pode ampliar muito o espaço; validar terminação/limites antes de
expor cenários maiores. O construtor Mapa não torna estruturas imutáveis;
trate a configuração como estática durante uma partida.

## Convenções e contratos internos

- Português nos nomes de domínio, classes PascalCase, funções/atributos snake_case.
- Tipos e código simples; biblioteca padrão no motor e dependências na UI.
- ResultadoAcao para ações; consulta em tipos simples; efeitos negativos
  de feedback documentados, sem promessa genérica de zero efeito.
- A interface não concede selos e não implementa regra alternativa.
- Não trocar estruturas/algoritmos próprios por bibliotecas prontas.
- Não criar caminhos vencedores fixos ou solvers paralelos.
- Registros frozen e estado por cópia; snapshot não é persistência.
- Validação explícita antes de mutação estrutural, inclusive aresta inversa.

## Regressão, publicação e recuperação

Para mudança funcional, rode testes afetados, suíte completa, `pip check`,
smoke e CI Linux. Realize os fluxos humanos afetados; clique e impressão
não são homologados por HTTP 200. Atualize requisitos, documentação,
REGISTRO_IA e CONTINUIDADE. Gere ZIP e confira conteúdo. Não faça commit/push
ou deploy sem autorização de escopo; a autorização de 08/12/2026 cobre
esta documentação, não mudanças futuras do jogo.

Publicação somente documental pode usar mensagem `[skip render]` para não
acionar deploy. Nesta rodada também se usa `[skip ci]` para não repetir
suíte sem mudança de comportamento. Para publicação futura do jogo, não
use essas marcas para esconder verificações necessárias. Veja
[Render](DEPLOY_RENDER.md) para build/start/ambiente e rollback.

Para recuperar versão anterior, primeiro preserve as alterações atuais em
commit/branch apropriados. Inspecione `git log` e o diff do commit candidato.
`git revert <commit>` cria mudança auditável; não use force push ou reset
destrutivo como rotina. Rollback no Render é operação separada e autorizada,
com perda das partidas em memória. Não foi executado aqui.

## Reprodutibilidade e documentação derivada

Não altere `METRICAS_RODADA4.json`. Nova rodada experimental deve gerar outro
arquivo, com Python/dependências, SO, seed, entradas, repetições, ordem,
tempos brutos e validação das saídas. Compare contagens e hipóteses antes
de tempos. Não misture tempos locais com hospedagem.

Após mudar código, regenere referência estática e matriz contra um commit
publicado correspondente. Os links atuais são permanentes à base indicada;
não atualize apenas o SHA sem conferir o conteúdo/linhas. Instruções e
ferramentas documentais: [REPRODUCAO_DOCUMENTAL.md](REPRODUCAO_DOCUMENTAL.md).

## Riscos, dúvidas e evoluções possíveis

Partidas voláteis, single process, chamadas síncronas e ausência de timeout
limitam escalabilidade. O limite de 100 ids é controle, não capacidade
homologada. Resultados de auditoria são snapshots; mudanças posteriores
requerem nova execução. Índice/candidatos arbitrários podem violar
pré-condições; validadores atuais não são um esquema universal de entrada.

Propostas: persistência versionada, busca de menor custo, timeout/cancelamento,
acessibilidade mais ampla e testes reais de navegador. Todas exigem novo
escopo e testes; persistência/multiworker alterariam bastante a arquitetura.
Dúvidas acadêmicas pendentes: conferir aulas/slides/livro, rubrica original,
convenção de movimentação aceita pela professora e curadoria pessoal.
Não há licença escolhida automaticamente ou nota atribuída.
