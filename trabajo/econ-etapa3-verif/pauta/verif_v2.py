import re,pathlib
T=pathlib.Path(r"C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii")
md=(T/"etapa-3/2026-12-22-pauta-etapas-2-y-3.md").read_text(encoding="utf-8")
def norm(s):
    s=s.replace("{,}",",").replace("\\,","").replace("$-$","-").replace("−","-")
    return s
src="".join(norm((T/p).read_text(encoding="utf-8")) for p in ["etapa-2/entrega/informe_etapa2_final_final.tex","etapa-3/entrega-v2-jorge/informe_etapa3.tex","etapa-3/entrega-v2-jorge/guion_video.tex", "etapa-3/entrega-v2-jorge/laminas_etapa3.tex","instrucciones-trabajo-practico.md"])
pat=r"\d{1,3}(?:\.\d{3})+|\d+,\d+"
have=set(re.findall(pat,src))
falt={}
for i,l in enumerate(norm(md).splitlines(),1):
    for n in re.findall(pat,l):
        if n not in have: falt.setdefault(n,[]).append(i)
print(falt)
