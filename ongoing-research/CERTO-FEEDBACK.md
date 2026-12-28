# Feedback sobre certo 0.40.0

Notas de uso en el cierre del rango finito de este proyecto. Todo lo que sigue
se probó con la versión 0.40.0. Lo que no se probó aparece como petición.

## Para qué se usó

| Tarea | Comando | Resultado |
|---|---|---|
| Nueve signos de los coeficientes de movimiento, para todo \(n\ge37\) y toda tangente \(\mu\ge2/5\) | `nonneg` | Un certificado, `complete` ([spec](certo_movement_range.py), [certificado](certo_movement_range.cert.json)) |
| Exclusión numérica de una historia de aperturas por cada registro nuevo del orden 73 | `nonneg` | 101 certificados, todos `complete` ([carpeta](palette-transfer/orders73-75/certo73/README.md)) |

El primero ahorra trabajo de verdad. Reemplaza una comprobación por orden
con una sola que vale para todos los órdenes desde 37, así que el descenso no
necesita repetirla. No es una prueba del teorema para esos órdenes.

Los 101 certificados son una segunda verificación, no la prueba. La exclusión
del orden 73 depende de `verify_batch73.py`, que recalcula cada fila entera
desde las matrices de corte. certo recibe esa fila ya hecha.

## Lo que funcionó bien

- **`nonneg` no depende de un solver.** El certificado se recalcula con
  aritmética racional, y `verify --complete` rechaza cualquier paso supuesto.
- **`pack` y `verify --jobs`.** Los 101 certificados pesan 239 kB sueltos y
  94 kB empaquetados. `certo verify fam.zip --complete --jobs 2` los revisa en
  0,8 s.
- **El mensaje de `verify` sin obligación.** Avisa que el certificado es válido
  por sí mismo, pero que no se preguntó si corresponde al problema propio. Aquí
  esa es la distinción importante.
- **Cada comando dice qué no establece.** La sección «Not established» evitó
  usar `columns` para algo que no hace.
- **`find`** llevó a `covering` y `atlas` desde una descripción informal.

## Lo que faltó

En orden de utilidad para este proyecto.

### 1. Certificados de cortes locales con banderas

El BACKLOG deja las álgebras de banderas en P2, a la espera de dos o tres
instancias reales de empaquetamiento. Este proyecto aporta una. Cada registro
contiene:

- once coeficientes de precio y 78 multiplicadores libres;
- cuadrados \(w\,(a^\top\phi)^2\) con peso entero \(w\ge0\) y vector entero \(a\);
- cortes \(w\,P_k(a_i,a_j)\) con
  \(P_k(i,j)=(k-2)ij+1000(|i+j|-1000)\), donde \(k\) es el ancho de la paleta;
- una desigualdad por cada tipo pequeño coloreado y otra por cada plantilla de
  testigos abiertos, es decir, entre 1.000 y 1.776 filas enteras.

El LP propone en coma flotante. Después se redondea, se repara con un aumento
mínimo de dos precios y se comprueba en enteros. Hay registros completos en
`palette-transfer/orders73-75/ambient/order72-continued-1.json.gz`, y
`verify_order.py` los revisa.

Un comando útil recibiría las filas, los bloques cuadráticos y los pesos, y
devolvería un certificado `complete` de que todas las filas son no negativas.
Hoy esa parte queda fuera de certo.

### 2. Generación de columnas con un oráculo propio

`columns` genera cliques. Aquí las columnas son vectores de corte, y el oráculo
maximiza una forma cuadrática en \([-1000,1000]^d\). Generar cortes
nuevos subió de 0,0018 a 0,0029 el margen de un caso difícil del orden 72. Para
una cota basta la solución factible; no hace falta certificar que el oráculo sea
óptimo. Bastaría una interfaz que
acepte columnas propuestas desde fuera, redondee y certifique la
factibilidad. `nonneg` ya tiene algo parecido en `multipliers=` y `witness=`.

### 3. Desigualdades estrictas en `nonneg`

`nonneg` certifica \(P\ge0\), y aquí cada exclusión necesita \(P>0\). Hubo que
restar \(10^{-6}\) a mano a los 101 polinomios escalados. `covering` ya lee
sus obligaciones como `> 0`. Una opción `strict=True` en `nonneg`, con el margen
guardado en el certificado, evitaría un error fácil de cometer.

### 4. Mínimo de varias formas

El margen de un registro es \(\min_i\ell_i(B)-D\), con varias rectas \(\ell_i\).
Se codificó con variables auxiliares \(w_i\in[0,1]\) y el polinomio
\(\sum_iw_i(\ell_i-D)\), que es no negativo en toda la caja si y solo si lo es
cada término. Funciona, pero agrega dimensiones y oculta el enunciado. Sería más
claro aceptar una lista, `poly=[p1, p2, ...]`, leída como conjunción.

### 5. Cubrimientos de puntos enteros

Cerrar un perfil significa que cada historia entera \(t\le v\le u\) queda
excluida por algún registro. `covering` se acerca mucho, pero prueba el
enunciado sobre los reales. Además, la cota de testigos \(W(u)\) es una función
entera a trozos y no un polinomio. Harían falta variables enteras y tablas
\(u\mapsto W(u)\). No se intentó una versión real relajada.

## Detalles menores

- El certificado se escribe con `--cert` en los comandos individuales, y con
  `-o` en `batch` y `pack`. Se escribió `--out` por error; un alias bastaría.
- Desde Python, el objeto `certificate` tiene `to_json()` y `to_dict()`, pero no
  un `save(ruta)`.
- `from certo import *` trae `NonnegSpec`, pero no el motor. La entrada pública
  es `certo.api.run("nonneg", spec)`. Aquí se importó un módulo interno por no
  conocerla; convendría mostrarla junto al ejemplo de `NonnegSpec`.
- La caja se llama `box` en `NonnegSpec` y `domain` en `CoveringSpec`.
- El pie del BACKLOG dice «Current: 0.36.0» y el encabezado dice 0.40.0.

## Dos quejas que resultaron falsas

- Se verificaron los 101 archivos uno a uno, creyendo que no había otra forma.
  `pack` ya resolvía el problema, y `verify --help` menciona el `.zip`.
- Se ensancharon los lados degenerados \([a,a]\) a \([a,a+1/1000]\). No hacía
  falta, porque `nonneg` acepta una caja con un lado de longitud cero.

## Programas paramétricos con miles de datos

`parametric` sirvió para comprobar por otra vía los certificados cortos de
[SHORT.md](short-certificates/SHORT.md). El programa tiene 1.044 variables y
unas 200 filas, con coeficientes polinomiales en \((r,m)\). certo demostró en
unos 5 s de motor que el óptimo es 0 en toda una caja, lo que excluye 25 perfiles
del orden 49 con los mismos multiplicadores
([especificación](short-certificates/certo/family.py)).

Es el mejor ajuste entre certo y este proyecto hasta ahora: el dual lo propone
otra herramienta en coma flotante y certo decide. Dos mejoras ayudarían:

- **Región poligonal en lugar de caja.** Los perfiles que comparte un certificado
  no forman un rectángulo. Con una lista de vértices, un solo certificado cubriría
  todos. El coeficiente reducido es afín en \((r,m)\), así que bastaría mirar los
  vértices.
- **Lectura de filas en bloque.** Construir 200.000 polinomios de grado uno desde
  Python toma más tiempo que verificarlos. Una entrada con matrices \(A_0,A_r,A_m\)
  lo evitaría.

En los certificados de esta sección no se usó `farkas --nonlinear`. Los productos de
hipótesis que agrega son los de la especificación, y aquí los cuadrados útiles son
formas de hasta 72 variables que hay que elegir antes con valores propios.

## `farkas --nonlinear` con tres variables

Sí sirvió para una desigualdad de grado cuatro en \((n,k,m)\), válida para todo
\(n\ge18\) y \(k\ge2\) ([especificación](cierre-rango-finito/certo_clones.py)). Con las
tres hipótesis naturales respondió `INCONCLUSIVE`. Al agregar a mano dos productos de
ellas por \(k\) y \(k^2\) encontró el certificado en 0,6 s.

- **Lo útil.** Entrega los multiplicadores racionales y la línea de Lean,
  `nlinarith [order, clones, ...]`.
- **Lo que faltó.** Las conclusiones de grado cuatro necesitan productos de tres
  hipótesis. Un argumento como `--degree 3`, o una sugerencia de qué monomios de la
  conclusión no aparecen en ningún producto, habría evitado buscarlos a mano.
- **El mensaje.** Dice «no degree-2 certificate exists» y después «the solver gave
  up». Lo primero afirma más que lo segundo.
