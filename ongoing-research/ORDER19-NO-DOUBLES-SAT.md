# Checked exclusions for pivot shapes without double sides

Let $H$ be a triangle-free leave on 19 vertices, with 58 or 59 edges and $b(H)\ge8$, in the [no-double case at packing number 14](ORDER19-NO-DOUBLES.md). For a maximum degree-sum edge, let $A,B$ be its disjoint independent neighborhoods and $R$ the remaining vertices. Write $a=|A|$, $b=|B|$, and $g=e(H[R])$. Both endpoints have no neighbors in $R$.

Every vertex in $A$ is adjacent to the pivot of degree $a$, so its degree is at most $b$. Likewise every degree in $B$ is at most $a$. Adding the degree bounds on each side separately gives
$$
e(H)\le ab+g+\min\{e(A,R),e(B,R)}
\le ab+g+\min(a-1,b-1)\alpha(H[R]).
$$
In either remaining remainder size, $a,b\ge5$. For $|R|=4$, a smaller part of size at most four gives $ab\le44$. If the remainder is independent, the bound is at most $44+3\cdot4=56$. Otherwise $g\le4$ and $\alpha(H[R])\le3$, so the bound is at most 57. For $|R|=5$, a part of size at most four gives $ab\le40$. According to whether the independence number is five, four, or at most three, the upper bounds on $g$ are zero, four, and six. The corresponding edge bounds are at most 55, 56, and 55.

For a five-vertex remainder that is a pentagon and $(a,b)=(5,9)$, the bound is $45+5+8=58$. At 58 edges it forces eight contacts from $A$ into the remainder and degree five at each vertex of $B$. It excludes 59 edges for this pivot shape directly.

The feasible-packing encoding uses variables for edges of $H$ and for members of a fourteen-triangle packing. It fixes the pivot edges, the independent sides, and the labelled remainder. A selected packed triangle uses no edge of $H$, and no two selected triangles share a side. The leave is triangle-free, and present edges meet the maximum degree-sum bound. Every cut putting the two pivot neighborhoods on opposite sides must cost at least eight. The encoding also imposes that bound on their single-vertex switches.

In this case a packed triangle has at most one outside vertex with at least two neighbors in it in $H$. Two witnesses to the same side give a double. Witnesses at different vertices on different sides give two edge-disjoint triangles that replace one packed triangle, contradicting the maximum packing size. The encoding uses this fact for each selected triangle. Sorting contact sets within each pivot neighborhood only relabels nonpivot vertices.

For the $(7,8)$ four-cycle case, the [quotient packing argument](ORDER19-CYCLIC-REMAINDER.md) requires at least four sparse open vertices. In addition, every packed triangle avoiding the two pivots must use a sparse vertex. The stronger formula uses these two restrictions and the minimum-square choice of maximum packing. If $uvx$ belongs to that packing and $w$ witnesses $uv$ in the leave, replacing $uvx$ by $uvw$ increases the leave degree of $x$ by two and decreases that of $w$ by two. Minimality gives
$$
(d_H(x)+2)^2+(d_H(w)-2)^2-d_H(x)^2-d_H(w)^2=4(d_H(x)-d_H(w))+8\ge0.
$$
Thus $d_H(w)\le d_H(x)+2$. The degree and nondegree counters encode precisely the forbidden simultaneous bounds $d_H(w)\ge d$ and $d_H(x)\le d-3$ when the triangle and witness are present.

The resulting formulas were proved unsatisfiable. The proof traces were checked separately with DRAT-trim.

| Leave edges | $(a,b)$ | Remainder | DIMACS variables | DIMACS clauses | Checked core proof |
|---:|---:|---|---:|---:|---|
| 58 | $(5,9)$ | Pentagon | 89,718 | 183,891 | [Compressed DRAT](certificates/no-double-19/cert-58-c5-a5-core.drat.gz) |
| 58 | $(5,10)$ | Four-cycle | 59,504 | 128,143 | [Compressed DRAT](certificates/no-double-19/cert-58-c4-a5-core.drat.gz) |
| 59 | $(5,10)$ | Four-cycle | 59,518 | 128,171 | [Compressed DRAT](certificates/no-double-19/cert-59-c4-a5-core.drat.gz) |
| 58 | $(5,9)$ | $K_{2,3}$ | 80,155 | 163,895 | [Compressed original DRAT](certificates/no-double-19/cert-58-k23-a5.drat.xz) |
| 59 | $(5,9)$ | $K_{2,3}$ | 80,181 | 163,947 | [Compressed DRAT](certificates/no-double-19/cert-59-k23-a5-core.drat.gz) |
| 58 | $(6,9)$ | Four-cycle | 60,770 | 131,223 | [Compressed DRAT](certificates/no-double-19/cert-58-c4-a6-core.drat.xz) |
| 59 | $(6,9)$ | Four-cycle | 60,792 | 131,267 | [Compressed original DRAT](certificates/no-double-19/cert-59-c4-a6.drat.xz) |
| 58 | $(7,8)$ | Four-cycle | 62,045 | 274,323 | [Split compressed DRAT](certificates/no-double-19/cert-58-c4-a7-tight.drat.xz.part01) |
| 59 | $(7,8)$ | Four-cycle | 62,071 | 274,375 | [Split compressed DRAT](certificates/no-double-19/cert-59-c4-a7-tight.drat.gz.part01) |

At 58 and 59 edges the listed exclusions cover every four-cycle remainder. The admissible pivot sizes are $(5,10)$, $(6,9)$, and $(7,8)$. Remainders with other induced graphs are still needed in the order-19 argument.

## Reproduction of the $(7,8)$ four-cycle row at 59 edges

Generate the 62,071-variable, 274,375-clause formula as follows.

```sh
python verify-order19-no-double-sat.py 7 59 --cyclic-tightening --cnf-only c4-a7-59.cnf
```

The SHA-256 of the DIMACS input with LF line endings is `29d3723fd4c5c13f656cf64b95d06c76cd71458aaef098ce7a0cd43abe239644`. The [check record](no-double-59-c4-a7-replay.txt) gives the size of the checked core. The split gzip archive contains the raw proof in contiguous numbered parts. To reconstruct it, concatenate the compressed bytes in ascending part order and decompress the resulting gzip stream.

```sh
cat certificates/no-double-19/cert-59-c4-a7-tight.drat.gz.part* | gzip -dc > c4-a7-59.drat
drat-trim c4-a7-59.cnf c4-a7-59.drat -I
```

## Reproduction of the $(7,8)$ four-cycle row at 58 edges

```sh
python verify-order19-no-double-sat.py 7 58 --cyclic-tightening --cnf-only c4-a7-58.cnf
cat certificates/no-double-19/cert-58-c4-a7-tight.drat.xz.part* | xz -dc > c4-a7-58.drat
drat-trim c4-a7-58.cnf c4-a7-58.drat -I
```

The LF-normalized DIMACS SHA-256 is `4c39bca9dc8e2380c504f0fd5e8a2eef3360a677184b8c697a88d0d8d029189e`.
The uncompressed DRAT SHA-256 is `90dd88bd78d8b4bc415288879996e51935f24fbd5f9ec6dd640ff00cbb958c4a`.
The [check record](no-double-58-c4-a7-replay.txt) records the separately run verification.

## Reproduction of the other rows

Use the [formula generator](verify-order19-no-double-sat.py) with Python-SAT `1.9.dev15`. Use [DRAT-trim](https://github.com/marijnheule/drat-trim/blob/master/drat-trim.c), source blob `cf8a676ffcc7ef5a47124bbafc9b680a2df333e0`. On the Windows build used here, `gcc -O3 -Dgetc_unlocked=getc drat-trim.c -o drat-trim.exe` provides the compatible input routine.

```sh
python verify-order19-no-double-sat.py 5 58 --remainder cycle5 --cnf-only leave58.cnf
python verify-order19-no-double-sat.py 5 58 --remainder cycle4 --cnf-only c4-58.cnf
python verify-order19-no-double-sat.py 5 59 --remainder cycle4 --cnf-only leave59.cnf
python verify-order19-no-double-sat.py 5 58 --remainder bipartite23 --cnf-only k23-58.cnf
python verify-order19-no-double-sat.py 5 59 --remainder bipartite23 --cnf-only k23-59.cnf
python verify-order19-no-double-sat.py 6 58 --remainder cycle4 --cnf-only c4-a6-58.cnf
python verify-order19-no-double-sat.py 6 59 --remainder cycle4 --cnf-only c4-a6-59.cnf
python -c "import gzip; from pathlib import Path; Path('leave58.drat').write_bytes(gzip.decompress(Path('certificates/no-double-19/cert-58-c5-a5-core.drat.gz').read_bytes()))"
python -c "import gzip; from pathlib import Path; Path('c4-58.drat').write_bytes(gzip.decompress(Path('certificates/no-double-19/cert-58-c4-a5-core.drat.gz').read_bytes()))"
python -c "import gzip; from pathlib import Path; Path('leave59.drat').write_bytes(gzip.decompress(Path('certificates/no-double-19/cert-59-c4-a5-core.drat.gz').read_bytes()))"
python -c "import gzip; from pathlib import Path; Path('k23-59.drat').write_bytes(gzip.decompress(Path('certificates/no-double-19/cert-59-k23-a5-core.drat.gz').read_bytes()))"
python -c "import lzma,shutil; a=lzma.open('certificates/no-double-19/cert-58-k23-a5.drat.xz'); b=open('k23-58.drat','wb'); shutil.copyfileobj(a,b); a.close(); b.close()"
python -c "import lzma,shutil; a=lzma.open('certificates/no-double-19/cert-59-c4-a6.drat.xz'); b=open('c4-a6-59.drat','wb'); shutil.copyfileobj(a,b); a.close(); b.close()"
python -c "import lzma,shutil; a=lzma.open('certificates/no-double-19/cert-58-c4-a6-core.drat.xz'); b=open('c4-a6-58.drat','wb'); shutil.copyfileobj(a,b); a.close(); b.close()"
drat-trim k23-58.cnf k23-58.drat -I
drat-trim k23-59.cnf k23-59.drat -I
drat-trim c4-a6-58.cnf c4-a6-58.drat -I
drat-trim c4-a6-59.cnf c4-a6-59.drat -I
drat-trim leave58.cnf leave58.drat -I
drat-trim c4-58.cnf c4-58.drat -I
drat-trim leave59.cnf leave59.drat -I
```

To regenerate a trace instead, replace `--cnf-only leave58.cnf` with `--budget 0 --certificate leave58`, and likewise for the other cases. For `c4-a6-58.drat`, DRAT-trim verified both the original trace and the extracted core in separate runs. The compressed core decompresses to the checked core byte for byte. Its SHA-256 appears in the archive manifest. The formula generator is deterministic. The SHA-256 digests of the DIMACS files after normalizing their line endings to LF are

- `60501eb3f9b2159e5b67736b5039114e747a13da04e536ec66faf89e08b3eaf6` for `cert-58-c5-a5.cnf`.
- `accc303cc579038b05bf7cd729802456da6f1580f04c6dd55cef3a4968ae5178` for `cert-58-c4-a5.cnf`.
- `028a68c34f1e50508ce3e6c07d60c5d3fc4a28ebe2b7a577f006057298445116` for `cert-59-c4-a5.cnf`.
- `29e158c9948ece309395a1ebf4a5c4e094e98759a974788c2f73f34e51981690` for `cert-58-k23-a5.cnf`.
- `b4799220765709e87666572d6caca1dc3dbb35a30a40a5faa2540df189090ffd` for `cert-59-k23-a5.cnf`.
- `4cc54225496fcb4ec9ff5fb83b0dde7cd0f5c92e6cbc6fe3456e7fcd57434a30` for `cert-58-c4-a6.cnf`.
- `00c1b081d162092be198a70648a6d30b701ae4351fc124c9d51fc13d65ad8c36` for `cert-59-c4-a6.cnf`.
