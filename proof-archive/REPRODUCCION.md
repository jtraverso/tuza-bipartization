# Reproducing the descent from 1,167 to 1,153

The starting point was revision `586c9b97f254673b85db7de24123afa74988a5d6` of `jtraverso/tuza`. Two exact verifiers accepted the 14 certificates for orders 1,153–1,166. Each checked 38,453,520 combinations. The coverage check in `verificar_cierre.py` covered 140 vertices and 945,796 residual pairs. The resulting record is `resultado1153/CERTIFICADO-1153.json`.

## Inputs

Use a fresh extraction of the compact archive. Place all three [historical inputs](INPUTS.md) in `inputs/`. The compact tree for 1,167 is already included. Its original archive had SHA-256 `5dbbc9da4fbae5b0fb7149a09483e6c11fa2f2fb3cb3acc87ed7289619128038`. The directories `bootstrap/`, `pipeline/`, `descenso1167/`, `resultado1167/`, and `descenso1153/` share a root.

Use Python 3.11 or later with assertions enabled, NumPy, and a C++17 compiler. SciPy and HiGHS were used to search for coefficients. Acceptance uses exact fractions, including domain checks and scaling factors.

```bash
python3 -B bootstrap/reproducir_completo.py \
  --etapas fuentes autonomo columnas duplicados momentos semillas perfiles perfiles_medias mapas
```

This rebuilds the catalogs, both verifiers, columns, collision maps, moments, and profiles. It regenerates the intermediate high-density seeds in order, starting with those for 1,167.

## Coordinating the checks

```bash
python3 -B descenso1153/reproducir.py --plan
python3 -B descenso1153/reproducir.py --comprobar
python3 -B descenso1153/reproducir.py
```

The plan lists operations without writing tables. The check and full run require all fourteen candidates. Use `--etapas` to select stages in dependency order. The coordinator restores the source before patching each verifier. Logs go to `reproduccion-logs/`.

| Stage | Operation |
|---|---|
| base | Check inherited files and candidates. |
| techo | Repeat 5,493 rational checks and exclude 156 pairs. |
| tablas | Rebuild donor data and mixtures. |
| semillas | Regenerate seeds for 1,167 and then 1,153. |
| precios | Repeat the targeted runs and verify baseline curves. |
| curvas | Rebuild 13 baseline tables and the selected refinements. |
| cartas | Run 28 checks with the recorded caps and credits. |
| cotejo | Verify the prefix, upper bands, and combined coverage. |

The 4,096 grid uses comparators 1153, 1162, 1169, 1170, 1176, 1179, 1183, 1537, 1546, and 1548. The 32,768 grid uses 1182 and 1183. The baseline comprises 9,348 rational inequalities. `auditoria/reproducir_refuerzos.py` regenerates extra moments, eight anchors, upper tables, and the cap and credit for 02b with comparator 1183. The attempted use of 1184 in 04 was rejected.

## Upper bands

The historical five-certificate run leaves 04 open. Its inputs are listed in `altas/ARCHIVOS-ACEPTACION-PARCIAL.json`.

```bash
python3 -B descenso1153/auditoria/reproducir_refuerzos.py --plan
python3 -B descenso1153/auditoria/reproducir_refuerzos.py --with-anclas10
```

Run the full six-certificate verification as follows.

```bash
python3 -B descenso1153/altas/reproducir_altas.py --parcial --plan
python3 -B descenso1153/altas/reproducir_altas.py --parcial --ejecutar
```

`altas/ARCHIVOS-ACEPTACION.json` authenticates 85 files. `altas/REPRODUCCION-COMPLETA.plan` lists the twelve exact runs. The coordinator passed its dependency check. A plan or a record check alone does not establish a fresh reconstruction from raw data.

The star inequalities are in `estrellas_positivas/` and `estrellas_ahlswede_katona/`. Each requires its installer and certificate. The latter also requires `--star-upper` and checks both formulas for the maximum sum of squared degrees and every recorded integer pair. The 1978 extremal theorem is an external input. Certificate 02b uses three positive star terms and the scale $4506271/4395771$. Both verifiers accepted six vertices. The independent verifier factors out the gcd before forming the 64-bit product and restores it in arbitrary precision. `altas/controles_ocho/` contains both sources, the input, and 819 equalities at each of the scales 1 and 4395771. The patch is `altas/factorizar_ocho.py`.

For 04, see `intercambio30/` and `mezcla_orden/`. At each order the same rational mixture applies to every type. The donor was `j1225i30d-ordp05`, with scales $104586089/100000000$ and $257740433/250000000$ for cut5 on the common grid 500000000. The 19 vertices had minimum margin approximately $5.0270718319719875\cdot10^{-8}$. The two unused families in `estrellas23_acopladas/` were removed after 549,336 exact comparisons.

The proof retains the earlier residual bound from 1,167, the historical prefix from 896, and the published design existence results. Full Lean verification remains open. See the [original replay record](https://github.com/jtraverso/tuza-bipartization/blob/5e622fd8f8833d179fcc12dd3163e7c7cc8def83/proof-archive/REPRODUCCION.md).
