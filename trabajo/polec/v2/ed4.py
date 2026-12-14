M='C:/Proyecto Metodologia de estudio/datos/material/politica-economica/2026-12-14-simulacro-pep-unica-salas.tex'
s=open(M,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def bloque(ini,fin,nuevo):
    global s
    i=s.index(ini); j=s.index(fin,i); s=s[:i]+nuevo+s[j:]
# letras: D->E, C->D
s=s.replace('RD','RE').replace('RC','RD')
r('{reserva}{D. ','{reserva}{E. '); r('{reserva}{C. ','{reserva}{D. ')
r(r'\subsection*{Reserva D}',r'\subsection*{Reserva E}'); r(r'\subsection*{Reserva C}',r'\subsection*{Reserva D}')
# preguntas
bloque(r'\item Explique cómo una caída de 25',r'\item «Si el Banco',r'''\item Explique cómo una caída de 20\,\% en el precio del cobre, mientras el petróleo se mantiene alto, puede afectar simultáneamente el crecimiento económico, la inflación y el tipo de cambio en una economía pequeña y abierta como la chilena. Señale si en este caso se podrían aplicar políticas de estabilización monetaria, fiscal y cambiaria. Entregue los fundamentos de sus afirmaciones.

''')
bloque(r'\item Estados Unidos impone un arancel',r'\item Durante la pandemia',r'''\item Chile redujo su arancel promedio de 94\,\% en 1973 a 6\,\% y firmó 29 acuerdos comerciales. Analice cómo esta apertura contribuye al crecimiento de largo plazo y, a la vez, a la volatilidad del tipo de cambio y de la actividad, en particular cuando un socio como Estados Unidos sube sus aranceles. Señale las políticas comerciales que se podrían aplicar para una economía como la chilena.

''')
r('según la predicción del 14-12.','según la predicción del 14-12, versión 2, con las ppt cambiaria y comercial.')
# porcentajes A y B
i=s.index('{reserva}{A.'); j=s.index('{reserva}{D.'); A=s[i:j]
A=A.replace(r'\p{56}',r'\p{X}').replace(r'monetaria y fiscal? \p{61}',r'monetaria y fiscal? \p{62}').replace(r'comerciales para Chile. \p{54}',r'comerciales para Chile. \p{61}').replace(r'largo plazo? \p{54}',r'largo plazo? \p{61}').replace(r'\p{X}',r'\p{54}')
k=A.rindex('\\newpage')
A=A[:k]+r'''\begin{reserva}{C. Lo nuevo: tipo de cambio y política comercial (ppt enviadas el 14-12)}
\begin{enumerate}[label=\textbf{RC\arabic*.},leftmargin=3.6em,labelwidth=3.1em,align=left,labelsep=0.5em,itemsep=5pt,topsep=2pt]
\item \textbf{Intervención.} Compare las intervenciones cambiarias de 2019 y 2022: causa, instrumento y resultado. Con el dólar cerca de su máximo histórico, ¿debería intervenir hoy el Banco Central? \p{52}
\item \textbf{Régimen.} Explique por qué Chile pasó de la banda cambiaria a la flotación en 1999. ¿Qué gana con flotar y por qué un país puede tener «miedo a flotar»? \p{52}
\item \textbf{Traspaso.} ¿Por qué canales un alza del dólar llega a los precios y a la actividad? Señale de qué depende que el traspaso sea alto o bajo. \p{52}
\item \textbf{Acuerdos.} Distinga un ACE de un TLC. Evalúe los beneficios y costos de los TLC para Chile, incluida la desviación de comercio. \p{61}
\item \textbf{Arancel al cobre.} Estados Unidos impone un arancel al cobre refinado. Analice los efectos sobre la actividad, el tipo de cambio y el crecimiento de largo plazo de Chile, y proponga una respuesta. \p{61}
\end{enumerate}
\end{reserva}

'''+A[k:]
s=s[:i]+A+s[j:]
# D
i=s.index('{reserva}{D.'); j=s.index(r'\section*{Claves para'); D=s[i:j]
def d(a,b):
    global D
    assert D.count(a)==1,(D.count(a),a[:60]); D=D.replace(a,b)
d(r'consolidar? \p{44}',r'consolidar? \p{42}'); d(r'combinar políticas? \p{41}',r'combinar políticas? \p{39}')
d(r'Explique por qué Chile abandonó la banda cambiaria en 1999 y qué gana un país con metas de inflación y tipo de cambio flexible. \p{39}',r'Explique cómo funciona este esquema y qué papel cumplen las expectativas. ¿Por qué un país exportador de recursos naturales puede necesitar una banda de metas más ancha? \p{34}')
d('apoyándose en Strain, Roubini o El-Erian.','apoyándose en Salas, Strain, Roubini o El-Erian.')
d(r'llegan a Chile? \p{39}',r'llegan a Chile? \p{44}')
D=D.replace(r'\p{36}',r'\p{37}'); d(r'\p{31}',r'\p{32}'); d(r'\p{26}',r'\p{27}')
s=s[:i]+D+s[j:]
# claves
r('secciones 3.1 a 3.5.}','secciones 3.1 a 3.5; la de tipo de cambio, en 3.6.}')
r('el tipo de cambio flexible amortigua.\n','el tipo de cambio flexible amortigua. \\emph{Cambiaria:} no intervenir para bajar el nivel, porque la causa es real; sí, si el mercado deja de funcionar, con monto, plazo y operación esterilizada.\n')
bloque(r'\item Baja la demanda de EE.UU.',r'\item \textbf{Focalizado:}',r'''\item \emph{Largo plazo:} escala, competencia, insumos más baratos y menores costos de transacción; las ganancias son moderadas y hay sectores que pierden. \emph{Volatilidad:} la minería es el 57\,\% de las exportaciones. Si un socio sube aranceles, baja la demanda externa, el peso se deprecia y compensa una parte; además, la incertidumbre frena la inversión. El arancel también daña a quien lo pone: sube sus precios y baja su salario real. \emph{Política:} TLC con rebajas unilaterales, diversificar, negociar. Sin represalias: Chile es un país pequeño y solo encarecería sus importaciones.
''')
r(r'\subsection*{Reserva D}',r'''\subsection*{Reserva C}
\begin{itemize}[leftmargin=*,itemsep=2pt,topsep=2pt]
\item \textbf{RC1.} \emph{2019:} estallido social; hasta US\$10.000 millones al contado y US\$10.000 millones en \emph{forward}; bajó la volatilidad. \emph{2022:} cobre a la baja; el dólar subió 24\,\% en cinco semanas, hasta \$1.042,97; resultado «dudoso». Intervenir sirve contra un pánico, no contra una causa de fondo. \emph{Hoy:} no, mientras el mercado funcione. Defender lo contrario también vale si fijas un criterio claro (mercado sin liquidez, expectativas sueltas).
\item \textbf{RC2.} La crisis asiática volvió rígida la banda: defenderla exigía subir la tasa en recesión. Con capitales libres no se puede fijar a la vez el tipo de cambio y la tasa. \emph{Se gana} política monetaria propia, ajuste ante shocks reales y menos especulación. \emph{Miedo a flotar} (Calvo y Reinhart): traspaso a la inflación y deudas en dólares. Se supera con traspaso bajo, poca deuda en dólares y cobertura.
\item \textbf{RC3.} \emph{Precios:} transables de la canasta e insumos importados. \emph{Actividad:} las empresas con deuda en dólares se empobrecen e invierten menos, aunque los exportadores ganan. El traspaso es menor con más proveedores que compiten, demanda débil, alza transitoria y expectativas ancladas.
\item \textbf{RC4.} El ACE cubre sobre todo bienes, entre países de la región; el TLC suma servicios, inversiones, propiedad intelectual y compras públicas. \emph{Beneficios:} acceso, reglas estables y menores costos de transacción. \emph{Costos:} administración, menos espacio de política y desviación de comercio (compro al socio más caro porque no paga arancel). Cifra: arancel general de 6\,\%, efectivo de 0,72\,\% en 2020.
\item \textbf{RC5.} Baja la demanda de EE.UU. y parte de las ventas se desvía a otros mercados, quizá con descuento. El peso se deprecia y compensa una parte. A largo plazo se desalienta la inversión minera. \emph{Respuesta:} negociar una exención, diversificar destinos y agregar valor, sin represalias. A la fecha es una propuesta (15\,\% desde 2027), no una medida vigente.
\end{itemize}

\subsection*{Reserva D}''')
bloque(r'\item \textbf{RD3.}',r'\item \textbf{RD4.}',r'''\item \textbf{RD3.} El Banco Central apunta a 3\,\% a dos años plazo y mueve la tasa para llevar ahí la proyección. Si el público cree en la meta, los shocks transitorios no pasan a salarios y contratos, y desinflar cuesta menos empleo. El exportador de recursos recibe más shocks por el tipo de cambio: una banda más ancha evita reaccionar a cada uno.
''')
r('El arancel es un shock de oferta: sube precios y baja la eficiencia.','El arancel es un shock de oferta: sube precios y baja la eficiencia. \\emph{Salas} (2025): daña a quien lo aplica, porque encarece insumos y baja el salario real y la demanda.')
open('v2/sim.tex','w',encoding='utf8',newline='\n').write(s)
