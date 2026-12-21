# De 1153 a 300 en la desigualdad de bipartización

**Nota de investigación · 20 de diciembre de 2026.** Prueba matemática con dos verificadores racionales. Empleamos dos resultados externos del manuscrito de Hicks. Quedan pendientes la revisión matemática independiente y la formalización en Lean.

## Enunciado

En un grafo simple $J$ sean $e$ su número de aristas, $r=\nu_3(J)$ el tamaño máximo de un empaquetamiento de triángulos disjuntos en aristas y $b=b(J)$ el mínimo número de aristas internas de una bipartición.

**Teorema.** Para todo grafo simple de orden $n\ge300$ se cumple

$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b\le 2r .
\tag{1}
$$

El resultado que se refina es el Teorema 2 de [Traverso, preprint 1.0](https://doi.org/10.5281/zenodo.25457087). El grafo es arbitrario. El caso split con clique de al menos 300 se deduce por el levantamiento de cortes del Lema 4 de aquel artículo. Hicks trata el caso split para todo orden. La prueba de (1) utiliza únicamente la primera parte del [lema 4.2 de Hicks](https://hexagonmath.org/pdf/2612.03200v1#page=11) y su [estimación (57) para grafos generales](https://hexagonmath.org/pdf/2612.03200v1#page=49), en las formas citadas a continuación.

**Idea.** Al abrir un triángulo del empaquetamiento se conserva una arista como reserva y se dejan disponibles las otras dos. La clave es conservar la información de qué aristas siguen formando triángulos y cuáles forman caminos de dos aristas. Para cada par de vértices de prueba se asignan precios a las otras aristas. La suma es no negativa en cada triángulo intacto y admite una pérdida controlada en cada camino. Esto permite usar solo cuatro posiciones muestreadas. Para densidades pequeñas basta un argumento de estabilidad de Mantel.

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

## 3. Densidad pequeña, sin certificados de grafos

Supongamos $n\ge300$ y $x\le1/500$. El déficit de Mantel de $S_0$ satisface

$$
0\le \delta=n^2/4-e(S_0)\le n/4+2r<0.005n^2 .
$$

Eliminemos sucesivamente vértices de grado menor que $0.34n$, usando siempre el orden original para el umbral. Sea $k$ el número eliminado y $H$ el núcleo restante. Tras $j$ eliminaciones, Mantel da $\delta\ge 0.16jn-j^2/4$. No llegamos a $j=\lceil0.036n\rceil$, pues $j/n\le0.04$ y la cota sería al menos $0.036(0.16-0.01)n^2>0.005n^2$. Así $k<0.036n$.

**El núcleo es bipartito.** Continuemos temporalmente la poda eliminando vértices de grado **a lo sumo** $0.4n$. El total $a$ de eliminaciones, incluidas las primeras, satisface $a<0.06n$. En efecto, al llegar a $\lceil0.06n\rceil$ la razón sería a lo sumo $0.064$, y el déficit sería al menos $0.06(0.1-0.064/4)n^2>0.005n^2$. El grafo restante $H'$ tiene grado mínimo mayor que $0.4n$ y es bipartito. En efecto, consideremos un ciclo impar mínimo de longitud $g\ge5$ en un grafo libre de triángulos. No tiene cuerdas y ningún vértice exterior ve tres vértices del ciclo, ya que entre tres o más vecinos consecutivos en orden cíclico habría un intervalo impar que, unido al vértice exterior, daría un ciclo impar más corto. La suma de los grados del ciclo es a lo sumo dos veces el orden. Esto contradice el grado mínimo, pues $g\ge5$.

Para ver que la bipartición de $H'$ se extiende a $H$, sea $\theta=a/n$. El déficit de $H'$ respecto del cuadrado de su propio orden dividido por cuatro es a lo sumo $\delta$. Su parte mayor tiene tamaño a lo sumo $(0.5-\theta/2+\sqrt{0.005})n$. Cada vértice de $H-H'$ tiene al menos $(0.34-\theta)n$ vecinos en $H'$. Si viera ambos lados, los vecinos de dos de ellos, uno de cada lado, excluirían al menos $0.8n$ sitios de su vecindad en $H'$ por ausencia de triángulos. Solo quedarían $(0.2-\theta)n$, imposible. Asignemos cada vértice al lado opuesto a sus vecinos. Dos vértices añadidos al mismo lado tienen un vecino común, pues $2(0.34-\theta)>0.5-\theta/2+\sqrt{0.005}$ para $0\le\theta<0.06$. Luego no son adyacentes. Queda probada la bipartición $A,B$ de $H$.

La parte mayor de $H$ tiene a lo sumo $(0.5+\sqrt{0.005})n$ vértices. Dos sitios del mismo lado tienen más de $0.10n$ vecinos comunes en $H$, ya que ambos tienen grado al menos $0.34n$. Esto también implica que el núcleo es conexo.

**Carga de los vértices eliminados.** Hagamos una única apertura con umbral cuatro y llamemos $S'$ al grafo ampliado. Sigue libre de triángulos, así que no añade aristas internas al núcleo. Todo triángulo intacto contiene a lo sumo un vértice de cada parte del núcleo, por el número de testigos. Si tiene a lo sumo un vértice eliminado, paga exactamente una arista interna. Un triángulo abierto paga su reserva a lo sumo una vez y sus brazos ya se cuentan en $S'$.

Sea $M=|A||B|-e(H)$. Un vértice eliminado con $s,t$ vecinos en $A,B$ dentro de $S'$ cumple $st\le M$ por ausencia de triángulos. Coloquémoslo del lado más barato. El coste hacia el núcleo es a lo sumo $\sqrt M$. Entre los $k$ vértices eliminados hay a lo sumo $\binom k2$ pares. Cada triángulo intacto con dos o más eliminados usa al menos uno distinto de esos pares, ausente de $S'$, y paga a lo sumo dos unidades adicionales sobre la unidad ya presupuestada. Así

$$
b\le r+k\sqrt M+k(k-1),\qquad
M+0.16kn-k^2/4\le\delta\le n/4+2r .
\tag{4}
$$

Para $k=0$ esto basta. Para $k\ge2$ usamos $2k\sqrt M\le k^2+M$. Basta $(0.16k-0.25)n\ge 3.25k^2-2k$. La diferencia es cóncava en $k$, positiva en $2$ y en $0.036n$ para $n\ge300$.

Para $k=1$, si $S'$ es bipartito su bipartición coincide en el núcleo conexo con la anterior salvo permutación y el coste total es a lo sumo $r$. Si no, quitando un ciclo impar mínimo de longitud $g$ y usando el argumento de los dos vecinos y Mantel, obtenemos

$$
e(S')\le (n-g)^2/4+2(n-g)+g\le n^2/4-n/2+5/4 .
$$

La segunda desigualdad sigue por convexidad en $5\le g\le n$. En consecuencia $r\ge n/8-5/8>\sqrt{0.005}\,n\ge\sqrt M$. Esto concluye (4) también en este caso.

## 4. La información que se conserva en cada etapa

Supongamos ahora $1/500\le x\le1/12$. En la etapa $i$ escribimos $S=S_{i-1}$, $y=y_{i-1}$, $t=y_i$ y $q=q_i$. Sea $K$ el grafo obtenido de $J$ al quitar todas las aristas reservadas hasta la etapa $i$ inclusive. Coloreamos cada par con 0 si falta en $K$ (incluida la diagonal), 1 si pertenece a $K-S$ y 2 si pertenece a $S$.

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

Las aristas de color 1 se particionan en los triángulos intactos después de esta etapa y los $(t-y)n^2$ caminos de dos brazos recién abiertos. Es fundamental que los precios satisfagan las siguientes dos condiciones.

* En un triángulo intacto, sean $A_v,A_w$ los subconjuntos de sus tres vértices adyacentes en $S$ a $v,w$, respectivamente. Si ambos tienen al menos dos elementos, deben ser iguales. En efecto, con sitios distintos y conjuntos diferentes podríamos escoger dos aristas distintas con testigos distintos. Con sitios iguales la igualdad es automática. Exigimos suma de precios no negativa en toda terna permitida por esta regla, incluso si alguna terna no es realizable.
* En un camino de dos brazos, ninguno de los dos sitios puede ver en $S$ los dos extremos de un mismo brazo, por el §2. Exigimos suma de precios al menos $-\lambda$ para toda terna con esta propiedad, donde $\lambda\ge0$.

Se comprueban ambas condiciones enumerando ternas de etiquetas para cada $s$. Sumando sobre las componentes de la partición en aristas y promediando, para $a,b,v,w$ independientes uniformes resulta

$$
-\mathbb E[{\bf1}_{c(a,b)=1}P_{c(v,w)}(i(a),i(b))]\le 2\lambda(t-y).
\tag{6}
$$

El factor dos viene de las dos orientaciones de cada arista. En particular, (6) es válida aunque distintos triángulos compartan vértices.

### 4.2. Cortes y cuadrados condicionales

En esta parte usamos como raíces los dos primeros sitios $a,b$ y etiquetamos los dos restantes por $j(z)=3c(a,z)+c(b,z)$. Para un vector $v$ de nueve entradas en $\{-1,0,1\}$, asignemos a cada vértice un signo independiente de media $v_{j(z)}$ condicionalmente a las raíces. El corte resultante tiene ganancia esperada a lo sumo $B$. Como la diagonal tiene color cero, la independencia de signos solo se usa para vértices distintos. Para cada color $s$ obtenemos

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

Una etapa en el archivo contiene una cota candidata $Y$, siete coeficientes $\alpha$, los precios seguidos por $\lambda$ y una lista de vectores con sus multiplicadores. Formamos una función $G$ de la muestra sumando los siete observables con esos coeficientes, el integrando de (6) y los de (7) y (8) con multiplicadores no negativos. El séptimo coeficiente es no negativo. El mínimo $g_*$ de la media de $G$ sobre las 24 permutaciones de cada tipo es una cota inferior para $\mathbb E G$ por intercambiabilidad. Entre las $3^6$ palabras de colores quedan 636 sin triángulo de color 2, en 56 órbitas. Con etiquetas repetidas de la muestra se sigue obteniendo una de esas palabras.

Fijemos $N=300$ y un intervalo $[l,h]$ del certificado. Para la última apertura $q=4$, de (2) y (3) podemos partir de

$$
U=\frac{w^2/4-(2w-1)(1/4-h-1/(4N))+8h/(5N)}{2w},
\qquad H=3h.
$$

Se ha descartado un término no negativo $8y_L/(5n)$ del lado de los costes. En cada paso inverso sabemos $0\le y\le t\le U$. La expresión $H$ acota los términos positivos de (5), de modo que $T\le (H-(q-1)t)/N$. El numerador es no negativo para los parámetros reales del grafo por (5), aunque el dominio ampliado del verificador incluya puntos imposibles.

Así $\mathbb EG\le R$, donde, con $W_s$ la suma de los multiplicadores de corte de color $s$,

$$
R=\alpha\cdot(1,p,m,p^2,pm,m^2,(H-(q-1)t)/N)
+2\lambda(t-y)+ B\sum_{s=0}^2 W_s\pi_s .
\tag{9}
$$

El verificador establece $g_*>R+y-Y$ en toda la caja de $x,\epsilon$ por el triángulo $0\le y\le t\le U$. Por tanto $y<Y$. Para comprobarlo, el polinomio $F=R+y-Y$ tiene grado a lo sumo dos y el dominio es la envolvente convexa de doce vértices. Para cada par $u,v$ de vértices, admitiendo repetición, se comprueba que

$$
2F((u+v)/2)-(F(u)+F(v))/2 < g_* .
\tag{10}
$$

En efecto, al evaluar $F$ en una combinación convexa con pesos $\rho_u$, se obtiene la media de las expresiones de (10) con pesos $\rho_u\rho_v$. La igualdad se verifica por linealidad en constantes, coordenadas y productos de dos coordenadas.

Actualizamos primero $H\gets H+qU$ con el valor anterior de $U$ y después $U\gets Y$. Es la contribución de $y_i$ en la etapa anterior porque $q_{i-1}-q_i=q_i$. La última fila de cada intervalo tiene $Y=0$ y exigiría $y_0<0$, contradicción. Se cubre hasta $0.083334>1/12$, con solapamiento en todos los extremos. Junto con el §3 se obtiene (1).

## 6. Reproducción

Desde esta carpeta, en Python 3.9 o posterior, sin paquetes adicionales,

~~~console
python -c "from exacto import verify; verify('trescientos.json',300,2000,83334)"
python segunda_lectura.py
~~~

El primero usa una representación por órbitas y la forma polar de (9). El segundo reconstruye las palabras etiquetadas, agrupa por el representante mínimo, calcula $H-(q-1)t$ como suma de diferencias y usa puntos medios. Son dos implementaciones de la aritmética hechas en el mismo trabajo. La revisión por otra persona y la formalización de los argumentos combinatorios quedan pendientes.

**Resultado de las dos ejecuciones.** Pasan los 17 intervalos y las 69 etapas. El menor margen $g_*-\max(10)$ es

$$
\frac{1113584141288163}{222500000000000000000}>0.00000500487 .
$$

**Formato.** Cada intervalo se guarda como [inferior, superior, etapas]. Los límites y las cotas $Y$ se expresan en millonésimas. Los siete coeficientes, los precios, $\lambda$ y los multiplicadores se dividen por $10^{10}$. Cada vector aparece como [clase, nueve entradas, multiplicador]. Las clases 0–2 representan (7), y 3–5 representan (8) con color clase menos tres y entradas divididas por $10^4$. La tabla de precios ordena lexicográficamente las claves $(s,i,j)$ mínimas bajo permutación de extremos y simultánea de los dos dígitos ternarios de ambas etiquetas. Se excluye la etiqueta 8 si $s=2$. Las etapas están ordenadas por $q=4,8,\ldots$, en sentido inverso a las aperturas.
