import wf; M=wf.M; a,b=wf.V("1.1"),wf.V("2.0")
for s in (7,1,11,23):
    A,B=M.walk_forward(a,wf.D,semilla=s),M.walk_forward(b,wf.D,semilla=s); g=M.compuerta(A,B); print(s,round(g["dif_brier"],4),[round(x,4) for x in g["ic96"]],round(g["cuad_retador"]-g["cuad_campeon"],4),g["pasa"])
    if s==7: A7,B7=A,B
k=lambda f:(f["ramo"],f["id"],f["modo"]); r={k(f):f for f in B7}
D=[(f["brier"]-r[k(f)]["brier"],f["ramo"],f["id"],f["modo"]) for f in A7 if f["brier"] is not None]
T=sum(d[0] for d in D); print("mejoran",sum(d[0]>.0005 for d in D),"empeoran",sum(d[0]<-.0005 for d in D)); print("sacando la mejor:",round((T-max(D)[0])/(len(D)-1),4),"sin las 3 mejores:",round((T-sum(sorted([d[0] for d in D])[-3:]))/(len(D)-3),4))
for d in sorted(D)[:4]+sorted(D)[-4:]: print(round(d[0],3),d[1:])
for n,F in (("v1.1",A7),("v2.0",B7)):
    m=M.metricas([f for f in F if f["brier"] is not None]); m2=M.metricas([f for f in F if f["cuad"] is not None]); print(n,"top1",round(m2["top1"],3),"top2",round(m2["top2"],3),"log",round(m["log"],3))
    fs=m["fs"]
    for lo,hi in ((0,.4),(.4,.6),(.6,.8),(.8,1.01)):
        q=[x for x in fs if lo<=x[0]<hi]; print("  ",lo,hi,len(q),"dicho",round(sum(x[0] for x in q)/max(1,len(q)),2),"paso",round(sum(x[1] for x in q)/max(1,len(q)),2))
from collections import Counter
# uniforme 0.5 y frecuencia base
fs=M.metricas([f for f in B7 if f["brier"] is not None])["fs"]; print("base 0,5:",.25,"tasa media",round(sum(y for _,y in fs)/len(fs),2))
