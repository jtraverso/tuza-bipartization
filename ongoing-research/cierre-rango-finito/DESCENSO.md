# Descenso desde el orden 73: qué lo acelera y qué no

Complementa el [informe del rango finito](INFORME.md). Cada orden cerrado tiene
su nota `WINDOW*.md`, cuatro archivos de registros y una comprobación de
alcance `order*-scope.txt`. Las mediciones de esta nota salen de un LP en coma
flotante y orientan la búsqueda. Las pruebas solo usan los registros que
`verify_order.py` recalcula en enteros.

## Qué aceleró la búsqueda

La unidad es la **holgura en aristas**: cuánto supera el corte esperado al
corte máximo permitido, con el peso total de los cortes aleatorios fijado en
uno. Un registro excluye una historia de aperturas \((t,v,u)\) si su holgura es
positiva.

| Cambio | Efecto medido |
|---|---|
| Fijar en uno el peso de los cortes en el LP | Holguras comparables entre etapas y perfiles |
| Elegir una historia central entre las vivas y quitar todas las que excluye el registro nuevo | El perfil (332,1243) del orden 71 baja de 154.368 historias a ninguna con diez registros |
| Descartar las historias ya excluidas antes de evaluar el registro siguiente | De unos 25 s a 1 s por perfil |
| Símplex primal después de agregar columnas | 26 rondas en 52 s, contra 11 en 53 s con el dual |
| Partir de los mejores registros transportados para ese punto | Evita que el primer LP agote su tiempo en las etapas 1, 2 y 3 |

## Ideas descartadas

**Abrir también las piezas con testigo doble o triple.** La cota de testigos
\(W(u)\) sale de un corte por la vecindad de un pivote en un grafo auxiliar con
esas piezas abiertas. El certificado terminal es mucho más fuerte que ese
corte, y aplicarlo al grafo auxiliar podría acotar el número de piezas dobles y
triples. No funciona tal como está. El certificado terminal necesita que cada
triángulo intacto tenga a lo más un testigo triple. En el orden 66, con
\((r,m)=(287,1073)\) y \(u=115\), la holgura es −21 aristas con esa
restricción y −140 sin ella. En el grafo auxiliar la restricción no está
probada: un camino de cuatro aristas puede pasar por cuatro piezas abiertas con
solo dos testigos, y repararlas pide ocho aristas libres. El argumento
disponible evita seis. Para rescatar la idea haría falta un lema que evite esas
ocho aristas, o que cuente los triángulos con dos testigos triples.

**Un umbral terminal de 4 o 5 en vez de 3.** En el orden 66, con
\((t,v,u)=(3,27,115)\), pasar el umbral de 3 a 5 sube la holgura de −12,2 a
−11,9 aristas tras el mismo tiempo de LP. No compensa la rama adicional.

**Ajustar las probabilidades de movimiento.** El coeficiente de las piezas con
un testigo es 0,85395. La versión que completa el cuadrado por orientación
(`palette-transfer/certo_oriented76.py`) llega a 0,85427. La diferencia es
menor que un testigo en estos órdenes.

## Dónde aprieta

La dificultad está en el menor \(m\) de cada ventana, con \(r\approx0{,}065\,n^2\)
y aperturas cercanas a \((t,v,u)=(0{,}01r,\,0{,}11r,\,0{,}43r)\). En ese punto
compiten las cuatro etapas y ninguna tiene mucha holgura. En el orden 66 el
término de testigos cuesta allí unas 31 aristas en la etapa de umbral 3, a razón
de 0,13 aristas por testigo. Bajar \(W(u)\) en ocho
testigos daría cerca de una arista. Ese es el lema que más ayudaría a seguir
bajando.

## Enlazar dos etapas

En la primera búsqueda del orden 68 quedó una sola historia abierta:
\((r,m)=(304,1140)\) y \((t,v,u)=(3,33,129)\). Ninguna etapa la excluía por
separado. La mejor holgura era de −0,26 aristas.

La etapa terminal y la de umbral 3 describen el mismo grafo con dos coloreados
distintos, así que sus conteos de subgrafos de cinco vértices sin colorear
tienen que coincidir. Un precio \(\lambda_H\) por cada uno de los 34 grafos
\(H\), sumado en una etapa y restado en la otra, da una desigualdad válida para
la suma. En esa historia el LP llegó a más de 22 aristas de holgura antes de
detenerlo. La demostración está en
[LINKED-STAGES.md](../linked-stages/LINKED-STAGES.md).

Con este enlace la zona difícil se desplaza a las historias con \(v\) pequeño,
donde ayudan las etapas de umbral 6 y 12.

## Resolver mejor el LP enlazado

El LP avanzaba despacio porque cada columna nueva era el cuadrado de un solo
vector propio. Dos cambios lo aceleraron. El primero es resolver con punto
interior, sin pasar a un vértice, en lugar de símplex. El segundo es agregar
también cuadrados de combinaciones de un vector propio nuevo con otro nuevo o
con uno ya en uso. En la historia \((262,1041;3,22,103)\) del orden 65, con unos
70 segundos de cálculo, la holgura llegó a 5,6 aristas. Con símplex había
llegado a 2,3 en 90 segundos.

Esto solo cambia cómo se buscan los certificados. El verificador exacto no usa
nada del LP.

La historia del orden 68 que motivó el enlace sigue sin excluirse con una sola
etapa. Con este método la etapa de umbral 12 llegó a −0,25 y la de umbral 6 a
−0,54. La enlazada llegó a +20,0.

### Pulir con bloques semidefinidos

Cerca del muro el LP enlazado se detiene antes de converger. Desde el orden 62
la búsqueda agrega un paso. Los cortes que el LP dejó activos pasan a un
programa donde los cuadrados condicionales son bloques semidefinidos
completos. De ahí salen vectores propios enteros, y un LP corto produce el
certificado. Cifras en aristas de holgura, en coma flotante:

| Orden | Historia \((r,m;t,v,u)\) | Etapa | Solo LP | Tras el pulido |
|---:|---|---|---:|---:|
| 63 | (256, 977; 1, 21, 96) | enlazada | −0,73 en 78 s | +0,28 |
| 62 | (240, 946; 1, 19, 92) | enlazada | −0,36 | +0,43 |
| 62 | (240, 946; 1, 18, 92) | umbral 12 | −1,23 | +0,86 |
| 62 | (235, 946; 1, 20, 86) | enlazada | −1,97 | +1,08 |

En el orden 50 no alcanza: en \((158,613;1,5,62)\) la etapa enlazada pasa de
−11,5 a −8,5 y ahí se estabiliza. Ese muro es del método y no del cálculo.

## Hasta dónde puede llegar

Las cifras siguientes son estimaciones del LP en coma flotante en historias
elegidas, no demostraciones.

| Orden | Historia \((r,m;t,v,u)\) | Mejor holgura |
|---:|---|---:|
| 60 | (229, 886; 1, 8, 95) | +1,8 |
| 60 | (229, 886; 1, 6, 91) | +4,9 |
| 57 | (206, 799; 1, 8, 86) | +0,7 |
| 50 | (158, 613; 2, 11, 66) | +2,6 |
| 50 | (158, 613; 1, 5, 62) | −6,4 |

### El obstáculo de \(v\) pequeño en el orden 50

Por la [reducción monótona](../WINDOW86.md), para \(t,v\) fijos las etapas de
umbral 6 y 12 solo tienen que excluir el mayor \(u\) que sobrevive a las
etapas terminal y de umbral 3. En \((r,m)=(158,613)\) con \((t,v)=(1,5)\):

| \(u\) | Etapa de umbral 6 | Etapas 0 y 1 enlazadas |
|---:|---:|---:|
| 40 | +3,0 | |
| 44 | +1,2 | |
| 50 | −1,6 | |
| 56 | | −16,2 (180 s, sigue subiendo unas 0,15 por ronda) |
| 62 | −6,4 | −9,3 |

La etapa de umbral 6 excluye \(u\le47\). Las etapas 0 y 1 tendrían que
excluir \(48\le u\le62\), y les faltan más de diez aristas. En la etapa de
umbral 6 manda la cota agregada de testigos
\(L=W(u)+5(u-v)\). Con \(4\) en lugar de \(5\) por pieza que se abre después,
la holgura en \(u=62\) pasaría de −6,7 a +2,4. Con \(3\), a +13.

### Ideas medidas y descartadas para \(v\) pequeño

**Bajar el tope de testigos por pieza en las plantillas locales.** En la
etapa de umbral 12, usar 5 o 3 en lugar de 11 por pieza mueve la holgura de
−9,9 a −9,4. Lo que pesa es el total \(L\), no el tope por pieza.

**Enlazar los testigos de las etapas 1 y 2.** Es válido que
\(T_2\le T_1+5(u-v)\): los testigos en \(F_t\) de las piezas que sobreviven
son a lo más los que tienen en \(F_v\). En \(u=50\) la holgura queda en −1,56
con y sin el enlace. En las dos etapas el adversario prefiere tantos testigos
como permite \(W(u)\).

**Contar los testigos de las piezas que se abren.** Sea \(\omega\) el total de
testigos en \(F_t\) de las piezas abiertas en la última ronda. La etapa de
umbral 6 paga \(W(u)+\omega\), con \(\omega\le5(u-v)\). Como
\(F_t\subseteq F_v\), en la etapa de umbral 3 esas piezas tienen al menos
\(\max(3(u-v),\omega)\) testigos, y hoy solo se usa \(3(u-v)\). El enlace es
válido, pero no ayuda. En \((158,613;1,5,62)\) el LP enlazado da −12,05 con
3, 4, 5 o 10 testigos por pieza: el precio de ese mínimo es casi cero.

**Enlazar etapas consecutivas recoloreando aristas.** Las etapas 1 y 2 se
diferencian en los \(u-v\) lados reservados y en \(2(v-t)\) brazos. Un
enlace con precios en los 34 grafos sin colorear y en los 14 grafos de
aristas libres, más una tarifa por arista cambiada, deja la holgura en −6,55
frente a −6,39 de la etapa sola. Sin tarifa el LP no es acotado, así que toda
la información está en la tarifa. La tarifa válida no deja ganancia, porque
los lados cambiados no restringen a los otros tres vértices de una muestra.

**Umbral intermedio menor que 6.** Daría la ganancia de la tabla anterior, pero
el umbral 6 es el mínimo que admite la capacidad de pedidos del esquema
12, 6, 3.

### Dónde está la falla dentro de la ventana

En el orden 50 la ventana es \(613\le m\le637\). Para \(r=158\) y
\((t,v)=(1,5)\), con \(u\) en su máximo \(U\), la etapa de umbral 6 sola da:

| \(m\) | \(U\) | Holgura |
|---:|---:|---:|
| 613 | 84 | −15,1 |
| 620 | 81 | −8,0 |
| 630 | 76 | +5,1 |
| 637 | 72 | +16,5 |

La holgura sube unas 1,35 aristas por unidad de \(m\). La falla ocupa la
mitad inferior de la ventana, donde \(2m\) apenas supera \(\binom n2\).

### Cuánto tendría que bajar la cota por pieza

Misma historia de \(m=613\) y \(u=84\), cambiando solo el coeficiente
de \(u-v\) en la cota de testigos de la etapa de umbral 6:

| Coeficiente | \((1,5,84)\) | \((1,14,84)\) |
|---:|---:|---:|
| 5 (actual) | −15,1 | −23,1 |
| 4 | −3,9 | −13,1 |
| 3 | +9,7 | −2,0 |
| 2 | +26,1 | +11,7 |

Cada unidad vale entre 11 y 13 aristas. Para excluir estas historias solo
con esta etapa haría falta un coeficiente cercano a 3. Los umbrales no pueden
darlo: el pedido terminal tiene tres aristas, así que el último umbral es al
menos 3, y el lema de elevación duplica cada pedido, de modo que el umbral
intermedio es al menos 6.

### Condiciones estructurales examinadas

**Agregar un vértice sobre un conjunto independiente.** Si todos los órdenes
mayores que \(n\) están probados, agregar a un contraejemplo un vértice
adyacente a un conjunto independiente \(S\) no crea triángulos y no baja
\(b\). Por lo tanto \(\alpha(J)\le\lfloor n(n+1)/4\rfloor-m\). Es válido,
pero en el fondo de la ventana solo prohíbe conjuntos independientes de
tamaño \(n/2\), y los perfiles difíciles tienen densidad cercana a 0,63.
Agregar un gemelo o un vértice cualquiera tampoco sirve: un vértice de grado
\(d\) puede crear hasta \(\lfloor d/2\rfloor\) triángulos nuevos, mientras que
la ventana siguiente exige subir \(m\) en cerca de \(n/2\).

**Pasar de un orden a otro.** Borrar o agregar un vértice mueve \(m\) en
cerca de \(n/2\) y cae en otro orden no probado. La holgura gana 1,35
aristas por unidad de \(m\), y perder un triángulo empacado cuesta dos. No se
encontró un traspaso que cierre varios órdenes a la vez.

**Elegir el empaquetamiento máximo.** Cambiar una pieza \(xyz\) por
\(wxy\), con \(w\) testigo del lado \(xy\), libera \(xz\) e \(yz\), así
que \(z\) pasa a ser testigo de \(xy\). Los testigos de ese lado son
\((W\setminus\{w\})\cup\{z\}\) y su número no cambia. Elegir el
empaquetamiento no baja esa cuenta.

**Cotas de Edwards para el corte máximo.** La cota general
\(e/2+(\sqrt{8e+1}-1)/8\) y la de grafos conexos, \(e/2+(n-1)/4\),
mejoran la cota de \(r\) del corte balanceado en el fondo de la ventana. En
el orden 63 la bajan de 318 a 316 y 314; en el orden 50, de 198 a 197 y 195.
Solo eliminan los perfiles de \(r\) más alto, que el LP ya cierra.

### Qué se puede tomar de Hicks para los órdenes bajos

[Hicks, versión 1](https://hexagonmath.org/pdf/2612.03200v1) llega hasta
\(n=16\) con doce intervalos de órdenes (§14.1). Se revisaron sus
herramientas:

- **Testigos.** Usa el mismo esquema 12, 6, 3 y el mismo coeficiente 5 por
  pieza que se abre en la última ronda: en (105), \(U_0=J_0+(5-q)V_*-5y\).
  No trae una cota de testigos mejor que la nuestra.
- **Desigualdades propias de grafos split.** La presión (3) y los inventarios
  de pares vacantes (§14.2) le dan \(v-x>g\), una cota inferior de lo que el
  empaquetamiento puede ganar. Salen de los triángulos mixtos y no tienen
  análogo para un grafo cualquiera (ver [HICKS.md](../HICKS.md)). Es lo que
  le permite bajar a 16.
- **Completar un corte parcial con Edwards** (§12.2, (82)–(83)). Gana unas
  \(\sqrt{e/8}\) aristas, unas 9,8 en el orden 50. Nuestro corte ya obtiene
  una ganancia del mismo tamaño con el emparejamiento de \(k\) clases de
  color, \(e/(2(k-1))\approx11\) aristas con \(k=36\). Para combinar las
  dos habría que activar cada vértice con probabilidad \(\alpha\). Eso
  conserva \(ab\), pero la ganancia de Edwards escala como
  \((1-\alpha)^2\) y la pérdida del emparejamiento como \(1-\alpha^2\), que
  es mayor. No conviene.
- **Menos colores.** La desigualdad exacta de Győri y Tuza,
  \(2e-3\nu\le9h^2/16\), no mejora la cota de la paleta: siguen siendo 36
  colores en el orden 50, 41 en el 57 y 45 en el 63. Aunque se bajara a 34,
  la ganancia sería de 0,7 aristas.
- **Corte gaussiano** (§13). Usa vectores que dependen del grado de cada
  vértice y un umbral en un cuantil. Se descartó con la prueba siguiente. En
  la historia \((158,613;1,5,62)\) del orden 50 se tomó el adversario de la
  etapa terminal, resuelta con bloques semidefinidos. Su grafo \(J_u\) tiene
  densidad de aristas 0,579, codegrado medio 0,382 sobre las aristas y
  varianzas de grado y codegrado de 0,014. El corte gaussiano más favorable
  con esas estadísticas toma grado y codegrado iguales a su media, lo que por
  concavidad solo lo favorece. Además se optimizó el umbral y los dos pesos.
  Aun así corta el 52,5 % de las 709 aristas de \(J_u\), unas 372. Un
  contraejemplo admite hasta 454 aristas cortadas, así que harían falta más
  de 454, el 64 %. Faltan unas 82 aristas.
  Las estadísticas de pares de este adversario son las de un grafo casi
  aleatorio. Lo que hay que contradecir es la estructura del empaquetamiento,
  y un corte que solo ve pares no la ve.

### Testigos ligados a la etapa terminal

El grafo que alcanza la cota de testigos no es el que satisface la etapa
terminal. La [cota lineal ligada](../linked-stages/WITNESS-CUT.md) usa las
estadísticas de cuatro vértices de esa etapa. Holgura de la desigualdad enlazada
en aristas, con el programa semidefinido (coma flotante):

| Orden | Historia \((r,m;t,v,u)\) | \(W(u)\) | Cota ligada | Antes | Después |
|---:|---|---:|---:|---:|---:|
| 62 | (245,946;1,20,92) | 196 | 171 | 1,2 | 4,0 |
| 61 | (242,916;1,20,89) | 197 | 171 | 0,4 | 3,6 |
| 61 | (237,916;1,19,88) | 192 | 168 | −0,2 | 2,6 |
| 50 | (158,613;1,5,62) | 131 | 113 | −8,5 | −7,6 |

La ganancia baja con el orden, y la pared del orden 50 sigue en pie.

**Descartado:** exigir que las coloraciones de las etapas terminal y de umbral 3
provengan de una misma coloración de cuatro vértices, usando \(F_v\subset F_u\).
La holgura no cambia: 1,18 en el orden 62 y −8,4 en el 50, lo mismo que con el
enlace por grafos sin color.

### Dónde está la pared

**Cuatro etapas con un solo conteo de testigos.** El método enlazado se detuvo en
el orden 60, en ocho perfiles con \(m=886\). Con más cómputo la holgura se
estabilizó en −0,04 y −0,20 aristas en dos historias, es decir, faltaba un
argumento. Las etapas de umbral 3, 6 y 12 dependen del mismo número de testigos
\(\omega\), y los cortes de testigos ahora pagan el cargo de las tres
([demostración](../linked-stages/FOUR-STAGES.md)). En la historia
\((234,886;1,17,88)\) la holgura pasa de −0,20 a 1,80, y los ocho perfiles
cierran con diez certificados. En la historia del orden 55 de la tabla no cambia
nada (−2,0) y en la del orden 50 sube a −4,8 sin haber convergido.

Todo lo de esta sección es coma flotante, con cortes añadidos hasta estabilizar
la holgura (en aristas). Sirve para decidir qué construir y no prueba ningún caso.

| Orden | Historia \((r,m;t,v,u)\) | Holgura enlazada con los cortes de testigos |
|---:|---|---:|
| 58 | (214,827;1,17,80) | 0,2 |
| 55 | (193,743;1,15,72) | −1,9 |
| 50 | (158,613;1,5,62) | −7,6 |

El déficit del orden 50 está en el borde de densidad. Cambios sobre la misma
historia:

| Cambio | Holgura |
|---|---:|
| \(m=625\) en vez de 613 | 12,9 |
| \(W\) al 70 % | −6,4 |
| \(W\) al 40 % | −3,6 |
| \(t=v=0\) | −10,5 |
| \(t=v=u=0\) | 26,8 |

Cada unidad de \(m\) vale cerca de 1,7 aristas, de modo que el método sólo falla
en unos cinco valores de \(m\) junto al borde. Mejorar únicamente la cota de
testigos no alcanza.

**Crédito de los lados reservados (vivo, ganancia moderada).** Los \(u\) lados
reservados son aristas de \(J\) que faltan en \(J_u\). Cuando cruzan el corte
suman \(2\cdot\mathrm{cruce}\) al excedente, y hoy no se cuentan. Con variables
para el par marcado, condiciones de codegrado y matrices semidefinidas, y
optimizando también los cortes, la etapa terminal pasa de −1,9 a −1,0 en el
orden 55 y de −7,6 a −6,0 en el 50. Rinde uno o dos órdenes. Falta el verificador
exacto y justificar el codegrado mínimo que se usó.

**Descartado:**

- *Menos clases de color.* Usar 18 clases en vez de 30 en el orden 50 mejora la
  holgura en 0,1. El término \((1+ab-|a+b|)/(k-1)\) es nulo si \(a=\pm1\), y los
  cortes óptimos usan casi siempre esos valores.
- *Partición del corte máximo.* Se colorearon los tipos de cuatro vértices con los
  lados de un corte máximo, exigiendo que ningún cambio con dos raíces lo mejore,
  la estabilidad localizada en cada vértice y una arista interna por triángulo
  empacado. El máximo de aristas internas converge a 265,0 en el orden 50 y a
  323,3 en el 55. La cota de dos raíces sin colorear da 264,95 y 323,2: la
  partición no aporta.
- *Bloque terminal en las etapas de umbral 6 y 12.* La holgura no cambia
  (3,54 a 3,53 y 0,99 a 1,01).

### Qué haría falta

Una cota mejor para los testigos en \(F_t\) de las piezas que se abren en la
ronda de umbral 3, cerca de 4 por pieza en vez de 5, junto con una mejora de
diez aristas o más en las etapas terminal y de umbral 3 para \(u\) intermedio.
Con las cuatro etapas el método debería detenerse cerca del orden 57. La sección
siguiente baja esa estimación.

### Precios monótonos y quinto grafo

Dos argumentos nuevos, con su [demostración](../linked-stages/STAGE-CHAIN.md):

- *Precios monótonos.* De una etapa a la siguiente un lado empacado sigue
  empacado, queda libre o desaparece, y nada más cambia. Una función sobre los
  tipos de cinco vértices que sea monótona bajo esos cambios se puede sumar en
  una etapa y restar en la otra.
- *Quinto grafo.* El par \((F_u,J_t)\) conserva los lados reservados que la etapa
  terminal borra, de modo que el corte se evalúa con ellos.

El orden 59 está cerrado con la verificación exacta y usa las dos ideas. Lo que
sigue es coma flotante y no prueba ningún caso.

| Orden | Historia \((r,m;t,v,u)\) | Antes | Ahora |
|---:|---|---:|---:|
| 59 | (220,856;0,16,84) | 0,04 | 1,37 |
| 55 | (193,743;1,15,72) | −2,0 | 0,30 |
| 50 | (158,613;1,5,62) | −4,8 | −3,8 |

La fila del orden 59 usa sólo los precios monótonos. Las de los órdenes 55 y 50
usan las etapas 0, 1 y 4 con cortes de testigos y no habían convergido.

**Esas dos historias no son las peores.** Con todas las etapas y el sexto grafo de
la sección siguiente, la del orden 50 llega a 4,2, y a 5,6 con un corte de testigos.
Pero otras con \(r\) cerca de \(0{,}068\,n^2\) y \(v\) cerca de
\(0{,}07\,r\) quedan muy abajo. Son las que deciden dónde se detiene el método.

### Sexto grafo

El segundo color de \((F_u,J_t)\) mezcla los lados de las piezas intactas con los
\(u-t\) lados reservados. El sexto grafo tiene sólo \(F_u\) y esos lados, y una
identidad lineal lo une a las etapas 0 y 4
([demostración](../linked-stages/STAGE-CHAIN.md#the-sixth-graph)). Holguras tras dos
rondas, sin cortes de testigos, en coma flotante:

| Orden | Historia \((r,m;t,v,u)\) | Cinco grafos | Seis grafos |
|---:|---|---:|---:|
| 55 | (207,743;0,14,72) | −3,71 | −1,85 |
| 50 | (171,613;1,12,60) | −5,10 | −3,58 |

Los cortes de testigos suman cerca de 1,4 aristas en una historia del orden 50, y
cada ronda más suma algo. Con esto el método debería detenerse cerca del orden 55.
En el orden 58 los certificados de esta zona pasan de 0,6–2 a 2–6 aristas. La
estimación cambió después con la elección del empaquetamiento inicial.

Medido y descartado:

- *El grafo \((F_v,J_t)\).* Casi no cambia la holgura del orden 50 (−4,95 frente a
  −4,92 tras tres rondas, sin cortes de testigos).
- *Vecinos comunes de los lados reservados.* Cada lado reservado tiene al menos
  tres. En la solución extrema tienen 19,6 en promedio, así que no aprieta (−4,24
  frente a −4,23).
- *Menos grafos o menos precisión para ahorrar tiempo.* En (231,827;2,18,81) tres
  grafos dan −1,45 donde cinco dan 2,05, y bajar la precisión de \(10^{-6}\) a
  \(10^{-4}\) cuesta 1,6 aristas.

### Leer el certificado de la solución

El certificado entero se lee ahora directamente de la solución semidefinida, sin
un segundo programa lineal. En la historia (231,827;2,18,81) del orden 58
conserva 1,86 de las 2,05 aristas de holgura.

### Elegir el empaquetamiento inicial

Hasta aquí todo partía de un empaquetamiento máximo cualquiera. Se puede elegir el
que minimiza \(\sum_x d(x)^2-3C\), con \(d\) el grado libre y \(C\) el número total de
testigos. Cambiar una pieza \(abc\) por \(abz\), con \(z\) testigo de \(ab\), no puede
bajar esa cantidad, y eso da una desigualdad por cada pieza y testigo
([demostración](../linked-stages/SWAPS.md)).

Holguras con cinco grafos, una ronda y sin cortes de testigos, en coma flotante:

| Orden | Historia \((r,m;t,v,u)\) | Sin elegir | Sólo \(\sum d^2\) | \(\sum d^2-3C\) |
|---:|---|---:|---:|---:|
| 55 | (207,743;0,14,72) | −3,9 | −3,2 | 10 |
| 50 | (171,613;1,12,60) | | −6,4 | −0,5 |
| 45 | (138,496;2,10,49) | | | −4,6 |

Las columnas segunda y tercera usan las etapas 0, 1, 3 y 4. El 10 del orden 55 se
midió con un precio libre para \(C\), algo más de lo que permite un potencial fijo.

En el orden 58 los certificados de la zona difícil pasaron de 2–6 a 14–20 aristas y
47 certificados de seis grafos bastaron para cerrar el orden.

Lo que se aprendió:

- *Hace falta la etapa 2 cuando \(t>0\).* En (207,743;14,14,72) la holgura pasa de
  −3,0 a 42 al incluirla.
- *Los lados reservados en la primera ronda estorban.* \(C\) se cuenta en \(J\), y la
  primera etapa es \(J\) sin esos \(t\) lados. La corrección cuesta entre una y dos
  aristas en el orden 50 con \(t\le2\).
- *Usar \(J\) entero como primera etapa no sirve.* Se pierde que cada pieza intacta
  tiene a lo sumo 11 testigos, y con eso 8 aristas.
- *Otros potenciales de tres vértices no aportan.* Con todos los que se pueden leer en
  los grafos de cinco vértices, la holgura del orden 50 sube de 0,88 a 0,98.

La etapa 2, una segunda ronda y un corte de testigos dejan holgura positiva en el orden
48, siempre en coma flotante y sólo en las historias medidas:

| Historia del orden 48 | Seis grafos, sin corte | Con un corte de testigos |
|---|---:|---:|
| (158,565;0,11,55) | 0,62 | |
| (158,565;2,11,55) | −0,83 | 1,54 |

En el orden 45, con cinco grafos y una ronda, faltan entre 3 y 5 aristas. El método
debería detenerse cerca del orden 47. La sección siguiente baja esa estimación.

### Cuadrados de un vértice en las etapas 4 y 5

El verificador rechazaba en esas dos etapas los cuadrados con raíz en un vértice, y no
hacía falta: valen para cualquier grafo coloreado
([detalle](../linked-stages/STAGE-CHAIN.md#the-sixth-graph)). Permitirlos no encarece la
verificación. Holguras con seis grafos, en coma flotante:

| Orden | Historia \((r,m;t,v,u)\) | Medición | Sin ellos | Con ellos |
|---:|---|---|---:|---:|
| 48 | (158,565;2,11,55) | una ronda, sin corte | −1,77 | −1,33 |
| 45 | (138,496;2,10,49) | dos rondas, sin corte | | −1,29 |
| 45 | (138,496;2,10,49) | dos rondas más con un corte de testigos | | 0,67 |

Con esto el método debería llegar por debajo del orden 45. Es una estimación.

Medido y descartado, en la misma historia del orden 48 y con una ronda:

- *Multiplicar el número exacto de aristas por los conteos de ternas.* Son igualdades
  sobre los tipos de cinco vértices. Solas suman 0,30, casi todo en la etapa 4. Con los
  cuadrados de un vértice sólo añaden 0,01.
- *Restricciones de las piezas en la etapa 4*, separando los lados reservados de los de
  las piezas intactas. No cambian la holgura (−1,35).

*Una sola coloración para las etapas 0, 4 y 5 (vivo, caro).* Las tres salen de un mismo
grafo con cuatro estados por par: ausente, libre, intacto y reservado. Hay 9.195 tipos de
cinco vértices sin triángulo libre. En la misma historia del orden 48, con una ronda y los
cuadrados de un vértice:

| Relación entre las tres etapas | Holgura |
|---|---:|
| Precios monótonos y pares marcados (actual) | −1,33 |
| Coloración conjunta | −1,30 |
| Coloración conjunta y cuadrados de un vértice con doce funciones de los cuatro estados | −1,16 |

Falta medir los cuadrados con más raíces y los cortes que usan los cuatro estados. El
verificador exacto tendría que minimizar sobre los 9.195 tipos para cada par \((t,u)\).

### Cambios de cálculo

Dos cambios hicieron falta para bajar del 58:

- *Tope al objetivo.* Hay historias que contradicen los precios sin más, y ahí el
  programa no está acotado. Con un tope de 40 aristas se cierran en una ronda.
- *Precios válidos también para las historias vecinas.* Maximizar sólo la holgura de una
  historia da precios que sirven a pocas más. El programa pide ahora 8 aristas en la
  historia y maximiza la menor holgura de nueve vecinas. En (212,799) del orden 57 la
  cobertura del mismo \(r\) pasó de 40 % a 62 %, y el certificado costó menos.

Desde el orden 52 hay un tercer cambio, los *cortes de testigos desde el comienzo*. Antes
sólo se pedían cuando un perfil no cerraba. En (175,664;4,14,58) del orden 52 un corte sube la
holgura de 2,68 a 4,32 y la menor entre las vecinas de −0,1 a 1,9. Un corte vale para todos
los órdenes con su mismo número de colores o menos, así que cada orden hereda los del
anterior.

La ventana archivada falla en el orden 56: usa el denominador de una constante que no es
múltiplo de los demás. `verify_linked.py` usa el denominador común. Las ventanas
coinciden con las archivadas en los demás órdenes comparados, 47, 48, 50–55 y 57–59.

### Lo que se repite de un orden a otro

Comparación de los certificados de los órdenes 52, 53, 55, 57 y 58 en la zona difícil,
\(0{,}055\,n^2<r<0{,}08\,n^2\), etapas 3 y 4. Los números de esta sección son de coma
flotante y sólo guían la búsqueda.

*Los vectores de corte son los mismos.* Entre el 98 % y el 100 % del peso de los cortes de
cada orden está en vectores que también usa cualquiera de los otros cuatro. En la etapa 3
cien vectores llevan el 75 % del peso. Sus entradas no dependen de \(n\): casi todas son
\(\pm1000\). Parte de la coincidencia viene de que cada orden parte de los certificados del
anterior, así que la prueba válida es usarlos en un orden que nunca se buscó:

| Historia | Sin biblioteca | Con los cortes de los órdenes 52–56 |
|---|---:|---:|
| Orden 48, (158,565;2,11,55), una ronda | −1,33 | −0,74 |
| La misma, tres rondas | 0,20 | 0,63 |
| Orden 45, (138,496;2,10,49), con un corte de testigos | 0,67 | 0,94 |
| Orden 43, (126,452;2,9,45), con un corte de testigos | no medida | 0,06 |
| La misma, con dos cortes de testigos | no medida | 0,30 |

Son 1.350 vectores fijos para las cinco primeras etapas. Lo que cambia con el orden son los
pesos. En el orden 51, que ya hereda los certificados del 52, la biblioteca casi no cambia
la holgura (1,67 y 1,82).

*La pared está siempre en el mismo lugar.* Porcentaje de historias del perfil con \(m\)
mínimo que excluyen los 60 certificados más usados del orden 52, sin sus cortes de testigos,
llevados a otros órdenes:

| \(r/n^2\) | 51 | 48 | 45 | 42 |
|---|---:|---:|---:|---:|
| 0,056 | 98 | 66 | 47 | 31 |
| 0,060 | 97 | 65 | 46 | 27 |
| 0,064 | 91 | 58 | 31 | 12 |
| 0,068 | 95 | 57 | 20 | 1 |
| 0,072 | 92 | 55 | 30 | 21 |
| 0,078 | 67 | 54 | 49 | 45 |

A los lados el certificado se gasta despacio. El hueco se abre alrededor de
\(r\approx0{,}068\,n^2\), así que una condición estructural nueva sólo tiene que servir ahí.

*Dónde se gana cada arista.* En la historia del orden 48, la etapa 3 lleva el 51 % del
exceso y la etapa 4 el 46 %. Las otras cuatro suman el 3 %. Bajar en uno el coeficiente 5
de las piezas que se abren entre \(v\) y \(u\) valdría 3,4 aristas, y bajar en uno el
coeficiente 11 valdría 0,7. De las constantes del
argumento que se midieron, el 5 es la que más pesa.

*Descartado.* Una sola coloración para los dos grafos libres de la etapa terminal, con
4.080 tipos y 16 raíces: con cortes sobre los cuatro estados, tres rondas dan 0,22 y sin
ellos 0,20. Los cuadrados de esa coloración no se midieron por falta de memoria.
Tampoco sirven los testigos de las piezas que se abren en rondas posteriores (−1,34 contra
−1,33 en una ronda).

## Lo que falta usar: cuántos triángulos tiene que haber

Las cifras de esta sección son en coma flotante y no forman parte de ninguna
demostración, salvo los dos lemas.

### El superviviente no se parece a un grafo

En la historia \((158,565;2,11,55)\) del orden 48 miré la distribución de tipos
de cinco vértices que deja al programa sin contradicción. En la primera etapa
tiene densidad de aristas 0,639 y densidad de \(K_4\) 0,136, el doble que un
grafo aleatorio. Busqué por recocido grafos de 48 vértices con esas mismas
estadísticas (distancia \(L_2\) de 0,005 en los 34 tipos sin colores). Admiten al
menos 229 triángulos disjuntos por aristas, y el perfil declara \(r=158\). La
prueba solo usa que el empaquetamiento es máximo a través de los testigos.
Nunca exige que un grafo con tantos triángulos tenga un empaquetamiento grande.

### Dos hechos que valen para todo orden

**Lema de los bloques.** Sea \(\mathcal B\) una familia de subconjuntos de los
\(n\) vértices que cubre cada par a lo más una vez. Entonces
\(r\ge\sum_{B\in\mathcal B}\mathbb E\,\nu(J[X_B])\), donde \(X_B\) es un
subconjunto uniforme de \(|B|\) vértices.

*Demostración.* Se etiquetan los puntos con una biyección uniforme. Bloques
distintos no comparten aristas, así que la unión de los empaquetamientos óptimos
de cada bloque es un empaquetamiento de \(J\). Se toma la esperanza. \(\square\)

**Lema de traspaso.** Si \(\sum_T\lambda_Tx_T\ge c\) vale para las proporciones de
los 34 grafos de cinco vértices en todo grafo de \(n\) vértices, vale también en
todo grafo con más de \(n\) vértices.

*Demostración.* Las proporciones de un grafo grande son el promedio de las de sus
subgrafos inducidos de \(n\) vértices. \(\square\)

Para \(42\le n\le49\) sirve el plano afín de orden 7 sin \(49-n\) puntos de una
recta. En el orden 48 son 48 bloques de 7 vértices y 8 de 6.

### Cuánto capturan los bloques

En el grafo encontrado, con \(\nu\ge229\) y la media de los bloques multiplicada
por la razón entre los pares de vértices:

| Vértices del bloque | 5 | 6 | 7 | 8 | 9 | 12 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Triángulos | 133 | 150 | 167 | 177 | 187 | 200 | 210 |

Si solo se conocen los tipos de cinco vértices, el mínimo con bloques de 7 baja
a 137. Al exigir además que las matrices de momentos de siete vértices sean
semidefinidas, en su forma exacta para \(n=48\), sube a 163. Ese superviviente
queda excluido.

### Cuánto vale

Misma historia del orden 48, con la cota de empaquetamiento por bloques agregada
a las etapas de umbral 12 y 6. La segunda y la tercera fila suponen una cota más
fuerte que la demostrada:

| Cota de empaquetamiento | Holgura |
|---|---:|
| La de los bloques | 1,4 |
| 10 % mejor | 95,8 |
| 20 % mejor, sin converger | 86,8 |

### El grafo solo, sin historias

El mismo cálculo se puede hacer sin colores ni aperturas: los 1.044 grafos de
siete vértices, las aristas, los cuadrados, los cortes con cinco raíces y
\(b\ge2r+1\). El resultado es el menor empaquetamiento compatible:

| Orden | \((r,m)\) | Menor empaquetamiento | Fracción de \(r\) |
|---:|---|---:|---:|
| 48 | (158, 565) | 153,6 | 97 % |
| 43 | (126, 452) | 114,3 | 91 % |

Si superara \(r\), el perfil quedaría cerrado con un solo certificado, sin
recorrer historias. Unir este cálculo con las etapas da 1,7 aristas en la historia
del orden 48. En el orden 43 la cota conjunta llega a 122 contra \(r=126\) y
todavía no ayuda.

### Dónde está ahora la falta

Falta una cota de empaquetamiento entre un 3 % y un 10 % mejor para órdenes
finitos. Lo que se pierde está en dos partes. Los planos con \(n<50\) puntos no
tienen bloques de más de 7, y los triángulos que quedan entre bloques no se
cuentan. En una cuenta heurística, esos triángulos sumarían unos 27 en el
orden 48. El adversario que impide probarlo es una regla de bloques que deja
siempre las mismas aristas.

### Resuelto con más precisión, el grafo solo sí cierra

Los valores de la tabla anterior no habían convergido. Con un método de punto
interior propio, cada ronda parte de la solución previa y las filas inactivas se
retiran. Así el cálculo avanza en 20 segundos lo que antes no lograba en varios
minutos, y supera \(r\) en gran parte de la ventana. Los multiplicadores se
redondean a enteros y un verificador aparte los comprueba. El argumento está en
[SHORT.md](../short-certificates/SHORT.md).

En el orden 49, los 573 perfiles con \(r\le108\) que la cadena no había cerrado
cayeron en menos de 100 segundos, con 62 certificados distintos. También cae casi
todo el tramo \(109\le r\le156\), antes el más difícil. Con \(r\ge157\) empieza a
fallar en los valores bajos de \(m\), y ahí siguen haciendo falta las etapas.

**Qué cota conviene mejorar.** En el perfil (48; 135, 565), un triángulo más en
la cota de empaquetamiento sube la holgura 0,87 y una arista más en los cortes,
0,13. Con \(r=190\) en el orden 49 la relación se invierte: 0,35 contra 0,38.

**Diseños mejores.** Quitar puntos del plano afín convierte bloques de 7 en
bloques de 6 y explica buena parte de la pérdida bajo el orden 49. Un semiplano
elíptico de 45 puntos tiene 45 bloques de 7, y con un punto más da un diseño de
46 puntos. En (43; 115, 452) la holgura negativa pasó de \(-7,3\) a \(-3,4\).

**Medido y sin ganancia clara.**

- *Bloques elegidos según vértices raíz.* El límite ideal mejora la cota entre 1 %
  y 5 %, sin contar que los diseños entre clases pequeñas no existen.
- *Tipos de ocho vértices con seis raíces.* En (48; 135, 565) no superó al
  programa de siete vértices en dos minutos. No convergió, así que no está
  descartado.
- *Corte gaussiano con entradas \(\pm\frac12\).* Todos los vértices tienen la misma
  varianza y el valor se escribe con densidades exactas. Sobre el adversario de
  (49; 180, 589) da 23 aristas de exceso y hacen falta 47.

**Cortes por bloques.** Los vértices se parten al azar en 7 bloques de 7, cada
bloque se corta de la mejor forma y se gira al azar. El exceso esperado se escribe
con las densidades de siete vértices. En (49; 190, 600) y con 25 segundos, la
holgura pasó de \(-3,5\) a \(-0,45\). Con más tiempo se detiene cerca de
\(-0,6\), así que no alcanza sola. Ya está en el verificador.

**Medido y sin ganancia, segunda parte.**

- *Bloques con una, dos o tres raíces fijas.* Igual o peor que los bloques sin
  raíces con el mismo tiempo.
- *Un vértice reservado que se coloca al final en su mejor lado.* Suma unas 2
  aristas sobre los bloques de 6, pero en el programa completo no mueve el muro.
- *Un diseño dentro del vecindario de un vértice.* En (49; 180, 589) daría unos
  118 triángulos más los cruzados, sin superar los 180 que ya dan los bloques.

**El sobreviviente.** En (49; 180, 589) el programa imita dos cliques grandes que
comparten un núcleo. Un bloque de 7 se reparte 4 y 3, o 5 y 2, entre las cliques,
y ahí caben pocos triángulos.

**El orden de trabajo de la cadena.** Recorrer cada \(r\) con \(m\) descendente
aprovecha los certificados del vecino. En el orden 49 cerró 381 perfiles en cuatro
minutos. Con \(m\) ascendente cerraba cerca de cinco por hora.

### La cadena y el grafo solo, en un mismo certificado

El grafo \(J_t\) de las primeras etapas es \(J\) sin los \(t\) lados reservados en la
primera ronda, y \(t\) suele ser menor que 5. Por eso las estadísticas de cinco
vértices de los dos métodos son casi las mismas, y un precio por cada uno de los
34 grafos permite sumarlos. La demostración está en
[SEVEN.md](../linked-stages/SEVEN.md).

**Dónde se agota cada uno.** En el orden 42, historia (100, 431; 1, 9, 35), la
cadena sola se estanca cerca de \(-2,3\), el grafo solo da \(-2,8\) y los dos juntos
llegan a \(-1,0\) y siguen subiendo. En el orden 46 la cadena sola todavía cierra la
historia equivalente. El límite de la cadena está cerca del orden 44.

**Cobertura.** La mejora mayor no es la holgura en una historia, sino que el
certificado también sirve para las vecinas. En el orden 49, el perfil (151, 589)
tenía 116 historias abiertas después de una hora y cayó con un solo certificado.
El perfil (153, 589) cayó con tres.

**El orden 49 completo.** De los 2.996 perfiles, 1.556 caen con el grafo solo y
1.440 con 258 certificados de la cadena, 39 de ellos con las densidades de siete
vértices. En el orden 48, los primeros certificados unidos con \(m=565\) tienen
entre 11 y 13 aristas de holgura.

**Un certificado para muchos perfiles.** El programa maximizaba la holgura en una
historia y en nueve vecinas muy cercanas, cortada en 8 aristas. Sin ese corte, un
mismo certificado de (48; 89, 565) da más de 36 aristas en las diez. Ahora se
maximiza la suma de las holguras, cada una cortada en 6, sobre 24 historias que
siguen abiertas en perfiles separados hasta 30 en \(r\) y 12 en \(m\). Los tres
primeros certificados bajaron el orden 48 de 374 a 174 perfiles abiertos.

Cada proceso guarda las historias abiertas de todos los perfiles y prueba en todas
cada certificado nuevo. Dos rondas de cortes por certificado rinden más que una.

**Dónde aprieta el orden 48.** En \(m=565\) con \(r\) entre 135 y 160, e historias
como (2, 12, 50), la holgura queda entre 0,5 y 2 aristas.

**Qué constantes cuestan más.** Se midió el certificado de la historia (3, 13, 52)
de (48; 154, 565), que tiene 0,85 aristas de holgura. Son números en coma flotante.

| Cambio | Holgura |
|---|---:|
| Un triángulo más en \(r\) | −2,3 |
| Una apertura final más, \(u+1\) | −1,4 |
| Una apertura inicial más, \(t+1\) | −0,1 |
| Los testigos \(5(u-v)+11(v-t)\) de las etapas 2 y 3 | unas −4 en total |

El 71 % de la masa de los cortes está en la etapa de umbral 3, que da por no
cortados los \(u\) lados reservados.

**Medido y sin ganancia, tercera parte.** En esa historia, tras una ronda, el
programa actual da 0,83 aristas.

- *La etapa 4 con \(J\) completo en lugar de \(J_t\).* Quita el cargo \(t\) de sus cortes
  y permite enlazar ahí las densidades de siete vértices sin costo. Da 0,81.
- *Testigos de los lados reservados.* Cada uno tiene en \(F_u\) al menos 4 vecinos
  libres comunes, y al menos 7 si se abrió en la segunda ronda. Da 0,86.

**Bajar los umbrales.** Los factores 5 y 11 vienen de los umbrales 6 y 12: un
triángulo que no se abrió en una ronda tiene a lo más un testigo menos que el
umbral. Cambiar el 6 por un 5 subiría la holgura unas 0,6 aristas. El obstáculo está
en las [solicitudes](../DESCENSO128.md#1-requests). Antes de la última ronda se
usa que seis aristas cualesquiera se pueden liberar a la vez. Con umbral 5 eso
falla en general: si las seis salen de un vértice \(x\) y pertenecen a seis triángulos
con lados reservados en \(x\) y los mismos testigos, cada reemplazo gasta una arista
distinta de \(x\) a un testigo, y hacen falta seis. Habría que probar que esa
estrella no aparece en los intercambios que se usan. No se intentó.

**Costo exacto en las historias vecinas.** Cada programa busca un certificado que
sirva en una historia y en unas diez vecinas. El costo en las vecinas se calculaba a
primer orden: cuando cambia la cota \(B=m-3r+k-2\) de cada etapa, los cortes por
raíz cambian su valor en cada tipo de grafo de cinco vértices, y se usaba solo el
promedio. El certificado parecía cubrir vecinas en las que faltaban entre 3 y 20
aristas. Ahora el programa lleva, para cada tipo, el valor \(a_j\) y su pendiente
\(\sigma_j\), y en cada vecina usa el mínimo exacto de \(a_j-\Delta B\,\sigma_j\). Lo
que promete coincide con lo que da casi siempre a menos de 0,3 aristas. En el orden 47,
el primer certificado así cerró 82 perfiles; antes cada uno cerraba entre 0 y 25. El
programa tarda alrededor del doble. Esto solo cambia la búsqueda: la verificación con
enteros es la misma.

**Dónde aprieta el orden 47.** En \(m=541\) con \(r\) entre 140 y 147. Con el tiempo
que tenía cada programa, la historia (3, 10, 46) de \(r=141\) quedaba en \(-0,11\). Con
cinco rondas, sin vecinas, da \(-0,70;\ -0,38;\ -0,18;\ 0,01;\ 0,11\), y seguía subiendo.
Parte de la falta era de cómputo, pero la holgura ya es casi nula.

**Descomposiciones tripartitas.** El
[teorema de Liu](https://github.com/thriller1982/fractional-tripartite-triangles) pide un
grafo tripartito equilibrado en que cada vértice tenga el mismo número de vecinos en las
otras dos partes, y al menos tres cuartos de cada una. La hipótesis \(m\ge541\) no da un
subgrafo así: en (47; 141, 541) la densidad media es 0,63. Además la conclusión
es fraccionaria. Como \(\nu^*\) puede llegar a \(2\nu\), un empaquetamiento fraccionario
grande solo contradice a \(r\) si pasa de \(2r\). No excluye perfiles de este rango.

**Abrir de una vez las piezas con dos testigos.** En `main` está demostrado que, desde
el empaquetamiento máximo inicial, todas las piezas con dos testigos en un lado se
pueden abrir a la vez, salvo una de cada par recíproco
([teorema](https://github.com/jtraverso/tuza-bipartization/blob/fa739e5/ongoing-research/OPENING-TOGETHER.md)).
Eso daría historias de un solo número \(a\), en vez de \((t,v,u)\). Se midió con las seis
etapas y las densidades de siete vértices en (47; 141, 541), en coma flotante:

| \(a\) | 35 | 50 | 70 | 90 |
|---|---:|---:|---:|---:|
| Holgura | −2,96 | −2,99 | −2,97 | −2,35 |

No alcanza sola. Se pierde el grafo intermedio \(F_v\), que aporta unas 2,4 aristas de
holgura por cada apertura. Queda por ver si sirve como etapa adicional de la cadena.

**La ventana finita de `main`.** Se cruzaron los 293 perfiles abiertos del orden 47 con las
dos columnas de su tabla `finite-window.tsv` (commit `fa739e5`). Los 293 están en ambas, así
que ninguno de esos filtros quita trabajo aquí.

**Densidades de siete vértices también en \(J_u\).** Con ese bloque adicional, la historia
(3, 12, 51) de (47; 141, 541) da \(-0,59;\ -0,37;\ -0,19;\ -0,10;\ 0,05\) en cinco rondas,
en coma flotante. No se midió la misma historia sin el bloque, así que no se sabe cuánto
aporta. La holgura final es tan chica como la de la historia (3, 10, 46) sin él, y cada
programa ocupa unos 3,5 GB. No se adopta.

**Otros criterios para elegir el empaquetamiento.** Sean \(D=\sum_xd(x)d_J(x)\) y \(T\) el
número de triángulos de \(J\) con exactamente un lado libre. Al cambiar \(abc\) por \(abz\),
los cambios de \(\sum d^2\), \(C\), \(D\) y \(T\) son promedios sobre un vértice más. Las
cuatro fórmulas coinciden con el conteo directo en 38.577 grafos al azar. Holguras de la
primera ronda en la historia (3, 10, 48) de (47; 141, 541), en coma flotante:

| Se minimiza | Sin cobrar los lados reservados | Cobrándolos |
|---|---:|---:|
| \(\sum d^2-3C\) (actual) | −0,35 | −0,92 |
| \(\sum d^2-1,2\,C-0,6\,D+0,6\,T\) | 0,26 | −0,82 |
| Precio distinto según el color de \(cz\) | −0,36 | |

La fila 2 lleva además el precio por color de \(cz\). Lo que más pesa es el cargo por los
\(t\) lados reservados en la primera ronda: entre 0,6 y 1,1 aristas con \(t=3\). El
criterio nuevo gana una décima después de pagarlo. No se adopta.

**Los grafos libres con siete vértices.** \(F_0,F_t,F_v,F_u\) no tienen triángulos, y hay
solo 107 grafos así de siete vértices. Se tomó la solución del programa que impide
excluir esa historia. Las proporciones de cinco vértices de los cuatro grafos libres se
extienden a siete con distancia 0, después de 25 rondas de cuadrados. Un grafo real da 0
y uno alterado a propósito da 0,07. Por separado, los grafos libres no aportan nada.

**Error corregido en la búsqueda.** Si un programa no alcanzaba la holgura, el siguiente
empezaba sin los cortes de siete vértices que el anterior había agregado. Por eso tres
intentos seguidos daban casi el mismo número. Los certificados ya obtenidos no cambian.

**Órdenes 46 y 45 con el programa actual.** Tres rondas en la historia equivalente, en
coma flotante, partiendo de los cortes del orden 47:

| Orden | Historia | Holguras |
|---|---|---|
| 46 | (135, 518; 3, 10, 46) | −1,99; −1,75; −1,61 |
| 45 | (129, 496; 3, 9, 44) | −1,17; −0,96; −0,80 |

El orden 45 queda mejor que el 46 porque su diseño tiene más bloques de 7. Con estos
números, el programa actual no alcanza para el orden 46.

**Medido y sin ganancia, cuarta parte.** Todo en la historia (3, 10, 48) de
(47; 141, 541), salvo que se indique, y en coma flotante. La primera ronda del programa
actual da −0,922.

- *Dos diseños de bloques a la vez.* Con el grafo solo en (47; 120, 541) da −0,682, contra
  −0,685 con uno.
- *Seis vértices.* Los tipos coloreados de la etapa final que sobreviven no se extienden a
  seis vértices: la distancia \(L_1\) mínima encontrada es cerca de 0,014. Cada falla da una
  desigualdad en los tipos de cinco vértices. Al agregarlas para las dos etapas finales, en
  dos vueltas, la holgura queda en −0,913 y −0,920. El adversario se mueve un 1 % y las
  esquiva. No convergió.
- *Dos etapas como un solo grafo.* Los pares (1,0), (3,4) y (4,0) con cuatro colores y el
  número exacto de pares en cada estado dan −0,903. No se agregaron los cuadrados de esos
  tipos.
- *Triángulos entre tres bloques.* Si tres rectas se cortan en \(x,y,z\) y cada una puede
  evitar su par sin perder triángulos, \(xyz\) se agrega gratis. La cota de la unión da, por
  terna, \(P(K_3)-\sum P(\text{el par se usa})\). Con las densidades que sobreviven y su peor
  extensión a ocho vértices, eso es 0,281 menos 0,278 en rectas de 7 puntos. La suma sobre
  todas las rectas es cerca de 0,1 triángulos.
- *Un corte casi óptimo.* Sea \(J\) un contraejemplo de orden \(n\) con el mayor número de
  aristas. Al agregar una arista que falta, \(e-\nu\) no baja, así que el grafo nuevo cumple
  la hipótesis y no es contraejemplo. Entonces \(b(J)\le b(J+xy)\le2\nu(J+xy)\le2r+2\): existe
  una partición con \(2r+1\) o \(2r+2\) aristas sin cortar. Con \(2r+1\), las
  proporciones de la primera etapa admiten esa partición sin ninguna distancia adicional en
  nueve rondas. No convergió: al final quedaban cortes que se pasaban por 30 aristas. Hasta
  ahí no excluye al adversario.

### Otro umbral para abrir: tres, cuatro y cinco testigos

Todo es del orden 47, en coma flotante, con una ronda de cortes salvo que se indique.

El esquema de [una sola ronda](../one-round/ONE-ROUND.md) abre primero las piezas con seis testigos o más. Donde aprieta es en
\((r,m;t,v,u)=(146,541;4,39,49)\) con 28 piezas en espera: ahí queda entre −0,2 y 0,1. Cada testigo menos en la etapa 3
vale cerca de 0,12 aristas.

- *Separar por la cantidad \(x\) de piezas con tres o cuatro testigos.* Si \(x\) es grande, la etapa 3 baja en \(x\). Si es
  chica, se abre desde cinco testigos y solo esas \(x\) piezas esperan. Con \(m=541\):

  | \((r;t,v,u)\) | \(x\) | Testigos de más en la etapa 1 | Holgura |
  |---|---:|---:|---:|
  | \((146;4,38,90)\) | 4 | 0 | 26,1 |
  | \((146;4,38,90)\) | 4 | 12 | 15,2 |
  | \((146;4,38,90)\) | 4 | 39 | −1,2 |
  | \((146;5,38,88)\) | 6 | 34 | −3,1 |
  | \((146;5,41,88)\) | 8 | 34 | 0,8 |
  | \((146;5,45,88)\) | 10 | 34 | 9,9 |

  Por eso el corte depende de \(v\): \(x<\min(11,\max(4,v-33))\). Subirlo para \(v>41\) quita menos del 2 % de los
  casos con seis testigos y multiplica los de cinco.
- *Las seis piezas iguales en un vértice.* Abrir desde cinco testigos solo falla ahí. Se comparó dejar algunas de esas piezas en espera
  (cuesta cerca de 6 aristas por pieza), abrirles un solo brazo (−1,7) y usar la cota trivial de tres testigos por pieza
  (sirve desde \(v\approx43\) y da −6 en \(v=38\)). Lo que funciona es cobrar los testigos de más solo en la etapa 1.
- *Piezas sin testigo triple en la etapa 1.* Agregar esa cota da 0,097 en vez de 0,092. No se usa.

### El núcleo que queda en el orden 47

Mediciones en punto flotante, en aristas, con una ronda del programa. No son parte de una demostración. \(\delta\) es lo que baja la
cota de testigos de la etapa 3 del esquema anterior por la comparación (2) de [ONE-ROUND.md](../one-round/ONE-ROUND.md).

- *Certificados del esquema anterior optimizados con \(\delta\).* Hasta ahora (2) solo servía para volver a evaluar los archivados.
  Si se busca el certificado ya con esa cota, cada uno cierra miles de historias en vez de cientos:

  | \((r,m;t,v',u')\) | \(\delta\) | Holgura |
  |---|---:|---:|
  | \((143,541;4,15,51)\) | 34 | 6,3 |
  | \((147,541;4,13,48)\) | 28 | 3,3 |
  | \((146,541;4,13,49)\) | 28 | 1,8 |

- *El caso más apretado.* Es \((144,541;3,11,50)\), con \(v'=v-d\) y \(u'=u\), donde los dos esquemas abren lo mismo:

  | \(\delta\) | Esquema anterior | Con la etapa \((F_0,J_v)\) agregada |
  |---:|---:|---:|
  | 9 | −0,58 | −0,35 |
  | 11 | −0,33 | −0,22 |
  | 17 | 0,03 | 0,10 |
  | 20 | 0,17 | 0,24 |
  | 41 | 2,01 | |

  La séptima etapa aporta menos de 0,25, así que no se usa. Lo que decide es \(\delta\).
- *Separar \(x\) sin el tope 11.* Con \(X=\max(4,v-33)\) para todo \(v\), \(\delta\) llega a 17 en \(v=50\). Con los certificados
  que ya había, abrir desde cinco testigos deja 13.646 casos en 17 perfiles. Con \(v-30\) deja 68.794 y con \(v-27\), 232.379.
- *Otro umbral en la etapa 3.* Con umbral 9 en \((144,541;\cdot,50,50)\) la holgura es 1,4, 0,3 y −0,5 cuando hay 3, 4 y 5 piezas con
  nueve testigos o más. Serviría solo si son pocas, y agrega otro número a cada historia. No se usa.

- *Los testigos de más vienen con testigos triples.* El Lema 4 de [ONE-ROUND.md](../one-round/ONE-ROUND.md) quita de la cota de la etapa 1
  los testigos adicionales de la ronda con umbral cinco, a cambio de contar las piezas sin testigo triple. Además, \(X\) puede depender
  también de \(d\). Holguras en \((144,541)\):

  | \((t,v,u)\) | \(d\) | \(x\) | Sin el lema | Con el lema |
  |---|---:|---:|---:|---:|
  | \((4,43,85)\) | 30 | 14 | 0,0 | 2,3 |
  | \((3,50,87)\) | 34 | 22 | | −0,8 |
  | \((3,50,87)\) | 39 | 22 | | 1,6 |
  | \((3,50,87)\) | 39 | 30 | | 1,9 |

  Así la ronda con umbral cinco cierra todos los \(x\) cuando \(v-d\) es chico, y ahí estaba el núcleo. Lo difícil queda en
  \(12\le v-d\le14\), donde el esquema anterior solo necesita historias con \(v'\ge12\) y \(\delta\) mayor.
- *Cruzar las dos listas.* Un caso \((t,v,u,d)\) solo importa si queda abierta una historia compatible del esquema anterior, y al revés.
  Al cruzarlas, los 85.159 casos bajan a 4.022.

### Usar los órdenes ya demostrados

El teorema vale en todos los órdenes desde 49, así que un contraejemplo \(J\) de
orden menor no puede extenderse a un grafo grande que cumpla la hipótesis y
conserve \(b>2\nu\). De ahí salen dos condiciones.

- *Conjuntos independientes.* Sea \(n=48\), y agréguese un vértice unido a un
  conjunto independiente \(S\). No se crean triángulos, así que \(\nu\) no cambia, \(b\) no
  baja y \(m\) sube en \(|S|\). Por lo tanto \(\alpha(J)\le\lfloor n(n+1)/4\rfloor-m\). Lo
  mismo vale en cada \(n\) cuando ya está demostrado el orden \(n+1\).
- *Copias dobles.* Sea \(J[2]\) el grafo con cada vértice duplicado, con
  \(25\le n\le48\). Entonces \(b(J[2])=4b\) y \(\nu(J[2])\ge4r\). Si \(b\ge2r+1\) y
  \(m\ge n^2/4-n/8+1/2\), el teorema en el orden \(2n\) obliga a que
  \(\nu(J[2])\ge4r+2\). En particular \(\nu^*(J)\ge r+1/2\): el empaquetamiento
  fraccionario tiene que ser mejor que el entero.
- *Clones unidos.* La condición anterior pide \(m\) un poco mayor que el mínimo. Si
  los \(k\) clones de cada vértice se unen entre sí, vale en toda la ventana. Sea
  \(J_k\) ese grafo, con \(18\le n\le48\) y \(kn\ge49\). Al elegir un clon al azar de
  cada vértice, un corte de \(J_k\) da uno de \(J\), así que \(b(J_k)\ge k^2(2r+1)\). Si
  fuera \(\nu(J_k)\le k^2r+(k^2-1)/2\), la hipótesis de densidad valdría en el orden
  \(kn\) y el teorema daría \(b(J_k)\le k^2(2r+1)-1\). Por lo tanto
  \(\nu(J_k)\ge k^2r+k^2/2\). La desigualdad de densidad, para todo \(n\ge18\) y todo
  \(k\ge2\), la demuestra certo con `farkas --nonlinear`
  ([especificación](certo_clones.py), [certificado](certo_clones.cert.json)).

Ninguna cierra perfiles por ahora. La primera solo aprieta cuando \(m\) está cerca
del tope de la ventana o \(r\) es muy chico, y los perfiles difíciles tienen el \(m\)
más bajo. Para (49; 160, 589), donde haría falta el orden 50, da \(\alpha\le23\), y eso
exige solo unos 5 triángulos por vértice. Las otras acotan empaquetamientos por abajo, y
el programa necesita cotas de \(r\) por abajo.

Tampoco sirve agregar un vértice unido a todos los demás. La hipótesis se cumple en
el orden \(n+1\), porque se ganan \(n\) aristas y a lo más \(n/2\) triángulos. Pero el
teorema solo da que los triángulos ganados superan la mitad del lado menor de algún
corte. Basta un emparejamiento de unas \(n/4\) aristas en el sobrante, así que no se ve
una contradicción por ese lado.
