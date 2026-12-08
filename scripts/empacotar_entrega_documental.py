"""Reutiliza o exportador e gera entrega pública com PDFs/XLSX e hashes.

O conjunto publicado (índice Git) é a lista explícita de distribuição.
Não adiciona arquivos privados não versionados ou materiais da disciplina.
"""
from pathlib import Path
import hashlib
import shutil
import subprocess
import zipfile

from exportar_projeto import RAIZ_PROJETO, PREFIXO_ZIP, exportar, conferir_zip


def main():
    raiz=RAIZ_PROJETO
    padrao,_=exportar()
    assert not conferir_zip(padrao)
    selecionados=subprocess.run(['git','-c','core.excludesfile=NUL','ls-files','-z'],cwd=raiz,
                                capture_output=True,check=True).stdout.decode('utf-8').split('\0')
    selecionados=[Path(p) for p in selecionados if p and (raiz/p).is_file()]
    proibidos={'.git','.venv','__pycache__','node_modules','dist','.nicegui'}
    assert not any(proibidos.intersection(p.parts) for p in selecionados)
    assert not any(p.name in ('EP Urna Lógica.pdf','EDA001_Avaliacao_por_Pares_Rubrica.xlsx') for p in selecionados)
    pasta=raiz/'dist/entrega-academica'/PREFIXO_ZIP
    pasta.mkdir(parents=True,exist_ok=True)
    esperado={p.as_posix() for p in selecionados}
    originais={}
    with zipfile.ZipFile(padrao) as z:
        for nome in z.namelist():
            relativo=Path(nome).relative_to(PREFIXO_ZIP).as_posix()
            if relativo in esperado: originais[relativo]=z.read(nome)
    manifesto=['VERÍDIA — Entrega acadêmica — 08/12/2026',
               'Código-base: 5fe2d344b3b30e80efae4f64cf1ca636e26f7221',
               'HEAD documental: '+subprocess.run(['git','rev-parse','HEAD'],cwd=raiz,capture_output=True,text=True,check=True).stdout.strip(),
               'SHA-256  caminho relativo','']
    arquivos={}
    for p in selecionados:
        relativo=p.as_posix()
        conteudo=originais.get(relativo,(raiz/p).read_bytes())
        assert conteudo==(raiz/p).read_bytes(),relativo
        arquivos[relativo]=conteudo
        alvo=pasta/p
        alvo.parent.mkdir(parents=True,exist_ok=True)
        alvo.write_bytes(conteudo)
        manifesto.append(hashlib.sha256(conteudo).hexdigest()+'  '+relativo)
    arquivos['MANIFESTO_SHA256.txt']='\n'.join(manifesto).encode('utf-8')
    (pasta/'MANIFESTO_SHA256.txt').write_bytes(arquivos['MANIFESTO_SHA256.txt'])
    final=raiz/'dist/urna-logica-veridia-entrega-academica.zip'
    with zipfile.ZipFile(final,'w',zipfile.ZIP_DEFLATED) as z:
        for nome,conteudo in sorted(arquivos.items()): z.writestr(f'{PREFIXO_ZIP}/{nome}',conteudo)
    with zipfile.ZipFile(final) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(arquivos)
        for nome,conteudo in arquivos.items():
            assert z.read(f'{PREFIXO_ZIP}/{nome}')==conteudo
    for p in ('docs/entrega/MATRIZ_INSPECAO_CODIGO.xlsx','docs/RELATORIO_ACADEMICO.pdf',
              'docs/entrega/COMECE_AQUI.pdf','docs/entrega/GUIA_INSPECAO_DOCENTE.pdf','docs/entrega/RELATORIO_IAG.pdf'):
        assert p in arquivos,p
    sha=hashlib.sha256(final.read_bytes()).hexdigest()
    (raiz/'dist/entrega-academica/ZIP_SHA256.txt').write_text(sha+'  '+final.name+'\n',encoding='utf-8')
    print(f'{len(arquivos)} arquivos; CRC e conteúdo integral conferidos; {final.stat().st_size} bytes.')
    print(final)
    print('SHA-256 '+sha)


if __name__=='__main__': main()
