# Auditoría interna del Preprint 1.0

**20 de diciembre de 2026 · PASS en los controles enumerados.** El [manifiesto](freeze/MANIFEST.json) identifica la edición examinada. Las [sumas SHA-256](freeze/SHA256SUMS.txt) permiten comprobar los archivos desde la raíz. El [informe de ejecución](freeze/checks.txt) se obtiene con `python -B verify.py`.

| Control | Resultado | Evidencia |
| --- | --- | --- |
| Maquetación | PASS | Dos manuscritos de 12 páginas y dos complementos y dos registros de la demostración de 2 páginas cada uno. Las seis portadas llevan Preprint 1.0 y el DOI 10.5281/zenodo.25457087. Fuentes incrustadas, sin caracteres ausentes, referencias internas pendientes ni cajas desbordadas. |
| Entregables | PASS | Las carpetas 01, 05 y 06 contienen 18 entregables enlazados en el README. Se cotejan los seis Markdown con las fuentes LaTeX, las copias de la raíz con sus originales y los enlaces locales. |
| Página 11 | PASS | La Tabla 2 utiliza espacio fino en ambos idiomas. El nombre TEOREMA-1153.md se conserva entero en la Sección 9. |
| Estructura | PASS | Enunciados 1, 1a, 2 y 3 en portada. Numeración hasta la Proposición 9, ecuaciones (1)–(14), dos figuras, dos tablas numeradas y diez referencias. La transición de la Sección 6 identifica dónde se prueba el Teorema 2. |
| Fuentes históricas | PASS | [Cinco consultas públicas](freeze/public-sources.txt) sin credenciales a las revisiones de [7]–[9]. El comparador identifica los cuatro enunciados citados en ambos complementos. |
| Insumos distribuidos | PASS | Ocho archivos cotejados contra el [manifiesto histórico](proof-archive/SHA256SUMS.txt). |
| Registros racionales | PASS | [Verificación de 45 sumas y 945.796 pares](freeze/replay-records.txt) en los catorce órdenes de 1.153 a 1.166. |
| Techo | PASS | [Nuevo cálculo](freeze/replay-ceiling.txt) de 5.493 comprobaciones y 156 exclusiones. Los [14 resultados](freeze/ceiling.json) coinciden con los [valores archivados](freeze/ceiling-archived.csv). El máximo es $112987/1165^2$. |
| Signos | PASS | [Certo 0.40.0](freeze/replay-certo.txt) verificó los catorce certificados sobre los 140 márgenes archivados, todos superiores a $1/20000000$. |
| Tabla 2 | PASS | El [verificador de la edición](verify.py) compara los catorce intervalos, restricciones, números de vértices y redondeos con las fracciones exactas en ambos idiomas. |
| Composición | PASS | Registros de [inglés](freeze/tuza-en-build.log), [español](freeze/tuza-es-build.log), registros de la prueba [EN](freeze/ledger-en-build.log) y [ES](freeze/ledger-es-build.log) y complementos [EN](freeze/companion-en-build.log) y [ES](freeze/companion-es-build.log). Tectonic emitió un aviso de configuración local de Fontconfig. Se comprobó la incrustación en los seis PDF. |

## Repetir las verificaciones

Extraer [el paquete de la prueba](proof-archive/Tuza_split_1153_certificado.zip) y [el paquete de Certo](proof-archive/Certo-1153.zip) en un directorio vacío. Desde ese directorio, con Certo 0.40.0 disponible, ejecutar los comandos siguientes en el orden indicado. El último escribe los resultados del techo en la copia extraída.

    python -I -B resultado1153/verificar_registros.py
    python -B certo/replay.py --verify-only
    python -B -c "import runpy,sys;sys.path[:0]=['resultado1153/fuentes-minimas','descenso1153'];runpy.run_path('descenso1153/verificar_techo.py')"

## Límites de la auditoría

Los 38.453.520 cotejos por verificador corresponden a las ejecuciones originales. La auditoría de esta edición verifica los registros y los márgenes y recalcula el techo. La regeneración de las tablas físicas requiere además `Tuza_split_1420_reproduccion.zip`, excluido de la distribución 1.0 e identificado por su [SHA-256](proof-archive/INPUTS.md). El [procedimiento completo](proof-archive/REPRODUCCION.md) detalla esa dependencia.

La auditoría no recompila el proyecto Lean histórico ni certifica en Lean el orden 1.153. El registro de Palomar citado en [7] corresponde al resultado asintótico y la cota de referencia. La verificación del DOI se limita al identificador reservado y al destino de los enlaces dentro de los PDF.
