f='C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-12-12-prediccion-final-pep-1-mundaca-v3.tex'
t=open(f,encoding='utf-8').read()
t=t.replace("\\makeatletter\\@beginparpenalty=10000\\makeatother\n","")
i=t.index(r"{\small La meta del martes"); j=t.index("\n",i)
t=t[:i]+r"{\small La meta del martes es 42 porque con 42 de 60 sacaste el 5,2 del Control 1.}"+t[j:]
i=t.index(r"\textbf{Respuesta modelo}", t.index("6.2 Lerner y poder")); t=t[:i]+"\\newpage\n"+t[i:]
open(f,'w',encoding='utf-8',newline='\n').write(t)
