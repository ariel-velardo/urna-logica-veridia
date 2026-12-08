"""Renderiza as seis fontes Markdown acadêmicas com ReportLab já disponível.

Não integra a execução do jogo. Não instala dependências. Execute em um
ambiente que já tenha reportlab; consulte docs/REPRODUCAO_DOCUMENTAL.md.
"""
from pathlib import Path
from html import escape
import re
import textwrap

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, Preformatted, PageBreak

RAIZ = Path(__file__).resolve().parents[1]
PARES = [
    ("docs/APRESENTACAO_AUTOR.md", "docs/entrega/APRESENTACAO_AUTOR.pdf"),
    ("COMECE_AQUI.md", "docs/entrega/COMECE_AQUI.pdf"),
    ("docs/GUIA_INSPECAO_DOCENTE.md", "docs/entrega/GUIA_INSPECAO_DOCENTE.pdf"),
    ("docs/RELATORIO_ACADEMICO.md", "docs/RELATORIO_ACADEMICO.pdf"),
    ("docs/RELATORIO_IAG.md", "docs/entrega/RELATORIO_IAG.pdf"),
    ("docs/HOMOLOGACAO_MANUAL.md", "docs/entrega/HOMOLOGACAO_MANUAL.pdf"),
]


def formatar(texto, origem):
    texto = texto.replace("—", "-").replace("–", "-").replace("→", "->").replace("≤", "<=").replace("≥", ">=")
    texto = escape(texto)
    def link(match):
        rotulo, alvo = match.groups()
        if not alvo.startswith(("https://", "http://")):
            relativo = (origem.parent / alvo.split("#")[0]).resolve().relative_to(RAIZ).as_posix()
            alvo = "https://github.com/ariel-velardo/urna-logica-veridia/blob/main/" + relativo
        return f'<link href="{escape(alvo, quote=True)}" color="#17697c">{rotulo}</link>'
    texto = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texto)
    texto = re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', texto)
    return texto


def gerar(fonte, destino):
    estilos = getSampleStyleSheet()
    estilos.add(ParagraphStyle(name="Corpo", fontName="Helvetica", fontSize=10, leading=12.5,
                               spaceAfter=6, textColor=colors.HexColor("#24394b"), splitLongWords=True,
                               allowWidows=0, allowOrphans=0))
    estilos.add(ParagraphStyle(name="Celula", parent=estilos["Corpo"], fontSize=8, leading=10, spaceAfter=0))
    estilos.add(ParagraphStyle(name="Codigo", fontName="Courier", fontSize=7.2, leading=9,
                               spaceBefore=5, spaceAfter=7))
    for nome, tamanho in (("Title", 23), ("Heading1", 16), ("Heading2", 13), ("Heading3", 11)):
        estilos[nome].fontName = "Helvetica-Bold"
        estilos[nome].fontSize = tamanho
        estilos[nome].leading = tamanho + 4
        estilos[nome].textColor = colors.HexColor("#164d61")
        estilos[nome].spaceBefore = 12
        estilos[nome].spaceAfter = 7
        estilos[nome].keepWithNext = True
    if fonte.name == 'COMECE_AQUI.md':
        estilos['Corpo'].fontSize = 9.3
        estilos['Corpo'].leading = 11.4
        estilos['Corpo'].spaceAfter = 4
        estilos['Heading1'].fontSize = 13
        estilos['Heading1'].leading = 16
        estilos['Heading1'].spaceBefore = 8
        estilos['Heading1'].spaceAfter = 5
        estilos['Title'].fontSize = 20
        estilos['Title'].leading = 23
    linhas = fonte.read_text(encoding="utf-8-sig").splitlines()
    fluxo, paragrafo = [], []
    def descarregar():
        if paragrafo:
            fluxo.append(Paragraph(formatar(" ".join(paragrafo), fonte), estilos["Corpo"]))
            paragrafo.clear()
    i = 0
    while i < len(linhas):
        l = linhas[i]
        if l.startswith("```"):
            descarregar()
            codigo=[]
            i+=1
            while i < len(linhas) and not linhas[i].startswith("```"):
                codigo.extend(textwrap.wrap(linhas[i].replace("→", "->"), 103, replace_whitespace=False,
                                            drop_whitespace=False) or [""])
                i+=1
            fluxo.append(Preformatted("\n".join(codigo), estilos["Codigo"]))
        elif l.startswith("|"):
            descarregar()
            dados=[]
            while i < len(linhas) and linhas[i].startswith("|"):
                if not re.match(r"^\|[\s:|\-]+$",linhas[i]):
                    dados.append([c.strip() for c in linhas[i].strip().strip("|").split("|")])
                i+=1
            n=max(map(len,dados))
            dados=[r+[""]*(n-len(r)) for r in dados]
            dados=[[Paragraph(formatar(c, fonte), estilos["Celula"]) for c in r] for r in dados]
            tabela=LongTable(dados, colWidths=[174*mm/n]*n, repeatRows=1, splitInRow=0, hAlign="LEFT")
            tabela.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e7eff2")),
                ("VALIGN",(0,0),(-1,-1),"TOP"), ("LINEBELOW",(0,0),(-1,0),0.6,colors.HexColor("#164d61")),
                ("LEFTPADDING",(0,0),(-1,-1),5), ("RIGHTPADDING",(0,0),(-1,-1),5),
                ("TOPPADDING",(0,0),(-1,-1),5), ("BOTTOMPADDING",(0,0),(-1,-1),5),
                ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f7f9fa")])]))
            fluxo.extend([tabela,Spacer(1,8)])
            continue
        elif l.startswith("#"):
            descarregar()
            nivel=len(l)-len(l.lstrip("#"))
            fluxo.append(Paragraph(formatar(l.lstrip("# "),fonte),estilos["Title" if nivel==1 else f"Heading{min(nivel-1,3)}"]))
        elif l.strip()=="<!-- pagina -->":
            descarregar()
            fluxo.append(Spacer(1, 6))
        elif l.startswith("<!--") or l.strip()=="---":
            descarregar()
        elif not l.strip():
            descarregar()
        elif re.match(r"^(- |\d+\. )",l):
            descarregar()
            fluxo.append(Paragraph(formatar(l,fonte),estilos["Corpo"]))
        else:
            paragrafo.append(l.strip())
        i+=1
    descarregar()
    destino.parent.mkdir(parents=True,exist_ok=True)
    titulo=linhas[0].lstrip("# ")
    def pagina(canvas,doc):
        canvas.saveState()
        canvas.setFont("Helvetica",8)
        canvas.setFillColor(colors.HexColor("#586f80"))
        canvas.drawString(18*mm,285*mm,"VERÍDIA | Entrega acadêmica | 08/12/2026")
        canvas.drawString(18*mm,12*mm,"Fonte editável em Markdown | Revisão acadêmica pessoal pendente")
        canvas.drawRightString(192*mm,12*mm,str(doc.page))
        canvas.restoreState()
    SimpleDocTemplate(str(destino),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,
                      topMargin=23*mm,bottomMargin=22*mm,title=titulo,
                      author="Ariel Velardo Paternostre da Silva").build(fluxo,onFirstPage=pagina,onLaterPages=pagina)
    print(destino.relative_to(RAIZ))


if __name__ == "__main__":
    for fonte, destino in PARES:
        gerar(RAIZ / fonte, RAIZ / destino)
