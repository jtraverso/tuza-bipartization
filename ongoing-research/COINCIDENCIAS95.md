# Orden 95. La contribución de las muestras con una etiqueta repetida

**Proposición.** Sea $J$ un grafo simple de orden 95 con $e$ aristas. Si $r=\nu_3(J)$ y $m=e-r\ge2235$, entonces $b(J)\le2r$.

La [primera reducción](FRONTERA95.md) y el [filtro entero](ENTERO95.md) dejan 1 608 historias $(r,m,t,v,u)$, once con $m=2235$. Al conservar tres términos de las mismas desigualdades obtenemos la [lista reducida](resto95.json).

| $m$ | Pares $(r,m)$ | Historias |
|---:|---:|---:|
|2 233|89|610|
|2 234|46|68|
|2 235|0|0|

Los 135 pares son posibilidades aritméticas. No se afirma que se realicen. La cota universal sigue siendo [96](DESCENSO96.md).

## 1. Una holgura por cada testigo

Usamos el precio de cuatro posiciones de [la reducción a 97](DESCENSO97.md) con la corrección diagonal de [orden 95](FRONTERA95.md). Los colores 0, 1 y 2 indican par ausente (incluida la diagonal), arista presente fuera del libre y arista libre. Sea $g$ el mínimo del precio local promediado sobre las permutaciones de cuatro posiciones. Cada órbita contribuye al menos su tamaño por $g$. La elección independiente de etiquetas permite aprovechar que ciertas órbitas están presentes muchas veces.

Sea $W_q$ el número de incidencias de un lado $xy$ de un libro superviviente con un vértice testigo $z$ antes de la apertura $q$. Sus colores son $1,2,2$ sobre $xy,xz,yz$. A cada incidencia asociamos las 12 ordenaciones de $xyzz$, las 12 de $xxyz$ y las 12 de $xyyz$. Estas muestras son disjuntas entre incidencias, pues las tres etiquetas distintas y el único lado de color 1 recuperan el testigo. No hace falta reconocer la repetición a partir del color 0. Contamos las igualdades entre las propias etiquetas.

Sea $D(a)$ la media del precio sobre las 24 permutaciones del patrón $a$, menos $g$, con pares en orden lexicográfico. Las dos últimas familias son isomorfas. Por tanto el total sobre las $n^4$ muestras es al menos
$$
 gn^4+\Gamma W_q,\qquad
 \Gamma=12D(022221)+24D(012122)\ge0 .
$$
En esta expresión los dígitos denotan colores. Si $V$ es la cota superior del total evaluada con cero testigos y $c_6$ es el multiplicador de sus incidencias, el coeficiente disponible pasa a ser $c=nc_6-\Gamma$. Ambos programas comprueban $c>0$ en cada caso. En la implementación del primer programa $V$ es el precio a cero dividido por 99 menos el término auxiliar $10^{10}n^2y$, donde $y$ es el número de aperturas anteriores.

## 2. El excedente de los libros

En la última etapa escribimos $W=3A+2B+S$ y $A+B+S\le k=r-u$ con [la clasificación anterior](ENTERO95.md). Para $q=3,6,12$ sean $E_q=0,5(u-v),5(u-v)+11(v-t)$, respectivamente. Por [el recuento de cohortes](RIGIDEZ96.md), $W_q\le W+E_q$. Para cada etapa sea
$$
 L_q=\max_{\text{certificados de }q}
 \left\lceil (gn^4-V)/c-E_q\right\rceil.
$$
Así $W_q\ge L_q+E_q$ y el déficit respecto del tope es a lo sumo $d_q=W-L_q$. Se permite que $L_q$ sea negativo.

Si $j$ vértices ven al menos dos vértices de un libro por aristas libres, el último término de precio de [§3](DESCENSO97.md) conserva $H'j(q-1-j)/n^2$ en esperanza. Las dos orientaciones y la normalización de las dos raíces dan, al multiplicar por $n^4$,
$$
 c(W+E_q)\ge gn^4-V+2H'Z_q,
$$
donde podemos tomar
$$
 Z_3=A+S,\quad Z_6=4(A+S)+6B-4d_6,\quad
 Z_{12}=10(A+S)+18B+30(u-v)-10d_{12}.
$$
En efecto, en 3 las clases $A,S$ tienen un vértice testigo y $B$ tiene dos. Retroceder a un libre menor cuesta a lo sumo un vértice por incidencia perdida. La función $j(q-1-j)$ pierde a lo sumo $q-2$ por unidad. En 12 la cohorte de $u-v$ libros abiertos en 3 admite hasta cinco testigos en un solo lado, con valor inicial $5(11-5)=30$. Un testigo triple persistiría hasta la apertura e impediría abrir ese libro. Los demás sumandos omitidos son no negativos.

## 3. Dos extremos que se mueven por separado

En el [movimiento de §2](DESCENSO97.md), cuando el pivote es el centro de un libro $S$, sus dos extremos son móviles por brazos y empiezan fuera de la vecindad auxiliar. Usamos para ellos intervalos disjuntos de longitud $p=0.303$ de la misma variable uniforme, con independencia entre parejas y respecto de los demás móviles. Cada móvil pertenece a lo sumo a una pareja porque el brazo desde el pivote no se repite. Se conservan las marginales y la probabilidad inversa $b=0.2112$.

Solo cambia la interacción del cierre entre los dos extremos. El doble movimiento que costaba $2p^2$ desaparece. La estimación que cargaba $p^2$ a cada extremo incluye esa arista en ambos grados móviles. El cierre no cruzaba inicialmente. En la suma sobre pivotes se recuperan por tanto $2p^2$ por libro de clase $S$. Usamos a lo sumo $B/2$ parejas gemelas. Con $n=95$ y $\mu$ en $\{0.420,0.425,0.430,0.435,0.440\}$ la desigualdad queda
$$
 PA+QB+RS\le C,\qquad C=(m-r-1)/4+n^2\mu^2/4-\mu(m-2r+2u),
$$
$$
 P=3\mu-6/n,\quad Q=2\mu-3/n,\quad R=0.8539505\mu-0.88588828/n.
$$
El último descuento es $1-(2p^2+b^2)/2$. Como $P>3R>0$ y $2Q\ge P+R$, se sigue que
$$
 (P-R)W\le 2C+(P-3R)k.
$$
El [certificado de Certo](certo_parejas95.cert.json) acota inferiormente el producto de cinco factores en $[0.4,0.46]$ por $10^{-9}$. Cada factor es positivo en $0.42$ por sustitución, y por continuidad no cambia de signo. Los programas prueban directamente las comparaciones utilizadas en los cinco valores.

## Reproducción

Ejecutar en orden. Los dos primeros pasos reconstruyen el dominio de entrada.

~~~console
python -B -O paso95.py
python -B entero95.py
python -B coincidencias95.py
python -B auditar_coincidencias95.py
certo verify certo_parejas95.cert.json --spec certo_parejas95.py --complete
~~~

El [primer cálculo](coincidencias95.py) fija $W,B$ y maximiza $A$ bajo los cinco movimientos y $S\ge0$. Al aumentar $A$ disminuyen el número de libros y los tres $Z_q$. El [segundo](auditar_coincidencias95.py) fija $W,A$ y maximiza $B$. También disminuyen las cuatro cantidades, ya que $S=W-3A-2B$. Ambos verifican la capacidad y todos los precios en ese extremo. El segundo suma directamente las 36 muestras por testigo y reconstruye las constantes desde las probabilidades. Ambos comparan la lista completa en el orden de entrada. Certo verifica el polinomio auxiliar. La reducción combinatoria y la exhaustividad de los recorridos tienen el alcance indicado aquí.
