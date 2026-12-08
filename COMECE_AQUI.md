# Comece aqui — VERÍDIA

Atualização: 08/12/2026. Autor: Ariel Velardo Paternostre da Silva.
IPT, Mestrado Profissional em Computação Aplicada, Estruturas de Dados e
Análise de Algoritmos. Professora: Lucy Mari Tabuti.

## Abrir e inspecionar

1. Abra o [jogo público](https://urna-logica-veridia.onrender.com).
   No Render gratuito, a retomada inicial pode levar cerca de um minuto.
2. **Jogar** inicia a progressão normal. **Inspeção docente**, código **000**,
   abre laboratório separado. O código é acadêmico e público.
3. Abra qualquer uma das cinco missões. Entrar não concede selos.
4. **Solver e métricas** oferece triagem, mapa e três buscas. Energia 14 é
   cenário sem solução. Na partida manual, aplique sugestões pelos controles.
5. Na missão 5, compare **Inspecionar do zero** e **Preparar cenário
   demonstrativo**. Execute a auditoria e confira a origem do relatório.
6. Em **Resultados**, examine histórico e baixe JSON/HTML. Imprima o HTML pelo
   navegador. **Voltar à partida normal** restaura o jogo preservado.

Abas do mesmo navegador compartilham modo. Reabra a missão em abas antigas
após trocar de modo. Reiniciar o servidor perde partidas em memória.

## Documentos e código

- [Repositório](https://github.com/ariel-velardo/urna-logica-veridia).
- [Índice da documentação](docs/README.md) e [apresentação](docs/APRESENTACAO_AUTOR.md).
- [Guia docente](docs/GUIA_INSPECAO_DOCENTE.md) e [PDF](docs/entrega/GUIA_INSPECAO_DOCENTE.pdf).
- [Matriz editável de inspeção](docs/entrega/MATRIZ_INSPECAO_CODIGO.xlsx).
  Comece na aba Visão geral e filtre Rastreabilidade por missão.
- [Relatório técnico](docs/RELATORIO_ACADEMICO.md) e [PDF](docs/RELATORIO_ACADEMICO.pdf).
- [Relatório de IAG](docs/RELATORIO_IAG.md) e [PDF](docs/entrega/RELATORIO_IAG.pdf).
- [Homologação manual](docs/HOMOLOGACAO_MANUAL.md).
- [Versão PDF deste início](docs/entrega/COMECE_AQUI.pdf).

## Execução local de contingência

Python 3.11.9, PowerShell, na raiz do repositório:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-interface.txt
python -m veridia.interface.app
```

Reutilize a `.venv` existente. Abra `http://127.0.0.1:8080`. Outra porta:
`python -m veridia.interface.app --porta 8090 --sem-navegador`.
Linux e testes: [README](README.md). Demonstração de terminal:
`python -m veridia.demos.demo_fases`.

## Situação acadêmica

Referência: `5fe2d344b3b30e80efae4f64cf1ca636e26f7221`.
220 testes registrados em Windows e CI Linux aprovada. A revisão pessoal
integral do código/relatório, curadoria de cinco interações de IA e
demonstração em sala permanecem pendentes. Fontes acadêmicas não acessíveis
nesta rodada estão identificadas para conferência.
