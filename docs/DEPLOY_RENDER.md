# Deploy no Render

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
Nenhum serviço foi criado por esta preparação.
