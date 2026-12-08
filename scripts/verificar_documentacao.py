"""Valida links/linhas/fontes públicas da documentação, sem executar o jogo."""
from pathlib import Path
import ast
import re
import subprocess
from urllib.parse import unquote, urlparse

RAIZ=Path(__file__).resolve().parents[1]
SHA='5fe2d344b3b30e80efae4f64cf1ca636e26f7221'


def main():
    problemas=[]
    links=0
    fontes=[RAIZ/'README.md',RAIZ/'COMECE_AQUI.md',*(RAIZ/'docs').rglob('*.md')]
    for p in fontes:
        texto=p.read_text(encoding='utf-8-sig')
        prosa=re.sub(r'```[\s\S]*?```','',texto)
        prosa=re.sub(r'`[^`]*`','',prosa)
        for match in re.finditer(r'\[[^\]]*\]\(([^)]+)\)',prosa):
            alvo=match.group(1).strip('<>')
            if alvo.startswith(('https:','http:','mailto:','#')): continue
            destino=(p.parent/unquote(alvo.split('#')[0])).resolve()
            links+=1
            if not destino.exists(): problemas.append(f'{p.relative_to(RAIZ)}: link ausente {alvo}')
        for caminho,inicio,fim in re.findall(rf'https://github.com/ariel-velardo/urna-logica-veridia/blob/{SHA}/([^#)\s]+)#L(\d+)-L(\d+)',texto):
            fonte=RAIZ/unquote(caminho)
            if not fonte.is_file() or int(fim)>len(fonte.read_text(encoding='utf-8-sig').splitlines()):
                problemas.append(f'{p.name}: linhas inválidas {caminho}')
        if '\ufffd' in texto: problemas.append(f'{p.name}: caractere de substituição UTF-8')
    protegidos=['veridia','tests','.github','requirements.txt','requirements-interface.txt','constraints.txt','pyproject.toml','.python-version','scripts/exportar_projeto.py','scripts/smoke_servidor.py','docs/METRICAS_RODADA4.json']
    diff=subprocess.run(['git','-c','core.excludesfile=NUL','diff',SHA,'--name-only','--',*protegidos],cwd=RAIZ,check=True,capture_output=True,text=True).stdout.strip()
    if diff: problemas.append('Conteúdo protegido alterado: '+diff)
    for p in [RAIZ/'README.md',RAIZ/'COMECE_AQUI.md',*(RAIZ/'docs').rglob('*.md'),*(RAIZ/'scripts').glob('*.py'),*(RAIZ/'scripts').glob('*.mjs')]:
        t=p.read_text(encoding='utf-8-sig')
        if re.search(r'(ghp_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|sk-proj-[A-Za-z0-9_-]{20,}|-----BEGIN (RSA |EC )?PRIVATE KEY-----)',t):
            problemas.append('Padrão potencialmente sensível em '+p.relative_to(RAIZ).as_posix())
    print(f'{len(fontes)} fontes Markdown; {links} links locais; conteúdo protegido comparado ao commit-base.')
    if problemas:
        for erro in problemas: print(erro)
        return 1
    print('Conferência documental aprovada. Não executa suíte funcional ou benchmarks.')
    return 0


if __name__=='__main__': raise SystemExit(main())
