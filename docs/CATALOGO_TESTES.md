# Catálogo estático dos testes

Atualização: 08/12/2026.

Nomes extraídos por AST, sem execução. Funções parametrizadas podem gerar
vários casos; a contagem de funções não substitui os 220 casos reportados.

## [tests/test_arvore_avl.py](../tests/test_arvore_avl.py)

Componentes importados: `veridia.dados.mapa_veridia`, `veridia.estruturas.arvore_avl`, `veridia.modelos.estado`.

- `test_arvore_vazia`
- `test_insercao_e_busca`
- `test_duplicata_nao_insere_nem_sobrescreve`
- `test_chave_none_invalida`
- `test_quatro_casos_de_rotacao`
- `test_rotacao_sem_filho_e_invalida`
- `test_insercao_ordenada_mantem_altura_logaritmica`
- `test_insercoes_aleatorias_permanecem_balanceadas`
- `test_esta_balanceada_detecta_arvore_corrompida`
- `test_indexa_estados_do_jogo`
- `test_indexa_evidencias_por_id`

## [tests/test_demos.py](../tests/test_demos.py)

Componentes importados: `veridia.demos`.

- `test_demo_busca_executa`
- `test_demo_busca_sem_solucao`
- `test_experimento_executa`
- `test_demo_fases_executa_partida_completa`

## [tests/test_docente_estado.py](../tests/test_docente_estado.py)

Componentes importados: `veridia.interface.estado`.

- `test_codigo_incorreto_nao_cria_inspecao`
- `test_codigo_correto_retorno_e_memorias_independentes`
- `test_duas_sessoes_e_contexto_antigo_nao_alteram_partida`
- `test_demo_e_zero_sao_distintos_da_partida_e_da_inspecao_anterior`
- `test_limite_de_sessoes_preserva_ativas_e_expira_so_inativas`
- `test_intervalo_e_trava_no_servidor_nao_reexecutam_solver`
- `test_falha_da_operacao_libera_trava_sem_apagar_cooldown`
- `test_acoes_pesadas_compartilham_limite`
- `test_historico_tem_limite_sem_perder_acoes_anteriores`
- `test_descartar_limpa_laboratorios_e_invalida_contexto_antigo`

## [tests/test_exportacao.py](../tests/test_exportacao.py)

Componentes importados: .

- `test_exporta_somente_arquivos_permitidos`
- `test_conferir_zip_detecta_conteudo_proibido`
- `test_exporta_o_projeto_real`
- `test_inclui_entrega_academica_sem_enunciado_original`

## [tests/test_fase1_arquivo.py](../tests/test_fase1_arquivo.py)

Componentes importados: `veridia.algoritmos.ordenacao`, `veridia.dados.gerador_registros`, `veridia.fases.fase1_arquivo`, `veridia.modelos.registro`.

- `test_lote_inicial_embaralhado_e_reproduzivel`
- `test_criterio_correto_conclui_com_qualquer_algoritmo`
- `test_criterio_incorreto_nao_conclui`
- `test_selecao_invalida_e_execucao_sem_selecao`
- `test_lote_invalido_nao_e_carregado`
- `test_carregar_lote_valido_e_ordenar`
- `test_reinicio_volta_ao_lote_original`
- `test_verificacao_detecta_perda_duplicacao_alteracao_e_ordem`
- `test_comparar_algoritmos_nao_altera_a_fase`

## [tests/test_fase2_triagem.py](../tests/test_fase2_triagem.py)

Componentes importados: `veridia.fases.fase2_triagem`.

- `test_estado_inicial`
- `test_solucao_manual_completa`
- `test_solucao_descoberta_pelo_solver_e_aplicavel`
- `test_pilha_vazia_nao_altera_estado`
- `test_fila_vazia_nao_altera_estado`
- `test_pilha_cheia`
- `test_pilha_respeita_lifo`
- `test_desfazer_restaura_estado_anterior`
- `test_erro_corrigido_com_desfazer`
- `test_validar_explica_o_que_falta`
- `test_reinicio`
- `test_configuracao_invalida`

## [tests/test_fase3_mapa.py](../tests/test_fase3_mapa.py)

Componentes importados: `veridia.dados.mapa_veridia`, `veridia.fases.fase3_mapa`, `veridia.jogo`.

- `test_consultas_iniciais`
- `test_porta_bloqueada_com_mensagem_e_sem_mudanca`
- `test_movimento_sem_conexao`
- `test_movimento_coleta_pista_e_abre_porta`
- `test_desfazer_movimento`
- `test_solucao_do_solver_aplicada_pelo_modo_manual`
- `test_solucao_a_partir_do_estado_atual`
- `test_sem_solucao_e_algoritmo_invalido`
- `test_reinicio`

## [tests/test_fase4_cofre.py](../tests/test_fase4_cofre.py)

Componentes importados: `veridia.fases.fase4_cofre`, `veridia.modelos.estado`.

- `test_a_b_diferentes_a_c_equivalentes`
- `test_classificacao_errada_nao_altera_cofre`
- `test_repetido_identifica_equivalente`
- `test_rotacao_com_estrutura_antes_e_depois`
- `test_busca_existente_e_inexistente`
- `test_fase_completa_balanceada`
- `test_reinicio`

## [tests/test_fase5_auditoria.py](../tests/test_fase5_auditoria.py)

Componentes importados: `veridia.fases.fase5_auditoria`, `veridia.jogo.sessao`.

- `test_auditoria_consistente`
- `test_auditoria_sem_nada_feito_e_inconsistente`
- `test_reinicio_de_fase_apos_selo_gera_inconsistencia`
- `test_trilha_manual_incompleta_usa_solver_como_referencia`
- `test_algoritmos_invalidos`
- `test_relatorio_exportavel_em_json_e_reinicio`

## [tests/test_fila_pilha.py](../tests/test_fila_pilha.py)

Componentes importados: `veridia.estruturas`, `veridia.estruturas.fila`, `veridia.estruturas.pilha`.

- `test_fila_vazia`
- `test_fila_fifo_e_aliases`
- `test_fila_aceita_duplicatas_e_reuso_apos_esvaziar`
- `test_pilha_vazia`
- `test_pilha_lifo_com_duplicatas_e_aliases`

## [tests/test_grafo.py](../tests/test_grafo.py)

Componentes importados: `veridia.estruturas.grafo`.

- `test_aresta_bidirecional_e_contagem`
- `test_operacoes_invalidas`
- `test_aresta_bidirecional_recusada_preserva_grafo`

## [tests/test_inspecao.py](../tests/test_inspecao.py)

Componentes importados: `veridia.interface.exportacao`, `veridia.jogo.inspecao`, `veridia.jogo.sessao`.

- `test_inspecao_libera_so_fases_validas_sem_selos`
- `test_partida_normal_continua_bloqueada`
- `test_auditoria_direta_registra_inconsistencias_reais`
- `test_demonstracao_usa_motor_e_nao_conclui_auditoria_antecipadamente`
- `test_exportacao_identifica_origem_sem_modificar_resultado`
- `test_reiniciar_demo_invalida_auditoria_sem_mudar_predecessoras`

## [tests/test_interface_app.py](../tests/test_interface_app.py)

Componentes importados: `veridia.fases.fase2_triagem`, `veridia.fases.fase4_cofre`, `veridia.interface`, `veridia.interface.estado`.

- `test_menu_inicial_com_cinco_opcoes`
- `test_navegacao_pelas_telas_do_menu`
- `test_fase_bloqueada_mostra_aviso`
- `test_fase1_criterio_errado_depois_certo_concede_selo`
- `test_reiniciar_fase_mantem_selo`
- `test_fase2_operacoes_invalidas_desfazer_e_solucao`
- `test_fase3_movimentos_bloqueio_desfazer_e_solver`
- `test_fase4_classificacao_rotacoes_e_busca`
- `test_fase5_auditoria_relatorio_e_resultados`
- `test_auditoria_inconsistente_apos_reinicio`
- `test_resolver_executa_busca_real_e_passo_a_passo`
- `test_sessoes_independentes_entre_navegadores`
- `test_sair_encerra_somente_a_propria_partida`
- `test_instrucoes_explicam_as_fases`

## [tests/test_interface_docente.py](../tests/test_interface_docente.py)

Componentes importados: `veridia.interface`, `veridia.interface.estado`.

- `test_codigo_incorreto_correto_e_cinco_missoes`
- `test_auditoria_zero_demo_e_retorno_preservam_normal`
- `test_reinicio_isolado_e_saida_nao_descartam_normal`
- `test_inspecao_de_um_navegador_nao_libera_outro`
- `test_health_check_nao_cria_sessoes`
- `test_limite_de_usuarios_tem_mensagem_e_nao_substitui_partida`

## [tests/test_interface_modulos.py](../tests/test_interface_modulos.py)

Componentes importados: `veridia.dados.mapa_veridia`, `veridia.fases.fase4_cofre`, `veridia.fases.fase5_auditoria`, `veridia.interface`, `veridia.interface.estado`, `veridia.interface.exportacao`, `veridia.interface.svg`, `veridia.jogo`, `veridia.jogo.sessao`.

- `test_gerenciador_cria_sessoes_independentes_e_descarta`
- `test_contexto_agir_reposiciona_fase_e_respeita_bloqueio`
- `test_svg_mapa_reflete_estado_real`
- `test_svg_mapa_portas_abertas_caminho_e_sem_clique`
- `test_svg_arvore_reflete_avl_real`
- `test_exportacao_json_e_html`
- `test_main_configura_ui_run`

## [tests/test_lista_ligada.py](../tests/test_lista_ligada.py)

Componentes importados: `veridia.estruturas`, `veridia.estruturas.lista_ligada`.

- `test_lista_vazia`
- `test_insercao_inicio_fim_e_meio`
- `test_indices_invalidos`
- `test_remocoes_mantem_ponteiros`
- `test_busca_com_duplicatas_e_predicado`

## [tests/test_modelos.py](../tests/test_modelos.py)

Componentes importados: `veridia.dados.gerador_registros`, `veridia.dados.mapa_veridia`, `veridia.modelos.estado`, `veridia.modelos.evidencia`, `veridia.modelos.mapa`, `veridia.modelos.registro`.

- `test_gerador_reproduzivel_com_mesma_seed`
- `test_gerador_muda_com_outra_seed`
- `test_registros_gerados_sao_validos_e_ids_unicos`
- `test_gerador_quantidade_zero_e_negativa`
- `test_validacao_detecta_problemas`
- `test_validacao_detecta_id_repetido`
- `test_registro_imutavel`
- `test_evidencia_com_estado_nao_altera_original`
- `test_chave_canonica_independe_da_ordem_das_pistas`
- `test_mesma_posicao_pistas_diferentes_sao_estados_distintos`
- `test_mapa_veridia_valido_e_com_tamanho_minimo`

## [tests/test_ordenacao.py](../tests/test_ordenacao.py)

Componentes importados: `veridia.algoritmos.ordenacao`, `veridia.dados.gerador_registros`, `veridia.demos.experimento_ordenacao`, `veridia.modelos.registro`.

- `test_vetor_vazio`
- `test_um_elemento`
- `test_valores_repetidos`
- `test_ja_ordenado_e_ordem_inversa`
- `test_decrescente`
- `test_chave_composta_zona_secao_horario`
- `test_preserva_registros_originais`
- `test_estabilidade`
- `test_metricas_coerentes_com_a_teoria`
- `test_quick_sort_nao_estoura_recursao_em_entrada_grande_ordenada`
- `test_ordenar_registros_por_nome_e_erros`
- `test_experimento_reproduzivel_pequeno`

## [tests/test_producao.py](../tests/test_producao.py)

Componentes importados: `veridia.interface`.

- `test_producao_sem_segredo_falha_antes_de_iniciar`
- `test_producao_le_port_e_segredo_e_nao_abre_navegador`
- `test_argumentos_explicitos_preservam_execucao_local`
- `test_producao_rejeita_segredo_vazio_ou_publico`
- `test_porta_invalida_falha_explicitamente`

## [tests/test_publicacao.py](../tests/test_publicacao.py)

Componentes importados: .

- `test_pacote_inclui_guias_constraints_e_workflow`

## [tests/test_regras.py](../tests/test_regras.py)

Componentes importados: `veridia.dados.mapa_veridia`, `veridia.jogo`, `veridia.jogo.regras`.

- `test_estado_inicial`
- `test_movimento_valido_consome_energia_e_coleta_pista`
- `test_movimento_sem_conexao_ou_local_inexistente`
- `test_porta_trancada_sem_pista_e_aberta_com_pista`
- `test_porta_liberada_nao_exige_pista_de_novo`
- `test_energia_insuficiente`
- `test_sucessores_respeitam_regras_e_ordem_de_adjacencia`
- `test_coletar_pista_idempotente`
- `test_vitoria_exige_destino_e_pistas`

## [tests/test_sessao.py](../tests/test_sessao.py)

Componentes importados: `veridia.jogo.sessao`.

- `test_sessao_inicial`
- `test_fase_bloqueada_ate_conquistar_selo_anterior`
- `test_selo_concedido_e_fase_avanca`
- `test_selo_nao_e_concedido_duas_vezes`
- `test_acao_inexistente_ou_argumentos_invalidos`
- `test_historico_registra_acoes_relevantes_em_ordem`
- `test_reiniciar_fase_mantem_selos_e_outras_fases`
- `test_jogo_completo_concede_cinco_selos`
- `test_reiniciar_jogo`

## [tests/test_solver.py](../tests/test_solver.py)

Componentes importados: `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.jogo`.

- `test_solucao_e_valida_quando_reproduzida_pelas_regras`
- `test_bfs_encontra_caminho_com_menos_movimentos`
- `test_solucao_usa_portas_condicionadas`
- `test_sem_solucao_quando_energia_insuficiente`
- `test_ordem_de_visita_e_contagens`
- `test_avl_nao_reprocessa_estados_e_permanece_balanceada`
- `test_avl_distingue_mesma_posicao_com_pistas_diferentes`
- `test_bfs_marca_na_entrada_dfs_na_saida_em_grafo_simples`
- `test_estado_inicial_ja_vitorioso`
- `test_algoritmo_desconhecido`

## [tests/test_solver_recursivo.py](../tests/test_solver_recursivo.py)

Componentes importados: `veridia.busca.solver`, `veridia.dados.mapa_veridia`, `veridia.jogo`.

- `test_recursiva_em_grafo_pequeno_com_rastro`
- `test_recursiva_sem_solucao_e_inicial_objetivo`
- `test_recursiva_e_iterativa_visitam_na_mesma_ordem_no_mapa`
- `test_recursiva_mesmas_regras_sem_solucao`
- `test_metricas_complementares`
- `test_tamanho_max_da_pilha_na_dfs_iterativa`
