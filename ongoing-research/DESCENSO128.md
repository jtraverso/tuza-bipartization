# Bipartización de grafos generales desde 128

Nota de investigación. Prueba escrita con dos verificaciones racionales de cada certificado y una comprobación entera de los parámetros de poda. La formalización en Lean cubre lemas aritméticos. La revisión externa y la formalización completa siguen pendientes.

**Teorema.** Sea $J$ un grafo simple de orden $n\ge128$, con $e$ aristas y $r=\nu_3(J)$ triángulos en un empaquetamiento máximo disjunto en aristas. Sea $b(J)=e-\operatorname{MaxCut}(J)$. Entonces

$$
2(e-r)>\binom n2\quad\Longrightarrow\quad b(J)\le2r .
$$

Esta es la implicación del Teorema 2 del [preprint de Traverso](https://doi.org/10.5281/zenodo.25457087) con menor umbral. El Lema 4 del mismo trabajo da como corolario la desigualdad de Tuza en grafos split con clique de al menos 128. [Hicks, v1](https://hexagonmath.org/pdf/2612.03200v1) trata todos los grafos split. Su división de casos es $n\le15$ en §3 y $n\ge16$ para los dos cortes y los certificados. La implicación aquí estudiada tiene por objeto un grafo arbitrario.

## 1. Qué se transfiere y en qué orden

Se utilizan el mecanismo de aperturas de Hicks y sus estimaciones de corte. No se presupone que un contraejemplo a nuestra implicación levante un contraejemplo split. En particular, el bosque de alternativas de los vértices exteriores, los descuentos al cubrir filas y el sistema numérico final de Hicks no se usan. Dar un vértice exterior de grado dos a cada par ausente de $J$ fuerza todas las bases y deja precisamente $J$. En ese caso todas las etiquetas disponibles tienen clase unitaria. Esta observación explica la especialización local de sus argumentos.

Usamos dos pruebas consecutivas.

* Para $n\ge160$ bastan el conteo (52) de Hicks, un corte de vecindad y 17 bandas desde $x=0.0033$.
* Para $128\le n\le159$ usamos además el movimiento de vecinos de §9.3, primera opción de (54), y 47 bandas desde $x=0.004$.

En cada prueba, a un supuesto contraejemplo se le añaden aislados hasta el último orden que conserva la hipótesis estricta. No cambia ninguno de $e,r,b$. En la segunda prueba, si se alcanzara 160 se aplicaría ya la primera. Por tanto las dos ventanas son válidas **después** del aumento. Poniendo $x=r/n^2$, $d=e/n^2$, se tiene

$$
d=\tfrac14+x+\epsilon,\qquad
-\tfrac1{4n}+\tfrac1{2n^2}\le\epsilon\le\tfrac1{4n},\qquad
\operatorname{MaxCut}(J)\le e-2r-1 .
$$

La primera corrección proviene de $2(e-r)\ge\binom n2+1$. La segunda procede de $b\ge2r+1$. El corte equilibrado uniforme implica $4x<(1-1/n)d$, de donde $x<1/12$. Para los órdenes desde 160 relajamos $|\epsilon|\le1/(4\cdot160)$. Entre 128 y 159 usamos $-1/(4\cdot128)+1/(2\cdot159^2)\le\epsilon\le1/(4\cdot128)$.

## 2. Aperturas con clases unitarias

Fijamos un empaquetamiento máximo y partimos de las aristas libres. En una apertura con umbral $q$ se toman simultáneamente los triángulos intactos con una arista que tenga al menos $q$ vecinos comunes en el grafo libre anterior. Reservamos dicha arista, llamada cierre, y añadimos los otros dos lados, llamados brazos, al grafo libre. Un vecino común es un testigo. Una solicitud de aristas libres significa que se conserva el tamaño del empaquetamiento, con los triángulos aún intactos, evitando todas las aristas solicitadas simultáneamente.

La lista real de umbrales es un sufijo de $(64,32,12,6,3)$, en ese orden. El certificado de 128 usa como máximo cuatro etapas. Los dos umbrales grandes, si aparecen, permiten 32 solicitudes antes de la etapa 12. En efecto, por el [lema 4.2 de Hicks](https://hexagonmath.org/pdf/2612.03200v1#page=11), una petición de tamaño $s$ en una apertura con $s$ testigos se levanta mediante a lo sumo $2s$ solicitudes antiguas. Si se tocan $k$ triángulos se requieren a lo sumo $s-k$ aristas antiguas y $2k$ radios de reemplazo. Para la primera apertura las aristas antiguas ya están libres.

En los tres últimos niveles aplicamos la alternativa de **tres testigos reales** de [(47), §§6–8 de Hicks](https://hexagonmath.org/pdf/2612.03200v1#page=35). Todas las clases son unitarias. Los umbrales 16 y 8 para representantes alternativos y la alternativa de dos miembros de una misma clase desaparecen. Se obtienen doce solicitudes tras 12, seis tras 6 y, tras 3, tres solicitudes arbitrarias o las cuatro aristas de un camino simple. Si falta un nivel inicial de este bloque, se comienza con la disponibilidad total de las aristas libres. En la secuencia 6, 3 las solicitudes levantadas por la tanda 6 ya se hallan en el grafo libre inicial. Para una sola tanda 3 basta el lema 4.2, primero para tres solicitudes y después para el camino de cuatro aristas.

Precisamos el uso local de (47) al anteponer 32 o 64. El argumento de [§§8.2–8.6](https://hexagonmath.org/pdf/2612.03200v1#page=41) envía a la segunda tanda a lo sumo ocho aristas. Los testigos de la segunda tanda son los cierres reales. Las condiciones de incidencia de (48) y ausencia de borrado de una lista son las de §§8.3–8.5, sin cambio de representante. La asignación de §8.6 envía a la primera tanda a lo sumo ocho piezas, aristas o caminos de dos lados, con a lo sumo dos caminos centrados en cada vértice. Sus pares extremos son cierres distintos de la segunda tanda, ajenos a la primera. Esta es la hipótesis de §6.3. Por tanto llegan a la tanda 12 a lo sumo dieciséis aristas, que piden a lo sumo treinta y dos más atrás. En particular no se supone que el empaquetamiento intacto sea óptimo por sí solo en un grafo intermedio. Los argumentos de imposibilidad de aumentos se aplican al empaquetamiento original después de satisfacer las solicitudes. La propiedad de tres aristas implica en cada nivel que el grafo libre sigue sin triángulos. Para la tanda 3 se obtiene primero esta propiedad por las listas completas de §6.2 y solo después se usa la afirmación sobre caminos.

Dos lados distintos de un triángulo intacto con testigos distintos permitirían reemplazar ese triángulo por dos. Las cuatro aristas que hacen falta forman un camino simple, pues ambos testigos son exteriores al triángulo. Así, si hay testigos en dos lados, los tres lados tienen exactamente un mismo testigo. En particular los brazos de cualquier triángulo abierto carecían de testigos antes de abrirlo.

## 3. La cuenta que sustituye la pérdida de tres testigos por triángulo

Sean $F$ el grafo libre justo antes de la apertura 3, $u$ la fracción acumulada de aperturas al terminarla, y $b_2,A,S$ las fracciones de triángulos que no se abrieron y tenían, en $F$, dos testigos en un lado, un testigo común único en los tres lados, o un único testigo en un solo lado, respectivamente. Todos los recuentos de aristas y triángulos se dividen por $n^2$. Se cumple

$$
b_2+A+S\le x-u,\qquad L=2b_2+3A+S .
$$

Aquí $Ln^2$ cuenta testigos con multiplicidad de lado en los triángulos intactos al final, medidos en $F$.

La alternativa de cuatro de Hicks es un subconjunto de la de tres cuando las clases son unitarias. La unión de §9 es por tanto la propia apertura 3. En su grafo auxiliar $D$ se mantienen $F$, los brazos nuevos, los dos brazos de cada triángulo con dos testigos en un lado y los tres lados de cada triángulo con testigo común. Las [ecuaciones (51) y (52)](https://hexagonmath.org/pdf/2612.03200v1#page=45) dan

$$
d_D=e(D)/n^2=d-3x+2u+2b_2+3A,\qquad
\#K_3(D)\le4n^2(A+b_2/2).
$$

Son aplicables porque los intercambios de §9.1 piden a lo sumo seis aristas de $F$ y conservan los demás triángulos. Los únicos triángulos admisibles proceden de los grupos con testigo común y de las parejas gemelas de dos cierres con conjuntos de testigos recíprocos. Los grupos de este último tipo consumen dos triángulos de la clase $b_2$ por pareja. Si solo hay una etapa, $F$ es el grafo libre inicial y admite las seis solicitudes.

### 3.1. Umbral 160

Un pivote uniforme en $D$ separa sus vecinos de los demás vértices. Una arista $ij$ cruza para $\deg_D(i)+\deg_D(j)-2|N_D(i)\cap N_D(j)|$ pivotes. Al sumar y usar Cauchy–Schwarz,

$$
d-2x\ge\operatorname{MaxCut}(D)/n^2
\ge4d_D^2-6\#K_3(D)/n^3 .
$$

Con $\mu=21/50$, usamos $4d_D^2\ge4\mu d_D-\mu^2$ y $24(A+b_2/2)\le8(3A+2b_2)$. En una banda $l\le x\le h$ y con $N=160$, poniendo $Z=3A+2b_2$ resulta

$$
(4\mu-8/N)Z\le (1-4\mu)d+(12\mu-2)x+\mu^2-8\mu u .
$$

Como $1-4\mu<0$, al insertar $d\ge1/4+x-1/(4N)$ el coeficiente de $x$ pasa a $8\mu-1>0$. Además $8\mu/(4\mu-8/N)\ge2$. Por tanto $Z\le C-2u$, donde

$$
C=\frac{(1-4\mu)(1/4+h-1/(4N))+(12\mu-2)h+\mu^2}{4\mu-8/N}.
$$

Finalmente $L\le x-u+2Z/3\le H_0-\sigma u$ con $H_0=h+2C/3$ y $\sigma=7/3$.

### 3.2. Umbral 128

Usamos la primera opción de [(54) de Hicks, pp. 47–48](https://hexagonmath.org/pdf/2612.03200v1#page=47), que aprovecha los brazos de los triángulos con un solo testigo. En ese argumento se parte de un corte por vecindad en $D$ y se mueve independientemente cada vecino por uno de esos brazos con probabilidad $1/5$. El control de los contactos adicionales es (53) de §9.2. Esta parte requiere también las seis solicitudes en $F$. No se usa la segunda opción basada en (56).

Con $N=128$, $\mu=23/50$, $Q=2-3/(\mu N)$, $P=3-6/(\mu N)$ y $R=4/5-0.86/(\mu N)$, se tiene

$$
2u+Qb_2+PA+RS\le
\frac{d-2x}{4\mu}+\frac{\mu}{4}-d+3x\le
B_2=\frac{1/4-h-1/(4N)}{4\mu}+\frac{\mu}{4}-\frac14+2h+\frac1{4N}.
$$

Se ha tomado $X=x$ y como cota de corte $K=d-2x$ en la notación de Hicks. La segunda desigualdad usa $1/(4\mu)-1<0$ y $2-1/(4\mu)>0$ después de sustituir $d$. Para $a=2/(P-R)$ y $c=1-aR$ se verifican $a,c\ge0$, $aQ+c\ge2$, $aP+c=3$ y $aR+c=1$. La suma con multiplicadores $a,c$ de la estimación anterior y $b_2+A+S\le x-u$ da

$$
L\le H_0-\sigma u,\qquad H_0=aB_2+ch,\qquad \sigma=2a+c<5 .
$$

### 3.3. Cómo retroceder

En el orden inverso de verificación $3,6,12,32,64$ escribamos $t_0=u,t_1,\ldots$ para las aperturas acumuladas al salir de cada tanda. En la etapa $j$, $T$ es el número de testigos dividido por $n^3$ en las aristas del grafo sin los cierres reservados hasta esa tanda, usando como grafo de testigos el libre anterior a dicha tanda, como en [DESCENSO, §4](DESCENSO.md).

Los testigos de los triángulos intactos al final están incluidos en los contados en $F$. Un triángulo abierto a tres sobrevivió al umbral seis, de modo que visto desde esa etapa anterior tenía a lo sumo cinco testigos contados por lado. Igualmente aparecen los topes once, treinta y uno y sesenta y tres. Los brazos de la apertura actual no aportan testigos. Por monotonía de los grafos libres,

$$
nT\le H_0-\sigma t_0+
\sum_{i=0}^{j-1}p_i(t_i-t_{i+1}),
\qquad (p_0,p_1,p_2,p_3)=(5,11,31,63).
$$

Así, si $t_i\le U_i$ para las etapas ya verificadas, tomamos $s=(\sigma,5,11,31,63)$ y obtenemos

$$
T\le(H_j-s_jt_j)/N,\qquad H_{i+1}=H_i+(s_{i+1}-s_i)U_i.
$$

Los incrementos son no negativos y el numerador para el grafo real también. El primer índice que se pasa a la función de cálculo como $1+\sigma$ solo codifica el coeficiente de $t_0$. El umbral combinatorio final sigue siendo tres.

## 4. Certificados

Se conservan la cota inicial $U_0$ de (57) y (60), los precios sobre las tres aristas o los dos brazos, los cuadrados condicionales y la polarización de [DESCENSO, §§4–6](DESCENSO.md). En una etapa sea $t=t_j$ y $y$ la densidad acumulada anterior a la apertura. Se quitan $tn^2$ cierres. Las dos probabilidades de arista son $2(d-t)$ y $2(d-3x+2y)$. La ganancia de cualquier corte del grafo sin esos cierres es a lo sumo $d-4x+t-2/n^2$, porque su corte máximo es a lo sumo $e-2r-1$. Para 160 suprimimos la corrección y para 128 conservamos $-2/159^2$.

La función de la muestra de cuatro sitios se promedia sobre las 24 permutaciones de cada tipo. Su mínimo $g_*$ acota la esperanza por debajo. La combinación de las cotas de precios, testigos, cortes y cuadrados la acota por arriba por $R_*$, un polinomio de grado a lo sumo dos. El certificado da $g_*>R_*+y-Y$ por la forma polar sobre doce vértices, con extremos de $x,\epsilon$ y $(y,t)$ entre $(0,0),(0,U_j),(U_j,U_j)$. Por tanto $y<Y$. Se actualiza $H$ antes de poner $U_{j+1}=Y$. En el último paso $Y=0$ contradice $y=0$.

| Orden luego de agregar aislados | Densidad certificada | Bandas | Etapas | Mínimo exacto |
|---|---|---:|---:|---:|
| $n\ge160$ | $[0.0033,0.083334]$ | 17 | 54 | $528490204318619135461/870420000000000000000000000$ |
| $128\le n\le159$ | $[0.004,0.083334]$ | 47 | 143 | $450392403826914395820525575077/746381971019942016000000000000000000$ |

En cada fila los verificadores exigen la coincidencia de todos los márgenes racionales, no solo de sus mínimos. El primero usa el incremento de $H$ y la forma polar. El segundo reconstruye las diferencias de aperturas y utiliza interpolación en puntos medios. Las bandas comparten sus extremos. El extremo superior excede $1/12$.

## 5. Baja densidad. Pago de los vértices retirados

Escribamos $S_0$ para el grafo libre inicial. Por la hipótesis de densidad,

$$
\delta=n^2/4-e(S_0)\le n/4+2r .
$$

Quitamos sucesivamente vértices de grado a lo sumo $D$ en el grafo actual y llamamos $H$ al resto, de orden $n-k$. En §6 se comprueba que es bipartito y conexo y que dos vértices del mismo lado tienen al menos cuatro vecinos comunes. Sean $A,B$ las partes y $M=|A||B|-e(H)$.

Solo para esta prueba de baja densidad, abrimos una vez con umbral cuatro sobre $S_0$ y denotamos el resultado por $S'$. Por el lema 4.2 sigue sin triángulos. No puede incorporar una arista interna de $H$ por los vecinos comunes. En un triángulo intacto queda a lo sumo un vértice de cada lado del núcleo, pues en caso contrario habría sido abierto.

Para cada vértice retirado $i$, llamemos $s_i\le t_i$ a sus números de vecinos en los dos lados de $H$ en $S'$. Colocamos $i$ en el lado más barato. Como no hay triángulos, $s_it_i\le M$. Sea $c_i$ el número de vecinos de $i$ en $H$ por aristas de $S_0$, y $g_i=D-c_i$. Todos esos vecinos estaban presentes al retirar $i$, de modo que $g_i\ge0$. Además $g_i\ge D-s_i-t_i$. La observación clave es

$$
D(2s_i-g_i)\le4s_it_i\le4M .
$$

Si $2t_i\ge D$ es inmediato. En otro caso, $g_i\ge D-2t_i$ y $2s_i(D-2t_i)\le D(D-2t_i)$. Sumando, si $4k\le D$ tenemos

$$
2\sum_i s_i\le M+\sum_i g_i .
$$

Para comprobar el coste total, reservemos una unidad por triángulo del empaquetamiento. En uno abierto paga el cierre y en uno intacto paga una arista interna. Sea $W$ el número de aristas internas de $S'$ entre retirados, más dos por cada triángulo intacto con las tres aristas internas. Este último tiene al menos dos vértices retirados. Si $E_0$ cuenta las aristas de $S_0$ entre retirados, entonces

$$
b(J)\le r+\sum_i s_i+W,\qquad E_0+2W\le4\binom k2.
$$

Para la segunda cota asignamos a cada triángulo que paga dos unidades adicionales un par de retirados suyo. Los pares asignados son distintos y están ausentes de $S'$. Cada uno aporta cuatro a $E_0+2W$. Cada otro par aporta a lo sumo tres.

Finalmente $e(S_0)=e(H)+\sum_i c_i+E_0$ implica

$$
M+\sum_i g_i\le n/4+2r-kn/2+k^2/4+kD+E_0.
$$

Así, para $k\ge2$ basta probar

$$
4k\le D,\qquad kD+2k(k-1)\le kn/2-k^2/4-n/4. \tag{P}
$$

Cuando $k=0$ ya tenemos $b\le r$. Cuando $k=1$, si $S'$ es bipartito usamos su corte, que sobre $H$ coincide salvo permutación con el dado por conectividad. Si no lo es, un ciclo impar mínimo de longitud $g\ge5$ es inducido y todo vértice exterior ve a lo sumo dos de sus vértices. De existir tres vecinos o más, alguna distancia sucesiva sería impar y a lo sumo $g-4$, dando un ciclo impar más corto. Por Mantel y convexidad en $5\le g\le n$,

$$
e(S_0)\le e(S')\le(n-g)^2/4+2(n-g)+g\le n^2/4-n/2+5/4 .
$$

Se sigue $r\ge n/8-5/8$. Bastará entonces $\sqrt M\le(n-5)/8$ porque $W=0$ y $s_1\le\sqrt M$.

## 6. Existencia del núcleo y cierre aritmético

### 6.1. Todos los órdenes desde 160

Damos las estimaciones para $n\ge128$ y $x\le0.0038$, que en particular cubren lo requerido para 160. Tomamos $D=0.335n$ y quitamos los vértices de grado estrictamente menor que $D$. Se cumple $\delta\le0.00956n^2$. Después de $j$ eliminaciones, por Mantel se tiene $\delta\ge0.165jn-j^2/4$. No se llega a $\lceil0.065n\rceil$ porque $j/n$ estaría en $[0.065,0.073]$ y la cota excedería el déficit. Así $k<0.065n$. En particular $4k<D$. La segunda parte de (P) equivale a

$$
(0.165k-0.25)n\ge2.25k^2-2k .
$$

La diferencia es cóncava en $k$ y positiva en $2$ y en $0.065n$ para $n\ge128$.

Desde $H$ continuamos provisionalmente la poda retirando vértices de grado a lo sumo $2v/5$ con $v$ el orden actual. Las primeras $k$ eliminaciones cumplen esa misma cota. Si en total se retiran $a$ vértices, la pérdida en el déficit es al menos

$$
\sum_{j=0}^{a-1}\left(\frac{n-j}{10}-\frac14\right)
=\frac{an}{10}-\frac{a^2}{20}-\frac a5
\ge\frac{63}{640}an-\frac{a^2}{20}.
$$

Por tanto $a<0.104n$, pues en el primer entero prohibido $\theta=a/n$ estaría en $[0.104,0.112]$. El grafo restante $H'$ tiene grado mínimo mayor que dos quintos de su orden. Es bipartito, pues el argumento del ciclo impar anterior da suma de grados a lo sumo dos veces el orden sobre un ciclo impar mínimo de longitud al menos cinco.

El lado mayor de $H'$ mide a lo sumo $(1/2-\theta/2+z)n$, donde $z^2=0.00956-(63/640)\theta+\theta^2/20$ y $z\ge0$. Esto se obtiene del déficit respecto del orden propio de $H'$. Cada vértice de $H-H'$ ve al menos $(0.335-\theta)n$ vértices de $H'$. No puede ver ambos lados, pues los vecindarios disjuntos de dos vecinos en lados opuestos excluirían más de cuatro quintos del orden de $H'$ de su vecindad. Además,

$$
2(0.335-\theta)>1/2-\theta/2+z .
$$

Se comprueba al cuadrar $0.17-1.5\theta>0$ y completar el cuadrado. Así, al restaurar cada vértice en el lado opuesto a sus vecinos, dos de los restaurados que queden en el mismo lado tendrán un vecino común, y no serán adyacentes.

En $H$ el déficit propio es a lo sumo $\delta$, de modo que la parte mayor tiene tamaño a lo sumo $(1/2+\sqrt{0.00956})n$. Dos vértices del mismo lado tienen al menos $(0.67-1/2-\sqrt{0.00956})n>4$ vecinos comunes. Se obtiene también conectividad por el grado mínimo positivo. Finalmente $\sqrt M\le\sqrt{0.00956}n<(n-5)/8$. Con §5 queda probado el caso bajo y, junto con la primera fila de §4, el teorema desde 160.

### 6.2. Órdenes entre 128 y 159

Para cubrir hasta $x=1/250$ necesitamos un poco más. Usamos enteros en la misma demostración. Sea $d_0=\lfloor(34n+50)/100\rfloor$, $D=d_0-1$ y

$$
E=\lfloor n(n-1)/4\rfloor+1-2\lfloor n^2/250\rfloor .
$$

Entonces $e(S_0)\ge E$. Tras $k$ eliminaciones hay al menos $E-kD$ aristas en $m=n-k$ vértices. Si excede $m^2/4$, ese estado y las eliminaciones posteriores son imposibles. Para todo estado anterior comprobamos (P) si $k\ge2$ y la cota de $\sqrt M$ si $k=1$, con $M\le\lfloor m^2/4\rfloor-(E-kD)$.

Si un grafo bipartito de orden $v$ tiene al menos $e'$ aristas, su parte mayor mide a lo sumo

$$
a(v,e')=\left\lfloor\frac{v+\sqrt{v^2-4e'}}2\right\rfloor .
$$

Para el segundo proceso empezamos con $v=m$, $e'=E-kD$. Cada paso decrementa $e'$ en $\lfloor2v/5\rfloor$ y $v$ en uno. Todo posible orden de parada satisface

$$
d_0-(m-v)>v/5,\quad 2(d_0-(m-v))>a(v,e'),\quad
2d_0-a(m,E-kD)\ge4 .
$$

Las dos primeras desigualdades permiten restaurar la bipartición por el argumento de §6.1. La tercera da los cuatro testigos en $H$. [poda128.py](poda128.py) comprueba todas las comparaciones, incluida la imposibilidad de vaciar los núcleos, con raíces cuadradas enteras. Fueron 32 órdenes y 2 461 estados de poda, con $k\le10$. Esto completa el tramo bajo y, junto con la segunda fila de §4, el teorema.

## 7. Reproducción y alcance de la auditoría

En esta carpeta con Python 3.9 o posterior ejecute

~~~console
python -O auditar180.py
python -O verificar160.py
python -O poda128.py
python -O verificar128.py
~~~

La primera orden es la auditoría histórica, independiente del cierre nuevo. Las tres restantes verifican los certificados de [160](base160.json), la poda y los dos tramos [alto](base128a.json) y [medio](base128b.json) de 128. Los dos archivos de 128 se unen en $x=0.070$. El formato, las escalas y las pruebas de las funciones locales se explican en [DESCENSO.md](DESCENSO.md). Se necesitan también [verificar200.py](verificar200.py) y [replay200.py](replay200.py). Los optimizadores con NumPy y SciPy no intervienen en la reproducción exacta. union1.py corresponde a la búsqueda para 160. semilla128.py permite reutilizar los vectores activos de una banda próxima en la búsqueda. Esos vectores se vuelven a comprobar en cada banda.

**Auditoría interna de 180.** Sobre la [prueba anterior](APERTURAS.md), se revisaron la reducción por aislados, las excepciones de estrellas, la restauración del núcleo, el conteo de testigos, el signo de las cotas de corte y la interpolación. En la excepción de dos estrellas, las hojas de los caminos de reemplazo son distintas y no inciden en ninguna otra solicitud al retirar ese camino. Esto permite cambiar su centro sin colisiones. La prueba de 180 mantiene los umbrales inversos $4,7,15,31$. Se reprodujeron los 122 márgenes de las 33 bandas, con mínimo $31473592881580189/51328080000000000000000$. Se comprobó la suma telescópica sobre cada apertura unitaria posible. Los dos verificadores rechazaron ocho alteraciones sobre copias temporales, una por vez, que introducían un hueco, un coeficiente de testigos negativo, una penalización negativa, un precio inválido, un corte fuera de rango, un vector auxiliar inválido, un cero prematuro o una etapa truncada.

**Lean.** [Audit128.lean](Audit128.lean) comprueba nueve pasos escalares con linarith y nlinarith, incluidos el nuevo pago por vértice y la restauración del núcleo. Las nueve consultas en Lean 4.35.0 dieron únicamente propext, Classical.choice y Quot.sound. La traducción de los argumentos combinatorios, los verificadores y el teorema global queda pendiente. Las ecuaciones de Hicks se usan como lemas externos de su versión v1. La auditoría no certifica el manuscrito completo de Hicks ni representa una revisión matemática por terceros.
