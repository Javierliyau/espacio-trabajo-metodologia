import io, re, subprocess, shutil

V = r"C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/entrega-v2-jorge"
W = r"C:/Espacio de trabajo Metodologia de estudio/trabajo/econ-v2"

E2 = [
("Ana", "Portada", """Hola, somos Ana, David, Javier y Benjamín, y esta es la segunda etapa de nuestro trabajo de Econometría 2.
Queremos saber de qué depende quedar matriculado en una de las tres primeras preferencias, en la admisión 2026.
En esta parte, David y yo mostramos cómo elegimos las variables."""),
("Ana", "Base y variable dependiente", """Primero corregimos la base: ahora incluye a todos los que rindieron la PAES, aunque no hayan postulado. Por eso subimos a 168.714 estudiantes.
La variable dependiente vale 1 si la persona se matriculó en su preferencia 1, 2 o 3, y 0 en cualquier otro caso: si quedó más abajo, si no se matriculó o si no postuló.
Los unos son 60.234, un 35,7 por ciento, y los ceros son el 64,3 restante."""),
("Ana", "Embudo de filtrado", """Este es el embudo de filtros. Nos quedamos con la promoción 2025 que rinde por primera vez, con Lectora, Matemática 1, una electiva y promedio de notas.
Así pasamos de 317.700 registros a 168.714 personas, y cada estudiante aparece una sola vez."""),
("Ana", "Análisis univariado", """Armamos 19 variables candidatas.
Si a una variable le falta más del 5 por ciento de los datos, no se usa. Por eso sale el ingreso per cápita, que tiene un 27,66 por ciento de faltantes.
También sacamos el número de matriculados, porque se conoce después del resultado.
No hay duplicados ni notas fuera de rango. Las edades altas son casos reales, así que no eliminamos a nadie."""),
("Ana", "WOE e Information Value", """Para medir cuánto predice cada variable usamos el WOE y el Information Value.
El WOE compara, en cada tramo, cuántos unos y cuántos ceros hay, y el Information Value lo resume en un solo número.
Las que tienen un valor menor que 0,02 se descartan: son las seis en gris.
Lectora y Matemática 1 tienen valores sospechosamente altos, pero se conocen antes de postular, así que se quedan.
Ahora sigue David."""),
("David", "Monotonía", """Gracias, Ana. Después revisamos la monotonía, o sea, que la proporción de unos suba o baje ordenadamente entre tramos.
En Matemática 1, por ejemplo, parte en 5,5 por ciento en el tramo más bajo y llega a 71,4 en el más alto. Con las notas va de 13 a 50,6.
Todas son monótonas, menos la edad, que primero sube y después baja."""),
("David", "Retramificación", """Por eso dejamos la edad con un solo corte, en 19 años. Bajo esa edad hay un 37,2 por ciento de unos, y sobre ella, un 20,6. Con ese corte, la variable casi no pierde poder.
En la dependencia usamos juicio experto, con tres grupos: público, subvencionado y particular pagado. La proporción va subiendo, de 28,6 a 53,1 por ciento."""),
("David", "Multicolinealidad", """Luego revisamos la multicolinealidad con el VIF, sobre las 12 variables que quedaban. Mientras alguna pasara de 2, sacábamos la más colineal en relación con lo que aportaba.
Salieron el puntaje NEM, el ranking y el porcentaje superior, que repiten la información de las notas.
En el tercer paso, la regla sacaba la dependencia, casi empatada con el ingreso del colegio. Por juicio experto dejamos la dependencia, que es un dato observado, y sacamos el ingreso, que sale de lo que declaran los inscritos."""),
("David", "Variables definitivas", """Así pasamos de 19 a 8 variables, con un VIF máximo de 1,73.
Esperamos signo positivo en los puntajes, las notas, el particular pagado, la beca BEA y rendir Matemática 2; y negativo en el técnico profesional y la edad.
Con estas ocho variables estimamos los modelos de la Etapa 3."""),
("David", "Gracias", """Con esto cerramos la Etapa 2. Ahora Javier y Benjamín siguen con el modelo."""),
]

E3 = [
("Javier", "Portada", """Hola, soy Javier, y con Benjamín vamos a presentar la Etapa 3. Estimamos un modelo logit, que entrega la probabilidad de quedar en una de las tres primeras preferencias."""),
("Javier", "Partición y WOE", """Primero separamos la base: 70 por ciento para entrenar el modelo y 30 para probarlo, con la semilla 2026.
Quedan 117.838 personas en entrenamiento y 50.876 en test, con casi la misma proporción de unos.
Usamos las 8 variables en WOE, con los tramos calculados solo en entrenamiento, para que test no influya. Por eso algunos cortes cambian un poco respecto de la Etapa 2.
Como usamos WOE, todos los coeficientes deberían salir positivos."""),
("Javier", "Tres modelos", """Comparamos tres modelos.
M1 tiene las 8 variables. M2 sale de un stepwise, por AIC, que saca solamente la beca BEA y deja siete. Y M3 lo armamos con juicio experto, con cinco: Lectora, Matemática 1, notas, técnico profesional y edad.
El de las seis con mayor Information Value es solo una referencia.
En naranjo están los problemas: signos al revés o variables no significativas. M3 es el único que no tiene ninguno."""),
("Javier", "Por qué salen tres variables", """¿Por qué dejamos fuera la dependencia, la beca BEA y Matemática 2?
Solas funcionan bien, pero al agregar los puntajes caen casi a cero o quedan negativas. O sea, lo que aportaban ya está en los puntajes.
La dependencia la defendimos en la Etapa 2, pero con los puntajes dentro del modelo ya no suma.
El stepwise mantiene Matemática 2 porque decide por AIC y no por el valor p. Una posible explicación de su signo es que quienes la rinden postulan a carreras más selectivas, pero es una hipótesis."""),
("Javier", "Selección del modelo", """El criterio fue mayor KS y Gini. Si el Gini difiere en menos de 2 puntos, gana el que tiene menos variables, con signos correctos y significativas.
En KS y en Gini los cuatro modelos empatan, y el pseudo R cuadrado de McFadden también es casi igual, cerca de 0,14.
Pero M3 tiene el menor BIC y es el único sin signos contrarios y con todas sus variables significativas. Por eso lo elegimos.
Ahora Benjamín muestra cómo funciona en test."""),
("Benjamín", "Validación en test", """Gracias, Javier. En test, el KS de M3 es 35,1 por ciento. La referencia es 35, así que la pasa, pero por poco.
El Gini cae solo 0,25 puntos respecto del entrenamiento, así que no hay sobreajuste.
Y por quintiles, lo predicho y lo observado difieren como máximo 3,6 puntos."""),
("Benjamín", "Curvas KS y ROC", """En las curvas, los modelos quedan uno encima del otro.
El KS es la mayor distancia entre las acumuladas de los unos y de los ceros. Y en la curva ROC, el área es 0,739, bastante mejor que elegir al azar. Eso equivale a un Gini de 0,477."""),
("Benjamín", "Matriz de confusión", """En la matriz de confusión, el corte es la proporción de unos en entrenamiento, 0,358, en vez de 0,5.
Acertamos el 66,1 por ciento de los casos y detectamos al 71,9 por ciento de quienes sí quedan, con una precisión de 51,7.
Predecir siempre un cero acertaría un 64,4, pero no encontraría a nadie.
Bajar el corte a 0,32 detectaría más, pero con menos precisión."""),
("Benjamín", "Efecto parcial promedio", """¿Cuánto pesa cada variable? Ponemos a todos en un mismo tramo y promediamos la probabilidad.
En Lectora, pasar del primer al último tramo la sube 38,2 puntos; en Matemática 1, 32,3; y en notas, 17,2.
El técnico profesional y la edad la bajan bastante menos. O sea, lo que más mueve la probabilidad son Lectora y Matemática 1."""),
("Benjamín", "Odds ratios y efectos marginales", """En unidades normales, con un modelo auxiliar, 100 puntos más en Lectora suben la probabilidad en 7,2 puntos, y en Matemática 1, en 3,6. Un punto más de promedio de notas la sube 10,9.
Venir de un técnico profesional la baja 5,7, y un año más de edad, 1,3.
En odds ratio, 100 puntos más en Lectora multiplican las chances por 1,45. En resumen, puntajes y notas las suben; técnico profesional y edad las bajan."""),
("Benjamín", "Conclusión y límites", """Para cerrar, elegimos M3, con un KS de 35,1 por ciento y un Gini de 0,477.
Sus límites: el KS pasa por poco, la precisión es moderada y entre los ceros hay personas que ni postularon. Además, son asociaciones, no causas.
Muchas gracias."""),
]

def tex(s):
    return s.replace("\\", "").replace("%", r"\%").replace("&", r"\&").replace("_", r"\_")

def palabras(t):
    n = 0
    for w in t.split():
        w = w.strip(".,:;¿?¡!")
        if not w: continue
        dig = re.sub(r"\D", "", w)
        if not dig: n += 1
        elif "," in w:
            a, b = w.split(",")[:2]
            n += 1 + max(1, len(a) - 1) + max(1, 2 * len(b.strip(".")) - 1)
        else:
            n += max(1, int(len(dig) * 1.3))
    return n

PPM = 145
def mmss(x): return "%d:%02d" % (int(x // 60), int(x % 60))

def hacer(nombre, etapa, datos, archivo, cierre):
    total = sum(palabras(t) for _, _, t in datos)
    por = {}
    for q, _, t in datos: por[q] = por.get(q, 0) + palabras(t)
    out = [r"""\documentclass[14pt]{extarticle}
\usepackage[spanish,es-noshorthands]{babel}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[a4paper,margin=2cm]{geometry}
\usepackage[dvipsnames]{xcolor}
\usepackage[most]{tcolorbox}
\usepackage{needspace}
\definecolor{azul}{HTML}{13213F}
\definecolor{naranjo}{HTML}{E07B28}
\renewcommand{\familydefault}{\sfdefault}
\setlength{\parindent}{0pt}
\setlength{\parskip}{9pt}
\linespread{1.25}
\begin{document}
\raggedright"""]
    out.append(r"{\LARGE\bfseries\color{azul} Guion Etapa %d}\par" % etapa)
    out.append(r"{\small\color{gray} PPT que se abre: \texttt{%s}. Todo el texto negro se lee tal cual. Duración aprox.: %s.}\par" % (tex(archivo), mmss(total / PPM * 60)))
    txt = []
    for i, (q, titulo, t) in enumerate(datos, 1):
        out.append(r"\needspace{7\baselineskip}\begin{tcolorbox}[colback=azul,colframe=azul,coltext=white,boxrule=0pt,arc=2mm,top=1mm,bottom=1mm]\textbf{LÁMINA %d \ --- \ %s}\hfill{\small %s}\end{tcolorbox}" % (i, q.upper(), titulo))
        out += [tex(p) + r"\par" for p in t.split("\n")]
        txt.append("[LÁMINA %d - %s]\n%s\n" % (i, q.upper(), t))
    out.append(r"{\color{naranjo}\bfseries [%s]}" % cierre)
    out.append(r"\end{document}")
    io.open(W + "/tex/%s.tex" % nombre, "w", encoding="utf-8").write("\n".join(out))
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", nombre + ".tex"], cwd=W + "/tex", capture_output=True)
    assert r.returncode == 0, r.stdout[-2000:]
    shutil.copy(W + "/tex/%s.pdf" % nombre, V + "/%s.pdf" % nombre)
    io.open(V + "/%s.txt" % nombre, "w", encoding="utf-8").write("\n".join(txt))
    print(nombre, "palabras", total, "tiempo", mmss(total / PPM * 60), {k: mmss(v / PPM * 60) for k, v in por.items()})
    return " ".join(t for _, _, t in datos)

hacer("guion_etapa2", 2, E2, "PPT etapa 2 Econometria.pdf", "Fin de la Etapa 2: cerrar este PPT y abrir el de la Etapa 3")
hacer("guion_etapa3", 3, E3, "presentacion_etapa3.pptx", "Fin del video")
