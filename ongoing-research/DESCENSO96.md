# Bipartización universal a partir de 96

**Teorema.** Para todo grafo simple $J$ de orden $n\ge96$, con $r=\nu_3(J)$, $m=e(J)-r$ y $b(J)=e(J)-\operatorname{MaxCut}(J)$,

$$
 2m>\binom n2\quad\Longrightarrow\quad b(J)\le2r.
$$

El resultado principal se refiere a grafos generales. La consecuencia split para cliques de al menos 96 se obtiene por el levantamiento del [preprint](https://doi.org/10.5281/zenodo.25457087).

## Reducción

Por el [resultado desde 97](DESCENSO97.md) solo resta el orden 96. Conservamos las aperturas 12, 6 y 3 de [Hicks, §§6–9](https://hexagonmath.org/pdf/2612.03200v1#page=35) en la especialización de [DESCENSO128, §2](DESCENSO128.md). Retenemos los enteros $t,v,u$ que cuentan aperturas acumuladas. De [RIGIDEZ96, §1](RIGIDEZ96.md) usamos únicamente la reducción a [34 pares y 63 historias](rigidez96.json) para un supuesto contraejemplo, todas con $m=2281$ y $b=2r+1$. Las afirmaciones posteriores sobre reservas y bloques de esa nota son independientes del cierre.

La última tanda depende solo de $r,m,v,u$. Olvidamos $t$ y tomamos, para cada par de parámetros, el producto de los intervalos enteros respectivos de $v$ y $u$. Esta ampliación deja 45 puntos. Para todos ellos empleamos el mismo vector de precios. A diferencia de la recurrencia inicial, podemos evaluar directamente con los valores de entrada y salida de la misma historia.

## Una sola desigualdad

Escribimos $N=n^2$, $\mu=43/100$, $R=0.85395-0.932/(n\mu)$, $a=2/(3-6/(n\mu)-R)$, $c=1-aR$. Por [DESCENSO97, §2](DESCENSO97.md), antes de la apertura de umbral tres, los lados que quedan después de retirar los cierres tienen a lo sumo

$$
 W=\left\lfloor a\left(\frac{m-r-1}{4\mu}+\frac{\mu N}4-m+2r-2u\right)+c(r-u)\right\rfloor
$$

incidencias de testigo. El coeficiente de este recuento es positivo. Utilizamos [cierre96.json](cierre96.json) con las condiciones locales de [DESCENSO97, §3](DESCENSO97.md), acoplamiento de divisor 73 y corrección diagonal de divisor 99. Sea $g$ el mínimo de las medias sobre los 56 tipos. En las unidades del certificado,
$g=-5610997393411/722700000000$.
Con $P=2(m+r-u)$, $M=2(m-2r+2v)$, $\pi=(N-P,P-M,M)$, $\pi'=\pi-(N/99,0,0)$ y $B=m-3r+u-2$, el valor

$$
\begin{aligned}
 D={}&\alpha_0N^2+(\alpha_1 P+\alpha_2 M)N+\alpha_3 P^2+
 \alpha_4 PM+\alpha_5 M^2+\alpha_6 n W\\
 &+B\,[w\cdot\pi'+2z_0(r-u)+2z_1(u-v)]
 +2(u-v)\lambda\cdot\pi
\end{aligned}
$$

debe ser al menos $g N^2$ por las cotas de esperanza de [DESCENSO, §§4–5](DESCENSO.md). Aquí $w,z$ son las sumas de multiplicadores de corte de dos y tres raíces y $\lambda$ son los tres precios adicionales de los caminos. La fórmula emplea los enteros de precios y multiplicadores, con el factor común $10^{10}$ sin dividir. El sumando auxiliar $10^{10}Nv$ de [DESCENSO99, §3](DESCENSO99.md) se cancela al comparar en el punto fijo.

En cambio, los 45 puntos satisfacen

$$
 \frac{gN^2-D}{10^{10}N}\ \ge\
 \frac{11619068999117752070323}{14454000000000000000000}>0.
$$

El mínimo se alcanza con $(r,m,v,u)=(650,2281,94,290)$. La contradicción excluye todo el orden 96. Además, para órdenes inferiores basta $m\ge2281$ por adición de aislados hasta 96.

## Reproducción

Tras las comprobaciones de [DESCENSO97](DESCENSO97.md), ejecutar desde este directorio con Python estándar

~~~console
python -O rigidez96.py
python -O auditar_rigidez96.py
python -O cierre96.py
~~~

El último programa comprueba los precios mediante las dos implementaciones de la etapa y compara las dos evaluaciones racionales punto a punto. El optimizador lineal se empleó para buscar el certificado. No interviene en su verificación. Esta es una demostración escrita con auditoría computacional interna del nuevo paso. La verificación de los resultados previos se reproduce con las instrucciones de cada nota. No se afirma formalización completa en Lean.
