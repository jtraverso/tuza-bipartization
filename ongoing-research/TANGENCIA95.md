# Orden 95. Optimización del movimiento para cada perfil

El [recuento de coincidencias](COINCIDENCIAS95.md) da 678 historias. Se descartan [seis más](seis95.json) sin cambiar los precios. Quedan 604 en el nivel $m=2233$ y 68 en $m=2234$, con 89 y 46 pares $(r,m)$, respectivamente. La lista se obtiene quitando esas seis entradas de [la lista anterior](resto95.json).

En la [clasificación de las parejas gemelas](DESCENSO128.md) cada pareja consume dos libros de clase $B$. Por tanto el término de triángulos auxiliares admite $A+\lfloor B/2\rfloor$ en lugar de $A+B/2$. Además, la reserva de cuadrados de [la prueba del movimiento](DESCENSO97.md) admite cualquier $\mu>0$. En efecto, el paso que introduce el parámetro se reduce a
$$
 (d_i-\mu)^2/w_i+I(d_i-\mu)+I^2w_i/4
 = (d_i-\mu+Iw_i/2)^2/w_i\ge0
$$
para $w_i>0$, y de igual modo en el otro extremo. Las constantes de movimiento no dependen de $\mu$. La desigualdad de [§3](COINCIDENCIAS95.md) con el recuento entero es entonces
$$
 n^3\mu^2-4nD\mu+K\ge0,
$$
$$
 D=m-2r+2u+3A+2B+0.8539505 S,\qquad
 K=n(m-r-1)+24(A+\lfloor B/2\rfloor)+4(0.88588828)S .
$$
En el dominio restante $D>0$. Elegir $\mu=2D/n^2$ da la condición entera, al eliminar los denominadores,
$$
 4D^2\le nK.
$$

El [primer verificador](tangencia95.py) usa las cinco pendientes anteriores para limitar el recorrido de $W,B,A$. Con $W,B$ fijos recorre $A$ en orden decreciente. Cuando falla un precio, seguir bajando $A$ solo aumenta los tres costes condicionales. El [segundo](auditar_tangencia95.py) prescinde de esas cinco pendientes. Fija $A,B$ y recorre $S$ de menor a mayor. Si falla la desigualdad anterior, comprueba que la derivada de $4D^2-nK$ en $S$ es positiva. Como es convexa, se descarta toda la cola. Para iniciar $B$ usa $W\le r-u+2A+B$. Ambos controles reconstruyen por separado las condiciones de precio del paso anterior y cotejan las exclusiones con la lista exacta.

~~~console
python -B tangencia95.py
python -B auditar_tangencia95.py
~~~
