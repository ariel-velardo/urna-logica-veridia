# Arquitetura de software

Atualização: 08/12/2026. Implementação: commit
`5fe2d344b3b30e80efae4f64cf1ca636e26f7221`. [Índice](README.md).

## Contexto e execução

VERÍDIA é uma aplicação educacional Python em um processo servidor NiceGUI.
O navegador apresenta telas e envia eventos; as partidas e os laboratórios
vivem na memória Python. Não há banco, login, serviço eleitoral, dados reais
ou API REST para jogar. A rota HTTP explícita `/health` apenas informa saúde.

```mermaid
flowchart LR
    J[Jogador ou avaliador] --> N[Navegador]
    N <-->|HTTP e canal de eventos WebSocket| S[Servidor NiceGUI Python]
    S --> M[Motor VERÍDIA]
    S --> R[Partidas em memória]
    S --> X[Download JSON e HTML]
    GH[GitHub e Actions] -. código e CI .-> H[Render Web Service]
    H --- S
```

A arquitetura é organizada por responsabilidades, sem impor um framework
de domínio ou padrão arquitetural não declarado no código. O motor pode ser
utilizado no terminal e nos testes sem importar NiceGUI.

## Componentes e dependências

| Pacote/arquivo | Responsabilidade e armazenamento |
|---|---|
| `modelos/` | Dataclasses de registros, evidências, mapa e estado; validações explícitas |
| `dados/` | Lotes por seed e construção do mapa fictício |
| `estruturas/` | Nós próprios, fila, pilha, lista dupla, grafo e AVL |
| `algoritmos/ordenacao.py` | Ordenações, critérios e métricas |
| `jogo/regras.py` | Transições puras do mapa, coleta, bloqueios e vitória |
| `busca/solver.py` | Buscas genéricas por callbacks; AVL com pai/ação/estado |
| `fases/` | Controladores em memória, ações permitidas e objetivos |
| `jogo/sessao.py` | Cinco fases, fase atual, selos e histórico em lista ligada |
| `jogo/inspecao.py` | Preparação da demonstração por ações legítimas |
| `interface/estado.py` | Gerenciador por navegador, modos, memórias e revisão de contexto |
| `interface/app.py` | Bootstrap, subpáginas, diálogo docente, eventos e configuração |
| `interface/telas/` | Apresentação e callbacks; `ContextoTela.agir` encaminha ações |
| `componentes.py`, `svg.py`, `estilos.css` | Componentes visuais e SVG derivado do estado real |
| `exportacao.py` | Serialização JSON/HTML de relatório já calculado |
| `demos/`, `tests/`, `scripts/` | Terminal, verificação e ferramentas de entrega |

```mermaid
flowchart TD
    APP[app.raiz e subpáginas] --> T[Telas e componentes]
    T --> CT[ContextoTela]
    CT --> G[GerenciadorSessoes]
    CT --> S[SessaoJogo.executar]
    S --> F[Fases 1 a 5]
    F --> O[Ordenação]
    F --> B[Solver genérico]
    F --> RE[Regras do mapa]
    B --> RE
    B --> E[Estruturas próprias]
    F --> E
    RE --> MO[Modelos e mapa]
    F --> MO
    T --> SVG[svg.py]
    T --> EX[exportacao.py]
```

`solver.py` recebe `sucessores`, `objetivo` e `chave`. `resolver_mapa` adapta
esses callbacks às regras. Na triagem, `FaseCentralTriagem.resolver` gera
sucessores chamando os próprios métodos de movimentação em cópias. Não há
segunda lógica de movimento ou solução fixa.

## Uma ação do usuário

```mermaid
sequenceDiagram
    actor Pessoa
    participant Tela
    participant CT as ContextoTela
    participant Sessao as SessaoJogo
    participant Fase
    participant Motor as Regras e estruturas
    Pessoa->>Tela: clique ou seleção
    Tela->>CT: agir(numero, acao, argumentos)
    CT->>CT: validar revisão, histórico e limite operacional
    CT->>Sessao: ir_para_fase se necessário
    CT->>Sessao: executar(acao, argumentos)
    Sessao->>Fase: método em ACOES
    Fase->>Motor: validar e executar operação
    Motor-->>Fase: resultado ou novo estado
    Fase-->>Sessao: ResultadoAcao
    Sessao->>Sessao: registrar e verificar objetivo para selo
    Sessao-->>CT: resultado e eventual selo
    CT-->>Tela: feedback e atualização visual
```

Operações estruturalmente inválidas preservam o estado do enigma. A
mensagem de falha pode gerar histórico. Existem falhas após execução válida:
ordenar por critério inadequado grava resultado/métricas; errar uma
classificação incrementa `erros`; auditar incompleto gera relatório negativo.
Portanto `sucesso=False` não significa ausência de todo efeito observável.
Essas distinções constam em [requisitos](REQUISITOS_ENGENHARIA.md).

## Solver e relatório

```mermaid
sequenceDiagram
    participant Tela as Resolver ou fase
    participant Solver
    participant Regras
    participant AVL
    Tela->>Solver: resolver_mapa(mapa, algoritmo, inicial)
    Solver->>AVL: inserir chave e pai
    loop até objetivo ou fronteira esgotada
        Solver->>Regras: gerar_sucessores e verificar_vitoria
        Regras-->>Solver: ações e estados válidos
        Solver->>AVL: consultar/inserir chave completa
    end
    Solver->>AVL: seguir pais e reconstruir caminho
    Solver-->>Tela: ResultadoBusca, visita, métricas e rastro
```

O Resolver executa a busca e anima `ordem_visita` já registrada. O solver da
fase 3 sugere sem mover o jogador. A auditoria sempre executa solver, reordena
registros e evidências e reconfere as sete condições. O caminho de referência
não torna válida uma trilha manual ausente. `relatorio_para_dict` usa
`asdict`; a interface acrescenta a origem da sessão por cópia, chama
`relatorio_json` ou `relatorio_html`, e entrega o download. A exportação não
refaz o cálculo nem concede selos. O HTML é autocontido e escapa os textos.

## Sessões, modos e ciclo de vida

`app.storage.browser['id']` identifica o navegador. `GerenciadorSessoes`
guarda dicionários distintos para partida normal, inspeção e demonstração;
memórias de tela também são separadas. Uma revisão monotônica invalida
callbacks de abas antigas após troca de modo. Recarregar uma rota sincroniza
o contexto. Voltar ao normal descarta os laboratórios, restaurando a mesma
sessão normal. Código docente 000 não é autenticação.

```mermaid
stateDiagram-v2
    [*] --> Normal
    Normal --> Inspecao: codigo 000
    Inspecao --> Inspecao: inspecionar do zero
    Inspecao --> Demonstracao: preparar_demonstracao
    Demonstracao --> Inspecao: inspecionar do zero
    Demonstracao --> Demonstracao: preparar novamente
    Inspecao --> Normal: voltar
    Demonstracao --> Normal: voltar
    Normal --> [*]: encerrar ou expirar
```

Limites padrão: 100 identificadores, duas horas sem atividade para sessão
desconectada, limpeza oportunista ao consultar o gerenciador e 2.000 ações
por sessão na interface. Conexões abertas e buscas em curso não expiram.
Há trava global de operações custosas, com intervalo por navegador de 1 s
em produção e 0 localmente. Não é fila de tarefas, paralelismo de buscas ou
garantia de throughput. `SessaoJogo` diretamente não impõe todos os limites
da interface. O motor mantém selos mesmo após reiniciar fases; a auditoria
reconfere o estado atual ao ser executada novamente.

## Rotas e eventos

Subpáginas em `ui.sub_pages`: `/`, `/jogar`, `/docente`, `/fase/1` a
`/fase/5`, `/resolver`, `/instrucoes`, `/resultados`, `/sair`.
São navegação da aplicação, não endpoints REST das ações. `/docente`
reutiliza a tela Jogar; a autorização acadêmica e progressão vêm do modo.
`GET /health` retorna `{"status":"ok"}` sem criar sessão, registrado por
`registrar_endpoints`. `main` lê ambiente e argumentos e chama `ui.run`.

O SVG emite `veridia_local` com id do destino. O listener é registrado uma
vez em `raiz` e encaminha para `ContextoTela.ao_clicar_local`. A tela aplica
a mesma ação `mover` dos botões. NiceGUI controla o canal de eventos; o
projeto não implementa protocolo WebSocket próprio.

## Dependências e hospedagem

Motor: biblioteca padrão. UI: NiceGUI e suas dependências fixadas em
requirements/constraints. Testes: pytest e pytest-asyncio. GitHub Actions
instala e verifica em Ubuntu 24.04. Render executa um Web Service Python,
com porta do ambiente e segredo privado de cookie. Não há `render.yaml` no
repositório: os campos estão documentados em [DEPLOY_RENDER.md](DEPLOY_RENDER.md).
Reiniciar/hibernar perde a memória. Multiworker exigiria outra estratégia de
estado e não está implementado.
