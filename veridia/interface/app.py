"""Aplicação NiceGUI do VERÍDIA; execução local e Web Service Python."""
from __future__ import annotations

import argparse
import os
from pathlib import Path

from nicegui import app, ui

from veridia.interface import componentes
from veridia.interface.estado import GERENCIADOR, ContextoTela, LimiteExecucao
from veridia.interface.svg import EVENTO_CLIQUE_LOCAL
from veridia.interface.telas import (
    fase1, fase2, fase3, fase4, fase5, inicio, instrucoes, jogar, resolver, resultados, sair,
)

CSS = (Path(__file__).parent / "estilos.css").read_text(encoding="utf-8")
# Conveniência local; em produção a assinatura exige segredo privado de ambiente.
CHAVE_COOKIE = "veridia-ep-urna-logica-local"
NAVEGACAO = (
    ("Início", "/"), ("Jogar", "/jogar"), ("Resolver", "/resolver"),
    ("Instruções", "/instrucoes"), ("Resultados", "/resultados"), ("Sair", "/sair"),
)


def health() -> dict[str, str]:
    """Sondagem sem criar ou renovar partidas."""
    return {"status": "ok"}


def registrar_endpoints() -> None:
    """Registra rotas também em bootstraps que reinicializam o NiceGUI."""
    if not any(getattr(rota, "path", None) == "/health" for rota in app.routes):
        app.add_api_route("/health", health, methods=["GET"], include_in_schema=False)


def raiz() -> None:
    ui.add_css(CSS)
    ui.dark_mode(True)
    ui.colors(primary="#3fc7b3", secondary="#e3a948", negative="#e5686f", positive="#3fc7b3", dark="#18222e")
    ui.query("body").classes("veridia")
    identificador = app.storage.browser["id"]
    try:
        ctx = ContextoTela(identificador=identificador, gerenciador=GERENCIADOR)
    except LimiteExecucao as erro:
        ui.label(str(erro)).classes("titulo-2")
        return
    # Contagem por conexão: abas abertas não expiram durante a inspeção.
    ui.context.client.on_connect(lambda: GERENCIADOR.conectar(identificador))
    ui.context.client.on_disconnect(lambda: GERENCIADOR.desconectar(identificador))

    def clique_local(evento) -> None:
        destino = evento.args[0] if isinstance(evento.args, list) else evento.args
        if ctx.ao_clicar_local is not None and isinstance(destino, str):
            ctx.ao_clicar_local(destino)
    ui.on(EVENTO_CLIQUE_LOCAL, clique_local)

    with ui.dialog() as dialogo, ui.card().classes("painel"):
        ui.label("Inspeção docente").classes("titulo-3")
        ui.label("Código acadêmico de conveniência: consulte o guia docente.").classes("texto-suave")
        codigo = ui.input("Código", value="").props("maxlength=3").mark("codigo-docente")
        erro_codigo = ui.label("").classes("texto-suave").mark("erro-codigo-docente")

        def entrar() -> None:
            resultado = ctx.entrar_inspecao(codigo.value)
            if resultado.sucesso:
                dialogo.close()
                atualizar_modo("/docente")
            else:
                erro_codigo.set_text(resultado.mensagem)
        componentes.botao("Entrar na inspeção", entrar, tipo="principal", marca="entrar-inspecao")
        componentes.botao("Cancelar", dialogo.close)

    with ui.element("header").classes("barra-topo w-full"):
        with ui.row().classes("barra-topo-interna items-center justify-between w-full"):
            with ui.row().classes("items-baseline gap-3").on("click", lambda: ui.navigate.to("/")):
                ui.label("VERÍDIA").classes("marca")
                ui.label("O Enigma da Urna").classes("marca-sub")

            @ui.refreshable
            def selos() -> None:
                componentes.trilho_selos(ctx)
            selos()
            ctx.atualizar_selos = selos.refresh
            with ui.row().classes("gap-0").props('role="navigation" aria-label="Menu"'):
                for texto, destino in NAVEGACAO:
                    ui.button(texto, on_click=lambda d=destino: ui.navigate.to(d), color=None).props(
                        "flat no-caps").classes("nav-botao").mark(f"nav-{texto}")

    def atualizar_modo(destino: str) -> None:
        ctx.ao_clicar_local = None
        selos.refresh()
        painel_docente.refresh()
        # A revisão é parâmetro da rota: força reconstrução mesmo na mesma missão.
        ui.navigate.to(f"{destino}?revisao={ctx.gerenciador.revisao(identificador)}")
    ctx.ao_mudar_modo = atualizar_modo

    def trocar(operacao, destino: str) -> None:
        resultado = operacao()
        if resultado.sucesso:
            atualizar_modo(destino)
        else:
            ui.notify(resultado.mensagem, type="warning")

    @ui.refreshable
    def painel_docente() -> None:
        if ctx.modo == "normal":
            with ui.row().classes("w-full justify-end"):
                componentes.botao("Inspeção docente", dialogo.open, marca="inspecao-docente")
            return
        with ui.column().classes("painel w-full gap-2").style("border-color: var(--ambar)").mark("modo-docente"):
            titulo = "Cenário demonstrativo" if ctx.modo == "demonstracao" else "Modo de inspeção docente"
            ui.label(titulo).classes("titulo-3")
            ui.label("Sessão de teste isolada. A partida normal está preservada.").classes("texto-suave")
            if ctx.modo == "demonstracao":
                ui.label("Fases 1–4 preparadas por ações reais; execute a auditoria para conferir.").classes("texto-suave")
            with ui.row().classes("gap-2"):
                componentes.botao("Cinco missões", lambda: ui.navigate.to("/docente"))
                componentes.botao("Solver e métricas", lambda: ui.navigate.to("/resolver"))
                componentes.botao("Resultados", lambda: ui.navigate.to("/resultados"))
                componentes.botao("Inspecionar do zero", lambda: trocar(ctx.inspecionar_do_zero, "/docente"),
                                  marca="docente-zero")
                componentes.botao("Preparar cenário demonstrativo", lambda: trocar(ctx.demonstrar, "/fase/5"),
                                  marca="docente-demonstrar")
                componentes.botao("Voltar à partida normal", lambda: trocar(ctx.voltar_normal, "/jogar"),
                                  marca="voltar-normal")

    def rota(tela):
        def desenhar(revisao: int = 0) -> None:
            ctx.sincronizar()
            selos.refresh()
            painel_docente.refresh()
            tela(ctx)
        return desenhar

    with ui.column().classes("moldura"):
        painel_docente()
        ui.sub_pages({
            "/": rota(inicio.tela), "/jogar": rota(jogar.tela), "/docente": rota(jogar.tela),
            "/fase/1": rota(fase1.tela), "/fase/2": rota(fase2.tela), "/fase/3": rota(fase3.tela),
            "/fase/4": rota(fase4.tela), "/fase/5": rota(fase5.tela),
            "/resolver": rota(resolver.tela), "/instrucoes": rota(instrucoes.tela),
            "/resultados": rota(resultados.tela), "/sair": rota(sair.tela),
        }).classes("w-full")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Interface do VERÍDIA — O Enigma da Urna.")
    producao = os.environ.get("VERIDIA_ENV", "").strip().lower() == "production"
    segredo = os.environ.get("VERIDIA_STORAGE_SECRET", "").strip()
    if producao and (len(segredo) < 32 or segredo == CHAVE_COOKIE):
        raise ValueError("Defina VERIDIA_STORAGE_SECRET com segredo privado de ao menos 32 caracteres em produção.")
    try:
        porta_ambiente = int(os.environ.get("PORT", "8080"))
    except ValueError as erro:
        raise ValueError("PORT deve ser um número inteiro.") from erro
    if not 1 <= porta_ambiente <= 65535:
        raise ValueError("PORT deve estar entre 1 e 65535.")
    parser.add_argument("--porta", type=int, default=porta_ambiente)
    parser.add_argument("--host", default="0.0.0.0" if producao else "127.0.0.1")
    parser.add_argument("--sem-navegador", action="store_true", help="não abrir o navegador automaticamente")
    args = parser.parse_args(argv)
    registrar_endpoints()
    ui.run(
        raiz, title="VERÍDIA — O Enigma da Urna", host=args.host, port=args.porta,
        dark=True, language="pt-BR", storage_secret=segredo or CHAVE_COOKIE,
        reload=False, show=not (producao or args.sem_navegador), favicon="🗳️",
    )


if __name__ in {"__main__", "__mp_main__"}:
    main()
