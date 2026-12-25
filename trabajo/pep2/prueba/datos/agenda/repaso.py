"""Repaso diario: 3 o 4 preguntas de prueba al día, elegidas solas.

Uso (desde cualquier carpeta):
  repaso.py hoy [AAAA-MM-DD]        las preguntas de hoy, SIN pauta (se responde por escrito, a libro cerrado)
  repaso.py pauta ID                pauta con puntos y error típico: solo después de responder
  repaso.py nota ID PTS/MAX --seg N [--letra si|no] [--ayuda] [--fecha AAAA-MM-DD] [--obs "..."]
                                    guarda el intento. --seg = seguridad 0-100 dicha ANTES de ver la pauta
  repaso.py cierre --min N          anota el repaso de hoy en la bitácora, con los minutos reales
  repaso.py estado                  dominio y calibración por ramo, y qué está débil
  repaso.py ver ID                  una pregunta suelta
  repaso.py simular [días]          prueba de la agenda con aciertos al azar (no guarda nada)
  repaso.py revisar                 valida las tarjetas (identificadores, secciones, suma de puntos)

Tarjetas: tarjetas/<ramo>.md. Intentos: tarjetas/registro.csv (solo se agregan filas).
La fecha de cada prueba se lee de calendario.md: si se corrige allá, el repaso se reacomoda solo.

Regla de la agenda: >= 80 % sin ayuda sube de nivel (vuelve a los 2, 5, 10, 18 y 30 días);
60-79 % o con ayuda, vuelve a los 2 días sin subir; < 60 %, vuelve mañana y parte de cero.
Nada se programa para el mismo día de la prueba. Un error dicho con seguridad >= 70 va primero.
"""
import csv
import datetime as dt
import random
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import agenda  # noqa: E402  (calendario, nombres de ramo y bitácora)

TARJETAS = BASE / "tarjetas"
REGISTRO = TARJETAS / "registro.csv"
CAMPOS = ["fecha", "id", "puntos", "max", "letra", "seguridad", "ayuda", "obs"]
INICIO = dt.date(2026, 12, 28)          # antes: bloque libre de Navidad
SUBE_TOPE = dt.date(2027, 1, 4)         # la semana del 28-12 es de marcha blanca
LIBRES = {dt.date(2027, 1, 1)}          # días sin repaso (Año Nuevo)
SALTOS = [2, 5, 10, 18, 30]
NUEVAS_MAX = 2
GRACIA = 11                             # una prueba «por confirmar» sigue viva hasta el fin del período (4 al 15-01)
UN_DIA = dt.timedelta(days=1)
_FECHAS = {}                            # solo para no releer el calendario en cada simulación


def tope_diario(d):
    if d in LIBRES:
        return 0
    return 3 if d < SUBE_TOPE else 4


# ---------- lectura ----------

def cargar():
    """{id: tarjeta} en el orden de los archivos."""
    out = {}
    for p in sorted(TARJETAS.glob("*.md")):
        texto = p.read_text(encoding="utf-8")
        m = re.search(r"^ramo:\s*(.+)$", texto, re.M)
        if not m:
            continue
        ramo = agenda.canon(m.group(1))
        m = re.search(r"^prueba:\s*(.+)$", texto, re.M)
        prueba = m.group(1).strip() if m else "PEP 2"
        for bloque in re.split(r"^## ", texto, flags=re.M)[1:]:
            cab, _, cuerpo = bloque.partition("\n")
            m = re.match(r"([A-Z]{2}\d{2}) · (.+?) · (\w+) · (\d+) pts\s*$", cab)
            if not m:
                out[f"?{p.name}:{cab[:40]}"] = {"mala": True}
                continue
            sec = {}
            for s in re.split(r"^### ", cuerpo, flags=re.M)[1:]:
                nombre, _, txt = s.partition("\n")
                sec[nombre.strip().lower()] = txt.strip()
            i = m.group(1)
            if i in out:
                out[f"?repetida:{i}"] = {"mala": True}
                continue
            out[i] = {"id": i, "tema": m.group(2), "tipo": m.group(3), "max": int(m.group(4)),
                      "ramo": ramo, "prueba": prueba, "sec": sec, "orden": len(out),
                      "archivo": p.name}
    return out


def leer_registro():
    if not REGISTRO.exists():
        return []
    with REGISTRO.open(encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))
    for r in filas:
        r["fecha"] = dt.date.fromisoformat(r["fecha"])
        r["pct"] = float(r["puntos"]) / float(r["max"])
        r["seguridad"] = int(r["seguridad"]) if r["seguridad"] else None
        r["ayuda"] = r["ayuda"] == "si"
    return sorted(filas, key=lambda r: r["fecha"])


def fechas_prueba(hoy):
    """{(ramo, prueba): (fecha, confirmada)} de lo que sigue pendiente en el calendario."""
    out = {}
    for e in agenda.calendario()[0]:
        m = re.search(r"\*\*(PEP \d)", e["evento"])
        if not m or e["estado"].startswith(("hecho", "cancelado")):
            continue
        dudosa = "por confirmar (fecha" in e["estado"] or e["estado"].strip() == "por confirmar"
        f = e["fecha"]
        if f < hoy and not (dudosa and hoy <= f + dt.timedelta(days=GRACIA)):
            continue
        if f <= hoy and dudosa:         # pasó la fecha tentativa: se usa el fin del período
            f += dt.timedelta(days=GRACIA)
        clave = (agenda.canon(e["ramo"]), m.group(1))
        if clave not in out or f < out[clave][0]:
            out[clave] = (f, not dudosa)
    return out


# ---------- agenda ----------

def situacion(t, intentos, prueba):
    """Nivel, último resultado y próxima fecha de una tarjeta, según sus intentos."""
    if not intentos:
        return None
    nivel, dias = 0, 1
    for r in intentos:
        if r["pct"] >= 0.8 and not r["ayuda"]:
            nivel += 1
            dias = SALTOS[min(nivel, len(SALTOS)) - 1]
        elif r["pct"] >= 0.6 or (r["ayuda"] and r["pct"] >= 0.8):
            dias = 2
        else:
            nivel, dias = 0, 1
    u = intentos[-1]
    prox = u["fecha"] + dt.timedelta(days=dias)
    if prueba:
        vispera = prueba - UN_DIA
        if prox > vispera:              # se reparte en los 4 últimos días para no juntar todo en la víspera
            prox = vispera - dt.timedelta(days=t["orden"] % 4)
            if prox <= u["fecha"]:
                prox = vispera
        if prox <= u["fecha"]:
            prox = None                 # ya no queda día antes de la prueba
    confiado = u["seguridad"] is not None and u["seguridad"] >= 70 and u["pct"] < 0.6
    return {"nivel": nivel, "pct": u["pct"], "ultima": u["fecha"], "prox": prox,
            "confiado": confiado, "n": len(intentos), "ayuda": u["ayuda"]}


def elegir(hoy, tarjetas, registro, pruebas):
    """(ids de hoy por responder, cuántas se hicieron hoy)."""
    por_id = {}
    for r in registro:
        if r["fecha"] <= hoy:
            por_id.setdefault(r["id"], []).append(r)
    hechas = {i for i, rs in por_id.items() if rs[-1]["fecha"] == hoy}
    nuevas_hoy = sum(1 for i in hechas if por_id[i][0]["fecha"] == hoy)
    cupo = tope_diario(hoy) - len(hechas)
    if hoy < INICIO or cupo <= 0:
        return [], len(hechas)

    # Se reparte por ramo: cada tarjeta ya elegida de un ramo le baja la prioridad a las demás de ese ramo.
    def dias(t):
        return max(1, (pruebas[(t["ramo"], t["prueba"])][0] - hoy).days)

    vencidas, nuevas = {}, {}
    for i, t in tarjetas.items():
        p = pruebas.get((t["ramo"], t["prueba"]))
        if not p or hoy >= p[0]:
            continue
        s = situacion(t, por_id.get(i, []), p[0])
        if s is None:
            nuevas.setdefault(t["ramo"], []).append(i)
        elif s["prox"] and s["prox"] <= hoy and i not in hechas:
            # débil + cerca de la prueba + atrasada; un error dicho con seguridad va primero
            vencidas[i] = ((1 - s["pct"]) + 3 / dias(t) + 0.15 * (hoy - s["prox"]).days
                           + (1 if s["confiado"] else 0))

    # Nuevas: el ramo con más tarjetas sin ver por día que queda; máximo NUEVAS_MAX al día.
    elegidas_n, usados = [], [tarjetas[i]["ramo"] for i in hechas if por_id[i][0]["fecha"] == hoy]
    while nuevas and len(elegidas_n) < min(cupo, NUEVAS_MAX - nuevas_hoy):
        r = max(nuevas, key=lambda r: len(nuevas[r]) / dias(tarjetas[nuevas[r][0]]) / 3 ** usados.count(r))
        elegidas_n.append(nuevas[r].pop(0))
        usados.append(r)
        if not nuevas[r]:
            del nuevas[r]

    ids, usados = [], [tarjetas[i]["ramo"] for i in hechas]
    while vencidas and len(ids) < cupo - len(elegidas_n):
        i = max(vencidas, key=lambda i: vencidas[i] - 0.6 * usados.count(tarjetas[i]["ramo"]))
        ids.append(i)
        usados.append(tarjetas[i]["ramo"])
        del vencidas[i]
    # Si sobra cupo no se rellena con más nuevas: el día corto también cuenta.
    return ids + elegidas_n, len(hechas)


# ---------- comandos ----------

def linea_agenda(d):
    """Una o dos líneas para `agenda.py hoy`; '' si no hay nada que mostrar."""
    tarjetas = cargar()
    ids, hechas = elegir(d, tarjetas, leer_registro(), fechas_prueba(d))
    if d < INICIO:
        return f"Repaso diario: parte el {agenda.corta(INICIO)} (hoy, nada)."
    if not ids:
        return f"Repaso diario: listo por hoy ({hechas} hechas)." if hechas else ""
    lista = " · ".join(f"{i} {tarjetas[i]['tema']}" for i in ids)
    return (f"Repaso diario (~{5 * len(ids)} min, {hechas} hechas hoy): {lista}\n"
            f"  Si el estudiante dice «repaso»: `datos/agenda/repaso.py hoy` (PROYECTO), una pregunta a la vez; responde por escrito y "
            f"dice su seguridad (0-100) ANTES de `repaso.py pauta ID`; después `repaso.py nota` y al final `cierre --min N`.")


def mostrar(t):
    print(f"\n[{t['id']}] {t['ramo']} · {t['tema']} · {t['max']} pts ({t['tipo']})\n")
    print(t["sec"].get("pregunta", "(sin pregunta)"))


def hoy(d):
    tarjetas = cargar()
    pruebas = fechas_prueba(d)
    ids, hechas = elegir(d, tarjetas, leer_registro(), pruebas)
    print(f"REPASO · {agenda.corta(d)} · {len(ids)} por responder, {hechas} hechas hoy")
    if d < INICIO:
        print(f"El repaso parte el {agenda.corta(INICIO)}. Hoy, nada.")
        return
    if not ids:
        print("Nada pendiente hoy.")
        return
    print("A mano y a libro cerrado, 5 min por pregunta. Al terminar cada una: seguridad 0-100, y recién ahí la pauta.")
    for i in ids:
        mostrar(tarjetas[i])
    sin = {tarjetas[i]["ramo"] for i in ids
           if not pruebas[(tarjetas[i]["ramo"], tarjetas[i]["prueba"])][1]}
    if sin:
        print(f"\n(Fecha de prueba sin confirmar: {', '.join(sorted(sin))}. Corregirla en calendario.md.)")


def buscar(tarjetas, i):
    i = i.upper()
    if i not in tarjetas:
        sys.exit(f"no existe la tarjeta {i}")
    return tarjetas[i]


def pauta(i):
    t = buscar(cargar(), i)
    print(f"[{t['id']}] {t['tema']} · {t['max']} pts\n")
    print(t["sec"].get("pauta", "(sin pauta)"))
    if t["sec"].get("error típico"):
        print("\nError típico: " + t["sec"]["error típico"])


def nota(i, puntaje, opc, d):
    t = buscar(cargar(), i)
    m = re.match(r"^(\d+(?:[.,]\d+)?)(?:/(\d+))?$", puntaje)
    if not m:
        sys.exit("el puntaje va como 3/5 o 3,5/5")
    pts = float(m.group(1).replace(",", "."))
    if m.group(2) and int(m.group(2)) != t["max"]:
        sys.exit(f"{t['id']} vale {t['max']} puntos, no {m.group(2)}")
    if pts > t["max"]:
        sys.exit(f"{pts:g} supera el máximo de {t['id']} ({t['max']})")
    seg = opc.get("--seg", "")
    if not seg.isdigit() or int(seg) > 100:
        sys.exit("falta --seg N: la seguridad (0-100) que dijo antes de ver la pauta")
    letra = opc.get("--letra", "").lower().replace("í", "i")
    if letra not in ("", "si", "no"):
        sys.exit("--letra es si o no")
    if d > dt.date.today():
        sys.exit("la fecha del intento no puede ser futura")
    fila = {"fecha": d.isoformat(), "id": t["id"], "puntos": f"{pts:g}", "max": t["max"], "letra": letra,
            "seguridad": seg, "ayuda": "si" if "--ayuda" in opc else "", "obs": opc.get("--obs", "")}
    nuevo = not REGISTRO.exists()
    with REGISTRO.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CAMPOS)
        if nuevo:
            w.writeheader()
        w.writerow(fila)
    p = fechas_prueba(d).get((t["ramo"], t["prueba"]))
    s = situacion(t, [r for r in leer_registro() if r["id"] == t["id"]], p[0] if p else None)
    vuelve = agenda.corta(s["prox"]) if s["prox"] else "no vuelve antes de la prueba"
    print(f"[repaso] {t['id']}: {pts:g}/{t['max']} ({s['pct']:.0%}), seguridad {seg} · vuelve: {vuelve}")
    if s["confiado"]:
        print("[repaso] error con seguridad alta: explicar en voz alta por qué lo creía correcto; mañana va primero.")


def cierre(opc, d):
    if not opc.get("--min", "").isdigit():
        sys.exit("falta --min N (minutos reales del repaso de hoy)")
    tarjetas = cargar()
    hechas = [r for r in leer_registro() if r["fecha"] == d and r["id"] in tarjetas]
    if not hechas:
        sys.exit("no hay intentos guardados en esa fecha")
    if "Repaso diario (" in agenda.leer(agenda.archivo_bitacora(d)).split(f"## {d.isoformat()}")[-1].split("\n## ")[0]:
        sys.exit("el repaso de ese día ya está en la bitácora")
    grupos = {}
    for r in hechas:
        grupos.setdefault(tarjetas[r["id"]]["ramo"], []).append(r)
    total, quedan, lineas = int(opc["--min"]), int(opc["--min"]), []
    for k, (ramo, rs) in enumerate(grupos.items()):
        m = quedan if k == len(grupos) - 1 else round(total * len(rs) / len(hechas))
        quedan -= m
        det = ", ".join(f"{r['id']} {r['puntos']}/{r['max']}" for r in rs)
        lineas.append(f"- **{ramo}**: Repaso diario ({det}) · ⏱ {m} min")
    agenda.agregar_a_bitacora(d, lineas)
    print("[repaso] en la bitácora:\n" + "\n".join(lineas))


def estado(d):
    tarjetas, reg, pruebas = cargar(), leer_registro(), fechas_prueba(d)
    por_id = {}
    for r in reg:
        por_id.setdefault(r["id"], []).append(r)
    print(f"REPASO · estado al {agenda.corta(d)}")
    for ramo in dict.fromkeys(t["ramo"] for t in tarjetas.values()):
        ts = [t for t in tarjetas.values() if t["ramo"] == ramo]
        p = pruebas.get((ramo, ts[0]["prueba"]))
        cuando = "sin fecha vigente" if not p else (
            f"{ts[0]['prueba']} {agenda.corta(p[0])}" + ("" if p[1] else " (sin confirmar)"))
        vistas = [t for t in ts if t["id"] in por_id]
        dom = [t for t in vistas if por_id[t["id"]][-1]["pct"] >= 0.8 and not por_id[t["id"]][-1]["ayuda"]]
        print(f"\n{ramo} · {cuando}\n  vistas {len(vistas)}/{len(ts)} · dominadas {len(dom)}/{len(ts)}")
        rs = [r for t in ts for r in por_id.get(t["id"], [])]
        if rs:
            pct = sum(r["pct"] for r in rs) / len(rs)
            seg = [r for r in rs if r["seguridad"] is not None]
            brecha = sum(r["seguridad"] / 100 - r["pct"] for r in seg) / len(seg) if seg else 0
            juicio = "te crees más de lo que sabes" if brecha > .1 else \
                "sabes más de lo que crees" if brecha < -.1 else "bien calibrado"
            print(f"  puntaje medio {pct:.0%} · seguridad menos acierto {brecha * 100:+.0f} pts ({juicio})")
            letra = [r for r in rs if r["letra"]]
            if letra:
                ok = sum(r["letra"] == "si" for r in letra) / len(letra)
                just = sum(r["pct"] for r in letra) / len(letra)
                print(f"  letra correcta {ok:.0%} · puntos con justificación {just:.0%}")
        debiles = sorted((por_id[t["id"]][-1]["pct"], t["id"], t["tema"], por_id[t["id"]][-1]["ayuda"])
                         for t in vistas if t not in dom)
        if debiles:
            print("  por repetir: " + " · ".join(
                f"{i} {tema} ({x:.0%}{' con ayuda' if ay else ''})" for x, i, tema, ay in debiles[:4]))


def simular(dias, p_ok=0.6, semilla=1, silencio=False):
    """Recorre los días con aciertos al azar y cuenta cuántas veces se alcanza a ver cada tarjeta."""
    azar = random.Random(semilla)
    tarjetas, reg = cargar(), []
    maximo = 0
    for k in range(dias):
        d = INICIO + dt.timedelta(days=k)
        if d not in _FECHAS:
            _FECHAS[d] = fechas_prueba(d)
        ids, _ = elegir(d, tarjetas, reg, _FECHAS[d])
        maximo = max(maximo, len(ids))
        if not silencio:
            print(f"{agenda.corta(d)}: {' '.join(ids) or '—'}")
        for i in ids:
            pct = 1.0 if azar.random() < p_ok else azar.choice([0.2, 0.5, 0.7])
            reg.append({"fecha": d, "id": i, "pct": pct, "seguridad": 60, "ayuda": False})
    veces = {i: sum(r["id"] == i for r in reg) for i in tarjetas}
    if not silencio:
        for ramo in dict.fromkeys(t["ramo"] for t in tarjetas.values()):
            v = [veces[i] for i, t in tarjetas.items() if t["ramo"] == ramo]
            print(f"{ramo}: {len(v)} tarjetas · vistas 0 veces {v.count(0)}, 1 vez {v.count(1)}, 2 o más {sum(x > 1 for x in v)}")
    return veces, maximo


def revisar():
    malas, tarjetas = [], cargar()
    for i, t in tarjetas.items():
        if t.get("mala"):
            malas.append(f"{i}: encabezado o identificador malo")
            continue
        for s in ("pregunta", "pauta", "error típico"):
            if not t["sec"].get(s):
                malas.append(f"{i}: falta «{s}»")
        suma = sum(int(x) for x in re.findall(r"^- \((\d+)\)", t["sec"].get("pauta", ""), re.M))
        if suma != t["max"]:
            malas.append(f"{i}: la pauta suma {suma} y la tarjeta vale {t['max']}")
    for r in leer_registro():
        if r["id"] not in tarjetas:
            malas.append(f"registro: {r['id']} no existe")
    print(f"{len(tarjetas)} tarjetas · " + ("todo en orden" if not malas else f"{len(malas)} problema(s)"))
    for m in malas:
        print("  " + m)
    return not malas


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] in ("-h", "--help", "ayuda"):
        print(__doc__)
        return
    cmd, resto = argv[0], argv[1:]
    con_valor = ("--seg", "--letra", "--fecha", "--obs", "--min")
    opc, pos, k = {}, [], 0
    while k < len(resto):
        if resto[k] in con_valor:
            opc[resto[k]] = resto[k + 1] if k + 1 < len(resto) else ""
            k += 2
        elif resto[k].startswith("--"):
            opc[resto[k]] = ""
            k += 1
        else:
            pos.append(resto[k])
            k += 1
    d = agenda.fecha(opc["--fecha"]) if opc.get("--fecha") else dt.date.today()
    if cmd == "hoy":
        hoy(agenda.fecha(pos[0]) if pos else d)
    elif cmd == "ver" and pos:
        mostrar(buscar(cargar(), pos[0]))
    elif cmd == "pauta" and pos:
        pauta(pos[0])
    elif cmd == "nota" and len(pos) >= 2:
        nota(pos[0], pos[1], opc, d)
    elif cmd == "cierre":
        cierre(opc, d)
    elif cmd == "estado":
        estado(d)
    elif cmd == "simular":
        simular(int(pos[0]) if pos else 19)
    elif cmd == "revisar":
        sys.exit(0 if revisar() else 1)
    else:
        sys.exit(f"comando desconocido o incompleto: {cmd}\n{__doc__}")


if __name__ == "__main__":
    main(sys.argv[1:])
