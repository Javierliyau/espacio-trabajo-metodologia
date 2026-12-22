import re, shutil, pathlib

T = pathlib.Path(r"C:\Proyecto Metodologia de estudio\datos\trabajos\econometria-ii")
W = pathlib.Path(r"C:\Espacio de trabajo Metodologia de estudio\trabajo\econ-v2")
N = T / "etapa-3" / "entrega-v2-jorge"
(N / "salidas").mkdir(parents=True, exist_ok=True)
for f in ["etapa2_analisis.R", "etapa3_modelo_logit.R", "econometria.Rproj"]:
    shutil.copy(W / f, N / f)
for f in (W / "salidas").glob("*.png"):
    shutil.copy(f, N / "salidas" / f.name)

s = (T / "etapa-3" / "entrega" / "informe_etapa3.tex").read_text(encoding="utf-8")


def tramo(ini, fin, nuevo):
    """Reemplaza desde el marcador ini (incluido) hasta fin (excluido)."""
    global s
    assert s.count(ini) == 1, ini
    a = s.index(ini)
    b = s.index(fin, a)
    s = s[:a] + nuevo + s[b:]


def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


# 1. Introducción
rep("""probabilidades. El modelo elegido es \\textbf{M3}, con 5 variables:""",
    """probabilidades. Seguimos en general el procedimiento del \\textit{script} de
German Credit visto en clase. El modelo elegido es \\textbf{M3}, con 5 variables:""")
rep("""técnico profesional y la edad. En test tiene un KS de 35,6\\,\\% y un Gini
de 0,479.""", """técnico profesional y la edad. En test tiene un KS de 35,1\\,\\% y un Gini
de 0,477.""")

# 2. Datos y partición
tramo("Partimos la base con \\texttt{split\\_df}", "\\begin{center}",
      """Partimos la base con \\texttt{split\\_df} de \\texttt{scorecard}: 70\\,\\% para
entrenamiento y 30\\,\\% para test, con semilla 2026 para que la partición se
pueda repetir. La partición se hace antes de calcular los tramos y el WOE,
para que la muestra de test no participe en la transformación de las
variables. La tasa de $Y=1$ queda casi igual en las dos muestras (35,8\\,\\% y
35,6\\,\\%), así que ambas representan bien a la base. La muestra de test queda
guardada para la validación de la sección 5.

""")

tramo("Cada variable entra al modelo con el WOE", "\\begin{center}",
      """Las 8 variables se seleccionaron en la Etapa 2 con la base completa. Para
modelar, en cambio, los tramos y el WOE se estiman \\textbf{solo con
entrenamiento} (\\texttt{woebin}, manteniendo el corte de edad en 228 meses) y
se aplican a las dos muestras con \\texttt{woebin\\_ply}. Por eso algunos
cortes cambian un poco respecto de la Etapa 2: en Competencia Lectora quedan
en 440, 520, 640 y 760 (antes 440, 540, 600 y 700) y en el promedio de notas
en 5,35, 5,55, 6,0 y 6,35 (antes 5,5, 5,8, 6,0 y 6,3); los demás son iguales.

En \\texttt{scorecard} el WOE de un tramo es
$\\ln(\\%\\,Y{=}1 / \\%\\,Y{=}0)$, de modo que es mayor en los tramos con más
matriculados en sus primeras preferencias. Por eso el signo esperado de cada
$\\hat\\beta$ es \\textbf{positivo en todas las variables}, incluso en las que
tienen signo esperado negativo en su escala original, como la edad o el
colegio técnico profesional: ese signo ya va dentro del WOE. Un $\\hat\\beta$
negativo en WOE es, entonces, un signo contrario al esperado. La tabla muestra
el IV de cada variable en entrenamiento y su signo esperado en la escala
original.

""")
for a, b in [("0,734 & Sospechoso", "0,743 & Sospechoso"), ("0,627 & Sospechoso", "0,636 & Sospechoso"),
             ("0,395 & Fuerte", "0,394 & Fuerte    "), ("0,106 & Medio", "0,109 & Medio"),
             ("0,024 & Débil", "0,023 & Débil")]:
    rep(a, b)

# 3. Modelos
tramo("\\subsubsection*{3.1 \\; M1, M2 y M3}", "\\medskip\\hrule",
      r"""\subsubsection*{3.1 \; Especificación}

Todos los candidatos son modelos logit: la probabilidad de que $Y=1$ es la
función logística de una combinación lineal de las variables en WOE. Para el
modelo elegido (M3):
\[
P(Y_i=1\mid x_i)=\Lambda(\eta_i)=\frac{1}{1+e^{-\eta_i}},
\]
\[
\eta_i=\beta_0+\beta_1 W^{\text{CLEC}}_i+\beta_2 W^{\text{M1}}_i
+\beta_3 W^{\text{NOTAS}}_i+\beta_4 W^{\text{TP}}_i+\beta_5 W^{\text{EDAD}}_i,
\]
donde $W^{X}_i$ es el WOE del tramo en que cae el estudiante $i$ en la
variable $X$. Con los coeficientes estimados en entrenamiento queda
\[
\hat\eta_i=-0{,}577+0{,}550\,W^{\text{CLEC}}_i+0{,}449\,W^{\text{M1}}_i
+0{,}416\,W^{\text{NOTAS}}_i+0{,}345\,W^{\text{TP}}_i+0{,}131\,W^{\text{EDAD}}_i .
\]

\subsubsection*{3.2 \; M1, M2 y M3}

Los estimamos con \texttt{glm} y familia binomial. \textbf{M1} incluye las 8
variables. \textbf{M2} parte de M1 y aplica \texttt{step()} por AIC en ambas
direcciones; saca solo \texttt{BEA} y deja 7 variables. \texttt{step()} decide
por AIC, no por significancia: quitar un coeficiente baja el AIC solo si el
estadístico de razón de verosimilitud es menor que 2, es decir, con un $p$
mayor que 0,157 aproximadamente. Por eso \texttt{RINDE\_M2} ($p=0{,}091$) y
\texttt{DEPENDENCIA\_3} ($p=0{,}097$) se quedan en M2 aunque no son
significativas al 5\,\%. \textbf{M3} lo armamos por juicio experto: conserva
las 5 variables que siguen con el signo esperado y son significativas cuando
los puntajes están en el modelo, y deja fuera las otras tres (sección 3.3).
Como referencia estimamos el modelo parsimonioso de las 6 variables de mayor
IV (columna ``Top 6''), que mantiene \texttt{DEPENDENCIA\_3} con signo
contrario y no significativa.

\begin{center}
\small
\begin{tabular}{l rr rr rr rr}
\toprule
 & \multicolumn{2}{c}{\textbf{M1}} & \multicolumn{2}{c}{\textbf{M2 (step)}}
 & \multicolumn{2}{c}{\textbf{Top 6 (ref.)}} & \multicolumn{2}{c}{\textbf{M3}} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}
\textbf{Variable (WOE)} & $\hat\beta$ & $p$ & $\hat\beta$ & $p$ & $\hat\beta$ & $p$ & $\hat\beta$ & $p$ \\
\midrule
Intercepto & $-$0,578 & $<$0,001 & $-$0,578 & $<$0,001 & $-$0,577 & $<$0,001 & $-$0,577 & $<$0,001 \\
\texttt{CLEC\_REG\_ACTUAL} & 0,551 & $<$0,001 & 0,551 & $<$0,001 & 0,552 & $<$0,001 & 0,550 & $<$0,001 \\
\texttt{MATE1\_REG\_ACTUAL} & 0,458 & $<$0,001 & 0,458 & $<$0,001 & 0,453 & $<$0,001 & 0,449 & $<$0,001 \\
\texttt{PROMEDIO\_NOTAS} & 0,417 & $<$0,001 & 0,417 & $<$0,001 & 0,415 & $<$0,001 & 0,416 & $<$0,001 \\
\texttt{TP\_DUMMY} & 0,349 & $<$0,001 & 0,349 & $<$0,001 & 0,353 & $<$0,001 & 0,345 & $<$0,001 \\
\texttt{DEPENDENCIA\_3} & \cellcolor{gray!15}$-$0,037 & \cellcolor{gray!15}0,102 & \cellcolor{gray!15}$-$0,037 & \cellcolor{gray!15}0,097 & \cellcolor{gray!15}$-$0,036 & \cellcolor{gray!15}0,105 & --- & --- \\
\texttt{EDAD\_MESES} & 0,131 & $<$0,001 & 0,131 & $<$0,001 & 0,131 & $<$0,001 & 0,131 & $<$0,001 \\
\texttt{BEA} & 0,000 & \cellcolor{gray!15}0,995 & --- & --- & --- & --- & --- & --- \\
\texttt{RINDE\_M2} & \cellcolor{gray!15}$-$0,077 & \cellcolor{gray!15}0,091 & \cellcolor{gray!15}$-$0,077 & \cellcolor{gray!15}0,091 & --- & --- & --- & --- \\
\midrule
N.° de variables & \multicolumn{2}{c}{8} & \multicolumn{2}{c}{7} & \multicolumn{2}{c}{6} & \multicolumn{2}{c}{5} \\
\bottomrule
\end{tabular}
\end{center}
{\small Celdas en gris: signo contrario al esperado o $p>0{,}05$. ``---'': la variable no entra.}

\subsubsection*{3.3 \; Por qué salen tres variables}

Cuando entran solas al logit, las tres variables tienen un $\hat\beta$ igual
a 1, que es lo que corresponde a una variable en WOE. Al agregar los puntajes
de Competencia Lectora y Matemática 1, el $\hat\beta$ cae; con las 5 variables
de M3 en el modelo, \texttt{DEPENDENCIA\_3} y \texttt{RINDE\_M2} terminan con
signo contrario, y \texttt{BEA} queda casi en cero. Lo que estas variables
dicen sobre la matrícula ya está, en buena parte, en los puntajes. Un signo
contrario puede venir de multicolinealidad o de una tramificación inadecuada;
la tramificación no parece ser la causa, porque cada variable sola tiene el
signo correcto. Es un traslape con los puntajes que el VIF no marca como grave
(en M1 el mayor es 1,72).

\begin{center}
\begin{tabular}{l rrrr}
\toprule
\textbf{Variable (WOE)} & \textbf{Sola} & \textbf{+ CLEC} & \textbf{+ CLEC + M1} & \textbf{+ las 5 de M3} \\
\midrule
\texttt{DEPENDENCIA\_3} & 1,000 & 0,253 & 0,003 & $-$0,036 \\
\texttt{BEA} & 1,000 & 0,361 & 0,267 & 0,010 \\
\texttt{RINDE\_M2} & 1,000 & 0,539 & $-$0,067 & $-$0,075 \\
\bottomrule
\end{tabular}
\end{center}

En \texttt{RINDE\_M2} el cambio de signo admite además una lectura económica,
que planteamos como hipótesis y no probamos aquí: quienes rinden M2 suelen
postular a carreras más selectivas, así que, con el mismo puntaje en M1, les
cuesta más quedar matriculados en una de sus tres primeras preferencias.

\texttt{DEPENDENCIA\_3} se había mantenido en la Etapa 2 por juicio experto,
como excepción a la regla del VIF. Esa decisión se tomó antes de estimar el
modelo; ya con los puntajes dentro, la variable queda con signo contrario y no
significativa, así que en M3 la sacamos.

Por eso M3 deja fuera \texttt{DEPENDENCIA\_3}, \texttt{BEA} y
\texttt{RINDE\_M2}. Es una decisión de juicio experto, y la sección 4 muestra
que sacarlas no le cuesta poder predictivo al modelo.

""")

# 4. Selección
tramo("El profesor pidió elegir", "\\medskip\\hrule",
      r"""Elegimos con un criterio objetivo: gana el modelo con mayor KS y Gini en
entrenamiento; si el Gini de dos modelos difiere en menos de 2 puntos (en
escala de 0 a 100), los tratamos como empatados y gana el que tiene menos
variables, todas con el signo esperado y significativas al 5\,\%. El AIC, el
BIC y el pseudo $R^2$ de McFadden
($1-\ln L_{\text{modelo}}/\ln L_{\text{sin variables}}$) sirven de apoyo. El
KS, el AUC y el Gini los calculamos con \texttt{perf\_eva} de
\texttt{scorecard}.

\begin{center}
\small
\setlength{\tabcolsep}{4pt}
\begin{tabular}{l c rrr rrr cc}
\toprule
\textbf{Modelo} & \textbf{Var.} & \textbf{AIC} & \textbf{BIC} & \textbf{McFadden} & \textbf{KS} & \textbf{AUC} & \textbf{Gini}
 & \textbf{Signo $-$} & \textbf{$p>0{,}05$} \\
\midrule
M1 & 8 & 132.193 & 132.280 & 0,1399 & 0,3530 & 0,740 & 0,4796 & 2 & 3 \\
M2 (step) & 7 & \textbf{132.191} & 132.268 & 0,1399 & 0,3530 & 0,740 & 0,4795 & 2 & 2 \\
Top 6 (ref.) & 6 & 132.191 & 132.259 & 0,1398 & 0,3526 & 0,740 & 0,4794 & 1 & 1 \\
\rowcolor{yellow!30}M3 & 5 & 132.192 & \textbf{132.250} & 0,1398 & 0,3525 & 0,740 & 0,4795 & 0 & 0 \\
\bottomrule
\end{tabular}
\end{center}
{\small Métricas en la muestra de entrenamiento. ``Signo $-$'': variables con signo contrario al esperado. En amarillo, el modelo elegido.}

Los cuatro modelos discriminan prácticamente igual: el Gini va de 0,4794 a
0,4796, una diferencia de 0,02 puntos, y el KS de 0,3525 a 0,3530. El pseudo
$R^2$ de McFadden es cerca de 0,140 en los cuatro: cada uno mejora la
log-verosimilitud en torno a 14\,\% frente a un modelo sin variables. No se
compara con el KS ni con el Gini, que miden qué tan bien el modelo ordena a
los estudiantes, pero apunta a lo mismo: ninguno ajusta mejor que otro en
forma relevante. Con el empate decide la segunda parte del criterio. M2 tiene
el menor AIC, pero solo por 1,5 puntos frente a M3, y mantiene
\texttt{RINDE\_M2} y \texttt{DEPENDENCIA\_3} con signo contrario y sin
significancia. El Top 6 conserva \texttt{DEPENDENCIA\_3} con signo contrario.
M3 es el único sin signos contrarios ni variables no significativas, usa menos
variables y tiene el menor BIC. \textbf{Elegimos M3.}

""")

# 5.1
for a, b in [("M1 & 0,3569 & 0,3559 & 0,4797 & 0,4791 & 0,07", "M1 & 0,3530 & 0,3506 & 0,4796 & 0,4770 & 0,25"),
             ("M2 (step) & 0,3567 & 0,3559 & 0,4796 & 0,4790 & 0,06", "M2 (step) & 0,3530 & 0,3506 & 0,4795 & 0,4770 & 0,25"),
             ("Top 6 (ref.) & 0,3569 & 0,3565 & 0,4798 & 0,4794 & 0,04", "Top 6 (ref.) & 0,3526 & 0,3505 & 0,4794 & 0,4770 & 0,24"),
             ("M3 & 0,3567 & 0,3562 & 0,4798 & 0,4793 & 0,05", "M3 & 0,3525 & 0,3506 & 0,4795 & 0,4770 & 0,25")]:
    rep(a, b)
tramo("Ningún modelo muestra sobreajuste.", "\\subsubsection*{5.2",
      r"""Ningún modelo muestra sobreajuste. Entre entrenamiento y test el Gini cae
entre 0,24 y 0,25 puntos, muy lejos de los 10 puntos que se toman como señal
de sobreajuste. Era esperable: M3 estima 6 coeficientes con más de 117 mil
observaciones. El KS de M3 en test es \textbf{35,1\,\%}: supera apenas el
35\,\% de referencia, así que el modelo cumple sin holgura.

""")

# 5.2
rep("""Graficamos las curvas KS y ROC de los cuatro modelos, en entrenamiento y en
test, con \\texttt{perf\\_eva}, como en el \\textit{script} de German Credit.""",
    """Graficamos las curvas KS y ROC de los cuatro modelos, en entrenamiento y en
test, con \\texttt{perf\\_eva}.""")
rep("""\\textbf{0,740} en test: si se toma al azar""", """\\textbf{0,739} en test: si se toma al azar""")
rep("""sus primeras preferencias y uno que no, en 74\\,\\% de los casos el modelo le""",
    """sus primeras preferencias y uno que no, en cerca de 74\\,\\% de los casos el modelo le""")

# 5.3
tramo("Para pasar de probabilidades a clases", "\\begin{center}",
      r"""Para pasar de probabilidades a clases usamos como punto de corte la tasa de
$Y=1$ en entrenamiento, \textbf{0,358}: un estudiante se clasifica como
$\hat Y=1$ si su probabilidad predicha es mayor o igual que ese valor. No
usamos 0,5 porque las clases no están equilibradas: solo 35,8\,\% de los
estudiantes tiene $Y=1$. Con el corte en la tasa de la muestra, el modelo
marca como $\hat Y=1$ a quien tiene una probabilidad mayor que la de un
estudiante promedio.

""")
for a, b in [("48.111 & 27.588", "47.762 & 27.937"), ("12.077 & 30.062", "11.838 & 30.301"),
             ("20.761 & 12.020", "20.630 & 12.151"), ("5.128 & 12.967", "5.078 & 13.017")]:
    rep(a, b)
tramo("Exactitud (\\%)     & 66,3", "\\bottomrule",
      r"""Exactitud (\%)     & 66,3 & 66,3 & 66,3 & 66,2 & 66,2 & 66,2 & 66,2 & 66,1 \\
Sensibilidad (\%)  & 71,6 & 71,6 & 71,9 & 71,9 & 71,7 & 71,7 & 71,9 & 71,9 \\
Especificidad (\%) & 63,3 & 63,3 & 63,1 & 63,1 & 63,2 & 63,2 & 63,0 & 62,9 \\
Precisión (\%)     & 52,1 & 52,1 & 52,0 & 52,0 & 51,8 & 51,8 & 51,7 & 51,7 \\
F1                 & 0,603 & 0,603 & 0,604 & 0,604 & 0,602 & 0,602 & 0,602 & 0,602 \\
""")
tramo("Los indicadores casi no cambian", "\\medskip\\hrule",
      r"""Los indicadores casi no cambian entre modelos ni entre muestras. En test, un
modelo que dijera siempre $\hat Y=0$ acertaría en 64,4\,\% de los casos, así
que en exactitud M3 (66,1\,\%) gana por poco. Lo que aporta el modelo está en
la sensibilidad: detecta a \textbf{71,9\,\%} de los estudiantes que se
matriculan en sus primeras preferencias (13.017 de 18.095), algo que la regla
de decir siempre 0 no hace nunca. El costo está en la precisión: de los 25.168
que el modelo marca como $\hat Y=1$, el 51,7\,\% lo es de verdad.

El corte que maximiza el KS es algo menor: 0,31 en entrenamiento y 0,32 en
test. Mantenemos 0,358 porque es el criterio fijado de antemano y no se ajusta
mirando test. Con 0,32 la sensibilidad de M3 en test subiría de 71,9\,\% a
78,2\,\%, a cambio de bajar la precisión de 51,7\,\% a 50,0\,\%, la
especificidad de 62,9\,\% a 56,8\,\% y la exactitud de 66,1\,\% a 64,4\,\%.
Convendría ese corte si dejar fuera a un verdadero $Y=1$ costara más que
marcar uno falso.

\subsubsection*{5.4 \; Calibración}

Ordenamos a los estudiantes de test según la probabilidad que les asigna M3,
los dividimos en cinco grupos iguales y comparamos la probabilidad media
predicha con la proporción que de verdad tiene $Y=1$.

\begin{center}
\begin{tabular}{c r r r}
\toprule
\textbf{Quintil} & \textbf{Observaciones} & \textbf{Prob. media predicha (\%)} & \textbf{Tasa observada (\%)} \\
\midrule
1 & 10.176 &  9,1 &  6,9 \\
2 & 10.175 & 22,7 & 24,4 \\
3 & 10.175 & 35,5 & 38,1 \\
4 & 10.175 & 47,8 & 48,3 \\
5 & 10.175 & 63,8 & 60,2 \\
\bottomrule
\end{tabular}
\end{center}

La tasa observada sube en el mismo orden que la predicha y las diferencias no
pasan de 3,6 puntos. El modelo sobreestima un poco en los extremos (quintiles
1 y 5) y subestima un poco en el medio (quintiles 2 y 3).

""")

# 6.1
tramo("El $\\hat\\beta$ de una variable en WOE", "\\begin{center}",
      r"""El $\hat\beta$ de una variable en WOE está en las unidades del WOE y no en las
de la variable, así que no se puede leer directamente como el efecto de tener
más puntaje o mejores notas. Para llevarlo a probabilidades usamos el
\textbf{efecto parcial promedio (EPP)} para un cambio discreto. Con cada
variable de M3, ponemos a todos los estudiantes de entrenamiento en un mismo
tramo, dejamos las demás variables en sus valores observados y promediamos la
probabilidad predicha; la diferencia entre dos tramos es el EPP de pasar de
uno al otro. El gráfico muestra el promedio en cada tramo (la línea roja es la
tasa de $Y=1$ en entrenamiento, 35,8\,\%) y la tabla, el EPP del primer al
último tramo.

""")
rep("\\includegraphics[width=0.72\\textwidth]{prob_por_tramo_m3}",
    "\\includegraphics[width=0.95\\textwidth]{prob_por_tramo_m3}")
tramo("Competencia Lectora & menos de 440", "\\bottomrule",
      r"""\texttt{CLEC\_REG\_ACTUAL}  & menos de 440 a 760 o más   & 11,1 & 49,2 & $+$38,2 \\
\texttt{MATE1\_REG\_ACTUAL} & menos de 460 a 920 o más   & 17,4 & 49,8 & $+$32,3 \\
\texttt{PROMEDIO\_NOTAS}    & menos de 5,35 a 6,35 o más & 23,7 & 40,9 & $+$17,2 \\
\texttt{TP\_DUMMY}          & no a sí                    & 36,8 & 31,5 & $-$5,3 \\
\texttt{EDAD\_MESES}        & menos de 228 a 228 o más   & 35,9 & 33,8 & $-$2,1 \\
""")
rep("en cada tramo (en Competencia Lectora, de 3,3\\,\\% a 59,1\\,\\%) porque aquí",
    "en cada tramo (en Competencia Lectora, de 3,2\\,\\% a 63,5\\,\\%) porque aquí")

# 6.2
tramo("Para leer los efectos en las unidades", "\\begin{center}",
      r"""Para leer los efectos en las unidades de cada variable estimamos un
\textbf{modelo auxiliar} con las mismas 5 variables sin tramificar: los
puntajes en cientos de puntos, el promedio de notas en puntos, la edad en años
y el colegio técnico profesional como dummy. Sirve solo para interpretar; el
modelo elegido sigue siendo M3 en WOE. El odds ratio es $e^{\hat\beta}$, con su
intervalo de confianza al 95\,\%, y el efecto marginal promedio lo calculamos
con \texttt{avg\_slopes()} de \texttt{marginaleffects}. Para
\texttt{TP\_DUMMY}, que es 0/1, es la diferencia entre la probabilidad con TP
$=1$ y con TP $=0$.

""")
for a, b in [("CLEC (100 puntos) &", "\\texttt{CLEC\\_REG\\_ACTUAL} (100 puntos) &"),
             ("Matemática 1 (100 puntos) &", "\\texttt{MATE1\\_REG\\_ACTUAL} (100 puntos) &"),
             ("Promedio de notas (1 punto) &", "\\texttt{PROMEDIO\\_NOTAS} (1 punto) &"),
             ("Técnico-profesional (sí vs. no) &", "\\texttt{TP\\_DUMMY} (sí vs. no) &"),
             ("Edad (1 año) &", "\\texttt{EDAD\\_MESES} (1 año) &")]:
    rep(a, b)
rep("{5.6cm} r r c r}", "{6.2cm} r r c r}")
tramo("incluye el 1. Son asociaciones", "\\medskip\\hrule",
      r"""incluye el 1.

En test, este modelo auxiliar tiene un KS de 35,8\,\%, un AUC de 0,742 y un
Gini de 0,485, contra 35,1\,\%, 0,739 y 0,477 de M3 en WOE. Las variables sin
tramificar discriminan algo mejor (0,8 puntos de Gini), porque el WOE trata
igual a todos los puntajes de un mismo tramo. La diferencia es pequeña, y
mantenemos M3 en WOE porque continúa la tramificación de la Etapa 2.

""")

# 7
tramo("usa menos variables y tiene el menor BIC. En test alcanza", "\\end{document}",
      r"""usa menos variables y tiene el menor BIC. En test alcanza un KS de 35,1\,\%,
un Gini de 0,477 y un AUC de 0,739, sin señales de sobreajuste, y con el corte
en la tasa de entrenamiento detecta a 71,9\,\% de quienes se matriculan en sus
primeras preferencias. Lo que más pesa son los puntajes PAES, sobre todo
Competencia Lectora, y el promedio de notas.

El modelo tiene límites. El KS supera la referencia de 35\,\% por muy poco, y
con una precisión de 51,7\,\% casi la mitad de los que marca como $\hat Y=1$
no lo son. La variable de respuesta mezcla situaciones distintas: vale 0 tanto
para quien postuló y no quedó matriculado en sus tres primeras preferencias
como para quien ni siquiera postuló, así que parte de lo que el modelo
distingue es si el estudiante postula o no. Por último, los coeficientes son
asociaciones y no efectos causales: el modelo sirve para estimar la
probabilidad, no para decir qué la causa.

""")

(N / "informe_etapa3.tex").write_text(s, encoding="utf-8", newline="\n")
print("ok", len(s.splitlines()))
