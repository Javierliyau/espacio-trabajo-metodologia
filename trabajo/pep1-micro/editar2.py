f='C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-12-12-prediccion-final-pep-1-mundaca-v3.tex'
t=open(f,encoding='utf-8').read()
i=t.index("La meta del martes es 42"); j=t.index("\n",i)
t=t[:i]+r"{\small La meta del martes es 42 porque con 42 de 60 sacaste el 5,2 del Control 1. Los tiempos se ajustan según cómo quede Macro.}"+t[j:]
a="\\setlist{parsep=1pt}\n"; assert t.count(a)==1
t=t.replace(a,a+"\\makeatletter\\@beginparpenalty=10000\\makeatother\n")
open(f,'w',encoding='utf-8',newline='\n').write(t)
