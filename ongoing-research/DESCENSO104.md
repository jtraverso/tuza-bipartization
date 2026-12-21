# Bipartización desde 104 mediante el grafo libre final

**Teorema.** Sea $J$ un grafo simple de orden $n\ge104$, con $e$ aristas, $r=\nu_3(J)$ triángulos en un empaquetamiento máximo disjunto en aristas y $b=e-\operatorname{MaxCut}(J)$. Entonces
$$
 2(e-r)>\binom n2\quad\Longrightarrow\quad b\le2r.
$$

Por el lema 4 del [preprint](https://doi.org/10.5281/zenodo.25457087), la desigualdad de Tuza para grafos split con clique de al menos 104 vértices es un corolario. Esta nota se refiere a la implicación para grafos generales. Es una prueba escrita con certificados racionales y usa las partes de la construcción de Hicks v1 especificadas en [DESCENSO128, §§2–3](DESCENSO128.md). La revisión es interna. La formalización global queda pendiente.

## 1. Reducción a seis órdenes

Suponemos [el resultado de 110](DESCENSO110.md). Si hubiera un contraejemplo de orden al menos 104, añadimos aislados mientras se mantenga la desigualdad estricta. Se conservan $e,r,b$. El último orden admisible satisface $104\le n\le109$ y
$$
 \lfloor n(n-1)/4\rfloor+1\le e-r\le\lfloor n(n+1)/4\rfloor.
$$
Sean $x=r/n^2$, $d=e/n^2=1/4+x+\epsilon$. El corte equilibrado uniforme implica $x<1/12$ como en [la reducción anterior](DESCENSO110.md). Su §3 ya cubre $x\le0.056$ y $x\ge0.080$ a partir de 96, en el orden final. Queda todo el intervalo intermedio. Usamos $N=104$ y conservamos los extremos exteriores anteriores
$$
 -1/(4N)+1/(2\cdot111^2)\le\epsilon\le1/(4N).
$$

## 2. Un testigo común a los tres lados

Ejecutamos las aperturas con umbrales 12, 6 y 3, en ese orden. Sea $t n^2$ el número total de triángulos abiertos. Eliminamos de $J$ sus cierres y conservamos sus brazos en el grafo libre $S$ **después** de la apertura 3. Llamemos $K$ al grafo sin los cierres. Todas las aristas de $K$ fuera de $S$ pertenecen a los $(x-t)n^2$ triángulos intactos. Usamos las disponibilidades de tres aristas y de un camino simple de cuatro aristas de [DESCENSO128, §2](DESCENSO128.md), que remite a [Hicks, §§6–8](https://hexagonmath.org/pdf/2612.03200v1#page=35). En particular $S$ es libre de triángulos.

Fijemos un triángulo intacto $abc$. Llamemos testigo triple a un vértice unido en $S$ a los tres vértices. Si hubiera dos distintos $v,w$, las aristas del camino $b,v,a,w,c$ podrían quedar simultáneamente libres, conservando el triángulo intacto. Cambiar $abc$ por $abv,acw$ aumentaría el empaquetamiento. La misma prueba vale si $v$ y $w$ son testigos de dos lados distintos. Por tanto, si dos sitios ven cada uno al menos dos vértices en $S$, sus conjuntos de contactos coinciden. Si ambos ven los tres vértices, los sitios deben coincidir y su color mutuo es cero.

Tomemos ahora dos sitios independientes y uniformes, con reposición. Sean $u,v$ los indicadores de que cada uno es testigo triple, y sea $p$ la probabilidad de que un sitio lo sea. Condicionalmente al triángulo fijo, $p\in\{0,1/n\}$ y $\mathbb E[uv]=p^2$. Por tanto,
$$
 \mathbb E\left[\frac{u+v}{2N}-uv\right]=p(1/N-p)\ge0,\qquad
 \mathbb E\left[\frac1N-\frac{u+v}2\right]=1/N-p\ge0 .
$$
La primera expresión puede ser negativa en la diagonal. Su signo se utiliza solamente después de promediar. Para cada triángulo se puede sumar a la exigencia de precio de [DESCENSO, §4.1](DESCENSO.md) la cantidad
$$
 C\left(\frac{u+v}{2N}-uv\right)+D\left(\frac1N-\frac{u+v}2\right),\qquad C,D\ge0 .
$$
Si los precios dominan la expresión reforzada punto a punto, su esperanza sigue dominando la cota anterior. Los dos coeficientes, en unidades de $10^{-10}$, aparecen en las posiciones 8 y 9 del vector de coeficientes contando desde uno. El coeficiente de testigos de lados en posición 7 y las dos posiciones finales son cero. El argumento permite muchos testigos de **un mismo lado** en $S$. No traslada al grafo final el límite de dos testigos que se tiene antes de abrir con umbral 3.

## 3. Cómo se usa la cota terminal

Los colores 0, 1, 2 indican respectivamente ausencia en $K$, arista de $K$ fuera de $S$ y arista libre. Las probabilidades de arista y de arista libre para un par ordenado y la cota de ganancia del corte son
$$
 P=2(d-t),\quad M=2(d-3x+2t),\quad B=d-4x+t-2/111^2.
$$
La última se sigue de $\operatorname{MaxCut}(K)\le e-2r-1$. Las identidades de [DESCENSO, §§4–5](DESCENSO.md) se aplican con $y=t$, sin caminos y sin término de testigos. En particular la contribución de los cortes auxiliares de triángulos tiene factor $2(x-t)B$. El 2 cuenta las orientaciones de cada arista. Sea $g$ el mínimo sobre los 56 tipos y $R$ la cota superior de la esperanza de la combinación, de modo que $g\le R$.

Partimos del tope $U$ de [DESCENSO110, §2](DESCENSO110.md). Para $l\le x\le h$ se comprueba que
$$
 g-\overline{R+t}+Y>0,
$$
donde la barra acota el polinomio cuadrático en la caja de $x,\epsilon,0\le t\le U$. En efecto, si $z=\sum_i p_i z_i$ es una combinación convexa de esquinas, el valor de un polinomio cuadrático $f$ en $z$ es la media con pesos $p_i p_j$ de
$2f((z_i+z_j)/2)-(f(z_i)+f(z_j))/2$.
Basta tomar el máximo sobre pares de esquinas, incluidas las diagonales. Concluimos $t<Y$. Esta prueba precede a los tres cálculos en sentido inverso y no depende de sus conclusiones.

Para iniciar esos tres cálculos sustituimos $U$ por $\min(U,Y)$, también en la primera actualización del presupuesto de testigos. Se conserva íntegramente la [recurrencia de 110](DESCENSO110.md), con $\mu=23/50$ y pendientes $2a+c,5,11$. La última etapa fuerza una cantidad no negativa estrictamente menor que cero. En cada banda se usa la misma historia de aperturas en los cuatro cálculos.

| Intervalo de $x$ | Bandas | Márgenes positivos |
|---|---:|---:|
| 0.056 a 0.064 | 9 | 36 |
| 0.064 a 0.070 | 27 | 108 |
| 0.070 a 0.080 | 22 | 88 |
| Total | 58 | 232 |

Los dos verificadores coincidieron en los 232 márgenes. El menor es
$$
 \frac{5177379291681917619007}{1083820499347248000000000000000}>0.
$$
La unión es continua e incluye los extremos. Esto termina la demostración.

## 4. Resultado adicional para 96

Si un contraejemplo tiene orden inicial al menos 96, el último orden admisible está entre 96 y 103 por el teorema. Supongamos ahora $\epsilon\ge0$, es decir, $4(e-r)\ge n^2$. Usamos $N=96$ en todo el argumento. Para la prueba terminal mantenemos los límites amplios de la sección 1, con 111 en el término finito. En las tres etapas inversas restringimos $\epsilon$ a $[0,1/(4N)]$, sustituimos $111$ por $103$ en la ganancia y evaluamos el presupuesto de (54) en $d=1/4+h$ y $x=h$. Es válido porque su coeficiente de $\epsilon$ es negativo y el de $x$ positivo. Los topes iniciales sobre aperturas siguen siendo los anteriores para $N=96$.

Se usaron las mismas tres combinaciones de precios que en 104 en cada una de las 53 bandas hasta $x=0.0775$, recalculando los topes y seleccionando otra prueba terminal cuando hizo falta. Para las cinco bandas restantes se calcularon precios nuevos. Ambos cálculos exactos dieron 232 márgenes positivos, con mínimo
$$
 \frac{27980475254769839069}{19065533359375000000000000000}.
$$

Por tanto, para llegar a 96 basta excluir los contraejemplos cuyo **último orden admisible** cumpla
$$
 96\le n\le103,\qquad
 0.056<r/n^2<0.080,\qquad
 n(n-1)<4(e-r)<n^2 .
$$
La restricción sobre $e-r$ corresponde al orden aumentado. No se afirma que $\epsilon\ge0$ se conserve al añadir aislados. El filtro necesario del corte equilibrado deja 48 067 ternas enteras $(n,r,e-r)$ en la parte que acabamos de excluir y 46 666 en la parte todavía abierta. Son ternas de parámetros, no clases de isomorfismo. El filtro puede incluir ternas irrealizables. Los órdenes de 80 a 95 conservan la cobertura de [DESCENSO110, §3](DESCENSO110.md).

## 5. Auditoría y reproducción

Ejecute las comprobaciones de [DESCENSO110, §5](DESCENSO110.md) y después, en esta misma carpeta, con Python 3.9 o posterior y permiso de escritura para la tabla temporal,

~~~console
python -O auditoria104.py
python -O verificar104.py
~~~

* [verificar104.py](verificar104.py) usa las cinco tablas de 104 y, para 96, [reuso96.json](reuso96.json) y [tail96.json](tail96.json). Cada registro contiene extremos en millonésimas, índice desde cero en [terminal104.json](terminal104.json), tope terminal en millonésimas y etapas. En la tabla de reutilización las etapas se indican solo por sus nuevos topes. En cada plantilla terminal el primer campo es el tope del ensayo de origen y no interviene en la prueba. Se verifica el tope de la banda actual.
* [terminal.py](terminal.py) evalúa la exigencia de precios por permutaciones y por palabras etiquetadas. [bandas104.py](bandas104.py) comprueba la continuidad, el presupuesto telescópico y la igualdad de los márgenes por polarización y por puntos medios. La búsqueda usó programación lineal con HiGHS. Los verificadores usan solo la biblioteca estándar.
* [auditoria104.py](auditoria104.py) controla los extremos enteros, las pendientes y 128 identidades de conteo de pares de sitios. Cada implementación rechazó seis alteraciones deliberadas. Se reprodujeron la poda para 80–111 y los 397 márgenes de 110. El filtro equilibrado conserva 2 028 pares de parámetros para 110–111 y 5 653 para 104–109, de los cuales 1 632 están en la franja intermedia de 104–109.
* [AuditTerminal.lean](AuditTerminal.lean) comprueba en Lean 4.35.0 la desigualdad escalar del testigo, la identidad para los tres valores del número de sitios positivos y el paso de separación, con propext, Classical.choice y Quot.sound. La construcción de aperturas, las esperanzas y la exhaustividad de los verificadores siguen fuera de esos tres lemas.
