# Qué queda en el orden 95

**Resultado parcial.** Para $n=95$, $m=e-\nu_3>2232$, la conclusión $b\le2\nu_3$ se cumple si $m\ge2236$. Para $m=2233,2234,2235$ solo quedan los perfiles de la tabla. La [lista completa](pendientes95.json) es una condición necesaria para un contraejemplo. La cota universal establecida sigue siendo [96](DESCENSO96.md).

| $m$ | Valores de $r$ | Extremos de $r$ | Historias |
|---:|---:|---:|---:|
|2233|105|578–688|1 406|
|2234|68|601–669|264|
|2235|11|635–659|11|

**Dominio.** Escribimos $r=\nu_3(J)$. Para $m\ge2281$ basta añadir un aislado y usar el teorema de 96. Para $r\le58$ comprobamos directamente las desigualdades de la [poda entera](PODA80.md) con $n=95$. En el resto, por un corte equilibrado aleatorio, $2209(m+r)\ge4465(2r+1)$. Con $m\le2280$ se obtiene $r\le752$. Se examinan 32 760 pares.

**Especialización.** Usamos [DESCENSO97, §§1–3](DESCENSO97.md) con las mismas constantes y con $n=95$. El argumento de coloración sigue dando 74 clases. Un subgrafo crítico con grado mínimo 74 tendría a lo sumo $\lfloor 2(2280+752)/74\rfloor=81$ vértices. El matching en el complemento daría una clique de al menos $150-81=69$ vértices, que permite más de 752 triángulos disjuntos por $69\cdot66>6\cdot752$. La corrección diagonal tiene peso no negativo porque $95<99$. Los precios se vuelven a verificar a orden 95 en los cuatro archivos [terminal](etapa95_0.json), [3](etapa95_1.json), [6](etapa95_2.json) y [12](etapa95_3.json).

**Topes.** El punto de partida es $U=\min(r,\lfloor(95^2-3-4(m-r))/8\rfloor)$ por [DESCENSO99, §2](DESCENSO99.md). Para cada certificado, el máximo de los valores en los vértices y las polarizaciones de cada pareja de vértices acota superiormente la forma cuadrática en todo el dominio. Es la misma interpolación de §3 de esa nota. El código duplica las dos coordenadas de entrada y multiplica la forma por cuatro para evitar fracciones en los puntos medios. Usa como denominador común el de $\sigma=2a+c$ y comprueba que también sirve para $H$.

**Intersección de las cuatro condiciones.** Sean $t,v,u$ los números acumulados de aperturas tras 12, 6 y 3. Los topes correspondientes son $Z,V,U$. Para $0\le t\le Z$ cada certificado de 12 impone una cota inferior sobre el recuento de testigos. Se obtiene despejando en la desigualdad de precio con entrada cero y salida $t$, redondeando hacia arriba y tomando el máximo $L$ con cero. Si el coeficiente es nulo y la desigualdad falla se descarta ese $t$. Por [la tabla de las etapas](RIGIDEZ96.md), necesariamente
$$
 L+11t\le \lfloor H+(5-\sigma)u\rfloor+6v
 \le\lfloor H+(5-\sigma)U\rfloor+6V .
$$
Si la diferencia del extremo derecho y el izquierdo es $s\ge0$, se tiene $6(V-v)\le s$ y $(5-\sigma)(U-u)<s+1$. Recorremos estos intervalos con $t\le v\le u$. En cada historia imponemos simultáneamente la desigualdad anterior y todos los precios de las tres etapas restantes con sus recuentos máximos respectivos. Así se obtiene exactamente la lista publicada en formato $[r,m,t,v,u]$.

Ejecutar **python -O paso95.py**. El [verificador](paso95.py) coteja los precios mediante dos implementaciones y regenera el dominio y la lista por aritmética exacta. El recorrido global tiene una implementación. Los intervalos de la tabla no afirman que todos sus enteros aparezcan.
