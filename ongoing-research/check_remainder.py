"""Check the proof tables. Supply the executable path for a full replay."""
from pathlib import Path
from subprocess import check_output
import sys

root = Path(__file__).parent


def check_table():
    # Maximum degree at order 21. Columns before and after the two tests.
    expected = [(list(range(7)), []), ([0, 4, 5, 6], []), ([0, 1, 5, 6, 7], [0]),
                ([6, 7], []), ([0, 7, 8], [0]), ([8], []), ([9], [])]
    for k in range(14, 21):
        m = k//2-1
        fit, viable = [], []
        for a in range(m+1):
            t, g, p = k-a, k-2*m+a, max(1, (k-10-a) | 1)
            if g*p > t:
                continue
            fit.append(a)
            u = t-(g-1)*p
            twice = u*(u-1)+(g-1)*p*(p-1)
            if twice+(21-t)*k >= 193 and 10*t-twice <= 99:
                viable.append(a)
        assert (fit, viable) == expected[k-14]
    print('PASS: degree inequalities at 21')


def read(lines):
    data = {}
    for line in lines:
        tag, *values = line.split()
        assert tag == 'PASS' and len(values) == 10
        r, n, f, k, *counts = map(int, values)
        assert r == 13 and (n, f, k) not in data
        tries, cand, valid, leaves, filtered, packing = counts
        assert tries > 0 and cand >= valid >= 0 and leaves >= filtered >= packing >= 0
        data[n, f, k] = counts
    return data


def check_search():
    saved = read((root/'five-remainder.txt').read_text().splitlines())
    expected = {(n, f, k) for n, start in [(19, 62), (20, 70)]
                for f in range(start, (n-1)**2//4-5)
                for k in range(1, 1+min(5, n-(4*f+n-1)//n))}
    assert saved.keys() == expected
    for n in (19, 20):
        print('Order', n, sum(i == n for i, _, _ in saved), 'comparisons')
    if len(sys.argv) == 2:
        exe = Path(sys.argv[1]).resolve()
        for n, f in sorted({(n, f) for n, f, _ in expected}):
            lines = check_output([str(exe), str(n), str(f), '13'], text=True).splitlines()
            assert read(lines) == {x: saved[x] for x in saved if x[:2] == (n, f)}
            print('PASS: replay', n, f, flush=True)
    else:
        assert len(sys.argv) == 1
        print('PASS: index and counter consistency only, without search replay')


if __name__ == '__main__':
    check_table()
    check_search()
