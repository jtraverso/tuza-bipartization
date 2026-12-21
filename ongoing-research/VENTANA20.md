# Del orden 15 a los órdenes 16–20 sin enumerar grafos

Sea $J$ simple de orden $n$, $e=e(J)$, $r=\nu_3(J)$, $b=e-\operatorname{MaxCut}(J)$, $T_n=\lfloor n(n-1)/4\rfloor$. Buscamos descartar $e-r>T_n$ y $b>2r$. La [prueba hasta 15](EXTREMO15.md) sirve de base para el cálculo de la segunda sección. El primer argumento es independiente de ese catálogo y de los archivos de capacidad seis.

## 1. Un lema para la parte libre de un empaquetamiento

**Proposición.** Sea $n\ge16$, $M=\lfloor(n-1)^2/4\rfloor$. Si $h=e-3r\ge M-1$, entonces $b\le\max(2r,r+3)$. Si $h=M+1$ se tiene $b\le r+1$, y si $h>M+1$ se tiene $b\le r$.

**Corolario.** Para $16\le n\le20$, la implicación se cumple siempre que $r\le3$, o bien $r\ge3$ y $e\ge M+3r-1$. En efecto, para $r=0,1,2,3$ usamos $h\ge T_n+1-2r$. Los valores de $T_n-M$ son $4,4,4,4,5$. En particular, para $r=4$ solo quedan las dos primeras cantidades de aristas de la banda en los órdenes 16 a 19 y la primera en 20.

**Prueba.** Fijamos un empaquetamiento máximo y llamamos $H$ al grafo con las $h$ aristas libres. No tiene triángulos. Para un triángulo empaquetado, si dos lados distintos tienen vecinos comunes por aristas de $H$, los dos testigos necesariamente coinciden. En caso contrario sustituiríamos el triángulo por dos. En particular, si dos vértices distintos ven dos vértices del triángulo por aristas libres, ambos ven exactamente la misma pareja y ningún testigo puede ver otra pareja.

### El corte de H

Si $H$ no es bipartito, tomamos un ciclo impar más corto de longitud $k\ge5$. No tiene cuerdas. Cada vértice exterior tiene a lo sumo dos vecinos en el ciclo. Con tres o más habría un intervalo impar entre vecinos consecutivos de longitud a lo sumo $k-4$, pues los otros dos intervalos miden al menos dos cada uno. Se formaría un ciclo impar más corto. Por Mantel,
$$
 h\le k+2(n-k)+\lfloor(n-k)^2/4\rfloor .
$$
Para $k=5$ el resultado es $M+1$ y para $k\ge7$ es menor que $M-1$ (la expresión decrece y basta sustituir 7). Por tanto solo cabe $k=5$. Esta misma cuenta da el máximo $M+1$ para grafos sin triángulos no bipartitos también en los órdenes auxiliares de al menos 11.

Fuera del ciclo quedan $p=n-5\ge11$ vértices con al menos $\lfloor p^2/4\rfloor-2$ aristas. Forman un grafo bipartito, pues este límite supera $\lfloor(p-1)^2/4\rfloor+1$. En su bipartición $X,Y$ ambas partes tienen tamaño al menos cuatro. El número de pares ausentes entre ellas más la suma de los defectos respecto de dos vecinos en el ciclo es a lo sumo dos. Podemos elegir en cada parte un vértice sin defecto y sin pares ausentes hacia la otra parte.

Los dos pares del ciclo vistos por esos vértices son disjuntos e independientes. Situamos cada par frente a la parte que lo ve. No hay errores en estos cuatro vértices hacia el exterior, por ausencia de triángulos y por la elección de los dos vértices. El quinto vértice forma una sola arista interna en el ciclo en cualquiera de las dos posiciones, pues sus vecinos están en pares distintos. Si tiene $i,j$ vecinos en $X,Y$, entonces $ij\le2$ por los pares ausentes. Elegimos la posición que cuesta $\min(i,j)\le1$ aristas exteriores. En igualdad $h=M+1$ no falta ningún par y este coste es cero.

En consecuencia el mínimo coste $c=b(H)$ es a lo sumo dos, a lo sumo uno si $h=M+1$ y cero si $h>M+1$.

### Un vértice que puede cambiar de lado

Fijamos un corte óptimo de $H$. Cada triángulo empaquetado añade uno al coste, más dos si es monocromático. Si no hay ninguno monocromático ya terminamos. En caso contrario tomamos uno en la primera parte. Escribamos $a+1,b'$ para los tamaños de las partes. Hay al menos dos vértices de la segunda parte que ven por aristas libres al menos dos vértices del triángulo. De lo contrario el número de aristas libres cruzadas sería a lo sumo
$$
 (a-1)b'+2\le \lfloor(n-2)^2/4\rfloor+2<M-3\le h-c .
$$
Aquí, con un único testigo excepcional, este puede ver hasta tres vértices. Por la observación inicial los dos testigos ven una misma pareja. Denotemos por $x$ el tercer vértice del triángulo y por $d$ su grado libre cruzado. Cada vecino libre de $x$ del otro lado pierde las dos aristas hacia la pareja. Por tanto
$$
 h-c\le ab'-d\le M-d,\qquad d\le c+M-h\le3 .
$$
Si $h\ge M+1$, el único caso posible sería $c=1,d=0$. Lo excluimos enseguida.

Al quitar $x$ quedan al menos $h-c-d\ge M-6>\lfloor(n-2)^2/4\rfloor$ aristas libres cruzadas. En este corte de $H-x$ no hay aristas internas. De haber una, sus extremos tendrían vecindarios cruzados disjuntos y se perdería una columna o fila entera en la cuenta, quedando a lo sumo $\lfloor(n-2)^2/4\rfloor$ aristas cruzadas. Tampoco puede haber un triángulo empaquetado monocromático que evite $x$. Si cada vértice opuesto ve a lo sumo dos de los tres, se obtiene la misma pérdida. Si uno ve los tres, los demás ven a lo sumo uno y la cuenta baja a $\lfloor(n-3)^2/4\rfloor+2$. Así las $c$ aristas internas de $H$ tocan $x$. La optimalidad da $c\le d$, lo que excluye el caso $c=1,d=0$.

Quedan dos cortes según el lado de $x$. Si $c+d\le1$, el coste sumado en $J$ es a lo sumo $c+d+4r$, pues cada triángulo puede ser monocromático en a lo sumo un corte. El mejor de ambos cuesta a lo sumo $2r$ por integralidad.

Si $c+d\ge2$, al cambiar $x$ de lado no puede aparecer un triángulo monocromático $xyz$. Para verlo, llamemos $A,B$ a las partes sin $x$, de tamaños $a,b'$ con $y,z\in B$. Ambos tamaños son al menos cinco por $ab'\ge M-6$. En el rectángulo $A\times B$ faltan a lo sumo
$$
 M-h+c+d\le1+c+d
$$
aristas libres. Ya faltan $2d$ en las columnas de los vecinos libres de $x$ en $B$, disjuntas de las columnas de $y,z$ porque $xy,xz$ están empaquetadas. Si al menos dos vértices de $A$ ven a $y,z$ simultáneamente, los $c$ vecinos libres de $x$ en $A$ pierden las dos aristas hacia ellos. Faltarían $2d+2c>1+c+d$. En otro caso faltan al menos $2d+a-1>1+c+d$, usando $d\ge c$. Ambas alternativas son imposibles. El nuevo coste es $r+d\le r+3$. Esto prueba la proposición.

## 2. Cotas por perfiles enteros

Para una capacidad $s$ calculamos cotas superiores $E(n,s)$ para las aristas y $B(n,e,s)$ para el coste de un corte cuando $\nu_3\le s$. En el barrido final usamos $s=r$.

**Promedio de empaquetamientos.** [Testigos](testigos20.json) da en cada clique de orden 3 a 20 una familia de $L_n$ triángulos disjuntos en aristas. El programa comprueba los pares físicos. Es irrelevante si las familias son óptimas. Para $q=\binom n2$, $w=q-e$, sea $S(z)$ el mínimo de la suma de cuadrados de $n$ enteros no negativos de suma $z$, obtenido igualando hasta una unidad. El número de triángulos es al menos
$$
 \max\left(0,\frac{S(2e)-ne}3,\binom n3-w(n-2)+\frac{S(2w)-2w}3\right).
$$
La segunda cota suma grados de extremos menos $n$ sobre las aristas. En la tercera restamos una vez por cada par ausente del triple y devolvemos dos tercios por cada pareja de pares ausentes. Para cero, uno, dos y tres ausencias las contribuciones son $1,0,-1/3,0$. Permutando la familia uniformemente, cada triángulo presente sobrevive en la familia con probabilidad $L_n/\binom n3$. Redondeamos hacia arriba la cuenta de triángulos y luego la esperanza del empaquetamiento.

**Eliminación.** Para grado mínimo $d$ el vecindario tiene grado mínimo al menos $2d-n$ y un matching de tamaño al menos $k=\min(\lfloor d/2\rfloor,\max(0,2d-n))$. Si un matching máximo deja dos vértices libres, cada pareja emparejada recibe a lo sumo dos incidencias desde esos dos vértices, o habría un aumento. Esto prueba la cota. Para cada $0\le j\le k$ eliminamos el vértice y $j$ parejas. El hijo tiene $e-d-j$ aristas y capacidad $s-j$ porque se pueden restaurar $j$ triángulos. Por ello
$$
 e\le E(n-1,s-j)+d+j,\quad
 b\le B(n-1,e-d-j,s-j)+j+\lfloor d/2\rfloor.
$$
La restauración paga todas las bases y sitúa el vértice en el lado más barato. Se minimiza sobre $j$ y se maximiza sobre $d$ con $nd\le2e$, descartando valores imposibles. El coste usa además el corte equilibrado, la proposición anterior y la implicación conocida hasta 15 cuando $e-s>T_n$. El valor negativo del programa identifica una rama imposible.

**Parejas no adyacentes.** Un matching máximo del complemento de tamaño $k$ deja un clique de orden $l=n-2k$, así que $L_l\le s$. Mantenemos juntas $j\ge2$ de las parejas y repartimos estos $j$ bloques de forma equilibrada. En sus $2j$ vértices hay al menos $I=\max(0,e-q+\binom{2j}2+k-j)$ aristas, pues las otras $k-j$ parejas también son ausentes. El exceso esperado de aristas cruzadas sobre internas allí es al menos $I/(j-1)$ para $j$ par e $I/j$ para $j$ impar. El clique aporta $\lfloor l/2\rfloor$ con su propio corte equilibrado. Se invierten ambos cortes independientemente y se colocan los vértices restantes por monedas independientes. Todas las demás aristas aportan cero en esperanza. Tomamos la mejor garantía en $j$ y luego la peor en $k$.

| Orden | Tras corte equilibrado | Tras $E$ | Tras $B$ | Capacidades aún posibles |
|---:|---:|---:|---:|---:|
|16|1 147|249|204|4–23|
|17|1 481|314|274|4–27|
|18|1 884|412|363|4–31|
|19|2 363|501|450|4–34|
|20|2 899|613|556|4–38|
|Total|9 774|2 089|1 847| |

La primera columna de conteos exige $3r\le e\le q$, $e-r>T_n$ y $(q-\lfloor n^2/4\rfloor)e\ge(2r+1)q$. Son pares $(r,e)$, sin ponderación por número de grafos. La última columna da los extremos. Estos perfiles son condiciones necesarias. No se afirma la existencia de ejemplos ni la resolución de un orden nuevo por abajo.

~~~console
python -O ventana20.py
python -O auditar_ventana20.py
~~~

El [programa](ventana20.py) da los intervalos exactos por capacidad. El [control](auditar_ventana20.py) coteja la recursión con los 33 867 grafos etiquetados de órdenes 1 a 6 y comprueba las comparaciones numéricas de la proposición en los cinco órdenes. El argumento matemático de la proposición no depende del ensayo.


## 3. Continuación

Véanse [el argumento de cuatro](CUATRO.md) y [la transferencia de capacidad seis](SEIS16.md).
