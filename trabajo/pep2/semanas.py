import re, sys
from pathlib import Path
S = Path(sys.argv[1])
REP = "- [ ] **Varios** ({}): **repaso diario**, {} preguntas a mano. Escribe «repaso» en el chat"
V, M, E, H, P = ("**Varios**", "**Macroeconomía II**", "**Econometría II**", "**Historia Económica Mundial**", "**Política Económica**")
MI = "**Microeconomía II**"; SO = "**Sociología Económica**"
t = lambda r, m, x: f"- [ ] {r} ({m}): {x}"
rep = lambda m=20, n=4: REP.format(m, n)
sim = "`datos/material/{}/2026-12-25-simulacro-pep-2-{}.pdf`".format
D = {
"2027-01-04": ("1 h 20", "La presentación del informe tiene que estar lista hoy, por si faltan expositores.", [
  t(E, 45, f"**simulacro, P1 (series)** con reloj, 28 min, sin apuntes · corregir con la PAUTA (17). {sim('econometria-ii','pfeng')}"),
  t(P, 15, "un ensayo cronometrado de la presentación"), rep()]),
"2027-01-05": ("2 h 10", "", [
  t(E, 80, "**simulacro, P2 a P5** con reloj, 52 min · corregir y anotar lo que quedó bajo 60 % (28)"),
  t(P, 20, "último ensayo; láminas y copia en PDF en el computador y en un pendrive"),
  t(V, 10, "escribirle a Droller por la ayudantía (ver la fila del calendario)"), rep()]),
"2027-01-06": ("2 h 10", "Presentas a las 08:15. La ventana de 11:10 a 15:20 es la mejor de la semana.", [
  t(P, 10, "anotar las observaciones de Salas apenas termine la presentación"),
  t(H, 60, "ver qué falló en la PEP 1 (si ya llegó la corregida) · una respuesta completa con reloj (25) · corregirla"),
  t(E, 40, "rehacer sin mirar lo que salió bajo 60 % en el simulacro. _Si la PEP 2 es el jue 7, esto va primero_"), rep()]),
"2027-01-07": ("30 min", "Clases de 08:15 a 16:40. Es el último día que entra en la PEP 2 de Micro.", [
  t(MI, 10, "anotar hasta dónde llegó la materia y, si se vio algo nuevo, pedir en el chat 2 tarjetas de eso"), rep()]),
"2027-01-08": ("2 h 15", "", [
  t(M, 80, f"**simulacro completo** con reloj, sin apuntes, 3 días antes de la prueba. {sim('macroeconomia-ii','droller')}"),
  t(P, 35, "**Informe 43 · sesión 7** (ver calendario)"), rep()]),
"2027-01-09": ("2 h 35", "", [
  t(M, 70, "corregir el simulacro con la PAUTA (30) · rehacer sin mirar lo que salió bajo 60 % (40)"),
  t(P, 65, "**Informe 43 · sesión 8**: lectura final corrida → **Versión 1**"), rep()]),
"2027-01-10": ("1 h 35", "Víspera de Macro: nada nuevo.", [
  t(M, 45, "de memoria y a mano, 15 min cada una: h/A y y(t) del país en desarrollo · P_A de Schumpeter · s_R de Schumpeter"),
  t(H, 30, "una respuesta con reloj, corregida contra la pauta de su tarjeta"), rep()]),
"2027-01-11": ("1 h 40", "PEP 2 de Macro a las 09:50.", [
  t(MI, 80, f"**simulacro completo** con reloj, desde las 15:00, 3 días antes de la prueba. Empezar por el matemático. {sim('microeconomia-ii','mundaca')}"), rep()]),
"2027-01-12": ("2 h 10", "", [
  t(P, 50, "**Informe 43 · sesión 9**: correcciones, declaración de uso de IA y **subir el PDF hoy**, un día antes del plazo"),
  t(MI, 60, "corregir el simulacro con la PAUTA (25) · rehacer sin mirar lo que salió bajo 60 % (35)"), rep()]),
"2027-01-13": ("2 h", "Plazo del informe 43.", [
  t(MI, 40, "un matemático de oligopolio limpio y de memoria (25) · un comente de colusión con gráfico (15)"),
  t(H, 60, "dos respuestas completas con reloj. _Si la PEP 2 de Econometría es el jue 14, esta hora va a Econometría e Historia pasa al jueves en la tarde_"), rep()]),
"2027-01-14": ("1 h 10", "PEP 2 de Micro a las 13:45.", [
  t(H, 60, "repasar los esqueletos de las respuestas y dejar listos los apuntes, si se permiten"), rep(10, "2")]),
"2027-01-15": ("30 min", "PEP 2 de Historia a las 11:25.", [
  t(V, 30, "decidir los ramos de 2027-1 (ver calendario)")]),
"2027-01-16": ("10 min", "", [
  t(V, 10, "revisar notas: si algún ramo quedó entre 3,0 y 3,9, preparar la suficiencia del 18 al 22-01; si no, libre")]),
"2027-01-17": ("", "", ["- [ ] **Libre**"]),
}
for lunes in ("2027-01-04", "2027-01-11"):
    f = S / f"{lunes}.md"; x = f.read_text(encoding="utf-8")
    for d, (tot, nota, its) in D.items():
        def pon(m):
            q = f"> {nota} Total: **{tot}**.\n\n".replace(">  ", "> ") if tot else ""
            return m.group(1).rstrip("\n") + "\n" + q.join(["", ""]) if False else m.group(1).rstrip("\n") + "\n" + (q if q else "\n") + "\n".join(its) + "\n"
        x = re.sub(rf"(### {d} [^\n]*\n(?:(?!- \[ \] |### ).*\n)*)- \[ \] \n", pon, x)
    x = x.replace("Plan día a día.", "Plan día a día, según `plan-enero.md`.", 1)
    f.write_text(x, encoding="utf-8", newline="\n"); print(lunes, x.count("- [ ] \n"), "huecos")
