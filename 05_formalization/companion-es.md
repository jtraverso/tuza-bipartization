# Formalización y materiales de la prueba

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · 20 de diciembre de 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](companion-es.pdf) · [LaTeX](companion-es.tex) · [Repositorio](../README.md)

[Empaquetamiento de triángulos y una cota explícita de bipartización](../01_manuscript/tuza-es.md)

## 1. Revisión formal fijada

El [registro de Palomar](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) identifica la [revisión de las fuentes Lean](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/5750fc5303e03bace6719508802949acb113e406/tuza). El archivo `comparator.json` compara cuatro declaraciones.

`TuzaSplitMilestone.eventual_split`  
`TuzaSplitMilestone.eventual_residual_cut`  
`TuzaSplitMilestone.split_at_reference_cutoff`  
`TuzaSplitMilestone.split_at_tower58`

Los axiomas permitidos que constan en el registro son `propext`, `Quot.sound` y `Classical.choice`. La comparación abarca el corte y la desigualdad split asintóticos, así como el umbral de referencia. La revisión contiene `Challenge.lean`, `Solution.lean` y el manifiesto de dependencias. Esta edición cita la comparación existente. La verificación completa en Lean de la cota explícita $1\,153$ sigue abierta.

## 2. Cadena de dependencias del teorema explícito

1. Las secciones 2–5 del manuscrito contienen la prueba asintótica escrita. El argumento de empaquetamiento pequeño intercambia triángulos usando vecinos comunes. Para densidades de empaquetamiento mayores, los precios fraccionarios y Norin–Sun dan el corte, y Haxell–Rödl proporciona la aproximación uniforme para órdenes grandes.

2. El [archivo cuantitativo fijado](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) identifica la prueba histórica y el certificado heredado para órdenes al menos $1\,167$, con los empalmes en $1\,177$ y $1\,187$. La prueba heredada de densidad baja cubre $y\le33/1000$ en la ventana final. Véanse `CHECKPOINT-1167.md`, `CHECKPOINT-1177.md` y `resultado1153/TEOREMA-1153.md` en el paquete compacto.

3. El argumento de orden máximo restringe el número de aristas al añadir un vértice con vecindario independiente. Las restricciones estructurales se justifican en el borrador explícito histórico y en las notas posteriores de la prueba. El programa `descenso1153/verificar_techo.py` comprueba las implementaciones de `descenso1153/structural_source.py`. El registro del techo da $5\,493$ comprobaciones, $156$ exclusiones y el máximo $112987/1165^2$. El dominio y las cotas aritméticas usadas en el cotejo de cobertura están en `resultado1153/fuentes-minimas/dominio_exacto.py`.

4. Dos verificadores exactos compararon originalmente los $274\,668$ tipos de nueve posiciones en cada uno de los $140$ vértices. El verificador de registros volvió a comprobar la cobertura y los resúmenes de integridad para $945\,796$ pares admisibles. La repetición con Certo verificó la positividad de los mínimos racionales archivados. Los registros de esta comprobación acompañan la edición 1.0.

5. El corolario split aplica el teorema de corte al residuo que deja un empaquetamiento exterior máximo. El orden de la clique es el parámetro de orden del teorema residual.

## 3. Reproducción e insumos históricos

El [archivo de la edición 1.0](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive) incluye el archivo compacto de la prueba, los certificados de Certo, los dos suplementos públicos y las salidas actuales. Para comprobar los registros archivados, extraiga el paquete compacto y ejecute `python -I -B resultado1153/verificar_registros.py`. Para comprobar los certificados de signo extraiga el ZIP de Certo y ejecute `python -B certo/replay.py --verify-only` con Certo disponible en el sistema.

La reproducción desde cero también requiere el archivo histórico del orden $1\,420$.

`Tuza_split_1420_reproduccion.zip`  
`a9de5e4f13e05138d66413bf037cfeeb8b4714c20e5a018eaa1c27cd7e3fe04f`

El archivo está identificado por su SHA-256 esperado. La edición 1.0 no incluye este archivo histórico. Contiene materiales heredados que permiten regenerar los catálogos, las columnas y las tablas usadas por ambos verificadores. Los dos suplementos públicos corresponden a las etapas de $1\,240$ y $1\,400$, y el paquete compacto documenta la reconstrucción en `REPRODUCCION.md`. Comprobar los registros archivados y regenerar todo desde los insumos son operaciones distintas. La auditoría documenta la comprobación de los registros.

## 4. Metadatos de publicación

El [manifiesto de la edición 1.0](https://github.com/jtraverso/tuza-bipartization/tree/v1.0/freeze) identifica los archivos y sus sumas SHA-256. El [registro de Palomar](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) identifica la comparación de los enunciados formales.
