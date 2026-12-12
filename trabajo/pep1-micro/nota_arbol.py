import io
f="C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-12-12-prediccion-final-pep-1-mundaca-v3.tex"
s=io.open(f,encoding="utf-8").read()
a="para decidir qué estudiar, mira el orden.\n"
assert s.count(a)==1
s=s.replace(a,a+"\n\\textbf{Ajuste del 12-12:} subí el árbol de 38 a 48 por tu criterio, y bajé la matriz (de 48 a 44) y Lerner (de 38 a 32) para que el total siga calzando con dos preguntas. No es evidencia nueva: el registro con que se evaluará la predicción guarda los números originales.\n")
io.open(f,"w",encoding="utf-8",newline="\n").write(s)
