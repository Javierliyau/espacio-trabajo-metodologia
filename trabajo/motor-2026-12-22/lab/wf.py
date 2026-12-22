import sys,os,json,random
T=r"C:/Espacio de trabajo Metodologia de estudio/trabajo/motor-2026-12-22"
os.environ["BANCO_DIR"]=T+"/banco-copia"
sys.path.insert(0,T+"/lab/scripts"); sys.dont_write_bytecode=True
import motor as M
D=M.cargar_datos()
V=M.cargar_version
NUEVAS=("homologa","evaluada","posicion_prior","kappa_min")
def corre(P): return M.walk_forward(P,D)
def linea(n,F,ref=None):
    r=M.resumen_filas(F); s=f"{n:28s} B {r['brier']:.4f} (n{r['n_brier']}) C {r['cuad']:.4f} (n{r['n_cuad']})"
    for d in D:
        q=M.resumen_filas([f for f in F if f["ramo"]==d["ramo"]]); s+=f" | {d['ramo'][:5]} {q['brier'] or 0:.3f}/{q['cuad'] or 0:.3f}"
    if ref:
        g=M.compuerta(F,ref) if 0 else M.compuerta(ref,F); s+=f" | dB {g['dif_brier']:+.4f} ic {[round(x,3) for x in g['ic96']]}"
    print(s)
if __name__=="__main__":
    b=corre(V("1.1")); linea("v1.1",b); linea("v1.6",corre(V("1.6")),b)
    P=V("2.0"); F=corre(P); linea("v2.0",F,b)
    for k in [k for k in NUEVAS if k in P]:
        Q=dict(P); Q.pop(k); linea("  sin "+k,corre(Q),b)
        Q=dict(V("1.1"),**{k:P[k]}); linea("  solo "+k,corre(Q),b)
