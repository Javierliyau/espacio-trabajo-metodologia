import json,glob,os,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","investigacion","corpus")
def cargar():
    out=[]
    for f in sorted(glob.glob(R+"/*.json")):
        try: d=json.load(open(f,encoding="utf-8"))
        except Exception as e: print("ERR",f,e); continue
        if isinstance(d,dict) and "pruebas" in d: d["_f"]=os.path.basename(f)[:-5]; out.append(d)
    return out
if __name__=="__main__":
    for d in cargar():
        U=d["unidades"]
        print("##",d["_f"],"|",d.get("profesor"),"| ses",d.get("sesiones_total"),"| uds",len(U),"| tareas",len(d.get("tareas") or []))
        for p in d["pruebas"]:
            q=p["preguntas"]; t=sum(x.get("puntos") or 1 for x in q) or 1
            c=collections.Counter()
            for x in q:
                for u,f in (x.get("unidades") or {}).items(): c[u]+=(x.get("puntos") or 1)/t*f
            print("  ",p["nombre"],p.get("tipo"),"s",p.get("sesion"),"alc",len(p.get("alcance_declarado") or []),"n",len(q),
              {k:round(v,2) for k,v in sorted(c.items())},"| prac",p.get("practica"),"|",dict(collections.Counter(x.get("origen") for x in q)))
