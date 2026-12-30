import json,glob,sys,collections,numpy as np,lote
sys.stdout.reconfigure(encoding="utf-8"); y0={"logit","mv","roc","did","c_kielmc","c_mroz"}
def m(t,K):
    G=collections.defaultdict(list)
    for f in glob.glob(f"resp/{t}-*.json"):
        j=json.load(open(f,encoding="utf-8")); G[f.replace("\\","/").split("/")[-1].split("-")[1]].append([float(j["prob"].get(k,np.nan)) for k in K])
    return {p:np.nanmean(v,0) for p,v in G.items()}
K=list(lote.P1)
for t in ("p1a","s1a","p1b","s1b"):
    V=m(t,K); v=np.nanmean(list(V.values()),0)
    print(t,{p:len(glob.glob(f"resp/{t}-{p}-*.json")) for p in V}," | ".join("%s: IA %.3f base %.3f r=%.2f"%(n,np.mean((v-y)**2),np.mean((.3-y)**2),np.corrcoef(v,y)[0,1]) for n,y in (("estricto",np.array([float(k in y0) for k in K])),("con efpar, mpl, matriz",np.array([float(k in y0|{"efpar","mpl","matriz"}) for k in K])))))
K=list(lote.P2); a,b=m("p2",K),m("s2",K); va,vb=np.nanmean(list(a.values()),0),np.nanmean(list(b.values()),0); print(list(a),list(b))
for i in np.argsort(-(va+vb)): print(f"{K[i]:9s} directa {va[i]:.2f}  pruebas simuladas {vb[i]:.2f}  prom-encogido {.3+.5*((va[i]+vb[i])/2-.3):.2f}")
