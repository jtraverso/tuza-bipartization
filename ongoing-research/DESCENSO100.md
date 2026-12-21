# Bipartización desde 100 por acoplamiento de signos

**Resultado.** Para todo grafo simple $J$ de orden $n\ge100$, si $e=e(J)$, $r=\nu_3(J)$ y $b=e-\operatorname{MaxCut}(J)$, entonces
$$
 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r .
$$
El [levantamiento del preprint, lema 4](https://doi.org/10.5281/zenodo.25457087) da el corolario para grafos split. Esta prueba escrita utiliza los certificados racionales de esta carpeta y la [prueba desde 104](DESCENSO104.md), incluidas sus dependencias. La revisión es interna y no hay una formalización Lean del nuevo umbral.

## 1. Dominio

Si falla la afirmación, añadimos vértices aislados hasta el último orden en que subsista la hipótesis. Se conservan $e,r,b$. Para $N=100$ resulta $N\le n\le103$ y
$$
 \left\lfloor n(n-1)/4\right\rfloor+1\le e-r\le\left\lfloor n(n+1)/4\right\rfloor .
$$
Escribamos $x=r/n^2$, $d=e/n^2=1/4+x+\epsilon$. Como $n(n-1)/4$ es entero o semientero,
$$
 -1/(4N)+1/(2\cdot103^2)\le\epsilon\le1/(4N).
$$
El [argumento desde 110, §3](DESCENSO110.md) cubre los extremos $x\le0.056$ y $x\ge0.080$ en estos órdenes. Conservamos los testigos triples, el cálculo terminal y las tres aperturas de [104, §§2–3](DESCENSO104.md). Cambiamos dos desigualdades de las tres etapas en sentido inverso. La etapa terminal conserva incluso su relajación con 111 como extremo superior.

## 2. Un corte con correlación negativa

En una etapa sean $K$ el grafo tras retirar los cierres, $tn^2$ el número retirado, $S$ el conjunto libre y $P=2(d-t)$ la probabilidad de arista de $K$. Como $\operatorname{MaxCut}(K)\le e-2r-1$, la diferencia entre aristas cruzadas e internas, dividida por $n^2$, es a lo sumo
$$
 B=d-4x+t-2/103^2.
$$
Fijemos las raíces de cualquiera de los términos de corte de [las desigualdades de precios](DESCENSO.md), y sean $a_i\in[-1,1]$ las medias prescritas de los signos sobre los vértices de $K$. Emparejamos los vértices uniformemente, dejando un vértice uniforme suelto si el orden es impar. Asignamos a cada pareja una variable uniforme independiente en $[0,1]$. Un extremo recibe signo positivo en el intervalo izquierdo de longitud $(1+a_i)/2$, el otro en el intervalo derecho de longitud $(1+a_j)/2$. El vértice suelto usa su propia variable.

Cada media se conserva. En una pareja la esperanza del producto es $|a_i+a_j|-1$ por la longitud de intersección de los intervalos. En parejas distintas es $a_i a_j$. Dos vértices distintos quedan emparejados con probabilidad $1/(n-1)$ si $n$ es par y $1/n$ si es impar, al menos $1/103$. Como $(1+ab)^2-(a+b)^2=(1-a^2)(1-b^2)\ge0$ y $1+ab\ge0$, la esperanza del producto es a lo sumo
$$
 \Phi(a,b)=ab-\frac{1+ab-|a+b|}{103}.
$$
Para sitios uniformes independientes $i,j$ se deduce
$$
 -\tfrac12\mathbb E[1_{ij\in K}\Phi(a_i,a_j)]\le B .
$$
En efecto, la ganancia esperada del corte aleatorio domina el lado izquierdo. La diagonal no es arista. Aplicamos esto tanto a los vectores de dos raíces como a los de tres raíces, siempre con las raíces fijas. Cada desigualdad admite su propia distribución de cortes. No cambiamos el producto en los cuadrados condicionales. Para entradas enteras $i,j$ en milésimas, el numerador de $\Phi(i/1000,j/1000)$ con denominador $103\cdot10^6$ es $102ij-10^6+1000|i+j|$.

## 3. Recuperar la diagonal de dos raíces

Solamente en los términos de dos raíces $u,v$ de color cero (ausencia de arista de $K$), multiplicamos el indicador de color por
$$
 1-\frac{n}{103}1_{u=v}.
$$
El factor es no negativo. Condicionalmente a las raíces siguen valiendo la desigualdad de corte y el signo del cuadrado. La masa pasa de $1-P$ a $1-P-1/103$. El término que se resta en la esperanza es exactamente $1/103$ veces la evaluación con dos raíces idénticas, pues se muestrea con reposición.

En una palabra de seis colores $(a,b,c,d',e',f)$ sobre $12,13,14,23,24,34$, el término ordinario usa índices $3b+d',3c+e'$ y color mutuo $f$. La contracción identifica las raíces y se evalúa en los sitios 1,2,3 con índices $4a,4b$ y color mutuo $d'$. El cuarto sitio se ignora. La esperanza de esta corrección es por tanto la requerida aunque las muestras presenten otras coincidencias. El promediado sobre las 24 permutaciones se hace después de la corrección. Los precios de tres raíces solo usan el cambio del §2.

## 4. Certificados

Seguimos [la recurrencia de 110, §2](DESCENSO110.md) con $\mu=23/50$. Los umbrales se ejecutan en el orden 12, 6, 3. Tras el tope terminal volvemos por 3, 6, 12 sobre la misma historia. Para cada etapa, $g$ es el mínimo de la combinación corregida sobre los 56 tipos, $R$ la cota superior de su esperanza, $y$ la cantidad normalizada que se quiere acotar y $Y$ el nuevo tope. Se exige $g-\overline{R+y}+Y>0$. Los dos cálculos exactos obtienen el mismo margen, uno por polarización y el otro por puntos medios. La última etapa exige $Y=0$, imposible para $y\ge0$.

| Intervalo de $x$ | Archivos sector100, en orden descendente | Bandas | Márgenes |
|---|---|---:|---:|
| 0.056 a 0.0655 | b, a | 22 | 88 |
| 0.0655 a 0.06625 | i, h, g | 6 | 24 |
| 0.06625 a 0.071 | d2, d1, c | 30 | 120 |
| 0.071 a 0.080 | f, e | 17 | 68 |
| Total | | 75 | 300 |

El menor margen es $331594461688759/121445632800000000000000>0$. El cálculo intermedio para 102, con 52 bandas y 208 márgenes, no es necesario para pasar de 104 a 100.

## 5. Lo que faltaría para 96

Ahora el último orden admisible de un contraejemplo con al menos 96 vértices estaría entre 96 y 99. Se conserva el denominador 103 en el acoplamiento y la diagonal, y se refuerza $B$ usando $2/99^2$. [reuso99.json](reuso99.json) consta de registros $[k,l,h,i,Y,(Y_j)]$. Se repiten los precios y vectores de la banda correspondiente de 100, con plantilla terminal $i$, nuevos topes y dominio
$$
 l/10^6\le x\le h/10^6,\qquad -k/10^6\le\epsilon\le1/(4\cdot96).
$$
El menor de los 300 márgenes es $49430875132343345137/7695766859270400000000000000$. En particular todas las bandas cubren $\epsilon\ge-0.00075$ y varias llegan hasta $-0.002$. Esto no agota la franja negativa.

Contamos las ternas enteras $(n,r,m)$ con $m=e-r$, $0.056<x<0.080$, $n(n-1)<4m<n^2$, y $(\binom n2-\lfloor n^2/4\rfloor)(m+r)\ge(2r+1)\binom n2$ por el corte equilibrado uniforme. En un extremo compartido se toma la mayor cobertura. La mitad no negativa ya estaba excluida desde [104, §4](DESCENSO104.md).

| $n$ | Antes del reuso | Descartadas | Restantes |
|---:|---:|---:|---:|
| 96 | 5 083 | 3 168 | 1 915 |
| 97 | 5 424 | 3 470 | 1 954 |
| 98 | 5 544 | 3 471 | 2 073 |
| 99 | 5 900 | 3 777 | 2 123 |
| Total | 21 951 | 13 886 | 8 065 |

Son parámetros necesarios, no grafos ni clases de isomorfismo. Las 46 666 ternas anteriores en 96–103 se reducen así a 8 065. Por el otro extremo, [la enumeración hasta 14](EXTREMO14.md) deja como posibles órdenes 15–99. [La inducción compensada](INDUCCION.md) utiliza un contraejemplo mínimo y debe mantenerse separada de la reducción a un último orden.

## 6. Reproducción

Después de los controles de [104, §5](DESCENSO104.md), ejecute desde esta carpeta con Python 3.9 o posterior y permiso para crear archivos temporales

~~~console
python -O verificar100.py
python -O paridad.py
~~~

[verificar100.py](verificar100.py) carga los datos sector100 y sector102, el banco [testigos96.json](testigos96.json) y la tabla de reuso. [verdiag.py](verdiag.py) evalúa las desigualdades por dos vías y exige que coincidan todos los márgenes. Usa [terminal.py](terminal.py), [verificar200.py](verificar200.py) y [replay200.py](replay200.py). El ajuste de precios por programación lineal no se necesita para reproducir los certificados. Estos cálculos verifican la aritmética. Las construcciones combinatorias y los argumentos de esperanza pertenecen a la prueba escrita.
