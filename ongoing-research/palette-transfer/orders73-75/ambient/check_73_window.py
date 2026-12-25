"""Check that the order-73 archives cover the whole canonical window 1315 <= m <= 1350."""
from collections import Counter
import gzip
import json
from pathlib import Path


def load(path):
    with gzip.open(path, 'rt', encoding='utf-8') as stream:
        return json.load(stream)


def keys(rows):
    return {tuple(h[:2]) for h in rows}


here = Path(__file__).resolve().parent
initial, retained = load(here.parent/'window-73.json.gz')
if not all(1315 <= m <= 1350 for r, m, *_ in initial) or not keys(retained) <= keys(initial):
    raise ArithmeticError('incorrect order-73 predecessor scope')
live = keys(retained)
for name in ('ambient-lower73', 'order73-m1329'):
    earlier = load(here/f'{name}.json.gz')[0]
    if not set(map(tuple, earlier)) <= set(map(tuple, initial)):
        raise ArithmeticError(('altered opening bounds', name))
    live -= keys(earlier)
allowed = {tuple(row) for row in initial if tuple(row[:2]) in live}
done = set()
for path in sorted(here.glob('order73-continued-*.json.gz')):
    state, records, *_ = load(path)
    profiles = keys(state)
    if not profiles or len(profiles) != len(state) or not set(map(tuple, state)) <= allowed:
        raise ArithmeticError(('incorrect order-73 batch scope', path.name))
    summary = dict(sorted(Counter(m for r, m in profiles).items()))
    replay = path.with_name(path.name.removesuffix('.json.gz')+'-replay.txt')
    if replay.read_text(encoding='utf-8').strip() != f'PASS 73 {len(state)} {len(records)} {summary}':
        raise ArithmeticError(('unmatched order-73 replay', path.name))
    done |= profiles
left = live-done
print('PASS' if not left else 'OPEN', len(live), len(done), len(left))
print('Consecutive upper slice starts at', max((m for r, m in left), default=1314)+1)
