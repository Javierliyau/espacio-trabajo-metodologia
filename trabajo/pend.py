import re,sys
a,b,n=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
t=open("C:/Proyecto Metodologia de estudio/datos/agenda/calendario.md",encoding="utf-8").read().splitlines()
fs=[]
for i,l in enumerate(t,1):
    if not l.startswith("|"): continue
    c=[x.strip() for x in l.strip("|").split("|")]
    if len(c)<5 or c[0] in("Fecha",) or set(c[0])<=set("-"): continue
    est=c[4]
    if est.startswith(("hecho","cancelado")): continue
    if re.match(r"\d{4}",c[0]) and c[0]<"2026-12-21": print("VIEJA",i,c[0],c[2],c[3][:90],est[:40]); continue
    fs.append((c[0],i,c[1],c[2],c[3],est,c[5] if len(c)>5 else ""))
for f in fs[a:b]:
    print(f"L{f[1]} {f[0]} {f[2]} · {f[3]}: {f[4][:n]} [{f[5][:70]}]")
print(len(fs))
