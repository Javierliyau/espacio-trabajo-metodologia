---
tema: construccion-de-prediccion-economica
fecha: 2026-12-02 14:08
resumen: (auto, antes de compactar) ultimo pedido: quiero que creas la construcción optima de apuntes escritas en notas bibliográficas , considerando este metodo
---
Handoff automatico de la sesion `d4af4390-24ab-4054-aaa6-b78d5eb5f24d` («Construcción de predicción económica»), 54 llamadas, contexto final 161.7k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- quiero saber como construiste la prediccion de historia economica
- organizaste el material?
- cual es la probabailidad de acierto?
- ¿Actualizo la predicción con la Gran Depresión y la prueba en pareja? . hace el estudio y calculo nuevamente y mejora la probabilidad maxima para la prediccion
- quiero que creas la construcción optima de apuntes escritas en notas bibliográficas , considerando este metodo Sí, ese método. Lo dejé guardado como §10 «caso → tarjetas» en metodo-fichas-pep-1.md, así que lo usamos igual para todas tus fichas. Funciona así: / #	Quién (yo eres tu claude)	Qué	Min / 1

## Archivos creados o editados (leer primero los relevantes, por rango)
- `trabajo/hist-pred/modelo.py`
- `C:\Proyecto Metodologia de estudio\datos\material\historia-economica-mundial\2026-12-02-prediccion-pep-1-v3.tex`
- `trabajo/hist-pred/arreglo.py`
- `C:\Proyecto Metodologia de estudio\datos\material\historia-economica-mundial\2026-12-02-reparto-fichas-pareja.md`
- `C:\Proyecto Metodologia de estudio\datos\material\historia-economica-mundial\INDICE.md`

## Ultima respuesta de Claude (recortada)

Rehice la predicción y la dejé en [2026-12-02-prediccion-pep-1-v3.pdf](datos/material/historia-economica-mundial/2026-12-02-prediccion-pep-1-v3.pdf). Con el plan nuevo, la probabilidad de tener las dos preguntas de desarrollo cubiertas con ficha propia sube de **48 % a 77 %**. Dos cosas importantes salieron al revisar.

**1. La L9 no es de la Gran Depresión.** Eichengreen, 37 páginas, trata del **patrón oro clásico, antes de 1914**: por qué los países adoptaron el oro, cómo funcionaba el sistema y el rescate en la crisis Baring de 1890. La Gran Depresión está solo en la L10 (Kindleberger). Por eso la pregunta «¿por qué funcionó el patrón oro antes de 1914?» (R5) sube bastante. Agregué dos preguntas nuevas: R11, la Gran Depresión, y R12, por qué el patrón oro falló en entreguerras.

**2. Las probabilidades anteriores estaban infladas.** Sumaban 475 % para dos preguntas. Lo que te dije antes, que con R1, R2 y R4 había 95 % (y después 85 %) de que saliera al menos una, con el modelo da **66 %**.

**Cómo se calculó esta vez**
- Le di un peso a cada unidad según cuatro criterios: si el profesor la usó como ejemplo, cuánto tiempo de clase tuvo, cuántas páginas de lectura tiene y si coincide con lo que dijo que entra («hasta la Gran Depresión»).
- Dentro de cada unidad repartí ese peso entre las preguntas, y en cada unidad dejé un 12 % para una pregunta que no está en mi lista.
- Simulé 30.000 pruebas, variando también el formato: 2 preguntas obligatorias, o elegir 2 de 3, o 2 de 4.
