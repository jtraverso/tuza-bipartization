# Two adjacent leave sizes at order 19

Let $r$ be the maximum number of edge-disjoint triangles in a simple graph $J$, let $b(J)$ count internal edges in a best bipartition and put $h=e(J)-3r$. We use $n=19$ throughout.

**Result.** For $r\ge13$ and $h\in\{60,61\}$ we have $b(J)\le 2r$. In particular this excludes both $(r,e)=(13,99),(13,100)$. The proof is computer-assisted. The [general simultaneous opening theorem](OPENING-TOGETHER.md) needs no enumeration. Its stronger supply of openings is used for separate families only, since we need the witness rule on untouched triangles here.

## 1. What is checked

Choose a maximum packing minimizing the sum of squares of degrees in its leave $H$. For a packed triangle $xyz$ with a witness $w$ of $xy$ in $H$, swapping in $xyw$ increases that sum by $4(d_H(z)-d_H(w)+2)$, so $d_H(w)\le d_H(z)+2$.

Use [the strong openings](FIVE-REMAINDER.md), up to $r-5$ triangles, giving $F$ of size $f=h+2p$ after $p$ openings. The dense case $f\ge76$ is already excluded, as is reaching the cap since $60+2(13-5)=76$. Thus every untouched triangle has at most two witnesses per side in $H$. Write $c=b(F)$ and let $u$ count the untouched triangles monochromatic in a minimizing cut. Then
$$
 2r+1\le b(J)\le c+p+(r-p)+2u=c+r+2u
$$
in a counterexample. [The earlier comparison](THIRTEEN.md#3-the-low-cost-cases) excludes $c\le5$.

For $c\ge8$, the [five-vertex remainder proof](FIVE-REMAINDER.md) excludes $62\le f\le75$. Hence $p=0$. The [paired-base argument](PAIRED-BASES.md) even excludes a side with two witnesses. For the calculation one can retain the weaker cap of two. The maximum degree-sum edge has endpoint degree sum at least fourteen by the same remainder proof. Its two neighborhoods are independent and disjoint, with at most five vertices left over. Zero is impossible since $c>0$. The five comparisons for each size are recorded in [60](high19-60.txt) and [61](high19-61.txt). The program uses 13 as the minimum packing size. A cut of cost $c'$ in $H$ with at most $u'$ available monochromatic triples already works if $c'+2u'\le13\le r$. Thus these tests transfer to larger $r$ in the same layers.

For $c=6,7$, we must have $u\ge4$, while $H$ has at least $h-c\ge53$ crossing edges. Mark four monochromatic untouched triangles. We use the [25 incidence patterns](four.txt) and the necessary conditions of [the low-cost verification](PAIRED-BASES.md). Each survivor would require another nine edge-disjoint triangles obeying the original witness and degree conditions. The [complete output](low19.txt) excludes all patterns. Its first 16 lines use [the original program](light19.cpp). The final ten use [the accelerated program](mixed19.cpp), with two lines for index 24.

## 2. Bounds for the accelerated verification

Write the crossing matrix with $a$ rows and $b=19-a$ columns. The selected triples on the two sides have counts $n_A,n_B$ and their unions use $v_A,v_B$ vertices, placed first. In a column, each selected row triple can meet the column once for free. Count each further entry of that triple in the column as excess. For each triple the total excess is at most two, since two distinct witnessed sides require a single common witness and otherwise a side has at most two witnesses. The transpose obeys the same bound.

For each column prefix of length $i<v_A$, compute the maximum number of entries that can be filled with ones among its remaining selected rows without increasing any excess. This is the table `available`. To bound the true total number of future ones on selected rows, add these maxima and the unspent excess budget $2n_A$ minus excesses already charged. Indeed removing one future entry at a time from a triple over its allowed prefix count always costs at most one deletion per unit of new excess. On future unselected rows we can separately force at least
$$
 \max(0,(a-\max(i,v_A))(v_B-n_B)-2n_B)
$$
zeros. After removing excesses a row meets the union of selected column triples at most $n_B$ times. These two zero bounds apply to disjoint sets of cells. The latter can also be added to the older weighted deficit bound, which uses only selected rows. In pattern 19 the three pairwise intersections can be ordered by row size by permuting the three triples.

**Pattern 24.** On each side two triples meet at a center. By transposition take $a\le b$. The five selected rows contribute at most $2b+4$ ones minus the center row size, since its entries count twice. The unselected rows on the first five columns give at most $2(a-5)+4$. Thus
$$
 53\le X\le 2b+4+2(a-5)+4+(a-5)(b-5).
$$
The right side is $36+(a-5)(b-5)$, at most 50 for $a\le7$, and 54 and 56 for $a=8,9$ respectively. Both center sizes are at most three by symmetry. Order the two pairs of peripheral rows by the larger row size in the pair. Order the two peripheral column pairs lexicographically by their sequences of two-bit row entries. The internal ordering within each equal-mask pair remains available.

Once all selected rows are written, each remaining row can have $b-3$ ones plus any excesses it spends. A column triple already hit in all three positions has spent two units. For $l$ remaining rows with $s$ units already spent, at least $\max(0,3l-4+s)$ zeros must occur in the first five columns. Zeros elsewhere are charged separately. The two lines for pattern 24 are in order $a=8,9$.

The [full original check](low19-original.txt) also passes independently of the extra pruning. The two programs share the mathematical tests. At pattern 24 the original program, without the special symmetry and capacity tests and with both orientations, gave 54,904,621 crossing matrices, of which 53,754,969 had enough internal positions. After the preliminary degree bounds 19,338,816 remained. None had a completion passing the vertex cut test. These counters are for the larger search and do not enter the proof.

## 3. Reproduction

From this folder with a C++20 compiler supporting the GCC or Clang bit-count builtins, run the following in a POSIX shell. The high-cost runs can take hours.

~~~sh
set -e
for name in light19 mixed19 pairs1920; do
    clang++ -std=c++20 -O3 -mpopcnt "$name.cpp" -o "$name"
done
for i in $(seq 0 15); do ./light19 "$i" < four.txt; done > low.replay
./mixed19 < four.txt >> low.replay
diff -u low19.txt low.replay
./light19 < four.txt > original.replay
diff -u low19-original.txt original.replay
for h in 60 61; do
    ./pairs1920 19 "$h" 13 > "high-$h.replay"
    diff -u "high19-$h.txt" "high-$h.replay"
done
python -B remaining_window.py
~~~

These are finite C++ searches with integer counters and a written reduction. They have not been checked in Lean or by Certo.
