# Registros de decisões arquiteturais

Atualização: 08/12/2026. Base: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
Estes ADRs são **consolidações retrospectivas**, não atas de discussões que
não ocorreram. Situação comum: adotado no código; homologação acadêmica
pessoal ainda pendente. Origem é atribuída apenas quando consta no
[REGISTRO_IA.md](REGISTRO_IA.md). Links por símbolo em [REFERENCIA_API.md](REFERENCIA_API.md).

## ADR-01 — Python e NiceGUI

Contexto/problema: integrar estruturas próprias e uma interface acadêmica.
Decisão: motor Python e UI NiceGUI 4, conforme especificação e histórico.
Justificativa: código compartilhado entre terminal/testes/UI, sem backend
adicional implementado. Consequência positiva: domínio permanece Python.
Negativa/limite: eventos e refresh dependem de semântica NiceGUI; buscas
síncronas ocupam o servidor. Fonte: app.py e requisitos fixados. Não há
registro de comparação formal com frameworks alternativos.

## ADR-02 — Separação do motor e da interface

Problema: evitar regras e concessão de selos em callbacks visuais.
Decisão: ContextoTela encaminha a SessaoJogo, que despacha a Fase.
Regras/solver são independentes de NiceGUI. Positivo: demos e testes
reutilizam o motor. Negativo: adaptação de dados entre objetos/dicts e
memórias de tela exige atenção. Origem: arquitetura registrada pela IA
nas rodadas 2/3, dentro da especificação do aluno. Fonte: estado.py,
sessao.py, fases/base.py. Alternativas não documentadas.

## ADR-03 — Estruturas próprias e lista dupla

Problema: demonstrar implementação de estruturas exigida pelo EP.
Decisão: fila/pilha com nós próprios, lista com anterior/próximo e extremos.
Justificativa registrada: operações nos extremos O(1), incluindo remoção
no fim, e percurso reverso. Positivo: mecanismos inspecionáveis; negativo:
ponteiro extra por nó e manutenção manual de invariantes. Origem: IA,
conforme requisitos resumidos e conferência histórica do enunciado.
Fonte: estruturas/fila.py, pilha.py e lista_ligada.py. Lista simples é
alternativa técnica comparada no docstring, sem alegar debate humano.

## ADR-04 — Grafo por listas de adjacência

Problema: explorar vizinhos de mapa esparso com portas e custos.
Decisão: dict de vértices e ListaLigada de Aresta por vértice.
Justificativa no código: espaço O(V+E), percurso de vizinhos O(grau).
Positivo: integração direta com BFS/DFS; negativo: consulta/validação de
aresta é linear no grau. Comparação com matriz O(V²) é justificativa
técnica registrada, não evidência de protótipo descartado. Fonte: grafo.py.

## ADR-05 — AVL como índice e árvore binária de busca

Problema: estados completos comparáveis e reconstrução dos pais.
Decisão: uma implementação ArvoreAVL para cofre, visitados e integridade.
Positivo: busca/inserção O(log n), estados/pais no mesmo índice; negativo:
overhead logarítmico frente a conjuntos hash. Essa alternativa hash é
análise retrospectiva, não decisão humana documentada. Limites: não há
remoção AVL e as chaves precisam comparação total. Origem: IA/EP;
fontes: arvore_avl.py, solver.py e fase1_arquivo.py.

## ADR-06 — Identidade canônica e energia na chave

Problema: mesma sala não representa os mesmos futuros possíveis.
Decisão: posição, pistas ordenadas, portas ordenadas e energia na tupla.
Positivo: distingue recursos e ignora ordem de coleta; negativo: mais
estados e ordenação/comparação das coleções. Registro histórico atribui ao
aluno a manutenção de energia e coleta automática, sem demonstrar revisão
integral. Fonte: modelos/estado.py::chave e regras.py. Ignorar energia
exigiria estratégia de dominância não implementada; análise retrospectiva.

## ADR-07 — BFS, DFS e recursão

Problema: demonstrar fronteiras distintas, visitas e reconstrução.
Decisão: BFS com Fila, DFS com Pilha e DFS recursiva; callbacks genéricos.
Positivo: mesma regra para triagem/mapa; negativo: DFS não garante mínimo,
BFS não minimiza energia, recursiva tem limite Python. Dijkstra/A* fora
do escopo consta como decisão mantida pelo aluno no histórico. Fonte:
solver.py; expansão de repetidos controlada pela AVL. Não há algoritmo
de menor custo oculto no jogo.

## ADR-08 — Ordenações e instrumentação

Problema: comparar algoritmos próprios com métricas coerentes.
Decisão: Bubble antecipado, Merge estável e Quick Hoare/mediana de três,
recorrendo no menor lado. APIs copiam entrada; comparações e escritas são
contadas, troca=2. Registro da IA documenta mudança real do Quick de três
vias para Hoare após contagens, e inclusão das cópias auxiliares no Merge.
Positivo: casos instrutivos e memória previsível; negativo: cópia pública
O(n), instrumentação afeta tempos e Quick não é estável. Homologação da
convenção didática ainda pendente. Fonte: algoritmos/ordenacao.py.

## ADR-09 — Registros imutáveis e seed isolada

Problema: ordenar sem alterar conteúdo e reproduzir cenários.
Decisão: dataclasses frozen para registros/estados e random.Random(seed).
Positivo: comparação de integridade e testes determinísticos; negativo:
imutabilidade superficial não substitui validação de tipos; reprodução
pressupõe manter gerador/protocolo/versão. Origem: IA, rodada 1. Fonte:
modelos/registro.py, estado.py e dados/gerador_registros.py. Não há dados
eleitorais reais ou decisão de modelagem estatística.

## ADR-10 — Partidas em memória e isolamento

Problema: manter jogo por navegador sem infraestrutura externa.
Decisão: GerenciadorSessoes com dicionários de SessaoJogo, memórias por
modo e revisão para abas antigas. Positivo: simplicidade e isolamento
normal/laboratórios; negativo: perda no reinício, limitação a um processo
e nenhuma restauração por JSON. Origem: IA nas rodadas 3/5, com inspeção
autorizada pelo usuário. Fonte: interface/estado.py. Persistência é
alternativa retrospectiva, não requisito implementado.

## ADR-11 — Inspeção docente e demonstração identificada

Problema: avaliador acessar fases sem simular conquistas artificiais.
Decisão: inspeção libera só navegação, código público 000; demonstração
separada resolve predecessoras por ações/solver/AVL existentes.
Positivo: preserva normal e permite casos positivo/negativo da auditoria.
Negativo: mais estados/memórias de sessão e callbacks precisam revisão.
Origem: pedido do usuário de inspeção, implementação IA; HM-03 a HM-07
confirmam parte do fluxo pessoalmente. Fonte: inspecao.py, sessao.py e UI.

## ADR-12 — Repositório independente e Render

Problema: publicar só o projeto acadêmico, preservando outros projetos.
Decisão solicitada/autorizada pelo autor: repositório independente,
main, GitHub Actions e Web Service Python no Render. Positivo: escopo de
entrega claro e link público; negativo: Free hiberna e memória é volátil.
Fonte: Git, workflow e DEPLOY_RENDER.md; deploy de 08/12/2026 relatado pelo
autor. Esta rodada só publica documentação com [skip render], sem alterar
configuração. Não há comparação comercial formal registrada.

## ADR-13 — Relatórios de partida e entrega acadêmica

Problema: expor consistência e oferecer entrega portátil.
Decisão: RelatorioAuditoria → dict → JSON/HTML autocontido, com origem;
PDF de partida é impressão do HTML pelo navegador. Positivo: relatório
inspecionável sem recursos externos; negativo: abertura/impressão precisa
homologação real e relatório é snapshot. Origem: IA, especificação rodada 3.
Os PDFs acadêmicos e XLSX desta consolidação foram pedidos pelo autor e
gerados separadamente; não adicionam funcionalidade ao jogo. Fonte:
interface/exportacao.py e scripts documentais.

## ADR-14 — Documentação versionada e evidências separadas

Problema: continuidade sem depender do histórico de conversa.
Decisão solicitada pelo autor em 08/12/2026: Markdown central, Mermaid,
XLSX editável, PDFs formais, checkpoint e publicação incremental.
Positivo: rastreabilidade de símbolos e evidências; negativo: artefatos
derivados precisam regeneração após mudar código. Fontes acadêmicas não
acessíveis permanecem pendentes, sem citações inventadas. Implementação
documental: Codex; revisão pessoal pendente. Fonte: docs/README.md,
DOCUMENTACAO_STATUS.md e REPRODUCAO_DOCUMENTAL.md.
