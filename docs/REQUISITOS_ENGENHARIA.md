# Requisitos de engenharia, regras e aceitação

Atualização: 08/12/2026. Base: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
Origem acadêmica por página: [REQUISITOS_EP.md](REQUISITOS_EP.md).
Linhas/classes/testes: [matriz](entrega/MATRIZ_INSPECAO_CODIGO.xlsx) e
[referência](REFERENCIA_API.md). Os critérios a seguir são contratos
consolidados do código; não acrescentam funcionalidades.

Legenda: I=implementado por inspeção; A=teste automatizado existente com
aprovação histórica da suíte; H=homologação pessoal. A não mede percentual
de cobertura e não significa aprovação humana de todas as operações.

| ID/tipo | Descrição e origem | Módulo/símbolo responsável | Teste/evidência | I/A/H e limite |
|---|---|---|---|---|
| ENG-01, funcional | Menu e navegação; RF01 | interface/app.py::raiz e telas/inicio.py::tela | test_interface_app.py | I/A; H abertura HM-01 |
| ENG-02, funcional | Ordenar lote íntegro; RF03/04 | fases/fase1_arquivo.py::executar_ordenacao, verificar_ordenacao | test_fase1_arquivo.py, test_ordenacao.py | I/A; H pendente |
| ENG-03, funcional | Triagem FIFO/LIFO e custódia; RF05 | FaseCentralTriagem e estruturas próprias | test_fase2_triagem.py | I/A; H pendente |
| ENG-04, funcional | Mapa com portas/energia; RF06/11 | jogo/regras.py::mover e FaseMapaSecoes.mover | test_regras.py, test_fase3_mapa.py | I/A; clique real HM-10 pendente |
| ENG-05, funcional | Três buscas com métricas; RF07/10 | busca/solver.py::BUSCAS, ResultadoBusca | test_solver.py, test_solver_recursivo.py | I/A; H comparação pendente |
| ENG-06, funcional | Chave completa e AVL; RF08/09 | EstadoJogo.chave, ArvoreAVL.inserir | test_modelos.py, test_arvore_avl.py | I/A; HM-06 só acesso, operações pendentes |
| ENG-07, funcional | Auditoria e reutilização de ordenação; fase 5 | FaseAuditoriaFinal.executar_auditoria | test_fase5_auditoria.py | I/A; HM-11 pendente |
| ENG-08, funcional | Exportação da origem e conteúdo; extensão existente | interface/exportacao.py::identificar_origem, relatorio_json, relatorio_html | test_interface_modulos.py, test_interface_app.py | I/A; abertura/impressão HM-13 pendente |
| ENG-09, regra | Só sessão concede selos por objetivo; enunciado/projeto | jogo/sessao.py::SessaoJogo.executar | test_sessao.py | I/A; inspeção sem selos HM-07 |
| ENG-10, regra | Reinício local preserva selos; decisão histórica | SessaoJogo.reiniciar_fase | test_sessao.py, test_fase5_auditoria.py | I/A; H preservação com progresso pendente |
| ENG-11, regra | Solver e manual com mesma transição; restrição do projeto | regras.gerar_sucessores, FaseCentralTriagem.resolver | test_fase2_triagem.py, test_fase3_mapa.py | I/A; H pendente |
| ENG-12, regra | Operação estrutural inválida não modifica enigma; contrato Fase | fases/base.py e ações concretas | testes de cada fase e test_grafo.py | I/A; efeitos de feedback/histórico são permitidos conforme descrição abaixo |
| ENG-13, qualidade | Sessões independentes; demanda de inspeção | interface/estado.py::GerenciadorSessoes | test_docente_estado.py, test_interface_docente.py | I/A; dois navegadores reais HM-15 pendente |
| ENG-14, qualidade | Contexto antigo não afeta sessão restaurada | ContextoTela.atual, agir, _trocar | test_docente_estado.py | I/A; H pendente |
| ENG-15, funcional | Código 000 libera laboratório, 123 recusa | GerenciadorSessoes.entrar_inspecao | test_inspecao.py, test_interface_docente.py | I/A/H HM-03/04/05; código público |
| ENG-16, funcional | Demonstração usa ações legítimas | jogo/inspecao.py::preparar_demonstracao | test_inspecao.py | I/A; H pendente |
| ENG-17, qualidade | Dados reproduzíveis por seed; RF03 | gerar_registros, FaseArquivoEmbaralhado.reiniciar | test_modelos.py | I/A; não são dados reais |
| ENG-18, operação | Produção exige segredo/PORT válidos e health sem sessão | interface/app.py::main, registrar_endpoints, health | test_producao.py, scripts/smoke_servidor.py e CI | I/A; deploy/abertura relatados pelo autor |
| ENG-19, operação | Limites de sessões/ações/buscas | GerenciadorSessoes e ContextoTela | test_docente_estado.py | I/A; não equivale a teste de carga |
| ENG-20, técnica | Estruturas e algoritmos próprios; restrição acadêmica | estruturas/, algoritmos/, busca/ | testes unitários e inspeção da fonte | I/A; compreensão acadêmica pessoal pendente |
| ENG-21, entrega | Relatório técnico, matriz e IAG; pedido P3 | docs/ e entrega/ | arquivos gerados e verificações documentais | Preparados; homologação pessoal pendente |
| ENG-22, entrega | Curadoria humana de cinco interações; RF12 | RELATORIO_IAG.md e REGISTRO_IA.md | registros recuperados, sem atribuição fictícia | Documento preparado; curadoria do autor pendente |

## Aceitação, dependências e casos-limite

| IDs | Critério de aceitação e caso-limite |
|---|---|
| ENG-01/09/15 | Normal bloqueia fase avançada sem selo; inspeção permite cinco acessos com 0 selos. Fase fora de 1–5 falha |
| ENG-02/17 | Selecionar algoritmo e critério, executar; conferir ordem-alvo e mesmos ids/conteúdos. APIs ordenam vazio/unitário; carregar lote vazio falha |
| ENG-03 | Concluir com custódia alvo, fila/pilha vazias e conservação exata. Pilha cheia ou vazia recusa sem mover; sequência ruim pode precisar desfazer |
| ENG-04/11 | Reexecutar cada caminho com regras; porta sem pista, destino sem conexão ou energia insuficiente não move. Mesmo local com outra energia pode ser outro estado |
| ENG-05 | Objetivo inicial é sucesso com zero ações; energia 14 sem solução não é erro do algoritmo. BFS mínimo em movimentos, sem promessa de menor custo |
| ENG-06 | Duplicata não sobrescreve; quatro rotações preservam ordem/altura; None é recusado. Cena sem rotação não satisfaz objetivo da fase 4 |
| ENG-07/10 | Precisa dos estados atuais e selos 1–4. Reiniciar fase 2 e auditar novamente deve apontar custódia; relatório anterior é snapshot |
| ENG-08 | JSON com tipos simples; HTML com origem/textos escapados. Sem auditoria não inventar relatório. Download não importa/restaura partida |
| ENG-12 | Distinguir entrada estruturalmente inválida de resultado negativo do enigma. Falha de objetivo pode gerar métricas/relatório |
| ENG-13/14/16 | Laboratório preserva referência normal; sair restaura normal e invalida contexto antigo. Demonstração concede selos pelo motor, auditada depois |
| ENG-18/19 | Sem segredo adequado produção falha antes de servir. /health não cria sessão. Duas horas inativas desconectadas podem expirar. Limites geram feedback |
| ENG-20/21/22 | Inspecionar implementações reais, fontes e links. Documentos não substituem validação pessoal; não publicar materiais da professora |

## Contrato de falhas e limites de confiança

`ResultadoAcao.sucesso=False` pode significar rejeição antes da mutação ou
execução válida que não atingiu o objetivo. Na fase 1, um critério ruim
gera resultado/métricas; na fase 4, resposta incorreta incrementa erros;
na fase 5, auditoria incompleta substitui relatório por um negativo. A
sessão registra ações não consultivas mesmo quando falham após despacho.
`buscar` na fase 4 registra tentativa, embora classificada como consulta.
Esses efeitos são observados no código e precisam ser preservados ao manter
testes, sem generalizar a promessa de imutabilidade do enigma.

Não há autenticação de pessoa, persistência, importação de jogo, timeout de
busca ou garantia de capacidade simultânea testada. Tais propostas exigem
novo escopo. A matriz acadêmica mantém as exigências originais; esta página
explicita contratos de manutenção e a situação humana correspondente.
