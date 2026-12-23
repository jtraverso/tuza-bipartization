"""Check that the two order-73 archives cover the entire remaining slice."""
import gzip
import json
from pathlib import Path

here = Path(__file__).resolve().parent

def load(path):
    with gzip.open(path, 'rt', encoding='utf-8') as source:
        return json.load(source)

initial, remaining = load(here.parent / 'window-73.json.gz')
earlier, _, _, _ = load(here / 'ambient-lower73.json.gz')
latest, _, _, _ = load(here / 'order73-m1329.json.gz')

def profiles(histories):
    return {tuple(row[:2]) for row in histories if row[1] == 1329}

needed = profiles(remaining)
covered = profiles(earlier) | profiles(latest)
if needed - covered:
    raise ArithmeticError(('uncovered profiles', sorted(needed - covered)))

latest_scope = profiles(latest)
if {tuple(row) for row in latest} != {
    tuple(row) for row in initial if tuple(row[:2]) in latest_scope
}:
    raise ArithmeticError('latest archive omits an original opening history')

print('PASS: all', len(needed), 'residual profiles at order 73 and m=1329 are covered')
