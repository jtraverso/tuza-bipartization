# The induced four-vertex restriction at order 19

Let $J$ be a graph on 19 vertices. Write $e=e(J)$, $r=\nu_3(J)$, and $b=b(J)$. If $e-r\ge86$ and $b>2r$, then $J$ contains an induced four-vertex path, four-cycle, or claw.

## Components with none of the three induced subgraphs

First suppose $J$ has no induced $P_4$ or $C_4$. For adjacent vertices $u,v$, their closed neighborhoods are comparable under inclusion. Otherwise there are vertices $x\in N[u]\setminus N[v]$ and $y\in N[v]\setminus N[u]$. The vertices $x,u,v,y$ induce a path if $xy$ is absent and a four-cycle if $xy$ is present.

In a connected component, choose a vertex $u$ of maximum degree. For each neighbor $v$ of $u$, comparability gives $N[v]\subseteq N[u]$. There is no edge from $N[u]$ to its complement in the component, so $u$ is universal there.

Suppose further that the component has no induced claw. Let $W$ be its set of universal vertices. If the removal of $W$ leaves a nonempty connected graph, that graph has another universal vertex by the argument just given. It would have been universal in the original component as well. Thus the remainder is empty or disconnected. Its independence number is at most two, since three pairwise nonadjacent vertices with any center in $W$ would induce a claw. If nonempty, it therefore consists of exactly two cliques $A,B$. All edges between $W$ and $A\cup B$ are present, and no edge joins $A$ to $B$.

## Integer verification on the component sizes

Write $w=|W|$, $a=|A|$, $b'=|B|$, and $n=w+a+b'$. A clique corresponds to $a=b'=0$. The component has $\binom{n}{2}-ab'$ edges. If one side of a cut contains $i,j,k$ vertices in $W,A,B$, respectively, the number of crossing edges is
$$
(i+j+k)(n-i-j-k)-j(b'-k)-k(a-j).
$$
Taking the maximum over $0\le i\le w$, $0\le j\le a$, $0\le k\le b'$ gives its bipartization number exactly by subtracting this maximum from its edge count.

For each clique order $m$ let $p_m$ be the largest size of a triangle residue class obtained by labeling vertices with $0,\ldots,m-1$ and assigning a triple its sum modulo $m$. Two triples of a given residue cannot share an edge. At $m=12$ use a packing of 20 triangles instead. To construct it, take all translates of $\{0,1,4\}$ and $\{0,2,7\}$ modulo 13, then discard every triangle through vertex 12. The two base triples use all six unsigned differences. Their translates cover each unordered pair exactly once. Each vertex is in six triples, so 20 remain.

There are two lower bounds on the component's triangle packing number. One partitions $W$ and uses a separate packing on each side, giving $\max_{0\le t\le w}(p_{a+t}+p_{b'+w-t})$. The other permutes the vertices of a packing in $K_n$ uniformly and retains the triangles present in the component. For $n\ge3$ its expectation is
$$
p_n\frac{\binom{w+a}{3}+\binom{w+b'}{3}-\binom w3}{\binom n3}.
$$
Round this second bound up and take the greater of the two.

For each component size at most 19 the verifier lists the triples consisting of the exact edge count, the exact bipartization number, and the proved packing lower bound. The three entries add across components. A scalar recurrence over the total number of vertices gives every possible triple $(e,b,p)$ for graphs in this class on 19 vertices, with $p\le r$. It excludes all triples with $e-p\ge86$ and $b>2p$. Every putative counterexample would have both inequalities, which proves the restriction.

The search uses component sizes and integer arithmetic. It does not distinguish labels of graphs.

The [verifier](check-four-block-free.py) produced 525 component signatures and 2,631 signatures at order 19. None survived both inequalities.

    python3 check-four-block-free.py
