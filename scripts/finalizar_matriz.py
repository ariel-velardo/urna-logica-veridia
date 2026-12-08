"""Insere hyperlinks nativos no XLSX novo, sem executar/importar o jogo.

A fachada disponível do Artifact Tool não expôs hyperlink nativo. Esta
etapa aplica relações OOXML e preserva dados/tabelas/formatação exportados.
"""
from pathlib import Path
import json
import zipfile
import xml.etree.ElementTree as ET

RAIZ=Path(__file__).resolve().parents[1]
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG='http://schemas.openxmlformats.org/package/2006/relationships'
SHA='5fe2d344b3b30e80efae4f64cf1ca636e26f7221'


def letra(n):
    texto=''
    while n:
        n,r=divmod(n-1,26)
        texto=chr(65+r)+texto
    return texto


def main():
    caminho=RAIZ/'docs/entrega/MATRIZ_INSPECAO_CODIGO.xlsx'
    dados=json.loads((RAIZ/'dist/documentacao/matriz_dados.json').read_text(encoding='utf-8'))
    with zipfile.ZipFile(caminho) as z:
        arquivos={n:z.read(n) for n in z.namelist()}
    total=0
    for indice,(nome,conteudo) in enumerate(dados.items(),1):
        parte=f'xl/worksheets/sheet{indice}.xml'
        root=ET.fromstring(arquivos[parte])
        old=root.find(f'{{{NS}}}hyperlinks')
        if old is not None: root.remove(old)
        links=ET.Element(f'{{{NS}}}hyperlinks')
        rels=ET.Element(f'{{{PKG}}}Relationships')
        relpath=f'xl/worksheets/_rels/sheet{indice}.xml.rels'
        if relpath in arquivos: rels=ET.fromstring(arquivos[relpath])
        ids={r.get('Id') for r in rels}
        for row,linha in enumerate(conteudo['rows'],7):
            for col,valor in enumerate(linha,2):
                alvo=None
                if isinstance(valor,str) and valor.startswith('https://'): alvo=valor
                elif isinstance(valor,str) and valor.startswith(('veridia/','tests/')) and ' ' not in valor and valor.endswith('.py'):
                    alvo=f'https://github.com/ariel-velardo/urna-logica-veridia/blob/{SHA}/{valor}'
                if not alvo: continue
                rid=f'rIdDoc{row}_{col}'
                if rid not in ids:
                    ET.SubElement(rels,f'{{{PKG}}}Relationship',Id=rid,Type=f'{REL}/hyperlink',Target=alvo,TargetMode='External')
                else:
                    next(r for r in rels if r.get('Id')==rid).set('Target',alvo)
                ET.SubElement(links,f'{{{NS}}}hyperlink',ref=f'{letra(col)}{row}',attrib={f'{{{REL}}}id':rid})
                total+=1
        # OOXML: hyperlinks vem depois de dataValidations e antes de printOptions/pageMargins/drawings.
        posteriores={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','customProperties','cellWatches','ignoredErrors','smartTags','drawing','legacyDrawing','legacyDrawingHF','picture','oleObjects','controls','webPublishItems','tableParts','extLst'}
        pos=next((i for i,n in enumerate(root) if n.tag.split('}')[-1] in posteriores),len(root))
        root.insert(pos,links)
        arquivos[parte]=ET.tostring(root,encoding='utf-8',xml_declaration=True)
        arquivos[relpath]=ET.tostring(rels,encoding='utf-8',xml_declaration=True)
    temporario=caminho.with_suffix('.xlsx.tmp')
    with zipfile.ZipFile(temporario,'w',zipfile.ZIP_DEFLATED) as z:
        for nome,conteudo in arquivos.items(): z.writestr(nome,conteudo)
    temporario.replace(caminho)
    print(f'{total} hyperlinks nativos inseridos.')


if __name__=='__main__': main()
