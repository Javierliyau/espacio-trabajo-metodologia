import wf,itertools,collections
M,D=wf.M,wf.D; P0=wf.V("2.0"); b=wf.corre(wf.V("1.1"))
def j(F,sel): 
    r=M.resumen_filas([f for f in F if sel(f)]); return (r["brier"] or 0)+(r["cuad"] or 0)
G=[]
for lam,s,rho,km in itertools.product((None,.2,.35,.6),(.1,.2),(.35,.6),(0,8)):
    P=dict(P0,posicion_prior={"s":s,"piso":.05},homologa={"rho":rho,"rho_otro":rho*.57,"peso":2},kappa_min=km)
    if lam is None: P.pop("evaluada")
    else: P["evaluada"]={"lam":lam,"lamf":max(lam,.35)}
    G.append(((lam,s,rho,km),wf.corre(P)))
ramos=sorted({f["ramo"] for f in b}); out=[]
for r in ramos:
    k,F=min(G,key=lambda g:j(g[1],lambda f:f["ramo"]!=r)); out+=[f for f in F if f["ramo"]==r]; print("fuera",r,"-> elegido",k)
wf.linea("LORO v2",out,b); 
k,F=min(G,key=lambda g:j(g[1],lambda f:True)); print("mejor en muestra",k); wf.linea("en muestra",F,b)
for lam in (None,.2,.35,.6):
    k,F=[g for g in G if g[0]==(lam,.1,.35,8)][0]; wf.linea(f"lam {lam}",F,b)
