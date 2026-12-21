# Poda por pares y control de la zona baja desde 80

Sea $J$ un grafo simple de orden $n$ con $e$ aristas, sea $r$ el máximo número de triángulos disjuntos en aristas y sea $b$ el mínimo número de aristas internas de un corte. Suponemos $2(e-r)>\binom n2$.

**Proposición.** Se tiene $b\le2r$ en cada uno de los siguientes casos, sin necesidad de añadir vértices aislados.

* $80\le n\le95$ y $r/n^2\le 0.0062$.
* $96\le n\le111$ y $r/n^2\le 0.0065$.

## 1. Una apertura y un núcleo

Fijamos el empaquetamiento máximo. Sus aristas complementarias forman un grafo $S_0$ sin triángulos, con al menos $E=\lfloor n(n-1)/4\rfloor+1-2r$ aristas. Usamos la poda de [DESCENSO112, §2](DESCENSO112.md) con este valor de $E$. Si $k$ vértices se retiraron con topes sucesivos $D_i$, ponemos $m=n-k$, $E_k=E-\sum_iD_i$. El núcleo $H$ tiene al menos $E_k$ aristas. El programa verifica los requisitos de restauración de la bipartición de [DESCENSO128, §6](DESCENSO128.md). Por tanto $H$ es bipartito y conexo, cada par del mismo lado tiene al menos cuatro vecinos comunes y el lado mayor tiene tamaño a lo sumo $a=\lfloor(m+\sqrt{m^2-4E_k})/2\rfloor$.

En cada triángulo del empaquetamiento que tenga un lado con cuatro o más vecinos comunes en $S_0$, reservamos ese lado como cierre y añadimos los otros dos lados a $S_0$ para formar $S'$. Por el lema 4.2 de Hicks, en la especialización sin cambios de representante de [DESCENSO128, §2](DESCENSO128.md), $S'$ sigue libre de triángulos. No puede añadir una arista interna del núcleo. Todo triángulo intacto tiene como máximo un vértice en cada lado del núcleo.

Para un retirado $i$, sean $s_i\le t_i$ sus números de vecinos por $S'$ en los dos lados del núcleo. Lo situamos en el lado donde tiene $s_i$ vecinos, desempatando de cualquier manera. Escribimos $M$ para el número de pares cruzados ausentes de $H$, $c_i$ para el número de vecinos de $i$ en el núcleo por $S_0$, $g_i=D_i-c_i\ge0$ y $E_0$ para el número de aristas de $S_0$ entre retirados. Si $B=\lfloor m^2/4\rfloor-E_k$, entonces

$$
 0\le M\le B,\qquad
 \sum_i g_i\le B-M+E_0=:G.
$$

En efecto, las eliminaciones pierden a lo sumo $\sum_iD_i$ aristas, y $e(S_0)=e(H)+\sum_i c_i+E_0$. El pago individual de [DESCENSO112, §2](DESCENSO112.md) da $D_i(2s_i-g_i)\le4M$, pues $s_it_i\le M$ y $g_i\ge D_i-s_i-t_i$. Así, con $z=\lfloor\sqrt M\rfloor$,

$$
 \sum_i s_i\le C:=\min\left(kz,\left\lfloor\frac{G+M\sum_i4/D_i}{2}\right\rfloor\right).
$$

## 2. Los pares que generan un sobrecoste

Cargamos a cada triángulo abierto una unidad para su cierre y a cada intacto una unidad para una arista interna. El sobrecoste $W$ cuenta aristas internas de $S'$ entre retirados y dos unidades por cada triángulo intacto monocromático. En este último elegimos un par de sus vértices retirados, que existe por la propiedad del núcleo. El grafo $P$ sobre los retirados consta de estos pares y de las aristas internas de $S'$ entre retirados. Todos son distintos porque los triángulos intactos son disjuntos en aristas y no tienen aristas en $S'$. Con $p=\binom{k}{2}$ se sigue

$$
 b\le r+C+W,\qquad W\le\min(2e(P),e(P)+p-E_0).
$$

La segunda unidad de cualquier par exige que sea ajeno a $S_0$. En particular $W\le2p-E_0$.

Si $i,j$ son adyacentes en $P$, están en el mismo lado. Sus vecindarios en el lado opuesto del núcleo por $S_0$ tienen intersección de tamaño a lo sumo tres. Para una arista de $S'$ la intersección es vacía. Para un par de un triángulo intacto, cuatro vecinos comunes habrían obligado a abrirlo.

Supongamos que $P$ contiene un clique de orden $u\ge2$. Los $u$ vértices están en el mismo lado. Cada uno ve por $S_0$ al menos $D_i-g_i-s_i$ vértices del lado opuesto del núcleo. Sumando sobre el clique y restando las intersecciones por pares, la unión de estos vecindarios tiene tamaño al menos

$$
 \sum_{i=1}^u D_{(i)} - G-\min(uz,C) - 3\binom u2,
$$

donde $D_{(i)}$ son los topes en orden creciente. Si este valor excede $a$, el clique es imposible. Por Turán, con $h=u-1$,

$$
 e(P)\le K=p-\sum_{j=0}^{h-1}\binom{\lfloor(k+j)/h\rfloor}{2}.
$$

Si ningún $u$ sirve tomamos $K=p$. El control final para $k\ge2$ es $C+\min(2K,K+p-E_0)\le r$. Para $k=0$ no hay sobrecoste. Para $k=1$ basta $C\le r$, salvo cuando $8r<n-5$, en cuyo caso $S'$ es bipartito por la cota del ciclo impar de [DESCENSO128, §5](DESCENSO128.md), y su corte da $b\le r$.

## 3. Comprobación finita

Ejecute `python -O poda80.py`. [El verificador](poda80.py) recorre cada entero $r$ del intervalo y todos los estados de las dos podas. Recorre $0\le M\le B$ y $0\le E_0\le p$ cuando hace falta. La primera comparación rápida sustituye $E_0$ por $p$ al acotar $C$ y usa $W\le2p$. La segunda utiliza $W\le2p-E_0$. En los demás casos aplica el argumento de Turán. Para la suma de recíprocos usa el producto entero de los topes como denominador común.

| Órdenes | Pares $(n,r)$ | Estados de la segunda poda | Mayor $k$ |
|---|---:|---:|---:|
| 80–95 | 768 | 22 160 | 8 |
| 96–111 | 1 125 | 43 702 | 10 |

Los cálculos son sobre parámetros enteros. No se enumeran grafos. Esta proposición por sí sola no da un umbral universal de 80 o de 96.
