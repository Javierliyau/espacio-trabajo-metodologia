# Desempeño del motor de predicción

Actualizado 2026-12-22 08:52 · campeón **v2.0** · Platt: no (hace falta ≥ 50 pronósticos prospectivos y pasar la compuerta)

Toda cifra va con su n y su IC 90 %. Brier: menor es mejor (0,25 = decir 50 % siempre). Reglas: `datos/motor-predicciones/fase5-diseno.md` (proyecto de metodología).

## Macroeconomía II — predicciones prospectivas resueltas (n = 2)

Vencidas sin resolver: PEP 1 (2026-12-14)

| Prueba | Fecha | Motor | Frecuente | Última | Uniforme | Programa | Cuad motor | Media acumulada [IC 90 %] |
|---|---|---|---|---|---|---|---|---|
| Control 1 2026-2 | 2026-10-26 | 0.189 | 0.250 | 0.250 | 0.247 | 0.239 | 0.601 | 0.189 — `████████` |
| Control 2 2026-2 | 2026-11-02 | 0.000 | 0.250 | 0.250 | 0.000 | 0.000 | 0.000 | 0.094 [0.000, 0.189] `████` |

_Control 1 2026-2: corregida el 2026-11-07 (Ficha reconstruida de memoria reemplazada por el texto oficial de la pauta (7-11)). Original: Brier 0.356, cuad 0.740._

_Control 2 2026-2: corregida el 2026-11-04 (Gemini asignó temas de Solow (U2) a 4 preguntas de Romer; se corrigieron a mano los temas de la ficha (todas U6).). Original: Brier 0.000, cuad 0.302._

**Veredicto: sin evidencia todavía** (n = 2 < 12 resoluciones prospectivas).

## Mate 2 — predicciones prospectivas resueltas (n = 0)

Vencidas sin resolver: PEP 1 (2026-11-09)

Todavía ninguna. **Veredicto: sin evidencia todavía.**

## Microeconomía II — predicciones prospectivas resueltas (n = 1)

Vencidas sin resolver: PEP 1 (2026-11-12)

| Prueba | Fecha | Motor | Frecuente | Última | Uniforme | Programa | Cuad motor | Media acumulada [IC 90 %] |
|---|---|---|---|---|---|---|---|---|
| Control 1 2026-2 | 2026-10-22 | 0.312 | 0.224 | 0.229 | 0.325 | 0.324 | 0.200 | 0.312 — `████████████` |

_Control 1 2026-2: corregida el 2026-11-01 (La ficha era una reconstrucción de memoria e incompleta; se reemplazó por el original corregido (fotos, 7 preguntas, 60 puntos).). Original: Brier 0.477, cuad 0.489._

**Veredicto: sin evidencia todavía** (n = 1 < 12 resoluciones prospectivas).

## Política Económica — predicciones prospectivas resueltas (n = 0)

Todavía ninguna. **Veredicto: sin evidencia todavía.**

## Todos los ramos

**Veredicto: sin evidencia todavía** (n = 3 < 12 resoluciones prospectivas).

## Calibración de P(entra) (pronósticos prospectivos)

| Intervalo | n | Pronóstico medio | Observado | Consistencia 5-95 % |
|---|---|---|---|---|
| 0.6-0.8 | 4 | 68 % | 75 % | 25-100 % |
| 0.8-1.0 | 3 | 97 % | 67 % | 67-100 % |

## Predicciones manuales (por pregunta candidata)

No se comparan con el motor: miden otra cosa (pregunta, no unidad). La plana usa la tasa real, que solo se conoce después. «Encogida» es la misma predicción ×0,5 hacia su media (M7).

| Ramo | Prueba | Bloque | n | Aciertos | Brier | Plana | Encogida |
|---|---|---|---|---|---|---|---|
| Macroeconomía II | Control 2 2026-2 (retroactiva) | ideas | 4 | 0 | 0.142 | 0.000 | 0.137 |
| Macroeconomía II | Control 2 2026-2 (retroactiva) | romer | 5 | 1 | 0.174 | 0.160 | 0.170 |
| Macroeconomía II | Control 2 2026-2 (retroactiva) | numericos | 2 | 0 | 0.003 | 0.000 | 0.003 |
| Macroeconomía II | Control 2 2026-2 (retroactiva) | **total** | 11 | 1 | 0.131 | 0.083 | 0.119 |
| Microeconomía II | Control 1 2026-2 (retroactiva) | comentes | 12 | 1 | 0.157 | 0.076 | 0.142 |
| Microeconomía II | Control 1 2026-2 (retroactiva) | desarrollos | 6 | 2 | 0.193 | 0.222 | 0.200 |
| Microeconomía II | Control 1 2026-2 (retroactiva) | matemático | 5 | 2 | 0.048 | 0.240 | 0.122 |
| Microeconomía II | Control 1 2026-2 (retroactiva) | **total** | 23 | 5 | 0.143 | 0.170 | 0.156 |
| Microeconomía II | Control 2 2026-2 | comentes | 8 | 3 | 0.199 | 0.234 | 0.211 |
| Microeconomía II | Control 2 2026-2 | analisis | 5 | 2 | 0.131 | 0.240 | 0.178 |
| Microeconomía II | Control 2 2026-2 | matematico | 7 | 3 | 0.176 | 0.245 | 0.198 |
| Microeconomía II | Control 2 2026-2 | **total** | 20 | 8 | 0.174 | 0.240 | 0.198 |

## Walk-forward del campeón (historia sin señales + prospectivas repetidas)

Último ciclo 2026-12-22 08:51 (ensayo2): Brier medio 0.187 en 25 pruebas, cuad medio 0.147 en 21; 3 prospectivas. Es diagnóstico: la historia ya se usó para diseñar el motor.

## Versiones

| Fecha | De | A | Motivo |
|---|---|---|---|
| 2026-10-04 | — | 1.0 | diseno a priori (Fase 2) |
| 2026-11-01 13:31 | 1.0 | 1.1 | paso la compuerta (correccion de Microeconomía II: Control 1) |
| 2026-12-22 08:51 | 1.1 | 2.0 | paso la compuerta (ensayo) |

| Retador | Estado | Origen | Último resultado contra el campeón |
|---|---|---|---|
| v1.1 | archivado | estructural (Fase 4: alcance por posicion) | ΔBrier +0.0278 IC96 [+0.0034, +0.0516], cuad 0.1565 vs 0.1470, n = 25 (2026-12-22 08:51, contra v2.0): no pasa — el IC 96 % del Brier no queda entero bajo 0; el cuad empeora |
| v1.2 | archivado | deriva en Microeconomía II (formato: 2 preguntas, fuera del rango del profesor (7-9)): vida media a la mitad | ΔBrier +0.0006 IC90 [+0.0000, +0.0018], cuad 0.1781 vs 0.1795, n = 12 (2026-10-22 16:34, contra v1.0): no pasa — el IC 90 % del Brier no queda entero bajo 0 |
| v1.3 | archivado | deriva en Macroeconomía II (profesor nuevo en el ramo (Droller)): vida media a la mitad | ΔBrier +0.0000 IC90 [+0.0000, +0.0000], cuad 0.2380 vs 0.2380, n = 13 (2026-10-29 10:12, contra v1.0): no pasa — el IC 90 % del Brier no queda entero bajo 0 |
| v1.4 | archivado | estructural (fase 8, A): cobertura, una unidad ya usada pesa la mitad en las preguntas siguientes | ΔBrier +0.0265 IC96 [-0.0028, +0.0536], cuad 0.1592 vs 0.1470, n = 25 (2026-12-22 08:51, contra v2.0): no pasa — el IC 96 % del Brier no queda entero bajo 0; el cuad empeora |
| v1.5 | archivado | estructural (fase 8, B): arranque en frio con las plantillas del banco | ΔBrier +0.0255 IC96 [-0.0032, +0.0519], cuad 0.1554 vs 0.1470, n = 25 (2026-12-22 08:51, contra v2.0): no pasa — el IC 96 % del Brier no queda entero bajo 0; el cuad empeora |
| v1.6 | archivado | MAP en rejilla: c0,c1 ×2, vida media ×1, fb ×1 | ΔBrier -0.0045 IC96 [-0.0117, +0.0021], cuad 0.1607 vs 0.1565, n = 25 (2026-12-22 08:51, contra v1.1): no pasa — el IC 96 % del Brier no queda entero bajo 0; el cuad empeora |
| v2.0 | campeon | estructural (fase 9): prueba homologa, prior por posicion y materia ya evaluada | ΔBrier -0.0278 IC96 [-0.0516, -0.0034], cuad 0.1470 vs 0.1565, n = 25 (2026-12-22 08:51, contra v1.1): pasa |
| v2.1 | archivado | MAP en rejilla: c0,c1 ×2, vida media ×1, fb ×1 | ΔBrier -0.0063 IC96 [-0.0141, +0.0007], cuad 0.1511 vs 0.1470, n = 25 (2026-12-22 08:51, contra v2.0): no pasa — el IC 96 % del Brier no queda entero bajo 0; el cuad empeora |
