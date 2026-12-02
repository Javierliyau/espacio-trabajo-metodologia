import modelo as m
OTRA = 0.12  # peso, dentro de cada unidad, de una pregunta que no está en la lista
for u, d in m.TEMAS.items():
    for t in d: d[t] *= (1 - OTRA)
    d[f"X{u[-1]} otra pregunta de la unidad {u[-1]}"] = OTRA
m.UNIDAD = {t: u for u, d in m.TEMAS.items() for t in d}
T=lambda p: next(t for t in m.UNIDAD if t.startswith(p+" "))
S=lambda s:{T(x) for x in s.split()}
planes=[("v1 R1 R2 R4","R1 R2 R4"),("reparto actual","R1 R2 R3 R4 R7 R11"),("+R5","R1 R2 R3 R4 R7 R11 R5"),
 ("+R5 R8","R1 R2 R3 R4 R7 R11 R5 R8"),("+R5 R9","R1 R2 R3 R4 R7 R11 R5 R9"),("+R5 R12","R1 R2 R3 R4 R7 R11 R5 R12"),
 ("+R5 R8 R12","R1 R2 R3 R4 R7 R11 R5 R8 R12"),("+R5 R9 R12","R1 R2 R3 R4 R7 R11 R5 R9 R12"),
 ("+R5 R8 R9 R12","R1 R2 R3 R4 R7 R11 R5 R8 R9 R12"),("todas las R","R1 R2 R3 R4 R5 R6 R7 R8 R9 R10 R11 R12")]
def run(nombre):
    m.BANCO.clear()
    _,_,_,marg=m.evaluar(set())
    print(f"\n### {nombre} U={ {u:round(v,2) for u,v in m.pesos_unidad().items()} }")
    if nombre=="base":
        for t,p in sorted(marg.items(), key=lambda x:-x[1]): print(f"  {p:5.1%} {t}")
        print("  suma", round(sum(marg.values()),2))
    for n,s in planes:
        a,b,c,_=m.evaluar(S(s)); print(f"  {n:16s} ambos {a:5.1%} ≥1 {b:5.1%} puntaje {c:5.1%}")
run("base")
m.RUBRICA_U["U5"]=(1,3,2,3); run("GD en clase")
m.RUBRICA_U["U5"]=(0,1,2,3); m.RUBRICA_U["U2"]=(2,1,1,0); run("Malthus pesa más")
m.RUBRICA_U["U2"]=(1,1,1,0); m.KAPPA=5; run("kappa 5")
