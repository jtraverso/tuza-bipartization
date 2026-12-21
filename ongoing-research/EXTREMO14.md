# Comprobación exhaustiva del orden 14

Con $T_N=\lfloor N(N-1)/4\rfloor$, $r=\nu_3(J)$ y $b=e(J)-\operatorname{MaxCut}(J)$, no hay grafo simple de orden $N=14$ que satisfaga simultáneamente $e(J)-r>T_N$ y $b>2r$. Combinado con [el barrido anterior](EXTREMO13.md), esto cubre los órdenes hasta 14. Es una comprobación sobre grafos generales. La [inducción por paridad](INDUCCION.md) es independiente del barrido.

## Exhaustividad de la generación

En cada eliminación elegimos un vértice de grado mínimo que tenga, entre los candidatos, el menor número de vecinos del mismo grado. Cualquier grafo de orden 14 admite esta historia hasta orden 10. Tomamos un representante del núcleo de orden 10 del [catálogo de McKay](https://users.cecs.anu.edu.au/~bdm/data/graphs.html) y reconstruimos en sentido inverso. El isomorfismo del núcleo transporta los vecindarios elegidos en los pasos siguientes.

En el núcleo actual de orden $m$, tamaño $E$ y grado mínimo $\delta$, el nuevo grado $d$ es a lo sumo $\delta+1$. Todo vértice antiguo de grado menor que $d$ es vecino obligatorio. Por tanto solo cabe probar $\delta+1$ si hay a lo sumo $\delta+1$ vértices de grado mínimo. Se enumeran todos los conjuntos de tamaño $d$ que incluyen a los obligatorios. Los vértices antiguos empatados con el nuevo son los obligatorios y los de grado $d$ que no fueron elegidos. Si hay $a$ obligatorios, el nuevo tiene $a$ vecinos empatados. Cualquier otro empatado debe tener al menos $a$ vecinos empatados, incluido el nuevo si corresponde. El código solo aplica este filtro para $a\ge2$. Omitirlo para valores menores puede duplicar historias, pero preserva cobertura.

## Poda y decisión

Con un empaquetamiento de tamaño $g$ y un corte de coste $B$ en el núcleo, para el primer grado $d$ iniciamos $f=d$, $E'=E+d$, $L=\lfloor d/2\rfloor$. Para cada orden actual $s=m+1,\ldots,N-1$ actualizamos sucesivamente
$$
 f\leftarrow\min(f+1,\lfloor2E'/(s-1)\rfloor),\qquad E'\leftarrow E'+f,\qquad L\leftarrow L+\lfloor f/2\rfloor.
$$
En efecto, los $s$ vértices antiguos suman a lo sumo $2E'+f_{\rm nuevo}$ grados después de una inserción de grado $f_{\rm nuevo}$, y cada uno tiene al menos ese grado. Situar el nuevo vértice en su lado más barato cuesta a lo sumo la mitad de su grado, redondeando hacia abajo. Por tanto $E'$ y $B+L$ acotan el tamaño y el coste en toda continuación. Se puede detener toda la rama si
$$
 g\ge\min(E'-T_N,\lceil(B+L)/2\rceil).
$$
Ambas cotas son monótonas en $d$, de manera que la misma poda sirve para todos los grados inferiores.

El programa intenta primero un empaquetamiento voraz y un corte obtenido por mejoras locales. Si hace falta, recorre los cortes por código Gray con un vértice fijo, deteniéndose antes si ya dispone de un testigo suficiente. Para alcanzar un objetivo de empaquetamiento elige una arista, ramifica sobre cada triángulo que la usa y también sobre omitirla. La suma de las partes enteras de los semigrados debe ser al menos tres veces el objetivo. El subgrafo guardado al alcanzar el objetivo solo contiene aristas disponibles. Un matching en sus aristas entre vecinos del próximo vértice produce triángulos adicionales disjuntos. Se suma al tamaño del testigo que dejó esas aristas. La cota heredada de otra rama de cálculo solo se combina por máximo. Al llegar a $N$ se toma $L=0$ y $E'=E$, de modo que el test final es exacto.

## Ejecución completa

| Orden | Visitas | Visitas que ramificaron |
|---:|---:|---:|
| 10 | 12 005 168 | 407 624 |
| 11 | 49 655 488 | 15 462 420 |
| 12 | 231 955 919 | 174 513 |
| 13 | 211 347 | 3 322 |
| 14 | 27 792 | 0 |

Se procesaron 589 359 055 extensiones después del filtro de empates y antes de la poda por el matching adicional. Son historias, con posibles repeticiones. El proceso devolvió PASS sin muestreo en 247.8 segundos en la máquina de trabajo. Como controles se repitieron las parejas de órdenes inicial y final (10,10), (9,12) y (10,13).

## Reproducción

Desde esta carpeta, en PowerShell, con el compilador Clang distribuido junto con Lean,

~~~powershell
python small_orders.py --fetch --hashes
$l=lean +leanprover/lean4:v4.35.0 --print-prefix
& "$l\bin\clang.exe" -O3 -march=native -ffreestanding -nostdlib -shared '-Wl,--entry,entry' frontier.c -o frontier.dll
python -u frontier.py 10 14 8
~~~

En Linux se puede compilar con la orden siguiente y usar el mismo controlador de Python.

~~~sh
cc -O3 -march=native -shared -fPIC frontier.c -o frontier.so
~~~

[frontier.py](frontier.py) verifica la huella del catálogo con [catalogue.json](catalogue.json), su longitud y la cobertura de los lotes. El argumento final 8 indica el número de procesos. No añadir un cuarto argumento de salto mayor que uno, que solo sirve para ensayos. [frontier.c](frontier.c) hace la búsqueda. La exhaustividad del catálogo externo es una entrada de esta prueba computacional. El uso de Clang no constituye una verificación en Lean.
