import sys
from pathlib import Path
A = Path(sys.argv[1]); f = A / "semanas/2026-12-28.md"; x = f.read_text(encoding="utf-8")
cal = {}
for l in (A / "calendario.md").read_text(encoding="utf-8").splitlines():
    c = [p.strip() for p in l.split("|")]
    if len(c) > 4 and c[3] == "Política Económica" and "Informe 43 · sesión" in c[4]: cal[c[1]] = c[4]
rep = "- [ ] **Varios** (15): **repaso diario**, 3 preguntas a mano. Escribe «repaso» en el chat. _Día malo: una sola pregunta (5 min)_"
extra = {
 "2026-12-28": ["- [ ] **Sociología Económica** (5): pedirle a Ana el visto bueno del PPT de Bauman. **Ya está hecho; falta mandarlo antes del 6-01** (hasta +0,5 a la nota más baja)",
                "- [ ] **Varios** (10): mandar los mensajes a Econometría, Historia y Macro que están listos en `plan-enero.md` §4"],
 "2026-12-30": ["- [ ] **Sociología Económica** (5): mandar el PPT de Bauman al profesor, texto listo en `plan-enero.md` §4"],
}
tot = {"2026-12-28": "1 h 25", "2026-12-29": "1 h", "2026-12-30": "1 h 10", "2026-12-31": "15 min", "2027-01-02": "1 h 05", "2027-01-03": "45 min"}
mins = {"2026-12-28": 55, "2026-12-29": 45, "2026-12-30": 50, "2027-01-02": 50, "2027-01-03": 30}
partes = x.split("\n### "); sal = [partes[0]]
for p in partes[1:]:
    d = p[:10]; ls = []; pe = False
    for l in p.split("\n"):
        if l.startswith("**Fecha:** Política Económica: **Informe 43"):
            if d in cal: ls.append("**Fecha:** Política Económica: " + cal[d]); pe = True
            continue
        if l.startswith("> ") and "Total:" in l and d in tot:
            hob = " (+ hobby, opcional)" if "hobby" in l else ""
            pre = "Marcha blanca: ~1 h al día; hoy algo más por los mensajes. " if d == "2026-12-28" else "El lun 4 empieza el período de PEP 2. " if d == "2027-01-03" else ""
            ls.append(f"> {pre}Total: **{tot[d]}** de estudio{hob}."); continue
        if l.startswith("- [ ] **Política Económica**"):
            if d in cal: ls.append(f"- [ ] **Política Económica** ({mins[d]}): " + cal[d].split(" (", 1)[0].replace("**", "") .join(["**", "**"]) + " (detalle arriba)")
            ls += extra.get(d, []) + [rep]; continue
        ls.append(l)
    sal.append("\n".join(ls))
f.write_text("\n### ".join(sal), encoding="utf-8", newline="\n")
