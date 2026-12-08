"""Sair: encerra somente a partida deste navegador; o servidor continua no ar."""

from __future__ import annotations

from nicegui import ui

from veridia.interface.componentes import botao
from veridia.interface.estado import ContextoTela


def tela(ctx: ContextoTela) -> None:
    if ctx.modo != "normal":
        with ui.column().classes("painel gap-3 leitura q-mt-lg"):
            ui.label("Sair da inspeção docente").classes("titulo-2")
            ui.label("O laboratório será descartado. Sua partida normal será restaurada.").classes("texto-suave")
            def voltar() -> None:
                resultado = ctx.voltar_normal()
                if resultado.sucesso:
                    ctx.ao_mudar_modo("/jogar")
                else:
                    ui.notify(resultado.mensagem, type="warning")
            botao("Voltar à partida normal", voltar, marca="sair-inspecao")
        return
    area = ui.column().classes("painel gap-3 leitura q-mt-lg")

    def encerrar() -> None:
        resultado = ctx.encerrar()
        if not resultado.sucesso:
            ui.notify(resultado.mensagem, type="warning")
            return
        ctx.atualizar_selos()
        area.clear()
        with area:
            ui.label("Partida encerrada").classes("titulo-2").mark("partida-encerrada")
            ui.label(
                "Seu progresso foi descartado. Você já pode fechar esta aba. "
                "O jogo continua disponível para outras pessoas conectadas."
            ).classes("texto-suave")
            botao("Começar nova partida", lambda: ui.navigate.to("/"), tipo="principal", marca="nova-partida")

    with area:
        ui.label("Sair do jogo").classes("titulo-2")
        ui.label(
            f"Você tem {len(ctx.sessao.selos)} de 5 selos. Se apenas fechar a aba, a partida fica guardada "
            "neste navegador enquanto o servidor estiver aberto. Encerrar apaga o seu progresso e não "
            "afeta outros jogadores."
        ).classes("texto-suave")
        with ui.row().classes("gap-2"):
            botao("Encerrar minha partida", encerrar, tipo="perigo", icone="logout", marca="encerrar-partida")
            botao("Voltar ao menu", lambda: ui.navigate.to("/"), marca="voltar-menu")
