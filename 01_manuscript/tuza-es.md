# Empaquetamiento de triángulos y una cota explícita de bipartización

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · 20 de diciembre de 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](tuza-es.pdf) · [LaTeX](tuza-es.tex) · [Repositorio](../README.md)

## Resumen

Sea $r=\nu_3(J)$ el máximo número de triángulos disjuntos en aristas de un grafo simple $J$ de orden $n$. Si $2e(J)\ge\binom n2+2r+1$ y $n\ge1\,153$, se puede hacer bipartito a $J$ eliminando a lo sumo $2r$ aristas. Primero damos la prueba asintótica, que usa intercambios de triángulos, la cota de corte de Norin–Sun y el teorema de empaquetamiento de Haxell–Rödl. La cota explícita usa una restricción sobre un contraejemplo de orden máximo y certificados racionales en nueve posiciones. El mismo argumento de corte da la desigualdad de Tuza para grafos split con una clique especificada de tamaño al menos $1\,153$. El resultado asintótico se verificó en Lean. La cota explícita se apoya en la demostración escrita y en certificados exactos.

**2020 MSC.** 05C70, 05C35, 05C15.  
**Palabras clave.** empaquetamiento de triángulos, bipartización, grafos split, conjetura de Tuza.

## 1. Cobertura de triángulos y bipartización

Sea $G$ un grafo simple finito. Escribimos $\nu_3(G)$ para el máximo número de triángulos disjuntos en aristas y $\tau_3(G)$ para el mínimo número de aristas que intersectan todos los triángulos. Tuza [5] conjeturó que $\tau_3(G)\le2\nu_3(G)$. Una partición split $K\sqcup I$ consta de una clique $K$ y un conjunto independiente $I$.

Sea $b(J)$ el mínimo número de aristas que hay que eliminar para hacer bipartito a $J$. Equivalentemente, $b(J)$ es el mínimo número de aristas internas de una bipartición de $V(J)$. Escribimos $e(J)=|E(J)|$.

**Teorema 1 (cliques grandes).** Existe un entero $N_0$ tal que todo grafo split con una clique especificada de tamaño al menos $N_0$ satisface $\tau_3(G)\le2\nu_3(G)$.

**Teorema 1a (bipartización asintótica).** Para todo $n$ suficientemente grande, todo grafo simple $J$ de orden $n$, con $r=\nu_3(J)$ y $2e(J)\ge\binom n2+2r+1$, satisface $b(J)\le2r$.

**Teorema 2 (cota explícita de bipartización).** Sea $J$ un grafo simple de orden $n\ge1\,153$ y sea $r=\nu_3(J)$. Si $2e(J)\ge\binom n2+2r+1$, entonces $b(J)\le2r$.

**Corolario 3 (la desigualdad de Tuza en grafos split).** Si $G$ es un grafo split con una partición especificada $K\sqcup I$ y $|K|\ge1\,153$, entonces $\tau_3(G)\le2\nu_3(G)$.

Las aristas de un empaquetamiento máximo forman una cobertura de tamaño $3\nu_3(G)$. El factor dos de la conjetura se alcanza en $K_4$. Para grafos split, Chahua y Gutiérrez [3] demostraron la desigualdad bajo una condición de grado mínimo. En el Teorema 1 y el Corolario 3, el conjunto independiente puede tener cualquier tamaño y sus vértices pueden tener vecindarios arbitrarios.

Bajo la hipótesis de densidad del Teorema 1a, Liu y Zeng [4] obtienen $\tau_3(J)\le2r$ para todo $n$ suficientemente grande. Un conjunto de aristas cuya eliminación hace bipartito a $J$ intersecta todo ciclo impar. La diferencia ya se aprecia en un ciclo de longitud cinco, donde $\tau_3=0$ y $b=1$. El grafo bipartito que queda tras eliminar esas aristas permite aplicar la reducción del Lema 4.

Las secciones 2–5 demuestran los Teoremas 1 y 1a mediante intercambios en vecinos comunes y una estimación de corte basada en precios fraccionarios. Las secciones 6–8 demuestran el Teorema 2 por inducción descendente y desigualdades en nueve posiciones, con los certificados de [9]. Con la misma reducción para grafos split, Hicks [6] demostró la desigualdad de Tuza para todo grafo split finito.

## 2. Levantamiento de un corte desde la clique

Sea $n=|K|$. Un triángulo que intersecta $I$ tiene allí un único vértice $x$, su *vértice exterior*. Su *base* es la arista en $K$ y sus *radios* son las dos aristas incidentes en $x$. En un empaquetamiento, las bases de un mismo vértice exterior forman un emparejamiento. Las bases de distintos vértices exteriores pueden compartir extremos, pero deben ser distintas.

Elegimos un empaquetamiento máximo entre los que consisten solo en triángulos con vértice exterior. Sean $h$ su tamaño, $M_x$ el emparejamiento de sus bases en el vértice exterior $x$, y $F$ el conjunto de todas sus bases. Tomamos $J=K_n-F$, un empaquetamiento máximo $Q$ en $J$, y escribimos $r=|Q|$, $q=\binom n2$ y $e=|E(J)|=q-h$.

**Lema 4 (reducción split).** Para una misma elección del empaquetamiento exterior máximo y de su grafo residual $J$, se tiene

$$
\nu_3(G)\ge h+r,\qquad \tau_3(G)\le 2h+b(J).
$$

Por tanto, si $q\le2(h+r)$ o $b(J)\le2r$, entonces $\tau_3(G)\le2\nu_3(G)$. Para demostrar la cota en grafos split con clique de orden $n$, basta establecer la siguiente implicación para todo grafo $J$ de ese orden.

$$
2e\ge\binom n2+2r+1 \quad\Longrightarrow\quad b(J)\le2r. \tag{1}
$$

*Demostración.* Los $h$ triángulos exteriores y los $r$ de $Q$ forman un mismo empaquetamiento. Esto prueba la desigualdad de empaquetamiento.

Fijamos una bipartición de $K$ e incluimos en la cobertura las aristas de $F$ y las aristas internas de $J$. Esto cubre todos los triángulos de la clique. En cada vértice exterior $x$, las bases restantes forman un grafo bipartito, dado por las aristas de $J[N(x)]$ que cruzan el corte. Un emparejamiento de tamaño mayor que $|M_x|$ en este grafo permitiría reemplazar todos los triángulos asignados a $x$ y aumentar $h$. Las nuevas bases evitan $F$ y los radios de $x$ quedan disponibles al retirar su asignación anterior. Por el teorema de Kőnig hay una cobertura por vértices de tamaño a lo sumo $|M_x|$. Incluimos en la cobertura los radios que unen $x$ a esos vértices. En total añadimos a lo sumo $h$ radios. Para un corte de costo mínimo obtenemos $\tau_3(G)\le h+b(J)+h$.

Las $q$ aristas de la clique también cubren todos los triángulos. Basta, pues, que $q\le2(h+r)$ o $b(J)\le2r$. Si $q>2(h+r)$, tenemos $q\ge2h+2r+1$ porque los recuentos son enteros. Sustituir $h=q-e$ da la hipótesis de (1). ∎

Las dos desigualdades deben valer para el mismo grafo residual. Ambas aparecen en [7, Lema 4] y [8, Sección 2]. Hicks [6, p. 2] atribuye este paso a [8, Sección 2]. En su demostración, un bosque sobre pares de vértices de la clique describe cómo variar el empaquetamiento exterior máximo y elegir las bases que quedan disponibles [6, Sección 2].

1. **Elegir el empaquetamiento** Guardar $h$ triángulos.
2. **Cortar el residuo $J$** Incluir $b(J)$ aristas internas.
3. **Cubrir bases cruzadas** Añadir a lo sumo $h$ radios.

**Figura 1.** En la alternativa del corte, la cobertura reúne las $h$ bases elegidas, las aristas internas del corte y los radios dados por el teorema de Kőnig.

## 3. Un corte a partir de vecinos comunes

Sea $Q$ un empaquetamiento máximo de $r$ triángulos. El grafo $H=J-E(Q)$, que queda al retirar las aristas de esos triángulos, está libre de triángulos. Escribimos $D=n^2/4-e(H)$ y $b=b(H)$. La hipótesis de densidad da

$$
D\le 2r+n/4-1/2.\tag{2}
$$

Además $0\le b\le D$. En efecto, separamos en un lado a los vecinos de un vértice de grado máximo $d$. Ese lado es independiente. La suma de grados del otro lado es $e(H)$ más el costo interno del corte, y es a lo sumo $d(n-d)\le n^2/4$.

**Lema 5 (un núcleo con tres vecinos comunes).** Existen dos conjuntos disjuntos $B,C$ y un conjunto excepcional $A=V(J)\setminus(B\cup C)$ con las siguientes propiedades. Ambos $B,C$ son independientes en $H$. Dos vértices distintos de un mismo lado tienen al menos tres vecinos comunes en $H$ del otro lado. Si $a=|A|$ y $u=|B||C|-e_H(B,C)$, entonces

$$
u+a(n/4-1)-a^2/8\le D+b,\qquad
b(J)\le r+a\lfloor\sqrt u\rfloor+a^2,\qquad
b\le a\lfloor\sqrt u\rfloor+a^2.\tag{3}
$$

*Demostración.* Partimos de un corte $L,R$ de $H$ de costo interno $b$. Si dos vértices del mismo lado tienen a lo sumo dos vecinos comunes del otro, quitamos aquel al que le falten más vecinos del lado opuesto. Si ese lado tiene $t$ vértices, al vértice retirado le faltan al menos $(t-2)/2$ vecinos. Sea $u'$ el número de pares cruzados ausentes en ese momento. La cantidad

$$
2u'-|L||R|+2(|L|+|R|)
$$

no aumenta. Quitar un vértice al que le faltan $d'$ vecinos cambia la cantidad en $t-2d'-2\le0$. Al inicio, $u'=|L||R|-e(H)+b$. Al final, $|B||C|\le(n-a)^2/4$. La sustitución da la primera desigualdad de (3). La regla de parada garantiza los tres vecinos comunes. Una arista de $H$ dentro de uno de los lados formaría un triángulo de $H$.

Ningún triángulo de $Q$ está contenido por completo en $B$ o en $C$. Si lo estuviera, podríamos cerrar dos de sus aristas usando distintos vecinos comunes del lado opuesto. Los cuatro radios nuevos pertenecen a $H$, de modo que sustituir un miembro de $Q$ por los dos triángulos nuevos aumentaría el empaquetamiento.

El siguiente intercambio extiende el argumento de vecinos comunes de Liu y Zeng [4] a un núcleo con aristas cruzadas ausentes. Fijemos $x\in A$. En $B$ marcamos todos los vecinos de $x$ en $H$ y ambos extremos de cada par $v,v'$ de $B$ tal que $xvv'\in Q$. Hacemos las mismas dos clases de marcas en $C$. Supongamos que $v\in B,w\in C$ están marcados y que $vw\in E(H)$. Podemos formar $xvw$ si retiramos los miembros de $Q$ que aportan $xv$ o $xw$. Sustituimos un triángulo retirado $xvv'$ por $vv'z$, donde $z\in C$ es un vecino común en $H$. Elegimos $z$ distinto de $w$ y, si existe, del segundo vértice de $C$ del otro triángulo retirado. Tres opciones bastan. Para un triángulo retirado del lado $C$ procedemos del mismo modo, evitando los vértices de $B$ del primero. Los radios de los reemplazos son distintos, evitan $vw$ y dejan $xvw$ como triángulo adicional. Si no retiramos ningún miembro, basta añadir $xvw$. En ambos casos se contradice la elección de $Q$.

Los dos conjuntos marcados forman, por tanto, un rectángulo de pares ausentes. El menor tiene a lo sumo $\lfloor\sqrt u\rfloor$ vértices. Colocamos $x$ en el lado con menos marcas, independientemente para cada vértice excepcional. Contamos una arista interna por miembro de $Q$. Un miembro monocromático necesita dos aristas adicionales. Si tiene un solo vértice excepcional, cargamos sus dos marcas en ese lado. Las marcas que se cargan en un $x$ son distintas entre sí y de sus vecinos del mismo lado en $H$: $Q$ no repite radios y sus aristas quedan fuera de $H$. El costo que se carga a esos vértices es a lo sumo $a\lfloor\sqrt u\rfloor$. Cada triángulo monocromático restante usa un par distinto en $A$, y las aristas de $H[A]$ son disjuntas de esos pares. Ambos costos suman a lo sumo $2\binom a2$. Esto prueba la segunda desigualdad de (3). Aplicar a $H$ el mismo recuento, con un empaquetamiento vacío y los mismos $B,C$, prueba la última. ∎

![Dos triángulos originales y tres después del intercambio](figures/exchange-es.png)

**Figura 2.** Intercambio en un vértice excepcional. Los dos triángulos originales aportan los radios en $x$. Si la arista discontinua $vw$ perteneciera a $H$, podríamos cerrar de nuevo las bases opuestas y formar $xvw$ como tercer triángulo.

**Proposición 6 (densidad de empaquetamiento baja).** Si $n\ge30\,000\,000$, $340r\le n^2$ y $J$ satisface (1), entonces $b(J)\le2r$.

*Demostración.* Supongamos primero $r\le n/16$. Entonces $D\le3n/8$. Si $H$ tiene un ciclo impar más corto de longitud $l$, este es inducido, $l\ge5$, y cada vértice exterior tiene a lo sumo $(l-1)/2$ vecinos en él. La cota de Mantel sobre los restantes vértices da

$$
e(H)\le l+(l-1)(n-l)/2+(n-l)^2/4\le n^2/4-n/2+5/4.
$$

Esto contradice la cota de $D$. En una bipartición de $H$, el lado menor tiene al menos $n/2-\sqrt D$ vértices y faltan a lo sumo $D$ pares cruzados. Cada par de un mismo lado tiene entonces al menos $n/2-\sqrt D-D\ge3$ vecinos comunes al otro lado. El intercambio del Lema 5 excluye triángulos monocromáticos de $Q$. El corte cuesta $r$.

Supongamos ahora $r>n/16$ y $10^6r\le n^2$. Por (2), $D\le6r$. La primera desigualdad de (3), junto con $b\le D$ y $a\le n$, da $u\le12r$ y $a(n/8-1)\le12r$. En particular $a\le100r/n$, por lo que

$$
(a\sqrt u+a^2)/r\le100\sqrt{12r/n^2}+10^4r/n^2<1.
$$

La segunda desigualdad de (3) concluye este rango.

Queda el caso $10^6r>n^2\ge340r$. Ahora $r\ge25n$ y $D/r\le2.01$. Ponemos $X=u/r$, $Y=an/r$, $A_0=a/n$, $W=\lfloor\sqrt u\rfloor/n$ y $B_0=b/r$. Se tiene $340A_0\le Y$, $340W^2\le X$ y $B_0\le\min\{2.01,Y(W+A_0)\}$. Por (3),

$$
X+(1/4-1/n-A_0/8)Y\le2.01+B_0.
$$

Primero usamos $A_0\le1$ para obtener $Y\le33$ y $A_0\le1/10$. Sustituir da $X+0.23Y\le2.01+B_0$. De la tangente $(W-1/25)^2\ge0$ resulta $W\le5X/136+1/50$, por lo que

$$
W+A_0\le (2.01+B_0)5/136+1/50-3Y/544.
$$

Con $B_0\le2.01$ el término constante es a lo sumo $0.169$ y $B_0\le\max_{Y\ge0}(0.169Y-3Y^2/544)<1.3$. Con $B_0\le1.3$ el término constante baja a $0.143$ y el máximo correspondiente es menor que uno. Se sigue que $a\lfloor\sqrt u\rfloor+a^2\le r$, como requiere (3). ∎

## 4. Un corte a partir de precios fraccionarios

Una *cobertura fraccionaria* asigna un precio $z_e\ge0$ a cada arista y exige que el precio total de cada triángulo sea al menos uno. Podemos truncar los precios a uno. Sea $\lambda$ el menor precio total. El programa dual asigna pesos a los triángulos y exige que el peso total que pasa por cada arista sea a lo sumo uno. Su máximo es también $\lambda$. Escribimos $\mathcal T(J)$ para el conjunto de triángulos de $J$. En esta sección $Q$ tiene tamaño $r$, $J$ tiene $e$ aristas y $x=n^2$.

**Lema 7 (redondeo de precios).** Para una cobertura fraccionaria de precio total $\lambda'$, sea $S=\sum_{e'}(3z_{e'}-1)_+$. Entonces

$$
b(J)\le x/4-e+3\lambda'-S/2.\tag{4}
$$

*Demostración.* Elegimos $t$ uniformemente en $[0,1/3]$. Marcamos las aristas de precio menor que $t$ y retiramos las de precio mayor que $1-2t$. Dos aristas marcadas no pueden pertenecer a un triángulo superviviente, pues la tercera tendría precio mayor que $1-2t$. El teorema de corte de Norin y Sun [2] da un corte en el grafo superviviente de costo interno a lo sumo $x/4$ menos el número de marcas. Restaurar las aristas retiradas añade a lo sumo su número al costo.

Para una arista de precio $z\le1/3$, la contribución esperada de las marcas menos las eliminaciones es $1-3z$. Para $z>1/3$ es $-\min\{1,(3z-1)/2\}\ge-(3z-1)/2$. La suma esperada es al menos $e-3\lambda'+S/2$. Algún umbral alcanza al menos esa media. ∎

Llamamos *desnuda* a una arista que no pertenece a ningún triángulo del grafo considerado. Los extremos de una arista desnuda tienen vecindarios disjuntos. Así, un par desnudo ahorra una unidad cada vez que se incorpora una clique de cuatro vértices al corte.

**Lema 8 (reincorporación de cliques de cuatro vértices).** Sea $J'$ un grafo de orden $n$ con un conjunto $L$ de aristas desnudas. Supongamos que $J'$ contiene $p$ cliques de cuatro vértices disjuntas en vértices y que, fuera de ellas, hay un emparejamiento de $s$ aristas de $L$. Entonces

$$
b(J')+|L|\le n^2/4-p(s+2).\tag{5}
$$

*Demostración.* Quitamos las cliques. Las marcas restantes son independientes respecto de los triángulos, de modo que el caso $p=0$ se sigue de Norin y Sun. Reincorporamos una clique $U$ de cuatro vértices, separándola uniformemente en dos pares y manteniendo fijo el corte exterior. Dentro de $U$ hay dos aristas internas y ninguna marca. Para cada vértice exterior $v$ la contribución esperada al costo interno más las marcas restauradas es $d_U(v)/2+\ell_U(v)$, donde $\ell_U(v)$ cuenta las marcas entre $v$ y $U$. Esta contribución es a lo sumo dos. Si $v$ tiene una marca hacia $U$, el extremo de esa marca en $U$ es su único vecino allí.

Para cada uno de los $s$ pares, los vecindarios de sus extremos dentro de $U$ son disjuntos. Si ambos extremos envían una marca a $U$, su contribución conjunta es tres. Si solo uno lo hace, es a lo sumo $3/2+3/2=3$. Sin marcas es a lo sumo dos. El emparejamiento ahorra, por tanto, al menos $s$ frente a la cota de dos por vértice exterior. Con $m$ vértices presentes, el aumento es a lo sumo $2+2(m-4)-s$, mientras que $m^2/4-(m-4)^2/4=4+2(m-4)$. En cada paso una colocación alcanza la cota esperada. Sumando se obtiene (5). ∎

**Proposición 9 (densidad de empaquetamiento alta).** Supongamos $n\ge1.5\cdot10^{12}$, $340r\ge x$ y $2e\ge\binom n2+2r$. Si $J$ admite una cobertura fraccionaria de costo a lo sumo $r+x/E$, donde $E=5\,900\,000\,000$, entonces $b(J)\le2r$.

*Demostración.* Supongamos $b(J)>2r$. Un corte aleatorio uniforme tiene costo interno esperado $e/2$, por lo que $4r\le e$. Ponemos $y=r/x$. La hipótesis de densidad da la segunda desigualdad siguiente:

$$
e/x\ge4y,\qquad e/x\ge1/4+y-1/(4n).\tag{6}
$$

**Las aristas que conservamos.** Una cobertura fraccionaria óptima en (4) da $S\le n/2+6x/E$. Fijamos $\delta=36582/(3\cdot113\cdot10^7)$. Retiramos las aristas de precio mayor que $1/3+\delta$ y llamamos $d$ a su número. Marcamos las de precio menor que $1/3-2\delta$ y llamamos $\ell$ a su número. Una marca es desnuda en $J'$, el grafo superviviente: las otras dos aristas de un triángulo superviviente tendrían precio total a lo sumo $2/3+2\delta$. Cada eliminación contribuye al menos $3\delta$ a $S$. Al sumar $1-3z_e$ se obtiene $\ell\ge e-3\lambda-6\delta e$. Como $e\le x/2$,

$$
d\le D_1x,\qquad \ell\ge e-3r-D_2x,\qquad
D_1=31425/10^9,\quad D_2=32375/10^9.\tag{7}
$$

Para la primera cota usamos $(1/(2n)+6/E)/(3\delta)\le D_1$. Para la segunda, $3/E+3\delta\le D_2$. Sobreviven al menos $r'=|Q\cap\mathcal T(J')|\ge r-d$ triángulos de $Q$.

**Selección de cliques de cuatro vértices.** Damos peso dos a cada arista de $J'$, más una unidad a cada marca. El peso total es $w=2(e-d)+\ell$. Retiramos una familia maximal de $P$ cliques de cuatro vértices disjuntas en vértices. De los $N=n-4P$ vértices restantes retiramos una familia maximal de $T$ triángulos disjuntos en vértices. Entonces

$$
2r'\le n(4P+3T),\qquad 4w+2NT\le3n^2+8nP+3T^2.\tag{8}
$$

Para la primera desigualdad, cada triángulo superviviente de $Q$ toca un vértice retirado y un vértice pertenece a lo sumo a $n/2$ de esos triángulos. Para la segunda comparamos el peso con $3m^2/4$ para $m$ vértices. Cuando añadimos una clique de cuatro vértices a $m$ vértices, cada vértice exterior contribuye a lo sumo ocho. Si tiene una arista marcada hacia el bloque, esa es su única arista allí. Las seis aristas internas tienen peso total doce. El peso aumenta a lo sumo $8m+12$, mientras que la referencia aumenta $3((m+4)^2-m^2)/4=6m+12$. El exceso es a lo sumo $2m\le2n$.

En el resto, libre de cliques de cuatro vértices, añadir un triángulo a $m$ vértices cuesta a lo sumo $4m+6$. Un vértice exterior con dos vecinos en el triángulo no tiene marcas hacia él y contribuye cuatro. Con un único vecino contribuye a lo sumo tres. El incremento de la referencia supera ese costo en $m/2+3/4$. El grafo libre de triángulos al final pesa a lo sumo tres veces su número de aristas, y por Mantel a lo sumo tres cuartos del cuadrado de su orden. Sumar las diferencias para los $T$ triángulos da $NT/2-3T^2/4$. Al incluir el costo de las cliques se obtiene (8).

La tabla siguiente fija las tasas $b_0,t_0,s_0$ según la densidad de empaquetamiento $y$.

| Densidad $y$ | $b_0$ | $t_0$ | $s_0$ |
| --- | ---: | ---: | ---: |
| $1/340\le y<1/113$ | $3/10000$ | $15/10000$ | $22/100$ |
| $y\ge1/113$ | $119474/(113\cdot10^6)$ | $504991/(113\cdot10^6)$ | $1209/20000$ |

Para las tasas de la tabla, (6) y (7) implican

$$
\begin{aligned}
x(4b_0+3t_0)&\le2r',\\
(3+8b_0)x&<4w+t_0(2(1-4b_0)-3t_0)x,\\
s_0x+4(b_0x+n)&\le\ell,\\
x/4+d-\ell-2r&<b_0s_0x.
\end{aligned}\tag{9}
$$

En la primera desigualdad usamos $r'/x\ge y-D_1$ en el extremo inferior de cada fila. En la segunda usamos $w/x\ge3/4-3/(4n)-2D_1-D_2$. En la tercera, la primera fila usa $\ell/x\ge1/4-2/113-1/(4n)-D_2$. La segunda usa el máximo de $y$ y $1/4-2y-1/(4n)$, que es al menos $1/12-1/(12n)$, antes de restar $D_2$. En la última, el lado izquierdo dividido por $x$ es a lo sumo $1/(4n)+D_1+D_2$. Sustituir $n=1.5\cdot10^{12}$ en estas cotas da (9). Todas mejoran al crecer $n$.

Si $P<b_0n$, las primeras desigualdades de (8) y (9) dan $T\ge t_0n$. Puesto que $T\le N/3$, la función $z(2N-3z)$ crece en $[0,T]$. Así, $T(2N-3T)\ge t_0n(2N-3t_0n)$ y $N>(1-4b_0)n$. La segunda desigualdad de (8) contradice ahora la segunda de (9). Podemos reservar $p=\lceil b_0n\rceil$ cliques disjuntas.

**Selección de pares marcados.** Un emparejamiento maximal de aristas marcadas tiene al menos $\ell/n$ miembros. Los vecindarios de los dos extremos de cada arista emparejada son disjuntos, por lo que a lo sumo $n$ marcas tocan el par. Por maximalidad, toda marca incide en algún par del emparejamiento. A lo sumo $4p$ miembros tocan las cliques reservadas. La tercera desigualdad de (9) deja un emparejamiento de tamaño $s\ge s_0n$ fuera de ellas. Aplicamos el Lema 8 y restauramos las $d$ aristas eliminadas. La última desigualdad de (9) acota el costo por $x/4-\ell-p(s+2)+d\le2r$, contradicción. ∎

## 5. Demostración del teorema asintótico

Fijamos $E=5\,900\,000\,000$. Por el teorema de Haxell y Rödl [1], para cada $\varepsilon>0$ y todo $n$ suficientemente grande, el máximo fraccionario de empaquetamiento de triángulos de cualquier grafo de orden $n$ excede a $\nu_3$ en a lo sumo $\varepsilon n^2$. El umbral es uniforme sobre los grafos. Tomamos $\varepsilon=1/E$. Por dualidad lineal, esto da la cobertura que requiere la Proposición 9.

Elegimos $N_0$ suficientemente grande para aplicar ese teorema y alcanzar los órdenes requeridos por las Proposiciones 6 y 9. Si $n\ge N_0$ y $J$ cumple (1), la Proposición 6 da $b(J)\le2r$ cuando $340r\le n^2$. Si $340r\ge n^2$, la hipótesis de (1) supera en una unidad la de la Proposición 9, que da la misma conclusión. Esto prueba el enunciado asintótico para cortes. Para un grafo split elegimos el empaquetamiento exterior del Lema 4. Las aristas de la clique dan una cobertura del tamaño requerido o el grafo que queda en la clique satisface (1). En el segundo caso levantamos su corte por el Lema 4. Así se obtiene la desigualdad asintótica de Tuza para grafos split. ∎

## 6. De la prueba asintótica a una cota de 1 153

La aproximación fraccionaria de Haxell y Rödl permite escoger un orden suficiente, sin dar aquí un valor numérico para él. La versión formalizada de la prueba usa una cota de referencia dominada por $T_{58}$. El borrador anterior [7] da la cota $N_{19}$, donde

$$
T_0=1,\quad T_{j+1}=2^{T_j},\qquad
a_0=2^{58},\quad a_{i+1}=2^{\,2^{443}a_i^2},\qquad
N_{19}=\left\lceil\frac{2^{394}a_{14}^{3}}{3\,648\,000}\right\rceil.
$$

Se cumple $T_{18}<N_{19}\le T_{19}$. En ese cálculo cambian tanto el tratamiento de la densidad de empaquetamiento baja como la aproximación requerida en la alta. Una colocación aleatoria trata $104r\le n^2$ y quince incrementos de entropía dan el error $n^2/4750$ para la otra zona. El Apéndice C de [7] contiene la prueba e indica cómo verificar los cálculos.

**Tabla 1.** Hitos de la reducción cuantitativa. Son cotas suficientes obtenidas por pruebas distintas.

| Cota registrada | Cambio en la prueba |
| --- | --- |
| $T_{58}$, $T_{19}$ | Cota de referencia formalizada y refinamiento escrito por entropía. |
| $2^{46}$ | Muestreo, concentración y redondeo con pérdidas explícitas. |
| $6.8\cdot10^9$, $5\cdot10^6$ | Control de las marcas en el residuo y estimaciones para empaquetamientos con tope. |
| $50\,000$ | Desigualdades exactas en muestras pequeñas y bandas de densidad. |
| $3\,072$, $2\,000$ | Transferencia integral por bloques y refinamiento de certificados. |
| $1\,664$, $1\,656$ | Inducción descendente y restricciones de caminos inducidos. |
| $1\,167$, $1\,153$ | Certificación de ventanas finitas y de los polígonos de los últimos órdenes. |

Una estimación directa de los conflictos entre aristas marcadas redujo la cota de $2^{46}$ a $6.8\cdot10^9$. Al afinar las estimaciones de corte y empaquetamiento, la cota bajó a $5\cdot10^6$. Una mejora adicional por un factor de cien la llevó a $50\,000$, por debajo de $T_4=65\,536$.

Esta última mejora consistió en asignar a cada arista de una muestra pequeña una capacidad que depende del grafo sobre las posiciones restantes. Al promediar sobre esas posiciones se obtiene la misma capacidad esperada en cada arista de $J$. Los diseños de pares permitieron luego combinar empaquetamientos integrales de distintos bloques sin repetir aristas. La Sección 8 explica cómo se incorporan ambas estimaciones en una misma desigualdad.

Una vez demostrada la conclusión por encima de un orden dado, podemos tomar un contraejemplo de orden máximo. Añadir un vértice con vecindario independiente conserva el número de empaquetamiento y no reduce el costo mínimo del corte. Por tanto, el grafo ampliado debe incumplir la hipótesis de densidad. Esto acota el número de aristas del grafo original.

La demostración del Teorema 2 ocupa las Secciones 7 y 8. Combinamos el certificado heredado, que cubre todos los órdenes $n\ge1\,167$, con la verificación de los catorce órdenes $1\,153\le n\le1\,166$. La Tabla 2 corresponde exactamente a esa ventana final. Los certificados y los argumentos previos están descritos en los archivos [7–9].

## 7. El último contraejemplo y los dominios de densidad

Si el Teorema 2 falla, elegimos un contraejemplo $J$ de orden máximo. Su orden $n$ satisface $1\,153\le n\le1\,166$. Sea $U$ un conjunto independiente máximo de $J$, de tamaño $\alpha(J)$, y añadamos un vértice cuyo vecindario sea exactamente $U$. El nuevo grafo $J^+$ tiene $e+\alpha(J)$ aristas. El nuevo vértice no crea triángulos, de modo que $\nu_3(J^+)=r$. Todo corte de $J^+$ se restringe a un corte de $J$, así que $b(J^+)\ge b(J)>2r$.

Por la maximalidad del orden de $J$, la hipótesis de densidad de (1) falla en $J^+$. Se sigue que $2(e+\alpha(J)-r)\le\binom{n+1}{2}$, de donde

$$
e-r\le\left\lfloor\frac{n(n+1)}4\right\rfloor-\alpha(J).\tag{10}
$$

Esta cota hace intervenir el orden exacto y el número de independencia. Es una restricción sobre un contraejemplo de orden máximo.

### 7.1 Caminos inducidos y techo de densidad

Elegimos una familia maximal de $t$ caminos inducidos de tres vértices, disjuntos en vértices. Los $u=n-3t$ vértices restantes inducen $c$ cliques disjuntas de órdenes $s_1,\ldots,s_c$. En efecto, si una componente conexa no fuera completa, un camino más corto entre dos vértices no adyacentes contendría un camino inducido de tres vértices. Ponemos $m=\sum_i\lfloor s_i/2\rfloor$.

Coloreamos cada camino con dos colores. En cada clique emparejamos tantos vértices como sea posible y ponemos los extremos de cada pareja en lados opuestos. Intercambiamos los colores de forma independiente en cada camino, pareja y vértice sin emparejar. El procedimiento garantiza que cruzan $2t+m$ aristas. Las demás tienen extremos en bloques que se voltean de forma independiente y son internas con probabilidad $1/2$. El costo interno esperado es $(e-2t-m)/2$. Como $2r+1\le b(J)$, resulta $4r+2+2t+m\le e$. Sustituimos (10) para obtener

$$
3r\le\left\lfloor\frac{n(n+1)}4\right\rfloor-2-2t-\alpha(J)-m.
$$

Tomar un vértice de cada clique da $\alpha(J)\ge c$, de donde $\alpha(J)+m\ge\lceil(u+c)/2\rceil$. La suma es al menos uno porque $n\ge1$, también cuando $u=c=m=0$.

En una clique de orden $s_i$, etiquetamos los vértices módulo $s_i$ y empaquetamos las ternas de etiquetas distintas que suman cero. Cada par tiene un único candidato para su tercera etiqueta. Un par sin usar es de la forma $\{a,-2a\}$, por lo que quedan a lo sumo $s_i$ pares sin usar. Las cliques contienen en total a lo sumo $3r+u$ aristas. Equivalentemente, $\sum_i s_i^2\le6r+3u$, de donde $c\ge\lceil u^2/(6r+3u)\rceil$ cuando $u>0$. Hay $\binom n2-\binom u2$ pares que tocan los caminos. Los extremos de cada uno de los $t$ caminos dan un par ausente distinto. Con $q=\binom n2$, esto demuestra

$$
\lfloor q/2\rfloor+1-2r\ \le\ e-3r\ \le\ u+q-\binom u2-t.
$$

Estas desigualdades dan la primera restricción sobre el extremo superior del dominio de densidad. El archivo final añade restricciones que conservan aristas seleccionadas de los caminos inducidos y usan la distribución de tamaños de las cliques en la estimación del corte. El documento complementario identifica los lemas estructurales y dos implementaciones aritméticas de la cota resultante.

Escribimos $y=r/n^2$ y $p=2e/n^2$. En el intervalo $y\le33/1000$ se usa la prueba heredada de densidad baja, válida desde $n=896$. Por encima de ese intervalo, la cota (10) y las restricciones de caminos inducidos, cortes y empaquetamientos se aplican por separado a cada orden. Para cada $n$, el verificador parte del techo estructural anterior para $r$ y descarta valores enteros en orden descendente hasta el primero compatible con esas restricciones. Si el techo resultante es $r_n$, se impone $y\le r_n/n^2$. La mayor de estas razones corresponde a $n=1\,165$, con $r_n=112\,987$. Así resulta

$$
y\le \max_{1\,153\le n\le1\,166}\frac{r_n}{n^2}
 =\frac{112\,987}{1\,165^2}=\frac{112\,987}{1\,357\,225}.\tag{11}
$$

El primer valor compatible fija una cota superior para $r$. Las condiciones necesarias no garantizan que exista un grafo que la alcance. El registro conserva los catorce techos y las $5\,493$ verificaciones estructurales, que excluyen $156$ valores de $r$. Los dominios de los certificados retienen todos los pares admisibles, incluidos los bordes.

## 8. Desigualdades en nueve posiciones

Elegimos nueve etiquetas de vértices de manera independiente y uniforme con reemplazo. El grafo $D$ de las nueve posiciones tiene una arista cuando las etiquetas correspondientes son adyacentes en $J$. Los dos verificadores exactos recorren los $274\,668$ tipos de isomorfismo en nueve vértices. Las desigualdades que se combinan tienen esperanza no positiva ante un contraejemplo. Los multiplicadores son racionales no negativos.
La combinación se normaliza por $W=\sum_j w_j>0$. Si $L_j$ es una desigualdad evaluada sobre nueve posiciones y $w_j$ es su multiplicador, el verificador calcula

$$
\Phi(D;y,p)=\frac1W\sum_j w_j L_j(D;y,p)=A_D+B_Dy+C_Dp.\tag{12}
$$

Las $L_j$ comprenden la transferencia integral, las desigualdades de empaquetamiento fraccionario y los términos de corte y de cuadrados que se describen abajo. Los coeficientes usan las cotas de diseños, capacidades y topes certificadas para la banda.

### 8.1 Transferencia de un empaquetamiento integral

Sea $\mu_s$ la esperanza del número de empaquetamiento en $s$ vértices distintos elegidos uniformemente. Para $3\le s\le9$, elegimos primero nueve vértices, fijamos un empaquetamiento máximo y restringimos a un subconjunto uniforme de tamaño $s$. Un triángulo del empaquetamiento sobrevive con probabilidad $(s)_3/(9)_3$, donde $(s)_3=s(s-1)(s-2)$. De aquí se obtiene $\mu_s\ge(s)_3\mu_9/(9)_3$.

Sea $\mathcal B$ una familia de bloques de tamaño a lo sumo nueve en la que un par pertenece a lo sumo a un bloque. Aplicamos una permutación uniforme a los vértices de $J$ y empaquetamos por separado en cada bloque. La unión es un empaquetamiento físico porque bloques distintos no reutilizan ningún par. Así,

$$
r\ge \sum_{B\in\mathcal B}\mu_{|B|}
\ge \frac{\mu_9}{504}\sum_{B\in\mathcal B}(|B|)_3.\tag{13}
$$

Los bloques de menos de tres vértices aportan cero. Podemos además promediar sobre familias de bloques. Para cada orden $n$ la receta de mezcla se fija antes de evaluar $J$ o de observar $D$. Por ello el coeficiente de transferencia es común a todos los tipos del orden, y los coeficientes de (12) se obtienen con esa misma receta.

La desigualdad (13) usa etiquetas distintas. Para expresarla con las muestras con reemplazo, la identidad de colisiones expande el indicador de que las nueve etiquetas son distintas sobre las particiones de las nueve posiciones. Una partición con $k$ bloques aporta el indicador de igualdad dentro de cada bloque con coeficiente $(-1)^{9-k}\prod_B(|B|-1)!$. El coeficiente proviene de las permutaciones con esos soportes de ciclos. Al condicionar por las igualdades quedan $k$ etiquetas independientes, y se reconstruye el tipo con sus multiplicidades. Las particiones con dos bloques o menos tienen empaquetamiento cero. Los dos verificadores usan recuentos diferentes para evaluar esta identidad. Los diseños de bloque nueve de la última ventana usan los casos de existencia documentados por Abel, Bluskov y Greig [10, §9, Tabla 2].

### 8.2 Desigualdades de corte, empaquetamiento fraccionario y cuadrados

Como hay $36$ pares de posiciones, $\mathbb E[e(D)/36-p]=0$. Las desigualdades de corte construyen un corte de $J$ desde las etiquetas muestreadas y comparan su costo esperado con $b(J)\ge2r+1$. Para los cuadrados condicionados, escribimos $S$ para las etiquetas de las posiciones fijas y $X,X'$ para las estadísticas calculadas usando dos extensiones independientes a partir de $S$, con la misma distribución condicional. Entonces

$$
\mathbb E[XX']=\mathbb E\!\left[\mathbb E[X\mid S]^2\right]\ge0.\tag{14}
$$

El término entra con signo negativo al combinar desigualdades de esperanza no positiva. El signo se deduce de la independencia condicional sobre la base fija.

Una desigualdad típica de empaquetamiento fraccionario se construye en ocho posiciones. La capacidad $g_6$ de la arista $ij$ depende de las seis posiciones libres al fijar $i,j$, y el tope $k_5$ de un triángulo depende de las cinco libres al fijar ese triángulo. Una asignación simétrica de pesos locales $z_T$ satisface esas capacidades y topes. Si $H=\mathbb E g_6>0$, asignamos al triángulo físico $xyv$ el peso $\omega(xyv)=6\,\mathbb E[z_{123}\mid x,y,v]/(nH)$. Fijemos una arista $xy$ en las posiciones 1 y 2. Tomamos $z_{12k}=0$ cuando las tres etiquetas no forman un triángulo. La tercera etiqueta uniforme aporta un factor $1/n$ y las seis posiciones libres son intercambiables. Así,

$$
\sum_{v:\,xyv\in\mathcal T(J)} \omega(xyv)
 =\frac{1}{H}\,\mathbb E\!\left[\sum_{k=3}^{8}z_{12k}\,\middle|\,x,y\right]
 \le\frac{\mathbb E[g_6\mid x,y]}{H}=1.
$$

La última igualdad se debe a que $g_6$ depende solo de las seis posiciones libres, cuya distribución es independiente de $x,y$. El peso de un triángulo es a lo sumo $6\,\mathbb E k_5/(nH)$.

Si $6\,\mathbb E k_5\le aH$, el tope físico es $a/n$. Denotamos por $\rho$ el factor de redondeo certificado para ese tope y por $m_8$ la suma de pesos locales. La masa física, dividida por $n^2$, es $\mathbb E m_8/(56H)$. Se sigue que $\rho\,\mathbb E m_8\le56Hy$. Promediar sobre las nueve maneras de borrar una posición mantiene la esperanza. Esta transferencia explica qué deben verificar las tablas de pesos, capacidades y topes antes de utilizar la desigualdad en (12).

### 8.3 Verificación en los vértices

En un polígono de densidades, una función afín alcanza su mínimo en un vértice. Para cada tipo $D$, la combinación certificada (12) es estrictamente positiva en todos los vértices del polígono correspondiente. La positividad vale entonces para todo $(y,p)$ de ese polígono. En particular, la muestra de un contraejemplo tendría $\mathbb E\Phi>0$, contra las cotas de esperanza que se combinaron.

**Tabla 2.** Los catorce certificados para los órdenes $1\,153$ a $1\,166$. La última columna da el mínimo aproximado en los vértices de cada fila. El signo se comprueba con fracciones exactas.

| Intervalo de $y$ | Restricción sobre $p$ | Vértices | Mínimo |
| --- | ---: | ---: | ---: |
| $[0.033,0.050]$ | $[0.56,0.60]$ | 9 | $5.9991\cdot10^{-7}$ |
| $[0.033,0.050]$ | $[0.60,0.63]$ | 5 | $5.9999\cdot10^{-7}$ |
| $[0.050,0.056]$ | $[0.56,0.60]$ | 4 | $2.3415\cdot10^{-5}$ |
| $[0.050,0.056]$ | $[0.60,0.63]$ | 9 | $8.8368\cdot10^{-6}$ |
| $[0.056,0.059]$ | $[0.60,0.63]$ | 10 | $3.5626\cdot10^{-6}$ |
| $[0.059,0.062]$ | $[0.60,0.63]$ | 13 | $5.9951\cdot10^{-7}$ |
| $[0.062,0.068]$ | Polígono completo | 11 | $5.9844\cdot10^{-7}$ |
| $[0.068,0.07575]$ | Polígono completo | 14 | $4.3036\cdot10^{-7}$ |
| $[0.07575,0.078]$ | Polígono completo | 13 | $5.8220\cdot10^{-7}$ |
| $[0.078,0.0795]$ | Polígono completo | 7 | $5.4620\cdot10^{-7}$ |
| $[0.0795,0.081]$ | Polígono completo | 6 | $4.9421\cdot10^{-7}$ |
| $[0.081,0.08175]$ | Polígono completo | 10 | $5.9215\cdot10^{-7}$ |
| $[0.08175,0.0825]$ | Polígono completo | 10 | $4.9182\cdot10^{-7}$ |
| $\bigl[0.0825,\;112987/1357225\bigr]$ | Polígono completo | 19 | $5.0271\cdot10^{-8}$ |

Las regiones de la tabla cubren los $945\,796$ pares residuales admisibles de la ventana final, incluidos los bordes y el empalme con la zona de densidad baja. Los dos verificadores obtuvieron las mismas fracciones en los $140$ vértices tras $140\cdot274\,668=38\,453\,520$ comparaciones por verificador. El certificado heredado cubre todos los órdenes $n\ge1\,167$. Así se excluye el último contraejemplo y queda demostrado el Teorema 2. ∎

*Demostración del Corolario 3.* Usamos la notación del Lema 4. Si la clique tiene a lo sumo $2(h+r)$ aristas, estas cubren todos los triángulos. En el otro caso, $2e\ge\binom{|K|}{2}+2r+1$. El Teorema 2 da $b(J)\le2r$, y el Lema 4 concluye. ∎

## 9. Archivos de la prueba y verificación formal

El archivo público de la prueba [9] contiene los catorce certificados racionales, las tablas de cobertura, los resultados de los dos verificadores y los certificados Certo. Los archivos `resultado1153/TEOREMA-1153.md` y `resultado1153/fuentes-minimas/dominio_exacto.py` identifican el dominio de cada orden. La derivación del techo está en `descenso1153/verificar_techo.py`. La comprobación ligera coteja los registros de los vértices y sus sumas SHA-256. Certo parte de los márgenes archivados y comprueba su signo. La reproducción física reconstruye las tablas y ejecuta de nuevo los dos verificadores.

El manifiesto de insumos identifica `Tuza_split_1420_reproduccion.zip`, un archivo histórico con fuentes e insumos del cálculo anterior desde orden $1\,420$. La reconstrucción física lo usa para preparar los catálogos y columnas que hereda la prueba de $1\,153$. La edición 1.0 no incluye ese archivo histórico. El paquete público permite comprobar los registros y los márgenes archivados, y documenta el SHA-256 esperado del insumo.

El registro de Palomar [7] recoge la forma asintótica del teorema de corte, su aplicación asintótica a grafos split y la cota de referencia de altura $58$, en el commit que fija el documento de formalización adjunto. La cota de $1\,153$ se apoya en la demostración escrita y en los certificados racionales. Su verificación completa en Lean queda abierta.

## Agradecimientos

El autor agradece profundamente a su esposa María Paz y a sus hijos Lucas, Juan Cristóbal, Francisca, Raimundo y Benjamín por su amor, paciencia y apoyo.

## Uso de inteligencia artificial y herramientas computacionales

Se utilizaron Claude, de Anthropic, y ChatGPT/Codex, de OpenAI, para explorar y revisar argumentos y preparar el manuscrito. La verificación computacional usa Lean para los resultados formalizados que constan en el registro, y aritmética racional y Certo para las comprobaciones descritas en el documento complementario. El autor es responsable de los argumentos, las citas, el código y la presentación. Ningún sistema de IA figura como autor.

## Referencias

[1] P. E. Haxell y V. Rödl. Integer and fractional packings in dense graphs. *Combinatorica* **21** (2001), 13–38. <https://doi.org/10.1007/s004930170003>.

[2] S. Norin y Y. R. Sun. Triangle-independent sets vs. cuts (2016). [arXiv:1602.04370](https://arxiv.org/abs/1602.04370).

[3] L. Chahua y J. Gutiérrez. On Tuza's conjecture in dense graphs. *Discrete Applied Mathematics* **377** (2025), 225–233. <https://doi.org/10.1016/j.dam.2025.06.049>.

[4] Z. Liu y Q. Zeng. Tuza's conjecture under an edge-count condition (2026). [arXiv:2610.15539](https://arxiv.org/abs/2610.15539).

[5] Z. Tuza. A conjecture on triangles of graphs. *Graphs and Combinatorics* **6** (1990), 373–380. <https://doi.org/10.1007/BF01787705>.

[6] T. Hicks. Tuza's conjecture for split graphs. Preprint de Hexagon (2026). [2612.03200v1](https://hexagonmath.org/2612.03200v1).

[7] J. P. Traverso Gianini. Tuza's conjecture for split graphs with a sufficiently large clique part. [Borrador de investigación v0.4](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/5750fc5303e03bace6719508802949acb113e406/manuscript/tuza-split-draft.md) (2026). [Registro de Palomar PALOMAR-2026-12-04-000062](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062).

[8] J. P. Traverso Gianini. An explicit bound for Tuza's conjecture on split graphs. [Borrador de investigación v0.2](https://github.com/jtraverso/tuza-norin-sun-palomar/blob/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/manuscript/explicit-bound/README.md) (2026).

[9] J. P. Traverso Gianini. [Archivo de la prueba de Tuza para $1\,153$](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153) (2026).

[10] R. J. R. Abel, I. Bluskov y M. Greig. Balanced incomplete block designs with block size 9: Part III. *Australasian Journal of Combinatorics* **30** (2004), 57–73. [PDF de la revista](https://ajc.maths.uq.edu.au/pdf/30/ajc_v30_p057.pdf).
