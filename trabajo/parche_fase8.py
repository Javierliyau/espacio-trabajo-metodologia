import sys
f=sys.argv[1]; s=open(f,encoding="utf-8",newline="").read()
crlf="\r\n" in s; s=s.replace("\r\n","\n")
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# A y B
rep('    return [[(0.25, 1, "analisis")] * 4]\n','''    if PARAM.get("frio_banco"):  # fase 8 (B): ramo sin historia -> pruebas anteriores del mismo tipo de otros ramos
        p = de(plantillas_banco(ctx), True)
        if p:
            return p
    return [[(0.25, 1, "analisis")] * 4]


def plantillas_banco(ctx):
    """Pruebas completas de los otros ramos del banco, solo las anteriores a la que se predice."""
    out = []
    for f in sorted(B.BANCO.glob("*/Motor/items.json")):
        if B.normal(f.parent.parent.name) == B.normal(B.limpio(ctx["ramo"])):
            continue
        for ev in leer(f, {"evaluaciones": {}})["evaluaciones"].values():
            p, fe = clave_periodo(ev), fecha_de(ev.get("fecha"))
            if ev["items"] and not ev.get("parcial") and \\
                    ((fe and fe < ctx["fecha"]) or (not fe and p and p < ctx["objetivo"])):
                out.append(ev)
    return out
''')
rep('def simular(pis, kap, plants, S, rng, n):\n','''def simular(pis, kap, plants, S, rng, n, rep=1.0):
    """rep < 1 (fase 8, A): una unidad ya usada en la prueba pesa rep en las preguntas siguientes (cobertura).
    Las lineas base usan rep = 1, como siempre."""
''')
rep('''            us = muestra_sin_reemplazo(S, th, min(k, len(S)), rng)
''','''            pesos = th if rep == 1 else [t * (rep if got[u] > 0 else 1) for u, t in zip(S, th)]
            us = muestra_sin_reemplazo(S, pesos, min(k, len(S)), rng)
''')
rep('simular(pis, kap, plants, ctx["S"], rng, corridas)}','simular(pis, kap, plants, ctx["S"], rng, corridas, PARAM.get("repeticion", 1.0))}')
rep('simular(pis, kap, plantillas(ctx), ctx["S"], rng, corridas)\n','simular(pis, kap, plantillas(ctx), ctx["S"], rng, corridas, PARAM.get("repeticion", 1.0))\n')
# C
rep('''            pasos.append((senal, pi))
    return pi, pasos, kap
''','''            pasos.append((senal, pi))
    if ctx.get("ayudante"):  # fase 8 (C): solo en la corrida en sombra
        k = acot(math.exp(BETA.get("ayudante", BETA_AYUDANTE) * esc["fb"]))
        pi = aplicar_factores(pi, {u: {"ayudante": k if u in ctx["ayudante"] else 1.0} for u in S}, S)
        pasos.append(("ayudante", pi))
    return pi, pasos, kap
''')
rep('PESO_FORMATO = 2.0\n','''PESO_FORMATO = 2.0
BETA_AYUDANTE = 0.5  # fase 8 (C): simulacro del ayudante, igual que `clase`; en sombra hasta >= 8 resoluciones
VIGENCIA_DIAS = 7    # fase 8 (D)
''')
rep('''        "factores_central": {u: {k: round(v, 4) for k, v in m[u].items()} for u in S}}
    f = B.BANCO''','''        "factores_central": {u: {k: round(v, 4) for k, v in m[u].items()} for u in S}}
    if ctx.get("sombra"):  # fase 8 (C): no es el pronostico oficial; se congela para poder medirlo
        data["sombra_ayudante"] = ctx["sombra"]
    f = B.BANCO''')
rep('''    destino = B.BANCO / B.limpio(ramo) / f"PREDICCION - {B.limpio(args.evaluacion)}.md"
''','''    ayud = [u for u in lista(getattr(args, "ayudante", None)) if u in ctx["S"]]
    if ayud:
        rs = predecir(dict(ctx, ayudante=ayud), args.semilla, args.corridas or CORRIDAS)["central"]["sim"]
        ctx["sombra"] = {"unidades": ayud, "fuente": getattr(args, "ayudante_fuente", None), "beta": BETA_AYUDANTE,
                         "central": {u: {"p": round(rs[u]["p"], 4), "e": round(rs[u]["e"], 4)} for u in ctx["S"]}}
    destino = B.BANCO / B.limpio(ramo) / f"PREDICCION - {B.limpio(args.evaluacion)}.md"
''')
rep('''          + (" (con senal de formato)" if ctx["formato"] else " (sin senal de formato)"))
''','''          + (" (con senal de formato)" if ctx["formato"] else " (sin senal de formato)"))
    if ctx.get("sombra"):
        so = ctx["sombra"]["central"]
        print("En sombra, con el simulacro del ayudante: "
              + ", ".join(f"{u} {r5(so[u]['p'])} %" for u in sorted(so, key=lambda u: -so[u]["e"])))
''')
rep('''    fm = ctx.get("formato")
    L += ["", "## Tipo y nivel''','''    if ctx.get("sombra"):
        so = ctx["sombra"]
        L += ["", "### Con el simulacro del ayudante (en sombra)", "",
              f"Unidades del simulacro: {', '.join(so['unidades'])}"
              + (f". Fuente: {so['fuente']}" if so.get("fuente") else "")
              + ". Todavía no cambia el pronóstico oficial: se guarda para medir si ayuda.", "",
              "| Unidad | P(entra) oficial | P(entra) con el simulacro |", "|---|---|---|"]
        L += [f"| {u} {tem['por_id'][u]['nombre']} | {r5(c['sim'][u]['p'])} % | {r5(so['central'][u]['p'])} % |"
              for u in sorted(S, key=lambda u: -so["central"][u]["e"])]
    fm = ctx.get("formato")
    L += ["", "## Tipo y nivel''')
# D
rep('''    st = estado_campeon()
    if st.get("ultimo_ciclo"):
        out.append(''','''    out += lineas_vigencia()
    st = estado_campeon()
    if st.get("ultimo_ciclo"):
        out.append(''')
rep('''def lineas_estado():
''','''def lineas_vigencia():
    """Fase 8 (D): predicciones de pruebas futuras que ya quedaron viejas."""
    out, hoy = [], date.today()
    for t in sorted(B.BANCO.glob("*/Predicciones")):
        ramo, ultimas = t.parent.name, {}
        for r in registros(ramo):
            k = clave_prueba(r)
            if k not in ultimas or r["emitida"] > ultimas[k]["emitida"]:
                ultimas[k] = r
        for r in ultimas.values():
            if fecha_de(r["fecha_prueba"]) < hoy:
                continue
            dias, porq = (hoy - fecha_de(r["emitida"][:10])).days, []
            if dias > VIGENCIA_DIAS:
                porq.append(f"tiene {dias} dias")
            if r["hash_datos"] != hash_datos(r["ramo"]):
                porq.append("cambiaron los insumos")
            if porq:
                out.append(f"Prediccion desactualizada: {r['ramo']} · {r['evaluacion']} ({r['fecha_prueba']}): "
                           f"{' y '.join(porq)}. Corre `motor senales` y `predecir` de nuevo.")
    return out


# ------------------------------------------- ejercicios concretos (fase 8, E)
FUENTES_EJ = ("lamina", "libro", "ayudantia", "simulacro", "profesor")
ESTADOS_EJ = ("hecho", "con ayuda", "pendiente", "descartado")


def ejercicios(ramo, temario, args):
    """Ordena ejercicios concretos por cuantas fuentes independientes los traen. No es una probabilidad."""
    datos = leer(Path(args.archivo))
    cs = (datos or {}).get("ejercicios") or []
    if not cs:
        sys.exit('El archivo debe traer {"ejercicios": [{"id", "texto", "unidad", "fuentes": [...], "estado"}]}.')
    for c in cs:
        malas = [x for x in c.get("fuentes", []) if x not in FUENTES_EJ]
        if malas or c.get("estado", "pendiente") not in ESTADOS_EJ or c.get("unidad") not in temario["por_id"]:
            sys.exit(f"{c.get('id')}: fuentes {FUENTES_EJ}, estado {ESTADOS_EJ}, unidad del temario.")
        c["estado"], c["n_fuentes"] = c.get("estado", "pendiente"), len(set(c.get("fuentes", [])))
    if len({c["id"] for c in cs}) != len(cs):
        sys.exit("Hay id repetidos.")
    cs.sort(key=lambda c: (-c["n_fuentes"], ESTADOS_EJ.index(c["estado"]) == 0, c["id"]))
    alerta = [c for c in cs if c["n_fuentes"] >= 2 and c["estado"] != "hecho"]
    ahora, base = datetime.now(), B.BANCO / B.limpio(ramo)
    L = [f"# Ejercicios concretos · {args.evaluacion} · {ramo}", "",
         f"Generado {ahora:%Y-%m-%d %H:%M}. Orden por número de fuentes independientes que traen el mismo ejercicio. "
         "**No es una probabilidad**: todavía no se sabe cuántos de los señalados caen.", "",
         "| # | Ejercicio | Unidad | Fuentes | Estado |", "|---|---|---|---|---|"]
    L += [f"| {k} | {c['texto']} | {c['unidad']} | {c['n_fuentes']}: {', '.join(c.get('fuentes', []))} | {c['estado']} |"
          for k, c in enumerate(cs, 1)]
    L += ["", "## ⚠ En dos o más fuentes y sin dominar", ""] + \\
         ([f"- {c['texto']} ({c['estado']})" for c in alerta] or ["- Ninguno."])
    md = base / f"EJERCICIOS - {B.limpio(args.evaluacion)}.md"
    md.write_text("\\n".join(L) + "\\n", encoding="utf-8")
    reg = base / "Motor" / "Ejercicios" / f"{ahora:%Y%m%d-%H%M%S}-{B.slug(args.evaluacion)}.json"
    reg.parent.mkdir(parents=True, exist_ok=True)
    escribir_inmutable(reg, {"emitida": ahora.isoformat(timespec="seconds"), "evaluacion": args.evaluacion,
                             "nota": datos.get("nota"), "ejercicios": cs})
    print(f"ok {md}\\nregistro {reg.name}: {len(cs)} ejercicios, {len(alerta)} en >= 2 fuentes y sin dominar")
    for c in alerta:
        print(f"  ! {c['id']} ({c['n_fuentes']} fuentes, {c['estado']}): {c['texto']}")


def lineas_estado():
''')
rep('''    elif args.accion == "dominio":
        anotar''','''    elif args.accion == "ejercicios":
        if not (args.evaluacion and args.archivo):
            sys.exit("Faltan --evaluacion o --archivo.")
        ejercicios(ramo, temario, args)
    elif args.accion == "dominio":
        anotar''')
rep('"biblio": "×bibliografía", "cercania": "×cercanía"}','"biblio": "×bibliografía", "cercania": "×cercanía", "ayudante": "×simulacro"}')
open(f,"w",encoding="utf-8",newline="").write(s.replace("\n","\r\n") if crlf else s)
