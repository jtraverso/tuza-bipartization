# Internal audit of Preprint 1.0

**December 20, 2026. All listed checks passed.** The [manifest](freeze/MANIFEST.json) identifies the audited release. Use the [checksums](freeze/SHA256SUMS.txt) at the version tag to verify it. The [report](freeze/checks.txt) records the output of `python -B verify.py`.

| Check | Evidence |
|---|---|
| Layout | Two 12-page manuscripts, two 2-page companions, and two 2-page proof ledgers. All six title pages carry Preprint 1.0 and DOI 10.5281/zenodo.25457087. Fonts are embedded. No missing characters, unresolved references, or overfull boxes were found. |
| Deliverables | All 18 files in directories 01, 05, and 06 are linked. The audit compared Markdown against LaTeX, checked the root copies against their originals, and tested local links. |
| Page 11 | Table 2 uses thin spaces in both languages. The file name TEOREMA-1153.md stays on one line in Section 9. |
| Structure | Statements 1, 1a, 2, and 3 appear on the first page. Numbering continues through Proposition 9 and equations (1)–(14). There are two figures, two numbered tables, and ten references. Section 6 locates the proof of Theorem 2. |
| Historical sources | [Five unauthenticated requests](freeze/public-sources.txt) checked the revisions in references [7]–[9]. The comparator identifies all four statements in the companions. |
| Inputs | Eight files matched the [archive manifest](proof-archive/SHA256SUMS.txt). |
| Rational records | [45 checksums and 945,796 pairs](freeze/replay-records.txt) across orders 1,153–1,166. |
| Upper endpoint | [5,493 checks and 156 exclusions](freeze/replay-ceiling.txt). The [14 values](freeze/ceiling.json) match the [archive](freeze/ceiling-archived.csv). The maximum is $112987/1165^2$. |
| Signs | [Certo 0.40.0](freeze/replay-certo.txt) verified 14 certificates for the 140 recorded margins, each greater than $1/20000000$. |
| Table 2 | [The verifier](verify.py) compares intervals, restrictions, vertex counts, and rounding with the exact fractions in both languages. |
| Builds | [Manuscript EN](freeze/tuza-en-build.log) and [ES](freeze/tuza-es-build.log), [ledger EN](freeze/ledger-en-build.log) and [ES](freeze/ledger-es-build.log), [companion EN](freeze/companion-en-build.log) and [ES](freeze/companion-es-build.log). Tectonic issued a local Fontconfig warning. All six PDFs passed the font check. |

## Replay

Extract the [proof archive](proof-archive/Tuza_split_1153_certificado.zip) and [Certo archive](proof-archive/Certo-1153.zip) into an empty directory. With Certo 0.40.0 available, run the following commands there in order. The last writes the endpoint results into the extracted copy.

    python -I -B resultado1153/verificar_registros.py
    python -B certo/replay.py --verify-only
    python -B -c "import runpy,sys;sys.path[:0]=['resultado1153/fuentes-minimas','descenso1153'];runpy.run_path('descenso1153/verificar_techo.py')"

## Scope

The original two verifiers each ran 38,453,520 comparisons. The release audit checks records and margins and recomputes the upper endpoint. [Rebuilding the tables](proof-archive/REPRODUCCION.md) requires the external input Tuza_split_1420_reproduccion.zip, identified by [checksum](proof-archive/INPUTS.md). The audit did not rebuild the historical Lean project. Palomar covers the asymptotic theorem and its reference bound. The DOI check concerned the reserved identifier and PDF link targets.
