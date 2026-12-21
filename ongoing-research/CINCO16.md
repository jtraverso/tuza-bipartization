# Orden 16 sin la hipótesis histórica H15 para cinco, seis y siete triángulos

**Lema.** Para cada $s\in\{5,6,7\}$, todo grafo $G$ de orden 15 satisface
$$
 e(G)\ge53+s,\quad \nu_3(G)\le s\quad\Longrightarrow\quad b(G)\le2s-4.
$$
La comprobación conjunta parte del catálogo de McKay de orden diez como en [la prueba para ocho](OCHO16.md). La conclusión se aplica incluso cuando el máximo tiene menos de $s$ triángulos.

**Aplicación.** En orden 16, para $r=s$ la densidad exige $e\ge61+s$. Por [el lema de cuatro](CUATRO.md) podemos suponer $e\le52+3s\le73$. Retiramos un vértice de grado mínimo $d\le\lfloor e/8\rfloor\le9$. Quedan al menos $\lceil7e/8\rceil$ aristas, respectivamente al menos 58, 59 y 60. El número de empaquetamiento no aumenta. El lema da un corte de coste $2s-4$ o menor, y reinsertar el vértice en el lado más barato cuesta como máximo cuatro. Esto sustituye la hipótesis [H15](SEIS16.md) para estos tres valores de $r$.

## Verificación conjunta

El [programa](fast57.c) usa la misma regla de desempate, búsqueda de empaquetamientos, código Gray y generación exhaustiva que [el cálculo de coste doce](OCHO16.md). Cambia la poda. Desde un núcleo de $i$ vértices y $a$ aristas enumeramos las posibles sucesiones de grados de inserción hasta 15. El primer grado respeta el tope del núcleo. Cada grado siguiente es a lo sumo el anterior más uno y satisface la restricción de grado medio tras insertar. Solo interesan órdenes finales con $E\ge58$ aristas. La mayor capacidad relevante entonces es $s_*=\min(7,E-53)$.

En cada sucesión los tramos de subidas consecutivas en una unidad forman cliques. En efecto cada vértice del tramo ya insertado debe ganar el nuevo contacto para mantenerse en el mínimo siguiente. Para cada tramo contamos los triángulos garantizados por [la desigualdad de Hall y las construcciones directas](BLOQUES.md) con radios al núcleo de partida. Al insertar con grado $z$ sobre $j$ vértices se tienen al menos $z-(j-i)$ contactos con el núcleo, cantidad constante dentro del tramo. Las garantías se actualizan por diferencias sucesivas. Su suma $p$ no usa pares internos al núcleo ni comparte aristas entre tramos.

Para cada tope del primer grado se guardan los máximos, incluyendo cero,
$$
 R_*=\max(s_*-p+1),\qquad L_*=\max\sum_d\lfloor d/2\rfloor ,
$$
donde se suman los costes de las inserciones con multiplicidad. Si el núcleo admite $g\ge R_*$ triángulos, toda continuación relevante supera la capacidad correspondiente. Si un corte del núcleo tiene coste $c$ y $c+L_*\le2\max(5,g)-4$, toda continuación satisface el lema para cada capacidad admisible. Al fijar el primer vecindario se puede aumentar $g$ con un matching de aristas disponibles. Se consulta entonces la tabla del núcleo ampliado, sin volver a contar la primera inserción.

En el nivel 15 se calcula primero un corte. Si su coste no basta para la menor capacidad aún posible, se completa el recorrido de los cortes y se obtiene el óptimo $b$. Las capacidades amenazadas satisfacen $2s-4<b$, es decir $s\le\lfloor(b+3)/2\rfloor$. Basta encontrar
$$
 \min(s_*+1,\lfloor(b+3)/2\rfloor+1)
$$
triángulos disjuntos en aristas. El programa rechaza el lote si falla esta prueba. El orden de estas dos búsquedas evita calcular máximos de empaquetamiento en hojas ya resueltas por un corte.

## Reproducción

Desde esta carpeta, con Python y GCC en Linux, ejecutar

~~~console
python small_orders.py --fetch --hashes
gcc -O3 -march=native -shared -fPIC fast57.c -o fast57.so
python -B -u fast57.py 10 15 5
python -B perfiles_reserva16.py
~~~

En Windows cambiar .so por .dll. El [controlador](fast57.py) revisa la huella y longitud de los registros de entrada. La [salida](fast57-record.txt) registra los recuentos parciales en orden de finalización, que puede variar. La última línea permite comparar los totales. En 432 lotes se procesaron 12 005 168 núcleos y 369 357 224 extensiones tras los desempates. Llegaron 6 153 321 historias al nivel 15. La prueba requiere el catálogo externo y la corrección del programa.

En conjunto con [las reservas](OCHO16.md) quedan 154 pares de parámetros sin H15. Bajo H15 se pueden descartar tres adicionales mediante la [transferencia de capacidad seis](SEIS16.md), quedando 151. El primer caso abierto en ambos recuentos es $r=10,e=71$.
