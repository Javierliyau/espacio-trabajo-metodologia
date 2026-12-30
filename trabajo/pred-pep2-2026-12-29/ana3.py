import json,glob,numpy as np,collections,lote3 as L,sys
sys.stdout.reconfigure(encoding="utf-8")
def cargar(t):
    G=collections.defaultdict(list)
    for f in sorted(glob.glob(f"resp/{t}-*.json")): G[f.split("-")[1]].append(json.load(open(f,encoding="utf-8")))
    return G
def prom(G,g,K): return np.nanmean([np.nanmean([[float(g(j).get(k,np.nan)) for k in K] for j in v],0) for v in G.values()],0)
print({t:{p:len(v) for p,v in cargar(t).items()} for t in("bt1","bt2","o1","o2")})
for t,Y in(("bt1",L.Y1),("bt2",L.Y2)):
    K=[k for k in Y if Y[k] is not None]; y=np.array([Y[k] for k in K],float); G=cargar(t)
    if not G: continue
    b=lambda v:np.mean((np.clip(v,0,1)-y)**2); v=prom(G,lambda j:j["prob"],K); m=(v+.5)/2
    print(t,"n",len(K),"cayó",y.mean().round(2),"| IA %.3f | todo 0,5: %.3f | todo 0,3: %.3f | tasa real %.3f | mitad hacia 0,5: %.3f"%(b(v),.25,b(np.full(len(K),.3)),b(np.full(len(K),y.mean())),b(m)),"| r %.2f"%np.corrcoef(v,y)[0,1],{p:round(b(prom({p:x},lambda j:j["prob"],K)),3) for p,x in G.items()})
    for lo,hi in((0,.35),(.35,.65),(.65,.85),(.85,1.01)):
        i=(v>=lo)&(v<hi); print(f"   IA {lo}-{hi}: {i.sum()} claves, cayó {y[i].mean() if i.any() else float('nan'):.2f}")
    e=np.argsort(-(v-y)**2)[:7]; print("   peores:",[(K[i],round(v[i],2),int(y[i])) for i in e])
G=cargar("o1"); S=cargar("o2")
if G:
    for g,K in(("formato",L.FO),("con_r",L.R),("rasgos",L.D),("escrita",L.W)):
        v=prom(G,lambda j:j[g],K); s={}
        if S and g in("con_r","rasgos","formato"):
            for k in K: s[k]=np.mean([np.mean([np.mean([(q["f"]==k) if g=="formato" else (k in q["k"]) for q in j["pruebas"] if g=="formato" or q["f"]!="escrita"]) for j in x]) for x in S.values()])
        print("\n"+g); print(" | ".join(f"{k} {a:.2f}"+(f"/{s[k]:.2f}" if s else "") for a,k in sorted(zip(v,K),reverse=True)))
    P=["series","did_panel","binaria","scoring","otros"]; z=prom(G,lambda j:j["puntos_r"],P); print("\npuntos",dict(zip(P,(100*z/z.sum()).round(0))))
    for p,v in G.items(): print("\n",p,*["\n  - "+str(x)[:150] for x in v[0]["preguntas"][:11]])
