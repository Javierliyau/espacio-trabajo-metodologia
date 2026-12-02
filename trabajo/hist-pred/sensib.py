import modelo as m
R = {k: k for k in m.UNIDAD}
def T(p): return next(t for t in m.UNIDAD if t.startswith(p+" "))
actual = {T(x) for x in "R1 R2 R3 R4 R7 R11".split()}
propuesto = actual | {T("R5")}
amplio = propuesto | {T("R8")}
puente = amplio | {T("R12")}  # ficha puente patrón oro antes/después de 1914

def correr(nombre):
    m.BANCO.clear()
    print(f"\n### Escenario: {nombre}  pesos U = { {u: round(v,2) for u,v in m.pesos_unidad().items()} }")
    for et, f in [("reparto actual", actual), ("+R5", propuesto), ("+R5 +R8", amplio), ("+R5 +R8 +puente R12", puente)]:
        a,b,c,_ = m.evaluar(f)
        print(f"  {et:22s} ambos {a:5.1%} · ≥1 {b:5.1%} · puntaje {c:5.1%}")
    # greedy desde el reparto actual
    f = set(actual); pasos=[]
    for _ in range(3):
        best = max((t for t in m.UNIDAD if t not in f), key=lambda t: m.evaluar(f|{t})[0])
        f.add(best); pasos.append(best.split()[0])
    print("  greedy desde el actual añade:", " → ".join(pasos))

correr("base")
m.RUBRICA_U["U5"] = (1, 3, 2, 3)   # el profesor pasa la Gran Depresión en clase esta semana
correr("GD pasada en clase")
m.RUBRICA_U["U5"] = (0, 1, 2, 3); m.RUBRICA_U["U2"] = (2, 1, 1, 0)  # Malthus como desarrollo
correr("Malthus pesa más")
m.RUBRICA_U["U2"] = (1, 1, 1, 0); m.KAPPA = 5
correr("incertidumbre alta (kappa 5)")
