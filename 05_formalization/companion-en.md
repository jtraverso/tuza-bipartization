# Formalization and proof materials

**Juan Pablo Traverso Gianini**  
Independent researcher, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · December 20, 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](companion-en.pdf) · [LaTeX](companion-en.tex) · [Repository](../README.md)

[Triangle packing and an explicit bipartization bound](../01_manuscript/tuza-en.md)

## 1. Frozen formal sources

The [Palomar record](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) identifies the [Lean source revision](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/5750fc5303e03bace6719508802949acb113e406/tuza). Its `comparator.json` compares four declarations.

`TuzaSplitMilestone.eventual_split`  
`TuzaSplitMilestone.eventual_residual_cut`  
`TuzaSplitMilestone.split_at_reference_cutoff`  
`TuzaSplitMilestone.split_at_tower58`

The recorded allowed axioms are `propext`, `Quot.sound`, and `Classical.choice`. The comparison covers the asymptotic cut and split results and the reference threshold. The source also contains the corresponding `Challenge.lean`, `Solution.lean`, and dependency manifest. Full Lean verification of the explicit threshold $1\,153$ remains open.

## 2. Dependency chain for the explicit theorem

1. The written asymptotic proof is in Sections 2–5 of the manuscript. The low-packing argument exchanges triangles along common neighbors. At higher packing density, fractional prices and the Norin–Sun theorem give a cut, and Haxell–Rödl supplies the approximation uniformly for large orders.

2. The [pinned quantitative archive](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) identifies the historical proof and the inherited certificate for orders at least $1\,167$, including the handoffs from $1\,177$ and $1\,187$. Its inherited low-density proof covers $y\le33/1000$ in the final window. See `CHECKPOINT-1167.md`, `CHECKPOINT-1177.md`, and `resultado1153/TEOREMA-1153.md` in the compact proof package.

3. The maximal-order argument limits the edge count using an added vertex with independent neighborhood. The structural restrictions are derived in the historical explicit draft and the subsequent proof notes. The implementations in `descenso1153/structural_source.py` are exercised by `descenso1153/verificar_techo.py`. The archived ceiling log gives $5\,493$ checks, $156$ exclusions, and the maximum $112987/1165^2$. The exact domain and arithmetic bounds used for the coverage comparison are in `resultado1153/fuentes-minimas/dominio_exacto.py`.

4. The two exact verifiers originally compared all $274\,668$ nine-position types at each of the $140$ vertices. The archived record checker repeated the coverage and digest checks for $945\,796$ admissible pairs. Certo replay verified positivity of the archived rational minima. The audit logs accompany this edition.

5. The split corollary applies the cut theorem to the residual after a maximum host packing. Its clique order is the order parameter of the residual theorem.

## 3. Reproduction and historical inputs

The [frozen proof archive](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive) includes the compact proof package and the Certo archive, the two public supplements, and the current logs. For an independent check of the archived records, extract the compact package and execute `python -I -B resultado1153/verificar_registros.py`. For the recorded sign certificates, extract the Certo archive and execute `python -B certo/replay.py --verify-only` with Certo on the path.

A replay from scratch also needs the historical order-$1\,420$ archive.

`Tuza_split_1420_reproduccion.zip`  
`a9de5e4f13e05138d66413bf037cfeeb8b4714c20e5a018eaa1c27cd7e3fe04f`

The archive is identified by an expected SHA-256. Preprint 1.0 excludes this historical file. It contains inherited materials used to rebuild catalogs, columns, and the physical tables. The two public supplements cover the $1\,240$ and $1\,400$ stages, and the compact package documents the reconstruction sequence in `REPRODUCCION.md`. Checking archived records and rerunning both exact verifiers from raw inputs are distinct operations. The audit reports the checks on the archived records.

## 4. Publication metadata

The [Preprint 1.0 manifest](https://github.com/jtraverso/tuza-bipartization/tree/v1.0/freeze) lists the files and their SHA-256 checksums. The [Palomar record](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) identifies the comparison of the formal statements.
