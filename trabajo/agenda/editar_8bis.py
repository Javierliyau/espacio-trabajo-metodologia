p = "C:/Proyecto Metodologia de estudio/datos/agenda/plan-diciembre.md"
t = open(p, encoding="utf-8").read()
i = t.index("**Fijas:**", t.index("## 8 bis."))
j = t.index("\n", t.index("**Costo:**", i))
new = r"""**Rehecho el vie 4-12.** Ni I4 ni I5 se hicieron. Hasta hoy el informe va al ~40-45 % y unas 20-25 h atrasado, con ninguna sección redactada. La revisión conjunta quedó en el paso 1 de 5 (sesión del 30-11). **El cambio de fondo:** Claude hace los borradores entre ⟦ ⟧ fuera de tu tiempo, y tus sesiones son para **decidir, chequear y revisar**, no para escribir desde cero. El camino esencial hasta la entrega suma **~24 h**: 3 h 30 antes de las PEP, 6 h en la semana del 18, 9 h 30 en la marcha blanca y 5 h en enero.

**Fijas:**

| Sesión | Día y hora | Min | Qué | Queda listo |
|---|---|---|---|---|
| I-A | sáb 5, tarde | 75 | revisión conjunta, pasos 1-5: la pregunta de las filas 52-53, los controles y las 10 decisiones con una línea de por qué | decisiones en V |
| I-B | dom 6, tarde | 75 | columna G (16 cifras contra el PDF) y chequeo de comprensión · adoptar la copia propuesta como libro · erizo · umbral de H3 (Ley de Presupuestos) · revisiones al alza de 2022-26 · 3 mensajes viejos (Alex, Droller, URL del BCCh) | cálculos en V: se puede escribir |
| — | lun 7-vie 11 | 0 | Claude deja los borradores de 4.1 y 4.2 entre ⟦ ⟧ (en el proyecto del informe) | — |
| I-D | sáb 12, 16:00-17:00 | 60 | revisar 4.1 | 4.1 |
| I8 | vie 18, 10:00-12:00 | 120 | revisar 4.2 y 5.1 (Claude deja 5.1 y 5.2 entre el 12 y el 17) | 4.2 y 5.1 |
| I9 | sáb 19, 10:00-12:00 | 120 | revisar 5.2 · procesar el buzón (13 entradas `nuevo`, 30) | 5.2 |
| I10 | dom 20, 10:00-12:00 | 120 | fichas del capítulo de Salas y del CFA 2020 · armar el avance con 4.1-5.2 | **avance** |
| — | lun 21 | — | entrega del avance (formato por confirmar con Salas) | — |
| I11 | sáb 26 | 120 | §6 Discusión, parte 1 (Frankel, CFA, Salas) | — |
| I12 | dom 27 | 120 | §6, parte 2 (los quiebres) · revisar §2 y §3 | §6 |
| I13 | lun 28 | 120 | §1 Introducción | §1 |
| I14 | mar 29 | 120 | §7 Conclusiones y resumen | §7 |
| I15 | mié 30 | 90 | lectura corrida | **versión 1** |
| I16 | lun 4-01 | 120 | anexos A y B | — |
| I17 | mar 5-01 | 120 | anexo C · pasar las citas de C a V | — |
| I18 | mié 6-01 | 60 | formato final | **lista para entregar** |

Libres de informe: vie 4, lun 7 a vie 11 (PEP), dom 13 (víspera de Macro), lun 14 a jue 17 (PEP), lun 21 a mié 23 (Sociología), jue 24, vie 25, jue 31 y del vie 1 al dom 3 de enero. Del 7 al 15 de enero quedan las PEP 2 (Macro el 11, Micro el 14 e Historia el 15).

**Extras (solo si vas atrasado con el informe):**

| Extra | Día | Min | Se usa si | Qué |
|---|---|---|---|---|
| X2 | jue 17, tarde (después de la PEP de Micro) | 60 | I-A, I-B o I-D quedaron a medias | terminar lo que faltó |
| X3 | sáb 2-01 | 120 | la versión 1 no quedó el 30-12 | terminar lo que faltó |

**Reglas:**
- **Con informe, ningún día pasa de ~4 h 20 de trabajo** (estudio + informe, sin contar clases). El día más alto es el sáb 5 (~4 h 15).
- **Las PEP van primero hasta el jue 17**, y Sociología hasta el mié 23. Si una prueba cae en el día de una sesión, la sesión pasa al siguiente día libre sin deuda.
- **Fecha de entrega:** el calendario dice **mié 13-01** (dato del 30-11), pero el calendario del informe dice 18-24 ene. Rige la más temprana: por eso I18 cierra el 6-01, antes de las PEP 2. Si Salas confirma 18-24 ene, I16-I18 pasan a la semana del 18 y la del 11 queda solo para las PEP 2.
- **Si falta tiempo, se corta en este orden:** H2, el método 2 de Solow y las columnas CNEP ajustadas.
- En I-A, ajustar el calendario del informe a estas fechas (en su propio proyecto).

**Costo:** ~24 h de informe del 5-12 al 6-01 (3 h 30 antes de las PEP), hasta 27 h con los extras. Va aparte de las ~30-35 h de estudio de las PEP."""
t = t[:i] + new + t[j:]
open(p, "w", encoding="utf-8").write(t)
print("ok")
