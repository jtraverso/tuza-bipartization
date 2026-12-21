# Triangle packing and an explicit bipartization bound
# Empaquetamiento de triángulos y una cota explícita de bipartización

**Juan Pablo Traverso Gianini · Preprint 1.0 · 20 de diciembre de 2026**

[ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096) · [DOI 10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [v1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0)

## Results / Resultados

| Version / Versión | Sufficient order / Orden suficiente | Evidence / Evidencia |
|---|---:|---|
| [Preprint 1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0) | $n\ge1\,153$ | [Manuscript](01_manuscript/tuza-en.pdf) · [Manuscrito](01_manuscript/tuza-es.pdf) · [DOI](https://doi.org/10.5281/zenodo.25457087) |
| [Ongoing research / Investigación en curso](ongoing-research/README.md) | **$n\ge96$** | [Proof / Demostración](ongoing-research/DESCENSO96.md) · [Exact checks / Verificación](ongoing-research/verification.txt) · [Certo](ongoing-research/certo96.cert.json) |

**21 December 2026.** For arbitrary simple graphs, the same density condition now suffices from order 96. The split-graph application follows by Lemma 4. The new result is supported by written proofs and exact computations. The DOI refers to the original edition. At [order 95](ongoing-research/COINCIDENCIAS95.md) only $e-r=2\,233,2\,234$ remain open. At [order 16](ongoing-research/OCHO16.md) the cases [$r\le7$](ongoing-research/CINCO16.md), $r=8,9$, and $r=10$ with at least 74 edges are covered.

**21 de diciembre de 2026.** La investigación posterior reduce de 1 153 a 96 el orden suficiente para la desigualdad de bipartización en grafos simples. La aplicación a grafos split es un corolario. El [avance en 95](ongoing-research/COINCIDENCIAS95.md) y las pruebas para [hasta siete triángulos](ongoing-research/CINCO16.md) y [los casos de ocho a diez en orden 16](ongoing-research/OCHO16.md) se documentan por separado. La formalización en Palomar abarca el resultado asintótico.

## Preprint 1.0

Let $J$ be a simple graph of order $n\ge 1\,153$ with $e$ edges and a maximum packing of $r$ edge-disjoint triangles. If $2e\ge\binom n2+2r+1$, deleting at most $2r$ edges makes $J$ bipartite. This yields Tuza's inequality for split graphs with a specified clique of order at least $1\,153$.

Para un grafo simple de orden $n\ge1\,153$, con $e=e(J)$ y $r=\nu_3(J)$, la condición $2e\ge\binom n2+2r+1$ implica que se puede hacer bipartito eliminando a lo sumo $2r$ aristas. El manuscrito incluye la demostración asintótica y deduce la desigualdad de Tuza para grafos split con una clique especificada de al menos 1.153 vértices.

| Document / Documento | English | Español |
| --- | --- | --- |
| Manuscript / Manuscrito | [PDF](01_manuscript/tuza-en.pdf) · [Markdown](01_manuscript/tuza-en.md) · [LaTeX](01_manuscript/tuza-en.tex) | [PDF](01_manuscript/tuza-es.pdf) · [Markdown](01_manuscript/tuza-es.md) · [LaTeX](01_manuscript/tuza-es.tex) |
| Formalization companion / Complemento de formalización | [PDF](05_formalization/companion-en.pdf) · [Markdown](05_formalization/companion-en.md) · [LaTeX](05_formalization/companion-en.tex) | [PDF](05_formalization/companion-es.pdf) · [Markdown](05_formalization/companion-es.md) · [LaTeX](05_formalization/companion-es.tex) |
| Proof ledger / Registro de la demostración | [PDF](06_proof_ledger/ledger-en.pdf) · [Markdown](06_proof_ledger/ledger-en.md) · [LaTeX](06_proof_ledger/ledger-en.tex) | [PDF](06_proof_ledger/ledger-es.pdf) · [Markdown](06_proof_ledger/ledger-es.md) · [LaTeX](06_proof_ledger/ledger-es.tex) |

- [Auditoría interna](AUDITORIA.md)
- [Secuencia de demostración y certificados](PROOF-LEDGER.md)
- [Manifiesto de la edición](freeze/MANIFEST.json) y [SHA-256](freeze/SHA256SUMS.txt)
- [Paquete compacto de la prueba](proof-archive/Tuza_split_1153_certificado.zip), [Certo](proof-archive/Certo-1153.zip) e [insumos históricos](proof-archive/INPUTS.md)
- [Metadatos del preprint](deposit-metadata.json)
- [Certificados fijados en Git](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive) · [Cita bibliográfica](CITATION.cff)

[ZIP de la edición 1.0](https://github.com/jtraverso/tuza-bipartization/archive/refs/tags/v1.0.zip)

## Alcance de la prueba

El registro de Palomar cubre el resultado asintótico y la cota de referencia de altura 58. El Teorema 2 sobre grafos simples de orden al menos 1.153 se apoya en la demostración escrita y los certificados racionales. El Corolario 3 aplica el Lema 4 a los grafos split. La formalización completa del umbral explícito sigue abierta.

La Sección 2 explica el uso posterior del Lema 4 en la prueba de Hicks para grafos split de todo orden. Los dos argumentos utilizan las desigualdades de empaquetamiento y cobertura para un mismo residuo.

## Revisiones históricas

| Resultado | Referencia fijada |
| --- | --- |
| Asintótico y referencia de torre | [Borrador v0.4](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/5750fc5303e03bace6719508802949acb113e406/manuscript/tuza-split-draft.md) · [Fuentes Lean](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/5750fc5303e03bace6719508802949acb113e406/tuza) · [Palomar](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) |
| Descenso hasta 1.656 | [Borrador de la cota explícita](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/manuscript/explicit-bound/README.md) |
| Certificados de 1.153 | [Archivo cuantitativo](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) |
| Uso posterior del levantamiento del corte | [Hicks, §§1–2](https://hexagonmath.org/pdf/2612.03200v1) |

## Compilación

En cada carpeta numerada, ejecutar Tectonic sobre los dos documentos correspondientes. Las copias del manuscrito y del complemento en la raíz conservan los enlaces originales.

    tectonic tuza-en.tex
    tectonic tuza-es.tex
    tectonic companion-en.tex
    tectonic companion-es.tex
    tectonic ledger-en.tex
    tectonic ledger-es.tex

Desde la raíz, `python -B render_markdown.py` coteja los seis Markdown con las fuentes LaTeX. Para regenerarlos, usar `python -B render_markdown.py --write`.

## Verificación

Con Python 3.10 o posterior y PyMuPDF, ejecutar `python -B verify.py` para cotejar el contenido de la edición. El manifiesto original incluye el README de la edición. Para verificar esa copia, usar la [etiqueta v1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0) y ejecutar `sha256sum -c freeze/SHA256SUMS.txt` desde la raíz del repositorio. La [auditoría](AUDITORIA.md) detalla las ejecuciones independientes sobre los dos ZIP y sus límites.

Preprint 1.0 includes the recorded rational margins, Certo certificates, and the 1,240 and 1,400 supplements. Rebuilding all inherited tables from raw inputs also requires `Tuza_split_1420_reproduccion.zip`, which is not distributed with this edition. See [historical inputs and checksums](proof-archive/INPUTS.md).
