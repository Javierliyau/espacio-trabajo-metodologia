import re
from PIL import Image
g=open('base.tex',encoding='utf8').read()
pre=g[:g.index('% #1 color #2 nombre')].replace('Revista 7 · RHE-JILAEH · guion para dos','Revista 9 · Business History · guion con el sitio')
S='https://www.tandfonline.com'
B=S+'/journals/fbsh20';AB=B+'/about-this-journal';INS=S+r'/action/authorSubmission?show=instructions\&journalCode=fbsh20'
A=S+'/doi/full/10.1080/00076791.2022.2063275';N6=S+'/toc/fbsh20/current';E8=S+'/toc/fbsh20/66/8'
def im(f,w=17,c=(0,0,1518,674)):
    Image.open('sitio/%s.jpg'%f).crop(c).save('sitio/r-%s.png'%f)
    return r'\fcolorbox{black!35}{white}{\includegraphics[width=%scm]{sitio/r-%s.png}}'%(w,f)
def dos(a,b):return a+r'\\[4pt]'+b
P=[]
def w(x):return len(re.sub(r'\\acc\{[^}]*\}|\\\w+|[{}]',' ',x).split())
def par(q,idea,img,url,clic,txt,nota,extra=6):
    s=round((w(txt)/135*60+extra)/5)*5
    P.append((q,('%d min %d s'%divmod(s,60)).replace(' 0 s','') if s>=60 else '%d s'%s,idea,img,url,clic,txt,nota,s))
J=('rojo',r'\PA');D=('azul',r'\PB')

par(J,'historia de las empresas → 1958 → Routledge → quién hace cada parte.',im('01-inicio'),B,
r'la portada de la revista, ya abierta al empezar. Señala el nombre y el lema.',
r'''Buenos días. Nos tocó \emph{Business History}, que en español sería «historia de los negocios» o «historia empresarial». Este es su sitio web.

Es una revista en inglés que existe desde 1958. Hoy la publica Routledge, del grupo Taylor \& Francis. \acc{señalar el lema} Según su lema, estudia cómo han cambiado las empresas en la historia y cómo funcionan hoy.

Yo voy a mostrar la revista y después Danilo va a mostrar un artículo que habla de Chile.''',
r'el año 1958 no está en esta pantalla; sale de la lista de números y de la de exeditores.')

par(J,'empresas en el tiempo → historia y otras disciplinas → fuentes, debate o teoría.',im('02-aims'),AB+r'\#aims-and-scope',
r'en el menú azul, clic en \textbf{About this journal}. Se abre en «Aims and scope». Señala los tres aportes marcados.',
r'''Aquí está su orientación. La revista estudia cómo las empresas, las organizaciones y su entorno se desarrollan en el tiempo, y cómo ese pasado influye en las organizaciones de hoy.

Es historia, pero interdisciplinaria: conversa con la economía y con los estudios de gestión.

Para publicar hay que aportar algo en al menos una de tres formas. \acc{señalar cada recuadro} Una, con evidencia: fuentes nuevas, como archivos, imágenes u historia oral. Dos, con el debate entre historiadores. Y tres, con teoría.''',
r'la revista los llama aportes empírico, historiográfico y teórico. Es la parada más importante de tu parte: aquí está la «orientación disciplinaria» que pide el programa.')

par(J,'regiones poco investigadas → filtro del editor → dos evaluadores anónimos.',im('03-revision'),AB+r'\#aims-and-scope',
r'en la misma página, baja un poco hasta «Peer Review Policy». Señala los dos recuadros.',
r'''Más abajo aparecen dos puntos de su política editorial.

El primero es qué quiere recibir. \acc{señalar} La revista promueve investigaciones sobre regiones, períodos y temas poco estudiados. Por ahí entra América Latina.

El segundo es cómo elige. \acc{señalar Peer Review Policy} Primero el editor revisa si el texto corresponde. Si pasa ese filtro, lo evalúan al menos dos especialistas de forma anónima.''',
r'decir «por ahí entra América Latina» es una lectura nuestra: el sitio habla de regiones poco investigadas en general. Las instrucciones aclaran que la revisión puede ser de simple o doble anonimato.')

par(J,'acepta 25 de cada 100 → 16 días la primera respuesta → primer cuartil.',im('04-metricas'),AB+r'\#journal-metrics',
r'en «Jump to section», clic en \textbf{Journal metrics}. Señala solo lo marcado; no leas todos los números.',
r'''¿Qué tan exigente es y cuánto pesa? Estos son los datos de 2025.

Acepta uno de cada cuatro artículos que recibe. Da una primera respuesta en unos 16 días. Y si el artículo pasa a evaluación, la decisión llega en unos 82 días.

Su factor de impacto es 1,5. Eso quiere decir que sus artículos recientes reciben en promedio una cita y media al año. Parece poco, pero está en el primer cuartil, o sea, en el 25 \% más citado de su categoría.''',
r'números exactos: 25 \% de aceptación, 16 y 82 días, factor de impacto 1.5 (Q1), CiteScore 3.0 (Q1), 294 mil vistas y descargas al año.')

par(J,'Copenhague y Strathclyde → equipo internacional → casi todo en Europa y Norteamérica.',im('05-editores'),AB+r'\#editorial-board',
r'en «Jump to section», clic en \textbf{Editorial board}. Señala los dos nombres marcados.',
r'''La dirigen dos personas: Christina Lubinski, de la Escuela de Negocios de Copenhague, y Niall MacKenzie, de la Universidad de Strathclyde, en Escocia.

Vean que no trabajan solo en departamentos de historia, sino también en escuelas de negocios. Eso confirma la mezcla de disciplinas.

Los editores asociados están sobre todo en Europa. Y en el consejo asesor hay al menos una persona de una universidad latinoamericana: Andrea Lluch, de la Universidad de Los Andes, en Colombia.''',
r'Andrea Lluch también firma el artículo que eligieron. Si el profesor lo pregunta, díganlo sin problema (ver las preguntas del final). En la lista no vimos a nadie de una universidad chilena.')

par(J,'1958, Francis Hyde → varios cambios de dirección → hoy la comparten dos personas.',im('06-exeditores'),AB+r'\#editorial-board',
r'sigue bajando en la misma sección hasta la lista de \textbf{exeditores}.',
r'''Esta lista muestra su historia. \acc{señalar el primer nombre} Francis Hyde fue el primer editor, desde 1958 hasta 1975. Desde entonces la dirección ha ido cambiando, y hoy se comparte entre dos personas.

Son casi setenta años de publicación, así que no es una moda: es un campo con trayectoria.''',
r'la revista va en el volumen 68 (2026). En 2025 publicó ocho números.',4)

par(J,'está en las grandes bases → se lee por suscripción → abierto si alguien paga.',im('07-indices'),AB+r'\#abstracting-and-indexing',
r'en «Jump to section», clic en \textbf{Abstracting and indexing}. Señala las bases y la palabra \emph{hybrid}.',
r'''Aquí se ve dónde la podemos encontrar. Está en EconLit, que es la base de los economistas; en Scopus, y en el Social Sciences Citation Index.

Su acceso es híbrido. \acc{señalar} Normalmente se lee por suscripción, pero quien escribe puede pagar para que su artículo quede abierto a todos. El que eligió Danilo es abierto, así que cualquiera de ustedes lo puede leer gratis.''',
r'publicar sin acceso abierto no tiene cobro para quien escribe. El artículo elegido lleva licencia CC BY-NC-ND.')

par(J,'solo en inglés → cinco tipos de texto → entre 8.000 y 10.000 palabras.',dos(im('08a-tipos',17,(200,162,1318,390)),im('08b-palabras',17,(200,162,1318,390))),INS,
r'botón \textbf{Instructions for authors}. Señala el idioma y los tipos de texto; luego baja hasta \textbf{Word Limits}.',
r'''Estas son sus reglas para publicar. Solo recibe textos en inglés. Además de investigaciones, acepta perspectivas, comentarios, introducciones a números especiales y reseñas de libros.

Un artículo normal tiene entre ocho mil y diez mil palabras. \acc{bajar a Word Limits}

El idioma es una limitación: la revista invita a estudiar regiones poco investigadas, pero quien trabaja en América Latina tiene que escribir en inglés.''',
r'la última frase es una crítica nuestra, no del sitio. Sirve para mostrar opinión propia.')

par(J,'septiembre de 2026 → mujeres empresarias → le paso la palabra a Danilo.',im('09-numero'),N6,
r'en el menú azul, \textbf{Browse all articles \& issues} y luego \textbf{Current issue}. Señala el número y la sección especial.',
r'''Y este es el número más reciente, de septiembre de 2026.

Trae una sección especial que pregunta dónde quedaron todas las mujeres de negocios, sobre las empresarias del siglo veinte. \acc{señalar el título}

O sea, el género es un tema actual en la revista. Y justo de eso trata el artículo que elegimos, pero para Argentina y Chile. Danilo, te dejo.''',
r'el número es el 68(6). Si para el día de la presentación ya salió otro, digan «un número reciente» y usen la captura.')

par(D,'Lluch y Salvaj → Argentina y Chile → 1923 a 2010 → «a bordo, pero no en primera clase».',im('10-articulo'),A,
r'abre la pestaña del artículo. Señala el título y quiénes lo escribieron.',
r'''Gracias. El artículo se llama, en español, «Las mujeres pueden estar subiendo a bordo, pero no en primera clase». Es de Andrea Lluch y Erica Salvaj, y salió en 2024.

El título juega con la palabra \emph{board}, que en inglés es «a bordo» y también «directorio». El directorio es el grupo que toma las decisiones más importantes de una empresa.

La idea es esa: las mujeres empezaron a entrar a los directorios de Argentina y Chile, pero no a los lugares con más poder.''',
r'en línea desde abril de 2022; en el volumen 66, número 8, de 2024, páginas 2095 a 2122. Erica Salvaj trabaja en la Universidad del Desarrollo, en Chile.')

par(D,'qué explica que haya tan pocas → 100 empresas y 25 bancos por país → redes.',im('11-resumen'),A,
r'baja un poco hasta \textbf{Abstract}. Señala las frases marcadas.',
r'''La pregunta es qué factores explican cuántas mujeres llegan a los directorios.

Para responder, el estudio toma cerca de las cien empresas más grandes y los veinticinco bancos más grandes de cada país, en varios años distintos. Con los nombres de los directores arma una red: dos empresas quedan conectadas si comparten un director.

Así no solo cuenta mujeres. También ve si están en el centro de la red o en la orilla.''',
r'«cerca de» importa: en algunos años la muestra fue distinta. El nombre técnico es \emph{interlocking directorates}, directorios entrelazados. Para Chile son seis años: 1901, 1939, 1970, 1988, 1999 y 2010.')

par(D,'1901, ninguna → 1970, tres → 2010, veintiuna: 3,4 \\% → solo cuatro en más de un directorio.',dos(im('12a-boton',13,(0,190,1518,350)),im('12b-tabla4',17,(100,100,1430,600))),A+r'\#S0002',
r'a la izquierda, clic en \textbf{2. Methodology and data}, baja hasta \textbf{Table 4} y clic en \textbf{Display Table} para agrandarla. Se cierra con la X.',
r'''Estos son los datos de Chile. \acc{bajar con el dedo por la primera columna} En 1901 no había ninguna mujer. En 1939 eran tres, y en 1970 seguían siendo tres. En 2010 llegaron a veintiuna, pero eso es apenas el 3,4 \% del total.

\acc{señalar el recuadro de 2010, a la derecha} Y aquí se ve lo de la primera clase. En 2010 solo cuatro mujeres estaban en más de un directorio, contra 188 hombres. Esas personas son las que conectan a las empresas entre sí y concentran la influencia.''',
r'la serie completa: 0 \%; 0,51 \%; 0,67 \%; 1,12 \%; 2,80 \% y 3,39 \%. En Argentina, en 2010, eran 53 mujeres: 6,41 \%.',12)

par(D,'Punta Arenas → viuda en 1893 → dirigió el negocio → al comienzo se entraba por la familia.',im('13-sara'),A+r'\#S0002-S2001',
r'cierra la tabla con la X. Para llegar rápido: Ctrl+F y escribe \textbf{Sara Braun, who lived}.',
r'''Un ejemplo chileno es Sara Braun, de Punta Arenas. Cuando murió su marido, en 1893, tomó la dirección de los negocios junto con su hermano Mauricio.

Era dueña de una estancia y la principal accionista individual de la Sociedad Explotadora de Tierra del Fuego, la gran empresa ganadera de la zona. Es la única mujer de todo el estudio que aparece en las redes de los dos países.

Su caso muestra cómo se entraba al principio: por la familia, como viudas, hijas o hermanas.''',
r'las tres chilenas de 1939 (Sara Braun, Herminia Menéndez y María Montes) venían de empresas familiares de Magallanes. Si preguntan por los pueblos originarios: el artículo no trata el daño que causó la expansión ganadera; mira solo quién dirigía las empresas.')

par(D,'Chile, red cerrada (88 \\%) → clubes de hombres → las multinacionales abren otra puerta (57 \\%).',dos(im('14a-red',17,(180,110,1118,400)),im('14b-mnc',17,(180,170,1118,420))),A+r'\#S0002',
r'Ctrl+F y escribe \textbf{88\% of companies}; después, \textbf{57\% in Chile}.',
r'''¿Por qué en Chile hubo menos que en Argentina? Por cómo estaba armada la red. En Chile el 88 \% de las empresas estaba conectado en un mismo grupo. \acc{señalar} Eran directores que ya se conocían, y ese círculo de hombres tendía a repetirse. En Argentina la red estaba más dividida, y eso dejó más espacio para entrar.

En Chile la puerta la abrieron sobre todo las multinacionales. \acc{señalar} En 2010, el 57 \% de las directoras estaba en una empresa extranjera.''',
r'el 88 \% es de 1999 y 2010. El 57 \% venía de 14 \% en 1988 y 25 \% en 1999. El artículo habla de \emph{old boys’ networks}. Son factores asociados: no prueba una causa única.',12)

par(D,'menos de 7 \\% y 4 \\% → sin cuotas no subirá mucho → límite: llega hasta 2010.',dos(im('15a-limites',17,(180,130,1118,350)),im('15b-cuotas',17,(180,136,1118,350))),A+r'\#S0003',
r'a la izquierda, clic en \textbf{3. Conclusion}. Para la segunda frase: Ctrl+F y \textbf{without quotas}.',
r'''La conclusión es que se avanzó poco. Después de casi un siglo, las mujeres no pasaban del 7 \% de los directores en Argentina ni del 4 \% en Chile.

Y agrega algo para la discusión de hoy: \acc{señalar} sin cuotas, ese número probablemente no va a subir mucho en los años siguientes.

También tiene límites. Los datos llegan solo hasta 2010 y miran solo a las empresas más grandes.''',
r'7 \% es Argentina y 4 \% es Chile; no los inviertas. Los límites los decimos nosotros. No den una cifra actual de Chile si no la han buscado antes.',10)

par(('azul',r'\PB, y cierra \PA'),'el artículo cumple lo que pide la revista → el pasado ayuda a entender la empresa de hoy.',im('16-cierre',16),E8,
r'en la ruta de arriba del artículo, clic en \textbf{Volume 66, Issue 8}. Baja hasta el artículo marcado y muestra los de al lado.',
r'''\textbf{\color{azul}\PB:} El artículo salió en este número especial, sobre mujeres en las redes de empresas. Hay estudios parecidos de otros países, como Australia, India y Suiza, así que el caso de Chile se puede comparar.

\textbf{\color{rojo}\PA:} Y por eso lo elegimos. Cumple lo que vimos al principio: reúne datos nuevos, trata una región poco estudiada y cruza historia con gestión.

Si nos quedamos con una idea, es esta: \emph{Business History} usa el pasado para entender cómo funcionan las empresas hoy, y quién manda en ellas. Muchas gracias.''',
r'si cambian los turnos, dejen que \PA{} cierre: así la presentación termina donde empezó, en la revista.')

N=len(P);tJ=sum(p[8] for p in P[:9]);tD=sum(p[8] for p in P[9:]);T=tJ+tD
corta=[1,2,3,10,12,15,16];tc=sum(P[i-1][8] for i in corta)
m=lambda s:round(s/60)
mac=r'''\newcommand{\acc}[1]{{\color{gris}\itshape[#1]}}
\newcommand{\apoyo}[1]{\par\vfill{\normalsize\color{gris}\textbf{Para ti, no lo digas:} #1\par}}
\newcommand{\caja}[2]{\begin{tcolorbox}[colback=#1,colframe=#1,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=4pt,bottom=4pt,before skip=5pt,after skip=5pt,fontupper=\normalsize\raggedright]#2\end{tcolorbox}}
\newcommand{\lk}[2]{\href{#1}{\color{rojo}\underline{#2}}}
\setlength{\fboxsep}{0pt}\setlength{\fboxrule}{.5pt}
\setlength{\parskip}{6pt}
'''
p1=r'''\begin{document}
{\small\color{gris}Historia Económica Mundial · Prof. Robles · Presentación de revista (10 \%%)}\par
{\tit\fontsize{20}{25}\selectfont Guion para dos, con el sitio proyectado}\par
{\itshape\color{rojo}Revista 9: Business History}

\begin{tcolorbox}[colback=rojo,colframe=rojo,coltext=white,fontupper=\raggedright,sharp corners,left=8pt,right=8pt,top=5pt,bottom=5pt]
\textbf{\PA: la revista} (paradas 1 a 9, unos %d min)\\ Qué es, orientación disciplinaria, política editorial y características.\end{tcolorbox}
\begin{tcolorbox}[colback=azul,colframe=azul,coltext=white,fontupper=\raggedright,sharp corners,left=8pt,right=8pt,top=5pt,bottom=5pt]
\textbf{\PB: el artículo} (paradas 10 a 16, unos %d min)\\ Mujeres en los directorios de Argentina y Chile, 1923–2010. El cierre es de los dos.\end{tcolorbox}

\h{Cómo usar este guion}
Cada página es una parada en el sitio. La captura muestra lo que debería verse en la pantalla; \textbf{los recuadros rojos son nuestros} y marcan qué señalar o dónde hacer clic. Mientras uno habla, el otro puede manejar el computador.

\h{Qué pide el profesor y dónde está}
\renewcommand{\arraystretch}{1.2}
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}X l l@{}}\hline
\textbf{Punto del programa} & \textbf{Parada} & \textbf{Habla}\\\hline
Orientación disciplinaria & 2 & \PA\\
Política editorial & 3 y 8 & \PA\\
Características básicas & 1, 4 a 7 y 9 & \PA\\
Destacar brevemente un artículo de interés & 10 a 16 & \PB\\\hline
\end{tabularx}

\h{Antes de presentar}
\begin{itemize}[leftmargin=*,itemsep=2pt,topsep=2pt]
\item Abran antes el \lk{%s}{sitio de la revista}. Puede pedir una verificación («no soy un robot») o mostrar la ventana de cookies: resuélvanlo antes de empezar y rechacen las cookies no esenciales.
\item Dejen abiertas cuatro pestañas, en este orden: \lk{%s}{portada}, \lk{%s}{instrucciones}, \lk{%s}{número actual} y \lk{%s}{artículo}.
\item Agranden la página con Ctrl y +, hasta 125 \%%, y pruébenlo en la sala: con mucho zoom los menús cambian de lugar.
\item \textbf{Si falla internet,} proyecten las capturas de este PDF. Llévenlo descargado.
\item El programa no fija la duración. El guion dura \textbf{unos %d minutos}. \textbf{Si les dan 5:} paradas 1, 2, 3, 10, 12, 15 y 16, resumidas con «Si pierdes el hilo».
\item Digan el guion con sus palabras. «Si pierdes el hilo» es lo mínimo que debe quedar dicho.
\end{itemize}
'''%(m(tJ),m(tD),B,B,INS,N6,A,m(T))
o=pre+mac+p1
for i,(q,t,idea,img,url,clic,txt,nota,_) in enumerate(P,1):
    o+=r'''
\clearpage
\begin{tcolorbox}[colback=%s,colframe=%s,coltext=white,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=4pt,bottom=4pt,after skip=4pt]
{\large\textbf{Habla: %s}}\hfill Parada %d de %d · %s\end{tcolorbox}
\begin{center}\vspace{-4pt}%s\vspace{-6pt}\end{center}
\caja{black!6}{\textbf{En pantalla:} %s \lk{%s}{Enlace directo}}
\caja{arena}{\textbf{Si pierdes el hilo:} %s}
\vspace{3pt}{\fontsize{16}{21.5}\selectfont
%s\par}
\apoyo{%s}
'''%(q[0],q[0],q[1],i,N,t,img,clic,url,idea,txt,nota)
o+=r'''
\clearpage\fontsize{12}{15.5}\selectfont
\h{Preguntas que puede hacer el profesor}
\newcommand{\q}[2]{\textbf{#1}\par #2\par\vspace{2pt}}
\begin{tcolorbox}[colback=rojo,colframe=rojo,coltext=white,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=3pt,bottom=3pt]\textbf{Sobre la revista (responde \PA)}\end{tcolorbox}
\q{¿En qué se diferencia de una revista de historia económica?}{Mira primero a la empresa: quién la dirige, cómo se organiza y cómo cambia. La historia económica suele mirar el conjunto, como el crecimiento, el comercio o los salarios. Se cruzan mucho.}
\q{¿Es de historia o de administración?}{De las dos. Pide aportes con fuentes, con debate historiográfico o con teoría, y se define como interdisciplinaria.}
\q{¿Cómo asegura la calidad?}{El editor filtra primero y después evalúan al menos dos especialistas anónimos. Acepta cerca del 25 \%.}
\q{¿Qué significa el factor de impacto 1,5?}{Que lo publicado en los dos años anteriores recibe en promedio 1,5 citas en el año. Está en el primer cuartil. No mide si un artículo en particular es bueno.}
\q{¿Qué crítica le harían?}{Solo publica en inglés y su equipo se concentra en Europa. Eso puede dificultar que lleguen trabajos desde América Latina, aunque la revista diga que los busca.}

\vspace{2pt}
\begin{tcolorbox}[colback=azul,colframe=azul,coltext=white,sharp corners,boxsep=1pt,left=8pt,right=8pt,top=3pt,bottom=3pt]\textbf{Sobre el artículo (responde \PB)}\end{tcolorbox}
\q{¿Por qué eligieron este artículo?}{Trata de Chile, cubre casi un siglo, se lee gratis y su tema sigue en la revista: el número actual trae una sección sobre empresarias.}
\q{¿Una de las personas que lo escribió está en la revista?}{Sí. Andrea Lluch figura hoy en el consejo asesor. No sabemos si ya estaba cuando se evaluó el artículo. La revista declara que todo pasa por evaluación anónima.}
\q{¿Por qué Argentina tuvo más directoras que Chile?}{Su red de empresas estaba más dividida, con menos peso de los grupos cerrados. El artículo también menciona el acceso más temprano de las mujeres a la universidad.}
\q{¿Influyó la ley?}{Puede haber influido. En Chile la mujer casada obtuvo plena capacidad civil recién en 1989 y el divorcio llegó en 2004. En Argentina la plena capacidad es de 1968.}
\q{¿Demuestra que las redes causan la exclusión?}{No de forma definitiva. Es un estudio descriptivo de largo plazo: muestra que las dos cosas van juntas y propone una explicación.}

\clearpage
\h{Palabras que conviene manejar}
\renewcommand{\arraystretch}{1.25}
\begin{tabularx}{\textwidth}{@{}>{\bfseries\raggedright\arraybackslash}p{4.3cm}>{\raggedright\arraybackslash}X@{}}\hline
Directorio \textit{(board)} & Grupo que fija el rumbo de una empresa y nombra a su gerencia.\\
Directorios entrelazados & Dos empresas comparten a un mismo director. En inglés, \emph{interlocking directorates}.\\
Componente principal & El grupo más grande de empresas conectadas entre sí dentro de la red.\\
\emph{Old boys’ network} & Círculo de hombres que se conocen y se recomiendan para los cargos.\\
Multinacional (MNC) & Empresa que opera en varios países. Aquí, las extranjeras que funcionan en Chile o Argentina.\\
Cuota & Mínimo de mujeres exigido por ley o por norma en un directorio.\\
Historiografía & Lo que otros historiadores ya han escrito y discutido sobre un tema.\\
Revisión por pares & Otros especialistas evalúan el texto antes de publicarlo.\\
Cuartil (Q1) & Se ordenan las revistas por citas y se parten en cuatro grupos; Q1 es el más citado.\\
Acceso híbrido & Se lee por suscripción, pero algunos artículos quedan abiertos porque se pagó por eso.\\\hline
\end{tabularx}

\vspace{6pt}
\h{Cómo se pronuncia}
\emph{Business History}: «bísnes hístori» · \emph{Routledge}: «ráutlech» · \emph{Taylor \& Francis}: «téilor and fránsis» · Lluch: «lluk» o «lluch» (pregunten si pueden) · Niall MacKenzie: «náial makénsi» · Strathclyde: «stratkláid»

\vspace{6pt}
\h{Fuentes}
{\small
Lluch, A. y Salvaj, E. (2024). Women may be climbing on board, but not in first class: A long-term study of the factors affecting women’s board participation in Argentina and Chile (1923–2010). \emph{Business History}, 66(8), 2095–2122. \lk{https://doi.org/10.1080/00076791.2022.2063275}{doi.org/10.1080/00076791.2022.2063275}

Business History, Taylor \& Francis Online: \lk{@B}{portada}, \lk{@AB}{About this journal}, \lk{@I}{Instructions for authors}, \lk{@N}{número 68(6)} y \lk{@E}{número 66(8)}. Consultado el 14 de diciembre de 2026.

Las capturas son de ese sitio y de ese día; los recuadros rojos son nuestros. El artículo tiene licencia CC BY-NC-ND 4.0; aquí solo se muestran fragmentos con fines de estudio. Las métricas y el número actual pueden cambiar: revísenlos el día anterior.\par}
\end{document}
'''.replace('@AB',AB).replace('@B',B).replace('@I',INS).replace('@N',N6).replace('@E',E8)
o=re.sub(r'(\d) \\%',r'\1~\\%',o);open('guion-sitio.tex','w',encoding='utf8').write(o)
print(tJ,tD,T,'corta',tc);print([(i+1,w(p[6]),p[1]) for i,p in enumerate(P)])
