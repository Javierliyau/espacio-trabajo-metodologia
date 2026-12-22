import wf,itertools,collections
M=wf.M; b=wf.corre(wf.V("1.1")); P=wf.V("2.0"); wf.linea("v1.1",b)
for piso in (.05,.15):
    F=wf.corre(dict(P,posicion_prior={"s":.1,"piso":piso})); wf.linea(f"final piso {piso}",F,b)
    g=M.compuerta(b,F); print("   ",g["pasa"],g["motivos"],g["n"],M.mirada(g["n"]))
def j(F,sel):
    r=M.resumen_filas([f for f in F if sel(f)]); return (r["brier"] or 0)+(r["cuad"] or 0)
G=[]
for lam,s,rho,piso in itertools.product((None,.35,.6),(.1,.2),(.35,.5),(.05,.15)):
    Q=dict(P,posicion_prior={"s":s,"piso":piso},homologa={"rho":rho,"rho_otro":rho*.57,"peso":2})
    if lam is None: Q.pop("evaluada")
    else: Q["evaluada"]={"lam":lam,"lamf":lam}
    G.append(((lam,s,rho,piso),wf.corre(Q)))
out=[]
for r in sorted({f["ramo"] for f in b}):
    k,F=min(G,key=lambda g:j(g[1],lambda f:f["ramo"]!=r)); out+=[f for f in F if f["ramo"]==r]; print("fuera",r,"->",k)
wf.linea("LORO",out,b); g=M.compuerta(b,out); print("   ",g["pasa"],g["motivos"])
