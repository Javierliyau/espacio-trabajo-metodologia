import re
M='C:/Proyecto Metodologia de estudio/datos/material/politica-economica/2026-12-14-prediccion-final-pep-unica-salas.tex'
s=open(M,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
def bloque(ini,fin,nuevo):
    global s
    i=s.index(ini); j=s.index(fin,i); s=s[:i]+nuevo+s[j:]
# portada
r(r'versión del 14-12-2026',r'\textbf{versión 2}, 14-12-2026')
r('''\\textbf{Alcance:} las lecturas en verde (materias 1 a 17) y las ppt de clases.\\\\''','''\\textbf{Alcance:} las lecturas en verde (materias 1 a 17) y las ppt de clases, ahora con \\textbf{política cambiaria} (40 láminas) y \\textbf{apertura y política comercial} (55), que Salas envió hoy.\\\\''')
bloque(r'\item \textbf{Si hay sorpresa, lo más',r'\end{enumerate}',r'''\item \textbf{La sorpresa más probable es el tipo de cambio} (§3.6). Tiene ppt propia recién enviada, el dólar marcó un récord en noviembre y Salas dirigió este año una nota sobre el tema.
''')
r('''\\begin{nuevo}
\\textbf{La respuesta en una línea por pregunta}''','''\\begin{nuevo}
\\textbf{Qué cambió con las dos ppt:} \\textbf{apertura} sube de 54 a 61\\,\\%; entra el \\textbf{tipo de cambio} como tema propio, con 52\\,\\%; \\textbf{Trump} sube de 39 a 44\\,\\%; bajan un poco gasto social, fiscal y crisis. Es nuevo §3.6, y se rehízo §3.3.
\\end{nuevo}

\\begin{nuevo}
\\textbf{La respuesta en una línea por pregunta}''')
r(r'\textbf{Apertura:} sube la productividad y también la exposición. Se diversifica y se amortigua; no se cierra.',r'\textbf{Apertura:} sube la productividad y también la exposición. El arancel daña sobre todo a quien lo pone: se negocia y se diversifica; no se toman represalias.')
r(r'''y el desempleo sigue subiendo.
\end{enumerate}''',r'''y el desempleo sigue subiendo.
\item \textbf{Tipo de cambio:} flotar absorbe los shocks. Intervenir calma la volatilidad, pero no fija el nivel.
\end{enumerate}''')
# s1
r(r'Ppt Economía mundial S46-48; CNP; IPoM. \emph{Sin ppt propia}',r'\textbf{Ppt Política comercial} (55 láminas); Economía mundial S46-48; CNP')
r(r'Ppt Inflación S21, S42, S59; IPoM sept. 2026',r'Ppt Inflación S21, S42, S59; \textbf{ppt Cambiaria}; IPoM sept. 2026')
# s2 ranking
bloque('1 & Shock de oferta externo y estab',r'\end{tabularx}}',r'''1 & Shock de oferta externo y estabilización & 80\,\% & \textbf{62\,\%} & Salió, y 2026 es ese caso: guerra y petróleo\\
2 & Apertura, aranceles, cobre y volatilidad & 78\,\% & \textbf{61\,\%} & Salió, y ahora tiene ppt propia ($\uparrow$ de 54)\\
3 & Trade-off de corto plazo y crecimiento de largo & 75\,\% & \textbf{59\,\%} & Salió; une dos ppt enviadas y la CNP\\
4 & Gasto social, Gini y recesión & 65\,\% & \textbf{54\,\%} & Salió; CASEN, pero sigue sin ppt ($\downarrow$ de 56)\\
5 & Diagnóstico de Chile 2026 & 65\,\% & \textbf{54\,\%} & Salió; basta actualizar los datos\\
\midrule
6 & \textbf{Tipo de cambio:} régimen, traspaso, intervención & 60\,\% & \textbf{52\,\%} & \textbf{Nuevo:} ppt propia, récord del dólar y nota de Salas\\
7 & Trump y desglobalización & 45\,\% & \textbf{44\,\%} & Tres lecturas; la ppt cita su columna ($\uparrow$ de 39)\\
8 & Política fiscal: balance estructural, reactivar o consolidar & 40\,\% & \textbf{42\,\%} & Ppt completa, no preguntada de frente\\
9 & Crisis mundiales y combinación de políticas & 35\,\% & \textbf{39\,\%} & Ppt de 48 láminas (Parte IV)\\
10 & Instrumentos y canales de la política monetaria & 35\,\% & \textbf{39\,\%} & Ppt de 65 láminas\\
11 & Ffrench-Davis: apertura, deuda y recesión de 1999 & 30\,\% & \textbf{37\,\%} & Los bloques de lectura más largos\\
12 & Por qué se estancó la PTF en Chile & 30\,\% & \textbf{37\,\%} & CNP; puede ir dentro de la n.º 3\\
13 & Metas de inflación y banda de metas & 25\,\% & \textbf{34\,\%} & Inflación S29 y lectura 11\\
14 & Piketty: desigualdad y $r>g$ & 25\,\% & \textbf{34\,\%} & Lectura 1\\
15 & Blanchard: política macro después de 2008 & 25\,\% & \textbf{34\,\%} & Lectura 5 y Economía mundial S25\\
16 & Regulación financiera como pregunta propia & 15\,\% & \textbf{29\,\%} & Sin ppt propia ni lectura\\
17 & Creación de dinero: definir o calcular & 10\,\% & \textbf{27\,\%} & Está en S12-17, pero no es su estilo\\
\midrule
 & \emph{Formato:} cinco desarrollos de igual peso & 80\,\% & \textbf{62\,\%} & Es el de la prueba pasada\\
 & \emph{Formato:} alguna nombra a un autor & 35\,\% & \textbf{39\,\%} & Antes no ocurrió\\
 & \emph{Formato:} alguna pide solo definir o enumerar & 20\,\% & \textbf{32\,\%} & Antes no ocurrió\\
\bottomrule
''')
r(r'\section*{3. Las cinco preguntas probables, respondidas}',r'\section*{3. Las seis preguntas probables, respondidas}')
r('petróleo}{61','petróleo}{62'); r('cobre}{54','cobre}{61'); r('amortiguador}{56','amortiguador}{54')
r(r'\emph{Cambiaria:} dejar flotar, porque el tipo de cambio absorbe parte del shock.',r'\emph{Cambiaria:} dejar flotar, porque el tipo de cambio absorbe parte del shock; intervenir solo si el mercado deja de funcionar (§3.6).')
r(r'Hubo un amortiguador: el cobre subió y los términos de intercambio mejoran en el año, así que la presión sobre el peso es menor que la que traería el petróleo por sí solo.',r'El cobre alto amortiguó el golpe, pero en noviembre cayó cerca de 20\,\% en un mes y el dólar rozó los \$1.050, un récord\ext: los dos shocks se sumaron.')
# 3.3
bloque(r'\begin{modelo}{Respuesta modelo}'+'\n'+r'\textbf{D.} La apertura es',r'\preg{3.4}',r'''\begin{modelo}{Respuesta modelo}
\textbf{D.} La apertura es la reducción de barreras al comercio. Chile usó tres caminos: rebajas unilaterales, acuerdos bilaterales y acuerdos multilaterales \f{Comercial S4}.

\textbf{M, crecimiento.} Chile es un mercado pequeño, así que exportar le da (1) escala y acceso a mercados; (2) competencia, que mueve trabajo y capital hacia las empresas más eficientes; (3) bienes de consumo e insumos más baratos \f{S9}; (4) menores costos de transacción, por las reglas estables de los acuerdos \f{S11-12}. Tiene costos: desplaza productores y empleos locales y expone al \emph{dumping} \f{S10}. Según la ppt, los costos de ajuste son pequeños a corto plazo, \textbf{y menores si el tipo de cambio es flexible} \f{S48}.

\textbf{M, volatilidad.} La canasta está concentrada: 57\,\% de las exportaciones es minería \f{S17}. Si cae el cobre, entran menos dólares, el peso se deprecia, sube la inflación importada y bajan la inversión minera y la recaudación. El \textbf{arancel de otro país} entra por la misma puerta: baja la demanda externa. También daña a quien lo pone: encarece importados e insumos, sube la inflación, cae el salario real y con él la demanda \f{columna de Salas, citada en S54}.

\textbf{E.} El arancel promedio bajó de 94\,\% en 1973 a 10\,\% en 1980-82, subió a 34,4\,\% en 1985 por la crisis y llegó a 6\,\% en 2002 \f{S5}. Con 29 acuerdos, el arancel efectivo fue de solo 0,72\,\% en 2020 \f{S6}. Para el riesgo: en la guerra comercial de 2018-19, el crecimiento mundial pasó de 4\,\% (2017) a 3,3\,\% (2019) \f{columna de Salas}. EE.UU. compró US\$15.615 millones en 2024, menos de la mitad que China, con US\$37.624 millones \f{S18}.

\textbf{P.} (1) \emph{Combinar TLC con rebajas unilaterales}, la mejor política según la ppt, porque reduce la desviación de comercio \f{S52}. (2) \emph{Diversificar} productos y destinos: servicios, alimentos, litio con más valor agregado, India y el Sudeste Asiático. (3) \emph{Usar mejor los acuerdos}: certificación y trámites simples para que exporten más pymes. (4) \emph{Ante los aranceles, negociar} y apoyarse en otros socios. Una represalia de un país pequeño no cambia el precio mundial y encarece sus propias importaciones. (5) \emph{Amortiguar}: tipo de cambio flexible y regla fiscal con cobre de mediano plazo.

\textbf{C.} La apertura suma crecimiento, pero sus ganancias son moderadas, presiona los recursos naturales y apenas mejora la distribución \f{S53}. Necesita diversificación, ahorro y protección a los que pierden. La volatilidad no es un argumento para cerrarse, sino para no depender de un solo producto.
\end{modelo}

\textbf{Si piden los acuerdos} \f{S14, S22-26}: de menor a mayor alcance, un AAP da preferencias en algunos productos; un ACE libera la mayor parte del comercio de bienes; un TLC suma servicios, inversiones, propiedad intelectual y compras públicas. \emph{Costos del TLC:} administración, desviación de comercio, menos espacio para políticas propias y reglas de origen cruzadas («plato de espaguetis»).\\
\textbf{Desviación de comercio:} compro al socio porque no paga arancel, aunque un tercero produzca más barato. Creación de comercio: reemplazo producción local cara por la del socio más eficiente.\\
\textbf{Al día}\ext: el cobre refinado sigue sin arancel en EE.UU.; hay una propuesta de 15\,\% desde 2027 y 30\,\% desde 2028. Los compradores se adelantan y acumulan cobre: hoy sube la demanda y mañana puede faltar.\\
\textbf{Matiz} (Ffrench-Davis; no tengo el PDF, confírmalo en el libro): critica la apertura de 1973-82 por rápida, pareja y con atraso cambiario. No critica abrirse, sino \emph{cómo} se abrió.\\
\textbf{Error típico:} quedarse en «los TLC son buenos» sin el mecanismo, o no mencionar el tipo de cambio.

''')
# 3.6
r('\\section*{4. Las sorpresas posibles, en corto}',r'''\preg{3.6}{Tipo de cambio: ¿flotar o intervenir?}{52\,\%}

\begin{nuevo}
\textbf{Por qué puede caer.} El 25 de noviembre el dólar rozó los \$1.050, su máximo histórico\ext, y se abrió el debate sobre si el Banco Central debe intervenir. Es la misma pregunta que la ppt responde para 2019 y 2022.
\end{nuevo}

\begin{modelo}{Respuesta modelo}
\textbf{D.} Hay regímenes puros (fijo y flotante) e intermedios (banda, flotación sucia y reptante) \f{Cambiaria S2}. Chile flota desde el 2 de septiembre de 1999: el mercado fija el precio y el Banco Central interviene solo en casos excepcionales \f{S13}.

\textbf{M, por qué flotar.} Entre 1984 y 1999 hubo una banda, que partió en $\pm$0,5\,\% y llegó a $\pm$12,5\,\% en 1997. Mientras más ancha, más autonomía monetaria \f{S5-7}. La crisis asiática la volvió demasiado rígida: para defenderla había que subir la tasa en plena recesión \f{S12}. Con capitales libres no se puede fijar a la vez el tipo de cambio y la tasa. Al flotar, la tasa queda para la inflación, el tipo de cambio absorbe los shocks reales con menor costo en producto y se frena al capital especulativo \f{S14}.

\textbf{M, por qué da miedo} (Calvo y Reinhart) \f{S15}. (1) \emph{Traspaso a precios:} el dólar caro encarece los transables y los insumos \f{S17-21}. (2) \emph{Hoja de balance:} quien debe en dólares y gana en pesos se empobrece, invierte menos y la depreciación se vuelve recesiva. Flotar funciona si el traspaso es bajo, hay poca deuda en dólares y existe cobertura \f{S16}.

\textbf{E.} \emph{2019:} tras el estallido, el Banco Central anunció hasta US\$10.000 millones al contado y otros US\$10.000 millones en \emph{forward}; la volatilidad bajó y la ppt lo evalúa como positivo \f{S26-29}. \emph{2022:} el dólar subió 24\,\% entre el 6 de junio y el 14 de julio, con máximo de \$1.042,97; se intervino desde el 18 de julio y el resultado fue «dudoso» \f{S37-39}. \emph{La diferencia:} en 2019 hubo un pánico interno y transitorio; en 2022 empujaban fuerzas de fondo, como el cobre a la baja.

\textbf{P.} Hoy \textbf{no intervendría para bajar el nivel}. El alza tiene causas reales: cobre más barato, actividad débil y la Reserva Federal subiendo la tasa\ext. Vender reservas contra eso las gasta y dura poco. Sí intervendría si el mercado dejara de funcionar (sin liquidez o con alzas que se alimentan solas), con cuatro reglas: monto y plazo anunciados, operación \emph{esterilizada} para no mover la tasa, objetivo de volatilidad y no de nivel, y fecha de término. Para el traspaso a precios está la TPM; para las empresas, la cobertura cambiaria.

\textbf{C.} La flotación es el primer amortiguador de un país que exporta cobre. Intervenir es un seguro para emergencias, no una política de precios. Cambiaría de opinión si la depreciación pasara a las expectativas de inflación a dos años.
\end{modelo}

\textbf{Dos intervenciones distintas, no las confundas.} \emph{Banco Central:} usa reservas para dar liquidez al mercado. \emph{Hacienda:} vende dólares para pagar gasto en pesos; no es política cambiaria, aunque aumente la oferta. Una nota de agosto de 2026, basada en una tesis que \textbf{guió Salas}, concluye que las ventas fiscales de 2022-24 \textbf{no cambiaron de forma persistente} el dólar: reaccionaron a él \f{Nota PEC 28}. Este mes Hacienda vende hasta US\$1.000 millones por semana\ext.\\
\textbf{Los dos lados hoy}\ext: \emph{contra intervenir}, Costa (interviene solo si el mercado no puede absorber el shock) y Corbo (no es necesario). \emph{A favor de hacer algo}, Fernández, de Gemines: dejar de comprar dólares sobre \$1.000 y subir la tasa.\\
\textbf{Las cinco intervenciones} \f{S22-23}: 2001, 2002-03 y 2019-20 por dólar alto; 2008 y 2011 por dólar bajo. Aparte va 2022. En 2021 se compraron reservas de forma gradual, como seguro \f{S31-32}.\\
\textbf{La paradoja de 2021} \f{S35}: si la tasa local supera a la externa, deberían entrar capitales y apreciarse el peso. No pasó, porque la incertidumbre pesó más que la diferencia de tasas.\\
\textbf{Error típico:} invertir el lenguaje. Si sube el dólar, \textbf{el peso se deprecia}. El título de S37 dice «el dólar se deprecia», pero el texto muestra lo contrario.

\section*{4. Las sorpresas posibles, en corto}''')
r('consolidar? (44','consolidar? (42'); r('combinación de políticas (41','combinación de políticas (39')
bloque(r'\textbf{4.3 Metas',r'\textbf{4.4',r'''\textbf{4.3 Metas de inflación y banda de metas (34\,\%)} Al dejar la banda \emph{cambiaria} en 1999, el ancla pasó a ser la meta de inflación de 3\,\% \f{Inflación S26}. No confundas las dos bandas: la \emph{de metas} es el rango tolerado para la inflación. Se fue ajustando con la desinflación de los noventa, y un país exportador de recursos naturales tiende a necesitar una más ancha, porque el tipo de cambio le trae inflación transitoria \f{S29}.

''')
r('desglobalización (39','desglobalización (44')
r(r'Para EE.UU., un arancel actúa como un shock de oferta: sube precios y baja la eficiencia.',r'\emph{Salas} (columna de mayo de 2025, citada en Comercial S54): el arancel daña a quien lo aplica, porque encarece importados e insumos, sube la inflación y bajan el salario real y la demanda. El FMI recortó entonces el crecimiento de EE.UU. de 2,7 a 1,8\,\% y el de Chile de 2,2 a 2,0\,\%.')
r('Piketty (36 y 34','Piketty (37 y 34')
# cifras
r(r'Cobre y petróleo & 2026: US¢610 la libra y US\$87 el barril \f{IPoM} & No lo busqué\\[2pt]',r'''Cobre y petróleo & 2026: US¢610 la libra y US\$87 el barril \f{IPoM} & Cobre cerca de US¢540 y Brent US\$85 (11-12)\\[2pt]
Tipo de cambio & Máximo de 2022: \$1.042,97; promedio de ese año: \$849 \f{Cambiaria S37-39} & Récord cercano a \$1.050 (25-11); entre \$1.025 y \$1.031 el 11-12\\[2pt]
Comercio & Arancel: 94\,\% (1973), 6\,\% general y 0,72\,\% efectivo (2020); 29 acuerdos; acceso preferencial al 85\,\% del PIB mundial \f{Comercial S5-6, S15} & Cobre refinado sin arancel en EE.UU.; propuesta de 15\,\% desde 2027\\[2pt]''')
open('v2/pred.tex','w',encoding='utf8',newline='\n').write(s)
