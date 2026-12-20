"""Check the edition, including both printed tables, against the frozen evidence."""
from pathlib import Path
from fractions import Fraction as Q
import csv
import hashlib
import json
import re

import pymupdf

if not __debug__:
    raise SystemExit("Run without -O so that the assertions are active.")

root = Path(__file__).resolve().parent
archive = root / 'proof-archive'
freeze = root / 'freeze'

def read(path):
    return path.read_text(encoding='utf-8')

def rows(path):
    return [{k: int(v) for k,v in row.items()} for row in csv.DictReader(read(path).splitlines())]

def hashes(directory):
    lines = read(directory / 'SHA256SUMS.txt').splitlines()
    for line in lines:
        value, name = line.split('  ')
        assert hashlib.sha256((directory / name).read_bytes()).hexdigest() == value, name
    return len(lines)

assert hashes(archive) == 8
data = json.loads(read(archive / 'CERTIFICADO-1153.json'))
cards = data['cards']
assert len(cards) == 14 and data['orders'] == [1153, 1166]
assert sum(len(c['vertices']) for c in cards) == 140
assert all(c['comparisons_per_reader'] == len(c['vertices']) * 274668 for c in cards)
assert 140 * 274668 == 38453520
assert min(Q(c['minimum']) for c in cards) > Q(1,20000000)
print('PASS 8 archive hashes, 14 certificates, 140 vertices, exact lower bound')

ceiling = json.loads(read(freeze / 'ceiling.json'))
assert ceiling['witnesses'] == rows(freeze / 'ceiling-archived.csv')
assert ceiling['checks'] == 5493 and sum(a['menos'] for a in ceiling['witnesses']) == 156
assert max(Q(a['nuevo'],a['n']**2) for a in ceiling['witnesses']) == Q(112987,1357225)
coverage = rows(archive / 'COBERTURA.csv')
assert [r['n'] for r in coverage] == list(range(1153,1167))
assert sum(r['total'] for r in coverage) == 945796
for r, a in zip(coverage, ceiling['witnesses'], strict=True):
    assert (r['n'], r['r_max']) == (a['n'], a['nuevo'])
    assert r['total'] == r['r_max'] - r['r_min'] + 1
assert 'REGISTROS PASS: 14 cartas, 140 vertices' in read(freeze / 'replay-records.txt')
assert 'PASS: 14 Certo certificates, 140 vertex margins' in read(freeze / 'replay-certo.txt')
assert 'PASS 5493 MAXIMUM 112987/1357225 EXCLUDED 156' in read(freeze / 'replay-ceiling.txt')
print('PASS archived and recomputed ceilings, coverage totals and replay logs')

def interval(field):
    return list(map(Q,re.findall(r'\d+/\d+|0\.\d+',field)))

for lang in ['en','es']:
    table = read(root / f'certificate-table-{lang}.tex')
    lines = [s for s in table.splitlines() if s.startswith(r'\(')]
    for line, c in zip(lines, cards, strict=True):
        y, p, count, margin = line.split(' & ')
        assert interval(y) == list(map(Q,c['region']))
        assert interval(p) == list(map(Q,c['p_clip'] or []))
        if not c['p_clip']:
            assert p == ('Full polygon' if lang=='en' else 'Polígono completo')
        assert int(count) == len(c['vertices'])
        mantissa, exponent = re.search(r'(\d+\.\d{4})\\cdot10\^\{(-\d+)\}',margin).groups()
        assert abs(Q(c['minimum']) / Q(10)**int(exponent) - Q(mantissa)) <= Q(1,20000)
    print('PASS',lang,'Table 2 intervals, restrictions, vertex counts and rounded minima')
    text = read(root / f'tuza-{lang}.tex')
    assert re.findall(r'\\textbf\{(?:Theorem|Teorema|Corollary|Corolario|Lemma|Lema|Proposition|Proposición) ([\da]+) ',text) == ['1','1a','2','3','4','5','6','7','8','9']
    assert re.findall(r'\\tag\{(\d+)\}',text) == list('123456789')
    assert re.findall(r'^\[(\d+)\]',text,re.M) == [str(i) for i in range(1,11)]
    assert text.count(r'\omega(xyv)') == 2 and 'w(xyz)' not in text
    if lang=='es':
        assert not re.search(r'\b(matching|cubierta|1\.153)\b',text)
        assert 'La demostración del Teorema 2 ocupa' in text
    else:
        assert 'Choose the host packing' in text and 'The proof of Theorem 2 occupies' in text
    for stem, pages in [('tuza',12),('companion',2)]:
        name = stem + '-' + lang
        log = read(freeze / (name + '-build.log'))
        assert not re.search('Overfull|Underfull|undefined references|Undefined control sequence|Missing character',log)
        with pymupdf.open(root / (name + '.pdf')) as d:
            assert len(d) == pages
            front = d[0].get_text()
            assert 'Preprint 1.0' in front and '10.5281/zenodo.25457087' in front
            assert 'https://doi.org/10.5281/zenodo.25457087' in [x.get('uri') for x in d[0].get_links()]
            for page in d:
                assert not re.search(r'\?\?|author review|revisión privada', page.get_text(),re.I)
                for font in page.get_fonts():
                    assert d.extract_font(font[0])[3],font
            if stem=='tuza':
                for label in (['Theorem 1 (','Theorem 1a','Theorem 2','Corollary 3'] if lang=='en' else ['Teorema 1 (','Teorema 1a','Teorema 2','Corolario 3']):
                    assert label in front,label
                assert 'Hicks' in d[1].get_text()
                assert '0.08175' in d[10].get_text() and '1357225' in d[10].get_text()
        print('PASS',name,'PDF, DOI, embedded fonts, build log and pagination')

from render_markdown import DOCS, render

readme = read(root/'README.md')
for stem, folder in DOCS.items():
    for lang in ('en','es'):
        name = f'{stem}-{lang}'
        path = root/folder/name
        for ext in ['.tex','.md','.pdf']:
            f = path.with_suffix(ext)
            assert f.stat().st_size > 1000 and '('+f.relative_to(root).as_posix()+')' in readme, f
            if stem != 'ledger' and ext != '.md':
                assert f.read_bytes() == (root/f.name).read_bytes()
        md = read(path.with_suffix('.md'))
        assert md == render(path.with_suffix('.tex'))
        assert '–verify-only' not in md and md.count('$') % 2 == 0
        if stem == 'tuza':
            assert re.findall(r'\\tag\{(\d+)\}',md) == [str(i) for i in range(1,15)]
            assert md.count('$$') == 48 and md.count('| --- |') >= 3
            assert len(re.findall(r'^\[\d+\] ',md,re.M)) == 10
            assert len(re.findall(r'^## \d+\.',md,re.M)) == 9
            assert '1{,}153' not in md and '1{,}166' not in md
            with pymupdf.open(path.with_suffix('.pdf')) as pdf:
                assert 'TEOREMA-1153.md' in pdf[10].get_text()
            for other in [root/f'certificate-table-{lang}.tex', *root.glob('figures/*.pdf')]:
                assert other.read_bytes() == (root/folder/other.relative_to(root)).read_bytes()
        if stem == 'ledger':
            assert len(re.findall(r'^## \d+\.',md,re.M)) == 7
            log = read(freeze/(name+'-build.log'))
            assert not re.search('Overfull|Underfull|undefined references|Undefined control sequence|Missing character',log)
            with pymupdf.open(path.with_suffix('.pdf')) as pdf:
                assert len(pdf)==2 and '10.5281/zenodo.25457087' in pdf[0].get_text()
                assert all(pdf.extract_font(f[0])[3] for pg in pdf for f in pg.get_fonts())
                assert '??' not in ''.join(pg.get_text() for pg in pdf)
        assert (root/folder/'preamble.tex').read_bytes() == (root/'preamble.tex').read_bytes()
        print('PASS',name,'PDF, LaTeX, Markdown, README')
for f in [*root.glob('*.md'), *root.glob('0*/*.md'),archive/'INPUTS.md']:
    for url in re.findall(r'\]\(([^)]+)\)',read(f)):
        if not url.startswith(('https://','mailto:','#')):
            target=(f.parent/url).resolve()
            assert target.is_relative_to(root) and target.is_file(),(f,url)
print('PASS 18 deliverables, local links, page 11 and Markdown sources')
