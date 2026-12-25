# Rango finito 17–73: qué lo cierra y qué no

Notación: `n` vértices, `e` aristas, `ν` empaquetamiento máximo de triángulos arista-disjuntos, `b` número de bipartización, `m = e − ν`, `M(n) = ⌊n(n−1)/4⌋ + 1`, `T(n) = ⌊n²/4⌋`. Región: `m ≥ M(n)`.

Etiquetas: **[PROBADO]** demostración completa aquí; **[VERIFICADO]** cómputo exacto reproducible; **[CONJETURA]** solo evidencia finita; **[LITERATURA]** enunciado leído en el PDF citado.

## 0. Veredicto

1. **La recursión de perfiles con reservas no cierra el rango por sí sola.** Con tablas exactas de todos los grafos de orden ≤ 11 como base y el grado mínimo heredado al hijo, el orden 17 baja de 248 a 187 perfiles abiertos. Es avance real, pero el techo está a la vista: los 61 cierres nuevos están todos en la zona 2 (sección 2) y la zona 1 no se mueve: 60 perfiles antes y después.
2. **Dos tercios de lo que queda abierto probablemente no contiene ningún grafo.** 127 de los 187 perfiles abiertos de orden 17 exigen `ν < e − ⌊n²/4⌋`. Eso es exactamente violar la desigualdad de Győri. Si su teorema exacto vale en `n = 17`, 120 de esos perfiles son vacíos.
3. **La hipótesis es un teorema de Győri robusto.** El enunciado equivale a `ν ≥ min(⌈b/2⌉, e − ⌊n(n−1)/4⌋)` para todo grafo. Esto conecta el problema con una línea de literatura que el repositorio no usa.
4. **El factor 2 tiene una explicación de un solo lado.** En todos los grafos de la región con `n ≤ 11` (1 253 158), algún corte tiene un lado cuyas aristas internas, completadas con ápice al otro lado, ya dan la mitad de las aristas no cortadas en triángulos arista-disjuntos. En todos salvo seis basta un corte máximo. No interviene ningún empaquetamiento máximo ni su grafo libre.

La ruta que propongo está en la sección 6: tope de Győri explícito, certificado unilateral en el régimen medio, y el resto denso por separado.

## 1. Cierres nuevos [VERIFICADO]

Misma lógica que `check_induction_reserve.profiles`, con dos cambios: base exacta para órdenes ≤ 11 y grado mínimo del padre heredado al hijo (`≥ d−1`, o `≥ d−2` si se retiran bases). La tabla del orden 11 no registra grado mínimo; las de 4–10 sí.

| orden | abiertos antes | con base ≤ 10 | con base ≤ 11 | cerrados nuevos | zona 1 | zona 2 | zona 2 con `r` bajo el rango de Győri |
|---|---|---|---|---|---|---|---|
| 17 | 248 | 210 | 187 | 61 | 60 | 127 | 120 |
| 18 | 327 | 284 | 257 | 70 | 87 | 170 | 100 |
| 19 | 421 | 370 | 336 | 85 | 101 | 235 | 187 |
| 20 | 503 | 454 | 419 | 84 | 116 | 303 | 140 |

- La zona 1 prácticamente no cambia respecto de tu línea base: 60, 87, 102, 116 antes y 60, 87, 101, 116 ahora. Las bases exactas solo vacían perfiles de la zona 2.
- "Antes" es tu réplica con tus propias exclusiones. Ningún perfil que tú cerrabas queda abierto.
- Control: con el grado mínimo apagado, la réplica reproduce la corrida anterior de solo base exacta (223 pares y 1863 ternas en el orden 17).
- Los órdenes 18–20 son condicionales al orden anterior, igual que en tu réplica.
- Listas explícitas de cerrados y abiertos: `datos/closures_base11.txt` (y `closures_base10.txt`).

Los 61 perfiles de orden 17 recién cerrados tienen `r` entre 10 y 26 y están todos en la zona 2; el detalle está en el archivo.

## 2. Zonas y Győri

**Reformulación [PROBADO, trivial].** `2(e−ν) > C(n,2) ⟹ b ≤ 2ν` equivale a `ν ≥ min(⌈b/2⌉, e − ⌊n(n−1)/4⌋)`.

La región se parte en dos:

- **Zona 1**: `M(n) ≤ m ≤ T(n)`. Franja de ancho `⌊n/4⌋` aproximadamente. Aquí `ν ≥ e − T(n)`.
- **Zona 2**: `m > T(n)`, es decir `ν < e − T(n)`. Grafos con menos triángulos arista-disjuntos que aristas sobre Turán.

**[LITERATURA]**
- Győri: todo grafo con `T(n) + k` aristas tiene `k` triángulos arista-disjuntos si `k ≤ 2n−10` (`n` impar) o `k ≤ 3n/2−5` (`n` par), para `n` suficientemente grande. En general `k − O(k²/n²)`. Ninguno de los cuatro artículos da un `n₀`; citan [E. Győri, 1988, 1991 y 1992], que no leí. No es una cita utilizable en 17–73.
- [Győri–Keszegh](https://arxiv.org/abs/1506.03306): si el grafo no contiene `K4`, vale para todo `n` y todo `k`. Consecuencia: **todo grafo de la zona 2 contiene un `K4`**.
- Győri–Keszegh, Teorema 5: **para todo grafo** y toda partición voraz en `ρ` cliques, el número de triángulos es al menos `ρ·(e − n²/4)`. Vale para todo `n`.
- [Balogh–Wigal](https://arxiv.org/abs/2502.16683), Teorema 1.8: **para todo `n`**, `ν* ≥ (2/3)(e − n²/4)`, con `ν*` fraccionario. Falta el paso a `ν` entero.
- [Bai–He–Ma–Yan, 2026](https://arxiv.org/abs/2610.41371): la pérdida exacta es `(4/9 + o(1))·k²/n²` cuando `k/n → ∞` y `k/n² → 0`.
- Contexto: [Packing edge disjoint cliques in graphs](https://arxiv.org/abs/2502.16683), [Decomposing graphs into edges and triangles](https://arxiv.org/abs/1710.08486).

**Datos exactos [VERIFICADO].** El mayor `k` hasta el cual `ν ≥ k` vale siempre:

| `n` | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| exacto | 2 | 3 | 4 | 6 | 7 | 8 | 11 |
| fórmula asintótica | 0 | 4 | 4 | 7 | 8 | 10 | 12 |

En órdenes chicos el umbral es menor que la fórmula. El primer grafo deficiente de orden 10 es único: `K_{4,6}` más un `K5` dentro del lado de 6 (34 aristas, `ν = 8`). **[MI INFERENCIA, sin prueba]** esa familia densa da déficit recién en `k ≈ n²/8` (cerca de `k = 34` en `n = 17`, por encima de `2n − 10 = 24`), así que la fórmula de Győri debería mandar desde `n ≈ 12–13`. En `n = 11` el umbral exacto (11) todavía queda uno por debajo de la fórmula.

**Por qué tu recursión no lo ve [VERIFICADO].** El tope de aristas de la recursión es `cap(n,r) ≈ T(n) + 1.5·r` (en el orden 17, `cap − T − r` vale 6 para `r = 10` y 12 para `r = 20`). La pérdida ocurre en grado mínimo mayor que `n/2`: al borrar el vértice se pagan `d` aristas y solo se recuperan `⌊n/2⌋`. El paso del orden 10 al 11 ya pierde una arista con `r = 2`.

## 3. Certificado unilateral

Para una bipartición `(A,B)` y un lado `S`, sea `ν₁(S)` el máximo número de triángulos arista-disjuntos con una arista dentro de `S` y el tercer vértice al otro lado. Si `nocortadas(A,B) ≤ 2·ν₁(S)` entonces `b ≤ 2ν`. Solo hace falta empaquetar un lado: de ahí sale el 2.

**[VERIFICADO]**
- Órdenes 5–10, región `m ≥ M(n)`: 68 326 grafos, todos con certificado en un corte máximo. Conteos cruzados con las tablas independientes y con una segunda implementación (ILP) en el orden 8.
- Región ampliada `m ≥ ⌊(n−1)²/4⌋ + 2`, órdenes 6–10: 236 262 grafos, todos con certificado; uno de orden 9 necesita un corte no máximo.
- Estrés fuera del rango exhaustivo: 245 grafos densos de órdenes 11–14 y 150 grafos aleatorios del régimen medio de órdenes 12–16. Sin fallas.
- Tus `CORES.g6` (orden 15): 85 575 de los 85 577 están en la región, todos en la zona 1, y todos tienen certificado. Los otros dos tienen 60 aristas y `ν = 8`.
- Orden 11 completo: 1 184 832 grafos en la región, todos con certificado; seis necesitan un corte no máximo.

**Lema C [PROBADO].** Sea `(A,B)` un corte máximo, `h_S` las aristas dentro de `S` y `μ` los pares cruzados ausentes. Entonces `ν₁(A) ≥ h_A − ⌊h_A/(|B|+1)⌋ − μ`, y sin el término intermedio si `Δ(G[A]) < |B|`.
*Prueba.* Por optimalidad local, `Δ(G[A]) ≤ |B|`. Vizing da una coloración propia de `G[A]` con `|B|+1` colores; se descarta la clase menor y se identifican los colores con `B`. Una arista `uv` de color `w` es válida si `uw` y `vw` existen. Las válidas forman triángulos arista-disjuntos, porque la coloración es propia. Cada par ausente `(u,w)` invalida a lo más una arista. ∎

**Presupuesto [PROBADO].** En la región, toda bipartición cumple `μ + ν ≤ nocortadas + ⌊n²/4⌋ − M(n)`, y el último término es a lo más `⌊n/4⌋`.

**Lema A [PROBADO].** Para toda bipartición, a lo más `ν` aristas no cortadas tienen más de `2ν` vecinos comunes al otro lado (voraz: `p` triángulos ocupan `2p` aristas cruzadas). En un contraejemplo, al menos `ν + 1` aristas no cortadas de cada corte tienen a lo más `2ν` vecinos comunes cruzados. Solo informa cuando `ν < n/4`.

**Límites, para no sobrevender.**
- Con cruce completo el certificado vale siempre y es ajustado en `K_{4j+1}`: el lado mayor se colorea con `a` colores y da exactamente `b/2`.
- **La forma "corte máximo" es falsa en general [PROBADO a mano].** `K25` más un pentágono por uno de sus vértices (`n = 29`, `e = 305`, `ν = 100`, `m = 205 ≥ M(29) = 204`): `b = 145`, pero el lado de 13 da a lo más `12·6 = 72 < 73`. Con el corte `(14,11)` sí hay certificado (`147 ≤ 2·77`).
- La forma "algún corte" también muere para `n` enorme (un `K_N` más un bloque sin triángulos no bipartito): ahí hacen falta triángulos dentro de un lado.
- Todos esos ejemplos están en el régimen aleatorio `ν ≥ e/4 − (n−1)/8`, que ya está resuelto. **[CONJETURA]** en el régimen medio de la región siempre hay certificado unilateral.

**Por qué creo que es el marco correcto [MI INFERENCIA].** Romper el empaquetamiento de un lado cuesta pares cruzados ausentes: aislar una arista, o violar Hall en la estrella de un vértice, cuesta al menos `|B| ≈ n/2` pares (probado para una estrella). El presupuesto de densidad es `μ ≤ b − ν + ⌊n/4⌋`. El umbral verdadero observado, `⌊(n−1)²/4⌋ + 2`, equivale a un presupuesto de `n/2`: el costo de una obstrucción. No está convertido en prueba.

## 4. Transferencia por inflado [PROBADO, usando tu teorema para `n ≥ 74`]

`G[t]` reemplaza cada vértice por `t` copias independientes. `b(G[t]) = t²·b(G)` (el corte es multilineal) y `ν(G[t]) ≤ t²·ν*(G)`, con `ν*` el empaquetamiento fraccionario. Tomando `t → ∞`:

> Para todo grafo de cualquier orden, `e − ν* ≥ n²/4 ⟹ b ≤ 2ν*`.

Un contraejemplo de la zona 2 debe tener `ν* ≥ ν + 1/2`. La zona 1 queda fuera de alcance de este argumento.

## 5. Otros datos exactos, `n ≤ 11` [VERIFICADO]

- Orden 11 completo: 1 018 997 864 grafos, 1 184 832 en la región, `max(b − 2ν) = 0` ahí.
- El teorema vale con holgura. En la región, `b = 2ν` con `ν > 0` solo aparece en `n = 6` y `7` (`ν = 2`, `b = 4`).
- Umbral verdadero observado: `max{e − ν : b > 2ν} = ⌊(n−1)²/4⌋ + 1` para `n = 5..11`, siempre con `ν = 0`. **[CONJETURA S]** `e − ν ≥ ⌊(n−1)²/4⌋ + 2 ⟹ b ≤ 2ν`.
- Zona 2: `max(b − 2ν)` vale −2, −3, −4, −4, −6, −6 para `n = 6..11`, y `b/ν ≤ 1.54`.
- Zona 1, `n = 10`: `b ≤ ν` para `ν ≤ 5`; el máximo de `b/ν` es `11/7`.
- `CORES.g6`, tabla exacta en `datos/profcores15.txt`: los 85 577 grafos tienen `b = ν`, y ninguno tiene `ν < e − 56`.
- **[CONJETURA B]** en la región, `ν ≤ n − 5 ⟹ b ≤ ν`. Exacto para `n = 9, 10, 11` (primeras excepciones: `ν = 5, 6, 7` con `b = 7, 9, 9`) y coherente con los núcleos de orden 15. En el orden 17 cubriría `r ≤ 12`.
- `b + e ≤ ⌊n²/4⌋ + 3ν` vale para todos los grafos con `n = 6..9` y `n = 11`; exceso 1 en `K4` y `K10`, 2 en `K5`. Implicaría la cota de Győri–Tuza `π₃ ≤ n²/2 + O(1)`, que solo se conoce para `n` grande: no es una ruta.

## 6. Ruta propuesta

**G1. Tope de Győri explícito en 17–73.** Meta: `cap(n,r) ≤ T(n) + r` para `r` bajo el rango de Győri. Efecto: vacía toda la zona 2 con `r` chico (120 de 187 perfiles en el orden 17).
- Doble efecto. Además de vaciar perfiles, elimina los grados bajos dentro de la zona 1: si `G − v` no puede estar en la zona 2, el vértice de grado mínimo cumple `d ≥ m − T(n−1)`. En el orden 17 con `r < 19` eso deja solo `d` entre `m − 64` y 10.
- **Condicional [VERIFICADO como cómputo, no como teorema]:** suponiendo el rango de Győri desde el orden 13, el orden 17 queda en 67 perfiles y 311 ternas `(r,e,d)` (hoy 187 y 1443); los órdenes 18, 19 y 20 quedan en 133, 143 y 230 perfiles.
- Tu hipótesis opcional H15 de `SEIS16.md` (a lo más 62 aristas con `ν ≤ 6` en orden 15) es exactamente este tope en `n = 15`, `r = 6`: `T(15) + 6 = 62`.
- Los artículos disponibles no dan un `n₀` explícito, así que hay que probarlo: con corte máximo y coloración de aristas (Lema C en versión bilateral), o con una recursión que retire `K4` y triángulos en vez de vértices.
- Criterio de muerte: un grafo de orden 17–20 con `ν < e − T(n)` y `r` bajo el rango.

**G2. Zona 1 por certificado unilateral.** Meta: en la franja `M(n) ≤ m ≤ T(n)` fuera del régimen aleatorio, algún corte tiene un lado con pérdida a lo más `(h_A − h_B)/2`.
- Herramientas: Lema C, presupuesto, y un lema de costo que falta (cada unidad de pérdida cuesta del orden de `n/2` pares ausentes).
- Criterio de muerte: un grafo de la zona 1 en régimen medio sin certificado en ningún corte. Hoy no hay ninguno hasta orden 11 exhaustivo, ni en tus núcleos de orden 15, ni en las pruebas de estrés.

**G3. Zona 2 con `r` sobre el rango de Győri.** En el orden 17 son 7 perfiles: `r = 24` con `e = 105–109` y `r = 25` con `e = 109–110`. Son grafos casi completos; contienen `K4` y, si son contraejemplo, tienen `ν* ≥ ν + 1/2`.

Si G1 vale en el orden 17, quedan 67 perfiles: 60 en la franja y 7 densos.

## 7. Rutas descartadas

- **Clonar un vértice o una arista, o añadir una capa bipartita completa, para llegar a orden ≥ 74.** Circular: toda extensión que conserva la densidad convierte cada arista no cortada en un triángulo empaquetable.
- **Promediar sobre el mazo de borrados de vértices.** Solo reproduce el régimen del corte aleatorio `ν ≥ e/4`.
- **Invariantes lineales autopropagantes a nivel de perfil.** Fallan para `n/2 < d < 2n/3`.
- **Subir la base exacta.** El orden 12 tiene 1.65·10¹¹ grafos, y pasar de base 10 a base 11 no cerró ni un perfil de la zona 1.
- **Certificado unilateral como ley universal.** Muerto por `K25` más pentágono; sobrevive restringido al régimen medio.

## 8. Archivos

- `codigo/LEEME.txt`: comandos de reproducción.
- `codigo/engine.py`, `replay_delta.py`, `closures.py`: recursión con base exacta y grado mínimo, réplica de reservas, listas. `GYORI=13` activa el supuesto condicional de G1.
- `codigo/prof.c`, `profd.c`: tablas exactas `(e, ν, b)` y `(e, ν, grado mínimo, b máx)`.
- `codigo/oneside.c`, `oneside_fast.c`, `oneside_L.c`, `oneside_big.py`, `middle_stress.py`, `xcheck.py`: certificado unilateral.
- `datos/`: tablas exactas de órdenes 4–11 (grado mínimo en 4–10) y listas de cierres.

No modifiqué ni confirmé nada en tus repositorios.
