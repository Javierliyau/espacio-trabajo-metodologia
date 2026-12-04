import re, sys
B = "C:/Proyecto Metodologia de estudio/datos/"
def edit(path, pairs, mode="line"):
    p = B + path
    t = open(p, encoding="utf-8").read()
    for old, new in pairs:
        if mode == "line":
            # replace the whole line that starts with `old`
            lines = t.split("\n"); hits = [i for i,l in enumerate(lines) if l.startswith(old)]
            assert len(hits) == 1, (path, old, hits)
            if new.startswith("+APPEND+"):
                lines[hits[0]] = lines[hits[0]] + new[8:]
            elif new.startswith("+AFTER+"):
                lines.insert(hits[0]+1, new[7:])
            else:
                lines[hits[0]] = new
            t = "\n".join(lines)
        else:
            assert t.count(old) == 1, (path, old, t.count(old)); t = t.replace(old, new)
    open(p, "w", encoding="utf-8").write(t)

# --- semana 30-11 ---
edit("agenda/semanas/2026-11-30.md", [
 ("- [ ] **Informe I5**", "- [~] **Informe I5** → no se hizo. Perspectivas, Panel2026 y SolowInversa ya están calculadas en la copia propuesta del 19-11: se revisan en **I-A (sáb 5) e I-B (dom 6)** (`agenda/plan-diciembre.md` §8 bis, rehecho el 4-12)"),
 ("- [~] **PE-4** (unidad D) → **mar 8**", "- [~] **PE-4** (unidad D) → **dom 13** (4-12: en la semana del 7 había quedado sin día; el dom 13 se libera al mover I7)"),
 ("- [ ] *Informe extra X1*", "- [ ] **Informe I-A** (75, tarde, en `C:\Proyecto Informe PIB Tendencial` con `/retomar informe-43`; reemplaza a X1): **revisión conjunta, pasos 1-5** (`trabajo/revision-conjunta-2026-11-19.md`): contestar la pregunta pendiente (si las filas 52-53 de Calculo dan 0, qué asegura y qué no), revisar los controles y **aceptar o cambiar las 10 decisiones con una línea de por qué**. Destraba todo lo demás. Día completo ≈ 4 h 15. Si se activa el comodín C-E2, I-A pasa al dom 6, antes de I-B (`agenda/plan-diciembre.md` §8 bis)"),
 ("- [ ] **Historia, 20:00: intercambio", "+AFTER+- [ ] **Informe I-B** (75, tarde, con un descanso después del ensayo): **columna G** (las 16 cifras contra el PDF) y chequeo de comprensión · decidir: **adoptar la copia propuesta como tu libro** (recomendado: rehacerla costaría ~10 h) · formato del erizo · umbral de H3 anclado a un programa de la Ley de Presupuestos · cómo explicar que en 2022-26 las cuatro revisiones fueron al alza · mandar los 3 mensajes viejos (Alex, Droller y las URL del BCCh; 10). Día completo ≈ 3 h 45 (`agenda/plan-diciembre.md` §8 bis)"),
])

# --- semana 07-12 ---
edit("agenda/semanas/2026-12-07.md", [
 ("- [~] **PE-4** → **sáb 12**", "- [~] **PE-4** → **dom 13** (4-12: el sáb 12 no la tenía y había quedado sin día; el dom 13 se libera al mover I7)"),
 ("- [ ] **Micro · Control 2, D−1 = O3**", "+APPEND+ · **+10 (agregado 4-12): Cournot con costos distintos (c₁ ≠ c₂), una vez en blanco** (M-e, 35 % de probabilidad; ningún otro bloque lo practica). Si O1-O2 no dejaron 🔴, cabe en los mismos 30"),
 ("- [ ] **CONTROL 2 DE MICRO (13:45)**", "+APPEND+ · **Meta: 5,0 a 5,8** (4-12)"),
 ("- [ ] **Informe I6**", "- [ ] **Informe I-D** (60, 16:00-17:00; era I6 de 90): **revisar el borrador de 4.1** que Claude deja antes entre ⟦ ⟧ (H3 ya está en la copia propuesta y su umbral se decide el dom 6). Si el ensayo de Macro sale bajo, se corre al vie 18 sin deuda (`agenda/plan-diciembre.md` §8 bis)"),
 ("- [ ] **Informe I7**", "- [~] **Informe I7** → **vie 18** como I8 (4-12: el dom 13 es víspera de Macro y queda liviano)\n- [ ] **PE-4** (55, viene del mar 8): **unidad D** · social, crecimiento y lo que solo va por ppt: CASEN 2024 (#13) + CNP cap. 1 (#14) + ppt de las materias 11, 13 y 15. Pretest → ficha solo en lo fallado → puntaje (`agenda/plan-diciembre.md` §4). Total del dom ≈ 2 h"),
])

# --- calendario ---
edit("agenda/calendario.md", [("| 2026-12-10 | 13:45 | Microeconomía II | **CONTROL 2**", "| 2026-12-10 | 13:45 | Microeconomía II | **CONTROL 2 · meta 5,0-5,8 (4-12)**")], mode="str")

# --- prediccion micro ---
edit("material/microeconomia-ii/2026-12-03-prediccion-control-2-mundaca.md", [
 ("**Peso:** ~15 %", "+AFTER+\n**Meta (4-12): 5,0 a 5,8.** Sale de tres cosas: un alcance de una clase y media con techo de dificultad dicho por el profesor, el formato conocido y el 5,2 del Control 1. Se llega haciendo O1, O2 y O3 (con los +10 de Cournot con c₁ ≠ c₂) y **ordenando por puntaje** al entrar. El riesgo es el tiempo, no la materia. Peso real: un 4,0 en vez de un 5,5 mueve la nota final ~0,2."),
])
print("ok")
