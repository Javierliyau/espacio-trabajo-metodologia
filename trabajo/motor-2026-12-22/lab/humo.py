import os,sys
os.environ["BANCO_DIR"]=r"C:/Espacio de trabajo Metodologia de estudio/trabajo/motor-2026-12-22/banco-copia"
sys.dont_write_bytecode=True; sys.path.insert(0,"scripts")
import motor as M, banco as B, argparse
M.PARAM.clear(); M.PARAM.update(M.cargar_version("2.0")) if isinstance(M.PARAM,dict) else None
class A: pass
def corre(**k):
    ramo,ind=M.resolver_ramo("Microeconomía II"); M.usar_param(M.cargar_version("2.0"),ramo); t=M.leer_temario(ramo); it=M.leer_items(ramo,ind,t)
    ctx=M.contexto(ramo,ind,t,it,M.fecha_de("2027-01-08"),"Mundaca","PEP 2"); ctx["formato"]=None
    ctx["practica"]=M.leer_practica(k.get("practica"),ctx["S"])
    r=M.predecir(ctx,7,3000)["central"]["sim"]; print(ctx["S"],"evaluadas",ctx["evaluadas"],{u:(round(v["p"],2),round(v["e"],1)) for u,v in r.items()}); return ctx
c=corre(); print("\n".join(M.lineas_homologas(c))[:1500]); corre(practica="U1=1")
