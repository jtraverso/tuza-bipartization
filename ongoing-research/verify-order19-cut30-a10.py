import argparse
import gzip
import hashlib
from itertools import combinations, permutations, product
import json
from pathlib import Path
import subprocess
import tempfile

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool


X_PAIRS = list(combinations(range(9), 2))
Y_PAIRS = list(combinations(range(8), 2))
INDEPENDENT_X = tuple(range(1, 5))
X_EXCEPTIONS = (2197488, 1075939184)


def y_representatives(masks):
    representatives = {}
    index = {edge: i for i, edge in enumerate(Y_PAIRS)}
    for mask in masks:
        edges = [edge for i, edge in enumerate(Y_PAIRS) if mask >> i & 1]
        degrees = [sum(v in edge for edge in edges) for v in range(8)]
        groups = [tuple(v for v, degree in enumerate(degrees) if degree == d)
                  for d in sorted(set(degrees), reverse=True)]
        key = min(sum(1 << index[tuple(sorted((order[u], order[v])))] for u, v in edges)
                  for parts in product(*(permutations(group) for group in groups))
                  for order in (sum(parts, ()),))
        representatives.setdefault(key, mask)
    return list(representatives.values())


def tile_reservations(executable, x_mask, y_mask):
    output = subprocess.check_output([executable, '--two-cross-tiles', str(x_mask), str(y_mask)], text=True)
    sizes, *rows = output.splitlines()
    assert sizes.startswith('sizes ')
    x_larger, y_larger = map(int, sizes.split()[1:])
    allowed = {(side, size): {()} for side, size in product(range(2), [9, 10, 13, 14])}
    for row in rows:
        side, size, first, second = map(int, row.split())
        allowed[side, size].add((first,) if second == -1 else tuple(sorted((first, second))))
    return x_larger, y_larger, allowed


def cross_variable(x, y):
    return 1 + 8*x + y


def formula_for(x_mask, y_mask, reservations):
    x_edges = [edge for i, edge in enumerate(X_PAIRS) if not x_mask >> i & 1]
    y_edges = [edge for i, edge in enumerate(Y_PAIRS) if y_mask >> i & 1]
    x_holes = [8-sum(v in edge for edge in x_edges) for v in range(9)]
    y_holes = [7-sum(v in edge for edge in y_edges) for v in range(8)]
    x_larger, y_larger, allowed = reservations
    triangles = []
    for x, z in x_edges:
        for y in range(8):
            triangles.append(((cross_variable(x,y), cross_variable(z,y)), (19*x+z,), ()))
    for y, z in y_edges:
        for x in range(9):
            triangles.append(((cross_variable(x,y), cross_variable(x,z)), (), (19*(y+9)+z+9,)))
    for x, y, anchor in product(range(9), range(8), (17,18)):
        triangles.append(((cross_variable(x,y),), (19*x+anchor,), (19*(y+9)+anchor,)))

    forbidden = set()
    for cross, x_edges_used, y_edges_used in triangles:
        if ((x_larger and x_edges_used in allowed[0,14] and y_edges_used in allowed[1,9]) or
            (y_larger and x_edges_used in allowed[0,13] and y_edges_used in allowed[1,10])):
            forbidden.add(tuple(sorted(cross)))
    for (cross, first_x, first_y), (other, second_x, second_y) in combinations(triangles, 2):
        if set(cross).intersection(other) or set(first_x).intersection(second_x) or set(first_y).intersection(second_y):
            continue
        if tuple(sorted(first_x+second_x)) in allowed[0,13] and tuple(sorted(first_y+second_y)) in allowed[1,9]:
            forbidden.add(tuple(sorted(cross+other)))
    formula = CNF(from_clauses=[[-i for i in clause] for clause in sorted(forbidden, key=lambda c:(len(c),c))
                                if not any(s in forbidden for k in range(1,len(clause)) for s in combinations(clause,k))])
    pool = IDPool(start_from=73)
    rows = [[cross_variable(x,y) for y in range(8)] for x in range(9)]
    cols = [[cross_variable(x,y) for x in range(9)] for y in range(8)]

    def insert(kind, literals, bound):
        if (kind == 'atmost' and bound >= len(literals)) or (kind == 'atleast' and bound <= 0):
            return
        if not 0 <= bound <= len(literals):
            formula.append([])
            return
        formula.extend(getattr(CardEnc,kind)(lits=literals, bound=bound, vpool=pool, encoding=EncType.seqcounter).clauses)

    insert('equals', list(range(1,73)), 30)
    for x, d in enumerate(x_holes):
        low, high = (3,3) if x in INDEPENDENT_X else (d,min(8,(70-8*d)//6))
        insert('atleast', rows[x], low)
        insert('atmost', rows[x], high)
    for y, d in enumerate(y_holes):
        insert('atleast', cols[y], 1+d)
        insert('atmost', cols[y], min(9,(85-9*d)//7))
        insert('atleast', cols[y][1:5], 1)
    for x, y in product(range(9),range(8)):
        current = cross_variable(x,y)
        insert('atmost', [i for i in rows[x]+cols[y] if i != current], 15-x_holes[x]-y_holes[y])
    return formula


def verify(args):
    for edges, size, capacity in [(18,9,9),(19,10,14)]:
        report = subprocess.check_output([args.eight,str(edges),str(size),'3'],text=True)
        assert report.splitlines()[-1] == f'Maximum bad capacity {capacity}'
        print(report,end='',flush=True)

    eleven_masks = subprocess.check_output([args.types, '11'], text=True)
    eleven_report = subprocess.check_output([args.nine, '11', '13', '9', '--types'], input=eleven_masks, text=True)
    assert eleven_report.splitlines() == [
        'PASS 11 13 3252 2966 0 9',
        'Larger packing 1568, one spoke 1386, one base 6, cut comparison 6',
    ]
    print(eleven_report,end='',flush=True)

    type_masks = subprocess.check_output([args.types, '10'], text=True)
    x_report = subprocess.check_output([args.nine, '10', '13', '8', '--types'], input=type_masks, text=True)
    x_residual = [int(line.split()[1]) for line in x_report.splitlines() if line.startswith('RESIDUAL ')]
    assert set(x_residual) == set(X_EXCEPTIONS) and len(x_residual) == 2
    assert any(line.startswith('PASS 10 13 1637 1537 ') for line in x_report.splitlines())
    print(x_report, end='', flush=True)
    y_report = subprocess.check_output([args.eight, '18', '10', '0', '4', '--list-failures'], text=True)
    assert any(line.startswith('PASS 18 10 0 13123110 ') for line in y_report.splitlines())
    y_residual = [int(line.split()[1]) for line in y_report.splitlines() if line.startswith('RESIDUAL ')]
    representatives = y_representatives(y_residual)
    assert len(representatives) == 10
    print('Y residual masks', len(y_residual), 'isomorphism types', len(representatives), flush=True)

    records = json.loads((args.certificates/'certificates.json').read_text())
    by_pair = {(item['x'],item['y']):item for item in records}
    assert len(records) == 20 and set(by_pair) == set(product(X_EXCEPTIONS,representatives))
    with tempfile.TemporaryDirectory(dir=args.scratch) as folder:
        encoding, proof = (Path(folder)/name for name in ('case.cnf','case.drat'))
        for x, y in product(X_EXCEPTIONS,representatives):
            x_larger, y_larger, reservations = tile_reservations(args.nine,x,y)
            assert all((19*min(u,v)+max(u,v),) in reservations[0,13]
                       for u in INDEPENDENT_X for v in (0,5,6,7,8))
            formula = formula_for(x,y,(x_larger,y_larger,reservations))
            record = by_pair[x,y]
            assert (formula.nv,len(formula.clauses)) == (record['variables'],record['clauses'])
            formula.to_file(str(encoding))
            normalized = encoding.read_bytes().replace(b'\r\n',b'\n')
            assert hashlib.sha256(normalized).hexdigest() == record['input_sha256']
            compressed = (args.certificates/f'{x}-{y}.drat.gz').read_bytes()
            assert hashlib.sha256(compressed).hexdigest() == record['proof_sha256']
            proof.write_bytes(gzip.decompress(compressed))
            check = subprocess.check_output([args.drat_trim,str(encoding),str(proof),'-I'],text=True)
            assert 's VERIFIED' in check
            print('VERIFIED',x,y,flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ['nine','eight','types','drat-trim']:
        parser.add_argument('--'+name,type=lambda path:str(Path(path).resolve()),required=True)
    parser.add_argument('--certificates',type=Path,default=Path(__file__).parent/'certificates'/'order19-cut30-a10')
    parser.add_argument('--scratch',type=Path,default=Path.cwd())
    verify(parser.parse_args())
