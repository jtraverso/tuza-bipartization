"""Check the order-74 continuation scope against the inherited window."""
from collections import Counter
import gzip
import json
from pathlib import Path

def load(path):
    with gzip.open(path,'rt',encoding='utf-8') as stream:
        return json.load(stream)

def keys(rows):
    return {tuple(h[:2]) for h in rows}

here=Path(__file__).resolve().parent
initial,retained=load(here.parent/'window-74.json.gz')
earlier,*_=load(here/'ambient-lower74.json.gz')
if (not all(1351<=m<=1387 for r,m,*_ in initial)
        or not keys(retained)<=keys(initial)
        or not set(map(tuple,earlier))<=set(map(tuple,initial))
        or not keys(earlier)<=keys(retained)):
    raise ArithmeticError('incorrect order-74 predecessor scope')
live=keys(retained)-keys(earlier)
allowed={tuple(row) for row in initial if tuple(row[:2]) in live}
done=set()
for path in sorted(here.glob('order74-continued-*.json.gz')):
    state,records,*_=load(path)
    profiles=keys(state)
    if not profiles or len(profiles)!=len(state) or not set(map(tuple,state))<=allowed:
        raise ArithmeticError(('incorrect order-74 batch scope',path.name))
    summary=dict(sorted(Counter(m for r,m in profiles).items()))
    expected=f'PASS 74 {len(state)} {len(records)} {summary}'
    replay=path.with_name(path.name.removesuffix('.json.gz')+'-replay.txt')
    if replay.read_text(encoding='utf-8').strip()!=expected:
        raise ArithmeticError(('unmatched order-74 replay',path.name))
    done |= profiles
left=live-done
print('PASS',len(live),len(done),len(left))
print(dict(sorted(Counter(m for r,m in left).items())))
print('Consecutive upper slice starts at',max((m for r,m in left),default=1350)+1)
