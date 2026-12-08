# Testes, qualidade e corretude

Atualização: 08/12/2026. Base: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
[Catálogo completo com nomes reais](CATALOGO_TESTES.md).

## Estratégia existente

A suíte em pytest combina estruturas isoladas, regras, integração de fases,
solvers, interface simulada e configuração operacional. `pyproject.toml`
define raiz em pythonpath, tests como diretório e saída -q; o escopo de
loop asyncio é por função. Não há medição de cobertura de linhas/branches.
220 testes aprovados significa casos executados, não 100% de cobertura.

| Arquivos | Componentes e comportamentos |
|---|---|
| test_modelos.py | Tipos, validação, seed e chave completa |
| test_fila_pilha.py | FIFO/LIFO, aliases, tamanho e estruturas vazias |
| test_lista_ligada.py | Extremidades, índices, busca, remoção e percursos |
| test_grafo.py | Vértices, arestas, direções e recusa atômica |
| test_arvore_avl.py | Quatro rotações, duplicatas, alturas, balanceamento e busca |
| test_ordenacao.py | Casos-limite, estabilidade, ordem, contagens e entrada preservada |
| test_regras.py | Portas, energia, coleta, vitória e reprodução de caminhos |
| test_solver.py | Ordem conhecida, ciclos, AVL, caminho e cenário sem solução |
| test_solver_recursivo.py | Casos-base, rastro, árvore de pais, métricas e DFS |
| test_fase1_arquivo.py | Seleções, integridade e critério de conclusão |
| test_fase2_triagem.py | Movimentação, conservação, desfazer e solver por ações |
| test_fase3_mapa.py | Consultas, bloqueios, desfazer e soluções reexecutadas |
| test_fase4_cofre.py | Equivalência, classificação, rotações e buscas |
| test_fase5_auditoria.py | Integração, inconsistências e revalidação após reinício |
| test_sessao.py | Progressão, selos, ações e histórico |
| test_interface_app.py | Usuário simulado, navegação, cinco fases, evento do mapa e downloads |
| test_interface_modulos.py | SVG derivado do estado, contexto, JSON/HTML e origem |
| test_inspecao.py | Navegação livre e preparação legítima da demonstração |
| test_docente_estado.py | Modos/memórias, contexto antigo, limites e liberação de trava |
| test_interface_docente.py | Código, cinco acessos, laboratório, retorno e health sem sessão |
| test_producao.py | Segredo, porta, argumentos e defaults de produção |
| test_publicacao.py | Conteúdo essencial do pacote de publicação |
| test_exportacao.py | Seleção, exclusões, integridade e artefatos explícitos do ZIP original |
| test_demos.py | Comandos de terminal com cenários conhecidos |

`tests/auxiliares.py` oferece apoio à suíte. Há 24 arquivos test_*.py; número
de funções AST difere dos casos por parametrização. Testes das estruturas
usam implementações reais; os de configuração substituem o ponto de início
do servidor quando apropriado. Não são testes de carga do Render.

## Interface simulada e isolamento

`nicegui.testing.user_simulation(root=app.raiz)` abre rotas e interage com
componentes sem navegador real. Um `GerenciadorSessoes` novo por teste evita
partilhas de estado. `should_see` aguarda o refresh assíncrono. O teste
despacha `veridia_local` ao listener e verifica um movimento, mas não prova
clique físico do mouse no SVG. Downloads são respostas reais no simulador;
layout impresso e dois navegadores reais têm homologação separada.

`test_health_check_nao_cria_sessoes` exige bootstrap explícito de endpoints,
pois o simulador reinicializa rotas. Não foi removida a verificação nem
trocada por mock apenas para passar. Modo docente testa código incorreto,
acesso sem selo, auditoria incompleta/demonstração e retorno ao normal.

## Evidências e temporalidade

| Marco | Registro e interpretação |
|---|---|
| Fundação | 89 aprovados, registro histórico de IA |
| Motor | 162 aprovados, 89 anteriores +73 |
| Interface | 183 aprovados, +21 |
| Conferência/entrega | 184 após regressão; 185 após empacotamento acadêmico |
| Inspeção/produção | 35 novos casos; 220 aprovados em Windows em 31,49 s |
| Dependências/smoke local | pip check sem inconsistências; raiz e /health HTTP 200 com processo efêmero |
| Linux | Run 47977449912 e job 147178242461 success; labels ubuntu-24.04; instalação, pip check, suíte e smoke success |
| Render | Deploy de 08/12/2026 e abertura relatados pelo autor; sem novo deploy nesta rodada |

Os metadados de run/job foram relidos pela API GitHub. Logs detalhados
retornaram HTTP 403. Assim, o total de 220 no Ubuntu é atribuído ao relato
do autor e ao registro consolidado, enquanto sucesso das etapas foi
confirmado diretamente. Horário API 08/12/2026 03:16:02 UTC corresponde a
00:16:02 de São Paulo. Link:
[execução de referência](https://github.com/ariel-velardo/urna-logica-veridia/actions/runs/47977449912).
Sem nova suíte ou benchmarks nesta consolidação documental.

## Execução e diagnóstico

Na raiz, com a `.venv` do projeto ativada:

```text
python -m pytest -p no:cacheprovider
python -m pytest tests/test_fase2_triagem.py -q
python -m pytest tests/test_grafo.py -k bidirecional -vv --tb=short
python -m pytest tests/test_interface_docente.py -vv --tb=long
python -m pip check
python scripts/smoke_servidor.py
```

O filtro -k depende do nome exato, disponível no catálogo. Para reproduzir
falha, registre comando, Python/dependências, seed, modo, ação e estado
anterior; execute caso isolado e depois o grupo afetado. Em mudança do
motor/interface, execute a suíte integral, sem reduzir expectativas para
obter aprovação. Atualizações documentais puras usam verificação de links,
dados derivados e artefatos, conforme autorização desta rodada.

Novo teste deve observar o resultado: estado anterior/posterior, feedback,
conservação e caminho válido. Use dados fictícios e seeds; teste inválido e
caso-limite. Para mudança de regra, demonstre falha antes da correção,
teste motor e solvers pela mesma regra, e mantenha isolamento do gerenciador.

## Defeitos históricos relevantes

| Defeito | Causa e correção histórica | Evidência/regressão |
|---|---|---|
| Conexão bidirecional parcialmente inserida após recusa | Inversa era validada depois da primeira escrita; validar ambas antes | test_grafo.py, registro da rodada 4 com falha antes e sucesso depois |
| Porta do Arquivo contornável | Caminho via Ponte não exigia lacre; adicionada passagem_ponte | Registro IA bloco 5, mapa e caminhos em test_regras.py/test_solver.py |
| Mensagem desaparecia após refresh | pop consumia mensagem em renderização assíncrona; usar get e limpeza explícita | Registro IA rodada 3 e test_interface_app.py |
| Clique acumulava handlers | ui.on em tela redesenhada; registrar uma vez na raiz | test_interface_app.py verifica exatamente um movimento por evento |
| Origem manual/solver incoerente | Trilha incompleta recebia origem manual; revalidar e separar referência | test_fase5_auditoria.py e histórico rodada 2 |
| Sugestão visual antiga no mapa | Solução ficava na tela após movimento; invalidar exibição | Registro IA rodada 3 e testes de interface |
| CI sem Python 3.11.9 no runner novo | ubuntu-latest escolheu Ubuntu 26.04; fixado ubuntu-24.04 | Commit 5fe2d34 e run aprovado |

Alguns registros históricos não identificam um teste nominal exclusivo de
cada detalhe visual. Nesses casos, o grupo é indicado como navegação e não
como prova inventada de regressão específica. Não foram corrigidos novos
defeitos de jogo nesta rodada. Pendências: [HOMOLOGACAO_MANUAL.md](HOMOLOGACAO_MANUAL.md).
