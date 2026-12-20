# Proof ledger

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · December 20, 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](ledger-en.pdf) · [LaTeX](ledger-en.tex) · [Repository](../README.md)

[Triangle packing and an explicit bipartization bound](../01_manuscript/tuza-en.md)

## 1. Lifting the cut (Lemma 4)

Choose a maximum packing of $h$ host triangles. Delete their bases from the clique to obtain $J$, and let $r=\nu_3(J)$. The host triangles and a packing in $J$ give $\nu_3(G)\ge h+r$. After fixing a cut of $J$, a larger matching of crossing bases at any host would improve the host packing. By Kőnig's theorem at each host, at most $h$ spokes in all suffice. Thus $\tau_3(G)\le 2h+b(J)$. If the whole clique costs more than $2(h+r)$, integrality gives $2e(J)\ge\binom n2+2r+1$.

## 2. Low packing density (Lemma 5 and Proposition 6)

For $340r\le n^2$, remove the edges of a maximum triangle packing. In the triangle-free remainder, two independent sets supply common neighbors. An exchange that replaces at most two packed triangles rules out an edge between the two sets of marks at an exceptional vertex. Assign each such vertex to the side with fewer marks. Inequality (3) bounds the resulting cost by $2r$ under the order hypotheses of Proposition 6.

## 3. High packing density (Lemmas 7 and 8 and Proposition 9)

For $340r\ge n^2$, take the Haxell–Rödl approximation with error $n^2/(5\,900\,000\,000)$. Duality gives the required fractional cover. Price rounding, the Norin–Sun bound, and the savings from restoring four-cliques give $b(J)\le 2r$. Together with the preceding step this proves the asymptotic cut inequality. Lemma 4 gives the asymptotic split result.

## 4. Starting the descent (Section 6)

The inherited certificates cover all orders $n\ge1\,167$. A counterexample to Theorem 2 of maximum order must therefore have $1\,153\le n\le1\,166$. The earlier low-density argument covers $y=r/n^2\le33/1000$ in this window.

## 5. Restricting the last counterexample (Section 7)

Add a vertex adjacent precisely to a maximum independent set of $J$. It creates no triangles and cannot lower the cut cost. The enlarged graph must fail the edge hypothesis. Hence $e-r\le\lfloor n(n+1)/4\rfloor-\alpha(J)$. The structural checks exclude $156$ values of $r$ across the fourteen orders. The largest remaining upper bound on $y$ is $112987/1165^2$.

## 6. The last fourteen orders (Section 8)

For a counterexample the nonnegative combination in (12) has nonpositive expectation. For each sampled type the expression is affine in the two parameters. The original verifiers checked all $274\,668$ types at each of the $140$ polygon vertices. Strict positivity there implies positivity throughout the polygons, contradicting the expectation bound. The coverage check accounts for $945\,796$ admissible pairs. This proves Theorem 2.

## 7. Corollary 3 and verification scope

Apply Theorem 2 to the same $J$ used in Step 1. Both cover alternatives give $\tau_3(G)\le 2(h+r)\le 2\nu_3(G)$ for $|K|\ge1\,153$. The [Palomar comparison](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) covers the asymptotic result and the reference bounds. The [proof archive](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive) supports the explicit cutoff. The audit checks the archived margins and recomputes the ceiling. Rebuilding all physical tables requires the external order-$1\,420$ input. Full Lean verification of $1\,153$ remains open.
