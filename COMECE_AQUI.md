# Comece aqui — Verídia

Investigue uma eleição inteiramente fictícia em cinco missões. O jogo
demonstra estruturas de dados e algoritmos implementados à mão em Python.

Na raiz do repositório, com Python 3.11.9, execute no PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-interface.txt
python -m veridia.interface.app
```

Abra `http://127.0.0.1:8080`. Para outra porta:
`python -m veridia.interface.app --porta 8090 --sem-navegador`.
Instruções Linux estão no [README](README.md). Quando houver versão
hospedada homologada, o navegador dispensará instalação local; nenhum
link público é anunciado antes do deploy.

## Orientação para avaliadores

1. **Jogar** apresenta a partida normal.
2. **Inspeção docente**, código **000**, dá acesso imediato às cinco
   missões em outro laboratório, preservando a partida normal.
3. **Solver e métricas** e **Resultados** exibem execução real e histórico.
4. Na missão 5, compare **Inspecionar do zero** com **Preparar cenário
   demonstrativo**. A demonstração conclui predecessoras pelo motor; você
   ainda executa a auditoria. A origem aparece também nos relatórios.
5. **Reiniciar fase** afeta a sessão ativa. **Voltar à partida normal**
   descarta os laboratórios e restaura sua partida.

O código 000 é acadêmico e público, sem função de segurança.
Consulte o [guia docente](docs/GUIA_INSPECAO_DOCENTE.md) para ações e código.
Abas do mesmo navegador compartilham modo; navegadores distintos são
isolados. Partidas são perdidas ao reiniciar o servidor.

O [registro de IA](docs/REGISTRO_IA.md) está disponível publicamente.
O relatório acadêmico original foi preservado apenas localmente. Apresentação do
autor, reflexão pessoal e validações acadêmicas continuam pendentes de
revisão humana; a IA não as considera concluídas automaticamente.
