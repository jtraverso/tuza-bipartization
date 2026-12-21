# Inducción por bloques en los órdenes intermedios

Escribimos $T_n=\lfloor n(n-1)/4\rfloor$, $m=e(J)-r$ y $r=\nu_3(J)$. Sea $J$ un contraejemplo de orden **mínimo** a la implicación $m>T_n\Rightarrow b(J)\le 2r$, donde $b$ es el mínimo número de aristas internas de un corte. Fijamos cualquier empaquetamiento máximo $\mathcal P$ y llamamos $S$ al grafo de aristas libres. Ponemos $\rho_v=d_S(v)$. La elección de orden mínimo no supone que el orden sea máximo tras agregar aislados.

## 1. Una prueba sobre el grafo inducido por el bloque

Para $X\ne\emptyset$, $s=|X|$, sean $e_X=e(J[X])$, $C_X=\operatorname{MaxCut}(J[X])$ y $p_i$ el número de triángulos de $\mathcal P$ con exactamente $i$ vértices en $X$. Escribamos $L=\sum_{v\in X}d_J(v)-e_X$. Entonces es imposible que se cumplan juntas
$$
 L-p_2-p_3\le m-T_{n-s}-1,\qquad
 \left\lfloor\frac{\sum_{v\in X}\rho_v}{2}\right\rfloor+p_3\le C_X. \tag{1}
$$

En efecto, en el complemento de $X$ quitamos las bases de los $p_1$ triángulos. El grafo $H$ resultante tiene exactamente $p_0$ triángulos en un empaquetamiento máximo. Conservar esos $p_0$ es posible y cualquier mejora se reuniría con los $p_1+p_2+p_3$ triángulos retirados. Así
$$
 e(H)-r(H)=m-L+p_2+p_3.
$$
La primera condición da $b(H)\le 2p_0$ por inducción. Restauramos las bases pagando a lo sumo $p_1$. Tomamos un corte máximo en $J[X]$ y elegimos la más barata de sus dos orientaciones respecto al corte de $H$. Hay $2p_1+2p_2+e_S(X,\bar X)$ aristas entre ambos conjuntos, y basta pagar la mitad redondeada hacia abajo. Por tanto
$$
 b(J)-2r \le e_X-C_X-p_2-2p_3+
 \left\lfloor e_S(X,\bar X)/2\right\rfloor
 =\left\lfloor\frac{\sum_{v\in X}\rho_v}{2}\right\rfloor+p_3-C_X.
$$
En la última igualdad usamos $e_X=e(S[X])+p_2+3p_3$. Esto prueba (1). Para aplicarlo basta un corte testigo de $X$ con el coste cruzado requerido. No hay que resolver el empaquetamiento de $H$ otra vez.

## 2. Dos fronteras locales y una obstrucción de cuatro vértices

Sea $D=\lfloor(n-1)/2\rfloor$. Como $T_n-T_{n-1}\ge D$, un vértice con $d_J(v)\le D$ debe tener $\rho_v\ge2$. Si $\rho_v=2$ y sus dos vecinos libres son adyacentes en $J$, sus parejas de $\mathcal P$ por $v$ y esa última arista dan un matching perfecto del vecindario. El paso de un vértice de [la inducción anterior](INDUCCION.md) lo excluye. De hecho $S$ ya es libre de triángulos, pero aquí se excluye también una tercera arista ocupada por otro triángulo.

Sea $Z=\{v:d_J(v)\le D,\ \rho_v=2\}$. Todo ciclo de cuatro vértices de $J[Z]$ debe contener en su conjunto de vértices un triángulo de $\mathcal P$. En efecto, $L\le4D-4\le 2n-6< T_n-T_{n-4}=2n-5$, y el corte alternante cruza cuatro aristas. Sin triángulo interno, la segunda condición de (1) también se cumple. Esto excluye en particular los ciclos inducidos de longitud cuatro en $J[Z]$.

**Cota de vecinos comunes.** Dados $u,v\in Z$, consideremos sus vecinos comunes en $Z$. Retiremos, si existe, el único $w$ con $uvw\in\mathcal P$. Entre los restantes, todo par $a,b$ completa el ciclo $u,a,v,b,u$. El triángulo empaquetado exigido solo puede ser $uab$ o $vab$. Los pares del primer tipo forman un matching, pues dos no pueden utilizar la misma arista por $u$. Los del segundo tipo también. Dos matchings no cubren las tres aristas de un triángulo. Por tanto quedan a lo sumo dos vecinos comunes. El tope inicial es tres, y solo puede alcanzarse cuando $uv$ pertenece a un triángulo de $\mathcal P$ contenido en $Z$.

Si $\ell=|Z|>0$ y $e_Z=e(J[Z])$, el conteo de caminos de longitud dos y la convexidad dan
$$
 \ell\binom{2e_Z/\ell}{2}
 \le\sum_{v\in Z}\binom{d_{J[Z]}(v)}2
 \le2\binom{\ell}2+3p_3(Z)
 \le2\binom{\ell}2+e_Z,
 \qquad
 \frac{2e_Z}{\ell}\le1+\sqrt{2\ell-1}.
$$
En particular, una parte de grado bajo y defecto dos no puede inducir una familia densa a medida que crece. La cota es necesaria para cada máximo, sin fijar de antemano cuál se utiliza.

## 3. Una segunda forma de compensar para construir extensiones

Esta versión se usa en el [código de orden 15](blocks15.c). Es independiente de la minimalidad. Sea $H$ un núcleo de orden $h$. Si $s$ vértices externos forman un clique y cada uno tiene al menos $t$ vecinos en $H$, podemos reservar triángulos cuyas bases sean pares del clique y cuyos terceros vértices sean distintos en el núcleo. El número garantizado es al menos
$$
 P=\min\left\{\binom s2,\ \min_{2\le w\le s}
 \left[\sum_{j=0}^{w-1}\binom{\lfloor(s+j)/w\rfloor}{2}
 +\max\left(0,\left\lceil\frac{wt-h}{w-1}\right\rceil\right)\right]\right\}.
$$
Para $s=1$ tomamos cero. En el grafo bipartito de pares frente a posibles terceros vértices, fijemos un subconjunto no vacío de pares $U$. Su número de clique $w$ es al menos dos. Turán garantiza que el primer sumando acota por debajo los pares fuera de $U$. En un clique de tamaño $w$ de $U$ hay al menos $wt$ incidencias hacia el núcleo. Cada vértice que no vea dos extremos aporta a lo sumo una, los demás a lo sumo $w$. Así el segundo sumando acota por debajo la unión de listas de $U$. La fórmula de deficiencia de Hall, incluyendo $U=\emptyset$, da la afirmación.

Se puede tomar el máximo con otras garantías. Si $c=\max(0,2t-h)$, cada lista tiene al menos $c$ elementos. Con $c\ge1$ se realizan las bases de un matching, con $c\ge2$ las de un camino hamiltoniano, y con $c\ge2s-3$ todas, eligiendo sucesivamente un color distinto de los usados en bases incidentes. Dentro del clique siempre caben un triángulo para $s\ge3$ y dos para $s\ge5$. Se toma el máximo entre estas construcciones, nunca su suma sobre el mismo bloque.

**Uso en el intervalo pendiente.** Se puede empezar por buscar los bloques de (1) en el grafo libre de un máximo, en especial ciclos y subconjuntos de grado libre pequeño. Para historias de inserción con núcleos ya resueltos se puede usar la segunda forma sin conocer un máximo global. Ambas pruebas respetan las aristas físicas. No se ha probado aún que cada grafo admita un bloque suficiente.
