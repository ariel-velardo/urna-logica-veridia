# VERÍDIA — O Enigma da Urna

Jogo educacional do EP Urna Lógica, em Python/NiceGUI, para a disciplina
Estruturas de Dados e Análise de Algoritmos do mestrado profissional do IPT.
Todos os registros, personagens e resultados eleitorais são fictícios.

Autor: **Ariel Velardo Paternostre da Silva**, mestrando em Computação
Aplicada no IPT. O [registro de IA](docs/REGISTRO_IA.md) descreve as
contribuições das ferramentas; a validação acadêmica cabe ao autor.

**Avaliadores:** [COMECE_AQUI.md](COMECE_AQUI.md) e
[guia de inspeção docente](docs/GUIA_INSPECAO_DOCENTE.md).

## Execução

Use Python **3.11.9** e a própria `.venv` na raiz deste repositório.

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-interface.txt
python -m veridia.interface.app
```

Linux:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-interface.txt
python -m veridia.interface.app --sem-navegador
```

Abra `http://127.0.0.1:8080`. Porta alternativa:
`python -m veridia.interface.app --porta 8090 --sem-navegador`.

NiceGUI 4.0.0, pytest 9.2.0, pytest-asyncio 1.4.1.post1 e dependências
transitivas estão fixados em requirements/constraints. O extra uvloop tem
versão fixada para Linux, cuja execução será validada pela CI.
O motor usa biblioteca padrão, sem dados reais ou serviços pagos.

## Inspeção docente

**Jogar** mantém a progressão normal. **Inspeção docente**, código **000**,
abre laboratório separado, com acesso às cinco missões, solver, métricas e
resultados. O código é uma conveniência acadêmica pública, não autenticação.

- **Inspecionar do zero:** teste as inconsistências reais da Fase 5.
- **Preparar cenário demonstrativo:** outra sessão conclui fases 1–4 por
  ações legítimas, solvers e AVL existentes. Execute a auditoria para
  conferir o caso positivo. Relatórios identificam sua origem.
- **Reiniciar fase:** afeta somente a sessão ativa.
- **Voltar à partida normal:** restaura sua partida, histórico e mensagens,
  sem transferir conquistas dos laboratórios.

Abas do mesmo navegador compartilham modo e partida; ações de uma aba
antiga são recusadas após a troca de modo. Navegadores distintos são
isolados. Reiniciar o servidor perde as partidas em memória.

## Testes e pacote

Com a `.venv` ativada:

```text
python -m pytest -p no:cacheprovider
python -m pip check
python scripts/smoke_servidor.py
python -m veridia.demos.demo_fases
python -m veridia.demos.demo_busca --energia 18
python scripts/exportar_projeto.py
```

A validação local anterior aprovou **220 testes**. A
[CI Linux](https://github.com/ariel-velardo/urna-logica-veridia/actions)
executa a suíte, verifica dependências e faz o smoke de produção em
Ubuntu 24.04/Python 3.11.9. Consulte a execução do commit para o resultado remoto.

## Código e documentação

`veridia/estruturas`: fila, pilha, lista dupla, grafo e AVL próprios;
`algoritmos`: Bubble/Merge/Quick; `busca`: BFS e duas DFS;
`fases`: cinco desafios; `jogo`: regras, sessão e demonstração docente;
`interface`: NiceGUI e SVG. O fluxo é tela → ContextoTela → SessaoJogo →
fase/motor; somente a sessão concede selos.

- [Guia técnico](docs/GUIA_TECNICO.md) e [requisitos](docs/REQUISITOS_EP.md).
- [Registro de IA](docs/REGISTRO_IA.md).
- Relatório acadêmico original (Markdown/PDF) e registros operacionais:
  preservados localmente para revisão; não integram a publicação pública.
- [Render: configuração exata](docs/DEPLOY_RENDER.md).
- [Manifesto de publicação](MANIFESTO_PUBLICACAO.txt): seleção explícita,
  sem ambientes, caches, segredos, auditorias internas ou material de terceiros.

O ZIP gerado localmente pode incluir documentos acadêmicos locais; revise
seu conteúdo antes de distribuí-lo. Ele não é publicado neste repositório.

Não há banco, login, Redis ou Docker necessário. Licença de distribuição
não foi escolhida automaticamente. Matriz Excel definitiva e revisão final
do relatório ficam para depois dos testes manuais.
