import json,glob,collections,sys,math,os
import numpy as np
sys.stdout.reconfigure(encoding="utf-8"); import lote
real={"efpar":0,"mpl":0,"logit":1,"mv":1,"roc":1,"did":1,"c_kielmc":1,"c_mroz":1}
R=collections.defaultdict(lambda: collections.defaultdict(list))
for f in glob.glob("resp/*.json"):
    t,p,k=os.path.basename(f)[:-5].split("-"); R[t][p].append(json.load(open(f,encoding="utf-8")))
def vec(j,K): return np.array([min(max(float(j["prob"].get(k,0) or 0),0),1) for k in K])
K=list(lote.P1); y=np.array([real.get(k,0) for k in K]); W={}
print("BRIER PEP 1 (base constante %.3f = %.3f)"%(y.mean(),np.mean((y-y.mean())**2)))
for t in ("p1a","p1b"):
    M=[]
    for p,L in R[t].items():
        v=np.mean([vec(j,K) for j in L],0); M.append(v); print(t,p,len(L),"%.3f"%np.mean((v-y)**2)); W.setdefault(p,[]).append(np.mean((v-y)**2))
    m=np.mean(M,0); print(t,"PROMEDIO %.3f"%np.mean((m-y)**2)," top:",[(K[i],round(m[i],2),int(y[i])) for i in np.argsort(-m)[:9]])
for t,D in (("p2",lote.P2),("ta",lote.TA)):
    K=list(D); V={p:np.mean([vec(j,K) for j in L],0) for p,L in R[t].items()}
    if not V: continue
    m=np.mean(list(V.values()),0); print("\n",t,{p:len(L) for p,L in R[t].items()})
    for i in np.argsort(-m): print(f"{m[i]:.2f}  "+" ".join(f"{p[:4]}={V[p][i]:.2f}" for p in V)+f"  {K[i]}: {D[K[i]]}")
    if t=="p2":
        pts=[{k:float(v) for k,v in j["puntos"].items()} for L in R[t].values() for j in L if isinstance(j.get("puntos"),dict)]
        print("puntos",{k:round(np.mean([100*q.get(k,0)/max(1,sum(q.values())) for q in pts]),1) for k in pts[0]})
