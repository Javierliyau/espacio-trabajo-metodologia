from pathlib import Path
A = Path("C:/Proyecto Metodologia de estudio/datos/agenda")
def cambia(rel, pares):
    p = A / rel; b = p.read_bytes(); crlf = b.count(b"\r\n") > b.count(b"\n") / 2
    t = b.decode("utf-8").replace("\r\n", "\n")
    for a, n in pares:
        if n in t: print(rel, "ya estaba"); continue
        assert t.count(a) == 1, (rel, t.count(a), a[:50])
        t = t.replace(a, n)
    p.write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8")); print(rel, "ok", "CRLF" if crlf else "LF")
cambia("tarjetas/historia-economica-mundial.md", [
 ("caen 11 % entre 1972 y 1980; o la crisis", "caen 11 % entre 1972 y 1980 (p. 324); o la crisis"),
])
cambia("plan-enero.md", [
 ("No hay de Historia: falta saber qué entra y qué falló.",
  "No hay de Historia: falta saber qué entra y qué falló. **Sí hay 6 tarjetas** (Bretton Woods, comercio y desarrollo, fin de la planificación, China), hechas con las lecturas obligatorias. **Falta bajar las láminas posteriores a la 9B** (América Latina y 1929): es la última que hay guardada."),
 ("y si se rinde en pareja y con apuntes, como la anterior. Muchas gracias.",
  "y si se rinde en pareja y con apuntes, como la anterior. Por último, ¿dónde puedo bajar las láminas posteriores a la de América Latina y la crisis de 1929? Muchas gracias."),
])
cambia("semanas/2026-12-28.md", [
 ("que están listos en `plan-enero.md` §4\n",
  "que están listos en `plan-enero.md` §4 · **bajar las láminas de Historia posteriores a la 9B** y pasarlas al chat\n"),
])
cambia("README.md", [
 ("| Claude: 1 o 2 después de cada clase |\n",
  "| Claude: 1 o 2 después de cada clase |\n| `tarjetas/reserva/` | Tarjetas que no se programan (Historia, materia de la PEP 1), por si la PEP 2 fuera acumulativa | Claude |\n"),
])
