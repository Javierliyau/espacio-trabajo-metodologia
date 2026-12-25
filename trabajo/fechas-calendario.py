import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
p = Path("C:/Proyecto Metodologia de estudio/datos/agenda/calendario.md")
t = p.read_bytes().decode("utf-8"); L = t.split("\n")
F = "`trabajo/maraton-2026-12-21/50-v7/plan-v7.md` del proyecto del informe · horas puestas el 25-12"
I = [("2026-12-25","—","**Mandar las 5 preguntas a Salas** (2 min): páginas, minutos, formato y hora de entrega, uso de IA. `50-v7/mensaje-salas.md` del proyecto del informe"),
("2026-12-27","10:00","**Informe 43 · sesión 1 (45 min):** decidir los 8 cambios de fondo · filas 1 a 10 del cuaderno"),
("2026-12-28","11:55","**Informe 43 · sesión 2 (20 min):** preguntas con ★ en voz alta, sin mirar la pista"),
("2026-12-29","14:40","**Informe 43 · sesión 3 (15 min):** 3 páginas del DT 543 y ficha propia"),
("2026-12-30","11:25","**Informe 43 · sesión 4 (45 min):** leer el cuerpo de corrido (pp. 2 a 17) y poner ✔ por sección"),
("2027-01-02","10:00","**Informe 43 · sesión 5 (50 min):** láminas + 2 ensayos, el segundo con cronómetro"),
("2027-01-06","09:35","**Informe 43 · sesión 6 (10 min):** anotar las observaciones de Salas apenas termine la clase"),
("2027-01-08","13:15","**Informe 43 · sesión 7 (25 min):** filas 11 a 48 del cuaderno"),
("2027-01-09","11:15","**Informe 43 · sesión 8a (25 min):** leer lo que cambió · completar la declaración de uso de IA"),
("2027-01-12","13:30","**Informe 43 · sesión 8b (30 min):** última lectura del PDF final y **subirlo hoy** (plazo mié 13-01, hora sin confirmar)")]
idx = [i for i,l in enumerate(L) if re.match(r"\| 20\d\d-\d\d-\d\d \| — \| Política Económica \| \*\*Informe 43 · sesión \d \(", l)]
print("filas viejas:", len(idx), idx); assert len(idx) == 9 and idx == list(range(idx[0], idx[0]+9))
nuevas = [f"| {a} | {h} | Política Económica | {e} | pendiente | {F} |" for a,h,e in I]
P = "`datos/carrera/2026-12-21-malla-electivos-minors-y-magister.md`, propuesta de Claude"
nuevas += [f"| 2027-01-25 | 10:00 | Programación | **Parte el plan de verano**: 1 h de lunes a viernes, 5 semanas, hasta el vie 26-02 | por confirmar | {P} |"]
nuevas += [f"| {a} | 10:00 | Programación | Prueba {n} del verano, sin IA: {e} | por confirmar | {P} |" for a,n,e in
 [("2027-01-29",1,"importar y describir una base"),("2027-02-05",2,"PEP 1, ejercicio 1, primera mitad"),("2027-02-12",3,"PEP 1, ejercicio 2"),("2027-02-19",4,"PEP 2, parte I"),("2027-02-26",5,"PEP 2, parte II. **Meta: 5,0**")]]
L[idx[0]:idx[-1]+1] = nuevas
p.write_bytes("\n".join(L).encode("utf-8")); print("calendario:", len(nuevas), "filas nuevas")
