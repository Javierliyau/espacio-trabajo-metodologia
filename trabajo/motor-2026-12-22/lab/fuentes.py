# mezcla de fuentes por unidad, ajustada en cursos externos; validacion dejando un curso afuera
import math,random,sys,collections,itertools
from corpus import cargar
def norm(d):
    s=sum(d.values()); return {k:v/s for k,v in d.items()} if s>0 else None
def casos(cs):
    out=[]
    for d in cs:
        U={u["id"]:u for u in d["unidades"]}; prev=0
        ps=[p for p in d["pruebas"] if p.get("sesion") and p.get("preguntas")]
        ps.sort(key=lambda p:p["sesion"]); hechos=[]
        if any(u.get("sesion_ini") is None for u in d["unidades"]): continue
        for p in ps:
            s=p["sesion"]; q=p["preguntas"]; tot=sum(x.get("puntos") or 1 for x in q)
            real=collections.defaultdict(float)
            for x in q:
                for u,f in (x.get("unidades") or {}).items():
                    if u in U: real[u]+=(x.get("puntos") or 1)/tot*f
            S=[u for u in U if U[u]["sesion_ini"]<=s]
            if len(S)<2 or not real: prev=s; continue
            def t(a,b): return {u:max(0,min(U[u].get("sesion_fin") or U[u]["sesion_ini"],b)-max(U[u]["sesion_ini"],a)+1) for u in S}
            nuevo,viejo=t(prev+1,s),t(1,prev)
            tar=collections.defaultdict(float); tv=collections.defaultdict(float)
            for h in d.get("tareas") or []:
                if h.get("sesion") and h["sesion"]<=s:
                    for u,f in h["unidades"].items():
                        if u in S: (tar if h["sesion"]>prev else tv)[u]+=f
            pr={u:v for u,v in (p.get("practica") or {}).items() if u in S}
            real={u:real.get(u,0) for u in S}; z=sum(real.values()) or 1
            out.append(dict(curso=d["_f"],prueba=p["nombre"],final=(p.get("tipo")=="final"),S=S,real={u:v/z for u,v in real.items()},fuera=1-z,
              nuevo=nuevo,viejo=viejo,tn=dict(tar),tv=dict(tv),prac=norm(pr) if pr else None,n=len(q),ant=[dict(h) for h in hechos]))
            hechos.append(real); prev=s
    return out
# parametros: lam (peso de la materia ya evaluada, prueba parcial), lamf (idem en final), wt, wp (practica), a exponente tiempo, eps uniforme, kap, neff
def q_de(c,P):
    lam=P["lamf"] if c["final"] else P["lam"]; S=c["S"]
    base=norm({u:(c["nuevo"][u]+lam*c["viejo"][u])**P["a"] if (c["nuevo"][u]+lam*c["viejo"][u])>0 else 0 for u in S}) or {u:1/len(S) for u in S}
    q=dict(base)
    h=norm({u:c["tn"].get(u,0)+lam*c["tv"].get(u,0) for u in S})
    if h: q={u:(1-P["wh"])*q[u]+P["wh"]*h[u] for u in S}
    if c["prac"] and P["wp"]: q={u:(1-P["wp"])*q[u]+P["wp"]*c["prac"].get(u,0) for u in S}
    return {u:(1-P["eps"])*q[u]+P["eps"]/len(S) for u in S}
def p_entra(q,kap,n):
    a,b=kap*q,kap*(1-q); r=1.0
    n0=int(n); 
    for i in range(n0): r*=(b+i)/(kap+i)
    if n>n0: r*=((b+n0)/(kap+n0))**(n-n0)
    return 1-r
def perdida(c,P):
    q=q_de(c,P); n=P["nf"]*c["n"]**P["ne"]
    br=sum((p_entra(q[u],P["kap"],n)-(c["real"][u]>0.02))**2 for u in c["S"])/len(c["S"])
    cu=sum((q[u]-c["real"][u])**2 for u in c["S"])
    return br,cu
DEF=dict(lam=1.0,lamf=1.0,a=1.0,wh=0.0,wp=0.0,eps=.05,kap=6.0,nf=1.0,ne=.7)
REJ=dict(lam=[0,.03,.07,.12,.2,.35,.6,1],lamf=[.05,.12,.2,.35,.5,.7,1],a=[0,.5,.75,1,1.25],wh=[0,.15,.3,.6],wp=[0,.25,.5,.7],eps=[.02,.05,.1,.2],kap=[5,10,20,40,80,150],nf=[.8,1.2,1.7,2.4],ne=[.5,.7,.85,1])
def obj(cs,P):
    # cada curso pesa lo mismo
    g=collections.defaultdict(list)
    for c in cs:
        b,q=perdida(c,P); g[c["curso"]].append(b+q)
    return sum(sum(v)/len(v) for v in g.values())/len(g)
def ajustar(cs,fijos=()):
    P=dict(DEF); mejor=obj(cs,P)
    for _ in range(6):
        antes=mejor
        for k,vs in REJ.items():
            if k in fijos: continue
            for v in vs:
                Q=dict(P,**{k:v}); o=obj(cs,Q)
                if o<mejor-1e-6: mejor,P=o,Q
        if antes-mejor<1e-5: break
    return P,mejor
if __name__=="__main__":
    cs=casos(cargar()); print(len(cs),"pruebas",len({c["curso"] for c in cs}),"cursos; con practica",sum(bool(c["prac"]) for c in cs))
    mod={"uniforme":("lam","lamf","a","wh","wp"),"tiempo":("lam","lamf","wh","wp"),"tiempo+recencia":("wh","wp"),"+tareas":("wp",),"+practica":()}
    for nom,fij in mod.items():
        fil=[]
        for cu in sorted({c["curso"] for c in cs}):
            tr=[c for c in cs if c["curso"]!=cu]; te=[c for c in cs if c["curso"]==cu]
            D0=dict(DEF); 
            if nom=="uniforme": DEF.update(a=0)
            P,_=ajustar(tr,fij); DEF.update(D0)
            for c in te: fil.append((cu,)+perdida(c,P)+(bool(c["prac"]),))
        m=lambda i,f=lambda r:True:sum(r[i] for r in fil if f(r))/max(1,sum(1 for r in fil if f(r)))
        D0=dict(DEF)
        if nom=="uniforme": DEF.update(a=0)
        P,o=ajustar(cs,fij); DEF.update(D0)
        print(f"{nom:18s} LOCO brier {m(1):.4f} cuad {m(2):.4f} | con practica {m(1,lambda r:r[3]):.4f} {m(2,lambda r:r[3]):.4f} | {P}")
