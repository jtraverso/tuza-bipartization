# Proof ledger for Preprint 1.0

[English ledger](06_proof_ledger/ledger-en.md) · [Spanish edition](06_proof_ledger/ledger-es.md)

| Step | Argument |
|---|---|
| 1. Lift a cut | Delete the bases of a maximum host packing and apply Kőnig's theorem in each remaining crossing neighborhood. A larger matching there would improve the host packing by replacement. |
| 2. Low packing density | Find two independent sets in the leave with three common neighbors per pair. Exchanges involving at most two triangles rule out certain edges between marks. Place the exceptional vertices to complete the cut. |
| 3. High packing density | Round fractional prices, mark edges lying in no surviving triangle, and restore four-vertex blocks while controlling the cut. The Haxell–Rödl approximation applies for sufficiently large orders. |
| 4. Explicit bound | Quantitative rounding, conflicts among marks, sample capacities, and pair designs give successive certified intervals down to 1,167. |
| 5. Largest counterexample | Adding a vertex with an independent neighborhood gives $e-r\le\lfloor n(n+1)/4\rfloor-\alpha(J)$. Induced paths, the remaining cliques, and the recorded constraints give the upper endpoint $112987/1165^2$. |
| 6. Orders 1,153–1,166 | The low-density argument reaches $33/1000$. Above it, combine integral and fractional packing, cuts, and squares. Two exact verifiers agreed on the 140 positive margins at polygon vertices. |
| 7. Corollary | Apply Step 1 to the specified clique. Palomar records the asymptotic theorem and reference bound. The explicit threshold rests on rational certificates and a written proof. Full Lean verification remains open. |

[Companion](companion-en.pdf) · [Audit](AUDITORIA.md) · [Pinned quantitative archive](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153)
