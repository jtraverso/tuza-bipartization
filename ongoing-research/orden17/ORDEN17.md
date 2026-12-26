# Orden 17: lema de emparejamiento en el vecindario y cierre por cómputo

Notación: `n` vértices, `e` aristas, `r` triángulos arista-disjuntos (máximo), `b` aristas a borrar para bipartir, `m = e − r`, `M(n) = ⌊n(n−1)/4⌋ + 1`, `δ` grado mínimo, `K` cota superior del corte máximo. En un contraejemplo `b ≥ 2r+1`, luego `K = e − 2r − 1`.

## 1. Resultado

**[COMPUTADO, asistido por computador]** Todo grafo simple de orden 17 con `e − r ≥ 69` cumple `b ≤ 2r`. Con lo ya cerrado, el extremo inferior del rango abierto pasa a **18**.

Depende de: (a) teorema para `n ≤ 16` y asertos computados del repo en órdenes 13–15 (`reserve16`, capacidades 5–10); (b) VENTANA20, CUATRO, FIVE17; (c) tablas exactas de órdenes ≤ 11 (`prof*.txt`); (d) lema 1; (e) búsqueda exhaustiva de la sección 4, desde los 12 005 168 grafos de orden 10 de `nauty-geng`. No hay formalización ni segunda implementación completa de (e).

## 2. Lema 1 (emparejamiento forzado por el corte prohibido) [PROBADO]

Sea `G` de orden `n` con `e` aristas, grado mínimo `≥ δ` y todo corte `≤ K`. Sea `v` de grado `d`, `Q = G[N(v)]`, `h = max(0, δ + d − n)`. Si `ν(Q) = j < ⌊d/2⌋`, existe una estructura `(a; z_1,…,z_q; 2c)` con

    0 ≤ a ≤ j,  q = d − 2j + a,  z_i impares,  a + Σz_i + 2c = d,
    z_i − 1 + a ≥ h,   2c − 1 + a ≥ h si c > 0,

tal que para toda elección de `w ≤ a`, `t_i ≤ z_i`, `t_0 ≤ 2c` se tiene `φ(s, z) ≤ K`, donde `s = w + Σt`, `z = C(w,2) + wΣt + ΣC(t_i,2)` y

    φ(s,z) = min { x + max(0, max_k ⌈ 2yk(R−k)/(R(R−1)) − kx/R ⌉ ) },   R = n − s,

el mínimo sobre `0 ≤ z' ≤ z`, `x ≥ sδ − 2z'`, `x ≤ sR`, `y = e − x − z'`, `0 ≤ y ≤ C(R,2)`.

*Prueba.* Cada vecino de `v` tiene a lo más `n − 1 − d` vecinos fuera de `N(v) ∪ {v}` y ve a `v`; tiene por tanto al menos `h` vecinos en `Q`. Por Gallai–Edmonds, `V(Q) = A ∪ C ∪ D`: `D` consta de componentes factor-críticas, luego impares; `Q[C]` tiene emparejamiento perfecto; no hay aristas `C–D`; y la deficiencia `d − 2j` es el número `q` de componentes de `D` menos `a = |A|`. Contando aristas de un emparejamiento máximo, `j = a + Σ(z_i−1)/2 + c ≥ a`. Un vértice de una componente de tamaño `z_i` sólo ve en `Q` a esa componente y a `A`, de donde `z_i − 1 + a ≥ h`; igual para `C`.
Sea `S` formado por `w` vértices de `A`, `t_i` de cada componente y `t_0` de `C`. Entonces `e(S) = z' ≤ z`. Hay `x ≥ sδ − 2z'` aristas entre `S` y su complemento (de tamaño `R`) y `y = e − x − z'` dentro del complemento. El corte en `S` vale `x`. Pasando al lado de `S` un conjunto `W` uniforme de `k` vértices del complemento, el corte cambia en esperanza `2yk(R−k)/(R(R−1)) − kx/R`; por integralidad algún corte alcanza `x` más el techo de ese número. Luego `φ(s,z) ≤ K`. ∎

`ge.py` recorre todas las estructuras; `gm(n,e,d,δ,K)` es el menor `j` no excluido (o `⌊d/2⌋`). Todo vecindario tiene entonces un emparejamiento de ese tamaño. Vale en **todo orden**.
*Control:* 107 182 pares `(G,v)` de todos los grafos de órdenes 5–8 y 164 808 de una muestra 1/15 del orden 9, con `K` igual al corte máximo real: cero fallas (`test_ge.py`).

**Consecuencia.** En orden 17 con `δ = 10`, `69 ≤ m ≤ 72`, `13 ≤ r ≤ 21`, todo vértice de grado 10 tiene emparejamiento perfecto en su vecindario. Si además `m ≥ 71`, borrar `v` y esas cinco bases deja orden 16 con `m' ≥ 61`, y `b ≤ 2(r−5)+5+5 = 2r`.

## 3. Recursión de perfiles [PROBADO, dado el lema 1]

`eng2.py` calcula `F(n,e,s,δ)`, cota de `b` para `ν ≤ s`. Para probar `b ≤ B` con grado mínimo exacto `δ` se supone `b ≥ B+1`, o sea `K = e − B − 1`. Un vértice de grado `d` **cierra** si para algún `j ≤ gm` se cumple `F(n−1, e−d−j, s−j, δ−1−[j>0]) + j + ⌊d/2⌋ ≤ B` (extensión de RESERVES16 a cualquier vértice; las `j` bases forman emparejamiento, así que cada vértice pierde a lo más dos grados). Si cierra el de grado `δ`, listo. Si no, el grafo sólo puede usar grados que no cierran, y se descarta si ninguna sucesión de `n` de esos grados con mínimo `δ` suma `2e`.

| orden | nota `INFORME` (base ≤ 11) | + asertos computados del repo | + lema 1 y grados | + asertos de la sección 4 |
|---|---|---|---|---|
| 17 | 187 | 177 | 108 (56 en zona 1) | **0** |
| 18 | 257 | — | 186 (86) | 154 (84) |
| 19 | 336 | — | 261 (100) | 236 (100) |
| 20 | 419 | — | 330 (114) | 313 (114) |

Las filas 18–20 suponen cerrado el orden anterior. Zona 1: `m ≤ ⌊n²/4⌋`. En la columna 177 se cuentan dos perfiles con `r = 4` ya cubiertos por CUATRO.

## 4. Cómputo

Las 451 ternas `(r,e,δ)` abiertas del orden 17 se reducen, borrando vértices de grado mínimo con sus bases, a asertos `(t; E,s,B,δ)`: *todo grafo de orden `t` con `E` aristas, `ν ≤ s` y grado mínimo exactamente `δ` tiene `b ≤ B`*. `need3.py` elige reserva y orden `t`; `check17.py` rehace la deducción desde los asertos (independiente de la elección) y da lista abierta vacía.

`walkg.c` es `reserve13.c` del repo con: tabla leída de archivo, índice por grado mínimo final, un representante por clase de gemelos (automorfismos del grafo actual) y un testigo rápido antes del corte exacto.

| orden `t` | asertos | raíces | extensiones | segundos de CPU | fallas |
|---|---|---|---|---|---|
| 13 | 242 | 12 005 168 | 8 498 660 193 | 4 991 | 0 en estos 242 |
| 14 | 222 | 12 005 168 | 5 513 994 264 | 3 439 | 0 |
| 15 | 169 | 12 005 168 | 1 061 638 666 | 570 | 0 |
| 16 | 61 | 12 005 168 | 128 041 522 | 66 | 0 |
| 14 (suplemento) | 4 | 12 005 168 | 711 157 849 | 715 | 0 |

La corrida del orden 13 incluía un aserto más, `(43,7,9,5)`, que es **falso** (9 grafos con `b = 10`). Se retiró; sin él quedaban abiertas sólo `(r,e,δ) = (18,87,10)` y `(20,89,10)`, que cierra el suplemento de cuatro asertos de orden 14. Total: 2,7 horas de un núcleo.

**Controles del buscador.** Órdenes 11 (`e ≥ 43`) y 12 (`e ≥ 59`) contra tablas exactas: ninguna fila verdadera falla y las 174 filas falsas a propósito se detectan. Órdenes 13 y 14, con filas falsas plantadas desde grafos explícitos: detectadas las 94 de orden 13 y 41 de las 90 de orden 14; las otras 49 no se corrieron hasta el final por tiempo. Una versión intermedia tenía un error de índice en el último nivel; se corrigió antes de la corrida.

## 5. Orden 18 [ESTIMADO, no cerrado]

806 ternas abiertas. Con el mismo método, muestra de 14 008 raíces:

- `r ≤ 14`: unas 7 horas de núcleo, sin fallas en la muestra.
- `r ≥ 15`: la parte cara. Las tablas de orden 14 y 15 no terminaron la muestra en 270–290 s, lo que da más de 100 horas de núcleo con el plan actual. El costo está en pocas raíces densas (30–35 aristas).
- Cuatro ternas (la primera, `(6,83,8)`) no tienen plan con holgura 2; con holgura 1 todas tienen plan.

Qué lo mataría: que las filas de orden 13–14 para `r ≥ 15` sean falsas y obliguen a subir a órdenes 15–16.

## 6. Reproducción

    export PYTHONPATH=..
    python3 test_ge.py 8
    FACTS=facts/p17 python3 eng2.py 17        # 0 abiertos
    python3 check17.py 17 facts/p17
    gcc -O3 -march=native -DPREP=1 -o walkg walkg.c
    nauty-geng -q 10 | NEED=facts/p17.13 ./walkg 13 1 0 1e9     # idem 14, 15, 16

Un renglón por lote y orden en [`registro.txt`](registro.txt). Los grafos que refutan la fila retirada del orden 13 están en [`falsos13.txt`](falsos13.txt). Los scripts de deducción importan `ventana20.py` y `reserve16.py` del directorio superior.
