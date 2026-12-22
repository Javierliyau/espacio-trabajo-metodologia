# Paso final sobre el banco real. Se detiene al primer error.
set -e
T="C:/Espacio de trabajo Metodologia de estudio/trabajo/motor-2026-12-22"; S="C:/Users/javie/.claude/skills/banco-evaluaciones"
PY="C:/Users/javie/AppData/Local/Python/pythoncore-3.14-64/python.exe"; unset BANCO_DIR; cd "$T"
for f in motor.py banco.py campeon.json; do cmp "$S/scripts/$f" "respaldo/scripts/$f"; done; cmp "$S/SKILL.md" respaldo/SKILL.md
test ! -e "$S/scripts/versiones/v2.0.json"
cp lab/scripts/motor.py lab/scripts/banco.py "$S/scripts/"; cp lab/scripts/versiones/v2.0.json "$S/scripts/versiones/"; cp lab/SKILL.nuevo.md "$S/SKILL.md"
"$PY" -X utf8 "$S/scripts/banco.py" corregir microeconomia-ii/s-f-x-pep-1-sin-profesor parcial=si | tail -3
"$PY" -X utf8 - <<'P'
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,r"C:/Users/javie/.claude/skills/banco-evaluaciones/scripts")
import motor as M, json
ind=None
f=M.dir_motor("Mate 2")/"items.json"; d=M.leer(f); k=next(i for i in d["evaluaciones"] if "2024-2-control-1" in i)
for it in d["evaluaciones"][k]["items"]:
    if str(it["n"])=="3": print("antes",it["unidades"]); it["unidades_manual"]={"U2":1.0}
M.escribir(f,d)
for r in ("Econometría II","Macroeconomía II","Mate 2","Microeconomía II","Política Económica"):
    ramo,ind=M.resolver_ramo(r); x=M.construir_items(ramo,ind,M.leer_temario(ramo)); print(r,len(x[0]["evaluaciones"]),"temas sin unidad:",x[1])
P
