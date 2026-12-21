# Bipartización de grafos generales desde 180

**Nota de investigación.** Para todo grafo simple $J$ de orden $n\ge180$, con $r$ el tamaño de un empaquetamiento máximo de triángulos disjuntos en aristas, se tiene

$$
2(e(J)-r)>\binom n2\ \Longrightarrow\ b(J)\le2r,
$$

donde $b(J)$ es el mínimo número de aristas internas de un corte. Al aplicar el [Lema 4 del preprint](https://doi.org/10.5281/zenodo.25457087) se obtiene el corolario de Tuza para grafos split con clique de ese tamaño. La mejora concierne al grafo residual arbitrario.

## Un testigo menos en las aperturas intermedias

Usamos la notación de la [demostración de 200](DESCENSO.md). La modificación afecta a los umbrales de apertura de los §§2 y 4, al término de testigos de §5 y a las constantes de §3. Se conservan las estimaciones terminales (57) y (60) de Hicks, todos los términos de precios y la comprobación por polarización.

### Solicitudes que proceden de otra apertura

El [lema 4.2 de Hicks, p. 11](https://hexagonmath.org/pdf/2612.03200v1#page=11) permite, con $s\ge4$ testigos por reserva, liberar $s+1$ aristas salvo cuando la solicitud forma una estrella más aristas aisladas o una unión disjunta de a lo sumo dos estrellas. Esta vez usamos también esa parte del lema.

Sean $Q_i=4\cdot2^{L-i}$ para $1\le i\le L$. En la etapa final tomamos $q_L=4$ y en las anteriores $q_i=Q_i-1$. Abrimos con umbrales $q_i$ en sentido decreciente. Afirmamos por inducción que en $S_i$ podemos liberar cualquier conjunto de hasta $Q_i-1$ aristas y también cualquier conjunto de $Q_i$ aristas fuera de las dos excepciones anteriores. Para $i=L$ podemos liberar cualquier conjunto de hasta cuatro aristas. Siempre conservamos los triángulos intactos.

En efecto, una solicitud admitida se atiende localmente mediante el lema de Hicks. Si toca $k$ triángulos recién abiertos, elegimos los $k$ reemplazos sin colisiones. El paso al nivel anterior pide como máximo

$$
(Q_i-k)+2k=Q_i+k\le 2Q_i
$$

aristas de $S_{i-1}$. En la primera etapa esas aristas ya estaban libres. En las demás, si llegamos a menos de $2Q_i$, basta la hipótesis inductiva. Para llegar a la igualdad deben tocarse $Q_i$ triángulos distintos y no puede quedar ninguna solicitud antigua. La nueva solicitud consta exactamente de $Q_i$ caminos de longitud dos disjuntos en aristas, uno por reserva, con centro en su testigo elegido.

**Eliminación de las excepciones.** Ninguna arista de esta unión es una componente aislada. Si es una estrella o dos estrellas disjuntas, todos los caminos tienen por centro uno de sus centros. Las hojas son distintas, pues los caminos son disjuntos en aristas. Elijamos un camino en una estrella que contenga al menos dos caminos. Cambiemos su testigo por uno que no sea ninguno de los centros actuales. Es posible porque hay al menos cuatro opciones y como máximo dos centros. Los dos extremos del camino eran hojas y ya no son incidentes con ninguna arista de los demás caminos, así que las nuevas aristas no causan colisiones. No hay solicitudes antiguas que evitar.

Si había dos centros, ambos siguen teniendo grado al menos dos, y el nuevo testigo también. Esto excluye ambas excepciones. Si solo había uno, quedan dos centros de grado al menos dos. Si la unión aún es excepcional, debe constar de dos estrellas disjuntas. Repetimos una sola vez el cambio anterior en la estrella mayor, que todavía contiene al menos dos caminos. Ahora hay tres centros de grado al menos dos. En todos los casos hemos producido una solicitud admitida de tamaño $2Q_i=Q_{i-1}$. La inducción se completa como en el §2.

En particular se pueden liberar tres aristas cualesquiera y las cuatro que se usan para excluir dos testigos distintos en aristas distintas de un triángulo intacto. Con ello siguen vigentes las hipótesis combinatorias de los §§2 y 4.

### Efecto cuantitativo

La identidad (5) sigue siendo telescópica, ya que no exige doblar los umbrales. Escritos en el orden de verificación, estos valen $q^{(0)}=4$ y $q^{(j)}=4\cdot2^j-1$ para $j>0$. Si $U_j$ es la cota al entrar en la etapa $j$, se inicia $H_0=3h$ y se usa

$$
T\le\frac{H_j-(q^{(j)}-1)t}{N},\qquad
H_{j+1}=H_j+(q^{(j+1)}-q^{(j)})U_j.
$$

Las diferencias son $3,8,16,32,\ldots$. El segundo verificador calcula directamente el numerador como $3(h-t)+\sum_{i<j}(q^{(i+1)}-q^{(i)})(U_i-t)$. A igualdad de cotas anteriores, desde la segunda etapa el ahorro en el numerador es $U_0-t\ge0$.

### Baja densidad desde 180

En el §3, para $n\ge180$ y $x\le0.003$, el déficit es a lo sumo $(1/720+0.006)n^2<0.00739n^2$. Mantenemos los umbrales de grado $0.33n$ y $0.4n$. Para las dos podas, los intervalos que contienen los primeros enteros prohibidos divididos por $n$ son $[0.047,0.053]$ y $[0.098,0.104]$. Los mínimos respectivos de $0.17u-u^2/4$ y $0.1u-u^2/4$ superan $0.00739$. En la restauración se sustituye $0.00725$ por $0.00739$. La diferencia de cuadrados pasa a $2(\theta-0.095)^2+0.00016>0$. El número de testigos comunes en el núcleo sigue superando $0.07n$.

Para el pago de los $k$ eliminados aún basta $(0.17k-0.25)n\ge 3.25k^2-2k$. Entre 2 y 8 basta evaluar en los extremos con $n=180$. Si $k\ge9$, de $k<0.047n$ e integralidad se sigue $n\ge192$. Para $n=192$ solo resta $k=9$, con $245.76>245.25$. Para $n\ge193$ basta la concavidad entre $2$ y $0.047n$, pues en el extremo superior la holgura es $n(0.00081075n-0.156)>0$. Con un eliminado se conserva $n/8-5/8>0.1n>\sqrt{0.00739}n$. El archivo [Audit180.lean](Audit180.lean) comprueba la aritmética con linarith, nlinarith y omega. Las trece consultas de axiomas usaron solo propext, Classical.choice y Quot.sound. El argumento de solicitudes y los certificados siguen siendo externos a Lean.

## Comprobación de 180

Para $x\le0.003$ vale la prueba precedente. Para $0.003\le x\le1/12$ se usa [base180.json](base180.json). Sus 33 intervalos cerrados cubren de 0.003 a 0.083334 sin huecos. Cada intervalo tiene como máximo cuatro etapas, de modo que los umbrales usados en orden inverso pertenecen a $4,7,15,31$. Los verificadores coinciden exactamente en los 122 márgenes. El menor es

$$
\frac{31473592881580189}{51328080000000000000000}>0.00000061318.
$$

En particular, la etapa que exige $y_0<0$ se alcanza en cada intervalo. La contradicción completa la prueba para todo $n\ge180$. No se utiliza una verificación individual de los órdenes 180 a 189 ni se presupone la cota 190. Este resultado reduce en un 40 % el umbral de 300. No implica que 180 sea óptimo.

Para reproducir solo 180, descargue en una misma carpeta el archivo de datos anterior, [verificar_aperturas.py](verificar_aperturas.py), [verificar200.py](verificar200.py) y [replay200.py](replay200.py) y ejecute con la biblioteca estándar de Python

~~~console
python -O -c "from verificar_aperturas import check; check('base180.json',180)"
~~~

Las funciones locales y las escalas de los enteros se explican en el [§6 de la demostración de 200](DESCENSO.md). Para la ejecución conjunta agregue también los datos de 190.

## Comprobación de 190

El §3 modificado cubre $x\le0.003$. El certificado [base190.json](base190.json) cubre $0.003\le x\le0.083334$ en 22 bandas y 76 etapas, con hasta cinco aperturas en una banda. Desde este directorio ejecute

~~~console
python -O verificar_aperturas.py
~~~

El [programa](verificar_aperturas.py) importa las funciones locales de [verificar200.py](verificar200.py) y [replay200.py](replay200.py). No usa el archivo de datos de 200. Para este certificado recorre todas las bandas con $N=190$, controla los extremos compartidos, exige la última cota cero en cada banda y compara las dos listas completas de márgenes racionales, en el mismo orden. Las 76 entradas coinciden y su mínimo es

$$
\frac{50772034015684372417}{80322500000000000000000000}>0.0000006321.
$$

El optimizador sirve solo para encontrar candidatos. Las dos primeras bandas se encontraron explorando $N=180$, y se volvieron a comprobar junto con todas las demás a $N=190$. El argumento está respaldado por la demostración escrita y los verificadores exactos. Falta una revisión matemática independiente y la formalización integral.
