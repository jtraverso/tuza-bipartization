# De 1153 a 200 en la desigualdad de bipartización

**Nota de investigación · 20 de diciembre de 2026.** Prueba matemática con dos verificadores racionales. Empleamos resultados externos del manuscrito de Hicks. Quedan pendientes la revisión matemática independiente y la formalización en Lean.

## Enunciado

En un grafo simple $J$ sean $e$ su número de aristas, $r=\nu_3(J)$ el tamaño máximo de un empaquetamiento de triángulos disjuntos en aristas y $b=b(J)$ el mínimo número de aristas internas de una bipartición.

**Teorema.** Para todo grafo simple de orden $n\ge200$ se cumple

$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r .
\tag{1}
$$

El resultado que se refina es el Teorema 2 de [Traverso, preprint 1.0](https://doi.org/10.5281/zenodo.25457087). El grafo es arbitrario. El caso split con clique de al menos 200 se deduce por el levantamiento de cortes del Lema 4 de aquel artículo. Hicks trata el caso split para todo orden. La prueba de (1) utiliza únicamente la primera parte del [lema 4.2 de Hicks](https://hexagonmath.org/pdf/2612.03200v1#page=11) y las [estimaciones (57), (58) y (60) para grafos generales](https://hexagonmath.org/pdf/2612.03200v1#page=49), en las formas citadas a continuación.

**Idea.** Al abrir un triángulo del empaquetamiento se conserva una arista como reserva y se dejan disponibles las otras dos. La clave es conservar la información de qué aristas siguen formando triángulos y cuáles forman caminos de dos aristas. Para cada par de vértices de prueba se asignan precios a las otras aristas. Probamos una cota para la suma de precios al promediar sobre los dos sitios de prueba. Usamos los tres vértices de cada pieza como raíces para obtenerla. Una vez eliminado ese tercer vértice por las desigualdades de precios, la comprobación global solo requiere cuatro posiciones muestreadas. Para densidades pequeñas basta un argumento de estabilidad de Mantel.

## 1. Reducción al intervalo de densidad

Si hay un fallo, agreguemos tantos vértices aislados como sea posible conservando la hipótesis estricta. Esta operación preserva $e,r,b$, y termina porque el lado derecho de la hipótesis crece. Escribimos $n$ para el orden alcanzado, $d=e/n^2$, $x=r/n^2$. Ahora

$$
d=\tfrac14+x+\epsilon,\qquad |\epsilon|\le\tfrac1{4n}.
\tag{2}
$$

En efecto, $2(e-r)$ queda entre $\binom n2$ y $\binom{n+1}2$. Un corte equilibrado uniforme cruza cada arista con probabilidad al menos $(1+1/n)/2$. Como $b>2r$, se sigue que $4x<(1-1/n)d$ y, al sustituir (2), que $x<1/12$. No se necesita ningún umbral anterior para iniciar el argumento.

## 2. Aperturas y solicitudes

Fijemos un empaquetamiento máximo $\mathcal P$. El grafo $S_0$ de las aristas sin usar es libre de triángulos. Llamamos testigo de $ab$ en $S$ a un vecino común de $a,b$ en $S$.

Sea $q_1,\ldots,q_L$ una sucesión con $q_L=4$ y $q_i=2q_{i+1}$. En la etapa $i$ abrimos simultáneamente los triángulos intactos con una arista que tenga al menos $q_i$ testigos en $S_{i-1}$. Reservamos esa arista y añadimos las otras dos, llamadas brazos, a $S_{i-1}$ para formar $S_i$. Escribimos $y_i n^2$ para el número acumulado de aperturas y $y_0=0$.

Cualesquiera $q_i$ aristas de $S_i$, o menos, pueden quedar libres a la vez en un empaquetamiento de tamaño $r$ que conserva todos los triángulos intactos. En el nivel inicial cualquier solicitud está libre. Para el paso inductivo usamos el lema 4.2 de Hicks. Si el grafo antiguo es libre de triángulos y los triángulos que se abren son disjuntos en aristas y exteriores a él, con al menos $q_i$ testigos en su arista reservada, el lema permite sustituir cada triángulo tocado por las solicitudes usando la reserva y dos aristas antiguas, sin colisiones ni uso de aristas solicitadas. Si se tocan $k$ triángulos, hay a lo sumo $q_i-k$ solicitudes antiguas. Se deben liberar en el nivel anterior a lo sumo $q_i-k+2k\le2q_i$ aristas. La hipótesis inductiva lo permite. Las reservas nuevas y los triángulos nuevos no tocados son disjuntos de todos los recursos usados para liberar esas aristas antiguas.

En particular $S_i$ sigue libre de triángulos, pues tres solicitudes permitirían añadir uno más. En un triángulo intacto, dos aristas distintas con testigos distintos permitirían reemplazarlo por dos triángulos, liberando cuatro aristas. Los testigos son exteriores a ese triángulo. Por tanto, o bien solo una arista puede tener testigos, o las tres tienen exactamente un mismo testigo. En particular la arista reservada es única y los brazos nuevos tienen cero testigos en el grafo antiguo.

**Cota inicial para la última etapa.** Las dos propiedades anteriores son exactamente las hipótesis de (57) de Hicks para el grafo original y los $r$ triángulos elegidos, con dos aristas devueltas por cada apertura. Para $w=89/100$ y $n\ge20$ da

$$
d-2x>\frac{\operatorname{MaxCut}(J)}{n^2}
\ge w(2d-4x+2y_L)-w^2/4-8(x-y_L)/(5n).
\tag{3}
$$

Hay una segunda estimación útil a densidades bajas. Para aplicar (60) de Hicks, retengamos $S_L$ y añadamos en cada triángulo intacto dos aristas sin testigos si las hay. En la alternativa del testigo común único añadimos las tres. Sea $D$ el grafo así obtenido. Los triángulos con dos aristas de $S_L$ y una arista añadida se agrupan de tres en tres alrededor del testigo común. Cada arista añadida cierra a lo sumo uno de estos triángulos. Si hay $Z$ grupos, el recuento (58) es

$$
e(D)+e(S_L)-Z=(2d-4x+2y_L)n^2.
$$

En (60) tomamos $w=1$, $\kappa=1/4$, con cero grupos de dos hojas. Como $D\subseteq J$,

$$
d-2x>\operatorname{MaxCut}(D)/n^2
\ge 2d-4x+2y_L-\tfrac14-\tfrac1{4n^2}.
$$

Por (2) se sigue $y_L<x/2+1/(8n)+1/(8n^2)$.

## 3. Baja densidad

Supongamos $n\ge200$ y $x\le 3/1000$. El déficit de Mantel satisface

$$
0\le\delta=n^2/4-e(S_0)\le n/4+2r\le0.00725n^2 .
$$

Eliminemos sucesivamente vértices de grado menor que $0.33n$ con el umbral fijo. Si se eliminan $j$ vértices, Mantel aplicado al resto implica $\delta\ge0.17jn-j^2/4$. Al llegar a $\lceil0.047n\rceil$, la razón $j/n$ estaría en $[0.047,0.052]$, donde $0.17(j/n)-(j/n)^2/4>0.00725$. En consecuencia, el número eliminado es $k<0.047n$. Llamemos $H$ al núcleo.

**Bipartición del núcleo.** Sigamos eliminando temporalmente vértices de grado a lo sumo $0.4n$ hasta llegar a $H'$. Contando ambas podas, el total $a$ es menor que $0.098n$. De lo contrario, en $a_0=\lceil0.098n\rceil$ tendríamos $a_0/n\in[0.098,0.103]$ y $\delta\ge0.1a_0 n-a_0^2/4>0.00725n^2$.

El grafo $H'$ es bipartito. En caso contrario, un ciclo impar más corto tiene longitud $g\ge5$ y carece de cuerdas. Ningún vértice exterior ve tres o más vértices del ciclo. En efecto, las distancias entre vecinos sucesivos alrededor del ciclo son al menos dos, suman $g$ y una de ellas es impar, a lo sumo $g-4$. Cerrando ese segmento por el vértice exterior obtendríamos un ciclo impar más corto. Luego la suma de grados sobre el ciclo es a lo sumo dos veces el orden de $H'$, lo que contradice el grado mínimo mayor que $0.4n$.

La mejora decisiva para restaurar $H$ es conservar el déficit que ya se gastó en la poda. Sea $\theta=a/n$. Tenemos

$$
0\le (n-a)^2/4-e(H')\le\delta-0.1an+a^2/4.
$$

Por tanto, la parte mayor de $H'$ mide a lo sumo $(0.5-\theta/2+z)n$ con $z=\sqrt{0.00725-0.1\theta+\theta^2/4}$. Cada vértice de $H-H'$ ve al menos $(0.33-\theta)n$ vértices de $H'$. Si viera ambos lados, las vecindades de dos de esos vecinos de lados opuestos excluirían más de $0.8n$ vértices de $H'$ por ausencia de triángulos. Quedarían menos de $(0.2-\theta)n$, imposible. Asignémoslo al lado opuesto a sus vecinos. Dos vértices restaurados en un mismo lado comparten un vecino, pues

$$
2(0.33-\theta)>0.5-\theta/2+z .
$$

En efecto, $0.16-1.5\theta>0$ y $(0.16-1.5\theta)^2-z^2=2(\theta-0.095)^2+0.0003$. Así, esos dos vértices tampoco son adyacentes. Esto prueba que $H$ es bipartito, con partes $A,B$.

El déficit propio de $H$ es a lo sumo $\delta-0.17kn+k^2/4\le\delta$. La parte mayor mide a lo sumo $(0.5+\sqrt{0.00725})n$. Dos vértices de un mismo lado tienen más de $0.07n>4$ vecinos comunes, pues ambos tienen grado al menos $0.33n$. En particular $H$ es conexo.

**Carga de los vértices eliminados.** Hagamos una única apertura con umbral cuatro y llamemos $S'$ al grafo ampliado. Sigue libre de triángulos, así que no añade aristas internas al núcleo. Todo triángulo intacto contiene a lo sumo un vértice de cada parte del núcleo, por el número de testigos. Si tiene a lo sumo un vértice eliminado, paga exactamente una arista interna. Un triángulo abierto paga su reserva a lo sumo una vez y sus brazos ya se cuentan en $S'$.

Sea $M=|A||B|-e(H)$. Un vértice eliminado con $s,t$ vecinos en $A,B$ dentro de $S'$ cumple $st\le M$ por ausencia de triángulos. Coloquémoslo del lado más barato. El coste hacia el núcleo es a lo sumo $\sqrt M$. Entre los $k$ vértices eliminados hay a lo sumo $\binom k2$ pares. Cada triángulo intacto con dos o más eliminados usa al menos uno distinto de esos pares, ausente de $S'$, y paga a lo sumo dos unidades adicionales sobre la unidad ya presupuestada. Así

$$
b\le r+k\sqrt M+k(k-1),\qquad
M+0.17kn-k^2/4\le\delta\le n/4+2r .
\tag{4}
$$

Para $k=0$ esto basta. Para $k\ge2$ usamos $2k\sqrt M\le k^2+M$. Basta $(0.17k-0.25)n\ge 3.25k^2-2k$. La diferencia es cóncava en $k$, positiva en $2$ y en $0.047n$ para $n\ge200$.

Para $k=1$, si $S'$ es bipartito su bipartición coincide en el núcleo conexo con la anterior salvo permutación y el coste total es a lo sumo $r$. Si no, quitando un ciclo impar mínimo de longitud $g$ y usando el argumento de los dos vecinos y Mantel, obtenemos

$$
e(S')\le (n-g)^2/4+2(n-g)+g\le n^2/4-n/2+5/4 .
$$

La segunda desigualdad sigue por convexidad en $5\le g\le n$. En consecuencia $r\ge n/8-5/8>\sqrt{0.00725}\,n\ge\sqrt M$. Esto concluye (4) también en este caso.

## 4. La información que se conserva en cada etapa

Supongamos ahora $3/1000\le x\le1/12$. En la etapa $i$ escribimos $S=S_{i-1}$, $y=y_{i-1}$, $t=y_i$ y $q=q_i$. Sea $K$ el grafo obtenido de $J$ al quitar todas las aristas reservadas hasta la etapa $i$ inclusive. Coloreamos cada par con 0 si falta en $K$ (incluida la diagonal), 1 si pertenece a $K-S$ y 2 si pertenece a $S$.

Las probabilidades de adyacencia en $K,S$ de dos vértices independientes uniformes son, respectivamente,

$$
p=2(d-t),\qquad m=2(d-3x+2y).
$$

La ganancia de un corte es la diferencia entre sus aristas cruzadas e internas dividida por $n^2$. En $K$ cada ganancia es a lo sumo $B=d-4x+t$ por la hipótesis de fallo y el coste de borrar $tn^2$ reservas.

Escribamos $T=n^{-3}\sum_{ab\in E(K)}|N_S(a)\cap N_S(b)|$, contando aristas no orientadas. Las aristas de $S$ y los brazos recién abiertos no aportan testigos. Un triángulo que se abre en $j>i$ tenía a lo sumo $q_{j-1}-1$ testigos en total en $S_{j-2}$ por su supervivencia y la alternativa del §2. Lo mismo vale en el subgrafo $S$. Los que sobreviven hasta el final tenían a lo sumo tres en $S_{L-1}$. Sumando y agrupando,

$$
nT\le\sum_{j=i+1}^L (q_{j-1}-1)(y_j-y_{j-1})+3(x-y_L)
=3x+\sum_{j=i+1}^L(q_{j-1}-q_j)y_j-(q-1)t .
\tag{5}
$$

### 4.1. Precios sobre los triángulos y los caminos

Fijemos dos sitios ordenados $v,w$, posiblemente iguales, de color mutuo $s$. Cada sitio $a$ recibe la etiqueta $i(a)=3c(a,v)+c(a,w)$, donde $c$ es el color. Si $s=2$, la etiqueta 8 es imposible porque $S$ es libre de triángulos. A una arista de color 1 le damos el precio simétrico $P_s(i(a),i(b))$ del certificado, que puede ser negativo.

Las aristas de color 1 se particionan en los triángulos intactos después de esta etapa y los $(t-y)n^2$ caminos de dos brazos recién abiertos. Para cada tipo de pieza verificamos una desigualdad local. El tipo $k=0$ corresponde a un triángulo intacto, y $k=1$ a un camino recién abierto, con el vértice central en la segunda posición.

* En un triángulo, sean $A_v,A_w$ los subconjuntos de sus tres vértices adyacentes en $S$ a $v,w$, respectivamente. Si ambos tienen al menos dos elementos, deben ser iguales. En efecto, con sitios distintos y conjuntos diferentes podríamos escoger dos aristas distintas con testigos distintos. Con sitios iguales la igualdad es automática.
* En un camino, ninguno de los dos sitios puede ver en $S$ los dos extremos de un mismo brazo, por el §2.

Para un orden $r_1,r_2,r_3$ de la pieza, la etiqueta de un sitio $u$ es ahora

$$
j_3(u)=c(r_1,u)+3c(r_2,u)+9c(r_3,u).
$$

Los términos auxiliares se construyen con vectores $f$ de 27 entradas. Hay dos posibilidades,

$$
f_{j_3(v)}f_{j_3(w)},\qquad
\tfrac12{\bf1}_{s>0} f_{j_3(v)}f_{j_3(w)} .
$$

En la primera, la esperanza con $v,w$ independientes uniformes es el cuadrado de una media. Para la segunda exigimos $|f_j|\le1$. Dado el orden de la pieza asignamos a cada vértice $u$ un signo independiente de media $f_{j_3(u)}$. El negativo de la esperanza del segundo término es la ganancia esperada del corte en $K$, a lo sumo $B$. La diagonal nunca contribuye. Estas cotas valen con la pieza fija, aun cuando los sitios de prueba puedan coincidir con sus vértices.

Sea $L_k$ una combinación con multiplicadores no negativos de esos términos, promediada sobre seis órdenes del triángulo o las dos orientaciones del camino. Sea $C_k$ la suma de sus multiplicadores del segundo tipo. Por tanto $\mathbb E L_k\ge -BC_k$. El certificado da $\lambda_s\ge0$ y exige para toda terna de etiquetas $i(r_j)$ permitida por las reglas anteriores

$$
\sum_{ab\text{ de la pieza}}P_s(i(a),i(b))
+{\bf1}_{k=1}\lambda_s\ \ge\ L_k .
$$

La suma contiene tres aristas o dos, respectivamente. La verificación enumera incluso ternas que tal vez no puedan realizarse. Promediemos en $v,w$ y sumemos sobre las $(x-t)n^2$ piezas de tipo cero y las $(t-y)n^2$ de tipo uno. Cada arista de color 1 pertenece a una pieza, y el muestreo ordenado de $a,b$ cuenta sus dos orientaciones. Con $(\pi_0,\pi_1,\pi_2)=(1-p,p-m,m)$ resulta

$$
\begin{aligned}
-\mathbb E[{\bf1}_{c(a,b)=1}P_{c(v,w)}(i(a),i(b))]
&\le 2(t-y)\sum_s\pi_s\lambda_s\\
&\quad+2B[(x-t)C_0+(t-y)C_1]=:D_*.
\end{aligned}
\tag{6}
$$

Aquí $a,b,v,w$ son independientes uniformes. No se requiere independencia entre piezas. Es importante aplicar la cota de corte antes de condicionar en el color $s$.

### 4.2. Cortes y cuadrados condicionales

En esta parte usamos como raíces los dos primeros sitios $a,b$ y etiquetamos los dos restantes por $j(z)=3c(a,z)+c(b,z)$. Para un vector $v$ de nueve entradas en $[-1,1]$, asignemos a cada vértice un signo independiente de media $v_{j(z)}$ condicionalmente a las raíces. El corte resultante tiene ganancia esperada a lo sumo $B$. Como la diagonal tiene color cero, la independencia de signos solo se usa para vértices distintos. Para cada color $s$ obtenemos

$$
\mathbb E[-\tfrac12{\bf1}_{c(a,b)=s}{\bf1}_{c(z,z')>0}v_{j(z)}v_{j(z')}]\le B\pi_s,
\quad(\pi_0,\pi_1,\pi_2)=(1-p,p-m,m).
\tag{7}
$$

Para cualquier vector real $v$ tenemos también

$$
\mathbb E[-{\bf1}_{c(a,b)=s}v_{j(z)}v_{j(z')}]\le0 .
\tag{8}
$$

En efecto, condicionalmente a las raíces aparece el negativo del cuadrado de la media. Todas las muestras son con reemplazo.

## 5. Verificación de la combinación lineal

Sea $(a,b,z,z')$ la muestra y usemos la notación $P_{ij}={\bf1}_{c(i,j)>0}$, $M_{ij}={\bf1}_{c(i,j)=2}$, distinta de los precios con subíndice de color. Los seis observables

$$
(1,P_{ab},M_{ab},P_{ab}P_{zz'},P_{ab}M_{zz'},M_{ab}M_{zz'})
$$

tienen medias $(1,p,m,p^2,pm,m^2)$ por independencia. El séptimo es $M_{ab}M_{az}P_{bz}/2$, de media $T$ porque cada testigo aporta dos órdenes de sus extremos.

Una etapa en el archivo contiene una cota candidata $Y$, siete coeficientes $\alpha$, los precios seguidos por las tres penalizaciones $\lambda_s$, los vectores de dos raíces y los términos auxiliares de tres raíces con sus multiplicadores. Formamos una función $G$ de la muestra sumando los siete observables con esos coeficientes, el integrando de (6) y los de (7) y (8) con multiplicadores no negativos. El séptimo coeficiente es no negativo. El mínimo $g_*$ de la media de $G$ sobre las 24 permutaciones de cada tipo es una cota inferior para $\mathbb E G$ por intercambiabilidad. Entre las $3^6$ palabras de colores quedan 636 sin triángulo de color 2, en 56 órbitas. Con etiquetas repetidas de la muestra se sigue obteniendo una de esas palabras.

Fijemos $N=200$ y un intervalo $[l,h]$ del certificado. Para la última apertura $q=4$, de (2), (3), la segunda estimación del §2 y $t\le x$ podemos partir de

$$
U_{57}=\frac{w^2/4-(2w-1)(1/4-h-1/(4N))+8h/(5N)}{2w}.
$$

$$
U=\min\{h,U_{57},h/2+1/(8N)+1/(8N^2)\},\qquad H=3h.
$$

Se ha descartado un término no negativo $8y_L/(5n)$ del lado de los costes. En cada paso inverso sabemos $0\le y\le t\le U$. La expresión $H$ acota los términos positivos de (5), de modo que $T\le (H-(q-1)t)/N$. El numerador es no negativo para los parámetros reales del grafo por (5), aunque el dominio ampliado del verificador incluya puntos imposibles.

Así $\mathbb EG\le R$, donde, con $W_s$ la suma de los multiplicadores de corte de color $s$,

$$
R=\alpha\cdot(1,p,m,p^2,pm,m^2,(H-(q-1)t)/N)
+D_*+ B\sum_{s=0}^2 W_s\pi_s .
\tag{9}
$$

El verificador establece $g_*>R+y-Y$ en toda la caja de $x,\epsilon$ por el triángulo $0\le y\le t\le U$. Por tanto $y<Y$. Para comprobarlo, el polinomio $F=R+y-Y$ tiene grado a lo sumo dos y el dominio es la envolvente convexa de doce vértices. Para cada par $u,v$ de vértices, admitiendo repetición, se comprueba que

$$
2F((u+v)/2)-(F(u)+F(v))/2 < g_* .
\tag{10}
$$

En efecto, al evaluar $F$ en una combinación convexa con pesos $\rho_u$, se obtiene la media de las expresiones de (10) con pesos $\rho_u\rho_v$. La igualdad se verifica por linealidad en constantes, coordenadas y productos de dos coordenadas.

Actualizamos primero $H\gets H+qU$ con el valor anterior de $U$ y después $U\gets Y$. Es la contribución de $y_i$ en la etapa anterior porque $q_{i-1}-q_i=q_i$. La última fila de cada intervalo tiene $Y=0$ y exigiría $y_0<0$, contradicción. Se cubre hasta $0.083334>1/12$, con solapamiento en todos los extremos. Junto con el §3 se obtiene (1).

## 6. Reproducción y auditoría de la cota anterior

Desde esta carpeta basta Python 3.9 o posterior con la biblioteca estándar.

~~~console
python -O verificar200.py
python -O replay200.py
python -O auditoria.py
~~~

El último comando vuelve a ejecutar las cuatro parejas de verificaciones, incluida la de 200. La opción de optimización desactiva los assert de Python. Las comprobaciones necesarias siguen activas. Para reproducir únicamente el resultado de esta nota se necesitan [base200.json](base200.json), [verificar200.py](verificar200.py) y [replay200.py](replay200.py).

| Orden mínimo | Inicio de la parte por certificados | Bandas | Etapas | Menor margen exacto |
|---:|---:|---:|---:|---:|
| 300 | 0.002 | 17 | 69 | $1113584141288163/222500000000000000000$ |
| 256 | 0.002 | 17 | 57 | $996883073131595853/1622220800000000000000000$ |
| 240 | 0.002125 | 21 | 74 | $34215426216674131/57031200000000000000000$ |
| 200 | 0.003 | 36 | 128 | $154884277691059/256000000000000000000$ |

El margen de una etapa es $g_*-\max(10)$. El primer verificador suma sobre permutaciones y evalúa la forma polar directamente. El segundo agrupa las 636 palabras etiquetadas por representante mínimo, reconstruye los testigos de cada terna mediante las aristas que cierran y usa la interpolación de (10). En 200, las 128 etapas incluyen en conjunto 2 402 términos auxiliares de cuadrado y 796 de corte. La búsqueda por programación lineal en busqueda200.py utiliza SciPy y NumPy. Los verificadores operan sobre los enteros del certificado sin necesidad de regenerar una solución del optimizador.

**Qué se comprobó para 300.** La [demostración anterior](DESCENSO300.md) usa una penalización común, sin auxiliares de tres raíces y solo con la cota (3). Revisamos la reducción por aislados, las solicitudes simultáneas, el factor dos de la orientación en (6), el signo de las cotas de corte, la suma telescópica de (5) y el paso de los puntos medios al dominio continuo. En baja densidad el déficit es menor que $0.005n^2$ y los dos topes de poda son $0.036n$ y $0.06n$. Para el segundo, $0.06(0.1-0.064/4)=0.00504>0.005$. Los dos programas aceptaron los datos de 300 y rechazaron por separado cinco alteraciones deliberadas sobre copias temporales. Se suprimió una banda, se hizo negativo el coeficiente de testigos, se hizo negativa la penalización, se invalidó un precio de triángulo y se impuso prematuramente la cota cero. Cada prueba modifica una sola cosa.

Para 256 y 240 se distinguen las tres penalizaciones, se aceptan medias de signos en $[-1,1]$ y se usa también la cota de (60). Los datos omiten el quinto campo de auxiliares, equivalente a tomar $C_0=C_1=0$ y $L_0=L_1=0$. El §3 de esta nota abarca los dos intervalos bajos. El argumento de 200 es autónomo respecto de los certificados anteriores.

**Formato de 200.** Cada banda es una lista [inferior, superior, etapas]. Los extremos y las cotas $Y$ están en millonésimas. Las etapas van en orden inverso al de apertura, empezando en $q=4$ y duplicando $q$. Sus cinco campos son

1. $Y$.
2. Siete coeficientes en el orden del §5.
3. Precios ordenados por las claves $(s,i,j)$ lexicográficamente mínimas bajo intercambio de extremos y permutación simultánea de los dos dígitos ternarios de ambas etiquetas. Si $s=2$ se excluye la etiqueta 8. Al final van $\lambda_0,\lambda_1,\lambda_2$.
4. Términos [clase, nueve entradas, multiplicador]. Las clases 0 a 2 representan (7), con entradas divididas por $10^3$. Las clases 3 a 5 representan (8), de color clase menos tres, con entradas divididas por $10^4$.
5. Auxiliares [tipo de pieza, indicador de corte, multiplicador, 27 entradas]. Las entradas se dividen por $10^3$. El indicador cero designa un cuadrado.

Los siete coeficientes, los precios, las penalizaciones y todos los multiplicadores se dividen por $10^{10}$.

**Alcance de Lean.** [Audit200.lean](Audit200.lean) prueba con linarith y nlinarith las desigualdades escalares de la poda, la restauración, el pago de los eliminados, la densidad, la cota inicial adicional y varias identidades de las combinaciones. En Lean 4.35.0 las doce consultas de axiomas dieron únicamente propext, Classical.choice y Quot.sound. [AuditCuts.lean](AuditCuts.lean) conserva la versión anterior. Quedan fuera de esta comprobación en Lean los lemas combinatorios, la enumeración, la interpretación de los certificados y el teorema final. La auditoría es interna. Las afirmaciones de Hicks se usan como resultados citados y se revisó la compatibilidad de sus hipótesis.

## 7. Frontera de la búsqueda

Con orden mínimo 180, catorce iteraciones de separación y sin reutilizar cortes de la banda anterior, la rutina sweep no logró llevar $Y$ a cero en $[0.068,0.0685]$, $[0.070,0.0705]$ y $[0.0735,0.074]$. Las últimas cotas candidatas fueron 323, 728 y 629 millonésimas, respectivamente. Son diagnósticos numéricos. No establecen una barrera teórica para el método ni un contraejemplo. También habría que adaptar la prueba de baja densidad al reducir $N$.
