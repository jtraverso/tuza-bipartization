# Umbral universal 110 y auditoría del argumento de 112

**Teorema.** Sea $J$ un grafo simple de orden $n\ge110$ con $e$ aristas. Escribamos $r=\nu_3(J)$ y $b(J)=e-\operatorname{MaxCut}(J)$. Entonces

$$
  2(e-r)>\binom n2\ \Longrightarrow\ b(J)\le2r .
$$

El enunciado se refiere a grafos generales. Por el lema 4 del [preprint](https://doi.org/10.5281/zenodo.25457087) se obtiene como corolario Tuza en grafos split con clique de orden al menos 110. La demostración escrita usa resultados de [Hicks v1](https://hexagonmath.org/pdf/2612.03200v1), en los términos precisos de [DESCENSO128, §§1–4](DESCENSO128.md), y cálculos racionales. La formalización completa y la revisión por terceros están pendientes.

## 1. El intervalo que falta después de 112

Por [DESCENSO112](DESCENSO112.md) podemos suponer que existe un contraejemplo de orden 110 o 111. Añadimos vértices aislados mientras se conserve la hipótesis estricta. No cambian $e,r,b$. El orden final $n$ sigue entre 110 y 111. Por integridad y maximalidad,

$$
 \binom n2+1\le 2(e-r)\le\binom{n+1}2.
$$

Con $x=r/n^2$, $d=e/n^2=1/4+x+\epsilon$, para todo $80\le N\le n\le111$ esto da

$$
 -1/(4N)+1/(2\cdot111^2)\le\epsilon\le 1/(4N).
$$

El corte equilibrado aleatorio da $4x<(1-1/n)d$, luego $x<1/12$. La [poda por pares](PODA80.md) resuelve $x\le0.0065$. Para los demás valores basta la tabla de la sección siguiente.

## 2. Demostración con los certificados

Tomamos en cada fila el parámetro $N$ indicado. La prueba de [DESCENSO112, §3](DESCENSO112.md) depende de la cota inferior de orden en (54), en el cálculo inicial de aperturas, en el divisor del número de testigos y en los extremos de $\epsilon$. El término finito del corte depende de la cota superior de orden. En efecto, si $t n^2$ cierres están reservados, la ganancia normalizada de cualquier corte del grafo sin esos cierres está acotada por

$$
 2(e-2r-1)/n^2-(d-t)\le d-4x+t-2/111^2.
$$

Usamos $\mu=23/50$, $P=3-6/(\mu N)$, $Q=2-3/(\mu N)$, $R=4/5-0.86/(\mu N)$, $a=2/(P-R)$, $c=1-aR$. Para $N=80,96,110$ se cumple $a,c\ge0$, $aQ+c\ge2$ y $2a+c<5$. Se aplica la primera opción de (54). Para $x\le h$ resulta la cota de testigos $H_0-(2a+c)t_0$, con

$$
 H_0=a\left(\frac{1/4-h-1/(4N)}{4\mu}+\frac\mu4-\frac14+2h+\frac1{4N}\right)+ch .
$$

Se conserva la cota inicial de (57) y (60) dada en la sección citada. En cada banda de $k$ etapas se hacen las primeras $k$ aperturas de la lista inversa $3,6,12,32$, ejecutadas de mayor a menor. Las verificaciones van en el sentido opuesto. Con $s=(2a+c,5,11,31)$, el paso $j$ utiliza $0\le y\le t\le U_j$ y $T\le(H_j-s_jt)/N$. El certificado exige una separación estricta $g_*>R_*+y-Y$. Como $g_*\le R_*$ por las desigualdades locales, resulta $y<Y$. Antes de la siguiente etapa usamos $H_{j+1}=H_j+(s_{j+1}-s_j)U_j$ y $U_{j+1}=Y$. La última etapa exige $Y=0$, imposible.

| Intervalo cerrado de $x$ | $N$ | Bandas | Márgenes |
|---|---:|---:|---:|
| 0.0065–0.008 | 96 | 4 | 12 |
| 0.008–0.050875 | 80 | 17 | 52 |
| 0.050875–0.056 | 96 | 9 | 27 |
| 0.056–0.06675 | 110 | 22 | 66 |
| 0.06675–0.0685 | 110 | 5 | 15 |
| 0.06825–0.07325 | 110 | 32 | 96 |
| 0.07325–0.083334 | 110 | 43 | 129 |

Los dos intervalos que contienen $[0.06825,0.0685]$ se solapan intencionalmente. El extremo superior excede $1/12$. Los 397 márgenes de las 132 bandas son estrictamente positivos. El menor es

$$
 \frac{6368791513926316724814651338899}{10849008025280576250000000000000000000}.
$$

Así se descarta el contraejemplo en los dos órdenes restantes. La búsqueda por programación lineal reutilizó columnas activas de bandas próximas. Los dos cálculos exactos evalúan los multiplicadores guardados desde cero y no dependen del resultado declarado por el optimizador.

## 3. Qué queda para 96 y para 80

Ahora, cualquier contraejemplo inicial de orden al menos 80 puede aumentarse hasta su último orden admisible, necesariamente menor que 110. En este apartado $x$ se calcula en ese orden final. La poda también se puede usar directamente antes del aumento.

* Para $96\le n\le109$ la poda y las tres primeras filas de la tabla cubren $x\le0.056$. Se añaden seis bandas de [alta96.json](alta96.json) con 18 márgenes para $0.080\le x\le0.083334$. Queda el intervalo abierto $(0.056,0.080)$.
* Para $80\le n\le95$ la poda cubre $x\le0.0062$. Las dos bandas de [extra80.json](extra80.json) con ocho márgenes y la segunda fila cubren $[0.00775,0.050875]$. Quedan $(0.0062,0.00775)$ y $(0.050875,1/12)$.

La afirmación parcial se refiere a los posibles contraejemplos tras el aumento. Añadir aislados disminuye $x$, así que una banda alta no se puede transferir sin más al orden de partida. En los ensayos para 96, intensificar la búsqueda y devolver a los cortes el crédito de los cierres actuales siguió dejando una cota positiva para la densidad anterior cerca de $x=0.073$. Es un límite observado de esas ejecuciones. No demuestra que otros certificados sean imposibles.

## 4. Auditoría interna de 112

Se revisaron las hipótesis del aumento por aislados, el sentido de las desigualdades al acortar el intervalo de órdenes y el pago del núcleo con grados de poda variables. La comprobación local de Hicks usa clases unitarias, seis solicitudes en el grafo libre previo a la apertura 3 y la clasificación de (51)–(53) para la primera opción de (54). Las ecuaciones de Hicks siguen siendo insumos externos. Esta auditoría no reproduce todo su artículo.

* [auditoria112.py](auditoria112.py) verifica los extremos de $e-r$ y los 19 010 pares enteros $(n,r)$ que sobreviven al filtro necesario del corte equilibrado. Hay 1 152 en la zona baja y 17 858 en la cubierta por certificados. También comprueba 657 coeficientes de la identidad telescópica, con cada apertura considerada por separado.
* Se volvieron a ejecutar los dos verificadores sobre las 71 bandas de 112. Coincidieron en los 215 márgenes, con el mismo mínimo de [DESCENSO112](DESCENSO112.md). Ambos rechazaron las ocho mutaciones de [rechazos112.py](rechazos112.py). Se reprodujeron la poda y los 143 y 54 márgenes de 128 y 160, respectivamente.
* En Lean 4.35.0 se comprobaron las tres declaraciones de [Audit112.lean](Audit112.lean) y cuatro lemas escalares de [AuditPairs.lean](AuditPairs.lean), con propext, Classical.choice y Quot.sound. Los lemas aritméticos no incluyen el teorema de Turán ni la traducción combinatoria de los certificados.

## 5. Reproducción

Ejecute en esta carpeta, con Python 3.9 o posterior,

~~~console
python -O verificar160.py
python -O poda128.py
python -O verificar128.py
python -O poda112.py
python -O verificar112.py
python -O rechazos112.py
python -O auditoria112.py
python -O poda80.py
python -O verificar110.py
~~~

[verificar110.py](verificar110.py) contiene la correspondencia de los archivos con los intervalos y controla los enlaces. [bandas80.py](bandas80.py) implementa los dos cálculos de los parámetros con las rutinas locales de [verificar200.py](verificar200.py) y [replay200.py](replay200.py). Las dos últimas comprobaciones de verificar110 corresponden a los intervalos adicionales de 80 y 96. Los programas de búsqueda requieren NumPy, SciPy y HiGHS. La reproducción de los certificados necesita únicamente la biblioteca estándar.
