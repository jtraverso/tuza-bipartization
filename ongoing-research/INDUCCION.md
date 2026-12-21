# Inducción compensada por cortes y paridad

Sea $J$ un grafo simple, $e=e(J)$, $r=\nu_3(J)$, $m=e-r$, $b=e-\operatorname{MaxCut}(J)$ y $T_n=\lfloor n(n-1)/4\rfloor$. Buscamos excluir $m>T_n$, $b>2r$. En esta nota elegimos un contraejemplo de **orden mínimo**. La elección difiere de la de orden máximo después de añadir aislados en [el argumento de densidades](DESCENSO100.md). No se presuponen ambas propiedades a la vez.

## 1. Una desigualdad para el bloque completo

Quitamos un conjunto no vacío $X$ de vértices y las $L$ aristas que lo tocan. Reservamos $p$ triángulos disjuntos en aristas, todos ellos incidentes con $X$. Quitamos también el conjunto $F$ de sus aristas fuera de $X$, de tamaño $c$. En el grafo restante $H$ añadimos $z$ pares ausentes $D$, disjuntos de $F$, para formar $H'$. Sea $\lambda$ una cota superior del número de triángulos disjuntos en aristas que usan al menos una arista de $D$ en $H'$. En particular, $\lambda=0$ si la inserción conjunta no crea triángulos.

Para un corte $\chi$ de los vértices restantes, sea $i_\chi(U)$ el número de aristas internas de $U$. Escribamos $l(\chi)$ para el mínimo número de aristas internas incidentes con $X$ al extender $\chi$. Basta que
$$
 m-L-c+z+p-\lambda>T_{n-|X|},
 \qquad
 l(\chi)+i_\chi(F)-i_\chi(D)\le 2(p-\lambda)
$$
para todo corte óptimo de $H'$. Comprobarlo en todos los cortes evita tener que identificar los óptimos.

En efecto, de un empaquetamiento máximo de $H'$ se descartan a lo sumo $\lambda$ triángulos y se añaden los $p$ reservados. Así $r(H')\le r-p+\lambda$. La primera desigualdad implica $e(H')-r(H')>T_{n-|X|}$. Por minimalidad $b(H')\le2r(H')$. Al extender un corte óptimo se pagan exactamente $l(\chi)+i_\chi(F)-i_\chi(D)$ aristas adicionales, lo que da $b\le2r$. Incluso basta un solo corte óptimo que cumpla la segunda desigualdad. Aquí se conserva el descuento de cada arista añadida en el mismo corte en que se repone el bloque.

## 2. Defecto dos en un vecindario

Sea $d(v)=2k+2$. En $J[N(v)]$ elijamos un matching $M$ de tamaño $k$, con $a,b_0$ sin emparejar. Reservamos los $k$ triángulos por $v$ con bases $M$. Ahora $H=J-v-M$. Supongamos que se pueden añadir en $H$ las aristas ausentes de un camino simple de $a$ a $b_0$ de longitud $z$ **de la misma paridad que $k$**, disjuntas de $M$, sin crear triángulos en conjunto. Si
$$
 m-(2k+2)+z>T_{n-1},
$$
el vértice es reducible.

En un corte de $H'$ sean $q$ las parejas de $M$ separadas. Situar $v$ en el lado más barato cuesta a lo sumo $k+1$ y restaurar $M$ cuesta $k-q$. Solo se puede superar $2k$ si $q=0$ y hay exactamente $k+1$ vecinos en cada lado. En este caso las parejas aportan un número par a cada lado. Si $k$ es impar, $a,b_0$ están en el mismo lado. Si $k$ es par, están separados. En ambos casos un camino de longitud congruente con $k$ módulo dos no puede tener todas sus aristas cruzadas. Por ello $i_\chi(D)\ge1$ precisamente cuando se necesita. El criterio del §1 se aplica con $p=c=k$ y $\lambda=0$.

Para $k$ impar basta la arista $ab_0$ si es ausente y no hay vecino común en $H$. Para $k$ par basta un camino nuevo de longitud dos si las inserciones son admisibles. El criterio no exige que $M$ sea máximo. No basta comprobar cada arista nueva sobre el grafo original por separado.

**Ejemplo.** En un clique de 21 vértices elegimos $c,d$ y otros cuatro vértices distintos. Añadimos $a,b_0,v$. Conectamos $a$ a los dos primeros de esos cuatro vértices y $b_0$ a los otros dos. Conectamos $v$ exactamente a $a,b_0,c,d$. Hay 218 aristas y $m\ge218-\lfloor218/3\rfloor=146>138=T_{24}$. En $N(v)$ solo está la arista $cd$. El criterio de matching de tamaño dos falla. En $H$ podemos añadir $ab_0$ y $146-4+1>126=T_{23}$. El argumento de paridad sí permite el paso.

## 3. Qué exige un contraejemplo mínimo

Incluso sin camino, si $m-d(v)>T_{n-1}$ en la configuración del §2, se tiene
$$
 2r+1\le b(J)\le b(H)+2k+1\le2r(H)+2k+1\le2r+1.
$$
Todas las desigualdades son igualdades. En particular, **cada** corte óptimo de $H$ debe dejar las parejas sin separar y repartir los vecinos por mitades. Esto vale para cada elección de $M$. Además, cada vecino de $v$ tiene estrictamente más vecinos cruzados que internos en todo corte óptimo de $H$. En caso de empate, moverlo produciría otro óptimo que rompe el equilibrio. En cualquier corte óptimo de $H$, cada pareja de sitios de un mismo lado que sean vecinos de $v$ queda así sujeta a restricciones simultáneas.

En general, si el grado es $2k+s$ y $|M|=k$, el coste adicional tras restar $2k$ es
$$
 \lfloor s/2\rfloor-q-\big(\lfloor(2k+s)/2\rfloor-l(\chi)\big)-i_\chi(D).
$$
Con $\lambda=0$ basta, por ejemplo, encontrar $\lfloor s/2\rfloor$ ciclos disjuntos en aristas en $M\cup D$, cada uno con un número impar de aristas de $D$, y satisfacer la condición de densidad. Cada ciclo necesita una pareja de $M$ cruzada o una arista de $D$ interna, pues todo corte cruza un ciclo un número par de veces. Es una condición suficiente que no presupone que existan esos ciclos.

## 4. Rigidez de los empaquetamientos en la igualdad

Se puede relajar la condición de inserción del §1. Basta que $r(H')-r(H)\le\lambda$, pues $r(H)\le r-p$. En particular, si la inserción no aumenta el número máximo de triángulos disjuntos, se toma $\lambda=0$ aun cuando haya triángulos nuevos. El siguiente argumento convierte esta observación en una restricción necesaria que no presupone conocer $r(H')$.

Sea $H$ cualquier grafo de orden menor que el contraejemplo mínimo, con $e(H)-r(H)>T_{|H|}$ y $b(H)=2r(H)$, como en el §3. Si un conjunto $D$ de pares ausentes no puede cruzar íntegramente en ningún corte óptimo de $H$, entonces
$
 r(H+D)>r(H).
$
En efecto, si no aumenta, la hipótesis de densidad sigue siendo válida en $H+D$. La inducción da $b(H+D)\le 2r(H)=b(H)$. Todo corte óptimo de $H+D$ tendría que ser óptimo en $H$ y cruzar $D$ íntegramente, contradicción. Aquí se permite también que $D$ contenga bases retiradas, pues solo estamos aplicando la hipótesis inductiva al grafo menor.

**Corolarios para el §3.**

* Si un par ausente $xy$ queda unido en cada corte óptimo de $H$, al reponerlo se gana exactamente un triángulo. Al retirar el triángulo que usa $xy$ de un empaquetamiento máximo de $H+xy$ se obtiene un máximo de $H$ en cuyo residuo $x,y$ tienen un vecino común. Esto se aplica a cada una de las $k$ bases de $M$ y, si $k$ es impar y $ab_0$ es ausente, también a ese par. El máximo puede depender del par.
* Si $k$ es par y $ab_0$ es ausente, todo vértice de $H$ queda a distancia a lo sumo dos de $a$ o de $b_0$. Si algún $w$ quedara más lejos de ambos, las dos aristas $aw,wb_0$ serían ausentes y su inserción conjunta no crearía ningún triángulo. Sin embargo, no pueden cruzar ambas en un corte óptimo, pues $a,b_0$ están separados en cada uno. Esto contradice el resultado anterior.
* Cada arista de $H$ puede omitirse en algún empaquetamiento máximo de $H$. De lo contrario, al suprimirla bajaría $r(H)$ en uno, se conservaría $e(H)-r(H)$ y el coste mínimo de corte solo podría bajar en una unidad. El grafo menor sin esa arista violaría la hipótesis inductiva.

Si se toma $M$ máximo con defecto dos, la ausencia de $ab_0$ es automática. Estas condiciones se deducen para $m-d(v)>T_{n-1}$. No se extrapolan al borde en que la inserción es necesaria incluso para recuperar la densidad.

[paridad.py](paridad.py) comprueba las distribuciones de parejas y extremos para $0\le k\le48$ y detecta una violación de la estimación de coste al invertir la paridad para cada $k$. La demostración del §2 vale para todo $k$. Falta demostrar reducibilidad o una contradicción estructural para los grafos que sobreviven. Esta nota no prueba la implicación en todos los órdenes.
