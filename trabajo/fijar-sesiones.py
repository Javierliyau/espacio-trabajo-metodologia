"""Escribe las sesiones con hora en semanas/*.md. Sin argumentos solo comprueba; con --escribir guarda."""
import sys, re, datetime as dt
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
A = Path("C:/Proyecto Metodologia de estudio/datos/agenda")
sys.path.insert(0, str(A)); import agenda
ESCRIBIR = "--escribir" in sys.argv
REP = "**repaso diario**, {}. Escribe «repaso» en el chat"
MALO = ". _Día malo: una sola pregunta (5 min)_"
R3 = REP.format("2 o 3 preguntas a mano") + MALO
R4 = REP.format("4 preguntas a mano")
INF = "Informe 43 (plan v7)"
H = "hobby"   # no cuenta como estudio
DESC = ("- [ ] **Descanso protegido:** moverse 20-30 min sin celular · cierre de 2 min (plan marcado, primer paso de "
        "mañana, culpa 0-10) · después, nada de estudio")
M = "datos/material/"
# día: (nota, [(inicio, fin, ramo, texto, tipo)], [líneas '- [~]' que se conservan])
D = {
"2026-12-25": ("Libre, salvo un mensaje de 2 minutos.", [
  ("", "2", "Política Económica", "mandar las 5 preguntas a Salas (contesta lento en las fiestas y de eso depende el largo del informe): `C:/Proyecto Informe PIB Tendencial/trabajo/maraton-2026-12-21/50-v7/mensaje-salas.md`", ""),
  ("", "", "Libre", "(Navidad, 2.º día del bloque libre)", "libre")], []),
"2026-12-26": ("Nada de estudio. La sesión de Emprendimiento vuelve al sábado, como dice el calendario de ese proyecto. _Si prefieres descansar del todo, pasa al mar 29 a las 15:00._", [
  ("09:30", "09:55", "Emprendimiento", "leer `02-metodo.md` (20) y `trabajo/noche-2026-12-24/para-el-sabado.md` (5)", H),
  ("10:00", "11:30", "Emprendimiento", "sesión de perfil del fundador con Claude, en `C:/Proyecto Emprendimiento Chile` con `/retomar emprende`", H),
  ("11:40", "12:10", "Emprendimiento", "elegir 2 sectores y 1 de reserva", H)], []),
"2026-12-27": ("", [
  ("10:00", "10:45", "Política Económica", f"**{INF} · sesión 1**: decidir los 8 cambios de fondo (20) · marcar las filas 1 a 10 del cuaderno, abriendo el PDF original en al menos 3 (25)", "")],
  ["- [~] Barrido del domingo → lo reemplaza el **repaso diario** automático, desde el lun 28-12 (`repaso.py`)"]),
"2026-12-28": ("Marcha blanca. Todo seguido después de clases y en un lugar donde puedas hablar en voz alta.", [
  ("11:20", "11:35", "Varios", "mandar los mensajes listos en `plan-enero.md` §4: Ana (visto bueno del PPT), Econometría (fecha de la PEP 2), Historia y Macro · preguntar el plazo, la extensión y el destinatario de la minuta del Taller · **bajar las láminas de Historia posteriores a la 9B** y pasarlas al chat", ""),
  ("11:35", "11:50", "Varios", R3, ""),
  ("11:55", "12:15", "Política Económica", f"**{INF} · sesión 2**: responder en voz alta las preguntas con ★ de `preguntas-defensa-v7.md`, sin mirar la pista. _Es la que menos conviene saltarse_", ""),
  ("15:00", "15:20", "Emprendimiento", "cierre de la Fase 0 (`/revision`)", H)], []),
"2026-12-29": ("Econometría entra aquí porque la PEP 2 vale 40 % y podría caer el jue 7-01.", [
  ("13:30", "14:15", "Econometría II", "**hoja única de repaso** de todo el semestre (respuesta binaria, scoring, DiD y panel, series de tiempo): primero de memoria (25), después completarla con los apuntes en otro color (20). Lo que quede en otro color es lo que hay que estudiar", ""),
  ("14:20", "14:35", "Varios", R3, ""),
  ("14:40", "14:55", "Política Económica", f"**{INF} · sesión 3**: leer 3 páginas del DT 543 y hacer tu ficha (`08-guia-dt543.md`)", "")], []),
"2026-12-30": ("La ventana de 11:10 a 15:20 es la mejor de la semana.", [
  ("11:25", "12:10", "Política Económica", f"**{INF} · sesión 4**: leer el cuerpo de corrido con lápiz (pp. 2 a 17) y poner ✔ por sección en `entrega/aprobacion.md`", ""),
  ("12:15", "12:30", "Varios", R3, ""),
  ("12:30", "12:45", "Sociología Económica", "comprobar en el libro las 2 citas pendientes y **mandar el PPT de Bauman** al profesor (texto listo en `plan-enero.md` §4). Vale hasta +0,5 en la nota más baja", ""),
  ("14:30", "14:35", "Emprendimiento", "corrida 3 del motor, solo si quedó algo débil", H)], []),
"2026-12-31": ("Mañana telemática y tarde suspendida.", [
  ("12:50", "13:05", "Varios", R3, ""),
  ("13:05", "13:35", "Taller de Comunicación", "**minuta en pareja**: ver en la grabación del 24-12 qué piden, elegir **un** tema y repartir el trabajo. _Reserva provisoria: el plazo no se conoce. Si es antes, se adelanta_", "")], []),
"2027-01-01": ("", [("", "", "Libre", "(Año Nuevo)", "libre")], []),
"2027-01-02": ("", [
  ("10:00", "11:00", "Política Económica", f"**{INF} · sesión 5**: marcar las filas 11, 12, 17, 20, 24, 27, 29 y 31 del cuaderno, que salen en las láminas (10) · mirar las láminas (15) · primer ensayo (15) · segundo ensayo con cronómetro (20)", ""),
  ("11:10", "11:25", "Varios", R3, ""),
  ("11:30", "12:00", "Macroeconomía II", f"rehacer a libro cerrado las preguntas 3 a 6 de la PEP 1 (`{M}macroeconomia-ii/2026-11-09-pep-1-droller-enunciado.pdf`) y comparar con `2026-12-25-feedback-pep-1.md` §3. **Droller repite sus preguntas**", ""),
  ("12:05", "12:10", "Emprendimiento", "chat 3 con `/retomar emprende`, antes del dom 3 a las 21:00", H)], []),
"2027-01-03": ("El lun 4 empieza el período de PEP 2 y la presentación tiene que estar lista por si faltan expositores.", [
  ("10:00", "10:20", "Política Económica", "un ensayo (10) y copiar láminas y PDF al computador y a un pendrive (10)", ""),
  ("10:30", "11:00", "Macroeconomía II", f"rehacer a libro cerrado el **Control 3** (`{M}macroeconomia-ii/2026-12-23-control-3-enunciado.pdf`) y comparar con su solución: qué es cada término, por qué se cumple y qué pasa si no", ""),
  ("11:05", "11:20", "Varios", R3, "")], []),
"2027-01-04": ("Llevar las láminas a la clase de las 08:15 por si faltan expositores.", [
  ("11:25", "12:10", "Econometría II", f"**simulacro, P1 (series)** con reloj, 28 min, sin apuntes · corregir con la PAUTA (17). `{M}econometria-ii/2026-12-25-simulacro-pep-2-pfeng.pdf`", ""),
  ("12:20", "12:40", "Varios", R4, ""),
  ("12:50", "13:20", "Macroeconomía II", f"rehacer a libro cerrado los **Controles 1 y 2** (`{M}macroeconomia-ii/2026-12-04-correccion-controles-1-2.md`): lo que falló en el Control 1 primero (¿cambia la tasa o solo el nivel?)", "")], []),
"2027-01-05": ("Termina temprano: mañana presentas a las 08:15.", [
  ("13:30", "14:50", "Econometría II", "**simulacro, P2 a P5** con reloj, 52 min · corregir y anotar lo que quedó bajo 60 % (28)", ""),
  ("15:00", "15:10", "Varios", "escribirle a Droller por la ayudantía y pedirle respuesta antes del 15-01 (ver la fila del calendario)", ""),
  ("15:10", "15:30", "Varios", R4, ""),
  ("16:30", "16:45", "Política Económica", "último ensayo en voz alta, en la casa", "")], []),
"2027-01-06": ("Presentas a las 08:15.", [
  ("09:35", "09:45", "Política Económica", f"**{INF} · sesión 6**: anotar las observaciones de Salas apenas termine la clase", ""),
  ("11:25", "12:05", "Econometría II", "rehacer sin mirar lo que salió bajo 60 % en el simulacro. _Va primero por si la PEP 2 es el jue 7_", ""),
  ("12:10", "12:30", "Varios", R4, ""),
  ("13:30", "14:30", "Historia Económica Mundial", "ver qué falló en la PEP 1 (si ya llegó la corregida) · una respuesta completa con reloj (25), la HI05 (pídela en el chat) · corregirla", "")], []),
"2027-01-07": ("Clases de 08:15 a 16:40. Es el último día que entra en la PEP 2 de Micro.", [
  ("12:50", "13:10", "Varios", R4, ""),
  ("16:40", "16:50", "Microeconomía II", "anotar hasta dónde llegó la materia y, si se vio algo nuevo, pedir en el chat 2 tarjetas de eso", "")], []),
"2027-01-08": ("El simulacro va a la hora de una prueba de la mañana y justo antes de la ayudantía, para llevar las dudas. _Si no alcanzas, 15:15 a 16:35 (si no hay Sociología) o el sábado a las 09:00._", [
  ("08:15", "09:35", "Macroeconomía II", f"**simulacro completo** con reloj, sin apuntes, 3 días antes de la prueba. `{M}macroeconomia-ii/2026-12-25-simulacro-pep-2-droller.pdf`", ""),
  ("12:50", "13:10", "Varios", R4, ""),
  ("13:15", "13:35", "Política Económica", f"**{INF} · sesión 7**: marcar las 30 filas que quedan del cuaderno", "")], []),
"2027-01-09": ("", [
  ("09:30", "10:40", "Macroeconomía II", "corregir el simulacro con la PAUTA (30) · rehacer sin mirar lo que salió bajo 60 % (40)", ""),
  ("10:50", "11:10", "Varios", R4, ""),
  ("11:15", "11:40", "Política Económica", f"**{INF} · sesión 8a**: leer solo lo que cambió (15) · completar la declaración de uso de IA (10)", "")], []),
"2027-01-10": ("Víspera de Macro: nada nuevo.", [
  ("09:30", "10:15", "Macroeconomía II", "de memoria y a mano, 15 min cada una: h/A y y(t) del país en desarrollo · P_A de Schumpeter · s_R de Schumpeter", ""),
  ("10:25", "10:45", "Varios", R4, ""),
  ("10:50", "11:20", "Historia Económica Mundial", "la HI07 con reloj, corregida contra la pauta de su tarjeta", "")], []),
"2027-01-11": ("PEP 2 de Macro a las 09:50. Después, descanso hasta las 15:00.", [
  ("15:00", "16:20", "Microeconomía II", f"**simulacro completo** con reloj, 3 días antes de la prueba. Empezar por el matemático. `{M}microeconomia-ii/2026-12-25-simulacro-pep-2-mundaca.pdf`", ""),
  ("16:30", "16:50", "Varios", R4, "")], []),
"2027-01-12": ("El informe va primero: se sube hoy, un día antes del plazo.", [
  ("13:30", "14:00", "Política Económica", f"**{INF} · sesión 8b**: leer el PDF final por última vez (15) · **subirlo hoy** y guardar el comprobante (15)", ""),
  ("14:10", "15:10", "Microeconomía II", "corregir el simulacro con la PAUTA (25) · rehacer sin mirar lo que salió bajo 60 % (35)", ""),
  ("15:20", "15:40", "Varios", R4, "")], []),
"2027-01-13": ("Vence el informe 43 (ya subido ayer).", [
  ("11:25", "12:05", "Microeconomía II", "un matemático de oligopolio limpio y de memoria (25) · un comente de colusión con gráfico (15)", ""),
  ("12:10", "12:30", "Varios", R4, ""),
  ("13:30", "14:30", "Historia Económica Mundial", "dos respuestas completas con reloj, la HI09 y la HI10 (**la HI10 no alcanza a salir en el repaso diario**). _Si la PEP 2 de Econometría es el jue 14, esta hora va a Econometría e Historia queda para el jueves en la tarde_", "")], []),
"2027-01-14": ("PEP 2 de Micro a las 13:45.", [
  ("12:50", "13:00", "Varios", REP.format("2 preguntas a mano"), ""),
  ("17:45", "18:45", "Historia Económica Mundial", "repasar los esqueletos de las respuestas y dejar listos los apuntes, si se permiten", "")], []),
"2027-01-15": ("PEP 2 de Historia a las 11:25. Es la última.", [
  ("13:00", "13:30", "Varios", "decidir los ramos de 2027-1 (ver calendario)", "")], []),
"2027-01-16": ("", [
  ("10:00", "10:10", "Varios", "revisar notas: si algún ramo quedó entre 3,0 y 3,9, preparar la suficiencia del 18 al 22-01; si no, libre", "")], []),
"2027-01-17": ("", [("", "", "Libre", "", "libre")], []),
# ---- 18 al 24-01
"2027-01-18": ("Semana de descanso, salvo que haga falta una suficiencia. **Si un ramo quedó entre 3,0 y 3,9:** 09:30 a 11:00 todos los días hasta la prueba, solo con el simulacro y las tarjetas de ese ramo (la nota máxima es 4,0).", [
  ("10:00", "10:15", "Varios", "ver en la intranet el día y la hora de la **toma de ramos** y dejar anotado el plan elegido el 15-01", "")], []),
"2027-01-19": ("", [("", "", "Libre", "", "libre")], []),
"2027-01-20": ("", [("", "", "Libre", "", "libre")], []),
"2027-01-21": ("", [("", "", "Libre", "", "libre")], []),
"2027-01-22": ("", [("10:00", "10:15", "Varios", "comprobar que la toma de ramos quedó hecha y si hay período de modificación", "")], []),
"2027-01-23": ("Parte el trabajo de verano.", [
  ("10:00", "12:00", "Emprendimiento", "leer las tesis de los sectores elegidos, según `44-arranque-v2/`", H)], []),
"2027-01-24": ("", [("", "", "Libre", "", "libre")], []),
}
# ---- verano: 5 semanas con la misma plantilla
VER = [("2027-01-25", "R: vectores, tipos, factores, NA, importar", "importar y describir una base", ["tesis de los sectores y contactos", "*The Mom Test*, primera mitad", "*The Mom Test*, segunda mitad (debe quedar leído el dom 31)"]),
 ("2027-02-01", "dplyr: filtrar, agrupar, cruzar, promedios ponderados", "PEP 1, ejercicio 1, primera mitad", ["conversación exploratoria 1", "conversación exploratoria 2", "conversación 3 si falta y **cierre de la Fase 1** (`/revision`)"]),
 ("2027-02-08", "gráficos, ciclos, funciones, simulación e imputación", "PEP 1, ejercicio 2", ["parte la Fase 2: agendar entrevistas", "entrevistas", "ordenar notas y agendar"]),
 ("2027-02-15", "regresión: interacciones, categoría base, interpretación", "PEP 2, parte I", ["entrevistas", "entrevistas", "ordenar notas y agendar"]),
 ("2027-02-22", "Python: lo mismo con pandas", "PEP 2, parte II. Meta: 5,0 o más, solo", ["entrevistas", "agendar las de marzo", "ordenar notas y agendar"])]
for lun, tema, prueba, em in VER:
    l = dt.date.fromisoformat(lun)
    for i in range(7):
        k = (l + dt.timedelta(days=i)).isoformat(); it = []
        if i < 4: it.append(("10:00", "11:00", "Programación", f"{tema} (10 de ejemplo, 40 escribiendo desde cero, 10 corrigiendo)", ""))
        if i == 4: it.append(("10:00", "11:00", "Programación", f"**prueba sin IA y con reloj**: {prueba}", ""))
        if k == "2027-02-26": it.append(("11:10", "11:30", "Varios", "revisar la carga de 2027-1 con el resultado de la prueba (ver calendario)", ""))
        if i == 1: it.append(("11:15", "13:15", "Emprendimiento", em[0], H))
        if i == 3: it.append(("11:15", "13:15", "Emprendimiento", em[1], H))
        if i == 5: it.append(("10:00", "13:00", "Emprendimiento", em[2], H))
        if i == 6: it.append(("", "", "Libre", "", "libre"))
        D[k] = ("", it, [])

FIN_SEM = dt.date(2027, 1, 16)
mm = lambda h: int(h[:2]) * 60 + int(h[3:])
def dur(n): return f"{n} min" if n < 60 else (f"{n//60} h" + (f" {n%60:02d}" if n % 60 else ""))
clases = {}
for c in agenda.filas((A / "horario.md").read_text(encoding="utf-8")):
    if len(c) >= 4 and re.match(r"\d\d:\d\d$", c[1]): clases.setdefault(c[0], []).append((mm(c[1]), mm(c[2]), c[3]))
prob, tabla, cuerpo = [], [], {}
for k in sorted(D):
    nota, items, extra = D[k]; d = dt.date.fromisoformat(k); est = hob = 0; lin = []; prev = -1; n = 0
    cl = [] if d > FIN_SEM or k in ("2026-12-25", "2027-01-01") else clases.get(agenda.DIAS[d.weekday()], [])
    if k == "2026-12-31": cl = [c for c in cl if c[0] < 780]
    for a, b, ramo, tx, tipo in items:
        if tipo == "libre": lin.append(f"- [ ] **Libre** {tx}".rstrip()); continue
        if not a: m = int(b); cab = f"- [ ] **{ramo}** ({m}): "
        else:
            m = mm(b) - mm(a); cab = f"- [ ] **{a}-{b}** · **{ramo}** ({m}): "
            if mm(a) < prev: prob.append(f"{k}: {a} se pisa con la sesión anterior")
            prev = mm(b)
            for x, y, r in cl:
                if mm(a) < y and x < mm(b) and not (mm(a) == y): prob.append(f"{k}: {a}-{b} {ramo} choca con {r}")
            if mm(b) > 19 * 60: prob.append(f"{k}: termina después de las 19:00")
            partes = [int(p) for p in re.findall(r"\((\d+)\)", tx)]
            if partes and sum(partes) != m: prob.append(f"{k}: {ramo} {m} min, las partes suman {sum(partes)} (revisar)")
        if tipo == H: hob += m; lin.append(cab + tx + ". _Hobby: no cuenta como estudio ni se arrastra_")
        else: est += m; n += 1; lin.append(cab + tx)
    if est > 155: prob.append(f"{k}: {est} min")
    if n > 4: prob.append(f"{k}: {n} tareas")
    q = nota
    if est or hob:
        q = (q + " " if q else "") + ("Total: **sin estudio**" if not est else f"Total: **{dur(est)}**" + (" de estudio" if hob else "")) + (f" + {dur(hob)} de Emprendimiento" if hob else "") + "."
    cuerpo[d] = ([f"> {q}"] if q else [], lin + extra + [DESC])
    tabla.append((d, est, hob, n))
for t in tabla: print(agenda.corta(t[0]), dur(t[1]), "|", dur(t[2]) if t[2] else "", "|", t[3])
print("PROBLEMAS:", *(prob or ["ninguno"]), sep="\n  ")
if not ESCRIBIR: sys.exit()

QUITA = re.compile(r"^\*\*Fecha:\*\* (Política Económica: \*\*Informe 43 · sesión|Emprendimiento:)")
for lun in sorted({agenda.lunes(d) for d in cuerpo}):
    p = agenda.archivo_semana(lun)
    if not p.exists():
        fin = lun + dt.timedelta(days=6)
        t = (f"# Semana {lun.day}-{lun.month:02d} al {fin.day}-{fin.month:02d}-{fin.year}\n\n" +
             ("**Propuesta de Claude del 25-12, por confirmar** (verano: Programación y Emprendimiento). " if lun >= dt.date(2027, 1, 25) else "") +
             "`- [ ]` pendiente, `- [x]` hecho, `- [~]` movido (decir a qué día).\n\n"
             "> **Descanso protegido y apoyo de salud:** 7 reglas en `metodologia-perry-mazur/06-protocolo-v1.md` §5 bis. "
             "Psicológico: BPE USACH (SEA-BPE) · médico: CESFAM o previsión · 24 h: *4141 · Salud Responde 600 360 7777.\n")
        ev, _ = agenda.calendario()
        for i in range(7):
            d = lun + dt.timedelta(days=i); t += f"\n### {d.isoformat()} · {agenda.DIAS[i]}\n\n"
            for e in ev:
                if e["fecha"] == d and e["estado"] != "cancelado" and e["ramo"] != "Programación": t += f"**Fecha:** {e['ramo']}: {e['evento']}\n"
        p.write_bytes(t.encode("utf-8"))
    crudo = p.read_bytes().decode("utf-8"); nl = "\r\n" if "\r\n" in crudo else "\n"
    trozos = re.split(r"(?m)^(?=### \d{4}-)", crudo.replace("\r\n", "\n")); sal = [trozos[0].rstrip("\n")]
    for s in trozos[1:]:
        L = s.rstrip("\n").split("\n"); d = dt.date.fromisoformat(L[0][4:14])
        if d in cuerpo:
            if any("- [x]" in x for x in L): print("OJO, hay algo marcado:", d)
            q, items = cuerpo[d]
            cab = [x for x in L[1:] if x.strip() and not x.startswith(("- ", "> ")) and not QUITA.match(x)]
            L = [L[0], ""] + cab + q + ([""] if cab or q else []) + items
        sal.append("\n".join(L))
    p.write_bytes(("\n\n".join(sal) + "\n").replace("\n", nl).encode("utf-8")); print("escrito", p.name)
