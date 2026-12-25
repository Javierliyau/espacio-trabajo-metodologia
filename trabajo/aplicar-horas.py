"""Cambia en las semanas solo las líneas elegidas; exige que cada texto viejo aparezca una vez y respeta los finales de línea."""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
S = Path("C:/Proyecto Metodologia de estudio/datos/agenda/semanas")
N = "⭐ "
C = {"2026-12-28.md": [
 ("- [ ] **11:30-12:00** · **Macroeconomía II** (30): rehacer a libro cerrado las preguntas 3 a 6 de la PEP 1 (`datos/material/macroeconomia-ii/2026-11-09-pep-1-droller-enunciado.pdf`) y comparar con `2026-12-25-feedback-pep-1.md` §3. **Droller repite sus preguntas**",
  f"- [ ] **11:30-12:00** · **Macroeconomía II** (30): {N}a libro cerrado, la **ayudantía 5 (Schumpeter), preguntas 1 a 7** (`datos/material/macroeconomia-ii/2026-12-03-ayudantia-5-schumpeter.pdf`), y corregir con `2026-12-03-ayudantia-5-pauta-oficial.pdf`. **Es el tema más probable de la PEP 2**"),
 ("(30): rehacer a libro cerrado el **Control 3**", f"(30): {N}rehacer a libro cerrado el **Control 3**"),
 ],
 "2027-01-04.md": [
 ("(45): **simulacro, P1 (series)**", f"(45): {N}**simulacro, P1 (series)**"),
 ("(30): rehacer a libro cerrado los **Controles 1 y 2** (`datos/material/macroeconomia-ii/2026-12-04-correccion-controles-1-2.md`): lo que falló en el Control 1 primero (¿cambia la tasa o solo el nivel?)",
  f"(30): {N}a libro cerrado, la **ayudantía 5, preguntas 8 a 11**: probabilidad de innovar, crecimiento esperado, cuándo crece a tasa constante y la condición de arbitraje término por término. Corregir con la pauta oficial"),
 ("(80): **simulacro, P2 a P5**", f"(80): {N}**simulacro, P2 a P5**"),
 ("(60): ver qué falló en la PEP 1", f"(60): {N}ver qué falló en la PEP 1"),
 ("pedir en el chat 2 tarjetas de eso", "pedir en el chat 2 tarjetas de eso · escribir también «actualiza la predicción de Macro y Micro»"),
 ("quedan dudas. _Si no", "quedan dudas. _Si no"),
 ("Total: **2 h**.", "Total: **1 h 50**."),
 ("- [ ] **08:15-09:35** · **Macroeconomía II** (80): **simulacro completo** con reloj, sin apuntes, 3 días antes de la prueba.",
  "- [ ] **08:15-09:25** · **Macroeconomía II** (70): **simulacro completo, menos la pregunta 4**, con reloj, sin apuntes, 3 días antes de la prueba."),
 ("Total: **1 h 55**.", "Total: **1 h 45**."),
 ("- [ ] **09:30-10:40** · **Macroeconomía II** (70): corregir el simulacro con la PAUTA (30) · rehacer sin mirar lo que salió bajo 60 % (40)",
  "- [ ] **09:30-10:30** · **Macroeconomía II** (60): corregir el simulacro con la PAUTA (25) · rehacer sin mirar lo que salió bajo 60 % (35)"),
 ("Víspera de Macro: nada nuevo. Total: **1 h 35**.", "Víspera de Macro: nada nuevo. Total: **1 h 20**."),
 ("- [ ] **09:30-10:15** · **Macroeconomía II** (45): de memoria y a mano, 15 min cada una: h/A y y(t) del país en desarrollo · P_A de Schumpeter · s_R de Schumpeter",
  "- [ ] **09:30-10:00** · **Macroeconomía II** (30): de memoria y a mano, 15 min cada una: h/A y y(t) del país en desarrollo · arbitraje, P_A y crecimiento esperado de Schumpeter. _Solo si se pasó Ramsey: 15 min más, hasta las 10:15_"),
 ],
 "2027-01-11.md": [
 ("(80): **simulacro completo** con reloj", f"(80): {N}**simulacro completo** con reloj"),
 ("(60): corregir el simulacro con la PAUTA (25)", f"(60): {N}corregir el simulacro con la PAUTA (25)"),
 ("Total: **2 h**.", "Total: **1 h 45**."),
 ("- [ ] **11:25-12:05** · **Microeconomía II** (40): un matemático de oligopolio limpio y de memoria (25) · un comente de colusión con gráfico (15)",
  "- [ ] **11:25-11:50** · **Microeconomía II** (25): rehacer limpio y de memoria lo que peor salió en el simulacro. _Si salió todo bien, un comente de colusión con gráfico (15)_"),
 ("Total: **1 h 10**.", "Total: **55 min**."),
 ("- [ ] **17:45-18:45** · **Historia Económica Mundial** (60): repasar", f"- [ ] **17:45-18:30** · **Historia Económica Mundial** (45): {N}repasar"),
 ]}
C["2027-01-04.md"] = [c for c in C["2027-01-04.md"] if c[0] != c[1]]
out, mal = {}, []
for f, cs in C.items():
    t = (S/f).read_bytes().decode("utf-8")
    for a, b in cs:
        if t.count(a) != 1: mal.append((f, t.count(a), a[:90])); continue
        t = t.replace(a, b)
    out[f] = t
print("problemas:", mal or "ninguno")
if not mal and "--escribir" in sys.argv:
    for f, t in out.items(): (S/f).write_bytes(t.encode("utf-8"))
    print("escrito")
