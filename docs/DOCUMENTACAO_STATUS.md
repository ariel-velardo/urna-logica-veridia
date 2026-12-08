# Consolidação documental — checkpoint

Atualização: 08/12/2026. Código-base: 5fe2d344b3b30e80efae4f64cf1ca636e26f7221.

## Objetivo, escopo e plano

Consolidar engenharia e entrega acadêmica, sem mudar jogo, dados,
configuração de produção ou fazer deploy. Publicação documental em main
autorizada pelo autor, com [skip render] e [skip ci].

Plano: entradas/índice → matriz/guia → relatórios → engenharia → revisão
de evidências/artefatos → publicação e ZIP. Arquivos e links: docs/README.md.

## Concluído

- Entradas, índice, apresentação e guia docente.
- Matriz XLSX: seis abas, 24 conceitos, 57 requisitos e 24 arquivos de testes.
- Seis PDFs gerados de fontes Markdown; revisão visual em andamento após
  ajuste de paginação para remover quebras históricas desnecessárias.
- Relatórios técnico e IAG atualizados; atribuição de revisão humana corrigida.
- Arquitetura, requisitos, modelagem, algoritmos, referência AST de 53 módulos,
  funcionalidades, testes, desempenho, operação, manutenção e ADRs.
- 36 séries de tempos históricos conferidas (mediana/mínimo/máximo), sem
  repetir algoritmos; JSON original preservado.
- CI do código-base confirmada por API: run e job success em ubuntu-24.04.
- XLSX exportado, 122 hyperlinks nativos; verificação de fórmulas e ordem
  OOXML aprovadas. Acabamento e abertura final ainda em conferência.

## Em andamento e próxima tarefa concreta

Revisão final dos PDFs renderizados, estilos/links da matriz e links Markdown.
Próxima tarefa: finalizar essas conferências e publicar primeiro grupo coerente.
Depois: registrar commits, gerar pacote limpo com manifesto/hashes e conferir
conteúdo. Atualizar este checkpoint ao concluir cada grupo.

## Fontes e limitações

Código/testes locais, Git e API GitHub, documentos existentes, pedido do autor
e METRICAS_RODADA4.json. Enunciado/rubrica/aulas/livro originais não acessíveis;
autor instruiu usar conferência histórica sem parar a matriz. Não inventar
aulas/slides. Capturas humanas estão na conversa, não no disco. Logs CI
detalhados retornaram HTTP 403; sucesso de etapas confirmado nos metadados.
Consulta web do health não foi acessível; não alegar nova homologação remota.

## Decisões e comandos

Sem nova instalação, suíte completa, benchmark ou deploy. Só ferramentas
documentais usam runtime já fornecido com ReportLab/Artifact Tool; a aplicação
mantém sua .venv. API estática usa ast, sem importar jogo. Formatação XLSX
precisou contornar os.fchmod ausente no Windows, sem editar dependências.

Comandos: git status/log/diff; gh api de run/jobs; scripts/documentar_api.py,
preparar_matriz.py, gerar_matriz.mjs, finalizar_matriz.py e
gerar_pdfs_documentacao.py. Apoio temporário e renderizações em dist/documentacao.

## Continuidade

Último grupo finalizado: manuais de engenharia e ADRs. Fontes editáveis estão
salvas. Leia o índice e este checkpoint; confira Git antes de continuar.
Não repetir os grupos concluídos nem a suíte sem mudança de comportamento.
Revisão pessoal integral, curadoria de cinco interações e homologações
HM-08 a HM-17 permanecem humanas e não bloqueiam a geração dos documentos.
