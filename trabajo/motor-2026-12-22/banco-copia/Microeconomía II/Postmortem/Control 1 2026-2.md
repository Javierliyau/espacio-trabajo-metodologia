# Postmortem · Control 1 2026-2 · Microeconomía II

- **Registro evaluado:** `20261010-220946-control-1` (emitido 2026-10-10T22:09:46, modelo v1.0). Fecha real de la prueba: 2026-10-22.
- **Alcance predicho:** U1, U2, U4. Puntos reales fuera de él: 0 %.
- Se evalúa la predicción tal como quedó congelada; las líneas base usan las mismas pruebas que ella.

**Resolución corregida** el 2026-11-01: La ficha era una reconstrucción de memoria e incompleta; se reemplazó por el original corregido (fotos, 7 preguntas, 60 puntos). Valores originales, que siguen en `Resueltas/`: Brier 0.477, cuad 0.489, reparto real {'U1': 1.0}.

| Modelo | Brier (P entra) | Cuad (reparto) | Top-1 |
|---|---|---|---|
| **motor** | 0.312 | 0.200 | 67 % |
| frecuente | 0.224 | 0.324 | 0 % |
| ultima_prueba | 0.229 | 0.403 | 0 % |
| uniforme | 0.325 | 0.222 | 33 % |
| programa | 0.324 | 0.222 | 33 % |

_Una sola prueba no dice si el motor sirve: eso lo dice el tablero con n ≥ 5._

## Por unidad

| Unidad | P(entra) | Reparto predicho | Reparto real |
|---|---|---|---|
| U1 Monopolio | 97 % | 44 % | 67 % |
| U2 Prácticas monopólicas | 75 % | 20 % | 33 % |
| U4 Competencia imperfecta | 93 % | 36 % | 0 % |

## Señales (acierto direccional: la señal movió la unidad hacia su reparto real)

- clase: 3 de 3 unidades

## Sorpresas

- Unidades con puntos y P(entra) < 30 % o fuera del alcance: ninguna
- Temas sin unidad del programa: ninguno

## Causas probables (reglas fijas, sin LLM)

- Ninguna regla se activó.

## Deriva

- Sin disparadores.

## Dominio

- actualizado (logrado/posible por unidad, en preguntas equivalentes)
