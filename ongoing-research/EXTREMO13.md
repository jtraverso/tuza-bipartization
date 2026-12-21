# El extremo pequeño de la implicación de bipartización

**Resultado computacional interno.** Para todo grafo simple $J$ de orden $n\le13$, con $e=e(J)$, $r=\nu_3(J)$ y $b=e-\operatorname{MaxCut}(J)$, la comprobación descrita aquí da
$$
  e-r>T_n=\lfloor n(n-1)/4\rfloor\quad\Longrightarrow\quad b\le2r .
$$
Este enunciado trata el residuo arbitrario. Los certificados para cliques split de tamaño 13 y 14 no se usan. El otro extremo es la [prueba desde 104](DESCENSO104.md). Quedan 90 órdenes entre 14 y 103. El umbral universal sigue en 104.

## 1. Un certificado para todas las extensiones de un núcleo

De un grafo de orden objetivo $N$ vamos eliminando un vértice de grado mínimo hasta llegar a un núcleo de orden $k$. Invertimos las eliminaciones. Si el grafo actual $H$ tiene orden $m$, tamaño $E$ y grado mínimo $\delta$, el nuevo vértice de grado $d$ debe tener grado mínimo en el grafo aumentado. Cada vecino antiguo gana una arista. Por tanto hay que incluir en su vecindario a todos los vértices de grado menor que $d$ y se cumple
$$
 d\le\min\{\delta+1,\lfloor 2E/(m-1)\rfloor\}.
$$
En efecto, la suma de los grados de los $m$ vértices antiguos después de la inserción es $2E+d\ge md$. El divisor es $m-1$. La regla permite empates, y no se excluye ninguna historia inversa de eliminación mínima.

Supongamos que conocemos un empaquetamiento de tamaño $g$ y un corte de coste $B$ en el núcleo. Para un primer grado $d$ inicializamos $f=d$, $E'=E+d$ y $L=\lfloor d/2\rfloor$. A cada orden actual $s=m+1,\ldots,N-1$ actualizamos
$$
 f\leftarrow \min\{f+1,\lfloor 2E'/(s-1)\rfloor\},\qquad
 E'\leftarrow E'+f,\qquad L\leftarrow L+\lfloor f/2\rfloor.
$$
Por inducción $f$ acota el grado nuevo, $E'$ el tamaño y $B+L$ el coste de prolongar el corte, colocando cada vértice en el lado más barato. Los tres topes son crecientes en sentido débil en $d$. En cualquier continuación se conserva el empaquetamiento del núcleo. Basta, por tanto, encontrar en él
$$
 g\ \ge\ \min\{E'-T_N,\lceil(B+L)/2\rceil\}.
$$
En la primera alternativa falla la hipótesis del teorema, en la segunda se cumple su conclusión. Un único testigo para el mayor grado admisible elimina todas las extensiones. Si no alcanza, recorremos los grados en orden decreciente y los subconjuntos permitidos. Para el vecindario elegido usamos además un matching voraz en las aristas del núcleo no ocupadas por el empaquetamiento voraz. Cada pareja permite sumar un triángulo por el vértice nuevo. Tomamos el máximo de esta construcción y de la cota heredada, sin sumar testigos incompatibles.

[Lift.cs](Lift.cs) calcula el corte añadiendo a un conjunto un vértice $v$. El incremento de aristas cruzadas es $\deg(v)-2|N(v)\cap A|$ si $A$ era el conjunto anterior. Basta enumerar cortes con un vértice fijo fuera y se puede detener la búsqueda en cuanto el corte ya sirve. Para decidir si existe un empaquetamiento de tamaño al menos $g$, se elige una arista y se ramifica entre omitirla y usar cada uno de sus triángulos. Si $\sum_v\lfloor\deg(v)/2\rfloor<3g$ se descarta esa rama. Cada triángulo aporta tres incidencias de dos aristas cada una. En el orden final el criterio anterior es exacto con el mejor corte. El programa informa cualquier fallo y devuelve código de salida no nulo.

## 2. Alcance de la enumeración

Los datos de entrada son los [catálogos de grafos simples de Brendan McKay](https://users.cecs.anu.edu.au/~bdm/data/graphs.html). Se usa su exhaustividad hasta isomorfismo como entrada externa. Todo núcleo se puede renombrar según su representante, y después se prueban todos los vecindarios permitidos. Puede haber repeticiones. Se comprobaron las longitudes de registro, las cantidades y las huellas digitales. Esas comprobaciones por sí solas no prueban la exhaustividad.

| Orden final | Orden de partida | Núcleos leídos | Núcleos que requieren ramificar | Extensiones generadas en todos los niveles | Llegadas al nivel final | Fallos |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 10 | 12 005 168 | — | — | 12 005 168 | 0 |
| 11 | 9 | 274 668 | 1 081 | 59 739 | 285 | 0 |
| 11 | 10 | 12 005 168 | 18 | 2 914 | 131 | 0 |
| 12 | 10 | 12 005 168 | 969 | 121 113 | 604 | 0 |
| 13 | 10 | 12 005 168 | 128 474 | 30 167 952 | 1 536 | 0 |

Para 0 y 1 la hipótesis es imposible. Para 2 a 9 se recorrieron directamente los respectivos 2, 4, 11, 34, 156, 1 044, 12 346 y 274 668 grafos. De los de 10, solo 484 requirieron la búsqueda exacta final de triángulos. Las llegadas a las hojas no miden el coste total. Al pasar de 12 a 13 el número de extensiones generadas se multiplicó por cerca de 249.

**Corrección de auditoría.** Una versión exploratoria usó $2E/m$ en vez de $2E/(m-1)$ y se descartaron sus resultados de extensión. Ya $K_m$ ampliado a $K_{m+1}$ refuta la primera regla. Los números de la tabla provienen de la versión corregida.

Al retirar la cota de grado medio en las dos líneas de la recurrencia, dejando solo $\delta+1$ y $f+1$, se obtuvieron de nuevo 285, 604 y 1 536 llegadas en los órdenes 11, 12 y 13, con 0 fallos. En 13 se generaron 33 631 836 extensiones. Esta prueba de sensibilidad comparte código con la anterior.

**Piloto de 14.** Se recorrió el catálogo de 10 aplicando la recursión solo a los índices divisibles por 2 003, empezando en 0. En total, 5 994 núcleos, de los que 193 requirieron ramificar. Se generaron 2 226 061 extensiones en el conjunto de niveles. Ninguna rama de esta muestra exigió una comprobación en la hoja. La extrapolación lineal daría unos 4 460 millones de extensiones. El orden del catálogo y la concentración del coste en pocos núcleos impiden dar una garantía de tiempo. Este piloto no certifica 14. Se reproduce sustituyendo la llamada exterior a la recursión por la misma llamada condicionada a que el resto de dividir rows por 2003 sea cero.

## 3. Qué queda si se busca un contraejemplo de orden máximo

Supóngase que existe alguno y elíjase uno de orden máximo. Existe ese máximo por el resultado desde 104. Los filtros de [perfiles.py](perfiles.py) trabajan sobre ternas $(n,r,m)$, donde en esta sección $m=e-r$. No se cuenta un grafo por terna.

1. Se requiere $T_n<m\le T_{n+1}$. Añadir un aislado no cambia $e,r,b$. Si se añade un vértice adyacente a un conjunto independiente máximo, tampoco cambia $r$ y $b$ no decrece. Por tanto $\alpha(J)\le T_{n+1}-m$. Cuando se aplica este filtro usamos Turán en el complemento. Si $a=T_{n+1}-m>0$, se exige $e\ge\sum_{i=0}^{a-1}\binom{\lfloor(n+i)/a\rfloor}{2}$. Para $96\le n\le103$ el filtro adicional $4m<n^2$ ya deja $a\ge24$ y esta restricción de Turán es redundante.
2. El corte equilibrado exige $(\binom n2-\lfloor n^2/4\rfloor)e\ge(2r+1)\binom n2$ y $12r<n^2$. Se aplican los intervalos resueltos de [104](DESCENSO104.md) y [110](DESCENSO110.md). Al ser máximo, este orden ya es el último admisible.
3. El grafo $S$ de aristas libres de un empaquetamiento máximo es libre de triángulos y tiene $e-3r$ aristas. En un contraejemplo necesariamente
$$
 e-3r\le\lfloor(n-1)^2/4\rfloor+1.
$$
Si $S$ no es bipartito, tomamos un ciclo impar mínimo de longitud $l\ge5$. No tiene cuerdas. Cada vértice exterior tiene a lo sumo dos vecinos en él. Con tres o más, los intervalos entre vecinos sucesivos miden al menos dos y uno es impar de longitud a lo sumo $l-4$, lo que da un ciclo impar más corto. Por Mantel hay a lo sumo $\lfloor(n-l)^2/4\rfloor+2(n-l)+l$ aristas, expresión máxima en $l=5$.

Si $S$ es bipartito, en su bipartición debe quedar un triángulo empaquetado entero en un lado. En otro caso el coste sería $r$. Si el otro lado tiene $s\ge2$ vértices, a lo sumo $2s$ de los $3s$ pares desde el triángulo están libres. En efecto, si un vértice ve los tres vértices del triángulo en $S$, ningún otro puede ver dos, por el intercambio de un triángulo por dos. En ese caso hay a lo sumo $3+(s-1)\le2s$ pares libres. Sin testigo triple, el mismo tope es inmediato. Así $e(S)\le s(n-1-s)\le\lfloor(n-1)^2/4\rfloor$. Para $s\le1$ basta $e(S)\le n-1$ en los órdenes considerados.

| Órdenes | Ternas aún permitidas | Pares $(n,r)$ |
|---|---:|---:|
| 14–19 | 679 | 118 |
| 20–29 | 4 452 | 458 |
| 30–49 | 44 208 | 2 513 |
| 50–79 | 311 236 | 10 259 |
| 80–95 | 168 361 | 4 117 |
| 96–103 | 46 666 | 1 902 |

Son 575 602 ternas. Las restricciones de orden máximo sirven para buscar una contradicción global. Descartar las 58 ternas de orden 14 por sí solas no demostraría el teorema en 14 si el mayor contraejemplo pudiera estar más arriba.

## 4. Una inducción con compensación

Para una inducción ascendente tomemos ahora un contraejemplo de orden **mínimo**, sin imponer los filtros de orden máximo. Fijemos un conjunto no vacío $X$ de vértices a retirar, y llamemos $L$ al número de aristas que lo tocan. Elijamos $p$ triángulos disjuntos en aristas que toquen $X$. De sus aristas, $c$ están enteramente fuera de $X$. Sea $H$ el grafo obtenido al retirar $X$ y esas $c$ aristas. Podemos añadir a $H$ otras $z$ aristas sin crear ningún triángulo nuevo, obteniendo $H'$. La condición se impone simultáneamente, o se comprueba en cada inserción en el grafo ya modificado. Siempre se permite $z=0$.

Sea $C$ una cota para el coste de extender cualquier corte de $H'$ a las $L$ aristas que tocan $X$. Podemos reinsertar los vértices de $X$ en un orden fijo y sumar las partes enteras de la mitad de sus grados hacia los ya presentes. También vale $C=\lfloor L/2\rfloor$ por signos aleatorios independientes. Entonces
$$
 r(J)\ge r(H')+p,\quad b(J)\le b(H')+c+C,\quad
 e(H')-r(H')\ge m-L-c+z+p.
$$
En la primera relación ningún triángulo de $H'$ usa una arista nueva. En la segunda, al quitar las aristas nuevas el coste solo puede bajar. Es suficiente que
$$
  m-L-c+z+p>T_{n-|X|},\qquad c+C\le2p.
$$
Esto contradiría la minimalidad aplicando la implicación en $H'$.

**Un vértice.** Si $v$ tiene grado $d$ y su vecindario admite un matching de tamaño $\lfloor d/2\rfloor$, se toman sus triángulos por $v$. Entonces $p=c=C=\lfloor d/2\rfloor$, y basta $m-d+z>T_{n-1}$. Es importante retirar también las bases del matching. Se puede probar con distintas bases para maximizar $z$. Un par ausente sin vecino común en el grafo actual es una inserción admisible.

**Bloques.** Si $X$ contiene triángulos que usan dos o tres vértices de $X$, estos contribuyen a $p$ sin aumentar $c$. Es una manera concreta de pagar el defecto de matching de un vértice con los triángulos de otro. No está demostrado que todo contraejemplo admita un bloque reducible. Para tratar el centro conviene buscar certificados de que los bloques no reducibles son incompatibles con las desigualdades de corte y empaquetamiento. Esa tarea sigue abierta.

## 5. Reproducción

En Windows, con el compilador de .NET Framework usado en el ensayo y Python 3.9 o superior, desde esta carpeta,

~~~powershell
& $env:windir\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /optimize+ Lift.cs
python small_orders.py --fetch
python perfiles.py
~~~

[small_orders.py](small_orders.py) comprueba [las huellas](catalogue.json) antes de usar los catálogos. Sin la opción de descarga se usan los archivos locales. La prueba directa de 11 desde 10 se repite adicionalmente con el ejecutable y los argumentos 10 y 11. Para la prueba de sensibilidad, haga una copia del fuente y suprima el segundo argumento de cada mínimo de grado junto con la operación de mínimo, conservando el primer argumento. La ejecución completa de 14 se solicitaría con los argumentos 10 y 14 del programa original sin muestreo.

Es evidencia computacional reproducible sujeta al catálogo, a la prueba de la recursión y a la implementación. No es formalización Lean ni una auditoría por terceros.
