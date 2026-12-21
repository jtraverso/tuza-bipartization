# Ongoing research · Bipartization from order 96

**Juan Pablo Traverso Gianini · 21 December 2026**

Let $J$ be a finite simple graph on $n$ vertices with $e$ edges. Write $r$ for the maximum size of an edge-disjoint triangle packing and $b(J)$ for the minimum number of edges whose deletion makes $J$ bipartite. The current result is

$$
 n\ge96,\qquad 2(e-r)>\binom n2\quad\Longrightarrow\quad b(J)\le2r.
$$

The [published preprint](https://doi.org/10.5281/zenodo.25457087) proves the implication for $n\ge1\,153$. The smaller sufficient order above comes from subsequent work. The proof uses results of [Hicks, version 1](https://hexagonmath.org/pdf/2612.03200v1), written arguments, and exact computational checks. Lemma 4 of the preprint gives the split-graph corollary. The [Palomar entry](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) covers the earlier asymptotic result. A complete Lean proof of either explicit threshold remains open.

**Start with [the final step](DESCENSO96.md)** for the obstruction at 96. For the proof in order, follow the table below. The notes are in Spanish. The code, rational data, and [verification log](verification.txt) accompany them. This directory documents work in progress and can change. Cite a commit for a fixed version. The [preprint snapshot](https://github.com/jtraverso/tuza-bipartization/tree/v1.0) is preserved separately.

## Investigación en curso

El problema consiste en encontrar un corte con a lo sumo $2r$ aristas internas. Al añadir vértices aislados conservamos $e,r,b$. Por eso podemos trabajar en el mayor orden que aún cumple la hipótesis de densidad. Para un empaquetamiento máximo, las aristas libres forman un grafo sin triángulos. El método de aperturas de Hicks permite incorporar aristas de ciertos triángulos al grafo libre. La información sobre qué aperturas se hicieron en cada etapa limita los cortes y los empaquetamientos que pueden coexistir.

| Orden suficiente | Demostración y datos |
|---:|---|
| 300 | [Primera reducción y dependencias externas](DESCENSO300.md) · [17 intervalos](trescientos.json) |
| 256, 240, 200 | [Precios y cuadrados condicionales](DESCENSO.md) · [verificación y pruebas de rechazo](auditoria.py) |
| 190, 180 | [Aperturas](APERTURAS.md) · [auditoría](auditar180.py) |
| 160, 128 | [Conteo de testigos por etapas](DESCENSO128.md) · [160](verificar160.py) · [128](verificar128.py) |
| 112, 110 | [Paso a 112](DESCENSO112.md) · [poda de baja densidad](PODA80.md) · [paso a 110](DESCENSO110.md) |
| 104, 102, 100 | [Paso a 104](DESCENSO104.md) · [acoplamiento de signos](DESCENSO100.md) · [verificador](verificar100.py) |
| 99, 97 | [Movimiento](MOVIMIENTO.md) · [99](DESCENSO99.md) · [ajustes](AJUSTES.md) · [97](DESCENSO97.md) |
| **96** | [Compatibilidad entre etapas](RIGIDEZ96.md) · [demostración](DESCENSO96.md) · [precios](cierre96.json) · [45 márgenes](cierre96.py) · [Certo](certo96.cert.json) |

Cada fila registra un paso de la investigación. Los problemas pendientes mencionados en las notas intermedias corresponden al momento de ese paso. La última fila usa 34 pares y 63 historias compatibles. Al proyectarlas y ampliar los intervalos quedan 45 puntos que se excluyen con el mismo certificado. El margen mínimo exacto es $11619068999117752070323/14454000000000000000000>4/5$.

## Órdenes abiertos y resultados parciales

- **95.** [Dominio y prueba](FRONTERA95.md). Tras la [cota entera](ENTERO95.md), el [recuento de etiquetas repetidas](COINCIDENCIAS95.md) prueba que basta $e-r\ge2235$. La [optimización por perfil](TANGENCIA95.md) deja 672 historias y 135 pares en dos niveles. Su realizabilidad sigue abierta.
- **Hasta 15.** [Hasta 13](EXTREMO13.md) · [14](EXTREMO14.md) · [15](EXTREMO15.md). Las notas indican cómo obtener los catálogos externos y repetir las comprobaciones. Estas ejecuciones históricas se documentan aparte de la reproducción del descenso.
- **16–20.** [Primer filtro](VENTANA20.md) · [caso de cuatro triángulos para todo orden desde 16](CUATRO.md) · [certificado escalar](certo16.cert.json). En 16, la [comprobación para cinco, seis y siete](CINCO16.md) parte de orden diez y prescinde de la [hipótesis histórica H15](SEIS16.md). La [reserva de triángulos](OCHO16.md) cubre $r=8,9$ y $r=10$ con $e\ge74$ sin H15. El [recuento](perfiles_reserva16.py) deja 154 pares antes de H15 y 151 después. Ambos recorridos empiezan en $r=10$, con 71, 72 o 73 aristas. La transferencia a 17–20 se detalla por banda.
- Siguen abiertos los órdenes **16 a 95** en general. La cota de 96 es suficiente. Su demostración es independiente de H15.

## Reproducción

Ejecutar desde este directorio. Python 3.11 o posterior basta para los controles racionales. La primera orden trabaja en una copia temporal y puede tardar varios minutos. Los mensajes REJECTED corresponden a alteraciones deliberadas de los datos. La última línea de [la ejecución registrada](verification.txt) confirma la aceptación de los datos originales.

~~~console
python -B replay.py
python -B -O paso95.py
python -B entero95.py
python -B coincidencias95.py
python -B auditar_coincidencias95.py
python -B tangencia95.py
python -B auditar_tangencia95.py
python -B cuatro.py
python -B perfiles16.py
python -B perfiles_reserva16.py
~~~

Para repetir el cálculo de coste doce desde los 12 005 168 grafos de orden diez, seguir [las instrucciones del lema](OCHO16.md#verificación-del-lema). El [registro completo](cap8-record.txt) identifica los recuentos por nivel. El [cálculo conjunto](CINCO16.md#reproducción) usa el mismo catálogo y un [registro propio](fast57-record.txt).

Para reconstruir las extensiones del catálogo H15 se necesitan GCC, G++ y unos 2 GB de espacio temporal. El programa vuelve a generar los testigos, verifica su dominio y calcula nuevos cortes.

~~~console
python -B replay16.py
~~~

Dos de los controles adicionales de Certo 0.40.0 utilizan [la especificación para 96](certo96.py) y [la de 16–20](certo16.py).

~~~console
certo verify certo96.cert.json --spec certo96.py --complete
certo verify certo16.cert.json --spec certo16.py --complete
certo verify certo95.cert.json --spec certo95.py --complete
certo verify certo_parejas95.cert.json --spec certo_parejas95.py --complete
~~~

El [control para 95](certo95.py) verifica una desigualdad polinómica en todo el intervalo de tangentes. Las especificaciones de 96 y 16–20 colocan las holguras, descontada una reserva, en los coeficientes de Bernstein de un polinomio. Certo verifica la no negatividad de ese polinomio. Para comprobar cada desigualdad por separado se comparan directamente las fracciones en [cierre96.py](cierre96.py) y los enteros en [cuatro.py](cuatro.py). La no negatividad de un polinomio por sí sola no implica la de todos sus coeficientes. La cobertura de los dominios y los argumentos combinatorios requieren los pasos indicados en cada nota. Los archivos Lean adjuntos tratan lemas auxiliares.

[Huellas SHA-256 de esta carpeta](SHA256SUMS.txt) · [Manuscrito y documentación de la edición original](../README.md)
