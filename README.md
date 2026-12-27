# Triangle packing and an explicit bipartization bound

**Juan Pablo Traverso Gianini · Preprint 1.0 · December 20, 2026**

[ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096) · [DOI 10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [v1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0)

For a simple graph $J$ on $n$ vertices, let $e$ be its number of edges and $r$ the largest number of edge-disjoint triangles. How many edges must we delete to make $J$ bipartite? Under the density condition $2(e-r)>\binom n2$, the answer is at most $2r$ in the ranges below.

| Version | Sufficient order | Evidence |
|---|---:|---|
| [Preprint 1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0) | $n\ge1\,153$ | [Manuscript](01_manuscript/tuza-en.pdf) · [DOI](https://doi.org/10.5281/zenodo.25457087) |
| [Ongoing research](ongoing-research/README.md) | **$n\ge50$** | [Proof](https://github.com/jtraverso/tuza-bipartization/blob/583ae19955e495bcec0e1abb1b21f58a6343f832/ongoing-research/linked-stages/LINKED-STAGES.md) · [Exact checks](https://github.com/jtraverso/tuza-bipartization/blob/583ae19955e495bcec0e1abb1b21f58a6343f832/ongoing-research/linked-stages/verify_linked.py) · [Certo for the movement bound](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/certo_movement_range.cert.json) |

Theorem 2 concerns arbitrary simple graphs. Lemma 4 lifts a cut of the residual graph to a triangle cover of a split graph, giving Corollary 3. Section 2 discusses Hicks's subsequent use of this reduction for split graphs of all orders. The [Palomar record](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) covers the asymptotic result and the tower bound of height 58. The explicit bounds rely on written arguments and exact checks. A full Lean proof remains open.

The [three-root argument](ongoing-research/THREE-ROOTS.md) and its [five-vertex extension](ongoing-research/WINDOW88.md) lower the sufficient order from 94 to 88. [Paired moves](ongoing-research/PAIRING.md) and a [monotone reduction](ongoing-research/WINDOW86.md) give the bound from 86. The [integer witness bounds and final comparisons](ongoing-research/WINDOW85.md) extend it to 85. The [same projection](ongoing-research/WINDOW84.md) then establishes the bound from 84. The [next exact descent](ongoing-research/WINDOW83.md) covers order 83. The [replay at 82](ongoing-research/WINDOW82.md) completes a further descent. At the other end, the [new reservation argument](ongoing-research/RESERVES16.md) and [exhaustive check](ongoing-research/reserve13-record.txt) complete order 16. The [research notes](ongoing-research/README.md) record these small-order results. The [dense-leave proof](ongoing-research/FIVE17.md) and [block induction](ongoing-research/BLOCK17.md) cover additional cases at 17. The [55-edge bipartite-leave argument](ongoing-research/LEAVE55.md) covers the low packing numbers in this case. The [two-triangle exchange](ongoing-research/DEGREEONE17.md) adds cases with nonbipartite leaves at 17. [A block estimate and an exact verifier](ongoing-research/BLOCK-PRUNING.md) cover a low-packing portion of the intermediate orders. The exact checks at [81](ongoing-research/WINDOW81.md) and [80](ongoing-research/WINDOW80.md) give two further descents. The [exact checks at 79](ongoing-research/WINDOW79.md) and [78](ongoing-research/WINDOW78.md) complete the next descents. The [order-77 proof](ongoing-research/order77/README.md) uses stage-specific color bounds and closes the final three opening histories. The [order-76 proof](ongoing-research/WINDOW76.md) closes the remaining density slice with exact cut comparisons. The [order-75 proof](ongoing-research/WINDOW75.md) covers the two lowest slices using simultaneous exchanges and exact five-vertex comparisons. The [order-74 proof](ongoing-research/WINDOW74.md) completes the next descent through five-vertex exchanges and a clique packing bound. [Complement matchings and simultaneous reservations](ongoing-research/COMPLEMENT-BLOCKS.md) settle the upper packing ranges at orders 17 through 20, including $r\ge18$ at order 17.

The [finite-range research branch](https://github.com/jtraverso/tuza-bipartization/blob/583ae19955e495bcec0e1abb1b21f58a6343f832/ongoing-research/README.md) reports a sufficient threshold of **50** and gives a [computer-assisted proof for order 17](https://github.com/jtraverso/tuza-bipartization/blob/668df37de47b2bfd433785c1ea7880290e867ebb/ongoing-research/orden17/ORDEN17.md). The [simultaneous reservation argument](ongoing-research/SIMULTANEOUS.md) gives a second route for seven profiles at 17 and covers $r\ge22$ at 18, $r\ge27$ at 19, and $r\ge33$ at 20. The [partial transfer to 59](ongoing-research/RESERVE-CHAIN.md) excludes 2,319 of 4,878 profiles and gives a separate witness bound for orders 56 through 59. [The twelfth triangle](ongoing-research/TWELVE.md) covers $r\le12$ for all $n\ge18$, with extensions to $r\le13$ at 24 and $r\le14$ at 25. [The thirteenth triangle](ongoing-research/THIRTEEN.md) extends the bound to $e-3r\ge\lfloor n(n-1)/4\rfloor-25$ for all $n\ge21$, covering every $r\le13$ in this range. At 18 the [compatibility bound](ongoing-research/RESERVE18.md) covers $e-3r\ge51$, including all $r\le13$, and the [matching transfer](ongoing-research/ORDER18-FOURTEEN.md) closes both remaining pairs for $r=14$. The [reusable packing argument](ongoing-research/ORDER18-FIFTEEN.md) closes $e=92$ through $95$ at $r=15$. The [minimum-degree argument](ongoing-research/ORDER18-SIXTEEN.md) extends the order-18 result to $r\le16$. The [additional transfer](ongoing-research/ORDER18-REMAINING.md), [two-free-vertex argument](ongoing-research/FREE-PAIR.md), [parity and separator proofs](ongoing-research/CUT-SEPARATOR.md), and [large-separator constructions](ongoing-research/LARGE-RESERVES.md) lead to the [closure at 21 triangles](ongoing-research/ORDER18-TWENTY-ONE.md). The [remaining 22 pairs](ongoing-research/order18-twenty-one.txt) contain **64 minimum-degree profiles**, all with $17\le r\le20$. The final two profiles at 21 have written proofs without graph enumeration. The [cycle reserve](ongoing-research/CYCLE-RESERVE.md) also gives sufficient conditions at other orders. The [fourteen-triangle bound](ongoing-research/FOURTEEN.md) gives $b\le2r$ for $n\ge21$ and $e-3r\ge\lfloor n(n-1)/4\rfloor-27$ under the density hypothesis. This includes every $r\le14$ in that range. The [fifteen-triangle bound](ongoing-research/FIFTEEN.md) extends the leave condition to $e-3r\ge\lfloor n(n-1)/4\rfloor-29$ for $n\ge23$, covering every $r\le15$ there. The [sixteen-triangle bound](ongoing-research/SIXTEEN.md) extends this to $e-3r\ge\lfloor n(n-1)/4\rfloor-31$ for $n\ge25$, including all $r\le16$. The [seventeen-triangle bound](ongoing-research/SEVENTEEN.md) gives $e-3r\ge\lfloor n(n-1)/4\rfloor-33$ as a sufficient condition under the density hypothesis from order 30, including every $r\le17$. The [pentagon argument](ongoing-research/PENTAGON-DEFICIT.md) gives stronger leave bounds from order 39, including all $r\le25$ at order 56. The general implication remains open here for **orders 18 through 49**. See [the comparison with Hicks](ongoing-research/HICKS.md) for the scope of the transfer. The DOI and the version tag identify the original preprint.

## Preprint 1.0

| Document | English | Spanish |
| --- | --- | --- |
| Manuscript | [PDF](01_manuscript/tuza-en.pdf) · [Markdown](01_manuscript/tuza-en.md) · [LaTeX](01_manuscript/tuza-en.tex) | [PDF](01_manuscript/tuza-es.pdf) · [Markdown](01_manuscript/tuza-es.md) · [LaTeX](01_manuscript/tuza-es.tex) |
| Formalization companion | [PDF](05_formalization/companion-en.pdf) · [Markdown](05_formalization/companion-en.md) · [LaTeX](05_formalization/companion-en.tex) | [PDF](05_formalization/companion-es.pdf) · [Markdown](05_formalization/companion-es.md) · [LaTeX](05_formalization/companion-es.tex) |
| Proof ledger | [PDF](06_proof_ledger/ledger-en.pdf) · [Markdown](06_proof_ledger/ledger-en.md) · [LaTeX](06_proof_ledger/ledger-en.tex) | [PDF](06_proof_ledger/ledger-es.pdf) · [Markdown](06_proof_ledger/ledger-es.md) · [LaTeX](06_proof_ledger/ledger-es.tex) |

- [Internal audit](AUDITORIA.md) and [proof ledger](PROOF-LEDGER.md)
- [Release manifest](freeze/MANIFEST.json) and [checksums](freeze/SHA256SUMS.txt)
- [Compact proof archive](proof-archive/Tuza_split_1153_certificado.zip), [Certo certificates](proof-archive/Certo-1153.zip), [historical inputs](proof-archive/INPUTS.md), and [replay instructions](proof-archive/REPRODUCCION.md)
- [Metadata](deposit-metadata.json), [pinned certificates](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive), [citation](CITATION.cff), and [release archive](https://github.com/jtraverso/tuza-bipartization/archive/refs/tags/v1.0.zip)

## Historical references

| Result | Fixed revision |
|---|---|
| Asymptotic proof and tower bound | [Draft v0.4](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/5750fc5303e03bace6719508802949acb113e406/manuscript/tuza-split-draft.md) · [Lean sources](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/5750fc5303e03bace6719508802949acb113e406/tuza) · [Palomar](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) |
| Threshold of 1,656 | [Explicit bound draft](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/manuscript/explicit-bound/README.md) |
| Certificates for 1,153 | [Quantitative archive](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) |
| Subsequent use of cut lifting | [Hicks, §§1–2](https://hexagonmath.org/pdf/2612.03200v1) |

## Build and verification

In each numbered directory, run Tectonic on the corresponding pair of source files. The copies of the manuscript and companion at the repository root preserve the original links.

    tectonic tuza-en.tex
    tectonic tuza-es.tex
    tectonic companion-en.tex
    tectonic companion-es.tex
    tectonic ledger-en.tex
    tectonic ledger-es.tex

From the repository root, run `python -B render_markdown.py` to compare the six Markdown documents with their LaTeX sources. Use `--write` to regenerate them. Run `python -B verify.py` with Python 3.10 or later and PyMuPDF to check the edition. For the original manifest, check out [v1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0) and run `sha256sum -c freeze/SHA256SUMS.txt` there. The documentation on the main branch has since changed.

Preprint 1.0 includes the recorded rational margins, Certo certificates, and the 1,240 and 1,400 supplements. Rebuilding all inherited tables from raw inputs also requires `Tuza_split_1420_reproduccion.zip`, which is not distributed with this edition. See [historical inputs and checksums](proof-archive/INPUTS.md).
