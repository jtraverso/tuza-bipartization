# De 831 a 452 ternas para el objetivo 96

Partimos de [DESCENSO99](DESCENSO99.md) y de las listas que dejaron las cuatro comprobaciones exactas por par $(r,m)$. En esta nota $n$ es siempre el último orden admisible después de agregar aislados, $r=\nu_3(J)$ y $m=e(J)-r$. El objetivo a 96 sigue abierto.

## Reutilizar precios de distintas bandas

Una vez fijados los enteros $n,r,m$ ya no es necesario que los nuevos multiplicadores funcionen en una banda completa. Las restricciones sobre precios, signos y cuadrados son locales. Unos multiplicadores encontrados para otra banda se pueden usar si se verifican de nuevo las restricciones y se recalcula la cota superior en el dominio actual. Tampoco es preciso usar los multiplicadores de una sola banda en las tres etapas. Las aperturas siguen siendo 12, 6 y 3, sobre una misma historia.

Añadimos 39 certificados de una etapa obtenidos mediante programación lineal, con 12, 20 y 7 combinaciones en las tres etapas inversas. En ellos sustituimos el divisor 103 por 99, tanto en los signos como en la corrección de la diagonal de [DESCENSO100, §§2–3](DESCENSO100.md). En efecto, $n\le98$, la probabilidad de emparejar dos vértices distintos es al menos $1/99$ y el peso $1-(n/99)1_{u=v}$ es no negativo. El numerador para signos en milésimas es $98ij-10^6+1000|i+j|$ con denominador $99\cdot10^6$. En la cota de la esperanza se descuenta $N/99$ en la primera coordenada de $\pi'$ en lugar de $N/103$. Cada certificado conserva su divisor en todas sus expresiones.

La programación lineal se usa solo para elegir coeficientes. [ajustes.py](ajustes.py) comprueba los precios por dos enumeraciones, calcula los mínimos locales de dos maneras y aplica la recurrencia entera de [DESCENSO99, §§2–3](DESCENSO99.md). El primer número de cada certificado es una propuesta de tope del optimizador y se ignora. Al volver sobre una misma historia se puede reutilizar también un tope ya demostrado, aun cuando se haya reducido otro de sus topes. Para el presupuesto de testigos se usa siempre el tope de entrada a la etapa, antes de actualizarlo.

En [seleccion.json](seleccion.json) un registro $[n,r,m,h]$ fija la sucesión de elecciones hasta que el tope sea estrictamente negativo. En la posición $i$ de $h$, contando desde cero,

* $-1$ conserva el tope de salida previamente probado en la misma etapa.
* $k\le-2$ usa la etapa $i$ de la fila $-2-k$ de la lista de [discreto.py](discreto.py) con el divisor 103.
* $k\ge0$ usa el certificado de clave $k$ de [ajuste0](ajuste0.json), [ajuste1](ajuste1.json) o [ajuste2](ajuste2.json), según $i$, con divisor 99.

El programa quita una sola vez cada terna identificada y exige que el complemento coincida exactamente con las listas enlazadas en la tabla. Después de generar los archivos de [DESCENSO99](DESCENSO99.md), ejecute

~~~console
python -O ajustes.py
~~~

## Resultado

| $n$ | Antes | Descartes nuevos | Pendientes | Distribución por $m$ |
|---:|---:|---:|---:|---|
| [96](resto96.json) | 462 | 190 | 272 | 2281 → 108, 2282 → 75, 2283 → 57, 2284 → 32 |
| [97](resto97.json) | 245 | 125 | 120 | 2329 → 65, 2330 → 49, 2331 → 6 |
| [98](resto98.json) | 124 | 64 | 60 | 2377 → 49, 2378 → 11 |
| **Total** | **831** | **379** | **452** | |

Los 452 pares restantes en sus respectivos órdenes forman un subconjunto de las 8 065 ternas pendientes del resultado desde 100. No se afirma su realizabilidad como grafos. La máxima separación respecto de $\lfloor n(n-1)/4\rfloor$ es ahora cuatro. Para bajar el umbral a 98 se deben descartar las 60 ternas de esa fila, o sustituir este método por otra demostración. La inducción por equilibrio se aplica a un orden mínimo y requiere una justificación adicional antes de combinarla con esta tabla.
