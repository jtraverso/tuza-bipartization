# Registro de la demostración

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
[jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

Preprint 1.0 · 20 de diciembre de 2026

DOI [10.5281/zenodo.25457087](https://doi.org/10.5281/zenodo.25457087) · [PDF](ledger-es.pdf) · [LaTeX](ledger-es.tex) · [Repositorio](../README.md)

[Empaquetamiento de triángulos y una cota explícita de bipartización](../01_manuscript/tuza-es.md)

## 1. Levantamiento del corte (Lema 4)

Elegimos un empaquetamiento máximo de $h$ triángulos exteriores. Al quitar sus bases de la clique obtenemos $J$. Sea $r=\nu_3(J)$. Al añadir un empaquetamiento en $J$ se obtiene $\nu_3(G)\ge h+r$. Fijado un corte de $J$, un emparejamiento de bases cruzadas mayor que el asignado a un vértice exterior mejoraría el empaquetamiento exterior. Por el teorema de Kőnig aplicado en cada vértice exterior bastan en total $h$ radios. Así, $\tau_3(G)\le 2h+b(J)$. Si cubrir toda la clique cuesta más de $2(h+r)$, la integralidad da $2e(J)\ge\binom n2+2r+1$.

## 2. Densidad baja de empaquetamiento (Lema 5 y Proposición 6)

Para $340r\le n^2$, quitamos las aristas de un empaquetamiento máximo de triángulos. En el residuo libre de triángulos, dos conjuntos independientes proporcionan vecinos comunes. Un intercambio que sustituye a lo sumo dos triángulos excluye las aristas entre los dos conjuntos de marcas de cada vértice excepcional. Colocamos cada vértice excepcional en el lado con menos marcas. La desigualdad (3) acota el costo por $2r$ bajo las hipótesis de orden de la Proposición 6.

## 3. Densidad alta de empaquetamiento (Lemas 7 y 8 y Proposición 9)

Para $340r\ge n^2$, aplicamos la aproximación de Haxell y Rödl con error $n^2/(5\,900\,000\,000)$. La dualidad da la cobertura fraccionaria requerida. El redondeo de precios, la cota de Norin y Sun y el ahorro al restaurar cliques de cuatro vértices dan $b(J)\le 2r$. Con el paso anterior se obtiene la desigualdad asintótica de corte. El Lema 4 da el resultado asintótico para grafos split.

## 4. Inicio del descenso (Sección 6)

Los certificados anteriores cubren todo orden $n\ge1\,167$. Por ello, un contraejemplo al Teorema 2 de orden máximo tendría $1\,153\le n\le1\,166$. El argumento previo de densidad baja cubre $y=r/n^2\le33/1000$ en esta ventana.

## 5. Restricciones del último contraejemplo (Sección 7)

Añadimos un vértice adyacente exactamente a un conjunto independiente máximo de $J$. No crea triángulos ni reduce el costo del corte. El grafo ampliado debe incumplir la hipótesis de aristas. Por tanto, $e-r\le\lfloor n(n+1)/4\rfloor-\alpha(J)$. Las comprobaciones estructurales excluyen $156$ valores de $r$ en los catorce órdenes. La mayor cota restante para $y$ es $112987/1165^2$.

## 6. Los últimos catorce órdenes (Sección 8)

En un contraejemplo, la combinación con multiplicadores no negativos de (12) tiene esperanza no positiva. Para cada tipo muestreado la expresión es afín en los dos parámetros. Los verificadores originales comprobaron los $274\,668$ tipos en cada uno de los $140$ vértices de los polígonos. La positividad estricta en los vértices implica positividad en cada polígono y contradice la cota de la esperanza. La comprobación de cobertura abarca $945\,796$ pares admisibles. Queda demostrado el Teorema 2.

## 7. Corolario 3 y alcance de la verificación

Aplicamos el Teorema 2 al mismo $J$ del paso 1. En ambas alternativas, $\tau_3(G)\le 2(h+r)\le 2\nu_3(G)$ para $|K|\ge1\,153$. La [comparación de Palomar](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000062) abarca el resultado asintótico y las cotas de referencia. El [archivo de la prueba](https://github.com/jtraverso/tuza-bipartization/tree/901e96b81f1dca8e01fb3d8293cb64459b0a3377/proof-archive) respalda la cota explícita. La auditoría verifica los márgenes archivados y recalcula el techo. Regenerar todas las tablas físicas requiere el insumo externo de orden $1\,420$. La verificación completa de $1\,153$ en Lean sigue abierta.
