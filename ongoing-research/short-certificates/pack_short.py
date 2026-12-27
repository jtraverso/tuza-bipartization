"""Merge the output files of search_short.py into the archive read by verify_short.py.

usage: pack_short.py n output.json.gz file.pkl [file.pkl ...]
"""
import gzip
import json
import pickle
import sys


def main():
    n, cuts, squares, records, profiles = int(sys.argv[1]), {}, {}, {}, {}
    for name in sys.argv[3:]:
        with open(name, "rb") as stream:
            order, some_cuts, some_squares, done = pickle.load(stream)
        assert order == n
        for r, m, (density, capacity, edges, by_cut, by_square, *blocks) in done:
            record = json.dumps([density, capacity, edges,
                                 [[cuts.setdefault(some_cuts[i], len(cuts)), w] for i, w in by_cut],
                                 [[squares.setdefault(some_squares[i], len(squares)), w] for i, w in by_square], *blocks])
            profiles.setdefault((r, m), records.setdefault(record, len(records)))
    used = {i: j for j, i in enumerate(sorted(set(profiles.values())))}
    kept = [json.loads(record) for record, i in records.items() if i in used]
    data = [n, list(cuts), list(squares), kept, [[r, m, used[i]] for (r, m), i in sorted(profiles.items())]]
    with gzip.GzipFile(sys.argv[2], "wb", mtime=0) as stream:
        stream.write(json.dumps(data, separators=(",", ":")).encode())
    print("order", n, "profiles", len(profiles), "certificates", len(kept), "cuts", len(cuts), "squares", len(squares))


if __name__ == "__main__":
    main()
