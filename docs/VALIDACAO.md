# Evidências de validação do VERÍDIA

Consolidação: 08/12/2026. Código-base:
5fe2d344b3b30e80efae4f64cf1ca636e26f7221.

## Histórico de implementação e testes

Registro da base: 185 testes aprovados após conferência do enunciado,
regressão do grafo e inclusão de artefatos acadêmicos. A rodada de inspeção
adicionou 35 casos. Incrementos registrados: 190 em 21,84 s; 210 em 27,60 s;
integração intermediária com 214 aprovações e uma falha de identificador de
botão em teste novo, corrigida conforme o componente existente.

Resultado local final: **220 aprovados em 31,49 s**, zero falhas/ignorados,
com `.venv/Scripts/python.exe -B -m pytest -p no:cacheprovider --tb=short`.
Os 185 anteriores permaneceram presentes. pip check sem inconsistências;
smoke local de produção com raiz e /health HTTP 200, segredo efêmero e
PORT de ambiente, sem revelar segredo e encerrando só o subprocesso criado.

Cobertura nova: código docente, navegação sem selos artificiais, auditoria
incompleta/positiva, demonstração legítima, reinício, memórias/modos,
navegadores separados, contexto antigo, limites/trava, segredo/PORT,
health sem sessão, origem de exportações e pacote limpo. O bootstrap
registrar_endpoints preserva a verificação real de health no simulador.
Quantidade de casos não representa cobertura percentual de linhas/branches.

## Preservação e publicação anteriores

A comparação da base e da alternativa visual não incorporou redesign
automaticamente. A cópia independente foi conferida por hashes; registros
anteriores mencionam 91 arquivos iniciais e verificação posterior de 92
arquivos de origem/base/auditoria. A etapa anterior preservou hashes,
índice, status, HEAD e branch da origem; outros projetos não foram alterados.

Seleção inicial preparada: 106 arquivos. Após revisão pública, 99 foram
publicados e sete exclusões do índice permaneceram locais, sem apagar
arquivos. Commits: b99af72fb4a19e5aa00d5238b66b849e8c4ffa6e e
5fe2d344b3b30e80efae4f64cf1ca636e26f7221 (runner Ubuntu 24.04).
Essas contagens são históricas e não descrevem a documentação ampliada atual.

## CI e hospedagem

Run: https://github.com/ariel-velardo/urna-logica-veridia/actions/runs/47977449912.
API consultada nesta consolidação: run completed/success, SHA correto;
job 147178242461 success, label ubuntu-24.04. Etapas de instalação,
pip check, suíte e smoke success. Logs detalhados retornaram HTTP 403;
o total de 220 no Ubuntu também foi informado pelo autor, sem transcrição
inventada dos logs. O horário registrado de início é 08/12/2026 03:16:02 UTC.

O autor informou deploy Render bem-sucedido em 08/12/2026, com o commit
de referência. Aplicação pública: https://urna-logica-veridia.onrender.com.
Health: https://urna-logica-veridia.onrender.com/health. A consulta pelo
ferramenta web nesta consolidação não foi acessível; não é nova prova de
saúde ou auditoria do painel. Nenhum deploy executado nesta rodada.

## Homologação humana

HM-01 a HM-07 em HOMOLOGACAO_MANUAL.md registram os testes pessoais
relatados: abertura, bloqueio normal, códigos 123/000, cinco acessos,
missão 4 e contador 0/5. As capturas estão na conversa do ChatGPT.
Os testes simulados/HTTP não comprovam clique físico, impressão ou
isolamento entre dois navegadores reais. Revisão pessoal integral ainda
pendente, com correção da atribuição histórica de revisão externa do autor.

## Consolidação documental atual

Sem alteração de veridia/, tests/, dependências, workflow ou exportador
original. Não se repetiram suíte completa ou benchmarks. Foram preparados
documentos e ferramentas de apoio documental. Referência AST: 53 módulos;
matriz: seis abas, 24 conceitos, 57 requisitos, 24 arquivos de testes.
As 36 séries de tempos armazenados têm medianas/mínimos/máximos consistentes.

PDFs foram renderizados e inspecionados; relatório técnico em 11 páginas.
XLSX foi reaberto por leitor tipado, com 122 hyperlinks nativos, seis tabelas,
filtros e painéis. Fórmulas e ordem OOXML passaram; soma da rubrica 120,
com propagação para Visão geral após alteração/restauração do peso no motor
de planilhas. Excel COM nativo retornou erro de sessão 80070520; não se
declara homologação no Excel desktop. 257 links locais foram conferidos;
o validador é reproduzível.
O ZIP foi reaberto, com CRC e conteúdo integral aprovados. Os commits e
o procedimento de regeneração final estão no checkpoint. As ferramentas
documentais e os PDFs não alteram a aplicação hospedada.
