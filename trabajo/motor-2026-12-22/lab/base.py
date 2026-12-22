import sys,os,json,time
os.environ["BANCO_DIR"]=r"C:/Espacio de trabajo Metodologia de estudio/trabajo/motor-2026-12-22/banco-copia"
sys.path.insert(0,r"C:/Users/javie/.claude/skills/banco-evaluaciones/scripts")
sys.dont_write_bytecode=True
import motor as M
D=M.cargar_datos()
for v in ("1.0","1.1","1.4","1.6"):
    t=time.time(); F=M.walk_forward(M.cargar_version(v),D)
    print(v,M.resumen_filas(F),round(time.time()-t),"s")
    for d in D:
        fs=[f for f in F if f["ramo"]==d["ramo"]]
        print("  ",d["ramo"],M.resumen_filas(fs))
for d in D:
    print(d["ramo"],[u["id"]+":"+str(u.get("nombre"))[:28]+"|"+str(u.get("desde")) for u in d["temario"]["unidades"]])
    for i,e in sorted(d["items"]["evaluaciones"].items(),key=lambda x:M.clave_orden(x[1])):
        print("  ",i,e["profesor"],e["tipo"],e["numero"],"parcial" if e.get("parcial") else "",e["alcance"],{u:round(v,2) for u,v in M.verdad(e).items()})
