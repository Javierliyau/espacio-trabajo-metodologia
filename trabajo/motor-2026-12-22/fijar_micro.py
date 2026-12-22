import sys,json; sys.dont_write_bytecode=True; sys.path.insert(0,r"C:/Users/javie/.claude/skills/banco-evaluaciones/scripts")
import motor as M
R="Microeconomía II"; f=M.dir_motor(R)/"items.json"; d=M.leer(f); antes={(k,str(i["n"])):i["unidades"] for k,e in d["evaluaciones"].items() for i in e["items"]}
N={'costos fijos','costos marginales','demanda agregada','discriminación de precios de tercer grado','equilibrio de Nash','estrategia dominante','monopolio con precio único','monopolio natural','teoría de juegos'}
for k,e in d["evaluaciones"].items():
    x=[i["n"] for i in e["items"] if N&set(i["temas"])]
    if x: print("usa temas nuevos:",k,x)
t=M.dir_motor(R)/"temario.json"; c=M.leer(t); print("transversales ya usados:",[a for a,b in c["temas"].items() if b in (None,False)][:12])
c["temas"].update({"costos fijos":False,"costos marginales":False,"demanda agregada":False,"discriminación de precios de tercer grado":"U2","equilibrio de Nash":"U3","estrategia dominante":"U3","monopolio con precio único":"U1","monopolio natural":"U1","teoría de juegos":"U3"}); M.escribir(t,c)
k="microeconomia-ii/2026-2-control-2-mundaca"
for i in d["evaluaciones"][k]["items"]:
    m={"I.2":{"U4":1.0},"II.1":{"U4":1.0},"II.2":{"U3":.5,"U4":.5}}.get(i["n"])
    if m: i["unidades_manual"]=m
d["evaluaciones"][k]["alcance_manual"]=True if d["evaluaciones"][k].get("alcance_manual") is True else d["evaluaciones"][k].get("alcance_manual")
M.escribir(f,d); r,ind=M.resolver_ramo(R); n,s=M.construir_items(r,ind,M.leer_temario(r)); print("sin mapa",s)
for k,e in n["evaluaciones"].items():
    for i in e["items"]:
        if antes.get((k,str(i["n"])))!=i["unidades"]: print("cambio",k,i["n"],antes.get((k,str(i["n"]))),"->",i["unidades"])
print(n["evaluaciones"]["microeconomia-ii/2026-2-control-2-mundaca"]["alcance"])
