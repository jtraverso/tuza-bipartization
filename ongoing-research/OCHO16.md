# Del corte de coste doce en orden 15 a los casos de ocho, nueve y diez triángulos en orden 16

Sea $J$ simple de orden 16, con $r=\nu_3(J)$, $e$ aristas y $e\ge61+r$. Probamos $b(J)\le2r$ para $r=8,9$ y para $r=10$ con $e\ge74$. La entrada computacional común es la siguiente.

**Lema de orden 15.** Si $G$ tiene 15 vértices, al menos 61 aristas y $\nu_3(G)\le8$, entonces $b(G)\le12$.

La [prueba previa hasta 15](EXTREMO15.md) solo exigiría coste 16 cuando hay ocho triángulos en un empaquetamiento máximo. Las cuatro unidades ahorradas aquí pagan la restauración de un vértice de grado ocho o nueve. El lema se verifica desde los grafos de orden diez. Prescinde de la hipótesis histórica [H15](SEIS16.md).

## Reservar antes de retirar

Si borramos un vértice $x$ de grado $d$ y un matching de $j$ aristas en su vecindario, cualquier empaquetamiento del hijo admite los $j$ triángulos reservados con centro $x$. En consecuencia la capacidad restante es a lo sumo $r-j$. Si aún supera ocho, quitamos las aristas de tantos triángulos de un empaquetamiento máximo del hijo como haga falta para dejar ocho. Cada triángulo retirado reduce exactamente en uno la capacidad. Para $j\le r-8$ basta pues verificar
$$
 e-d-j-3(r-8-j)\ge61,\qquad
 12+j+3(r-8-j)+\lfloor d/2\rfloor\le2r .
$$
En efecto, restauramos todas las aristas retiradas en el hijo y colocamos $x$ en el lado más barato. Podemos usar las dos desigualdades aun si se retiraron menos triángulos.

Por [el lema de cuatro](CUATRO.md) suponemos $e\le52+3r$. El grado mínimo $\delta$ es a lo sumo $\lfloor e/8\rfloor$.

**Ocho.** Tenemos $69\le e\le76$. Tomamos $d=\delta\le9$ y $j=0$. El hijo tiene al menos $\lceil7e/8\rceil\ge61$ aristas y restaurar cuesta a lo sumo cuatro. Esto incluye los cuatro casos $69\le e\le72$ que quedaban bajo H15.

**Nueve.** Tenemos $70\le e\le79$. Si un vértice de grado $d\le\min(9,e-62)$ está en un triángulo, reservamos uno en él. Si $\delta\le6$ basta $j=0$ en un vértice de grado mínimo. En adelante ese vértice tiene vecindario independiente $A$, ya que $\lfloor e/8\rfloor\le\min(9,e-62)$. Para $\delta\ge8$ el corte de $A$ cruza al menos 64 aristas, suficientes. Si $\delta=7$ y todos sus vecinos tienen grado al menos nueve, cruza al menos 63. En otro caso un vecino de grado a lo sumo ocho también tiene vecindario independiente. Los dos vecindarios son disjuntos y cubren al menos 14 vértices. Puestos en lados opuestos, quedan a lo sumo dos vértices que cuestan como máximo siete cada uno.

**Diez, con $74\le e\le82$.** Si $\delta\le5$ tomamos $j=0$. Si $\delta\ge10$ el vecindario de un vértice de grado mínimo tiene grado mínimo interno al menos $2\delta-16\ge4$. Contiene dos aristas disjuntas, pues un matching maximal de tamaño uno dejaría un vértice con a lo sumo dos vecinos. Usamos $d=\delta\le10$ y $j=2$. En el intervalo restante, un vértice de grado a lo sumo nueve en un triángulo permite $j=1$. Las dos desigualdades de reserva son válidas en cada caso.

Queda $6\le\delta\le9$ y todo vértice de grado a lo sumo nueve tiene vecindario independiente. Sea $x$ de grado mínimo y $A=N(x)$. Cada vecino tiene grado a lo sumo $16-\delta$. Si un vecino $y$ de grado a lo sumo nueve satisface $d(y)+\delta\ge13$, ponemos $N(x),N(y)$ en lados opuestos y añadimos al azar los $s\le3$ vértices restantes. Al no ver a $x$ ni a $y$, inciden en a lo sumo $s(14-s)+\binom{s}{2}\le36$ aristas. El coste esperado es a lo sumo 18.

Por tanto $\delta=6$, y los vecinos de $x$ tienen grado seis o diez. Si todos tienen grado diez, existe un $K_{6,10}$ completo entre $A$ y su complemento. Para $e\le80$ basta ese corte. Si $e>80$, en el lado de diez hay al menos 21 aristas. Partimos los pares de ese lado en nueve matchings perfectos colocando un punto fijo y nueve puntos en $\mathbb Z_9$. En la clase $i$ emparejamos el punto fijo con $i$ y cada $i+j$ con $i-j$ para $1\le j\le4$. Las seis mejores clases contienen al menos 14 aristas presentes. Un centro distinto de $A$ por clase produce más de diez triángulos disjuntos en aristas.

Finalmente tomamos $y\in A$ de grado seis y $B=N(y)$. Los conjuntos $A,B$ son independientes y disjuntos, ambos de tamaño seis. Aplicando el argumento anterior también a $y$, los grados allí son seis o diez. Alguno es diez, pues de lo contrario todos los triángulos estarían en los cuatro vértices restantes. Por simetría sea $z\in A$ de grado diez. Ve todo el complemento de $A$. Cada vértice de grado seis de $B$ tiene vecindario independiente que contiene a $z$, necesariamente igual a $A$. Los de grado diez ven todo $A$ también.

Hay pues 36 aristas cruzadas garantizadas. Poner los cuatro vértices restantes al azar cuesta en esperanza $(e-36)/2$, suficiente hasta $e=77$ por integridad. Para $e\ge78$, si $h$ vértices de $A\cup B$ tienen grado diez, entonces $e\le36+4h+6$, luego $h\ge9$. Como $x,y$ tienen grado seis, hay al menos cuatro vértices de grado diez en cada lado. Cada uno de los cuatro vértices restantes forma el centro de cuatro triángulos sobre un matching perfecto entre cuatro vértices de grado diez de cada lado. Usando cuatro matchings disjuntos del $K_{4,4}$ (las traslaciones en $\mathbb Z_4$), obtenemos dieciséis triángulos disjuntos en aristas, contradicción.

## Verificación del lema

El [programa](cap8.c) reconstruye cada grafo candidato mediante inserciones de un vértice de grado mínimo desde el catálogo de McKay de orden diez. En caso de empate, al borrar elegimos el vértice de grado mínimo con menos vecinos de grado mínimo y después con menos triángulos. Se aceptan todos los empates restantes. Invirtiendo esta regla, un vértice nuevo de grado $d$ debe ver a todos los de grado menor que $d$. Si el núcleo tiene $i$ vértices, $a$ aristas y grado mínimo $l$ con multiplicidad $h$, se requiere
$$
 d\le\min(\lfloor2a/(i-1)\rfloor,l+\mathbf1_{h\le l+1}).
$$
El primer límite es el grado medio tras la inserción. Para el segundo, cada grado sube a lo sumo uno. Reiterar el primer límite y permitir un aumento de uno por paso da un techo de aristas finales por monotonía. Se descarta si queda por debajo de 61.

Un empaquetamiento explícito de nueve basta para descartar. Primero se construye uno voraz. La búsqueda adicional elige una arista en algún triángulo y considera usarla en cada triángulo disponible u omitirla. La suma de las partes enteras de los semigrados debe alcanzar tres veces el objetivo. Agotar el presupuesto en un nodo intermedio solo hace perder una ocasión de poda. En el último nivel la búsqueda es completa. Al insertar un vértice también se prolonga el empaquetamiento mediante un matching en las aristas aún disponibles de su vecindario. Una arista omitida por la búsqueda puede quedar fuera de esta prolongación sin invalidar el testigo.

Desde orden 13 se intenta una mejora local del corte y, si es preciso, se recorren todas las biparticiones con un vértice fijo en código Gray. Cada inserción de grado a lo sumo nueve cuesta a lo sumo cuatro. Se usa esa poda únicamente si el techo de los grados futuros la permite. En orden 15 todo candidato que no admita nueve triángulos debe exhibir un corte de coste a lo sumo doce para que el programa acepte.

El [controlador](cap8.py) coteja la huella del catálogo y el número y longitud de los registros. La [ejecución íntegra](cap8-record.txt) recorrió 12 005 168 núcleos en 432 lotes sin salto y 509 931 565 extensiones tras el desempate. Llegaron 3 065 historias al nivel 15. Estos son recuentos de búsqueda, no de clases de isomorfismo. La exhaustividad depende del catálogo externo, igual que en [la prueba hasta 15](EXTREMO15.md).

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC cap8.c -o cap8.so
python -B -u cap8.py 10 15 9
~~~

En Windows usar la extensión .dll en lugar de .so. El último argumento indica procesos. Omitir el argumento de muestreo opcional. Esta comprobación es computacional, sin formalización en Lean.
