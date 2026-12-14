g=open('guion.tex',encoding='utf8').read()
pre=g[:g.index('% #1 color #2 nombre')].replace('guion para dos}','guion con el sitio}')
tail=g[g.index('\\clearpage\\fontsize{12.5}'):]
tail=tail.replace(' Los créditos de las imágenes están en la lámina 11.',' Las capturas son del mismo sitio y del mismo día; los recuadros rojos son nuestros. Las del artículo se reproducen con licencia CC BY 4.0.')
B='https://www.cambridge.org/core/journals/revista-de-historia-economica-journal-of-iberian-and-latin-american-economic-history'
A=B+'/article/south-american-meat-industry-during-the-first-global-economy-18601930/08950A0CBAEF67746C079B19798424EB'
def im(f,w):return r'\includegraphics[width=%scm]{sitio/%s.png}'%(w,f)
def fr(x):return r'\fcolorbox{black!35}{white}{%s}'%x
P=[]
def par(q,t,idea,img,url,clic,txt,nota):P.append((q,t,idea,img,url,clic,txt,nota))
J=('rojo',r'\PA');D=('azul',r'\PB')
par(J,'35 s','nombre doble → España, 1983 → Cambridge y Carlos III → quién hace cada parte.',fr(im('01-inicio',17)),B,
r'la portada del sitio (\textbf{Journal home}), ya abierta al empezar.',
r'''Buenos días. Nos tocó la \emph{Revista de Historia Económica}, que también se llama \emph{Journal of Iberian and Latin American Economic History}. Este es su sitio web.

Nació en España en 1983. Hoy la publica Cambridge University Press para el Instituto Figuerola, de la Universidad Carlos III de Madrid. \acc{señalar el logo, a la derecha}

Yo voy a mostrar la revista: qué estudia, cómo elige lo que publica y qué peso tiene. Después, Danilo va a mostrar un artículo del último número.''',
r'el año 1983 no aparece en esta pantalla; se dice de palabra. Los recuadros rojos marcan las dos pestañas que van a usar.')
par(J,'1 min 10 s','historia económica → Iberia y América Latina → largo plazo → comparar con el mundo.',fr(im('02-about',17.1)),B+'/information/about-this-journal',
r'clic en la pestaña \textbf{Journal information}. Se abre sola en «About this journal». Señala el párrafo marcado.',
r'''Aquí está su orientación. Su disciplina es la historia económica, y también la historia del pensamiento económico. Su región es la península ibérica y América Latina.

Lo que más la define está en esta parte. \acc{señalar «long-term analysis»} Pide análisis de largo plazo, y le da importancia a que cada caso se ubique en el contexto mundial, sobre todo con comparaciones entre países.

Arriba se ve que salen tres números al año. Publica en inglés y en español, justamente para que los debates de la región se lean también afuera.''',
r'los números salen en marzo, septiembre y diciembre. «Economic thought» es pensamiento económico. ISSN 0212-6109 en papel y 2041-3335 en línea.')
par(J,'40 s','editora jefa en España → coeditores en México y Uruguay → América Latina también decide.',fr(im('03-board',17.1)),B+'/information/about-this-journal/editorial-board',
r'en el menú de la izquierda, clic en \textbf{Editorial board}. Señala los tres nombres.',
r'''Nos llamó la atención quién la dirige. La editora jefa es María Ángeles Pons, de la Universidad de Valencia. Pero los otros dos editores trabajan en México y en Uruguay.

O sea, América Latina no es solo un tema de la revista: también participa en las decisiones. En el consejo editorial hay además una académica de una universidad chilena, Bernardita Escobar, de la Universidad de Valparaíso.''',
r'Bernardita Escobar aparece más abajo en la misma página; no hace falta bajar. La directora adjunta es M. Isabel Bartolomé Rodríguez, de Sevilla. El primer párrafo dice que buscan equilibrio de género entre evaluadores y consejo.')
par(J,'50 s','doble ciego → se juzga el trabajo y no el nombre → rechaza a casi cuatro de cada diez.',fr(im('04-review',17.1)),B+'/information/peer-review-information/review-process',
r'en el menú de la izquierda, clic en \textbf{Peer review information} y después en \textbf{Review process}.',
r'''Esta es la parte central de su política editorial: cómo decide qué publica. Usa revisión de pares de doble ciego. Quien evalúa no sabe quién escribió, y quien escribió no sabe quién evalúa. Así se juzga el trabajo y no el nombre.

Además, el texto tiene que ser original y no estar en evaluación en otra revista.

Esto no está en la pantalla, sino en la nota editorial de este año: en 2025 llegaron 52 manuscritos y se rechazó el 39 por ciento. Y más de la mitad, el 54 por ciento, trataba sobre América Latina.''',
r'en 2024 el rechazo fue de 31 \%. Del resto de los manuscritos, cerca de 17 \% trata sobre España y Portugal y 29 \% tiene alcance mundial. La nota editorial está enlazada en la última página.')
par(J,'40 s','híbrida: suscripción o acceso abierto → invita a compartir los datos.',fr(im('05-oa',17.1)),B+'/information/journal-policies/open-access-options',
r'en el menú de la izquierda, clic en \textbf{Journal policies} y después en \textbf{Open access options}. Señala la primera frase.',
r'''Una vez aceptado, el artículo puede salir por suscripción o en acceso abierto. Por eso dice que es una revista híbrida. En 2024, 7 de sus 16 artículos se podían leer gratis.

Y en este mismo menú está la política de transparencia. \acc{señalar «Research transparency», sin hacer clic} Ahí la revista invita a los autores a explicar sus fuentes y métodos y, cuando se pueda, a dejar sus datos disponibles para los lectores.''',
r'la política de transparencia dice «we encourage», o sea, recomienda; no obliga. Publicar en abierto suele tener un cobro (APC), que muchas veces cubre un convenio de la universidad.')
par(J,'50 s','factor de impacto 1 → bajo para economía, bueno para historia → se lee cada vez más.',fr(im('06-metrics',17.1)),B+'/information/about-this-journal/journal-metrics',
r'en el menú de la izquierda, clic en \textbf{About this journal} y después en \textbf{Journal metrics}. Baja hasta la tabla.',
r'''¿Qué peso tiene? Su factor de impacto es 1. Eso significa que, en promedio, cada artículo reciente recibe una cita al año.

Para economía es bajo, porque ahí se cita mucho más. Para historia es una buena posición: en el índice SJR está en el primer cuartil, es decir, en el cuarto superior de su área.

Es una revista chica, pero cada vez se lee más: pasó de unas 5 mil descargas en 2016 a 73 mil en 2025.''',
r'las descargas y el cuartil no están en esta pantalla. Puestos en el JCR 2025: 415 de 626 en Economía, 16 de 45 en Historia de las Ciencias Sociales y 32 de 45 en Historia. La buena posición en historia es la del SJR; en el JCR va más atrás.')
par(J,'30 s','está en los índices principales → especializada, con público que crece → pasa Danilo.',fr(im('07-index',17.1)),B+'/information/about-this-journal/abstracting-and-indexing',
r'en el mismo menú, clic en \textbf{Abstracting and indexing}. Señala las tres marcadas.',
r'''Y está en los índices principales: EconLit, que es el de economía; Scopus, y el Social Science Citation Index. Eso ayuda a que sus artículos se encuentren y se citen.

Nuestra lectura es que es una revista especializada: pocos artículos, muy enfocada y con un público que crece.

Ahora Danilo va a mostrar cómo se ve eso en un artículo concreto.''',
r'mientras hablas de la última idea, Danilo puede tomar el computador.')
par(D,'40 s','último número → épocas y países distintos → elegimos el de la carne.',fr(im('08-latest',17.1)),B+'/latest-issue',
r'clic en la pestaña \textbf{Latest issue}. Baja un poco para mostrar los títulos y vuelve al primero.',
r'''Gracias. Este es el último número, de septiembre de 2026. Si bajamos, se ve lo que contaba Javier: azúcar de Brasil a Portugal en el siglo dieciocho, comercio entre Argentina y Japón en los años treinta, banca española en los setenta y ochenta. \acc{bajar despacio}

Elegimos el primero, por tres razones: calza con la primera globalización que vimos en el curso, incluye a Chile y cualquiera puede leerlo, porque es de acceso abierto.''',
r'el candado naranjo es el símbolo de acceso abierto. Para seguir, clic en el título marcado.')
par(D,'45 s','¿de quién era la industria de la carne? → toda Sudamérica, no solo Argentina.',fr(im('09-articulo',14.5)),A,
r'clic en el título del artículo. El resumen en español (\textbf{Resumen}) está justo debajo del inglés: baja un poco y déjalo en pantalla.',
r'''Se llama «La industria cárnica sudamericana durante la primera economía global, 1860 a 1930», y es de Andrea Lluch, Pablo Delgado y Vicente Pinilla.

La pregunta es simple: ¿de quién era la industria de la carne y cómo cambió hasta 1930?

La mayoría de los estudios mira un solo país, sobre todo Argentina. Este mira toda Sudamérica, incluida la Patagonia chilena, y también los casos que fracasaron.''',
r'el título en español es traducción nuestra. Dice «diciembre de 2025» porque ese día salió en línea; en el número es de septiembre de 2026.')
def dos(a,b):return r'{\footnotesize\color{gris}Primero, clic en el botón marcado para agrandar:}\\[2pt]%s\\[4pt]{\footnotesize\color{gris}Así queda en pantalla:}\\[2pt]%s'%(fr(im(a,15.5)),fr(im(b,12.2)))
par(D,'1 min','frío → 1882 → Gran Bretaña compra → el Río de la Plata domina.',dos('10a-fig1','10b-fig1'),A+r'\#fig1',
r'en el índice de la izquierda (\textbf{Article contents}), clic en \textbf{Early developments…} y baja un poco hasta \textbf{Figure 1}. Clic en el botón marcado para agrandar; se cierra con la X.',
r'''Antes del frío industrial, la carne fresca no podía cruzar el Atlántico. Con barcos y plantas refrigeradas, sí.

Esta curva muestra las importaciones británicas. \acc{recorrer la curva} Hasta 1880 casi no existen; después crecen con fuerza, caen durante la Primera Guerra y vuelven a subir.

En 1882 se abre en Argentina la primera planta moderna de Sudamérica, con capital británico. El Río de la Plata, es decir, Argentina y Uruguay, pasa de un tercio del volumen mundial exportado a un 60 por ciento a fines de los años veinte.

Pero había una debilidad: cerca del 90 por ciento de la producción la compraba un solo cliente, el Reino Unido.''',
r'habla de la forma de la curva y no de los niveles. En clase (Tema 3) la refrigeración de la década de 1880 salió como ejemplo del transporte de perecibles.')
par(D,'1 min','Swift llega en 1907 → baja precios para ganar cuota → acuerdo → se repite tres veces.',dos('11a-fig5','11b-fig5'),A+r'\#fig5',
r'cierra la figura anterior con la X. En el índice de la izquierda, clic en \textbf{Meat wars in Río de la Plata…} y baja un poco hasta \textbf{Figure 5}. Agrándala.',
r'''Hasta 1906 el negocio era británico y local. En 1907 entra la estadounidense Swift, que compra una planta en La Plata, y empieza la competencia dura.

Los autores hablan de tres «guerras de la carne»: son los tres círculos. El mecanismo se repite: una empresa quiere más cuota y presiona el mercado hasta que las demás aceptan un nuevo reparto.

En la primera, Swift vendió muy barato en Londres. \acc{señalar el primer círculo} Se ve cómo cae el precio, hasta que en 1911 firman un acuerdo. La segunda es de 1912 y 1913, y la tercera parte en 1925.''',
r'los círculos son de los autores, no nuestros. En la segunda guerra el precio no cae, sube un poco; si preguntan, dilo tal cual. El salto de 1914 a 1917 es la Primera Guerra Mundial, y faltan datos hasta 1920.')
par(D,'35 s','cuotas de 24, 24 y 22,5 → tres empresas con el 71 \\%.',fr(im('12-tabla5',16.5)),A+r'\#S0212610925100827\_tab5',
r'cierra la figura con la X. En el índice de la izquierda, clic en \textbf{British and US capital…} y baja unas tres pantallas hasta \textbf{Table 5}. Es la bajada más larga: conviene tenerla abierta en otra pestaña.',
r'''Así quedó el reparto en 1927, después de la tercera guerra. \acc{señalar las tres primeras filas} Swift y Armour, de Estados Unidos, tienen casi la mitad. Y al lado, Vestey, británica, con 22,5 por ciento.

Entre las tres suman cerca del 71 por ciento. Es un cartel: pocas empresas que se reparten el mercado.''',
r'24,4 + 23,9 + 22,5 = 70,8 \%. Son cuotas de exportación del Río de la Plata, no de toda Sudamérica. «Cartel» es nuestra forma de resumirlo; el artículo habla de acuerdos y cuotas.')
par(D,'1 min','Magallanes → ovejas → cinco plantas chicas → sin Estados Unidos.',fr(im('13-chile',15.2)),A+r'\#sec4',
r'en el índice de la izquierda, clic otra vez en \textbf{Meat wars in Río de la Plata…} y \textbf{sube} media pantalla: es el penúltimo párrafo antes de ese título.',
r'''¿Y Chile? Aquí la historia es distinta. \acc{señalar la primera frase} Las empresas de Estados Unidos no entraron a la Patagonia chilena.

Hubo cinco plantas: Río Seco, que abrió en 1905 cerca de Punta Arenas; Puerto Sara, Natales, Bories y Tres Puentes. Eran más chicas y con menos tecnología. Trabajaban con ovejas, y pertenecían a ganaderos de Magallanes y a capital británico.

Por eso conviene mirar toda la región: el mismo mercado mundial produjo resultados distintos. En el Río de la Plata, grandes empresas. En Magallanes, capital regional y británico. Y en Venezuela fracasó: la planta de Puerto Cabello cerró en 1926.''',
r'en pantalla solo salen Río Seco y Puerto Sara; las cinco plantas aparecen juntas al final de la sección 6, justo antes de las conclusiones. Río Seco era de capital británico.')
par((('azul'),r'\PB, y cierra \PA'),'1 min 10 s','no fue solo Estados Unidos → pocas manos → importa el tamaño → el artículo retrata a la revista.',fr(im('14-conclusiones',15.6)),A+r'\#sec7',
r'en el índice de la izquierda, clic en \textbf{Conclusions} y baja una pantalla. Señala las frases marcadas.',
r'''\textbf{\color{azul}\PB:} El artículo concluye tres cosas. Primero, Estados Unidos ganó mucho peso, pero no lo controló todo: siguió habiendo capital británico y local. Segundo, el negocio quedó en pocas manos. Y tercero, desde mediados de los años veinte importa más el tamaño de la empresa que su nacionalidad.

\textbf{\color{rojo}\PA:} Y por eso lo elegimos para mostrar la revista. Tiene todo lo que ella pide: una región completa, setenta años de historia y contexto mundial.

Si nos quedamos con una idea, es esta: la revista estudia a América Latina como parte de la economía mundial, y no como un caso aislado. Muchas gracias.''',
r'las tres conclusiones van en el mismo orden que las frases marcadas. «Tamaño» resume lo que el artículo llama escala, finanzas y capacidad comercial.')
N=len(P)
mac=r'''\newcommand{\acc}[1]{{\color{gris}\itshape[#1]}}
\newcommand{\apoyo}[1]{\par\vfill{\normalsize\color{gris}\textbf{Para ti, no lo digas:} #1\par}}
\newcommand{\caja}[2]{\begin{tcolorbox}[colback=#1,colframe=#1,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=4pt,bottom=4pt,before skip=5pt,after skip=5pt,fontupper=\normalsize\raggedright]#2\end{tcolorbox}}
\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{.5pt}
\setlength{\parskip}{6pt}
'''
p1=r'''\begin{document}
{\small\color{gris}Historia Económica Mundial · Prof. Robles · Presentación de revista (10 \%%)}\par
{\tit\fontsize{20}{25}\selectfont Guion para dos, con el sitio proyectado}\par
{\itshape\color{rojo}Revista 7: Revista de Historia Económica (RHE-JILAEH)}

\begin{tcolorbox}[colback=rojo,colframe=rojo,coltext=white,fontupper=\raggedright,sharp corners,left=8pt,right=8pt,top=5pt,bottom=5pt]
\textbf{\PA: la revista} (paradas 1 a 7, unos 5 min)\\ Qué es, orientación disciplinaria, política editorial y características.\end{tcolorbox}
\begin{tcolorbox}[colback=azul,colframe=azul,coltext=white,fontupper=\raggedright,sharp corners,left=8pt,right=8pt,top=5pt,bottom=5pt]
\textbf{\PB: el artículo} (paradas 8 a 14, unos 6 min)\\ La industria de la carne en Sudamérica, 1860–1930. El cierre es de los dos.\end{tcolorbox}

\h{Cómo usar este guion}
Cada página es una parada en el sitio. La captura muestra lo que debería verse en la pantalla; \textbf{los recuadros rojos son nuestros} y marcan dónde hacer clic o qué señalar. Mientras uno habla, el otro puede manejar el computador.

\h{Qué pide el profesor y dónde está}
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}X l l@{}}\hline
\textbf{Punto del programa} & \textbf{Parada} & \textbf{Habla}\\\hline
Orientación disciplinaria & 2 & \PA\\
Política editorial & 4 y 5 & \PA\\
Características básicas & 1, 3, 6 y 7 & \PA\\
Destacar brevemente un artículo de interés & 8 a 14 & \PB\\\hline
\end{tabularx}

\h{Antes de presentar}
\begin{itemize}[leftmargin=*,itemsep=2pt,topsep=2pt]
\item Abran el \href{%s}{\color{rojo}\underline{sitio de la revista}} y, en la ventana de cookies, elijan «Reject all». Si no, tapa la pantalla al empezar.
\item Dejen abiertas, en otras pestañas, la \href{%s\#fig1}{\color{rojo}\underline{figura 1}}, la \href{%s\#fig5}{\color{rojo}\underline{figura 5}} y la \href{%s\#S0212610925100827\_tab5}{\color{rojo}\underline{tabla 5}}. Así no tienen que buscarlas en vivo.
\item Agranden la página con Ctrl y +, hasta 125 o 150 \%%. Con mucho zoom el menú de la izquierda puede cambiar de lugar: pruébenlo antes.
\item \textbf{Si falla internet,} proyecten las capturas de este PDF. Llévenlo descargado.
\item El programa no fija la duración. El guion dura \textbf{unos 10 u 11 minutos}. \textbf{Si les dan 5:} paradas 1, 2, 4, 8, 11 y 14.
\item Digan el guion con sus palabras. «Si pierdes el hilo» es lo mínimo que debe quedar dicho.
\end{itemize}
'''%(B,A,A,A)
o=pre+mac+p1
for i,(q,t,idea,img,url,clic,txt,nota) in enumerate(P,1):
    o+=r'''
\clearpage
\begin{tcolorbox}[colback=%s,colframe=%s,coltext=white,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=4pt,bottom=4pt,after skip=4pt]
{\large\textbf{Habla: %s}}\hfill Parada %d de %d · %s\end{tcolorbox}
\begin{center}\vspace{-4pt}%s\vspace{-6pt}\end{center}
\caja{black!6}{\textbf{En pantalla:} %s \href{%s}{\color{rojo}\underline{Enlace directo}}}
\caja{arena}{\textbf{Si pierdes el hilo:} %s}
\vspace{3pt}{\fontsize{14.5}{19.5}\selectfont
%s\par}
\apoyo{%s}
'''%(q[0],q[0],q[1],i,N,t,img,clic,url,idea,txt,nota)
o+=tail
open('guion-sitio.tex','w',encoding='utf8').write(o)
import re
def w(x):return len(re.sub(r'\\acc\{[^}]*\}|\\\w+|[{}]',' ',x).split())
print([(i+1,w(p[6]),round(w(p[6])/135*60),p[1]) for i,p in enumerate(P)])
