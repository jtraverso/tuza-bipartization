# Dos triángulos del mismo color fuerzan un centro común

**Teorema.** Sea $J$ un grafo simple de orden $n\ge16$, con $e$ aristas, número de empaquetamiento $r=\nu_3(J)$ y coste mínimo de bipartización $b(J)$. Escribamos $M=\lfloor(n-1)^2/4\rfloor$. Si
$$
 r\ge4,\qquad h=e-3r\ge M-3,
$$
entonces $b(J)\le2r$.

En particular $e-r>\lfloor n(n-1)/4\rfloor$ implica $b(J)\le2r$ para $r=4$ y todo $n\ge16$. En el orden 16 se incluyen $e=65$ y $66$, con $h=53$ y $54$, respectivamente. Con [el lema de la parte libre](VENTANA20.md) esto cubre $0\le r\le4$. El argumento no utiliza catálogos de grafos.

## 1. Un corte del grafo libre

Fijamos un empaquetamiento máximo. Las $h$ aristas restantes forman un grafo $H$ sin triángulos. Recordemos el intercambio básico. Si dos vértices distintos ven por aristas libres sendas parejas de un mismo triángulo empaquetado, las parejas deben coincidir. En caso contrario reemplazamos un triángulo por dos. En particular, ningún vértice ve los tres vértices de un triángulo cuando otro ve una pareja.

Si $H$ no es bipartito, el argumento del ciclo impar más corto de [VENTANA20, §1](VENTANA20.md) da un ciclo inducido de longitud cinco. En efecto, para $k\ge7$ se obtendría
$$
 h\le k+2(n-k)+\lfloor(n-k)^2/4\rfloor<M-3 .
$$
El exterior de orden $p=n-5$ tiene al menos $\lfloor p^2/4\rfloor-4$ aristas. Para $p\ge12$ esta cantidad supera $\lfloor(p-1)^2/4\rfloor+1$, de modo que es bipartito.

**Excepción de orden 16.** Si el exterior de orden 11 no es bipartito, tiene exactamente 26 aristas. Hay igualdad en el conteo del ciclo impar, tanto en el grafo libre como en el exterior. Cada vértice exterior ve dos vértices del primer pentágono. La pareja que ve es la vecindad de un único índice del pentágono, que le asignamos. Dos vértices exteriores adyacentes tienen índices consecutivos porque las parejas son disjuntas. En los once vértices hay un segundo pentágono inducido, pues un ciclo impar mínimo de longitud al menos siete daría menos de 26 aristas. Sus cinco índices dan una vuelta completa, ya que cinco pasos de signo $\pm1$ que suman cero módulo cinco deben tener el mismo signo. Los seis vértices restantes ven cada uno dos vértices del segundo pentágono, necesariamente los de índices consecutivos al propio. Entre ellos hay exactamente nueve aristas y por igualdad en Mantel forman un $K_{3,3}$. No puede faltar una arista entre índices consecutivos dentro de estos seis vértices, ya que dos en una misma parte tienen un vecino común y sus índices no pueden ser consecutivos. Así $H$ se obtiene sustituyendo cada vértice del pentágono por un conjunto independiente de tamaño al menos dos y uniendo completamente clases consecutivas. Cada par ausente tiene al menos dos vecinos libres comunes. El intercambio básico prohíbe entonces cualquier triángulo empaquetado, imposible.

Por tanto, podemos suponer bipartito el exterior.
Sean $X,Y$ sus partes. La suma del desequilibrio $\lfloor p^2/4\rfloor-|X||Y|$, los pares ausentes entre las partes y el defecto respecto de dos vecinos en el ciclo, sumado sobre el exterior, es a lo sumo cuatro.

Cada parte contiene un vértice con dos vecinos en el ciclo y adyacente a toda la otra parte. Si la parte menor tiene tamaño al menos cinco, esto se sigue de la suma anterior. Con tamaño cuatro, el desequilibrio es al menos dos. Con tamaño a lo sumo tres, el desequilibrio ya superaría cuatro. Los dos vértices elegidos ven pares independientes y disjuntos del ciclo. Situamos cada par frente a la parte que lo ve. Las aristas al exterior de estos cuatro vértices cruzan por ausencia de triángulos. El quinto vértice tiene $i,j$ vecinos en las partes exteriores, con $ij\le4$, pues los pares correspondientes deben faltar. Colocándolo en el mejor lado obtenemos coste $1+\min(i,j)\le3$ en $H$.

Si este coste es tres, necesariamente $i=j=2$. Se agotó el presupuesto de cuatro, de modo que $X,Y$ están equilibrados, todos los vértices exteriores ven dos vértices del ciclo y $h=M-3$. Llamemos $x$ al quinto vértice. En el corte de $H-x$ las partes tienen tamaños equilibrados y cada una contiene tres vecinos de $x$, dos exteriores y uno del ciclo. Faltan los nueve pares entre estos dos tríos. Son exactamente todos los que faltan, pues $h-6=M-9$. Por tanto, dos vértices cualesquiera del mismo lado distintos de $x$ tienen al menos cuatro vecinos comunes libres. Un triángulo empaquetado monocromático tendría que contener a $x$. Pero sus otros dos vértices, al no ser vecinos libres de $x$, ven a todos los vértices opuestos de $H-x$, incluidos los vecinos de $x$. El intercambio básico lo impide. El coste en $J$ es así $r+3\le2r$.

## 2. Dos triángulos monocromáticos

En los demás casos elegimos un corte óptimo de $H$ de coste $c\le2$. Esto incluye el caso bipartito. Hay al menos $M-5$ aristas cruzadas libres. Si hay $s$ triángulos empaquetados monocromáticos, el coste en $J$ es $c+r+2s$. Para fallar hacen falta al menos dos.

No puede haber dos en partes opuestas. Fuera de su rectángulo de tres por tres se pierden al menos $n-6$ pares cruzados, pues ningún vértice ve por aristas libres los tres vértices de la parte opuesta **salvo que sea el único testigo de parejas**. Precisamos esta cuenta incluyendo la excepción. Para cada triángulo, si algún vértice opuesto ve sus tres vértices, todos los demás ven a lo sumo uno. En ese caso, para las partes de tamaños $a,b$, con el triángulo en la primera, la cuenta total es a lo sumo $(a-2)b+2\le\lfloor(n-2)^2/4\rfloor+2$. Para $n\ge16$ esto solo permite igualdad con $M-5$. En igualdad, todos los vértices de la primera parte ajenos al triángulo ven toda la segunda parte. Hay al menos dos de ellos, lo que impide el triángulo opuesto. Si no hay excepción en ninguno de los dos triángulos, el rectángulo pierde al menos cuatro pares. Perder solo tres exigiría una permutación de ausencias, con tres parejas vistas distintas. Por tanto se cruzarían a lo sumo
$$
 \lfloor n^2/4\rfloor-(n-6)-4=\lfloor(n-2)^2/4\rfloor+1<M-5 .
$$

Consideremos dos triángulos monocromáticos en el mismo lado, de tamaño $a+1$, con $b'$ vértices enfrente. Estos triángulos comparten a lo sumo un vértice. Si uno tiene un testigo que ve sus tres vértices, se fuerza la igualdad del párrafo anterior. El otro triángulo entonces contiene al menos dos vértices adyacentes por aristas libres a toda la parte opuesta. Si son disjuntos es imposible. Si comparten $x$, el testigo de los tres ve también todo el segundo triángulo, contradicción. Así cada vértice opuesto pierde al menos un contacto con cada triángulo.

Algún vértice opuesto pierde solo un contacto en la unión, ya que en otro caso habría a lo sumo $(a-1)b'\le\lfloor(n-2)^2/4\rfloor$ aristas cruzadas. Luego los triángulos comparten precisamente el vértice $x$ de ese contacto ausente. Este testigo ve las dos parejas no incidentes con $x$. Por el intercambio, cada vecino libre opuesto de $x$ pierde los cuatro contactos con las parejas. Si $d$ es el número de tales vecinos,
$$
 h-c\le ab'-3d\le M-3d,\qquad 3d\le3+c\le5 .
$$
Por ello $d\le1$. Al quitar $x$ quedan al menos $M-6>\lfloor(n-2)^2/4\rfloor$ aristas cruzadas. Como en [VENTANA20](VENTANA20.md), no queda ninguna arista interna libre. Tampoco queda un triángulo monocromático empaquetado ajeno a $x$, pues con $n-1$ vértices su cuenta cruzada sería a lo sumo $\max(\lfloor(n-2)^2/4\rfloor,\lfloor(n-3)^2/4\rfloor+2)$. Por optimalidad $c\le d$.

## 3. Reinsertar el centro

Si $c+d\le1$, las dos posiciones de $x$ cuestan en total a lo sumo $4r+1$ en $J$, pues ningún triángulo es monocromático en ambas. Si $c=d=1$, ambas posiciones son óptimas en $H$. Para que ambas fallen, cada una debe tener al menos dos triángulos monocromáticos. En cada posición esos dos triángulos comparten $x$. Sus cuatro parejas de extremos, dos por lado, no contienen vecinos libres de $x$. Por el argumento anterior hay cuatro ausencias en la columna del vecino opuesto y cuatro en la fila del vecino del mismo lado. Son disjuntas, pues ninguna de ellas es el par entre esos dos vecinos. En cambio en el rectángulo sin $x$ faltan a lo sumo $M-(h-c-d)\le5$ pares. Esto concluye la prueba.
