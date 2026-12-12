import sys,importlib.util,json,random
SC=r"C:\Users\javie\.claude\skills\banco-evaluaciones\scripts"; OLD=r"C:\Espacio de trabajo Metodologia de estudio\trabajo\respaldo-motor-2026-12-12"
sys.path.insert(0,SC)
import motor as N
sp=importlib.util.spec_from_file_location("viejo",OLD+r"\motor.py"); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
d=N.cargar_datos(); P=N.cargar_version("1.1")
fo=V.walk_forward(V.cargar_version("1.1"),d); fc=N.walk_forward(P,d)
print("campeon identico al de antes:",[(x["p"],x["sh"]) for x in fo]==[(x["p"],x["sh"]) for x in fc],len(fc))
print("campeon",N.resumen_filas(fc))
A=dict(P,repeticion=0.5); AB=dict(A,frio_banco=True); B1=dict(P,frio_banco=True)
for n,Q in (("A cobertura",A),("B arranque",B1),("A+B",AB)):
    fr=N.walk_forward(Q,d); g=N.compuerta(fc,fr); print(n,{k:(round(v,4) if isinstance(v,float) else v) for k,v in g.items()})
    k=lambda f:(f["ramo"],f["id"],f["modo"]); r={k(f):f for f in fr}
    for ramo in sorted({f["ramo"] for f in fc}):
        ps=[(r[k(f)]["brier"],f["brier"]) for f in fc if f["ramo"]==ramo and f["brier"] is not None]
        print("   ",ramo,len(ps),"dif",round(sum(a-b for a,b in ps)/len(ps),4),"mejora en",sum(a<b-1e-9 for a,b in ps),"empeora en",sum(a>b+1e-9 for a,b in ps))
    if n=="A cobertura":
        for et,F in (("campeon",fc),("A",fr)):
            x=[f for f in F if f["brier"] is not None]; print("    unidades esperadas/reales",et,round(sum(sum(f["p"].values()) for f in x)/len(x),2),round(sum(sum(N.entro(f,u) for u in f["S"]) for f in x)/len(x),2))
