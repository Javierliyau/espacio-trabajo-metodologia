import sys
d = sys.argv[1]
SIM = d + '/2026-12-05-simulacro-control-2-mundaca.tex'
PAU = d + '/2026-12-05-simulacro-control-2-PAUTA.tex'


def rep(s, a, b):
    assert s.count(a) == 1, a[:70]
    return s.replace(a, b)


# ---------- simulacro ----------
s = open(SIM, encoding='utf-8').read()
s = rep(s, r"Las preguntas de reserva van al final: no cuentan en el tiempo y son las otras que podrían salir.}",
        r"Las preguntas de reserva van al final: no cuentan en el tiempo y son las otras que podrían salir. \textbf{Actualizado el 06-12} con el correo de Mundaca (C2 = Stackelberg, Cournot y Bertrand; cártel fuera) y sus slides 05 y 06: se suman RC5, RC6 y \textbf{RM3, el matemático con el estilo de su ejercicio aplicado}, y se ajustan las probabilidades.}")
s = rep(s, r"\emph{(Bertrand con costos distintos, 30\,\%)}", r"\emph{(Bertrand con costos distintos, 35\,\%)}")
s = rep(s, r"\emph{(Herfindahl, 15\,\%)} Si un mercado tiene un índice de Herfindahl cercano a cero, en el modelo de Cournot el precio queda muy por encima del costo marginal.",
        r"\emph{(Herfindahl, 20\,\%)} Si un mercado tiene un índice de Herfindahl cercano a cero, en el modelo de Cournot el precio queda muy por encima del costo marginal." + "\n"
        + r"\item \emph{(Igualar precios, 20\,\%; nuevo, slides 05)} Una tienda que promete igualar cualquier precio más bajo de la competencia está aplicando una política agresiva que intensifica la competencia en precios y beneficia a los consumidores." + "\n"
        + r"\item \emph{(Quién lidera, 15\,\%; nuevo, slides 05)} En el modelo de Stackelberg cualquiera de las dos empresas puede ser la líder: basta con que decida producir primero.")
s = rep(s, r"\item \emph{(Cártel, 10\,\%; solo si lo ve antes del jueves)}", r"\item \emph{(Cártel, 5\,\%; el correo del 6-12 lo deja fuera: va a la PEP 2)}")
s = rep(s, r"Reemplaza a la parte III si los costos no son iguales (probabilidad estimada: 35\,\%).",
        r"Reemplaza a la parte III si los costos son constantes pero distintos (probabilidad estimada: 30\,\%; si un costo es cuadrático, ver RM3).")
s = rep(s, r"Reemplaza a la parte III si el matemático es de liderazgo en precio (probabilidad estimada: 20\,\%).",
        r"Reemplaza a la parte III si el matemático es de liderazgo en precio (probabilidad estimada: 35\,\%; las slides 05, pp.\ 42-46, lo resuelven con este mismo montaje, $S(p) = p$).")
RM3 = r"""
\begin{reserva}
\textbf{RM3. Matemático con el estilo de Mundaca: un costo creciente (20 puntos).} Es la plantilla de su ejercicio aplicado (slides 06, pp.\ 92-137), con números nuevos (probabilidad estimada: 55\,\%). Hazlo con reloj: 25 minutos.

La demanda inversa de mercado es $P = 120 - x$, con $x = x_1 + x_2$. Las funciones de costos son $C_1 = 6\,x_1$ y $C_2 = 3\,x_2^2$.
\begin{enumerate}[label=\alph*),itemsep=2pt]
\item (8 pts) Calcule el equilibrio de Cournot: funciones de reacción, $x_1$, $x_2$, $x$, $P$, $\pi_1$ y $\pi_2$.
\item (7 pts) Calcule el equilibrio de Stackelberg con la empresa 2 como seguidora. Compare el beneficio de cada empresa con el de Cournot.
\item (5 pts) Calcule el equilibrio de Bertrand (precio, cantidades y beneficios). Ordene los tres modelos de mayor a menor precio y de mayor a menor producción total.
\end{enumerate}
\end{reserva}

\end{document}"""
s = rep(s, "\n\\end{document}", RM3)
open(SIM, 'w', encoding='utf-8', newline='\n').write(s)

# ---------- pauta ----------
p = open(PAU, encoding='utf-8').read()
p = rep(p, r"No oficial · hecha el 05-12-2026 · ábrela solo después de hacer el simulacro con reloj",
        r"No oficial · hecha el 05-12-2026, con reservas actualizadas el 06-12 · ábrela solo después de hacer el simulacro con reloj")
p = rep(p, r"se lleva todo el mercado y gana $(10 - 5)$ por unidad. Cobrar 5 sería dejar beneficio sobre la mesa.",
        r"se lleva todo el mercado y gana $(10 - 5)$ por unidad. Cobrar 5 sería dejar beneficio sobre la mesa. \emph{Ojo (slides 06, pp.\ 127-134):} si el costo de la otra fuera creciente, Mundaca pone $P = CMg_1$ y la otra produce hasta $P = CMg_2$.")
p = rep(p, r"así que $P$ queda cerca de $CMg$." + "\n" + r"\end{enumerate}",
        r"así que $P$ queda cerca de $CMg$." + "\n"
        + r"\item \textbf{Falso.} La promesa de igualar es un compromiso estratégico: si el rival rebaja, no gana clientes, porque la tienda iguala de inmediato. Eso le quita el incentivo a rebajar, y los precios se sostienen altos. Una política que parece agresiva termina facilitando precios altos, casi como una colusión tácita (slides 05, pp.\ 10-14)." + "\n"
        + r"\item \textbf{Incierto / Falso.} El modelo \emph{supone} quién lidera; para que el liderazgo sea creíble tiene que haber una razón para mover primero y comprometerse: mayor tamaño, ventaja tecnológica, capacidad instalada o posición histórica (slides 05, p.\ 56). Si no la hay, no basta con «decidir primero»: la otra no cree el compromiso y el resultado puede ser Cournot." + "\n"
        + r"\end{enumerate}")
PRM3 = r"""
\textbf{RM3. Costo creciente} ($P = 120 - x$, $C_1 = 6x_1$, $C_2 = 3x_2^2$, así que $CMg_1 = 6$ y $CMg_2 = 6x_2$).
\begin{enumerate}[label=\alph*),itemsep=2pt]
\item \textbf{Cournot.}
  \begin{itemize}[leftmargin=*,itemsep=1pt,topsep=1pt]
  \item Reacción de la 1: $120 - 2x_1 - x_2 = 6$, así que $x_1 = 57 - \tfrac{x_2}{2}$.
  \item Reacción de la 2: $120 - x_1 - 2x_2 - 6x_2 = 0$, así que $x_2 = 15 - \tfrac{x_1}{8}$.
  \item Reemplazando: $x_1 = 49{,}5 + \tfrac{x_1}{16}$.
  \item Resultado: $x_1 = 52{,}8$ · $x_2 = 8{,}4$ · $x = 61{,}2$ · $P = 58{,}8$.
  \item Beneficios: $\pi_1 = (58{,}8 - 6)\cdot 52{,}8 = 2787{,}84$ y $\pi_2 = 58{,}8\cdot 8{,}4 - 3\cdot 8{,}4^2 = 282{,}24$.
  \end{itemize}
\item \textbf{Stackelberg} (la 1 lidera).
  \begin{itemize}[leftmargin=*,itemsep=1pt,topsep=1pt]
  \item Reemplaza $x_2 = 15 - \tfrac{x_1}{8}$ \emph{antes} de derivar: $P = 105 - \tfrac{7}{8}x_1$ y $\pi_1 = \left(99 - \tfrac{7}{8}x_1\right)x_1$.
  \item CPO: $99 - \tfrac{7}{4}x_1 = 0$, así que $x_1 = \tfrac{396}{7} \approx 56{,}57$.
  \item Resultado: $x_2 = \tfrac{111}{14} \approx 7{,}93$ · $x = 64{,}5$ · $P = 55{,}5$.
  \item Beneficios: $\pi_1 = 49{,}5\cdot 56{,}57 \approx 2800{,}29$ y $\pi_2 = (55{,}5 - 3\cdot 7{,}93)\cdot 7{,}93 \approx 251{,}45$.
  \item Comparación con Cournot: la líder gana más ($2800{,}29 > 2787{,}84$) y la seguidora menos ($251{,}45 < 282{,}24$).
  \end{itemize}
\item \textbf{Bertrand.}
  \begin{itemize}[leftmargin=*,itemsep=1pt,topsep=1pt]
  \item El precio baja hasta el CMg constante de la 1: $P = 6$, y $x = 114$.
  \item La 2 produce hasta $P = CMg_2$: $6x_2 = 6$, así que $x_2 = 1$ y $x_1 = 113$.
  \item Beneficios: $\pi_1 = 0$ y $\pi_2 = 6 - 3 = 3$.
  \item Orden: $P$ de Cournot ($58{,}8$) $>$ Stackelberg ($55{,}5$) $>$ Bertrand ($6$); $x$ de Cournot ($61{,}2$) $<$ Stackelberg ($64{,}5$) $<$ Bertrand ($114$).
  \end{itemize}
\end{enumerate}

\end{document}"""
p = rep(p, "\n\\end{document}", PRM3)
open(PAU, 'w', encoding='utf-8', newline='\n').write(p)
print('ok')
