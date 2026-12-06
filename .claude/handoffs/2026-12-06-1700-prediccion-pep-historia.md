---
tema: prediccion-pep-historia
fecha: 2026-12-06 17:00
resumen: Predicción v4 y prueba más probable de la PEP 1 de Historia en PDF; evaluación de cuánto acertó la v3 (sin guía) a la guía oficial.
---
## Objetivo
Predecir la PEP 1 de Historia Económica Mundial (vie 11-12, en pareja con Benjamín) y medir qué tan bien predijo el modelo.

## Hecho en esta sesión
- PDF de la predicción v4: `PROYECTO/datos/material/historia-economica-mundial/2026-12-05-prediccion-pep-1-v4.{tex,pdf}`.
- PDF de la prueba más probable con reservas: `.../2026-12-05-prueba-probable-pep-1-con-reservas.{tex,pdf}` (D1 P9, D2 P14, 4 conceptos; RD1-RD7, RC1-RC4).
- Conteo de pares y de la prueba exacta más probable: `trabajo/modal_hem.py` (este espacio; usa `guia_v4.py`). Par más frecuente: P9+P11 (3,6 %); con 2 obligatorias, P9+P14 (0,71 %).
- Explicado al estudiante: herramientas del modelo (Dirichlet, Monte Carlo 60k, estadístico de orden, algoritmo codicioso tipo mochila, sensibilidad), su evolución v1→v4 y la comparación v3 contra la guía.
- Comparación v3 contra la guía: 3 aciertos casi exactos (R1=P9, R4=P7, R7=P12), 7 parciales (P2, P13, P14, P5, P10, P1, P11), 5 no previstos (P3, P4, P6, P8, P15). Lo que sobró: patrón oro (R5, R12) y migraciones (R6). Sesgos: la U1 no estaba modelada y se subestimó América Latina.
- Ambos PDF quedaron anotados en la bitácora (5-12).

## Decisiones tomadas (no re-litigar)
- Las tarjetas del mazo definitivo no cambian; la predicción solo ordena la prioridad.
- Los conceptos fuera de la trampa malthusiana son equiprobables: en la prueba predicha son ilustrativos.

## Próximo paso exacto
Responder el último pedido, sin contestar: «con un porcentaje o una nota, qué tanto acertaste». Cálculo ya hecho (escala del modelo: <60 % → 1+3p/60; ≥60 % → 4+3(p−60)/40):
- Ponderado por la probabilidad de la v3 (suma 228): exactos 79 + parciales 108×0,5 → **58 % ≈ nota 3,9**. Si se cuenta el tema como acierto: 187/228 = **82 % ≈ 5,7**.
- Recall sobre las 15 de la guía: (3 + 7×0,5)/15 = 43 % ≈ 3,2; por tema, 10/15 = 67 % ≈ 4,5.
- Precisión sobre las 12 R de la v3: (3 + 6×0,5)/12 = 50 % ≈ 3,5.
- Destacar que la n.º 1 (R1, 39 %) fue un acierto exacto. Propuesta: nota justa ≈ 4,0.

## Pendientes
- Tras la PEP del vie 11: comparar la prueba real con la v4 y recalibrar los pesos para la PEP 2.
- Sin borrar `trabajo/modal_hem.py` hasta entonces.

## Leer primero (máx. 5 rutas, con rango de líneas o encabezado)
- `PROYECTO/datos/material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md` § «2. Predicción de la prueba»
- `PROYECTO/datos/material/historia-economica-mundial/2026-12-02-prediccion-pep-1-v3.tex` § «2. Preguntas de desarrollo probables»
- `PROYECTO/datos/material/historia-economica-mundial/modelo-prediccion/guia_v4.py` L20-48
