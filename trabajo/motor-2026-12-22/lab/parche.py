import re,sys
f="motor.py"; s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# 1 transversales: sin unidad por defecto => el item no cuenta para ninguna unidad
rep('''    if not c:
        c[temario["transversal_por_defecto"]] = 1
    tot = sum(c.values())
''','''    if not c:
        if not temario.get("transversal_por_defecto"):  # fase 9: `false` = no imputar (antes creaba la unidad "false")
            return {}, sin
        c[temario["transversal_por_defecto"]] = 1
    tot = sum(c.values())
''')
# 2 unidades corregidas a mano
rep('''            a = ant_items.get(str(p.get("n")), {})
            items.append({''','''            a = ant_items.get(str(p.get("n")), {})
            us = a.get("unidades_manual") or us  # fase 9: correccion a mano de una etiqueta equivocada
            items.append({''')
rep('''                "bloom_gemini": a.get("bloom_gemini"), "bloom_claude": a.get("bloom_claude")})
''','''                "bloom_gemini": a.get("bloom_gemini"), "bloom_claude": a.get("bloom_claude"),
                **({"unidades_manual": a["unidades_manual"]} if a.get("unidades_manual") else {})})
''')
rep('''"bloom_claude. Se conserva al regenerar."''','''"bloom_claude, unidades_manual (por item). Se conserva al regenerar."''')
# 3 posterior: materia ya evaluada + fuente practica
rep('''    for senal in ("clase", "dijo", "biblio", "cercania"):
        if any(senal in m[u] for u in S):''','''    if ctx.get("evaluadas"):  # v2.0: la materia ya evaluada en este semestre pesa menos que la nueva
        k = PARAM["evaluada"]["lam" if ctx["incierto"] and ctx["clase_eval"] < 2 else "lamf"]
        pi = aplicar_factores(pi, {u: {"evaluada": k if u in ctx["evaluadas"] else 1.0} for u in S}, S)
        pasos.append(("evaluada", pi))
    for senal in ("clase", "dijo", "biblio", "cercania"):
        if any(senal in m[u] for u in S):''')
rep('''        pasos.append(("ayudante", pi))
    return pi, pasos, kap
''','''        pasos.append(("ayudante", pi))
    if ctx.get("practica") and PARAM.get("practica"):  # v2.0: prueba de practica o simulacro oficial (mezcla)
        w, pr = PARAM["practica"]["w"], ctx["practica"]
        t = sum(pr.get(u, 0) for u in S)
        if t > 0:
            pi = {u: (1 - w) * pi[u] + w * pr.get(u, 0) / t for u in S}
            pasos.append(("practica", pi))
    return pi, pasos, max(kap, PARAM.get("kappa_min") or 0)
''')
# 4 plantillas con casilla homologa
rep('''            tot = sum(it["puntos"] for it in ev["items"]) or 1
            out.append([(it["puntos"] / tot, min(2, len(it["unidades"])), it["tipo"]) for it in ev["items"]])
        return out
''','''            tot = sum(it["puntos"] for it in ev["items"]) or 1
            rho = (ctx.get("homologas") or {}).get(ev.get("id"), 0)
            pl = [(it["puntos"] / tot, min(2, len(it["unidades"])), it["tipo"],
                   (rho, it["unidades"]) if rho and it["unidades"] else None) for it in ev["items"]]
            out += [pl] * (PARAM["homologa"]["peso"] if rho else 1)
        return out
''')
rep('''    return [[(0.25, 1, "analisis")] * 4]
''','''    return [[(0.25, 1, "analisis", None)] * 4]
''')
rep('''        for frac, k, _t in rng.choice(plants):
            pesos = th if rep == 1 else [t * (rep if got[u] > 0 else 1) for u, t in zip(S, th)]
            us = muestra_sin_reemplazo(S, pesos, min(k, len(S)), rng)
''','''        for frac, k, _t, hom in rng.choice(plants):
            us = None
            if hom and rng.random() < hom[0]:  # v2.0: la casilla repite la unidad de la prueba homologa
                us = [u for u in hom[1] if u in S][:2]
            if not us:
                pesos = th if rep == 1 else [t * (rep if got[u] > 0 else 1) for u, t in zip(S, th)]
                us = muestra_sin_reemplazo(S, pesos, min(k, len(S)), rng)
''')
# 5 contexto
rep('''    return {"ramo": ramo, "temario": temario, "fecha": fecha, "objetivo": objetivo, "S": S, "origen_S": origen_S,
''','''    homologas = {e["id"]: r for e, r in es_homologa(evs, prof, evaluacion)} if PARAM.get("homologa") else {}
    evaluadas = ya_evaluadas(evs, prof, objetivo, clase_eval, S) \\
        if PARAM.get("evaluada") else []
    return {"homologas": homologas, "evaluadas": evaluadas,
            "ramo": ramo, "temario": temario, "fecha": fecha, "objetivo": objetivo, "S": S, "origen_S": origen_S,
''')
rep('''             antes_de=None, ids=None, incierto=False):''','''             antes_de=None, ids=None, incierto=False):''')
rep('''def alcance_posicion(evs, S, evaluacion):''','''def es_homologa(evs, prof, evaluacion):
    """v2.0: pruebas pasadas del mismo tipo y numero, con la probabilidad de que una casilla repita su unidad."""
    partes, H = (evaluacion or "").split(), PARAM["homologa"]
    if not partes:
        return []
    tipo, num = B.normalizar_tipo(partes[0]), " ".join(partes[1:])
    return [(e, H["rho"] if prof and e["profesor"] == prof else H["rho_otro"]) for e in evs
            if e["tipo"] == tipo and num and str(e.get("numero") or "") == num]


def ya_evaluadas(evs, prof, objetivo, clase_eval, S):
    """v2.0: unidades del alcance de las pruebas de este semestre del mismo nivel o superior (un control no
    descuenta materia de una PEP; la PEP 1 si la descuenta de la PEP 2 y del examen)."""
    vistas = set()
    for e in evs:
        if clave_periodo(e) == objetivo and (not prof or e["profesor"] == prof) and \\
                ORDEN_TIPO.get(e["tipo"], 1) >= min(clase_eval, 1):
            vistas |= set(e["alcance"])
    r = [u for u in S if u in vistas]
    return r if len(r) < len(S) else []


# v2.0: fraccion del programa pasada al llegar a cada prueba (prior; manda el historial del ramo cuando existe)
FRAC_POSICION = {("0", "1"): 0.30, ("0", "2"): 0.60, ("0", "3"): 0.80, ("0", "4"): 0.90, ("1", "1"): 0.50,
                 ("1", "2"): 0.95, ("1", "3"): 1.0}


def base_posicion(temario_orden, S, tipo, num):
    """P(u ya pasada | posicion en el programa): logistica suave alrededor de la fraccion tipica."""
    fr = FRAC_POSICION.get((str(ORDEN_TIPO.get(tipo, 1)), num))
    if fr is None:
        return None
    n, C = len(temario_orden), PARAM["posicion_prior"]
    return {u: C["piso"] + (1 - C["piso"]) / (1 + math.exp((temario_orden.index(u) / n - fr) / C["s"])) for u in S}


def alcance_posicion(evs, S, evaluacion, temario=None):''')
rep('''    if not iguales:
        return None
    clase = ORDEN_TIPO.get(tipo, 1)
''','''    previa = base_posicion(temario["orden"], S, tipo, num) if temario and PARAM.get("posicion_prior") else None
    if not iguales:
        return previa
    clase = ORDEN_TIPO.get(tipo, 1)
''')
rep('''    a = PARAM["alcance_posicion"]["a"]
    return {u: (sum(u in e["alcance"] for e in iguales) + a * base) / (len(iguales) + a) for u in S}
''','''    a = PARAM["alcance_posicion"]["a"]
    return {u: (sum(u in e["alcance"] for e in iguales) + a * (previa[u] if previa else base)) / (len(iguales) + a)
            for u in S}
''')
rep('''    q_pos = alcance_posicion(evs, S, evaluacion) \\''','''    q_pos = alcance_posicion(evs, S, evaluacion, temario) \\''')
rep('''"remuestreos_etiqueta", "alcance_posicion", "por_ramo", "repeticion", "frio_banco")''','''"remuestreos_etiqueta", "alcance_posicion", "por_ramo", "repeticion", "frio_banco",
                 "homologa", "evaluada", "posicion_prior", "practica", "kappa_min")''')
rep('''"cercania": "×cercanía", "ayudante": "×simulacro"}''','''"cercania": "×cercanía", "ayudante": "×simulacro", "evaluada": "×ya evaluada", "practica": "+práctica"}''')
open(f,"w",encoding="utf-8",newline="\r\n").write(s)
