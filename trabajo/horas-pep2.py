"""Horas minimas por PEP 2.
p = fraccion de puntos que se sacaria hoy por tema. Una sesion cierra una parte f de la distancia hasta TECHO.
Se elige siempre la sesion que mas nota sube por minuto (respetando 'despues de').
Los p y los f son juicio de Claude a partir de pruebas corregidas: sirven para ordenar y dar rangos, no como dato exacto."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
TECHO = 0.88
lin = lambda p: 1 + 6*p                                            # Macro y Micro: 11/60=2,1 ; 57/60=6,7 ; 42/60=5,2
e60 = lambda p: 1 + 3*p/0.6 if p < .6 else 4 + 3*(p-.6)/.4         # Econometria: exigencia 60 % (supuesta en el proyecto)
# ramo: (escala, meta, {tema: (peso, p_hoy)}, [(id, min, {tema: f}, despues_de)])
R = {
"Macro II": (lin, 5.2, {   # pesos = suma de probabilidades del motor (prediccion 25-12) por grupo, normalizada
   "firma y monopolista":(101,.50), "arbitraje y P_A":(83,.40), "crecimiento esperado":(66,.35),
   "Romer vs Schumpeter":(80,.45), "pais en desarrollo":(150,.50), "Romer":(44,.60), "Ramsey (si se pasa)":(92,.10)},
  [("repaso diario",90,{"firma y monopolista":.3,"arbitraje y P_A":.4,"crecimiento esperado":.3,"Romer vs Schumpeter":.35,"pais en desarrollo":.4,"Romer":.3},None),
   ("ayudantia 5, preg. 1-7",30,{"firma y monopolista":.55},None),
   ("ayudantia 5, preg. 8-11",30,{"arbitraje y P_A":.4,"crecimiento esperado":.6,"Romer vs Schumpeter":.15},None),
   ("Control 3 solo",30,{"pais en desarrollo":.45,"firma y monopolista":.15,"arbitraje y P_A":.15},None),
   ("simulacro sin la preg. 4",70,{"firma y monopolista":.2,"arbitraje y P_A":.25,"Romer vs Schumpeter":.35,"pais en desarrollo":.25},None),
   ("corregir y rehacer",60,{"firma y monopolista":.25,"arbitraje y P_A":.35,"crecimiento esperado":.15,"Romer vs Schumpeter":.35,"pais en desarrollo":.35},"simulacro sin la preg. 4"),
   ("de memoria, vispera",30,{"arbitraje y P_A":.25,"crecimiento esperado":.25,"pais en desarrollo":.2},None),
   ("Ramsey, si se pasa",45,{"Ramsey (si se pasa)":.45},None),
   ("PEP 1, preg. 3-6",30,{"firma y monopolista":.2,"arbitraje y P_A":.15,"Romer":.3},None),
   ("preg. 4 del simulacro (s_R)",20,{"Romer vs Schumpeter":.12},None),
   ("Controles 1 y 2",30,{"pais en desarrollo":.08,"Romer":.25},None)]),
"Micro II": (lin, 5.2, {   # 85 % en el Control 2 (10-12), con olvido; colusion no vista en clase
   "oligopolio, cuentas":(38,.72), "oligopolio, comentes":(20,.55), "cartel y colusion":(30,.35), "lo del 7-01":(12,.15)},
  [("repaso diario",70,{"oligopolio, cuentas":.3,"oligopolio, comentes":.35,"cartel y colusion":.45,"lo del 7-01":.2},None),
   ("simulacro",80,{"oligopolio, cuentas":.3,"oligopolio, comentes":.25,"cartel y colusion":.25},None),
   ("corregir y rehacer",60,{"oligopolio, cuentas":.35,"oligopolio, comentes":.4,"cartel y colusion":.45},"simulacro"),
   ("tarjetas de lo del 7-01",10,{"lo del 7-01":.35},None),
   ("vispera: lo que salio peor",25,{"oligopolio, cuentas":.15,"cartel y colusion":.15,"lo del 7-01":.15},None),
   ("otro matematico",45,{"oligopolio, cuentas":.25},None)]),
"Econometria II": (e60, 4.8, {   # pesos del simulacro; el motor esta en frio (sin pruebas de Pfeng) y no trae series
   "series de tiempo":(33,.30), "DiD y panel":(22,.47), "logit y probit":(24,.60), "clasificacion y scoring":(21,.50)},
  [("repaso diario",115,{"series de tiempo":.35,"DiD y panel":.3,"logit y probit":.3,"clasificacion y scoring":.3},None),
   ("hoja unica",45,{"series de tiempo":.2,"DiD y panel":.2,"logit y probit":.2,"clasificacion y scoring":.2},None),
   ("simulacro P1 y corregir",45,{"series de tiempo":.5},None),
   ("simulacro P2-P5 y corregir",80,{"DiD y panel":.4,"logit y probit":.35,"clasificacion y scoring":.4},None),
   ("rehacer lo que fallo",40,{"series de tiempo":.25,"DiD y panel":.2,"logit y probit":.15,"clasificacion y scoring":.15},"simulacro P2-P5 y corregir"),
   ("otra vuelta completa",60,{"series de tiempo":.15,"DiD y panel":.15,"logit y probit":.15,"clasificacion y scoring":.15},"rehacer lo que fallo")]),
"Historia": (lin, 4.8, {   # 4,2 en la PEP 1 (p ~ .53) con mazo y apuntes; causa desconocida
   "Bretton Woods":(1,.40), "comercio y desarrollo":(1,.40), "planificacion y China":(1.4,.38), "lo que falta bajar":(.8,.30)},
  [("repaso diario",30,{"Bretton Woods":.35,"comercio y desarrollo":.25,"planificacion y China":.25},None),
   ("ver la PEP 1 y HI05 completa",60,{"Bretton Woods":.35,"comercio y desarrollo":.2,"planificacion y China":.2,"lo que falta bajar":.2},None),
   ("HI07 con reloj",30,{"comercio y desarrollo":.4},None),
   ("HI09 y HI10",60,{"planificacion y China":.5},None),
   ("esqueletos, vispera",45,{"Bretton Woods":.15,"comercio y desarrollo":.15,"planificacion y China":.15,"lo que falta bajar":.3},None),
   ("una respuesta mas",30,{"lo que falta bajar":.25},None)]),
}
PESO = {"Macro II": .35, "Micro II": .35, "Econometria II": .40, "Historia": .30}
UMBRAL = .05    # si una hora mas sube la nota final del ramo menos que esto, no vale la pena
def inicio(ramo, dp): return {t: max(0, q+dp) for t, (w, q) in R[ramo][2].items()}
def nota(ramo, p):
    T = R[ramo][2]; return R[ramo][0](sum(T[t][0]*p[t] for t in T)/sum(w for w, _ in T.values()))
def aplica(p, F, k): return {t: p[t] + max(0, TECHO-p[t])*min(.95, F.get(t, 0)*k) for t in p}
def orden(ramo):
    S = R[ramo][3]; p, hechas, pend, o = inicio(ramo, 0), set(), list(S), []
    while pend:
        def val(s):
            m, q = s[1], aplica(p, s[2], 1)
            for x in pend:                                  # un simulacro se valora junto con su correccion
                if x[3] == s[0]: q = aplica(q, x[2], 1); m += x[1]
            return (nota(ramo, q)-nota(ramo, p))/m
        s = max((x for x in pend if x[3] is None or x[3] in hechas), key=val)
        o.append((s, val(s)*60)); p = aplica(p, s[2], 1); hechas.add(s[0]); pend.remove(s)
    return o
def rango(ramo, ids):
    out = []
    for k, dp in ((1, 0), (.65, -.05), (1.2, .05)):
        p = inicio(ramo, dp)
        for s in R[ramo][3]:
            if s[0] in ids: p = aplica(p, s[2], k)
        out.append(nota(ramo, p))
    return out, sum(s[1] for s in R[ramo][3] if s[0] in ids)
NUCLEO = {"Macro II": {"ayudantia 5, preg. 1-7", "ayudantia 5, preg. 8-11", "Control 3 solo"},
          "Micro II": {"simulacro", "corregir y rehacer"},
          "Econometria II": {"simulacro P1 y corregir", "simulacro P2-P5 y corregir"},
          "Historia": {"ver la PEP 1 y HI05 completa", "esqueletos, vispera"}}
SIN = {"Ramsey, si se pasa"}
T3 = [0, 0]
for r in R:
    print(f"\n== {r} · meta {R[r][1]} · umbral {UMBRAL/PESO[r]:.2f} de nota de la PEP por hora")
    ids, m = set(), 0
    for s, g in orden(r):
        ids.add(s[0]); (n, l, h), m = rango(r, ids)
        print(f"  {s[1]:3d} -> {m:3d} min  {n:.1f} [{l:.1f}-{h:.1f}]  +{g:.2f}/h  {'corta' if g*PESO[r] < UMBRAL else 'va   '} {s[0]}")
    todas = {s[0] for s in R[r][3]}
    opt = {s[0] for s, g in orden(r) if g*PESO[r] >= UMBRAL} | {x for x in todas if "simulacro" in x and "preg. 4 " not in x or x.startswith("corregir")}
    for nom, c in (("sin estudiar", set()), ("nucleo", NUCLEO[r]), ("optimo", opt-SIN), ("todo", todas-SIN)):
        (n, l, h), m = rango(r, c); print(f"     {nom:13s} {m:3d} min  {n:.1f} [{l:.1f}-{h:.1f}]")
        if nom == "nucleo": T3[0] += m
        if nom == "optimo": T3[1] += m; print("                   ", sorted(c))
print("\nnucleo", T3[0], "min · optimo", T3[1], "min")
