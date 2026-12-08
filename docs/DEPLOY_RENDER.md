# Deploy no Render

Consolidação: 08/12/2026. Esta página documenta configuração e procedimentos;
nenhum deploy ou ajuste no serviço foi executado nesta rodada documental.
O autor informou deploy bem-sucedido em 08/12/2026, com código de referência
`5fe2d344b3b30e80efae4f64cf1ca636e26f7221`, e homologou a abertura pública.
Aplicação: https://urna-logica-veridia.onrender.com; saúde:
https://urna-logica-veridia.onrender.com/health. O estado do painel Render
não foi auditado diretamente por esta consolidação.

Usar **Web Service**, mantendo Python/NiceGUI e os arquivos na raiz.

| Campo | Valor |
|---|---|
| Repositório | `ariel-velardo/urna-logica-veridia` |
| Branch | `main` |
| Runtime / plano | Python / Free |
| Root Directory | Em branco |
| Build Command | `python -m pip install -r requirements-interface.txt` |
| Start Command | `python -m veridia.interface.app --host 0.0.0.0 --porta "$PORT" --sem-navegador` |
| Health Check Path | `/health` |
| `PYTHON_VERSION` | `3.11.9` |
| `PYTHONUNBUFFERED` | `1` |
| `VERIDIA_ENV` | `production` |
| `VERIDIA_STORAGE_SECRET` | Gerar segredo privado aleatório no painel, com pelo menos 32 caracteres |
| `PORT` | Valor fornecido pelo Render |
| Auto Deploy inicial | Desativado até homologação |
| Banco / disco / Redis / Docker | Não necessários |

O start command usa shell Linux. O app também lê PORT automaticamente,
adota host público em produção e desativa navegador/reload. Sem segredo
privado válido, falha antes de iniciar. Não use 000 como segredo.
`/health` não cria partidas: sondagens não consomem vagas de sessão.

As versões comuns da base estão fixadas em requirements/constraints.
O extra Linux do Uvicorn, uvloop 0.22.1, também está fixado; não foi executado
em Windows. [Versão publicada no PyPI](https://pypi.org/project/uvloop/0.22.1/).
A CI Ubuntu 24.04 instala, testa e executa `python scripts/smoke_servidor.py`.
O smoke gera segredo efêmero e encerra só seu processo; não o revela.

## Estado e limites

Uma instância/processo, sem múltiplos workers. Até 100 navegadores; sessões
desconectadas expiram após duas horas sem atividade, com limpeza ao acessar
o gerenciador. Abas conectadas não expiram durante a inspeção.
A interface limita o histórico a 2.000 ações por partida/laboratório.
Solver, sugestões, comparação e auditoria compartilham trava no servidor
e intervalo de um segundo por navegador em produção. O intervalo local
é zero; testes verificam explicitamente a configuração limitada.

Permanecem os cenários atuais, 30 registros e oito candidatos. Não há
upload, mapa livre, timeout ou capacidade de carga prometida. As buscas
são síncronas; a comparação executa nove buscas. Teste duas pessoas antes
de divulgar o link amplamente.

O Free pode hibernar após 15 minutos sem tráfego; a retomada leva cerca de
um minuto. Reinício/redeploy/hibernação perdem as partidas em memória.
Conferir cotas no painel antes da aula; não prometer persistência ou
disponibilidade contínua. [Limites oficiais](https://render.com/docs/free).

Depois do deploy, testar HTTPS/WebSocket, duas sessões, inspeção, downloads,
reconexão e reinício. HTTP 200 isolado não homologa esses fluxos.
Referências: [Web Services](https://render.com/docs/web-services) e
[Python Version](https://render.com/docs/python-version).
Na preparação histórica descrita originalmente, nenhum serviço havia sido
criado. O deploy posterior foi informado pelo autor, conforme atualização acima.

## Instalar, atualizar e recuperar

Windows e Linux locais: [README](../README.md). Reutilize a `.venv` Python
3.11.9; `requirements-interface.txt` inclui motor/testes de requirements.txt
e UI. `constraints.txt` fixa dependências transitivas. Não existe render.yaml:
os campos do serviço são configurados no painel, conforme tabela acima.

Para futura atualização funcional autorizada: revisar diff, instalar versões
fixadas em ambiente de validação, executar testes, pip check e smoke,
confirmar CI e homologar fluxos humanos afetados. No painel, conferir serviço,
branch e commit antes de iniciar deploy. Monitorar build, início e health;
verificar canal de eventos, inspeção e downloads. Não interpretar apenas
HTTP 200 como validação de todos os fluxos.

Para rollback autorizado: consultar Deploys, identificar última versão boa
e usar a operação de rollback disponível no painel. Confirmar SHA e repetir
smoke/homologação afetada. Não reescrever main com force push. Reinício e
rollback perdem partidas. Limites atuais e disponibilidade dessa operação
devem ser conferidos no plano do serviço.

## Diagnóstico operacional

| Sintoma | Conferir | Fonte do projeto |
|---|---|---|
| Build falha | Runtime 3.11.9, raiz vazia, arquivo de requirements e resolução de versões; ler primeira exceção, não só último código | requirements-interface.txt, constraints.txt, CI |
| Aplicação não inicia | Segredo privado >=32 caracteres, VERIDIA_ENV, PORT inteiro no intervalo e start command | interface/app.py::main e test_producao.py |
| Health 404 | main chamou registrar_endpoints e iniciou versão esperada | registrar_endpoints, health e smoke_servidor.py |
| Interface abre mas botões não respondem | Logs, conexão WebSocket e reconexão do cliente; sessão expirada/aba antiga | raiz e ContextoTela |
| Busca recusada | Trava global, intervalo de 1 s e limite de ações; aguardar conforme mensagem | GerenciadorSessoes e ContextoTela |
| Partida desaparece | Reinício/hibernação/expiração; não há recuperação persistente | GerenciadorSessoes |

Logs: painel do serviço, eventos de deploy, saída de build e runtime.
Não copie valores de ambiente ou URLs privadas de deploy para relatórios.
O endpoint health retorna apenas status; não revela o SHA implantado.
O código 000 é público e não deve ser confundido com o segredo privado.

## Publicar documentação sem deploy

Conforme [documentação oficial do Render](https://render.com/docs/deploys#skipping-an-auto-deploy),
`[skip render]` ou `[render skip]` na mensagem do commit suprime auto-deploy
da alteração. Esta consolidação usa `[skip render]`, sem mudar configuração
de produção. Não foi chamado deploy hook ou comando de deploy.

O [plano gratuito](https://render.com/docs/free) informa hibernação após
15 minutos sem tráfego HTTP/mensagens WebSocket e retomada em cerca de um
minuto. Sistema de arquivos é efêmero e, neste projeto, as partidas já
dependem da memória do processo. Cotas devem ser consultadas antes da aula.
Não há teste de carga ou garantia de 100 jogadores simultâneos.
