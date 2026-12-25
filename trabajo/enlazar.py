from pathlib import Path
A = Path("C:/Proyecto Metodologia de estudio/datos/agenda")
def cambia(f, pares):
    t = (A/f).read_bytes().decode("utf-8")
    for a, b in pares:
        assert t.count(a) == 1, (f, t.count(a), a[:60]); t = t.replace(a, b)
    (A/f).write_bytes(t.encode("utf-8"))
cambia("plan-enero.md", [
 ("Hasta el 15-01 son unas **26 h 40** de estudio en 22 días: repaso diario 5 h · informe 43 5 h · Macro 4 h 45 · Econometría 3 h 30 · Historia 3 h 30 · Micro 3 h 10 · otros 1 h 40.",
  "Hasta el 15-01 son unas **25 h 37** de estudio: repaso diario 5 h · informe 43 5 h 07 · Macro 4 h 10 · Econometría 3 h 30 · Historia 3 h 15 · Micro 2 h 55 · otros 1 h 40. **Cuántas horas necesita cada prueba, el mínimo (⭐) y cómo se calculó: `horas-pep2.md`.**"),
 ("Macro (2, 3 y 4-01: rehacer la PEP 1 y los tres controles, porque Droller repite sus preguntas; `material/macroeconomia-ii/2026-12-25-feedback-pep-1.md`)",
  "Macro (2, 3 y 4-01: la ayudantía 5 de Schumpeter y el Control 3, que son lo más probable según `material/macroeconomia-ii/2026-12-25-prediccion-pep-2-provisional.md`)"),
])
t = (A/"README.md").read_bytes().decode("utf-8"); nl = "\r\n" if "\r\n" in t else "\n"
l = next(x for x in t.split(nl) if x.startswith("| `plan-enero.md`"))
t = t.replace(l, l + nl + "| `horas-pep2.md` | Cuántas horas necesita cada PEP 2, el mínimo (⭐ en las semanas) y cómo se calculó | Claude, al llegar una nota, una fecha o un simulacro |")
(A/"README.md").write_bytes(t.encode("utf-8")); print("ok")
