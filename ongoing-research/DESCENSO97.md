# Bipartización desde 97 y exclusión del exceso dos desde 96

Sean $J$ un grafo simple de orden $n$, $r=\nu_3(J)$, $m=e(J)-r$, $T_n=\lfloor n(n-1)/4\rfloor$ y $b(J)$ el mínimo número de aristas internas de una bipartición.

**Teorema.** Si $m>T_n$, se cumple
$$
 b(J)\le 2r\quad(n\ge97),\qquad b(J)\le2r+1\quad(n=96).
$$
Para $n=96$, todo fallo de la desigualdad exacta requiere uno de los [75 pares restantes](frontera96.json). Se trata de condiciones necesarias. No se afirma que haya grafos que las realicen.

La prueba parte de [DESCENSO99](DESCENSO99.md) y [AJUSTES](AJUSTES.md), con las dependencias matemáticas de esas notas. Al añadir aislados conservamos los tres parámetros hasta el último orden con densidad admisible. Solo faltaba tratar 60, 120 y 272 pares en órdenes 98, 97 y 96, respectivamente. Aquí variamos el acoplamiento del corte, el movimiento de los brazos y los precios. El cálculo parte de esas listas.

## 1. Una reserva que siempre existe

En las 452 entradas se verifican $e(J)\le3073$ y $r\le695$. Afirmamos que **74 clases independientes bastan para colorear $J$**. De lo contrario tomemos un subgrafo inducido minimal que no admite 74 colores. Si tiene $h$ vértices, su grado mínimo es al menos 74, pues se podría reinsertar cualquier vértice de grado menor. Por tanto $h\le\lfloor6146/74\rfloor=83$. Un matching de tamaño $a$ en su complemento permite colorearlo con $h-a$ colores, uno por pareja y el resto individuales. Luego $a\le h-75$. Si el matching es máximo, los vértices sin emparejar forman un clique en el original, de tamaño al menos $150-h\ge67$.

En 67 vértices etiquetados por los residuos módulo 67, las ternas de elementos distintos con suma cero no repiten pares. A lo sumo 67 pares se pierden, pues una repetición exige un par de la forma $\{x,-2x\}$. Obtenemos al menos $67\cdot64/6>695$ triángulos disjuntos en aristas, contradicción.

Reservamos las 74 clases, permitiendo clases vacías. En cualquier subgrafo $K$ obtenido al quitar cierres, fijamos las raíces de una desigualdad de corte y las medias prescritas $a_i\in[-1,1]$. Emparejamos uniformemente las clases. Por pareja usamos una variable uniforme independiente. En una clase el intervalo positivo empieza a la izquierda y en la otra termina a la derecha, con longitud $(1+a_i)/2$ para cada vértice $i$. Las medias se conservan aunque difieran dentro de una clase. En cada arista de $K$ los extremos pertenecen a clases distintas. Con probabilidad $1/73$ las clases son pareja y el producto esperado es $|a_i+a_j|-1$. En otro caso vale $a_i a_j$. Por tanto la fórmula exacta en las aristas es
$$
 \Phi(a,b)=ab-\frac{1+ab-|a+b|}{73}.
$$
La dependencia dentro de una clase no cuesta aristas. Las desigualdades de cuadrados conservan sus productos ordinarios. El factor de corrección de raíces coincidentes de [DESCENSO100, §3](DESCENSO100.md) permanece en $1/99$ en las cuatro evaluaciones, incluida la terminal. Corresponde al peso no negativo $1-(n/99)1_{u=v}$ para las raíces de color cero.

## 2. Probabilidades distintas según el papel de cada brazo

Tomamos las aperturas 12, 6 y 3, el grafo auxiliar $D$ y las cuentas (52) y (53) de [Hicks, §§9.1–9.2](https://hexagonmath.org/pdf/2612.03200v1#page=45), aplicadas como en [DESCENSO128, §§2–3](DESCENSO128.md). Usamos las normalizaciones de [MOVIMIENTO](MOVIMIENTO.md). En particular $d=e(J)/n^2$, $x=r/n^2$, $u$ es el total de aperturas dividido por $n^2$ y $A,b_2,S$ cuentan, con el mismo divisor, los libros intactos de testigo triple, dos testigos en un lado y un testigo en un solo lado, respectivamente, en el libre anterior a la tanda 3. Se tiene
$$
 e(D)/n^2=d-3x+2u+2b_2+3A,\qquad
 \#K_3(D)\le4n^2(A+b_2/2).
$$

Añadimos a $D$ los brazos y cierres de los libros de clase $S$. Denotamos los tres grados normalizados por $d_i,w_i,q_i$, respectivamente, y ponemos $h_i=d_i+w_i+q_i$, $\eta=1/n$. Orientamos cada brazo del centro $j$ del camino al extremo $i$ del cierre. El grado de llegada normalizado es $q_i$, el de salida $w_i-q_i$, y hay $2Sn^2$ brazos. En particular $q_i\le w_i$.

Tomamos la vecindad en $D$ de un pivote uniforme. El valor inicial de las aristas cruzadas de $D$ y de los brazos, dividido por $n^2$ y en esperanza, es al menos
$$
 \mathbb E(d^2_i+d_iw_i)-6\#K_3(D)/n^3-4\eta S .
$$
Se cuentan los pivotes que ven exactamente un extremo. Cada triángulo de $D$ resta seis incidencias y cada brazo tiene a lo sumo un vecino común en $D$ por (53).

Movemos al lado de la vecindad cada vecino por brazo de manera independiente. Si el pivote es el centro de ese brazo la probabilidad es $p=0.303$. Si es el extremo, es $b=0.2112$. Aquí $b$ sin argumento es una probabilidad. Para un pivote $j$, móvil $i$ y probabilidad $v$ podemos sumar al valor inicial, en la suma de movimientos con divisor $n^2$, el término
$$
 G_v(j,i)=v(h_i-2z)-v^2(\min(w_j,h_i-z)-\eta),\qquad z=\min(d_j,w_i).
$$
En efecto, con $z'$ igual a la fracción real de vecinos de $i$ en el lado de llegada, el cambio individual es $v(h_i-2z')$. Una arista entre dos móviles cuesta $2vv'\le v^2+(v')^2$ para corregir la doble contabilización. A lo sumo $n\min(w_j,h_i-z')-1$ vecinos de $i$ son móviles, pues el pivote no lo es. Por (53) hay a lo sumo un contacto de $D$ y a lo sumo $nw_i-1$ por brazos en la vecindad. Por tanto $z'\le z$ más la fracción de contactos por cierres. La expresión decrece con pendiente en valor absoluto a lo sumo $2v\le1$. Cada cierre usado para cubrir este error cruzaba inicialmente y se cobra una sola vez por pivote, pues solo su extremo exterior puede moverse. Así se justifica la fórmula para las dos probabilidades simultáneamente.

### La cuenta por arista física

Para $j\to i$ se tiene siempre
$$
 G_v(j,i)\ge v(h_i-2d_j)-v^2(w_j-\eta).
$$
En el sentido centro a extremo, con $v=p$, podemos añadir a esa referencia
$$
 \alpha(d_j-w_i)+p^2(w_j-d_i-q_i),\qquad \alpha=0.31391.
$$
En efecto, la ganancia es al menos $2p(d_j-z)+p^2(w_j-h_i+z)$. Restando la mejora propuesta quedan
$(2p-\alpha)(d_j-z)+(\alpha-p^2)(w_i-z)\ge0$.
En el sentido inverso usamos solo la referencia.

Repartimos $\mathbb E d_iw_i$ a razón de $d_i+d_j$ por brazo, con divisor $n^2$. En la suma sobre brazos la identidad
$\sum_{j\to i}(q_i+q_j)=\sum_{j\to i} w_i$
se obtiene contando por vértice, pues ambos lados son $n\sum_i w_iq_i$. Por ello se puede sumar $t(w_i-q_i-q_j)$ por brazo, con $t=0.21119$. Al reunir los dos movimientos y el valor inicial asignado a un brazo obtenemos al menos
$$
 I d_i+J_0 d_j+(p-b^2+t-\alpha)w_i+b w_j
 +(p-p^2-t)q_i+(b-t)q_j+(p^2+b^2)\eta,
$$
donde $I=1+p-2b-p^2$ y $J_0=1+b-2p+\alpha$. Los coeficientes de los dos $q$ son no negativos. Además
$$
 p-b^2+t-\alpha\ge I^2/4,\qquad b\ge J_0^2/4.
$$
Para $\mu=0.43$ reservamos por cada extremo de brazo la cantidad $(d_i-\mu)^2/w_i$. Su suma con divisor $n^2$ no supera $\mathbb E(d_i-\mu)^2$, pues solo intervienen vértices con $w_i>0$. La desigualdad
$$
 (d_i-\mu)^2/w_i+I d_i+I^2w_i/4\ge I\mu
$$
y la análoga para $j$ dan $(I+J_0)\mu+(p^2+b^2)\eta$ por brazo. Queda de $\mathbb E d_i^2$ al menos $2\mu\mathbb E d_i-\mu^2$.

Con $K=(m-r-\ell)/n^2$ como tope del corte máximo bajo la hipótesis $b(J)\ge2r+\ell$, se deduce
$$
 2u+Qb_2+PA+RS\le K/(4\mu)+\mu/4-d+3x,
$$
$$
 Q=2-3\eta/\mu,\qquad P=3-6\eta/\mu,\qquad
 R=0.85395-0.932\eta/\mu.
$$
En efecto $(I+J_0)/2=0.8539505$ y $1-(p^2+b^2)/2=0.93179278$. Se usa $a=2/(P-R)$, $c=1-aR$ como en [MOVIMIENTO](MOVIMIENTO.md). Se verifican $a,c\ge0$, $aQ+c\ge2$ y $2a+c\le5$. El límite inicial para el número de testigos es $H-(2a+c)T$ con
$$
 H=a((m-r-\ell)/(4\mu)+\mu n^2/4-m+2r)+cr.
$$

## 3. Precios de los restos y control del testigo triple

La evaluación se rige por [DESCENSO, §§4–5](DESCENSO.md), con la [etapa terminal](DESCENSO104.md) y la [recurrencia entera](DESCENSO99.md). Precisamos las modificaciones para verificar los datos sin repetir la búsqueda lineal.

Los colores de una pareja de sitios son 0 si no hay arista en $K$ (incluida la coincidencia), 2 si la arista pertenece al libre de referencia y 1 en el resto. La evaluación terminal usa el libre final y las otras tres usan el libre anterior a cada tanda. En una pieza triangular intacta, para dos sitios independientes uniformes, sean $u,v$ los indicadores de ver por aristas libres al menos dos vértices de la pieza. Sean $i,j$ los indicadores de ver los tres. Si ambos sitios ven al menos dos, sus conjuntos de contactos coinciden, por el intercambio de dos lados. Si ambos ven tres, los sitios coinciden y su color mutuo es cero. En efecto, dos testigos distintos permiten liberar las cuatro aristas de un camino y aumentar el empaquetamiento. Esto vale también en la etapa terminal por [DESCENSO128, §2](DESCENSO128.md).

Sea $q$ el umbral de la tanda en las evaluaciones no terminales. Añadimos al requisito de precio para el triángulo, con coeficientes no negativos $C,E,H'$,
$$
 C\left(\frac{i+j}{2n}-ij\right)
 +E\left(\frac1n-\frac{i+j}2\right)
 +H'\left(\frac{(q-1)(u+v)}{2n}-uv\right).
$$
Las esperanzas condicionales son no negativas. La probabilidad de un testigo triple es cero o $1/n$. Además, por supervivencia, los testigos de algún lado son a lo sumo $q-1$, pues se concentran en un lado o hay un solo testigo común. No se cuenta tres veces ese vértice. En la etapa terminal imponemos $H'=0$.

En una pieza de camino recién abierta usamos $u,v$ para los indicadores de ver por aristas libres ambos extremos. Añadimos $G((u+v)/2-q/n)$ con $G\ge0$. Su esperanza condicional es no negativa por la propia regla de apertura. No hay caminos en la evaluación terminal. Así se pueden cobrar estas expresiones al comparar precios puntualmente, pues después de promediar mantienen la desigualdad anterior.

Cada certificado contiene en orden la evaluación terminal y las tandas inversas 3, 6, 12. Cada etapa conserva los campos de [AJUSTES](AJUSTES.md), prescindiendo del tope sugerido por el optimizador. Tras los siete coeficientes se dan $C,E,G,H'$ en ese orden. El divisor del acoplamiento de signos es 73 tanto para dos raíces como para las piezas de tres vértices. El divisor de la diagonal de dos raíces es 99. No se aplica la corrección de emparejamiento a cuadrados.

Para el exceso supuesto $\ell=1,2$ sustituimos en [DESCENSO99, §3](DESCENSO99.md)
$$
 U_{\rm inicial}=\lfloor(n^2+1-4\ell-4(m-r))/8\rfloor,\quad B=m-3r+T-2\ell.
$$
Usamos $H$ del apartado anterior y la misma sucesión de pendientes $2a+c,5,11$. En la evaluación terminal $Y=T$, el coeficiente del testigo es cero y la masa de raíces de color cero se reduce también en $n^2/99$. Cada etapa toma el menor de los topes enteros válidos y del tope de entrada. Las filas de distintas etapas se pueden combinar porque acotan la misma historia de aperturas. Solo se descarta al obtener un entero estrictamente negativo.

## 4. Comprobaciones y consecuencia para los bloques

| Último orden | Entrada | Certificados | Descartados con $\ell=1$ | Pendientes | Pendientes con $\ell=2$ |
|---:|---:|---:|---:|---:|---:|
| [98](colores98.json) | 60 | 3 | 60 | 0 | 0 |
| [97](colores97.json) | 120 | 4 | 120 | 0 | 0 |
| [96](colores96.json) | 272 | 7 | 197 | 75 | 0 |

Los 75 pares se dividen en 55 con $m=2281$ y 20 con $m=2282$. Para cada uno se vuelve a ejecutar la prueba bajo exceso dos. Ninguno sobrevive con esa hipótesis. Esto prueba las dos afirmaciones del teorema. En particular, por adición de aislados, **si $m>T_n$ y $m\ge2281$ el exceso es a lo sumo uno a cualquier orden**. Si además $m\ge2283$ la conclusión ya es exacta.



### Reproducción

Tras los controles de [AJUSTES](AJUSTES.md), en esta carpeta, con Python estándar, ejecutar

~~~console
python -O colores.py
python -O auditar_colores.py
~~~

El primer verificador usa órbitas de 24 permutaciones, construye tablas enteras de productos y evalúa puntos medios. El segundo agrupa las 636 palabras etiquetadas, enumera las incidencias de las bases, calcula la probabilidad de signos opuestos y aplica directamente la forma bilineal. Ambos comprueban la lista completa de [frontera96.json](frontera96.json) con sus cuatro topes y descartan el exceso dos en ella. Los coeficientes se buscaron por programación lineal. El veredicto solo utiliza enteros y fracciones de los certificados, sin tolerancias del optimizador. La segunda implementación comparte los datos y los catálogos heredados. Es una auditoría interna del nuevo paso. La demostración de grafos es escrita y el conjunto del teorema no está formalizado en Lean.
