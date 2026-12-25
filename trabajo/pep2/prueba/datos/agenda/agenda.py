"""Agenda de estudio: calendario, horario, plan semanal y bitácora diaria.

Uso (desde cualquier carpeta):
  agenda.py hoy [AAAA-MM-DD] [--dias N] [--breve]   qué toca hoy y qué viene
  agenda.py sincronizar [--silencioso]              pasa handoffs y clases nuevas a la bitácora
  agenda.py anotar "<ramo>" "<texto>" --min N [--fecha AAAA-MM-DD]
                                                    N = minutos reales de estudio (marca «⏱ N min»)
  agenda.py horas [--desde AAAA-MM-DD] [--hasta AAAA-MM-DD]
                                                    suma los «⏱ N min» de la bitácora por ramo
  agenda.py nueva-semana [AAAA-MM-DD]               crea semanas/<lunes>.md con clases y fechas
  agenda.py integrar [--silencioso]                 copia las fechas de otros proyectos a calendario.md
  agenda.py inicio                                  integrar + sincronizar + hoy --breve (para el hook)

Archivos (misma carpeta): calendario.md, horario.md, semanas/, bitacora/. Ver README.md.
"""
import datetime as dt
import os
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROY = BASE.parents[1]
HANDOFFS = {
    "proyecto": PROY / ".claude" / "handoffs",
    "espacio": Path("C:/Espacio de trabajo Metodologia de estudio/.claude/handoffs"),
    "informe-43": Path("C:/Proyecto Informe PIB Tendencial/.claude/handoffs"),
}
CLASES = PROY / "datos" / "clases"
DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
ABIERTOS = ("pendiente", "por confirmar")
ESTADOS = ABIERTOS + ("hecho", "cancelado")
# Proyectos con calendario propio: {ramo: (nombre de la sección, archivo de origen)}
# Nombre canónico de cada ramo (para sumar horas aunque se anote abreviado)
ALIAS = {
    "econometría ii": "Econometría II", "econometria ii": "Econometría II",
    "econometria-ii": "Econometría II", "econometría": "Econometría II", "econo": "Econometría II",
    "microeconomía ii": "Microeconomía II", "microeconomia ii": "Microeconomía II",
    "micro ii": "Microeconomía II", "micro": "Microeconomía II",
    "macroeconomía ii": "Macroeconomía II", "macroeconomia ii": "Macroeconomía II",
    "macro ii": "Macroeconomía II", "macro": "Macroeconomía II",
    "política económica": "Política Económica", "politica economica": "Política Económica",
    "polec": "Política Económica", "pe": "Política Económica",
    "historia económica mundial": "Historia Económica Mundial",
    "historia economica mundial": "Historia Económica Mundial",
    "historia-economica-mundial": "Historia Económica Mundial", "historia": "Historia Económica Mundial",
    "sociología económica": "Sociología Económica", "sociologia economica": "Sociología Económica",
    "sociología": "Sociología Económica", "sociologia": "Sociología Económica",
    "taller de comunicación": "Taller de Comunicación", "taller": "Taller de Comunicación",
}
MARCA_MIN = re.compile(r"⏱\s*(\d+)\s*min")


def canon(ramo):
    return ALIAS.get(ramo.strip().lower(), ramo.strip())


PROYECTOS = {
    "Emprendimiento": ("Proyecto Emprendimiento Chile",
                       Path("C:/Proyecto Emprendimiento Chile/calendario.md")),
}


def leer(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""


def fecha(s):
    return dt.date.fromisoformat(s)


def corta(d):
    return f"{DIAS[d.weekday()]} {d.day:02d}-{d.month:02d}"


def filas(texto):
    """Filas de tablas markdown (sin encabezado ni separador)."""
    for linea in texto.splitlines():
        if linea.startswith("|") and not re.match(r"^\|\s*-", linea):
            celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
            yield celdas


# ---------- calendario y horario ----------

def calendario():
    eventos, sin_fecha = [], []
    for c in filas(leer(BASE / "calendario.md")):
        if len(c) < 5:
            continue
        if re.match(r"\d{4}-\d{2}-\d{2}$", c[0]):
            eventos.append({"fecha": fecha(c[0]), "hora": c[1], "ramo": c[2],
                            "evento": c[3], "estado": c[4].lower()})
        elif c[0].lower().startswith("sin fecha"):
            sin_fecha.append(c)
    return sorted(eventos, key=lambda e: (e["fecha"], e["hora"])), sin_fecha


def clases_del_dia(d):
    dia = DIAS[d.weekday()]
    out = []
    for c in filas(leer(BASE / "horario.md")):
        if len(c) >= 4 and c[0] == dia:
            out.append(f"{c[1]}-{c[2]} {c[3]}" + (f" ({c[4]})" if len(c) > 4 and c[4] else ""))
    return out


# ---------- plan semanal ----------

def lunes(d):
    return d - dt.timedelta(days=d.weekday())


def archivo_semana(d):
    return BASE / "semanas" / f"{lunes(d).isoformat()}.md"


def secciones_semana(d):
    """{fecha: [líneas]} de semanas/<lunes>.md (encabezados '### AAAA-MM-DD · día')."""
    out, actual = {}, None
    for linea in leer(archivo_semana(d)).splitlines():
        m = re.match(r"^###\s+(\d{4}-\d{2}-\d{2})", linea)
        if m:
            actual = fecha(m.group(1))
            out[actual] = []
        elif linea.startswith("#"):
            actual = None
        elif actual and linea.strip():
            out[actual].append(linea.rstrip())
    return out


# ---------- bitácora ----------

def archivo_bitacora(d):
    return BASE / "bitacora" / f"{d.year}-{d.month:02d}.md"


def partir_bitacora(texto):
    """(preámbulo, {fecha: [líneas]})."""
    pre, dias, actual = [], {}, None
    for linea in texto.splitlines():
        m = re.match(r"^##\s+(\d{4}-\d{2}-\d{2})", linea)
        if m:
            actual = fecha(m.group(1))
            dias.setdefault(actual, [])
        elif actual is None:
            pre.append(linea)
        elif linea.strip():
            dias[actual].append(linea.rstrip())
    return pre, dias


def agregar_a_bitacora(d, lineas):
    p = archivo_bitacora(d)
    p.parent.mkdir(parents=True, exist_ok=True)
    texto = leer(p) or (f"# Bitácora · {MESES[d.month - 1]} {d.year}\n\n"
                        "Lo trabajado cada día. Líneas `**Ramo**:` = anotadas en el chat; "
                        "líneas _chat_ / _clase_ = agregadas solas por `agenda.py sincronizar`.\n")
    pre, dias = partir_bitacora(texto)
    dias.setdefault(d, []).extend(lineas)
    cuerpo = "\n".join(pre).rstrip() + "\n"
    for dia in sorted(dias):
        cuerpo += f"\n## {dia.isoformat()} · {DIAS[dia.weekday()]}\n\n" + "\n".join(dias[dia]) + "\n"
    p.write_text(cuerpo, encoding="utf-8")


def marcas_existentes():
    todo = "".join(leer(p) for p in (BASE / "bitacora").glob("*.md"))
    return set(re.findall(r"<!-- ([hc]:[^ ]+) -->", todo))


def frontmatter(p):
    m = re.match(r"^---\n(.*?)\n---", leer(p), re.S)
    datos = {}
    if m:
        for linea in m.group(1).splitlines():
            if ":" in linea:
                k, v = linea.split(":", 1)
                datos[k.strip()] = v.strip()
    return datos


def sincronizar(silencioso=False):
    hechas = marcas_existentes()
    nuevas = {}
    for origen, carpeta in HANDOFFS.items():
        for p in sorted(carpeta.glob("*.md")) if carpeta.exists() else []:
            marca = f"h:{p.stem}"
            if marca in hechas:
                continue
            fm = frontmatter(p)
            m = re.match(r"(\d{4}-\d{2}-\d{2})\s*(\d{2}:\d{2})?", fm.get("fecha", ""))
            if not m:
                continue
            tema = re.sub(r"\s*\(auto\)", "", fm.get("tema", p.stem))
            resumen = fm.get("resumen", "")
            if resumen.startswith("(auto"):
                # Si el mismo tema tiene handoff manual ese día, el automático no aporta nada.
                manual = [q for q in carpeta.glob(f"{m.group(1)}-*.md")
                          if "-auto-" not in q.stem and frontmatter(q).get("tema") == tema]
                if manual:
                    nuevas.setdefault(fecha(m.group(1)), []).append(("", f"<!-- {marca} -->"))
                    continue
                resumen = "cierre automático del chat, sin resumen"
            linea = (f"- _chat_ {m.group(2) or ''} · {tema} ({origen}): {resumen} "
                     f"<!-- {marca} -->").replace("  ", " ")
            nuevas.setdefault(fecha(m.group(1)), []).append((m.group(2) or "", linea))
    for p in sorted(CLASES.glob("20*.md")) if CLASES.exists() else []:
        marca = f"c:{p.stem}"
        if marca in hechas:
            continue
        d = fecha(p.stem[:10])
        nuevas.setdefault(d, []).append(
            ("", f"- _clase_ · registrada: [{p.stem[11:]}](../../clases/{p.name}) <!-- {marca} -->"))
    total = 0
    for d in sorted(nuevas):
        lineas = [l for _, l in sorted(nuevas[d])]
        agregar_a_bitacora(d, lineas)
        total += sum(l.startswith("- ") for l in lineas)
    if not silencioso or total:
        print(f"[agenda] bitácora: {total} registro(s) nuevo(s) desde handoffs y clases")


# ---------- calendarios de otros proyectos ----------

def filas_proyecto(ramo, origen):
    """(filas listas para calendario.md, avisos) desde el calendario.md de otro proyecto."""
    buenas, avisos = [], []
    for c in filas(leer(origen)):
        if not re.match(r"\d{4}-\d{2}-\d{2}", c[0]):
            continue  # encabezado
        try:
            f = fecha(c[0])
        except ValueError:
            avisos.append(f"fecha inválida: {c[0]}")
            continue
        if len(c) != 5:
            avisos.append(f"{c[0]}: tiene {len(c)} celdas y deben ser 5")
            continue
        if c[3].lower() not in ESTADOS:
            avisos.append(f"{c[0]}: estado desconocido «{c[3]}»")
            continue
        buenas.append((f, f"| {f.isoformat()} | {c[1] or '—'} | {ramo} | {c[2]} | {c[3].lower()} | {c[4]} |"))
    return [l for _, l in sorted(buenas, key=lambda x: x[0])], avisos


def integrar(silencioso=False):
    """Copia las fechas de cada proyecto a su bloque de calendario.md. Solo toca ese bloque.

    Si el origen falta, está vacío o tiene una fila mala, deja el bloque como estaba.
    """
    destino = BASE / "calendario.md"
    for ramo, (nombre, origen) in PROYECTOS.items():
        lineas, avisos = filas_proyecto(ramo, origen)
        if avisos or not lineas:
            print(f"[agenda] {ramo}: no se actualizó calendario.md; revisar {origen.as_posix()} "
                  f"({'; '.join(avisos) or 'sin filas o no existe'})")
            continue
        ini, fin = f"<!-- auto:{ramo}:inicio -->", f"<!-- auto:{ramo}:fin -->"
        bloque = "\n".join([
            ini, f"## {nombre} (copia automática)", "",
            f"> No editar aquí: se reescribe sola. Las fechas se cambian en `{origen.as_posix()}` "
            "y se copian con `agenda.py integrar` (también al abrir un chat).", "",
            "| Fecha | Hora | Ramo | Evento | Estado | Fuente |", "|---|---|---|---|---|---|",
            *lineas, fin])
        texto = leer(destino)
        if texto.count(ini) == 1 and texto.count(fin) == 1 and texto.index(ini) < texto.index(fin):
            nuevo = texto[:texto.index(ini)] + bloque + texto[texto.index(fin) + len(fin):]
        elif ini in texto or fin in texto:
            print(f"[agenda] {ramo}: marcas dañadas en calendario.md; no se tocó")
            continue
        elif "\n## Sin fecha todavía" in texto:
            nuevo = texto.replace("\n## Sin fecha todavía", f"\n{bloque}\n\n## Sin fecha todavía", 1)
        else:
            nuevo = texto.rstrip() + f"\n\n{bloque}\n"
        if nuevo != texto:
            tmp = destino.with_suffix(".tmp")
            tmp.write_text(nuevo, encoding="utf-8", newline="\n")
            os.replace(tmp, destino)
            print(f"[agenda] calendario.md: {ramo} actualizado ({len(lineas)} fechas)")
        elif not silencioso:
            print(f"[agenda] calendario.md: {ramo} ya estaba al día ({len(lineas)} fechas)")


# ---------- comandos ----------

def hoy(d, dias=14, breve=False):
    eventos, sin_fecha = calendario()
    print(f"AGENDA · {DIAS[d.weekday()]} {d.isoformat()}")
    cl = clases_del_dia(d)
    print("Clases hoy: " + (" · ".join(cl) if cl else "ninguna"))

    sem = secciones_semana(d)
    plan = [l for l in sem.get(d, []) if l.lstrip().startswith("- ") and l.strip() != "- [ ]"]
    rel = archivo_semana(d).relative_to(BASE).as_posix()
    if plan:
        print(f"Plan de hoy ({rel}):")
        for l in plan:
            print("  " + l.strip())
    else:
        print(f"Plan de hoy: sin plan en {rel}")
    try:
        import repaso
        linea = repaso.linea_agenda(d)
        if linea:
            print(linea)
    except Exception as e:  # el repaso nunca debe tapar la agenda
        print(f"[repaso] error: {e}")
    atrasadas = [(dd, l) for dd, ls in sem.items() if dd < d for l in ls if "- [ ]" in l]
    if atrasadas:
        print("Sin marcar de días anteriores:")
        for dd, l in atrasadas[:6 if breve else 20]:
            print(f"  {corta(dd)}: {l.strip()[6:]}")

    revisar = [e for e in eventos if d - dt.timedelta(days=7) <= e["fecha"] < d
               and e["estado"] in ABIERTOS]
    if revisar:
        print("Fechas ya pasadas sin cerrar (¿se hizo? actualizar estado en calendario.md):")
        for e in revisar:
            print(f"  {corta(e['fecha'])} {e['ramo']}: {e['evento']}")

    print(f"Próximos {dias} días:")
    hasta = d + dt.timedelta(days=dias)
    proximos = [e for e in eventos if d <= e["fecha"] <= hasta and e["estado"] != "cancelado"]
    for e in proximos:
        faltan = (e["fecha"] - d).days
        cuando = "HOY" if faltan == 0 else "mañana" if faltan == 1 else f"en {faltan} d"
        hora = f" {e['hora']}" if e["hora"] not in ("", "—", "-") else ""
        estado = "" if e["estado"] == "pendiente" else f" [{e['estado']}]"
        print(f"  {corta(e['fecha'])}{hora} ({cuando}) · {e['ramo']}: {e['evento']}{estado}")
    if not proximos:
        print("  nada en el calendario")
    if sin_fecha and not breve:
        print(f"Sin fecha todavía: {len(sin_fecha)} (ver calendario.md)")

    _, bit = partir_bitacora(leer(archivo_bitacora(d)))
    previos = [x for x in bit if x <= d]
    if previos:
        ult = max(previos)
        print(f"Bitácora: última entrada {ult.isoformat()} ({len(bit[ult])} línea(s)) en "
              f"{archivo_bitacora(d).relative_to(BASE).as_posix()}")


def nueva_semana(d):
    lun = lunes(d)
    p = archivo_semana(lun)
    if p.exists():
        print(f"[agenda] ya existe {p.relative_to(BASE).as_posix()}")
        return
    eventos, _ = calendario()
    fin = lun + dt.timedelta(days=6)
    txt = (f"# Semana {lun.day}-{lun.month:02d} al {fin.day}-{fin.month:02d}-{fin.year}\n\n"
           "Plan día a día. `- [ ]` pendiente, `- [x]` hecho, `- [~]` movido (decir a qué día).\n\n"
           "> **Descanso protegido y apoyo de salud:** 7 reglas en `metodologia-perry-mazur/06-protocolo-v1.md` §5 bis. "
           "Psicológico: BPE USACH (SEA-BPE) · médico: CESFAM o previsión · 24 h: *4141 · Salud Responde 600 360 7777.\n")
    for i in range(7):
        dd = lun + dt.timedelta(days=i)
        txt += f"\n### {dd.isoformat()} · {DIAS[i]}\n\n"
        cl = clases_del_dia(dd)
        if cl:
            txt += "Clases: " + " · ".join(cl) + "\n"
        for e in eventos:
            if e["fecha"] == dd and e["estado"] != "cancelado":
                txt += f"**Fecha:** {e['ramo']}: {e['evento']}\n"
        txt += ("\n- [ ] \n- [ ] **Descanso protegido:** moverse 20-30 min sin celular · cierre de 2 min "
                "(plan marcado, primer paso de mañana, culpa 0-10) · después, nada de estudio\n")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt, encoding="utf-8")
    print(f"[agenda] creada {p.relative_to(BASE).as_posix()}")


def horas(desde=None, hasta=None):
    """Suma por ramo los «⏱ N min» de las líneas **Ramo** de la bitácora."""
    mins, con, dias = {}, {}, set()
    primera = None
    for p in sorted((BASE / "bitacora").glob("*.md")):
        for d, lineas in partir_bitacora(leer(p))[1].items():
            if (desde and d < desde) or (hasta and d > hasta):
                continue
            for l in lineas:
                m = re.match(r"^- \*\*([^*]+)\*\*:?(.*)", l)
                if not m:
                    continue
                ramo = canon(m.group(1))
                n = sum(int(x) for x in MARCA_MIN.findall(m.group(2)))
                if n:
                    mins[ramo] = mins.get(ramo, 0) + n
                    con[ramo] = con.get(ramo, 0) + 1
                    dias.add(d)
                    primera = min(primera, d) if primera else d
    if not mins:
        print("[agenda] aún no hay sesiones con «⏱ N min» en ese rango")
        return
    desde = desde or primera
    # sesiones sin minutos solo desde que se empezó a medir (antes no se anotaban)
    sin = {}
    for p in sorted((BASE / "bitacora").glob("*.md")):
        for d, lineas in partir_bitacora(leer(p))[1].items():
            if d < desde or (hasta and d > hasta):
                continue
            for l in lineas:
                m = re.match(r"^- \*\*([^*]+)\*\*:?(.*)", l)
                if m and canon(m.group(1)) in ALIAS.values() and not MARCA_MIN.search(m.group(2)):
                    sin[canon(m.group(1))] = sin.get(canon(m.group(1)), 0) + 1
    total = sum(mins.values())
    print(f"HORAS DE ESTUDIO · desde {desde.isoformat()}" + (f" hasta {hasta.isoformat()}" if hasta else ""))
    for ramo in sorted(mins, key=lambda r: -mins[r]):
        h, mm = divmod(mins[ramo], 60)
        print(f"  {ramo:28s} {h:3d} h {mm:02d} min  ({con[ramo]} ses.)")
    h, mm = divmod(total, 60)
    print(f"  {'TOTAL':28s} {h:3d} h {mm:02d} min  ({len(dias)} días con registro)")
    if sin:
        print("  Sin minutos (no suman): " + ", ".join(f"{r} {n}" for r, n in sorted(sin.items())))


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] in ("-h", "--help", "ayuda"):
        print(__doc__)
        return
    cmd, resto = argv[0], argv[1:]
    opc = {a: resto[i + 1] if i + 1 < len(resto) else "" for i, a in enumerate(resto) if a.startswith("--")}
    pos = [a for i, a in enumerate(resto) if not a.startswith("--")
           and not (i > 0 and resto[i - 1] in ("--fecha", "--dias", "--min", "--desde", "--hasta"))]
    d = fecha(opc["--fecha"]) if opc.get("--fecha") else dt.date.today()
    if cmd == "hoy":
        if pos:
            d = fecha(pos[0])
        hoy(d, int(opc.get("--dias") or (7 if "--breve" in opc else 14)), "--breve" in opc)
    elif cmd == "sincronizar":
        sincronizar("--silencioso" in opc)
    elif cmd == "integrar":
        integrar("--silencioso" in opc)
    elif cmd == "inicio":  # hook SessionStart del espacio de trabajo
        try:
            integrar(silencioso=True)
        except Exception as e:
            print(f"[agenda] error al integrar proyectos: {e}")
        try:
            sincronizar(silencioso=True)
            hoy(d, 7, breve=True)
        except Exception as e:  # el hook nunca debe bloquear el chat
            print(f"[agenda] error: {e}")
    elif cmd == "anotar":
        if len(pos) < 2:
            sys.exit('uso: agenda.py anotar "<ramo>" "<texto>" --min N [--fecha AAAA-MM-DD]')
        texto = pos[1].rstrip()
        if opc.get("--min"):
            if not opc["--min"].isdigit():
                sys.exit("--min debe ser un número entero de minutos")
            texto += f" · ⏱ {int(opc['--min'])} min"
        agregar_a_bitacora(d, [f"- **{canon(pos[0])}**: {texto}"])
        print(f"[agenda] anotado en {archivo_bitacora(d).relative_to(BASE).as_posix()} ({d.isoformat()})")
        if not MARCA_MIN.search(texto):
            print("[agenda] ojo: sin minutos (--min N); esta sesión no sumará en `horas`")
    elif cmd == "horas":
        horas(fecha(opc["--desde"]) if opc.get("--desde") else None,
              fecha(opc["--hasta"]) if opc.get("--hasta") else None)
    elif cmd == "nueva-semana":
        nueva_semana(fecha(pos[0]) if pos else d)
    else:
        sys.exit(f"comando desconocido: {cmd}\n{__doc__}")


if __name__ == "__main__":
    main(sys.argv[1:])
