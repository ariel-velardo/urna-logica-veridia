# Reprodução dos documentos e da entrega

Atualização: 08/12/2026. Ferramentas documentais são separadas do jogo.
Nenhuma dependência foi instalada e requirements/constraints não mudaram.

## Fontes e geração

1. Revise Markdown no índice. Preserve METRICAS_RODADA4.json e materiais
   acadêmicos privados fora da publicação.
2. `.venv/Scripts/python.exe scripts/documentar_api.py` gera referência de
   53 módulos e catálogo de 24 arquivos, usando somente AST/biblioteca padrão.
3. `.venv/Scripts/python.exe scripts/preparar_matriz.py` escreve dados
   derivados em dist/documentacao/matriz_dados.json. Os 24 conceitos e
   requisitos devem ser revisados, sobretudo após mudança da base.
4. `node scripts/gerar_matriz.mjs` usa o pacote @oai/artifact-tool já
   disponível no ambiente de ferramentas, sem incorporá-lo ao jogo.
   O builder precisa resolver o pacote pelo ambiente Node; não instale
   dependências ou altere requirements para isso automaticamente.
   Nesta rodada ele foi executado em cópia de apoio sob dist/documentacao,
   com junction node_modules para o runtime fornecido; a versão publicada
   resolve caminhos a partir da pasta scripts.
5. `.venv/Scripts/python.exe scripts/finalizar_matriz.py` adiciona hyperlinks
   nativos OOXML. A fachada de planilhas disponível não expôs esse recurso.
6. `python scripts/gerar_pdfs_documentacao.py` no ambiente de ferramentas
   com ReportLab existente gera os seis PDFs a partir dos Markdown.
   O ambiente do jogo continua sendo sua `.venv`; ReportLab não foi
   acrescentado à instalação da aplicação.

Para a execução desta rodada, os runtimes de documentos e planilhas já
fornecidos pelo Codex foram usados apenas para artefatos. Outros ambientes
podem não ter esses pacotes; a fonte Markdown continua editável sem eles.
Não se exige um serviço pago para consultar ou executar o jogo.

## Verificações

- `.venv/Scripts/python.exe scripts/verificar_documentacao.py` confere links
  locais e limites das linhas vinculadas, compara arquivos protegidos com
  a base e busca padrões de segredo sem imprimir possíveis valores.
- Comparar nomes, linhas e links com o commit de referência; APIs por AST
  não executam ou testam comportamento.
- Conferir cada URL fixa da matriz e relações nativas, tabela, filtros e
  painéis. Abrir XLSX com leitor tipado e procurar erros; editar peso da
  rubrica em cópia para verificar soma e restaurar.
- Reabrir PDFs, extrair texto e renderizar todas as páginas para inspeção
  visual de cabeçalho, rodapé, tabelas e paginação. Nesta máquina foi usado
  PDFium já existente; Poppler não estava disponível, sem instalação.
- Conferir links Markdown locais e arquivos selecionados para Git/ZIP.
- Conferir ausência de alterações em veridia/, tests/, dependências e CI.

O formatter fornecido para planilhas precisou de adaptação de execução
para Windows: os.fchmod não existe; a etapa de permissões POSIX foi ignorada
no processo de ferramenta, sem modificar o pacote instalado. Fontes, cálculo
e middle alignment foram aplicados e o arquivo salvo foi verificado.

O builder altera temporariamente um peso de 20 para 25, verifica total 125
e propagação para Visão geral e restaura 20 antes de exportar (total 120).
A abertura do arquivo com leitor tipado foi aprovada. A tentativa de abrir
Excel nativo por COM foi impedida pela sessão Windows (erro 80070520);
não se declara homologação no Excel desktop. Os hyperlinks foram conferidos
no OOXML e seus arquivos/linhas de código contra a árvore Git da referência.

## Pacote final

O exportador original é reutilizado para criar o ZIP de código, sem mudar
sua lista de inclusões. Uma etapa documental acrescenta os cinco PDFs em
docs/entrega e a matriz XLSX, selecionando somente arquivos públicos
revisados e o código de referência. O PDF técnico continua no caminho
docs/RELATORIO_ACADEMICO.pdf. O pacote final tem manifesto SHA-256 e é
reaberto para conferir CRC, nomes, conteúdos e ausência de ambientes,
caches, segredos e materiais de terceiros.

Após selecionar/versionar os arquivos públicos, execute
`.venv/Scripts/python.exe scripts/empacotar_entrega_documental.py`.

Saídas locais: `dist/entrega-academica/` e
`dist/urna-logica-veridia-entrega-academica.zip`. O ZIP não é versionado;
os documentos finais são publicados diretamente no GitHub.

## Versionamento

O SHA do código de referência permanece separado dos commits documentais.
Esta rodada está autorizada a publicar documentação em main. Mensagens
com `[skip render]` evitam novo deploy; `[skip ci]` evita repetir testes
em mudanças documentais. Não há force push, alteração do jogo ou mudança
das configurações de produção. A lista pública final é a seleção Git,
não a contagem do manifesto da publicação inicial.
