"""Replay the exact order-76 checks and verify their collective scope."""
import gzip
import json
from pathlib import Path
import sys

import check_ambient76
import check_late_histories76
import check_strengthened

HERE = Path(__file__).resolve().parent
GROUPS = {1427:['warm76-latest-1427','warm76-final-two1427'],
        1426:['warm76-latest-1426','warm76-extra1426','warm76-next1426','warm76-terminal1426','warm76-updated1426','warm76-cut76last','warm76-crossed1426','warm76-two-more1426','warm76-squares1426','warm76-square376','warm76-square372','warm76-last-plain','warm76-followup-faces','warm76-face370','warm76-joint-stage6','warm76-threshold12-380','warm76-threshold6-range','warm76-early-high','warm76-stage12-batch','warm76-first-three','warm76-final1426']}

def load(name):
    with gzip.open(HERE / (name + '.json.gz'), 'rt', encoding='utf-8') as stream:
        return json.load(stream)

def scope(histories):
    result = {}
    for history in histories:
        key = tuple(history[:4])
        if key in result:
            raise ArithmeticError(('duplicate history', key))
        result[key] = history[4]
    return result

def main():
    check_strengthened.main()
    front, records, saved = load('order76-frontier-120')
    initial = json.loads((HERE / 'strengthened-frontier.json').read_bytes())
    if front != initial or len(front) != 1268:
        raise ArithmeticError('unmatched input to the 120-record check')
    result = check_late_histories76.check(front, records)
    if result != saved or len(result) != 497:
        raise ArithmeticError('the 120-record check has a different frontier')
    print('PASS 172 profiles and 1,268 histories reduced to 98 and 497', flush=True)

    certified = {}
    for m, names in GROUPS.items():
        expected = scope(h for h in result if h[1] == m)
        checked = {}
        for name in names:
            front, _, left = load(name)
            if left or not front or any(h[1] != m for h in front):
                raise ArithmeticError(('unexpected certificate scope', name))
            print(name, flush=True)
            check_ambient76.check(HERE / (name + '.json.gz'))
            for key, upper in scope(front).items():
                if upper > expected.get(key, -1):
                    raise ArithmeticError(('certificate outside the frontier', name, key))
                checked[key] = max(checked.get(key, -1), upper)
        if checked != expected:
            raise ArithmeticError(('incomplete collective coverage', m))
        certified[m] = len(checked)
    if certified != {1427: 65, 1426: 432}:
        raise ArithmeticError(('unexpected total', certified))
    print('PASS all 497 opening histories at order 76', flush=True)

if __name__ == '__main__':
    main()
