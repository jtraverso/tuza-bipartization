# Orden 95. Una cota entera para los testigos

De las [1 681 historias](pendientes95.json) de la [primera reducción](FRONTERA95.md) se excluyen otras 73. Desaparecen los pares $(r,m)=(669,2234),(688,2233)$. Esta mejora conserva el umbral universal de 96.

| $m=e-r$ | Número de valores de $r$ | Extremos de $r$ | Historias restantes |
|---:|---:|---:|---:|
|2 233|104|578–687|1 358|
|2 234|67|601–668|239|
|2 235|11|635–659|11|
|Total|182||1 608|

Sea $N=95^2$. Fijemos una historia $(r,m,t,v,u)$. Llamemos $W$ al número de testigos contados con multiplicidad de lado, justo antes de la apertura 3, en los triángulos que sobreviven a ella. Cada certificado de las etapas 3, 6 y 12 da una cota inferior para $W$ al sustituir, respectivamente, los recuentos por
$$
 W,\quad W+5(u-v),\quad W+5(u-v)+11(v-t).
$$
Estos son topes por [el recuento de cohortes](RIGIDEZ96.md). Los coeficientes son no negativos. Despejamos, redondeamos hacia arriba y tomamos el máximo de las cotas y cero. Denotemos por $L$ el entero obtenido.

## La restricción de paridad

Escribamos $A,B,S$ para las **cantidades enteras** de triángulos intactos con un testigo triple, dos testigos en un solo lado y un testigo en un solo lado. Por [la clasificación](DESCENSO128.md),
$$
 W=3A+2B+S,\qquad A+B+S\le k=r-u.
$$
En particular $2A+B\ge L-k$.

En [la estimación de movimiento, §2](DESCENSO97.md) se puede completar el cuadrado con cualquier $\mu>0$. Mantenemos las probabilidades, usamos los dos coeficientes decimales exactos antes del redondeo y multiplicamos por $\mu N$. Con $n=95$ ponemos
$$
 p=3\mu-6/n,\quad q=2\mu-3/n,\quad
 f=0.8539505\mu-0.93179278/n.
$$
Los símbolos $p,q$ aquí son precios. Se obtiene
$$
 pA+qB+fS\le (m-r-1)/4+N\mu^2/4-\mu(m-2r+2u).
$$
En $2/5\le\mu\le23/50$ son estrictamente positivos
$$
 f,\quad p-3f,\quad q-2f,\quad 2q-p-f,\quad p-q-f.
$$
Basta sustituir los extremos en las cinco funciones afines. Además, [Certo](certo95.cert.json) verifica que el producto es al menos $10^{-9}$ en todo el intervalo.

Para $L>k$ escribimos $L-k=2a+b$, con $b\in\{0,1\}$, y $s=k-a-b$. El coste es por lo menos
$$
 fL+(p-3f)A+(q-2f)B\ge pa+qb+fs .
$$
En efecto, para $A\le a$ precisamos $B\ge b+2(a-A)$. Reemplazar una unidad de $A$ por dos de $B$ en la parte variable cuesta $2q-p-f>0$. Para $A>a$ basta tomar $A=a+1,B=0$ como cota inferior. Incluso si $b=1$, el aumento es $p-q-f>0$. En las filas usadas $s\ge0$.

## Elegir la tangente para cada historia

Sean
$$
 Z=m-2r+2u+3a+2b+0.8539505s,\qquad
 Y=m-r-1+\frac4n(6a+3b+0.93179278s).
$$
Por lo anterior se requiere $N\mu^2-4Z\mu+Y\ge0$. El [verificador](entero95.py) comprueba que $\mu=2Z/N$ pertenece al intervalo **antes** de usarlo. Queda la condición necesaria $4Z^2-NY\le0$. El menor valor positivo que descarta una historia es $4144856643089/62500000000$.

Cada fila de [descartes95.json](descartes95.json) contiene $r,m,t,v,u,L$ y el numerador y denominador de $4Z^2-NY$. Las historias restantes se obtienen quitando las primeras cinco entradas de cada fila de descarte de la lista inicial. El programa vuelve a calcular los precios y coteja las 73 filas completas.

~~~console
python -B -O paso95.py
python -B entero95.py
certo verify certo95.cert.json --spec certo95.py --complete
~~~

La [especificación de Certo](certo95.py) trata el producto de las cinco funciones afines. La comprobación de las historias usa enteros y fracciones de Python. Las 1 608 historias restantes son condiciones necesarias para un contraejemplo.
