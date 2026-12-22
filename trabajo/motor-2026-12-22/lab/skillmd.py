import pathlib,sys
src=pathlib.Path(r"C:/Users/javie/.claude/skills/banco-evaluaciones/SKILL.md"); t=src.read_bytes().decode("utf-8").replace("\r\n","\n")
def c(a,b):
    global t; assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
c('[--retractado] [--formato-peso 2]]`','[--retractado] [--formato-peso 2]] [--practica "U1=0.3,U2=0.7"] [--ya-evaluada U1,U2]`')
c("""- **`motor ciclo`** (~5 s): walk-forward""","""- **Fase 9 (22-12-2026), modelo v2.0:** detalle y mediciones en `datos/motor-predicciones/fase9-motor-v2.md` del PROYECTO.
  Agrega tres piezas, medidas en el banco:
  - **Prueba homóloga:** la misma prueba (tipo y número) de semestres anteriores. El informe abre con sus preguntas: es lo
    primero que hay que practicar.
  - **Posición en el programa:** qué parte de la materia suele estar pasada al llegar a cada prueba. Solo actúa si el
    alcance no se conoce: si se conoce, pasa `--alcance`, que siempre rinde más.
  - **Materia ya evaluada:** pesa 0,6 frente a la nueva. Se detecta con las pruebas del semestre que estén en el banco;
    si falta alguna, `--ya-evaluada U1,U2` (o `--ya-evaluada ""` si la prueba es acumulativa pareja).
  - `--practica "U3=0.5,U4=0.5"`: reparto de puntos de una prueba de práctica **oficial del profesor**. Se mezcla mitad y
    mitad. Sale de cursos extranjeros, no del banco: avísalo. El simulacro del ayudante sigue yendo en `--ayudante`.
  - Con `BANCO_DIR` definido (copia de prueba) ya no se sincroniza con los proyectos.
- **`motor ciclo`** (~15 s): walk-forward""")
c("""baja el Brier medio con el IC 90 % pareado entero bajo 0, no empeora el cuad y n ≥ 5. Platt""","""baja el Brier medio con el IC 96 % pareado entero bajo 0 y no empeora el cuad. Solo se decide en tamaños fijos (n = 12, 18,
  25 y después cada 6 pruebas) y cada retador gasta una sola mirada por tamaño: mirar en cada prueba nueva inventaba
  ganadores (21,6 % en simulación; así, 6,8 %). Platt""")
pathlib.Path("SKILL.nuevo.md").write_bytes(t.replace("\n","\r\n").encode("utf-8")); print("ok",len(t))
