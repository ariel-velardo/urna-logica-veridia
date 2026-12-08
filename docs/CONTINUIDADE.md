# Continuidade do VERÍDIA

Atualização: 08/12/2026 — consolidação documental. Repositório independente,
com projeto na raiz. Comece por [README](README.md) e
[DOCUMENTACAO_STATUS.md](DOCUMENTACAO_STATUS.md).

## Referência e histórico

Código publicado: 5fe2d344b3b30e80efae4f64cf1ca636e26f7221.
Fundação: 89 testes; motor: 162; interface: 183; conferência/entrega: 185;
inspeção/produção: 220, com 35 novos casos. O registro local documenta
220 aprovados em Windows em 31,49 s, pip check sem inconsistências e
smoke raiz/health HTTP 200. CI de referência aprovada em Ubuntu 24.04:
https://github.com/ariel-velardo/urna-logica-veridia/actions/runs/47977449912.
Metadados de run/job foram conferidos; logs detalhados retornaram HTTP 403.

Publicação independente autorizada pelo autor em 08/12/2026: commit inicial
b99af72fb4a19e5aa00d5238b66b849e8c4ffa6e, seguido do ajuste de runner
5fe2d34. O autor informou deploy Render bem-sucedido em 08/12/2026 e
homologação parcial da aplicação pública. Nenhum deploy nesta rodada.

## Estado técnico preservado

Estruturas, algoritmos, dados fictícios, regras e interface permanecem iguais
à referência. Tela → ContextoTela → SessaoJogo → fase/motor; só a sessão
concede selos. Inspeção e demonstração são laboratórios separados da normal.
Revisão de contexto impede callbacks de abas antigas; memória é volátil.
Não incorporar redesign, criar solver paralelo ou substituir estruturas.

## Documentação desta rodada

Foram preparados índice, README/COMECE AQUI, apresentação, guia docente,
matriz XLSX, relatórios técnico/IAG em Markdown/PDF, arquitetura, requisitos,
modelagem, algoritmos, APIs por AST, funcionalidades, testes, desempenho,
operação, manutenção e ADRs retrospectivos. Referências acadêmicas não
acessíveis estão explicitamente pendentes. A fonte original da professora
e o livro não foram copiados ou publicados.

A afirmação antiga de revisão externa integral do aluno foi corrigida:
o autor informou que ainda não revisou todo o código pessoalmente. Os
resultados pessoais confirmados estão em HOMOLOGACAO_MANUAL.md; demais
operações, revisão acadêmica e curadoria de cinco interações permanecem
pendentes. Capturas da conversa não foram inventadas como arquivos locais.

## Como continuar

Consulte checkpoint e diff antes de repetir trabalho. Para mudanças de
comportamento, reutilize .venv Python 3.11.9, execute testes afetados e suíte
completa. Esta rodada documental não repetiu suíte ou benchmark e está
autorizada a publicar documentos em main, sem deploy, usando [skip render]
e [skip ci]. Não estender a autorização a mudanças futuras do jogo.

Artefatos e reprodução: REPRODUCAO_DOCUMENTAL.md. Pacote local em
dist/entrega-academica e dist/urna-logica-veridia-entrega-academica.zip.
Não apagar arquivos ou sobrescrever métricas históricas. Não instalar
dependências sem confirmação. Não usar force push. Licença não escolhida.
