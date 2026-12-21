# Cota de movimiento para los libros de un testigo

Esta nota usa [Hicks, v1, §§9.1–9.3, (52)–(55)](https://hexagonmath.org/pdf/2612.03200v1#page=47) en la especialización de [DESCENSO128, §§2–3](DESCENSO128.md). Mantenemos las aperturas 12, 6 y 3. No se reduce el número de testigos necesario para los intercambios.

## Una mejora de la primera opción de (54)

En la notación de la prueba anterior sean $d=e/n^2$, $x=r/n^2$, $u$ la fracción acumulada de aperturas, $A,b_2,S$ las fracciones de libros de testigo triple, de dos testigos en un lado y de un único testigo en un único lado. Escribimos $\eta=1/n$ y $K$ para una cota superior del corte máximo original dividido por $n^2$. Para $\mu=43/100$ probamos
$$
 2u+Qb_2+PA+RS\le \frac{K}{4\mu}+\frac{\mu}{4}-d+3x,
$$
$$
 Q=2-3\eta/\mu,\qquad P=3-6\eta/\mu,\qquad
 R=\frac45+\frac{0.06\mu-0.0029}{2\mu}-\frac{0.96\eta}{\mu}.
$$
Los decimales son racionales exactos.

Tomemos el grafo auxiliar $D$ de la cuenta (52). Añadimos los dos brazos y el cierre de cada libro de un solo testigo en un lado, como en §9.3 de Hicks. Sean $d_i,w_i,q_i$ los grados de un vértice en $D$, en los brazos añadidos y en los cierres añadidos, divididos por $n$. Sea $h_i=d_i+w_i+q_i$. Son conjuntos disjuntos. Cada cierre por $i$ lleva exactamente un brazo por $i$ en su libro. De aquí $q_i\le w_i$ y, con esperanza uniforme sobre los vértices, $\mathbb E w=4S$, $\mathbb E q=2S$.

Partimos del corte de la vecindad en $D$ de un pivote uniforme. Movemos independientemente al lado de la vecindad cada vecino del pivote por un brazo con probabilidad $1/5$. Por (53), los extremos de un brazo tienen a lo sumo un vecino común en $D$. La contribución inicial de $D$ y los brazos es al menos
$$
 \mathbb E(d_i^2+d_iw_i)-6\,\#K_3(D)/n^3-4\eta S .
$$
En efecto, una arista cruza cuando exactamente uno de sus extremos ve al pivote en $D$. Cada vecino común resta dos incidencias.

Para un brazo orientado con pivote $j$ y vértice móvil $i$ pongamos $z=\min(d_j,w_i)$. La ganancia que podemos usar en la suma sobre brazos orientados, dividida luego por $n^2$, es al menos
$$
 g_{ji}=0.2(h_i-2z)-0.04(\min(w_j,h_i-z)-\eta).
$$
Es (55) con probabilidad constante. Para precisar el débito, si $z'$ es la fracción de vecinos de $i$ en el lado al que se mueve, hay a lo sumo $n\min(w_j,h_i-z')-1$ otros móviles adyacentes. El pivote no es móvil y está fuera de su vecindad en $D$. Al sumar por móviles, este descuento cobra dos veces cada arista con dos movimientos. Por (53), en $z'$ hay a lo sumo un contacto de $D$ y a lo sumo $nw_i-1$ contactos por brazos en unidades sin normalizar. Por tanto $z'\le z$ más la fracción de contactos por cierres. El coste de reemplazar $z'$ por $z$ es a lo sumo 0.4 por contacto normalizado, por monotonía y pendiente. Esos cierres ya cruzaban, se habían omitido de la cuenta inicial y se cobran a lo sumo una vez por pivote.

Como referencia inferior usamos $g^0_{ji}=0.2(h_i-2d_j)-0.04(w_j-\eta)$. La diferencia es no negativa y satisface
$$
 g_{ji}-g^0_{ji}\ge 0.4(d_j-w_i)_++0.04(w_j-h_i)_+.
$$
Después de sumar la referencia a la contribución inicial obtenemos
$$
 \mathbb E(d_i+0.4w_i)^2+0.2\mathbb E(w_iq_i)
 +0.04\eta\mathbb E w-6\,\#K_3(D)/n^3-4\eta S .
$$

## Cargar cada brazo una sola vez

Escribamos $\delta_i=d_i+0.4w_i-\mu$. Al tomar la tangente en $\mu$ queda el término $\mathbb E\delta_i^2$. Conservamos una orientación por brazo, con $j$ el centro del camino y $i$ el extremo del cierre de su libro. Hay exactamente $2Sn^2$ orientaciones así elegidas.

* La suma de $0.2w_i$ en esas orientaciones, dividida por $n^2$, es $0.2\mathbb E(w_iq_i)$.
* La suma de $\delta_i^2+\delta_j^2$, con el mismo divisor, es $\mathbb E(w_i\delta_i^2)\le\mathbb E\delta_i^2$.

Usando $h_i\le d_i+2w_i$ y conservando solo una cuarta parte del primer término positivo queda, por brazo,
$$
\begin{aligned}
&\delta_i^2+\delta_j^2+0.2w_i+g_{ji}-g^0_{ji}\\
&\quad\ge \delta_i^2+\delta_j^2+0.2w_i+
 0.1(d_j-w_i)+0.04(w_j-d_i-2w_i)\\
&\quad=(\delta_i-0.02)^2+(\delta_j+0.05)^2
 +0.036w_i+0.06\mu-0.0029\\
&\quad\ge0.06\mu-0.0029.
\end{aligned}
$$
Este cobro sustituye por completo el uso anterior de $0.2\mathbb E(w_iq_i)$. No se suma otra vez su mínimo por integridad.

Finalmente $\mathbb E d_i=2(d-3x+2u+2b_2+3A)$ y $\#K_3(D)\le4n^2(A+b_2/2)$ por (52). Al sustituir en la tangente $2\mu\mathbb E(d_i+0.4w_i)-\mu^2$ se obtiene la desigualdad anunciada. En particular el término finito de $S$ antes de dividir por $4\mu$ es $(0.16-4)\eta S$.

Para pasar a testigos, usamos $a=2/(P-R)$ y $c=1-aR$. El verificador comprueba $a,c\ge0$, $aQ+c\ge2$ y $2a+c<5$. Con $b_2+A+S\le x-u$ obtenemos la misma recurrencia de [DESCENSO128, §3.3](DESCENSO128.md) con las nuevas constantes.
