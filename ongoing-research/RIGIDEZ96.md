# Compatibilidad de las cuatro etapas en el orden 96

Se conserva aquí el argumento utilizado en [el cierre en 96](DESCENSO96.md). Partimos de [la cota de 97](DESCENSO97.md) y suponemos un contraejemplo de orden 96.

## 1. Conservar la misma historia en las cuatro evaluaciones

Fijemos un máximo. Escribimos $F_0$ para el grafo libre inicial. En cada tanda de umbral $q$ se reservan los lados con al menos $q$ testigos y se incorporan los dos brazos al libre, como en [DESCENSO128, §2](DESCENSO128.md). Sean $t,v,u$ los números acumulados abiertos tras 12, 6 y 3. Escribimos $F$ para el libre justo antes de 3. Las etapas de precio usan los siguientes enteros.

| Etapa | Antes $Y$ | Después $T$ | Cota del recuento de testigos |
|---|---:|---:|---:|
| Terminal | $u$ | $u$ | Coeficiente cero |
| 3 | $v$ | $u$ | $w$ |
| 6 | $t$ | $v$ | $w+5(u-v)$ |
| 12 | $0$ | $t$ | $w+5(u-v)+11(v-t)$ |

Aquí $w$ cuenta incidencias de testigo y lado en los libros finales intactos, medidas en $F$. El recuento de cada etapa se hace en su propio libre anterior, sobre las aristas que quedan tras quitar los cierres ya reservados. Los brazos recién abiertos tienen cero testigos allí. Las cohortes que sobrevivieron a 12 o 6 tenían a lo sumo 11 o 5 incidencias, respectivamente. Los libres crecen por inclusión. Esta es la cuenta de [DESCENSO128, §3.3](DESCENSO128.md).

Usamos la fórmula $F(Y,T)$ de [DESCENSO99, §3](DESCENSO99.md), con los cambios de [DESCENSO97, §3](DESCENSO97.md). Denotemos por $D_q(L)$ su valor **menos** $10^{10}n^2Y+gn^4$ tras sustituir el recuento por $L$. Hay una función por certificado. Es necesario $D_q(L)\ge0$. En particular el término añadido para calcular un tope de $Y$ se cancela al verificar una historia fija. El programa que usa price multiplica ambos lados por 99. Para $q>0$ la pendiente en $L$ es $n\alpha_6>0$ en las siete tablas.

Sean $U,V,Z,0$ los cuatro topes de [frontera96](frontera96.json). Se recorren $0\le t\le Z$, $t\le v\le V$, $v\le u\le U$ con $w$ sustituido por $\lfloor H-\sigma u\rfloor$ de la prueba anterior. Para explicar la poda, sea $l(t)$ el menor entero no negativo que cumple los siete tests de 12 como recuento total. El exceso disponible es

$$
 d=\lfloor H-\sigma u\rfloor+5u+6v-11t-l(t).
$$

La expresión es creciente en $v,u$ pues $\sigma<5$. Si su valor en $U,V$ es $d_0\ge0$, entonces $6(V-v)\le d_0$ y $(5-\sigma)(U-u)<d_0+1$. Esto justifica la poda del primer programa. El segundo recorre todos los $v$ y baja desde $U$ hasta que falla la condición. El resultado común es [34 pares y 63 historias](rigidez96.json). El primer filtro de 75 pares queda así refinado y se excluye $m=2282$.

El déficit total inicial respecto de los máximos de las cohortes está acotado por $d$. Por integridad, al menos $v-t-d$ triángulos de la segunda cohorte tenían ya once testigos en $F_0$, y al menos $u-v-d$ de la tercera tenían cinco. Los mínimos verificados son 64 y 179, con $t\ge15$. Para once o cinco testigos el lado es único por el intercambio de dos lados.
