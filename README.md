# VERÍDIA — O Enigma da Urna

Jogo educacional de investigação sobre uma eleição **inteiramente fictícia**.
Em cinco missões, o jogador ordena registros, monta uma cadeia de custódia,
percorre um mapa, classifica estados e produz uma auditoria final.

**Autor:** Ariel Velardo Paternostre da Silva. **Instituição:** IPT, Mestrado
Profissional em Computação Aplicada. **Disciplina:** Estruturas de Dados e
Análise de Algoritmos. **Professora:** Lucy Mari Tabuti. Atualização: 08/12/2026.

**[Abrir o jogo](https://urna-logica-veridia.onrender.com)** ·
**[COMECE AQUI](COMECE_AQUI.md)** · **[Documentação](docs/README.md)**

## Funcionalidades e tecnologias

- Bubble, Merge e Quick Sort com métricas, chave composta e integridade.
- Fila, pilha e lista dupla próprias, custódia e desfazer.
- Grafo com pistas, portas e energia; BFS, DFS iterativa e DFS recursiva.
- AVL de visitados, classificação de duplicatas e rotações visíveis.
- Auditoria integrada, histórico e relatórios JSON/HTML imprimíveis.
- Partida normal, inspeção e demonstração separadas por modo e navegador.

Python **3.11.9**, NiceGUI **4.0.0**, pytest **9.2.0** e pytest-asyncio
**1.4.1.post1**. Versões em requirements/constraints. O motor usa biblioteca
padrão; a interface utiliza eventos entre navegador e servidor.

## Execução rápida

Windows PowerShell, na raiz do repositório:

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

Reutilize a `.venv` existente. Abra `http://127.0.0.1:8080`. Outra porta:
`python -m veridia.interface.app --porta 8090 --sem-navegador`.

## Inspeção docente

Clique em **Inspeção docente**, código **000**. O laboratório dá acesso às
cinco missões sem selos por acesso. **Preparar cenário demonstrativo** conclui
fases 1–4 por ações do motor; o avaliador executa a auditoria. **Voltar à
partida normal** restaura o jogo preservado. O código 000 é acadêmico e público.

Use o [guia docente](docs/GUIA_INSPECAO_DOCENTE.md) e a
[matriz Excel](docs/entrega/MATRIZ_INSPECAO_CODIGO.xlsx).

## Qualidade e evidências

Registro local: **220 testes aprovados em Windows em 31,49 s**, incluindo 35
novos casos sobre a base de 185. A
[CI do código de referência](https://github.com/ariel-velardo/urna-logica-veridia/actions/runs/47977449912)
terminou com sucesso em Ubuntu 24.04, com instalação, dependências, suíte e
smoke de produção. Não há percentual medido de cobertura. Esta consolidação
documental não repete a suíte nem benchmarks.

```text
python -m pytest -p no:cacheprovider
python -m pip check
python scripts/smoke_servidor.py
python -m veridia.demos.demo_fases
python scripts/exportar_projeto.py
```

Testes e [homologação humana](docs/HOMOLOGACAO_MANUAL.md) têm registros
separados. A revisão pessoal integral do código e do relatório permanece pendente.

## Organização e entrega

`veridia/modelos` e `dados`: entidades e cenários; `estruturas`: implementações
próprias; `algoritmos` e `busca`: ordenações e solvers; `jogo`: regras e sessão;
`fases`: controladores; `interface`: NiceGUI/SVG; `demos`: terminal; `tests`:
suíte; `scripts`: exportação e apoio documental. Fluxo: tela → `ContextoTela`
→ `SessaoJogo` → fase → motor. Somente a sessão concede selos.

- [Apresentação do autor](docs/APRESENTACAO_AUTOR.md).
- [Relatório técnico](docs/RELATORIO_ACADEMICO.md) e [PDF](docs/RELATORIO_ACADEMICO.pdf).
- [Uso de IA](docs/RELATORIO_IAG.md) e [PDF](docs/entrega/RELATORIO_IAG.pdf).
- [Arquitetura](docs/ARQUITETURA.md), [algoritmos](docs/ALGORITMOS_E_ESTRUTURAS.md) e [APIs](docs/REFERENCIA_API.md).
- [Render](docs/DEPLOY_RENDER.md), [manutenção](docs/MANUTENCAO.md) e [checkpoint](docs/DOCUMENTACAO_STATUS.md).

## Limitações e autoria

Partidas ficam em memória de um processo; reinício, hibernação ou redeploy
perdem sessões. O Render gratuito pode demorar a retomar. Buscas síncronas
não constituem garantia de capacidade para 100 usuários simultâneos.
BFS minimiza movimentos; DFS não garante menor caminho ou energia.
Clique físico no mapa e impressão aguardam validação pessoal.

Projeto individual com auxílio de Claude Code e Codex. O [registro de
IA](docs/REGISTRO_IA.md) atribui as contribuições às ferramentas e explicita
curadoria pendente. Não há banco, login ou licença escolhida automaticamente.
Materiais acadêmicos de terceiros não integram a publicação.
