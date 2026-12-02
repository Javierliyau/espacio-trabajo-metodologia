import sys
f=sys.argv[1]
s=open(f,encoding='utf-8').read()
rep=[
(r"queda en \textbf{72\,\%} con el modelo.", r"queda en \textbf{66\,\%} con el modelo."),
(r"\textbf{Paso 2 · Peso de cada pregunta dentro de su unidad} (tabla de la sección 2).",
 r"\textbf{Paso 2 · Peso de cada pregunta dentro de su unidad} (tabla de la sección 2). En cada unidad se reserva un \textbf{12\,\% para una pregunta que no está en la lista}: por eso ningún plan llega al 100\,\%."),
(r"& \textbf{45\,\%} & Tú (A, lista)", r"& \textbf{39\,\%} & Tú (A, lista)"),
(r"& \textbf{29\,\%} & Pareja (A, lista)", r"& \textbf{26\,\%} & Pareja (A, lista)"),
(r"& \textbf{29\,\%} & Pareja (A, nueva)", r"& \textbf{25\,\%} & Pareja (A, nueva)"),
(r"& \textbf{24\,\%} & Tú (A, lista)", r"& \textbf{21\,\%} & Tú (A, lista)"),
(r"& \textbf{23\,\%} & \textbf{Tú (B, nueva)}", r"& \textbf{20\,\%} & \textbf{Tú (B, nueva)}"),
(r"& \textbf{22\,\%} & Pareja (B)", r"& \textbf{19\,\%} & Pareja (B)"),
(r"& 21\,\% & Tú (B)", r"& 18\,\% & Tú (B)"),
(r"& 17\,\% & Tú (B, opcional)", r"& 15\,\% & Tú (B)"),
(r"& 15\,\% & — & Clase 12", r"& 13\,\% & \textbf{Pareja (B, nueva)} & L10 (EE.\,UU. corta los préstamos a la periferia en 1928), clase 12"),
(r"& 13\,\% & Pareja (puente)", r"& 11\,\% & Pareja (puente)"),
(r"& 13\,\% & — & Tema 2", r"& 11\,\% & — & Tema 2"),
(r"& 11\,\% & — & L6", r"& 10\,\% & — & L6"),
]
for a,b in rep:
    assert a in s, a
    s=s.replace(a,b)
i=s.index(r"v1: solo R1, R2 y R4"); j=s.index(r"\bottomrule",i)
s=s[:i]+r"""v1: solo R1, R2 y R4 & 19\,\% & 66\,\% & 64\,\% \
Reparto actual: R1, R2, R3, R4, R7 y R11 & 48\,\% & 88\,\% & 84\,\% \
\textbf{+ R5 patrón oro clásico} (20 min) & \textbf{58\,\%} & \textbf{92\,\%} & \textbf{88\,\%} \
+ R5 + R8 Gran Divergencia (20 min) & 65\,\% & 95\,\% & 90\,\% \
+ R5 + R8 + puente R12 (10 min) & 71\,\% & 97\,\% & 92\,\% \
\textbf{+ R5 + R8 + R12 + R9 capital extranjero} (20 min) $\to$ \textbf{plan recomendado} & \textbf{77\,\%} & \textbf{98\,\%} & \textbf{94\,\%} \
\emph{Techo: las 12 preguntas con ficha} & \emph{86\,\%} & \emph{99\,\%} & \emph{96\,\%} \
"""+s[j:]
a=s.index(r"\textbf{Robustez.}"); b=s.index(r"\section*{4.",a)
s=s[:a]+r"""\textbf{Robustez.} Se repitió con cuatro escenarios: la base; la Gran Depresión pasada en clase esta semana; Malthus como desarrollo; y el doble de incertidumbre. En los cuatro, \textbf{R5 es la ficha que más sube la cobertura} (+10 puntos), y el plan recomendado queda entre \textbf{76\,\% y 78\,\%} con las dos preguntas cubiertas. Sobre ese plan, el techo (86\,\%) exige dos fichas más (R6 y R10) por 9 puntos: no compensa con Econometría y Macro la misma semana. \textbf{La probabilidad máxima razonable es 77\,\% de tener las dos preguntas con ficha propia y 98\,\% de tener al menos una.}

"""+s[b:]
a=s.index(r"\textbf{Tú} (unid. 3 y 4)"); b=s.index(r"\bottomrule",a)
s=s[:a]+r"""\textbf{Tú} (unid. 3 y 4) & R1 (A, lista) · R4 (A, lista) · R3 (B) · \textbf{R5 (B, nueva: L9)} · \textbf{R8 (B)} · C: macro/micro, convergencia, push y pull, Gran Divergencia, \emph{patrón oro y reglas del juego} · ficha índice & 135 $\to$ \textbf{175} \
\textbf{Pareja} (unid. 2 y 5 + R9) & R2 (A, lista) · R7 (B) · R11 (A, nueva: L10) \textbf{con el párrafo puente R12} · \textbf{R9 (B)}, que se conecta con R11 por los préstamos a la periferia · C: trampa malthusiana, \emph{prestamista de última instancia}, \emph{Creditanstalt 1931} & 145 $\to$ \textbf{175} \
"""+s[b:]
open(f,'w',encoding='utf-8').write(s)
print("ok")
