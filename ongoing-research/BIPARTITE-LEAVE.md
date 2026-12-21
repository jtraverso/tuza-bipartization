# Dense bipartite leaves and randomized placement

Write $e=e(J)$, $r=\nu_3(J)$, and $b=b(J)$ for a finite simple graph. Fix a maximum triangle packing $\mathcal P$. Its leave $H$ consists of the edges outside the packing. A witness for a side of a packed triangle is a common neighbor in $H$ of its two ends. Two different sides of that triangle cannot have distinct witnesses, since the two resulting triangles could replace it.

## A cut extension with a prescribed core

Let $X$ be a set of vertices and fix a bipartition of $J-X$. Write $c_0$ for the number of internal edges of $H-X$, $s_0$ for the number of monochromatic packed triangles avoiding $X$, and $a$ for the number of leave edges meeting $X$. For $i=0,1,2,3$ let $p_i$ count packed triangles with exactly $i$ vertices in $X$. Then
$$
 b\le r+c_0+2s_0+
 \left\lfloor\frac a2+p_1+\frac{p_2+p_3}{2}\right\rfloor .
 \tag{1}
$$
Assign the vertices of $X$ independent uniform sides. Each leave edge meeting $X$ is internal with probability one half. The expected internal cost of a packed triangle is one plus twice its probability of being monochromatic. This probability is at most one half when exactly one vertex lies in $X$, and is one quarter when at least two lie in $X$. The expectation and integrality give (1). In particular, if $c_0=s_0=0$ and $a\le2p_0+p_2+p_3+1$, the desired bound $b\le2r$ follows.

## A theorem for all orders at least seventeen

Suppose $n\ge17$, $e-r>\binom n2/2$, and some maximum packing has a bipartite leave with
$$
 h=e-3r>\left\lfloor(n-2)^2/4\right\rfloor .
$$
Then $b\le2r$.

Put $L=\lfloor(n-2)^2/4\rfloor$ and $M=\lfloor(n-1)^2/4\rfloor$. Take a bipartition of the leave. If it does not give $b\le2r$, there are $s$ monochromatic packed triangles with $2s\ge r+1$. The known [dense-leave bound for small packing numbers](VENTANA20.md) and [the four-triangle argument](CUATRO.md) suffice for $r\le4$: indeed the density assumption implies $h\ge M-3$ for $r\le4$. In the rest of the proof $s\ge3$.

### A witness of all three sides

Suppose one monochromatic triangle $T$ has an opposite vertex $w$ adjacent in $H$ to all three of its vertices. Each other opposite vertex sees at most one of them by exchange. If the part sizes are $a,b$ with $T$ on the first side, then $h\le(a-2)b+2\le L+2$. Since $h\ge L+1$, at most one cross edge away from the three rows of $T$ is missing. Also $a\ge7$ and $b\ge5$. In fact $(a-2)b\ge L-1$ forces both part sizes of the $(n-2)$-vertex rectangle to be at least five, because $4(n-6)<L-1$ for $n\ge17$.

Any other monochromatic triangle on the first side contains at least two vertices outside $T$. Their side has at least two witnesses since at most one pair away from $T$ is missing. The third vertex either lies outside $T$ and has a witness with either of those two vertices, or lies in $T$ and sees $w$. At least one of the two vertices outside $T$ also sees $w$. Both cases contradict exchange. A triangle on the opposite side has at least two witnesses seeing all three of its vertices among the rows outside $T$, again impossible. Thus this case cannot have $s\ge3$.

### Triangles on both sides

With no opposite vertex seeing a full monochromatic triangle, every opposite vertex misses at least one of its vertices. If there are monochromatic triangles $T_1,T_2$ on opposite sides, count at least $n-6$ missing pairs outside their three-by-three rectangle. Inside the rectangle at least four pairs are missing. Indeed, if only three are missing, each row and column misses one, giving different witnessed pairs for each of the triangles. This is impossible by exchange. Consequently $h\le ab-n+2\le L+1$.

Equality holds throughout. The rectangle has exactly five edges and every row and column has at most two. On each side the degrees are $2,2,1$, and the two vertices of degree two see the same pair. The rectangle is a complete two-by-two block plus a single edge $xy$. Both vertices of degree two in either part of the rectangle witness the same side of the opposite triangle. Every vertex outside the rectangle has exactly two contacts in the opposite triangle, which must be that same witnessed pair. All pairs between the remaining rows and columns are present. Thus $H$ is the disjoint union of the edge $xy$ and a complete bipartite graph. Every triangle of the packing avoiding $x,y$ is bichromatic in this core cut by exchange. Apply (1) with $X=\{x,y\}$ and $a=1$.

### Triangles on just one side

Two disjoint monochromatic triangles force at least two missing pairs per opposite vertex. This would give $h\le L$. Hence the monochromatic triangles meet pairwise, in exactly one vertex because they are edge-disjoint. For a pair of triangles there is an opposite vertex missing at most one of their five vertices, since otherwise we again have $h\le L$. It must miss precisely their common vertex and see each of the other four. This identifies the common vertex uniquely in either triangle. Indeed, meeting a second triangle at a different vertex would produce a different witnessed side, whose witness cannot be the same without seeing all three vertices. Thus all monochromatic triangles use one vertex $x$.

With $d=d_H(x)$, each neighbor of $x$ misses the $2s$ other vertices of these triangles. This gives $h\le(a-1)b-(2s-1)d\le M-(2s-1)d$. Since $M\le \lfloor n(n-1)/4\rfloor$, density gives $M-h\le2r-1$, while $2s-1\ge r$. Hence $d\le1$. The core cut after deleting $x$ has $c_0=s_0=0$. Now (1) proves the result.

At order 17 the theorem covers every bipartite leave with at least 57 edges. In particular it settles $r=6$ whenever a maximum packing has a bipartite leave, and $r=7$ in that case when $e\ge78$. The [bound for dense leaves](FIVE17.md) includes nonbipartite leaves at 59 edges. The condition in the theorem concerns the leave of a maximum packing.
