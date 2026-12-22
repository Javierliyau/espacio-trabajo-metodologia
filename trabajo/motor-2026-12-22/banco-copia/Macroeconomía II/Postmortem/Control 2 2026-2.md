# Postmortem · Control 2 2026-2 · Macroeconomía II

- **Registro evaluado:** `20261029-100429-control-2` (emitido 2026-10-29T10:04:29, modelo v1.0). Fecha real de la prueba: 2026-11-02.
- **Alcance predicho:** U6. Puntos reales fuera de él: 0 %.
- Se evalúa la predicción tal como quedó congelada; las líneas base usan las mismas pruebas que ella.

**Resolución corregida** el 2026-11-04: Gemini asignó temas de Solow (U2) a 4 preguntas de Romer; se corrigieron a mano los temas de la ficha (todas U6). Valores originales, que siguen en `Resueltas/`: Brier 0.000, cuad 0.302, reparto real {'U6': 0.6111, 'U2': 0.3889}.

| Modelo | Brier (P entra) | Cuad (reparto) | Top-1 |
|---|---|---|---|
| **motor** | 0.000 | 0.000 | 100 % |
| frecuente | 0.250 | 0.000 | 100 % |
| ultima_prueba | 0.250 | 0.000 | 100 % |
| uniforme | 0.000 | 0.000 | 100 % |
| programa | 0.000 | 0.000 | 100 % |

_Una sola prueba no dice si el motor sirve: eso lo dice el tablero con n ≥ 5._

## Por unidad

| Unidad | P(entra) | Reparto predicho | Reparto real |
|---|---|---|---|
| U6 Ideas y crecimiento económico (Romer) | 100 % | 100 % | 100 % |

## Señales (acierto direccional: la señal movió la unidad hacia su reparto real)

- Ninguna señal movió el reparto.

## Sorpresas

- Unidades con puntos y P(entra) < 30 % o fuera del alcance: ninguna
- Temas sin unidad del programa: ninguno

## Causas probables (reglas fijas, sin LLM)

- profesor: el de la prueba no es el del registro, o no tenia pruebas en el banco

## Deriva

- Sin disparadores.

## Dominio

- sin cambios (la ficha no trae el puntaje obtenido por pregunta)
