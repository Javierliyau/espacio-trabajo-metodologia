# Postmortem · Control 1 2026-2 · Macroeconomía II

- **Registro evaluado:** `20261007-123249-control-1` (emitido 2026-10-07T12:32:49, modelo v1.0). Fecha real de la prueba: 2026-10-26.
- **Alcance predicho:** U1, U2, U3. Puntos reales fuera de él: 0 %.
- Se evalúa la predicción tal como quedó congelada; las líneas base usan las mismas pruebas que ella.

**Resolución corregida** el 2026-11-07: Ficha reconstruida de memoria reemplazada por el texto oficial de la pauta (7-11) Valores originales, que siguen en `Resueltas/`: Brier 0.356, cuad 0.740, reparto real {'U2': 1.0}.

| Modelo | Brier (P entra) | Cuad (reparto) | Top-1 |
|---|---|---|---|
| **motor** | 0.189 | 0.601 | 7 % |
| frecuente | 0.250 | 0.542 | 33 % |
| ultima_prueba | 0.250 | 0.542 | 33 % |
| uniforme | 0.247 | 0.542 | 33 % |
| programa | 0.239 | 0.542 | 33 % |

_Una sola prueba no dice si el motor sirve: eso lo dice el tablero con n ≥ 5._

## Por unidad

| Unidad | P(entra) | Reparto predicho | Reparto real |
|---|---|---|---|
| U1 Hechos estilizados y herramientas matemáticas | 60 % | 29 % | 0 % |
| U2 Modelo de Swan-Solow | 62 % | 30 % | 93 % |
| U3 Swan-Solow: población y crecimiento económico | 75 % | 41 % | 7 % |

## Señales (acierto direccional: la señal movió la unidad hacia su reparto real)

- clase: 1 de 3 unidades
- dijo: 2 de 3 unidades

## Sorpresas

- Unidades con puntos y P(entra) < 30 % o fuera del alcance: ninguna
- Temas sin unidad del programa: ninguno

## Causas probables (reglas fijas, sin LLM)

- profesor: el de la prueba no es el del registro, o no tenia pruebas en el banco
- senal enganosa: clase acerto la direccion en 1 de 3 unidades

## Deriva

- Sin disparadores.

## Dominio

- sin cambios (la ficha no trae el puntaje obtenido por pregunta)
