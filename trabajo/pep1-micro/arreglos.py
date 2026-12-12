import io
M="C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/"
def ed(n,rs):
    s=io.open(M+n,encoding="utf-8").read()
    for a,b in rs:
        assert s.count(a)==1,(n,s.count(a),a[:60]); s=s.replace(a,b)
    io.open(M+n,"w",encoding="utf-8",newline="\n").write(s)
ed("2026-12-12-simulacro-pep-1-mundaca.tex",[("top=4pt,bottom=4pt}","top=4pt,bottom=4pt,breakable}")])
ed("2026-12-12-simulacro-pep-1-PAUTA.tex",[
 ("\\newpage\n\\section*{Comentes de reserva}","\\section*{Comentes de reserva}"),
 ("\\item\n\\begin{center}\n\\begin{tabular}{c|cc}","\\item \\textbf{Matriz} (E en las filas, I en las columnas):\n\\begin{center}\n\\begin{tabular}{c|cc}"),
 ("x=0.0095cm,y=0.0085cm","x=0.0087cm,y=0.0085cm"),("xshift=8.3cm","xshift=7.7cm"),
 ("(250,0) node[pos=0.9,left]{IMg}","(250,0) node[pos=0.42,left,inner sep=5pt]{IMg}"),
 ("(350,0) node[pos=0.88,left]{IMg}","(350,0) node[pos=0.45,left,inner sep=5pt]{IMg}"),
 ("\\item \\textbf{Árbol con compromiso.}\n\\begin{center}","\\item \\textbf{Árbol con compromiso.} En azul, lo que se elige en cada nodo.\\nopagebreak\n\\begin{center}"),
])
ed("2026-12-12-prediccion-final-pep-1-mundaca-v3.tex",[
 (": lleva el árbol de titular, números nuevos, preguntas de reserva y su propia pauta. Esta versión B repite la dupla de desarrollos de 2026-1 (Lerner y matriz) y sirve como segundo ensayo.",": árbol de titular, números nuevos, reservas y pauta propia. Esta versión B repite la dupla de 2026-1 (Lerner y matriz) y es el segundo ensayo."),
 ("\\begin{tcolorbox}[colback=white,colframe=black,boxrule=0.6pt,arc=0pt,breakable]","\\enlargethispage{14mm}\n\\begin{tcolorbox}[colback=white,colframe=black,boxrule=0.6pt,arc=0pt,top=2pt,bottom=2pt,fontupper=\\small]"),
])
