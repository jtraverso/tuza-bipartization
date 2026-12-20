# Proof ledger · Secuencia de demostración y certificados

[English proof ledger](06_proof_ledger/ledger-en.md) · [Registro completo en español](06_proof_ledger/ledger-es.md)

| Paso | Obligación y cierre |
| --- | --- |
| 1. Levantar el corte | Fijar un empaquetamiento exterior máximo, retirar sus \(h\) bases y aplicar Kőnig en cada vecindario cruzado. El tamaño del emparejamiento residual es a lo sumo el número de triángulos retirados en ese exterior, por la posibilidad de reemplazarlos. |
| 2. Rango asintótico bajo | Extraer del residuo de un empaquetamiento máximo dos conjuntos independientes con tres vecinos comunes por par. Un intercambio de hasta dos triángulos excluye aristas entre ciertas marcas. La colocación de los vértices excepcionales da el corte. |
| 3. Rango asintótico alto | Redondear precios fraccionarios, marcar aristas sin triángulos después de las supresiones y restaurar bloques de cuatro vértices con ahorro de corte. Haxell–Rödl da la aproximación necesaria al crecer el orden. |
| 4. Arranque explícito | Precios y redondeo cuantitativos, estimaciones de conflictos de marcas, capacidades en muestras y diseños de pares dan cotas explícitas. Las ventanas certificadas se encadenan hasta la cobertura heredada para \(n\ge1167\). |
| 5. Último contraejemplo | Añadir un vértice con vecindario independiente implica \(e-r\le\lfloor n(n+1)/4\rfloor-\alpha(J)\). Los caminos inducidos, las cliques restantes y otras restricciones documentadas dan el techo \(112987/1165^2\). |
| 6. Ventana 1153–1166 | La cota de baja densidad cubre hasta \(33/1000\). En el resto se combinan cotas de empaquetamiento integral y fraccionario, corte y cuadrados. Dos verificadores exactos registraron los mismos 140 márgenes positivos en los vértices de los polígonos. |
| 7. Corolario y estado formal | Aplicar el paso 1 a la clique especificada. Palomar registra el asintótico y la cota de referencia. El umbral 1153 se apoya en certificados racionales y su formalización Lean integral sigue abierta. |

[Complemento](companion-es.pdf) · [Auditoría](AUDITORIA.md) · [Archivo cuantitativo fijado](https://github.com/jtraverso/tuza-norin-sun-palomar/tree/ff6cb41ea764a0e308badfa88495d7c4a1aa6f5c/ongoing-investigation/tuza-1153)
