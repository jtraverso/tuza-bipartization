# Bipartización de grafos generales desde 99

**Teorema.** En todo grafo simple $J$ de orden $n\ge99$, con $r=\nu_3(J)$, $m=e(J)-r$ y $b=e(J)-\operatorname{MaxCut}(J)$, se cumple
$$
 2m>\binom n2\quad\Longrightarrow\quad b\le2r .
$$

Este descenso depende del [resultado desde 100](DESCENSO100.md), de [la nueva estimación de movimiento](MOVIMIENTO.md) y de los mismos lemas externos de [Hicks v1](https://hexagonmath.org/pdf/2612.03200v1#page=47) detallados en [DESCENSO128](DESCENSO128.md). Se mantiene el levantamiento a grafos split como corolario. Es una demostración escrita con comprobación racional interna, sin formalización Lean del conjunto.

## 1. Dominio exacto

Consideramos en paralelo los posibles contraejemplos de orden al menos 96. Al añadir aislados hasta el último orden que conserve la hipótesis, $m,r,b$ no cambian. Por el teorema anterior ese orden es a lo sumo 99. La [reducción de 110, §3](DESCENSO110.md) excluye los extremos $r/n^2\le0.056$ y $r/n^2\ge0.080$. [El control de 100, §5](DESCENSO100.md) cubre la mitad $4m\ge n^2$. Con $q=\binom n2$ y $N=n^2$, basta por tanto estudiar
$$
 0.056N<r<0.080N,\quad \lfloor q/2\rfloor<m<N/4,\qquad
 (q-\lfloor N/4\rfloor)(m+r)\ge (2r+1)q.
$$
La última desigualdad procede del corte equilibrado uniforme. Para establecer 99 solo necesitamos que se agote la fila de 99. En esta parte no elegimos un contraejemplo mínimo.

## 2. Recurrencia en unidades enteras

Hacemos las aperturas 12, 6 y 3 y retrocedemos sobre esa misma historia. $Y,T$ son los **números** acumulados de aperturas antes y después de la etapa. En la evaluación terminal ponemos $Y=T$. Usamos $0\le Y\le T\le U$. Inicialmente
$$
 U=\min\{r,\lfloor(N-1-4(m-r))/8\rfloor\}.
$$
En efecto, la [segunda cota inicial de DESCENSO, §2](DESCENSO.md) da $\operatorname{MaxCut}(J)\ge2(m-r)+2T-N/4-1/4$. Al combinar con $\operatorname{MaxCut}(J)\le m-r-1$ obtenemos incluso $8T\le N-3-4(m-r)$.

Tras la evaluación terminal de [104, §§2–3](DESCENSO104.md) empezamos con los valores $a,c,\mu$ de [MOVIMIENTO](MOVIMIENTO.md). Para la suma $W$ de testigos de aristas, sin normalizar, en el primer paso inverso se tiene $W\le H-\sigma T$ con
$$
 H=a\left(\frac{m-r-1}{4\mu}+\frac{\mu N}{4}-m+2r\right)+cr,\qquad \sigma=2a+c.
$$
Las pendientes siguientes son 5 y 11. Al retroceder, cada apertura adicional aporta a lo sumo la pendiente siguiente en el grafo libre anterior por [DESCENSO128, §3.3](DESCENSO128.md). Si la pendiente cambia de $\sigma$ a $s$, el nuevo recuento es a lo sumo $H-\sigma T+s(T-Y)\le H+(s-\sigma)U-sY$. Antes de sustituir $U$ usamos entonces
$$
 H\leftarrow\lfloor H+(s-\sigma)U\rfloor .
$$
El piso es válido porque el nuevo recuento y $sY$ son enteros.

## 3. Evaluación del certificado

Se reutilizan los precios de las 75 bandas de 100 y las plantillas terminales de [testigos96.json](testigos96.json). Los coeficientes están en unidades de $10^{-10}$. Sea $g$ el mínimo local en esas mismas unidades sobre los 56 tipos de cuatro sitios de [DESCENSO, §§4–5](DESCENSO.md). Las correcciones de los signos y de la diagonal se mantienen con divisor 103 por [DESCENSO100, §§2–3](DESCENSO100.md), pues $n\le99$. La etapa terminal conserva sus propios precios de testigo triple y usa $n$ en su comprobación.

Escribimos
$$
 P=2(m+r-T),\quad M=2(m-2r+2Y),\quad B=m-3r+T-2,\quad
 \pi=(N-P,P-M,M).
$$
Aquí $B=2(m-r-1)-(m+r-T)$ limita la ventaja de cualquier corte. Sea $\pi'=\pi-(N/103,0,0)$, excepto en la etapa terminal donde $\pi'=\pi$. Llamamos $\alpha_0,\dots,\alpha_6$ a los coeficientes de los seis momentos y los testigos, $w$ a las tres sumas de multiplicadores de corte con dos raíces, $v_0,v_1$ a las de los cortes auxiliares de triángulos y caminos, y $\lambda$ a los tres precios adicionales de caminos. En el paso terminal $\alpha_6=0$ y no hay caminos. Multiplicando la cota superior de la esperanza por $N^2$ y añadiendo el término que queremos acotar queda
$$
\begin{aligned}
 F(Y,T)={}&\alpha_0 N^2+(\alpha_1P+\alpha_2M)N+\alpha_3P^2+\alpha_4PM+\alpha_5M^2\\
 &+\alpha_6 n(H-\sigma T)+B[w\cdot\pi'+2v_0(r-T)+2v_1(T-Y)]\\
 &+2(T-Y)(\lambda\cdot\pi)+10^{10}NY.
\end{aligned}
$$
En particular $10^{10}NY\le F(Y,T)-gN^2$. Usamos el máximo $\overline F$ de
$$
 2F((V+V')/2)-(F(V)+F(V'))/2
$$
sobre pares de vértices del dominio, incluidas las diagonales. Es una cota superior por la identidad de polarización para cuadráticas en [104, §3](DESCENSO104.md). El tope para el paso anterior es
$$
 U_{\rm nuevo}=\min\{U,\lfloor(\overline F-gN^2)/(10^{10}N)\rfloor\}.
$$
Una cifra negativa descarta la historia. El cero no basta, porque antes de la apertura 12 se tiene exactamente $Y=0$.

## 4. Reproducción y alcance

Tras los controles de [100, §6](DESCENSO100.md), ejecute desde esta carpeta

~~~console
python -O discreto.py 99 audit
python -O discreto.py 98 audit
python -O discreto.py 97 audit
python -O discreto.py 96 audit
python -O polar96.py 99 98 97 96
~~~

[discreto.py](discreto.py) regenera las listas, coteja los dos mínimos locales en modo audit y usa puntos medios. [polar96.py](polar96.py) usa la segunda evaluación de los precios y la forma bilineal directamente, repite la enumeración y compara cada lista completa. Los dos cálculos comparten los datos y los módulos de evaluación local.

| Orden final | Pares examinados | Pendientes en 100 | Pendientes aquí | Por $m$ creciente desde $\lfloor q/2\rfloor+1$ |
|---:|---:|---:|---:|---|
| [96](open96.json) | 5 083 | 1 915 | 462 | 156, 124, 99, 76, 7 |
| [97](open97.json) | 5 424 | 1 954 | 245 | 117, 92, 36 |
| [98](open98.json) | 5 544 | 2 073 | 124 | 93, 31 |
| [99](open99.json) | 5 900 | 2 123 | 0 | ninguno |
| Total | 21 951 | 8 065 | 831 | |

Los registros son $[r,m,[U_{\rm terminal},U_3,U_6,U_{12}]]$. Se comprobó que los 831 registros están en la franja antes pendiente de [reuso99.json](reuso99.json). Son condiciones necesarias, sin afirmación de realizabilidad. La fila vacía de 99 completa la demostración. [La prueba de orden 15](EXTREMO15.md) y [la inducción por bloques](BLOQUES.md) son argumentos independientes.
