# Bipartización desde 112 y poda hasta 96 en baja densidad

**Teorema.** Sea $J$ un grafo simple de orden $n\ge112$. Escribamos $e=e(J)$, $r=\nu_3(J)$ y $b(J)=e-\operatorname{MaxCut}(J)$. Entonces

$$
 2(e-r)>\binom n2 \quad\Longrightarrow\quad b(J)\le2r .
$$

Esta nota de investigación completa [la demostración desde 128](DESCENSO128.md) con una ventana de dieciséis órdenes. Se usan el argumento combinatorio de esa nota, los lemas locales de [Hicks v1](https://hexagonmath.org/pdf/2612.03200v1) allí indicados y los certificados que se especifican abajo. El [preprint](https://doi.org/10.5281/zenodo.25457087), lema 4, da como corolario Tuza para grafos split con clique de al menos 112 vértices. Aquí la mejora del umbral se refiere a la implicación para grafos generales.

## 1. Reducción de la ventana

Basta considerar $112\le n\le127$. Supongamos que hay un contraejemplo y aumentemos su orden con vértices aislados mientras se conserve la hipótesis. Las cantidades $e,r,b$ no cambian, y llegar a 128 contradiría el resultado anterior. Al detenernos, con $x=r/n^2$ y $d=e/n^2$, resulta

$$
 \binom n2+1\le2(e-r)\le\binom{n+1}2,\quad
 d=\tfrac14+x+\epsilon,\quad
 -\tfrac1{448}+\tfrac1{2\cdot127^2}\le\epsilon\le\tfrac1{448}.
$$

En un corte equilibrado uniforme la probabilidad de que un par sea interno es a lo sumo $(n-1)/(2n)$. Por tanto $4x<(1-1/n)d\le(1-1/n)(1/4+x+1/(4n))$, de donde $x<1/12$. Separamos en $x=1/200$.

## 2. Poda con umbral variable

Fijemos un empaquetamiento máximo y tomemos como $S_0$ el grafo sin sus aristas. Es libre de triángulos por maximalidad. Supongamos $x\le1/200$. Entonces

$$
 e(S_0)=e-3r\ge E=\lfloor n(n-1)/4\rfloor+1-2\lfloor n^2/200\rfloor.
$$

Eliminamos vértices sucesivamente. Si ya se eliminaron $k$ vértices con topes de grado $D_1,\ldots,D_k$, escribimos

$$
 m=n-k,\quad L=\sum_{i=1}^k D_i,\quad E_k=E-L .
$$

El grafo restante tiene al menos $E_k$ aristas. Si $4E_k>m^2$, ese estado es imposible por Mantel. En caso contrario escogemos un entero $d_k$ como sigue. Sea $a(v,z)=\lfloor(v+\sqrt{v^2-4z})/2\rfloor$. Partimos de $(v,z)=(m,E_k)$ y pasamos a $(v-1,z-\lfloor2v/5\rfloor)$ mientras $4z\le v^2$. Pedimos

$$
 2d_k\ge a(m,E_k)+4,\qquad
 d_k-(m-v)>v/5,\qquad 2(d_k-(m-v))>a(v,z)
$$

para todos los estados posibles. El programa elige el menor entero con esas propiedades y vuelve a comprobar las tres desigualdades. Si hay un vértice de grado menor que $d_k$, lo retiramos con $D_{k+1}=d_k-1$. Si no lo hay, paramos.

Por [§6.1–6.2 de la prueba anterior](DESCENSO128.md), las dos últimas desigualdades permiten recuperar una bipartición del núcleo $H$ de orden $m$ a partir del subgrafo de grado mínimo superior a dos quintos de su orden. La primera garantiza cuatro vecinos comunes a cada par del mismo lado. El núcleo es conexo. Esta parte solo utiliza el grado mínimo en el momento de parar y la cota $E_k$.

Conservamos la apertura única con cuatro testigos de [§5](DESCENSO128.md). Sean $M$ los pares cruzados ausentes del núcleo, $c_i$ el grado de cada retirado hacia el núcleo en $S_0$, $s_i\le t_i$ sus grados hacia los lados del núcleo tras la apertura y $g_i=D_i-c_i$. Tenemos $g_i\ge0$, $g_i\ge D_i-s_i-t_i$ y $s_it_i\le M$. Si $2t_i\ge D_i$ se obtiene directamente $D_i(2s_i-g_i)\le4s_it_i$. En caso contrario basta usar $g_i\ge D_i-2t_i$ y $2s_i<D_i$. En ambos casos

$$
  D_i(2s_i-g_i)\le4M.
$$

Para $k\ge2$ el verificador comprueba $4k\le\min_iD_i$ y $4(L+2k(k-1))\le2kn-k^2-n$. Dividiendo por cada $D_i$ y sumando obtenemos $2\sum_i s_i\le M+\sum_i g_i$. Si $E_0'$ cuenta las aristas de $S_0$ entre retirados y $W$ es el sobrecoste entre retirados definido en §5, el mismo conteo da

$$
 b(J)\le r+\sum_i s_i+W,\quad E_0'+2W\le 2k(k-1),\quad
 M+\sum_i g_i\le n/4+2r-kn/2+k^2/4+L+E_0'.
$$

Al sumar, $2\sum_i s_i+2W\le2r$. Con $k=0$ basta una arista interna por triángulo. Con $k=1$, si el grafo libre ampliado es bipartito, su corte sirve. En caso contrario el argumento del ciclo impar mínimo de §5 da $r\ge(n-5)/8$. Se verifica $64(\lfloor m^2/4\rfloor-E_k)\le(n-5)^2$, luego $s_1\le\sqrt M\le r$.

La primera ejecución de [poda112.py](poda112.py) comprueba 1 216 estados en los 16 órdenes, con $k\le8$, y descarta agotar cualquiera de los dos procesos de poda.

### Extensión parcial a 96

Es suficiente que cada $D_i>0$ y $\sum_i4/D_i\le1$. Esto se ve directamente al sumar las desigualdades individuales divididas por $D_i$. Con esa condición y $\lfloor 13n^2/2500\rfloor$ en lugar de $\lfloor n^2/200\rfloor$, la segunda ejecución comprueba 2 377 estados de los 32 órdenes de 96 a 127, también con $k\le8$. El argumento bajo es directo, sin añadir aislados, y vale en esos órdenes para $x\le0.0052$. El intervalo restante de 96 a 111 sigue abierto en esta investigación.

## 3. Certificados de densidad media y alta

Aplicamos [§§2–4 de la prueba de 128](DESCENSO128.md) con $N=112$, $\mu=23/50$ y la nueva ventana para $\epsilon$. En particular, en cada banda $[l,h]$ ponemos

$$
 P=3-6/(\mu N),\quad R=4/5-0.86/(\mu N),\quad a=2/(P-R),\quad c=1-aR,
$$
$$
 H_0=a\left(\frac{1/4-h-1/(4N)}{4\mu}+\frac{\mu}{4}-\frac14+2h+\frac1{4N}\right)+ch,
 \qquad \sigma=2a+c .
$$

Siguen siendo válidos $a,c\ge0$, $a(2-3/(\mu N))+c\ge2$ y $\sigma<5$. En el orden inverso $3,6,12,32$ tomamos $s=(\sigma,5,11,31)$. En cada banda se usa el número de etapas especificado por su certificado, en orden cronológico inverso al de verificación. Para el paso $j$ con densidad acumulada $t$ y densidad anterior $y$ usamos

$$
 0\le y\le t\le U_j,\quad T\le(H_j-s_jt)/N,\quad
 H_{j+1}=H_j+(s_{j+1}-s_j)U_j
$$

cuando existe una etapa siguiente. La cota inicial de [Hicks, §10](https://hexagonmath.org/pdf/2612.03200v1#page=49) se toma como el mínimo de $h$, $(h+1/(4N)+1/(4N^2))/2$ y

$$
 \frac{0.89^2/4-0.78(1/4-h-1/(4N))+1.6h/N}{1.78}.
$$

Para el grafo sin los cierres, la ganancia normalizada de cualquier corte sigue acotada por $d-4x+t-2/127^2$ al usar $\operatorname{MaxCut}(J)\le e-2r-1$. Los términos locales son los de [DESCENSO, §§4–6](DESCENSO.md). Se utilizan los cuatro sitios con reemplazo y los precios originales. Los ensayos con cinco sitios y con ajustes de colisiones quedan fuera del certificado.

Cada etapa da una función de mínimo local $g_*$ y cota superior de la esperanza $R_*$. Ambos verificadores exigen $g_*>R_*+y-Y$ en los coeficientes de la forma polar sobre el producto de los dos intervalos con el triángulo de $(y,t)$. Por tanto $y<Y$. Tomamos $U_{j+1}=Y$ hasta llegar a $Y=0$, que contradice $y\ge0$.

| Archivo | Intervalo de $x$ | Bandas | Etapas |
|---|---|---:|---:|
| [a](base112a.json) | $[0.0755,0.083334]$ | 19 | 58 |
| [b](base112b.json) | $[0.071,0.0755]$ | 14 | 42 |
| [c](base112c.json) | $[0.067,0.071]$ | 9 | 27 |
| [d](base112d.json) | $[0.005,0.067]$ | 29 | 88 |

En las 71 bandas se compararon los 215 márgenes uno por uno. El mínimo fue

$$
 \frac{465628020332113382959644342527}{760236293072760000000000000000000000}>0.
$$

Las bandas cubren hasta más de $1/12$. Esto termina la prueba.

## 4. Reproducción y alcance

Desde esta carpeta, con Python 3.9 o posterior, sin optimizador para la comprobación exacta,

~~~console
python -O verificar160.py
python -O poda128.py
python -O verificar128.py
python -O poda112.py
python -O verificar112.py
python -O rechazos112.py
~~~

Se reprodujeron también los 54 márgenes de 160 y los 143 de 128. [verificar112.py](verificar112.py) importa las comprobaciones locales de [verificar200.py](verificar200.py) y [replay200.py](replay200.py). Un cálculo utiliza las órbitas y la recurrencia de $H_j$. El otro usa palabras etiquetadas, diferencias de aperturas y evaluación en puntos medios. Ambos rechazaron ocho alteraciones independientes de los certificados en copias temporales.

La búsqueda se hizo con NumPy, SciPy y HiGHS. bandas96.py y semilla96.py produjeron las partes a y d con el argumento 112. franja112.py y motor112.py reutilizaron bases del símplex al añadir columnas en las partes b y c. Los multiplicadores pueden variar al repetir la búsqueda.

[Audit112.lean](Audit112.lean) comprueba tres lemas escalares de la poda con Lean 4.35.0. Las consultas de axiomas dieron únicamente propext, Classical.choice y Quot.sound. El resultado global se apoya en una prueba escrita y verificaciones racionales. La revisión por terceros y la formalización completa siguen pendientes.
