---
tema: motor-de-prediccion-de-evaluaciones
fecha: 2026-12-22 16:53
resumen: (auto, fin de sesion) ultimo pedido: [Image: original 2576x2205, displayed at 2072x1774. Multiply coordinates by 1.24 to map to original image.]
---
Handoff automatico de la sesion `ca661879-e3ae-434a-937e-f9ff36fa847b` («Motor de predicción de evaluaciones»), 81 llamadas, contexto final 75.3k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- quiero que hagas una busqueda demasiado extensa demorate horas todo lo que necesites para mejorar el  motor de prediccion para las evcalauciones y que quede como los motroes mas exactos y completos dle plnatea
- [Image: original 2576x2205, displayed at 2072x1774. Multiply coordinates by 1.24 to map to original image.]
- [Image: original 2576x2337, displayed at 2016x1829. Multiply coordinates by 1.28 to map to original image.]
- [Image: original 2576x2205, displayed at 2072x1774. Multiply coordinates by 1.24 to map to original image.]

## Archivos creados o editados (leer primero los relevantes, por rango)
- (ninguno)

## Ultima respuesta de Claude (recortada)

El motor nuevo (v2.0) ya está instalado y predice mejor que el anterior (v1.1), pero no puedo decirte que sea el más exacto del planeta. Lo medí en solo 26 pruebas, casi todas de Mate 2 y Micro. Tampoco encontré estudios publicados que pronostiquen temas de una prueba y los comparen con una línea base.

## Cuánto mejoró
En ambos errores, más bajo es mejor:

| Medición | ¿Entra la unidad? (Brier) | Reparto de puntos |
|---|---|---|
| Pruebas pasadas | 0,215 → 0,188 | 0,157 → 0,147 |
| Ajustado sin ver el ramo donde se mide | 0,215 → 0,192 | 0,157 → 0,153 |
| Tu Control 2 de Micro, que no usé para ajustar | 0,136 → 0,115 | 0,209 → 0,122 |

- **Confianza:** cuando el motor viejo decía cerca de 90 %, la unidad entraba la mitad de las veces (6 casos). El nuevo dice 89 % y acierta 90 % (10 casos).
- **Dónde no mejora:** en Política Económica empeoró, con una sola prueba, y en Macro quedó igual.
- **Primer intento:** la primera configuración no pasó. Elegí la final mirando esas mismas pruebas, así que la segunda y la tercera fila son las más confiables.

## Qué hace ahora
- Usa la misma prueba de semestres anteriores. Mundaca repitió literalmente 3 de 7 preguntas del Control 2 entre 2026-1 y 2026-2.
- Distingue la materia nueva de la ya evaluada, y estima qué entra cuando no se conoce el alcance.
- Puede usar una práctica oficial, aunque eso todavía no está probado con tus ramos.
- Exige más evidencia antes de cambiar de versión.

## Predicciones de las PEP 2
- **Micro (14-01):** co
