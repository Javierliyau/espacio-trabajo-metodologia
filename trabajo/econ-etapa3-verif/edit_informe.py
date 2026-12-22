p='informe_etapa3.tex'
s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s
s=s.replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
def bloque(ini,fin,nuevo):
    global s
    i=s.index(ini); j=s.index(fin)
    assert i<j
    s=s[:i]+nuevo+s[j:]

rep("""tres modelos candidatos con la de entrenamiento y elegimos uno con un
criterio fijado antes de comparar. Después""","""tres modelos candidatos con la de entrenamiento y elegimos uno con el
criterio del \\textit{script} de clase, al que sumamos que las variables
sean significativas. Después""")

rep("""que estas variables dicen sobre la matrícula ya está, en buena parte, en
los puntajes. No es un problema de
multicolinealidad fuerte, porque en la Etapa 2 todos los VIF quedaron bajo
2 (el mayor, 1,73). Lo que pasa es que, con los puntajes en el modelo,
estas variables casi no aportan información propia.""",
"""que estas variables dicen sobre la matrícula ya está, en buena parte, en
los puntajes: con ellos en el modelo, casi no aportan información propia.
La clase de métodos de \\textit{scoring} advierte que un signo contrario es
señal de multicolinealidad o de una tramificación inadecuada. La
tramificación no parece ser la causa, porque cada variable sola tiene el
signo correcto; es un traslape con los puntajes, que el VIF no marca como
grave (en la Etapa 2 todos quedaron bajo 2; el mayor, 1,73).""")

rep("""\\texttt{RINDE\\_M2}. Es una decisión de juicio experto, que el profesor
aceptó en la clase 5 como alternativa a elegir por IV, y la sección 4
muestra""","""\\texttt{RINDE\\_M2}. Es una decisión de juicio experto, que el profesor
mencionó en la clase 5 como otro camino para armar candidatos, y la
sección 4 muestra""")

rep("""Antes de comparar los modelos fijamos un criterio propio, como pidió el
profesor. Gana el modelo con mayor KS y Gini en entrenamiento; si el Gini
de dos modelos difiere en menos de 2 puntos (en escala de 0 a 100), los
tratamos como empatados y gana el que tiene menos variables, todas con el
signo esperado y significativas al 5\\,\\%. El AIC y el BIC sirven de
apoyo.""","""El profesor pidió elegir con un criterio propio y objetivo (clase 5).
Tomamos el del \\textit{script} de German Credit y le agregamos una
exigencia. Gana el modelo con mayor KS y Gini en entrenamiento; si el Gini
de dos modelos difiere en menos de 2 puntos (en escala de 0 a 100), los
tratamos como empatados y gana el que tiene menos variables, todas con el
signo esperado y, lo que agregamos, significativas al 5\\,\\%. El AIC y el
BIC sirven de apoyo.""")

rep("""\\textbf{35,6\\,\\%}: supera el 35\\,\\% de referencia, pero por poco,""",
    """\\textbf{35,6\\,\\%}: supera el 35\\,\\% de referencia de la clase 5, pero por poco,""")

# 5.2 curvas KS y ROC
bloque("\\subsubsection*{5.2 \\; Curva ROC}","\\subsubsection*{5.3 \\; Matriz de confusión}",
r"""\subsubsection*{5.2 \; Curvas KS y ROC}

Graficamos las curvas KS y ROC de los cuatro modelos, en entrenamiento y en
test, con \texttt{perf\_eva}, como en el \textit{script} de German Credit.
La curva KS muestra la distancia entre las distribuciones acumuladas de los
unos y los ceros; su punto más alto es el KS. La curva ROC muestra, para
cada punto de corte posible, la tasa de verdaderos positivos (sensibilidad)
contra la de falsos positivos (1~$-$~especificidad).

\begin{center}
\includegraphics[width=\textwidth]{ks_roc_train}\\[4pt]
\includegraphics[width=\textwidth]{ks_roc_test}
\captionof{figure}{Curvas KS y ROC de los cuatro modelos en entrenamiento
(arriba) y en test (abajo). Top6 es el modelo de referencia.}
\end{center}

Las curvas de los cuatro modelos quedan una encima de la otra, y las de test
repiten las de entrenamiento. La ROC de M3 queda claramente sobre la
diagonal, que es lo que daría un modelo al azar, y el área bajo ella es
\textbf{0,740} en test: si se toma al azar un estudiante que se matriculó en
sus primeras preferencias y uno que no, en 74\,\% de los casos el modelo le
asigna una probabilidad más alta al primero.

""")

# 5.3 corte y matrices
rep("""de $Y=1$ en entrenamiento, \\textbf{0,358}, como en la clase 5: un
estudiante""","""de $Y=1$ en entrenamiento, \\textbf{0,358}, como en el \\textit{script} de
German Credit: un
estudiante""")
rep("""mayor o igual que ese valor. No usamos 0,5 porque las clases no están
equilibradas: solo 35,8\\,\\% de los estudiantes tiene $Y=1$. Con el corte""",
"""mayor o igual que ese valor. No usamos 0,5 porque las clases no están
equilibradas: solo 35,8\\,\\% de los estudiantes tiene $Y=1$. La clase de
respuesta binaria propone esa fracción como alternativa al 0,5. Con el corte""")

bloque("\\begin{center}\n\\begin{tabular}{l rr r}\n\\toprule\n & \\multicolumn{2}{c}{\\textbf{Predicho}}",
       "\\medskip\\hrule\\medskip\n\n% =====================================================================\n\\subsection*{6 \\; Interpretación}",
r"""\begin{center}
\small
\begin{tabular}{l rr}
\toprule
\textbf{M3, train} & $\hat Y=0$ & $\hat Y=1$ \\
\midrule
$Y=0$ & 48.111 & 27.588 \\
$Y=1$ & 12.077 & 30.062 \\
\bottomrule
\end{tabular}
\qquad
\begin{tabular}{l rr}
\toprule
\textbf{M3, test} & $\hat Y=0$ & $\hat Y=1$ \\
\midrule
$Y=0$ & 20.761 & 12.020 \\
$Y=1$ & 5.128 & 12.967 \\
\bottomrule
\end{tabular}

\medskip

\begin{tabular}{l rrrr rrrr}
\toprule
 & \multicolumn{4}{c}{\textbf{Entrenamiento}} & \multicolumn{4}{c}{\textbf{Test}} \\
\cmidrule(lr){2-5}\cmidrule(lr){6-9}
\textbf{Indicador} & M1 & M2 & Top 6 & M3 & M1 & M2 & Top 6 & M3 \\
\midrule
Exactitud (\%)     & 66,3 & 66,3 & 66,3 & 66,3 & 66,3 & 66,3 & 66,3 & 66,3 \\
Sensibilidad (\%)  & 71,6 & 71,4 & 71,3 & 71,3 & 71,9 & 71,7 & 71,7 & 71,7 \\
Especificidad (\%) & 63,4 & 63,5 & 63,6 & 63,6 & 63,2 & 63,3 & 63,3 & 63,3 \\
Precisión (\%)     & 52,1 & 52,1 & 52,1 & 52,1 & 51,9 & 51,9 & 51,9 & 51,9 \\
F1                 & 0,603 & 0,603 & 0,603 & 0,603 & 0,602 & 0,602 & 0,602 & 0,602 \\
\bottomrule
\end{tabular}
\end{center}

Los indicadores casi no cambian entre modelos ni entre muestras, otra señal
de que no hay sobreajuste. En test, un modelo que dijera siempre $\hat Y=0$
acertaría en 64,4\,\% de los casos, así que en exactitud M3 (66,3\,\%) gana
por poco. Lo que aporta el modelo está en la sensibilidad: detecta a
\textbf{71,7\,\%} de los estudiantes que se matriculan en sus primeras
preferencias (12.967 de 18.095), algo que la regla de decir siempre 0 no
hace nunca. El costo está en la precisión: de los 24.987 que el modelo marca
como $\hat Y=1$, el 51,9\,\% lo es de verdad.

""")

# 6.1 EPP
bloque("\\subsubsection*{6.1 \\; Probabilidad por tramo}","\\subsubsection*{6.2 \\; Odds ratios y efectos marginales}",
r"""\subsubsection*{6.1 \; Efecto parcial promedio entre tramos}

El $\hat\beta$ de una variable en WOE está en las unidades del WOE y no en
las de la variable, así que no se puede leer directamente como el efecto de
tener más puntaje o mejores notas. Para llevarlo a probabilidades usamos el
\textbf{efecto parcial promedio (EPP)} para un cambio discreto, visto en la
clase de respuesta binaria. Con cada variable de M3, ponemos a todos los
estudiantes de entrenamiento en un mismo tramo, dejamos las demás variables
en sus valores observados y promediamos la probabilidad predicha; la
diferencia entre dos tramos es el EPP de pasar de uno al otro. El gráfico
muestra el promedio en cada tramo (la línea roja es la tasa de $Y=1$ en
entrenamiento, 35,8\,\%) y la tabla, el EPP del primer al último tramo.

\begin{center}
\includegraphics[width=0.8\textwidth]{prob_por_tramo_m3}
\captionof{figure}{Probabilidad media predicha por M3 según el tramo de
cada variable, con las demás variables en sus valores observados.}
\end{center}

\begin{center}
\begin{tabular}{l l r r r}
\toprule
\textbf{Variable} & \textbf{Del tramo \ldots al tramo \ldots} &
\textbf{Desde (\%)} & \textbf{Hasta (\%)} & \textbf{EPP (pp)} \\
\midrule
Competencia Lectora & menos de 440 a 700 o más      & 11,6 & 46,7 & $+$35,1 \\
Matemática 1        & menos de 460 a 920 o más      & 17,2 & 50,1 & $+$32,9 \\
Promedio de notas   & menos de 5,5 a 6,3 o más      & 25,1 & 40,7 & $+$15,6 \\
Técnico-profesional & no a sí                       & 36,8 & 31,5 & $-$5,3 \\
Edad (meses)        & menos de 228 a 228 o más      & 35,9 & 33,9 & $-$2,0 \\
\bottomrule
\end{tabular}
\end{center}

Los puntajes son los que más mueven la probabilidad, seguidos por el
promedio de notas. Los rangos son más estrechos que los de la tasa observada
en cada tramo (en Competencia Lectora, de 3,3\,\% a 59,1\,\%) porque aquí
las demás variables quedan fijas: parte de lo que separaba a los tramos
venía de las otras variables.

""")

rep("""($-$1,3 pp). Ningún intervalo de confianza incluye el 1.""",
"""($-$1,3 pp). El efecto de ser técnico profesional es parecido al de la
sección 6.1 (ahí $-$5,3 pp); no es idéntico porque aquí los puntajes y las
notas entran de forma lineal y no en tramos. Ningún intervalo de confianza
incluye el 1.""")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s)
