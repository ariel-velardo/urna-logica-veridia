# Relatório de utilização de IA generativa

Autor: Ariel Velardo Paternostre da Silva. IPT, Mestrado Profissional em
Computação Aplicada. Disciplina: Estruturas de Dados e Análise de Algoritmos.
Professora: Lucy Mari Tabuti. Projeto individual VERÍDIA. Consolidação: 08/12/2026.

## Finalidade e ferramentas

Claude Code foi usado nas rodadas 1–3 para modelos, estruturas próprias,
algoritmos, motor e interface. Codex foi usado na conferência oficial,
correções, inspeção docente, preparação/publicação independente e nesta
consolidação documental. ChatGPT acompanhou os testes pessoais relatados
pelo autor em 08/12/2026. O registro histórico menciona um identificador de
modelo do Claude; ele não foi verificado externamente nesta rodada e não
é necessário para reproduzir a implementação.

A fonte principal é [REGISTRO_IA.md](REGISTRO_IA.md). O histórico descreve
objetivos e resultados, mas não contém transcrição integral de todos os
prompts. Os resumos abaixo são registros recuperados, sem reconstrução de
falas inexistentes. O pedido de consolidação de 08/12/2026 determinou
documentar o código real, preservar produção e separar validação pessoal.

## Interações documentadas

| ID/data/ferramenta | Pedido ou objetivo registrado | Resultado e contribuição da IA | Problema/correção e validação | Curadoria pessoal |
|---|---|---|---|---|
| IAG-01, 05/11, Claude Code | Modelar dados fictícios | Registros imutáveis, chave canônica e seed isolada | Testes de equivalência, tipos e reprodução em test_modelos.py | Pendente; alterações individuais não detalhadas |
| IAG-02, 05/11, Claude Code | Implementar ordenações próprias | Bubble/Merge/Quick instrumentados | Quick passou de três vias para Hoare/mediana de três; cópias do Merge passaram a contar escritas; testes de estabilidade e contagens | Pendente |
| IAG-03, 05/11, Claude Code | Grafo, regras e busca | Motor genérico e AVL de visitados | Solver revelou desvio da porta do Arquivo; criada exigência na passagem da Ponte; caminhos revalidados | Histórico atribui manutenção de decisões ao aluno, sem comprovar revisão integral |
| IAG-04, 05/11, Claude Code | Integrar cinco fases | Sessão, progressão e auditoria | Origem de trilha manual/solver corrigida; testes de auditoria e sessão | Pendente |
| IAG-05, 05/11, Claude Code | Interface NiceGUI | Rotas, SVG, resultados e exportações | Refresh assíncrono consumia mensagens; get substituiu pop. Handler de mapa passou à raiz. Testes simulados | Pendente |
| IAG-06, 05–06/11, Codex | Conferir enunciado oficial | Rastreabilidade e relatório técnico | Leitura histórica das 20 páginas, referência ao hash e comparação com implementação | Revisão acadêmica pessoal pendente |
| IAG-07, 06/11, Codex | Corrigir falha demonstrada do grafo | Validação inversa antes de inserir aresta bidirecional | Regressão falhou antes e passou depois; 185 testes históricos após ajustes da entrega | Pendente |
| IAG-08, 07–08/12, Codex | Inspeção e publicação independente | Sessões de laboratório, revisão de abas, limites, health e CI | 35 novos casos; total local 220; CI remota aprovada após fixar Ubuntu 24.04 | Aprovação de publicação não equivale à revisão do código |
| IAG-09, 08/12, ChatGPT e autor | Inspecionar aplicação hospedada | Acompanhamento dos testes feitos pelo autor | Abertura, bloqueio, códigos 123/000, cinco acessos, missão 4 e contador 0/5 relatados aprovados | Somente HM-01 a HM-07 confirmados |
| IAG-10, 08/12, Codex | Consolidar documentação e entrega | Índice, referência estática, matriz, PDFs, engenharia e checkpoints | Conferência documental, fontes explícitas e artefatos inspecionados; sem repetir benchmark ou suíte | Documentos preparados para revisão pessoal |

## Correção transparente da atribuição de autoria

Documentos anteriores afirmavam que o aluno havia revisado externamente o
código e reexecutado 89 testes entre rodadas. O autor informou que **ainda
não realizou a revisão pessoal completa** e que o desenvolvimento foi
conduzido com auxílio de IA. A afirmação anterior foi corrigida no registro
e no relatório técnico. Não se utiliza esse trecho como evidência humana.

As alterações técnicas descritas como executadas pela IA permanecem
atribuídas à IA. Autorizar implementação, publicação ou uma decisão
pontual não comprova compreensão e homologação de todos os módulos.

## Resultados e limites

Resultados históricos: 89 testes na fundação, 162 após o motor, 183 após
interface, 185 após a conferência/entrega e 220 após inspeção/produção.
O registro local final documenta 31,49 s em Windows, pip check sem
inconsistências e smoke aprovado. A CI no commit de referência terminou
com sucesso em Ubuntu 24.04; não se atribui ao Windows desempenho do Render.
Os experimentos de 06/11 contêm 135 ordenações e 45 buscas. Nesta rodada,
essas medições foram apenas lidas e conferidas.

O enunciado não estava disponível nas primeiras rodadas; por isso a
implementação inicial partiu da especificação resumida pelo aluno. A
conferência histórica posterior não substitui a revisão pessoal. Não há
prova de ausência de todos os defeitos nem cobertura percentual medida.

## Responsabilidade e complementação pelo autor

O autor deve revisar este relatório e o código, compreender os algoritmos,
registrar em pelo menos cinco interações reais as suas alterações ou a
decisão fundamentada de manter a proposta, e explicar como validou cada
resultado pessoalmente. Não foram inventadas reflexões ou experiências.

As validações pessoais realizadas estão em [HOMOLOGACAO_MANUAL.md](HOMOLOGACAO_MANUAL.md).
Permanecem pendentes partida completa, operações AVL, clique SVG, auditoria
negativa/positiva, comparação de buscas, downloads/impressão, preservação
de progresso e dois navegadores reais. Capturas da conversa não são
apresentadas como anexos locais. A revisão do estudante e a avaliação
pela professora não são declaradas concluídas.
