"""Parche 2: compuerta con miradas fijas, --practica / --ya-evaluada, lista de homologas, sin sincronizar en copias."""
import pathlib, json
D = pathlib.Path(__file__).parent / "scripts"
def cambia(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a[:90]); return t.replace(a, b)
t = (D/"motor.py").read_bytes().decode("utf-8").replace("\r\n", "\n")
# 1. IC con cola configurable
t = cambia(t, '''def boot_dif(a, b, rng):
    """IC 90 % de media(a) - media(b), pareado, remuestreando pruebas."""''',
'''def boot_dif(a, b, rng, cola=0.05):
    """IC (1 - 2*cola) de media(a) - media(b), pareado, remuestreando pruebas. Por defecto, 90 %."""''')
t = cambia(t, "return ds[int(0.05 * BT_BOOT)], ds[int(0.95 * BT_BOOT) - 1]",
              "return ds[int(cola * BT_BOOT)], ds[int(round((1 - cola) * BT_BOOT)) - 1]")
# 2. compuerta
t = cambia(t, "def compuerta(filas_c, filas_r, semilla=7):", '''def mirada(n):
    """Fase 9: la compuerta solo decide en tamanos fijados de antemano (12, 18, 25 y despues cada 6 pruebas).
    Mirar en cada prueba nueva con IC 90 % daba 21,6 % de falsos ganadores en simulacion; asi, 6,8 %."""
    if n < MIRADAS[0]:
        return 0
    if n < MIRADAS[-1]:
        return max(m for m in MIRADAS if m <= n)
    return MIRADAS[-1] + (n - MIRADAS[-1]) // MIRADA_PASO * MIRADA_PASO


def ya_mirado(ent, campeon, n):
    """Este retador ya gasto la mirada vigente contra este mismo campeon."""
    return any(r.get("contra") == campeon and mirada(r.get("n") or 0) == mirada(n) and r.get("regla") == "fase9"
               for r in ent.get("resultados") or [])


def compuerta(filas_c, filas_r, semilla=7):''')
t = cambia(t, 'ic = boot_dif(a, b, random.Random(f"{semilla}-compuerta"))',
              'ic = boot_dif(a, b, random.Random(f"{semilla}-compuerta"), COLA_GATE)')
t = cambia(t, 'motivos.append("el IC 90 % del Brier no queda entero bajo 0")',
              'motivos.append("el IC 96 % del Brier no queda entero bajo 0")')
t = cambia(t, 'GATE_N, GRID, SD_PRIOR = 5, (1.0, 0.5, 2.0), 0.5',
 'GATE_N, GRID, SD_PRIOR = 12, (1.0, 0.5, 2.0), 0.5\nMIRADAS, MIRADA_PASO, COLA_GATE = (12, 18, 25), 6, 0.02  # fase 9')
t = cambia(t, '"ic90": list(ic) if ic else None', '"regla": "fase9", "ic96": list(ic) if ic else None')
t = cambia(t, '''        g = compuerta(filas_c, fr)
        ent["resultados"].append(dict(g, fecha=hoy, contra=campeon))
        ent["estado"] = "archivado"
        ic = f"[{g['ic90'][0]:+.4f}, {g['ic90'][1]:+.4f}]" if g["ic90"] else "—"''',
'''        g = compuerta(filas_c, fr)
        if ya_mirado(ent, campeon, g["n"]):
            print(f"  v{ent['version']}: ya se miro con n = {mirada(g['n'])} contra v{campeon}; toca de nuevo en "
                  f"n = {next(k for k in range(g['n'] + 1, g['n'] + 20) if mirada(k) > mirada(g['n']))}")
            ent["estado"] = "archivado"
            continue
        ent["resultados"].append(dict(g, fecha=hoy, contra=campeon))
        ent["estado"] = "archivado"
        ic = f"[{g['ic96'][0]:+.4f}, {g['ic96'][1]:+.4f}]" if g["ic96"] else "—"''')
t = cambia(t, "ΔBrier {g['dif_brier']:+.4f} IC90 {ic}", "ΔBrier {g['dif_brier']:+.4f} IC96 {ic}")
# 3. senales nuevas por linea de comandos
t = cambia(t, "    res = predecir(ctx, args.semilla, args.corridas or CORRIDAS)\n    ayud =", '''    ctx["practica"] = leer_practica(getattr(args, "practica", None), ctx["S"])
    if getattr(args, "ya_evaluada", None) is not None and PARAM.get("evaluada"):  # manda sobre lo detectado
        ctx["evaluadas"] = [u for u in lista(args.ya_evaluada) if u in ctx["S"]]
        if len(ctx["evaluadas"]) == len(ctx["S"]):
            ctx["evaluadas"] = []
    res = predecir(ctx, args.semilla, args.corridas or CORRIDAS)
    ayud =''')
t = cambia(t, "def cmd_predecir(args):", '''def leer_practica(s, S):
    """'U1=.3,U2=.7' o 'U1,U2' -> reparto de puntos de la prueba de practica (oficial) dentro del alcance."""
    out = {}
    for x in (s or "").split(","):
        if x.strip():
            u, _, v = x.partition("=")
            u = u.strip().upper()
            if u not in S:
                sys.exit(f"--practica: {u} no esta en el alcance ({', '.join(S)}).")
            try:
                out[u] = float(v) if v.strip() else 1.0
            except ValueError:
                sys.exit(f"--practica: '{x.strip()}' no se entiende; usa U1=0.3,U2=0.7.")
            if not 0 <= out[u] < math.inf:
                sys.exit(f"--practica: el valor de {u} debe ser un numero positivo.")
    return out or None


def cmd_predecir(args):''')
t = cambia(t, '''    if ctx.get("sombra"):  # fase 8 (C): no es el pronostico oficial; se congela para poder medirlo
''', '''    for k in ("practica", "evaluadas"):  # fase 9: se congelan para repetir el pronostico tal cual
        if ctx.get(k):
            data[k] = ctx[k]
    if ctx.get("sombra"):  # fase 8 (C): no es el pronostico oficial; se congela para poder medirlo
''')
t = cambia(t, '''    ctx["sen"] = sen_de_json(reg["sen"]) if reg.get("sen") else sen_vacia()
    return ctx
''', '''    ctx["sen"] = sen_de_json(reg["sen"]) if reg.get("sen") else sen_vacia()
    ctx["practica"] = reg.get("practica")
    if "evaluadas" in reg and PARAM.get("evaluada"):
        ctx["evaluadas"] = reg["evaluadas"]
    return ctx
''')
# 4. preguntas de la prueba homologa
t = cambia(t, '''    L += ["", "## Preguntas pasadas para practicar (no entran a la probabilidad)", ""]
''', '''    L += lineas_homologas(ctx)
    L += ["", "## Preguntas pasadas para practicar (no entran a la probabilidad)", ""]
''')
t = cambia(t, "def leer_practica(s, S):", '''def lineas_homologas(ctx):
    """v2.0: la misma prueba (tipo y numero) de semestres anteriores, la mas reciente primero."""
    hom = ctx.get("homologas") or {}
    evs = sorted([e for e in ctx["evs_prof"] + ctx["evs_ramo"] if hom.get(e.get("id"))],
                 key=clave_orden, reverse=True)
    if not evs:
        return []
    L = ["", "## Primero esto: la misma prueba de semestres anteriores", "",
         "El modelo supone que cada pregunta de la prueba puede copiar la unidad de su par de otro año "
         "(probabilidad entre paréntesis; es de la unidad y el tipo, no del enunciado literal).", ""]
    for e in evs[:2]:
        L.append(f"**`{e['id']}`** ({hom[e['id']] * 100:.0f} % por pregunta"
                 + ("" if e in ctx["evs_prof"] else ", otro profesor") + ")")
        for it in e["items"]:
            us = [u for u in it["unidades"] if u in ctx["S"]]
            L.append(f"- {it['n']} · {'/'.join(us) or 'fuera del alcance'} ({it['tipo']}): {it['enunciado'][:160]}")
        L.append("")
    return L[:-1]


def leer_practica(s, S):''')
(D/"motor.py").write_bytes(t.replace("\n", "\r\n").encode("utf-8"))
b = (D/"banco.py").read_bytes().decode("utf-8"); crlf = "\r\n" in b; b = b.replace("\r\n", "\n")
b = cambia(b, '''    p.add_argument("--ayudante-fuente", help="de donde sale el simulacro")
''', '''    p.add_argument("--ayudante-fuente", help="de donde sale el simulacro")
    p.add_argument("--practica", help="prueba de practica oficial: reparto de puntos, p. ej. U1=0.3,U2=0.7 (fase 9)")
    p.add_argument("--ya-evaluada", help="unidades ya evaluadas en este semestre, p. ej. U1,U2; '' = ninguna (fase 9)")
''')
b = cambia(b, '''    ind = ind or leer_indice()
    for ramo, carpeta in leer_enlaces().items():
        origen, destino''', '''    if os.environ.get("BANCO_DIR"):  # copia de prueba: nunca toca los proyectos enlazados
        return
    ind = ind or leer_indice()
    for ramo, carpeta in leer_enlaces().items():
        origen, destino''')
(D/"banco.py").write_bytes((b.replace("\n", "\r\n") if crlf else b).encode("utf-8"))
v = json.loads((D/"versiones/v2.0.json").read_text(encoding="utf-8"))
v["beta"]["clase"] = 0.5; v["homologa"] = {"rho": .5, "rho_otro": .29, "peso": 2}
v["evaluada"] = {"lam": .6, "lamf": .6}; v.pop("kappa_min", None)
(D/"versiones/v2.0.json").write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok")
