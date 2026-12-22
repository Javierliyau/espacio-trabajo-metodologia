import io, re
p = r"C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/entrega-v2-jorge/guion_video.tex"
s = io.open(p, encoding="utf-8").read()

def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)

# tabla de turnos
ini = s.index(r"\begin{center}" + "\n" + r"\begin{tabular}{llll}")
fin = s.index(r"\section*{Parte 1: Etapa 2}")
s = s[:ini] + r"""\begin{center}
\begin{tabular}{llll}
\toprule
\textbf{Minuto} & \textbf{Quién} & \textbf{Qué} & \textbf{Láminas} \\
\midrule
\rowcolor{grisfondo}\multicolumn{4}{l}{\textbf{Parte 1: Etapa 2 --- Ana y David (4:30)}} \\
0:00--2:15 & Ana      & Problema, base, filtros, WOE e IV & 1--5 \\
2:15--4:30 & David    & Monotonía, retramificación y VIF & 6--9 \\
\rowcolor{grisfondo}\multicolumn{4}{l}{\textbf{Parte 2: Etapa 3 --- Javier y Benjamín (5:30)}} \\
4:30--7:15  & Javier   & Partición, modelos, signos y selección & 10--14 \\
7:15--10:00 & Benjamín & Test, interpretación, límites y cierre & 15--20 \\
\bottomrule
\end{tabular}
\end{center}

Tiempo total por persona: Ana 2:15, David 2:15, Javier 2:45, Benjamín 2:45.
Es \textbf{un solo video}: si las dos parejas graban por separado, hay que
unir las partes en este orden.

""" + s[fin:]

def lamina(n):
    i = s.index(r"\lamina{%d}" % n)
    j = s.index(r"\end{puntos}", i) + len(r"\end{puntos}")
    return s[i:j]

L = {n: lamina(n) for n in range(1, 21)}

def bloque(q, t, tema, ns):
    return "\\bloque{%s}{%s}{%s}\n" % (q, t, tema) + "\n".join(L[n] for n in ns) + "\n\n"

nuevo = (r"\section*{Parte 1: Etapa 2 (Ana y David)}" + "\n\n"
 + bloque("Ana", "0:00 -- 2:15", "Problema, base, filtros, WOE e IV", range(1, 6))
 + bloque("David", "2:15 -- 4:30", "Monotonía, retramificación, VIF y signos", range(6, 10))
 + "\\needspace{16\\baselineskip}\n"
 + r"\section*{Parte 2: Etapa 3 (Javier y Benjamín)}" + "\n\n"
 + bloque("Javier", "4:30 -- 7:15", "Partición, modelos, signos y selección", range(10, 15))
 + bloque("Benjamín", "7:15 -- 10:00", "Test, curvas, interpretación y cierre", range(15, 21)))
i = s.index(r"\section*{Parte 1: Etapa 2}")
j = s.index(r"\section*{Si se pasan de tiempo}")
s = s[:i] + nuevo + s[j:]

rep(r"  \item Una persona comparte pantalla en modo presentación y pasa las láminas.",
    r"""  \item En cada pareja, uno comparte pantalla en modo presentación y pasa las láminas.
  \item En cada cambio de turno, el que entra parte nombrando lo que sigue.""")
rep(r"los cuatro micrófonos se escuchen igual", r"los cuatro se escuchen igual")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
