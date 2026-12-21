# Orden 15 por compensación de las extensiones

Para todo grafo simple $J$ de orden 15, con $e=e(J)$, $r=\nu_3(J)$, $b=e-\operatorname{MaxCut}(J)$, se cumple
$$
 e-r>52 \ \Longrightarrow\ b\le 2r.
$$
Esta comprobación computacional y [el resultado anterior](EXTREMO14.md) cubren todos los órdenes hasta 15. Usamos el [catálogo de McKay](https://users.cecs.anu.edu.au/~bdm/data/graphs.html) de orden 10 como entrada externa. La extrapolación a partir de una muestra de ese catálogo no forma parte de la prueba.

## Generación

Eliminamos cinco veces un vértice de grado mínimo. Entre los empatados minimizamos el número de vecinos de grado mínimo y, si persiste el empate, el número de triángulos que contienen el vértice. Cualquier grafo admite al menos una historia. Tras identificar el núcleo con su representante de orden 10, toda historia se puede invertir transportando sus vecindarios por el isomorfismo.

Si el núcleo actual de orden $h$ tiene $E$ aristas y grado mínimo $\delta$, el grado insertado $d$ es a lo sumo $\delta+1$. Cuando vale $\delta+1$ todos los vértices mínimos son obligatorios, lo cual requiere a lo sumo $d$ de ellos. En cualquier caso $d(h-1)\le2E$ pues los grados de los vértices antiguos suman $2E+d$ y cada uno debe alcanzar $d$. Se prueban todos los vecindarios compatibles. Empatan con el recién llegado los obligatorios y los antiguos de grado $d$ fuera del vecindario. Para cada empate comparamos los dos criterios secundarios en el grafo ampliado. La suma de los grados en el vecindario cuenta dos veces los triángulos.

## Anticipar el ahorro de los bloques

Para cada primer grado permitido enumeramos todas las sucesiones de grados hasta 15 sujetas a las cotas anteriores de suma y crecimiento en una unidad. En las inserciones futuras basta usar el grado recién insertado como cota del mínimo. Para cada sucesión partimos los vértices nuevos en tramos máximos en que el grado sube en uno en cada paso. Cada tramo es un clique. En efecto, en cada nueva subida, los anteriores de ese tramo deben ganar una arista para seguir teniendo grado al menos el del último. Por inducción todos llegan exactamente a ese grado.

Si al insertar el último del tramo había $j$ vértices y su grado es $z$, cada vértice de ese tramo ve al menos $t=z-(j-h)$ vértices del núcleo inicial. El mismo valor de $t$ se obtiene en todos los pasos del tramo. Usamos el máximo de las garantías de [BLOQUES, §3](BLOQUES.md) para su tamaño y $t$. Ninguna utiliza aristas internas del núcleo. Los tramos distintos tampoco se disputan aristas porque solo emplean pares propios y radios al núcleo inicial. Sea $p$ la suma de sus garantías. El programa actualiza la contribución del último tramo por diferencias sucesivas.

Sea $g$ un tamaño de empaquetamiento alcanzable y $B$ el coste de un corte del núcleo. Para cada tope del primer grado guardamos por separado los máximos
$$
 E_*=\max\left(\sum_i d_i-p\right),\qquad
 L_*=\max\left(\sum_i\lfloor d_i/2\rfloor-2p\right)
$$
entre todas las sucesiones con primer grado a lo sumo ese tope. Usar cero como cota adicional solo amplía los máximos. A cada continuación le corresponden un empaquetamiento de tamaño al menos $g+p$ y un corte de coste a lo sumo $B+\sum_i\lfloor d_i/2\rfloor$ por inserción en el lado más barato. Por eso se termina una rama si
$$
 E+E_*-52\le g\quad\text{o bien}\quad B+L_*\le 2g .
$$

Si fijamos el primer vecindario, un matching de aristas libres en él proporciona triángulos adicionales por el nuevo vértice. Se suman solo al testigo que dejó libres esas aristas. Se combina por máximo con otros testigos. **La previsión se recalcula ahora con núcleo de orden $h+1$** para impedir que los radios consumidos se cobren por segunda vez. Un prototipo que no imponía esta separación fue descartado. La tabla final admite todos los valores de la cota de vecinos comunes hasta 15.

El cálculo de cortes y empaquetamientos sigue [el de orden 14](EXTREMO14.md). Un límite de 2 000 llamadas para buscar un empaquetamiento en nodos intermedios solo permite perder podas. Si no se alcanza el objetivo se conserva un testigo anterior o se continúa ramificando. A orden 15 no hay límite.

## Ejecución íntegra

| Orden | Visitas | Con ramificación |
|---:|---:|---:|
| 10 | 12 005 168 | 406 531 |
| 11 | 24 441 893 | 11 540 988 |
| 12 | 912 577 045 | 5 660 867 |
| 13 | 40 790 954 | 73 641 |
| 14 | 27 998 | 24 525 |
| 15 | 0 | 0 |

Se probaron 1 400 015 313 extensiones después de los desempates y antes de la poda con el vecindario fijado. Son historias, no clases de isomorfismo. Todas se descartaron sin necesidad de llamar recursivamente al nivel 15. Se procesaron 480 lotes disjuntos, sin salto, en 1 015,8 segundos. El controlador comprueba la huella de [catalogue.json](catalogue.json), la longitud de cada registro, la cantidad total y las visitas de cada lote.

~~~powershell
python small_orders.py --fetch --hashes
$l=lean +leanprover/lean4:v4.35.0 --print-prefix
& "$l\bin\clang.exe" -O3 -march=native -ffreestanding -nostdlib -shared '-Wl,--entry,entry' blocks15.c -o blocks15.dll
python -u blocks15.py 10 15 10
~~~

En Linux la orden de compilación correspondiente es `cc -O3 -march=native -shared -fPIC blocks15.c -o blocks15.so`. Consulte [el código](blocks15.c) y [el controlador](blocks15.py). El último 10 indica procesos. No añadir un cuarto entero mayor que uno, reservado a los ensayos. La salida final fue

~~~text
PASS 10 15 1 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 12005168, 24441893, 912577045, 40790954, 27998, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 406531, 11540988, 5660867, 73641, 24525, 0, 1400015313]
~~~

Clang se tomó de la distribución de Lean. El resultado depende de la exhaustividad del catálogo y de la implementación, sin formalización en Lean.
