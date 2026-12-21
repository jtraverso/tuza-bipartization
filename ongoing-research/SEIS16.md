# Del catálogo de capacidad seis al caso de siete triángulos

Consideramos grafos simples de orden 16. Escribimos $r=\nu_3(J)$, $e=e(J)$ y $b=b(J)$. La hipótesis de densidad equivale a $e\ge61+r$. Los casos $r\le4$ se tratan [por intercambio](CUATRO.md), sin enumerar grafos.

**Hipótesis histórica H15.** Todo grafo de orden 15 con a lo sumo seis triángulos disjuntos en aristas en un empaquetamiento máximo tiene a lo sumo 62 aristas. Si tiene al menos 59, es isomorfo a un elemento del [catálogo suministrado](CORES.g6). Solo se necesita inclusión. El catálogo puede contener grafos de capacidad superior. La reconstrucción que sigue comienza en los 85 577 representantes de H15. La exhaustividad anterior y el techo de 62 son insumos heredados. Por ello los resultados de esta nota se enuncian condicionados a H15. La [demostración hasta 15](EXTREMO15.md) de la desigualdad de bipartización por sí sola no implica H15.

## Dos comprobaciones sobre los representantes

1. Cada representante tiene un corte de coste a lo sumo ocho. [El programa de orden 15](ocho15.cpp) encuentra un corte de coste a lo sumo seis salvo en dos representantes de 60 aristas, en los que el mínimo es ocho.
2. Si $n=16$, $r\le6$ y $e\ge67$, entonces $b\le6$. En efecto, al borrar un vértice de grado mínimo $d$ quedan $e-d\ge7e/8\ge58.625$ aristas. Por H15 quedan entre 59 y 62, de donde $e\le70$. Reconstruimos por tanto cada extensión de los representantes cuyo último vértice sea de grado mínimo y cuyo número de aristas esté entre 67 y 70. Transportar el vecindario del vértice borrado por un isomorfismo del hijo prueba la exhaustividad de esta reducción.

El [generador](extend.c) emite testigos. Un [segundo programa](verify_domain.c) recorre nuevamente los vecindarios posibles en orden, verifica la identidad del núcleo y la máscara, y comprueba cada empaquetamiento de siete triángulos o cada corte de coste a lo sumo doce. Dos núcleos ya tienen siete triángulos disjuntos en aristas. Se certifican individualmente 62 451 611 descartes de extensiones. El programa coteja todo el flujo retenido con las extensiones reconstruidas y exige el final de ambos archivos. La siguiente tabla da las multiplicidades de los **cortes encontrados de nuevo** sobre el flujo retenido.

| Aristas | Coste 3 | Coste 4 | Coste 5 | Coste 6 | Total |
|---:|---:|---:|---:|---:|---:|
|67|14|573|17 644|349 892|368 123|
|68|0|35|1 639|49 170|50 844|
|69|0|0|86|4 468|4 554|
|70|0|0|0|209|209|

[El cálculo nuevo](seis16.cpp) empieza con vecindarios y, si hace falta, prueba biparticiones en código Gray fijando el último vértice. Al trasladar un vértice al primer lado el coste varía en dos veces el número de vecinos que ya están allí menos el grado. Se invierte el signo en el traslado inverso. El programa termina la búsqueda de cada corte al llegar a seis o menos. Los 423 730 registros son extensiones etiquetadas y los costes de la tabla son cotas superiores.

## Transferencia

Para $r=5$ basta la segunda comprobación. Si $e=66$, añadimos cualquier par ausente. El número de empaquetamiento aumenta a lo sumo en uno, y el coste de bipartización nunca disminuye al añadir aristas. Para $r=6$ se aplica directamente.

Para $6\le r\le12$ y $e\ge67+3(r-6)$ quitamos las tres aristas de cada uno de $r-6$ triángulos de un empaquetamiento máximo. La capacidad restante es exactamente seis, pues una mejora se extendería al grafo original. Restaurando todas las aristas en el mismo corte obtenemos
$$
 b\le6+3(r-6)\le2r.
$$

## Siete triángulos con 68 o 69 aristas

Sea $d$ el grado mínimo. Si algún vértice de grado $D\le e-60$ está en un triángulo, lo borramos junto con la arista opuesta. El hijo tiene al menos 59 aristas y capacidad a lo sumo seis porque todo empaquetamiento suyo se puede prolongar con ese triángulo. Por H15 y la primera comprobación, al restaurar la arista y poner el vértice en el mejor lado obtenemos coste a lo sumo $8+1+\lfloor D/2\rfloor\le13$.

En adelante todos los vértices de grado a lo sumo $e-60$ tienen vecindarios independientes. Sea $x$ de grado mínimo. Como $d\le8$, su vecindario $A$ es independiente. Si $d\le6$, quitamos $x$ y las aristas de cualquier triángulo. Quedan al menos 59 aristas y capacidad a lo sumo seis. Restaurar cuesta a lo sumo $3+\lfloor d/2\rfloor$, para un total de a lo sumo 14.

Si $d=8$, el corte de $A$ tiene al menos 64 aristas cruzadas. Supongamos $d=7$. Si todos los vértices de $A$ están en triángulos, tienen grado al menos nueve y cruzan al menos 63 aristas. En el otro caso algún $a\in A$ tiene vecindario independiente de tamaño al menos siete en el complemento de $A$, que tiene nueve vértices. Ese vecindario contiene a $x$. Como $x$ es aislado en el complemento de $A$, a lo sumo $\binom82-\binom62=13$ aristas son internas al corte. Queda probado $b\le14$.

## Reproducción y frontera

Ejecutar en este directorio con Python 3.11 o posterior y GCC/G++ disponibles en PATH. La reconstrucción requiere aproximadamente 2 GB temporales.

~~~console
python -B replay16.py
python -B perfiles16.py
~~~

[El recuento](perfiles16.py) aplica estas implicaciones a los 193 pares pendientes tras el lema de cuatro. Bajo H15 quedan **166 pares**, con $8\le r\le23$. Los primeros son $r=8$, $69\le e\le72$. Este recuento describe condiciones necesarias y no prueba la existencia de un grafo en ninguno de esos pares.

En órdenes 17, 18, 19 y 20, las bandas históricas de capacidad seis son respectivamente 75–78, 83–87, 92–96 y 102–106 aristas. El filtro de [cuatro.py](cuatro.py) deja para $r=6$ las subbandas 75–78, 83–86, 92–95 y 102–104. Un corte certificado de coste doce basta en cada una. Esta comparación de dominios no vuelve a verificar los cuatro catálogos ni descuenta sus casos.
