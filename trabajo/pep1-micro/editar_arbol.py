import io
f="C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-12-12-prediccion-final-pep-1-mundaca-v3.tex"
s=io.open(f,encoding="utf-8").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r(r"una matriz $3\times3$ y, para el otro, Lerner o un árbol de entrada. Prepara los tres.",
  r"un árbol de entrada y una matriz $3\times3$. Lerner es el suplente. Prepara los tres.")
r(r"\textbf{Matriz} y \textbf{árbol} bajan de 50 y 60 a 48 y 38, porque los dos más Lerner sumaban más de dos preguntas.",
  r"Los \textbf{desarrollos} quedan en árbol 48, matriz 44 y Lerner 32 (antes 60, 50 y 25 o más), porque los tres sumaban más de dos preguntas." if False else
  r"\textbf{Árbol} y \textbf{matriz} bajan de 60 y 50 a 48 y 44, porque los dos más Lerner sumaban más de dos preguntas.")
a=r"Matriz $3\times3$: dominada y equilibrios de Nash & \textbf{48} & 33 & Homóloga + frase del profesor en clase\\"
b=r"Lerner: definición, precio y casos extremos & \textbf{38} & 28 & Homóloga; desarrollo en ambos C1\\"
c=r"Árbol de entrada e inducción hacia atrás & \textbf{38} & 28 & Examen 2026-1 + aviso del profesor\\"
r(a+"\n"+b+"\n"+c,
  r"Árbol de entrada e inducción hacia atrás & \textbf{48} & 33 & Examen 2026-1 + aviso del profesor + tu criterio\\"+"\n"+
  r"Matriz $3\times3$: dominada y equilibrios de Nash & \textbf{44} & 31 & Homóloga + frase del profesor en clase\\"+"\n"+
  r"Lerner: definición, precio y casos extremos & \textbf{32} & 25 & Homóloga; desarrollo en ambos C1\\")
r(r"\subsection*{6.1 Matriz $3\times3$ \hfill{\normalsize P = 48}}",r"\subsection*{6.1 Matriz $3\times3$ \hfill{\normalsize P = 44}}")
r(r"\subsection*{6.2 Lerner y poder de mercado \hfill{\normalsize P = 38}}",r"\subsection*{6.2 Lerner y poder de mercado \hfill{\normalsize P = 32}}")
r(r"\subsection*{6.3 Árbol de entrada \hfill{\normalsize P = 38}}",r"\subsection*{6.3 Árbol de entrada \hfill{\normalsize P = 48}}")
r(r"\section*{9. La PEP armada: mi mejor apuesta}",
  r"\section*{9. La PEP armada: versión B, con Lerner}"+"\n"+
  r"\textbf{Para el ensayo con reloj usa el simulacro aparte} (\texttt{2026-12-12-simulacro-pep-1-mundaca.pdf}): lleva el árbol de titular, números nuevos, preguntas de reserva y su propia pauta. Esta versión B repite la dupla de desarrollos de 2026-1 (Lerner y matriz) y sirve como segundo ensayo.")
r(r"\textbf{Suplente del desarrollo 5:} el árbol de §6.3, con otros pagos.",r"\textbf{Suplente del desarrollo 5:} el árbol. Está en el simulacro (A1 y RA2).")
r(r"La PEP armada de §9 con reloj, y corregir con §11. Después, §6.2 y §6.3 tapados",r"El simulacro aparte con reloj (80 min), y corregir con su pauta. Después, RA1 (Lerner) y RA2 (árbol)")
r(r"Solo lo que falló el martes, más L1 a L7. Nada nuevo",r"Solo lo que falló el martes, más L1 a L7. Si sobra tiempo, el matemático de §9")
io.open(f,"w",encoding="utf-8",newline="\n").write(s)
