import json,glob,collections,sys,os,itertools
import numpy as np, lote
sys.stdout.reconfigure(encoding="utf-8"); K=list(lote.P1)
base={"logit","mv","roc","did","c_kielmc","c_mroz"}
def m(t):
    G=collections.defaultdict(list)
    for f in glob.glob(f"resp/{t}-*.json"):
        j=json.load(open(f,encoding="utf-8")); G[f.split("-")[1]].append([float(j["prob"].get(k,0) or 0) for k in K])
    return np.mean([np.mean(v,0) for v in G.values()],0)
for t in ("p1a","p1b"):
    v=m(t)
    for ex in ((),("efpar",),("efpar","mpl"),("matriz",),("efpar","mpl","matriz")):
        y=np.array([float(k in base or k in ex) for k in K]); r=0.3
        lam=min(((np.mean((r+l*(v-r)-y)**2),l) for l in np.linspace(0,1,21)))
        print(t,"cayó también",ex or "-","| IA %.3f | todo a 0,30: %.3f | mejor mezcla λ=%.2f: %.3f"%(np.mean((v-y)**2),np.mean((r-y)**2),lam[1],lam[0]),"| corr %.2f"%np.corrcoef(v,y)[0,1])
