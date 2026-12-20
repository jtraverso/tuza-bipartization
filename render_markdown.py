"""Render the fixed TeX sources of Preprint 1.0 as GitHub Markdown."""
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
DOCS={'tuza':'01_manuscript','companion':'05_formalization','ledger':'06_proof_ledger'}
LABELS={'eq:order':10,'eq:ceiling':11,'eq:affine':12,'eq:design':13,'eq:square':14,'tab:certs':2}
def render(src):
    stem,lang=src.stem.split('-')
    en=lang=='en'
    t=src.read_text(encoding='utf8')
    title=re.search(r'\\title\{(.+)\}',t)[1]
    doi=re.search(r'https://doi.org/(10\.5281/zenodo\.\d+)',t)[1]
    t=t.split(r'\maketitle')[1].split(r'\end{document}')[0]
    lines=['# '+title,'','**Juan Pablo Traverso Gianini**  ',
           ('Independent researcher, Santiago, Chile' if en else 'Investigador independiente, Santiago, Chile')+'  ',
           '[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)','',
           'Preprint 1.0 · '+('December 20, 2026' if en else '20 de diciembre de 2026'),'',
           f'DOI [{doi}](https://doi.org/{doi}) · [PDF]({src.stem}.pdf) · [LaTeX]({src.name}) · ['+('Repository' if en else 'Repositorio')+'](../README.md)','']
    if stem!='tuza':
        lines.extend(['[Triangle packing and an explicit bipartization bound](../01_manuscript/tuza-en.md)' if en else '[Empaquetamiento de triángulos y una cota explícita de bipartización](../01_manuscript/tuza-es.md)',''])
    if stem=='tuza':
        tab=f'certificate-table-{lang}.tex'
        t=t.replace(r'\input{'+tab+'}',(src.parent/tab).read_text(encoding='utf8'))
    t=t.replace(r'\begin{abstract}','## '+('Abstract' if en else 'Resumen')+'\n').replace(r'\end{abstract}','')
    t=t.replace(r'\texorpdfstring{\(1\,153\)}{1 153}','1 153')
    t=t.replace(r'\mbox{\path{resultado1153/}}',r'\path{resultado1153/}').replace(r'\path{resultado1153/}\allowbreak\mbox{\path{TEOREMA-1153.md}}',r'\path{resultado1153/TEOREMA-1153.md}')
    t=re.sub(r'\\eqref\{([^}]+)\}',lambda m:'('+str(LABELS[m[1]])+')',t)
    t=re.sub(r'\\ref\{([^}]+)\}',lambda m:str(LABELS[m[1]]),t)
    def equation(m):
        return r'\['+m[2].strip()+r'\tag{'+str(LABELS[m[1]])+r'}\]'
    t=re.sub(r'\\begin\{equation\}\\label\{(.*?)\}(.*?)\\end\{equation\}',equation,t,flags=re.S)
    t=re.sub(r'\\label\{[^}]+\}','',t)
    t=re.sub(r'\\\[([\s\S]*?)\\\]',lambda m:'\n\n$$\n'+m[1].strip()+'\n$$\n\n',t)
    t=re.sub(r'\\\((.*?)\\\)',lambda m:'$'+m[1]+'$',t)
    t=t.replace(r'\(\square\)','∎').replace(r'$\square$','∎')
    def figure(m):
        f=m[1]
        cap=re.search(r'\\caption\{(.+)\}',f)[1]
        if r'\panel' in f:
            panels=re.findall(r'\\panel\{(.+?)\}\{(.+?)\}',f)
            assert len(panels)==3
            body='\n'.join(f'{i}. **{a}** {b}' for i,(a,b) in enumerate(panels,1))
            num=1
        else:
            file=re.search(r'\{figures/(.+?)\.pdf\}',f)[1]
            alt='Two packed triangles and the three triangles after the exchange' if en else 'Dos triángulos originales y tres después del intercambio'
            body=f'![{alt}](figures/{file}.png)'
            num=2
        return '\n'+body+'\n\n**'+('Figure' if en else 'Figura')+f' {num}.** '+cap+'\n'
    t=re.sub(r'\\begin\{figure\}(.*?)\\end\{figure\}',figure,t,flags=re.S)
    def table(m):
        rows=[s.replace(r'\midrule','').strip().removesuffix('\\\\').strip().split(' & ') for s in m[1].splitlines() if ' & ' in s]
        assert len(rows) in [3,8,15] and all(len(a)==len(rows[0]) for a in rows),rows
        rows.insert(1,['---']+['---' if len(rows[0])==2 else '---:' for x in rows[0][1:]])
        return '\n'+'\n'.join('| '+' | '.join(a)+' |' for a in rows)+'\n'
    t=re.sub(r'\\begin\{tabular\}(.*?)\\end\{tabular\}',table,t,flags=re.S)
    for i in range(1,3):
        t=re.sub(r'\\caption\{(.+)\}',lambda m:'**'+('Table' if en else 'Tabla')+f' {i}.** '+m[1],t,count=1)
    t=re.sub(r'\\begin\{table\}\[.*?\]|\\end\{table\}|\\(?:begin|end)\{center\}|\\centering\\small.*|\\small\\setlength.*|\\setcounter\{equation\}\{9\}|\\clearpage','',t)
    t=re.sub(r'\\href\{([^}]+)\}\{([^}]+)\}',r'[\2](\1)',t)
    t=re.sub(r'\\url\{([^}]+)\}',r'<\1>',t)
    t=re.sub(r'\\path\{([^}]+)\}',lambda m:chr(96)+m[1]+chr(96),t)
    t=re.sub(r'\\textbf\{([^}]+)\}',r'**\1**',t)
    t=re.sub(r'\\emph\{([^}]+)\}',r'*\1*',t)
    t=t.replace(r'\linebreak[1]','').replace(r'\noindent','').replace(r' \quad**','  \n**')
    t=t.replace(r'\begin{quote}\small','').replace(r'\end{quote}','').replace(chr(96)+'\\\\',chr(96)+'  ')
    t=t.replace(r'\begin{enumerate}','').replace(r'\end{enumerate}','')
    sec=sub=item=0
    for s in t.splitlines():
        head=re.fullmatch(r'\\(section\*?|subsection)\{(.*)\}',s)
        if head:
            kind,subtitle=head.groups()
            if kind=='section':
                sec+=1;sub=0
                s=f'## {sec}. {subtitle}'
            elif kind=='subsection':
                sub+=1
                s=f'### {sec}.{sub} {subtitle}'
            else:s='## '+subtitle
            s='\n'+s+'\n'
        if s.startswith(r'\item '):
            item+=1
            s=f'{item}. '+s[6:]+'\n'
        if s.startswith('[') and re.match(r'^\[\d+\] ',s):s='\n'+s
        if s.startswith('**2020 MSC.**'):s=s.rstrip()+'  '
        lines.append(re.sub(r'(?<=\w)--(?=\w)', '–', s.replace('~',' ')))
    return re.sub(r'\n{3,}','\n\n','\n'.join(lines)).strip()+'\n'

if __name__=='__main__':
    for name,folder in DOCS.items():
        for lang in ['en','es']:
            src=ROOT/folder/f'{name}-{lang}.tex'
            result=render(src)
            out=src.with_suffix('.md')
            if '--write' in sys.argv:
                out.write_bytes(result.encode())
            if out.read_bytes()!=result.encode():
                raise SystemExit(f'Stale Markdown: {out}')
            print('PASS',out.name,len(result))
