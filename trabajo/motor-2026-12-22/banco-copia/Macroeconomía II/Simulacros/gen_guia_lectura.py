# Genera la guía de lectura (sin respuestas) y la pauta del Control 1 de Macro II.
# Fuente: Jones & Vollrath, Introduction to Economic Growth, 3.ª ed. (págs. del libro = PDF − 18).
import html, pathlib

AQUI = pathlib.Path(__file__).parent

CSS = """
@page { size: A4; margin: 15mm 14mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.3pt; line-height: 1.4; color: #1a1a1a; }
h1 { font-size: 17pt; margin: 0 0 2mm; }
h2 { font-size: 12.5pt; margin: 6mm 0 2mm; padding: 1.5mm 3mm; background: #1f3a5f; color: #fff; border-radius: 2px; page-break-after: avoid; }
h3 { font-size: 10.8pt; margin: 4mm 0 1mm; color: #1f3a5f; page-break-after: avoid; }
.sub { color: #555; font-size: 9.3pt; margin-bottom: 3mm; }
.box { border: 1px solid #c8d0da; border-radius: 3px; padding: 2.2mm 3.2mm; margin: 2mm 0; page-break-inside: avoid; }
.con { border-left: 3px solid #8aa4c8; background: #f3f6fa; padding: 1.5mm 3mm; margin: 1.5mm 0; font-size: 9.3pt; page-break-inside: avoid; }
.cita { font-size: 8.4pt; color: #6b6b6b; font-style: italic; }
.st { color: #b5651d; font-weight: 700; }
ol, ul { margin: 1mm 0 1mm 5mm; padding-left: 3mm; }
li { margin: 0.8mm 0; }
.chk li { list-style: "☐  "; }
.pb { page-break-before: always; }
table { border-collapse: collapse; width: 100%; font-size: 9.2pt; }
td, th { border: 1px solid #c8d0da; padding: 1.1mm 1.8mm; text-align: left; vertical-align: top; }
th { background: #e7edf5; }
.instr { border-left: 3px solid #1f3a5f; padding-left: 3mm; font-style: italic; margin: 2mm 0; }
"""

# Bloques de comentes: (título, lectura, conexión con clase/slides, [(estrellas, afirmación, V/F, justificación, cita)])
BLOQUES = [
 ("A · Hechos del crecimiento (cap. 1)",
  "JV cap. 1, pp. 1-19 (§1.1 datos, §1.2 otros hechos estilizados, §1.3 hoja de ruta).",
  "Slides clase 1, pp. 20-31 (los 6 hechos estilizados de Droller) y pp. 16-19 (las preguntas grandes); clase del 23-09, min 00:00-00:22. "
  "Ojo: Droller cuenta 6 hechos y JV cuenta 7 (JV agrega los hechos de Kaldor como #5). Ojo también con la medición: JV usa PPP y PIB por trabajador (Tabla 1.1), igual que las tablas de las slides de la clase 1.",
  [
   (2,"Los países más pobres tienen un ingreso per cápita cercano a la mitad del de los más ricos.","F","Hecho 1: los más pobres tienen menos del 5 % del ingreso per cápita de los más ricos.","JV p. 5; slides clase 1, hecho 1"),
   (1,"Si Japón supera a EE.UU. en PIB per cápita medido a tipo de cambio de mercado, entonces es realmente más rico.","F","El tipo de cambio de mercado es volátil; para comparar niveles se usa PPP.","JV pp. 5-6"),
   (2,"El PIB per cápita y el PIB por trabajador ordenan siempre igual a los países.","F","Difieren por la tasa de participación laboral (Japón vs. Francia, Tabla 1.1). Por trabajador mide productividad; per cápita, más bien bienestar.","JV pp. 4, 6-7"),
   (2,"Un país que crece 1,6 % anual duplica su ingreso en unos 16 años.","F","Regla del 70: 70/1,6 ≈ 43 años. Confunde la tasa con el tiempo de duplicación.","JV p. 10; slides clase 1, pp. 32-42"),
   (3,"Si las tasas de crecimiento de dos países difieren poco, sus niveles de ingreso también terminarán difiriendo poco.","F","Diferencias pequeñas de tasa, acumuladas, generan diferencias enormes de nivel. Confunde tasa con nivel.","JV p. 11; slides clase 1 (efecto nivel vs. crecimiento)"),
   (3,"La tasa de crecimiento mundial ha sido aproximadamente constante en los últimos 500 años.","F","«Palo de hockey»: crecimiento casi nulo por siglos y aceleración en el siglo XX. El 2 % sostenido es un invento moderno.","JV pp. 11-12 (Fig. 1.3); slides clase 1, hecho 3"),
   (2,"La tasa de crecimiento de un país es una característica fija de ese país.","F","Hecho 3: las tasas cambian en el tiempo, también dentro de un mismo país (India, Mauricio, China tras 1979).","JV pp. 12-13"),
   (3,"La posición relativa de un país en la distribución mundial del ingreso es inmutable.","F","Hecho 4: hay milagros (Singapur, Hong Kong) y desastres (Argentina, Venezuela).","JV p. 13; slides clase 1, hecho 4"),
   (3,"Según los hechos de Kaldor, la participación del capital en el ingreso de EE.UU. ha tenido tendencia creciente.","F","Hecho 5: r y las participaciones de capital y trabajo no muestran tendencia (la del trabajo, ≈ 0,7).","JV p. 14"),
   (2,"Si r y las participaciones factoriales son constantes, la razón K/Y es aproximadamente constante.","V","Es lo que implican juntos los hechos de Kaldor; Solow los reproduce en la senda balanceada.","JV p. 14; JV pp. 34, 38"),
   (1,"Que el producto per cápita de EE.UU. crezca a tasa relativamente constante significa que no hay recesiones.","F","La tendencia de ≈ 1,8 % anual (Fig. 1.4) se cumple aparte de los ciclos.","JV p. 15"),
   (2,"El comercio y el PIB crecen juntos, y por lo tanto el comercio causa el crecimiento.","Incierto","Hecho 6: la correlación existe (Fig. 1.5), pero el libro la llama compleja; correlación no es causalidad.","JV pp. 15-17; slides clase 1, p. 15 (correlación ≠ explicación)"),
   (1,"Los trabajadores calificados migran de países ricos a pobres, donde el capital humano es más escaso.","F","Hecho 7: migran de pobres a ricos, lo que es un acertijo para la teoría simple.","JV p. 17; slides clase 1, hecho 6"),
   (2,"Según el libro, el motor del crecimiento sostenido es la acumulación de capital físico.","F","Es el progreso tecnológico; el capital no puede sostener el crecimiento por sí solo.","JV pp. 17-19; slides clase 1, pp. 16-19"),
  ]),
 ("B · Modelo de Solow básico (cap. 2, §2.1)",
  "JV cap. 2, pp. 20-36: supuestos, Cobb-Douglas, acumulación, diagrama de Solow, estática comparativa, propiedades del EE y dinámica de transición.",
  "Slides clase 2, pp. 1-8 (producción y acumulación; clase 23-09, min 00:58-01:11) y pp. 9-24 (ecuación de Solow, EE, estática comparativa; clase 3 del 28-09). "
  "El gráfico de Hiroshima y Nagasaki de las slides es el mismo argumento que el ejercicio 2 del libro. Ayudantía 1, ej. 1 (retornos a escala) y ej. 4 (por qué k e y no crecen en EE).",
  [
   (2,"Con Cobb-Douglas y competencia perfecta, las participaciones del capital y del trabajo cambian cuando sube k.","F","Son constantes: α y 1−α. Por eso Solow calza con el hecho de Kaldor.","JV p. 23; slides clase 2"),
   (2,"y = k^α con α < 1 implica rendimientos decrecientes al capital por trabajador, aunque la función tenga rendimientos constantes a escala.","V","Rendimientos constantes es duplicar K y L juntos; con L fijo, cada k adicional rinde menos.","JV p. 23; Ayudantía 1, ej. 1"),
   (1,"En K̇ = sY − δK, la depreciación depende de cuánto se produce.","F","Se deprecia una fracción fija δ del stock de capital.","JV p. 25"),
   (3,"En k̇ = sy − (n+δ)k, el término nk aparece aunque no haya depreciación.","V","Cada período llegan nL trabajadores sin capital: k se «diluye» a tasa n.","JV p. 26; clase 3"),
   (3,"«Según el modelo de Solow visto en clase, en EE las variables per cápita crecen a tasa 0 y las agregadas, Y y K, crecen a tasa (δ + n).»","F","En EE, K e Y crecen a n (ensanchamiento del capital); δ no es una tasa de crecimiento.","Control III 2025, q3 (literal); JV p. 28"),
   (2,"Si k₀ > k*, la economía no puede volver a k* porque no puede desacumular capital.","F","A la derecha de k*, sy < (n+δ)k, así que k̇ < 0 y k cae hasta k*.","JV p. 29 (Fig. 2.2)"),
   (3,"Un aumento permanente de s es un movimiento a lo largo de la curva sy.","F","Es un desplazamiento de sy hacia arriba (a s′y); luego k se mueve a lo largo de las curvas nuevas hasta k**.","JV pp. 30-31 (Fig. 2.4); instrucción de Droller"),
   (3,"Un aumento de n reduce el ingreso per cápita de largo plazo.","V","Rota (n+δ)k hacia arriba: hay que destinar más inversión a equipar a los nuevos trabajadores y baja k*.","JV pp. 31-32 (Fig. 2.5); slides clase 2"),
   (3,"«Un aumento de la tasa de ahorro, s, genera crecimiento en las variables per cápita en el corto plazo, pero no así en el largo plazo.»","V","Sube k*; hay crecimiento solo en la transición. En el nuevo EE la tasa vuelve a 0 (sin tecnología).","Control III 2025, q4 (literal); JV p. 33"),
   (3,"El modelo de Solow sin tecnología genera crecimiento per cápita sostenido.","F","Los rendimientos decrecientes frenan la acumulación; en EE, ẏ/y = 0. Es la falla principal del modelo simple.","JV p. 34; slides clase 1, p. 16"),
   (3,"Cuanto más por debajo de su k* está una economía, más rápido crece.","V","k̇/k = s·k^(α−1) − (n+δ) decrece con k (Fig. 2.8).","JV pp. 35-36; slides clase 2 (estática comparativa)"),
   (2,"Para que el ingreso per cápita crezca para siempre basta con ahorrar cada vez más.","F","s ≤ 1 está acotado y los rendimientos decrecientes anulan el crecimiento; solo el progreso técnico lo sostiene.","JV pp. 34-36"),
   (2,"Ahorrar más siempre aumenta el consumo por trabajador de largo plazo.","F","Depende: sobre la tasa de la regla de oro, ahorrar más reduce c*. (Ejercicio 5 del libro.)","JV p. 52, ej. 5; Ayudantía 1, ej. 3; Phelps (1961)"),
   (1,"La regla de oro maximiza el producto por trabajador de estado estacionario.","F","Maximiza el consumo de EE: f′(k) = n+δ.","JV p. 52, ej. 5; Phelps (1961)"),
  ]),
 ("C · Tecnología y senda balanceada (cap. 2, §2.2)",
  "JV cap. 2, pp. 36-43: progreso técnico Harrod-neutral, trabajo efectivo, k̃ = k/A, senda de crecimiento balanceado, efecto nivel vs. efecto crecimiento.",
  "Slides clase 2, parte final «crecimiento de tendencia» (y(t) = A(t)·[s/(δ+n+g)]^(α/(1−α))). Cierre de las slides: s y n mueven el nivel, no la tasa. "
  "Slides clase 1, pp. 32-42: efectos nivel / crecimiento / transitorios y la recta del log (clase 23-09, min 00:22-00:46).",
  [
   (2,"Con tecnología Harrod-neutral, AL es el trabajo efectivo.","V","A multiplica la productividad de cada trabajador: Y = K^α(AL)^(1−α).","JV pp. 36-37"),
   (3,"En el modelo de Solow, la tasa g del progreso técnico depende de la inversión en I+D.","F","g es exógena («maná del cielo»); hacerla endógena es tarea de la teoría nueva (Romer).","JV p. 37"),
   (3,"En la senda de crecimiento balanceado, y y k crecen a la misma tasa, igual a g.","V","La senda balanceada exige K/Y constante; luego g_y = g_k = g.","JV p. 38; slides clase 2"),
   (3,"Con progreso técnico, lo que se vuelve constante en el largo plazo es el capital por trabajador k = K/L.","F","Lo constante es k̃ = K/(AL); k crece a g.","JV pp. 38-39 (Fig. 2.9)"),
   (2,"Con tecnología, la inversión de EE tiene que cubrir depreciación, crecimiento de la población y crecimiento de A.","V","k̃̇ = sỹ − (n+g+δ)k̃.","JV p. 39"),
   (3,"Un subsidio permanente a la inversión eleva la tasa de crecimiento de largo plazo del producto por trabajador.","F","Efecto nivel permanente; ẏ/y > g solo durante la transición y luego vuelve a g.","JV pp. 41-43 (Figs. 2.10-2.13)"),
   (2,"Tras un alza permanente de s, la trayectoria de ln y queda más arriba pero, en el largo plazo, con la misma pendiente.","V","Hay más pendiente en la transición y después vuelve a g: es un efecto nivel.","JV p. 43 (Fig. 2.13); slides clase 1 (recta del log)"),
  ]),
 ("D · Evaluación del modelo y contabilidad del crecimiento (cap. 2, §2.3-2.4)",
  "JV cap. 2, pp. 43-50: qué explica Solow y qué no; contabilidad del crecimiento (Solow 1957), residuo de Solow, desaceleración de la productividad, nueva economía, Young (1995).",
  "Slides clase 1, pp. 41-42 (descomposición Ẏ/Y = αK̇/K + …) y clase 23-09, min 00:46-00:58 (contabilidad del crecimiento y residuo de Solow). Slides clase 1, pp. 16-19 (milagros, Corea del Sur).",
  [
   (2,"Según Solow, las diferencias de ingreso entre países se explican por diferencias en s, n y quizá A.","V","Los países que invierten más y tienen menor n son más ricos en promedio (Figs. 2.6 y 2.7).","JV pp. 33, 43; slides clase 2 (scatter plots)"),
   (2,"Solow no puede explicar que los países crezcan a tasas distintas.","Incierto","La dinámica de transición explica diferencias temporales (Japón, Alemania, Corea), pero no diferencias permanentes.","JV pp. 43-44 (Fig. 2.14)"),
   (3,"El residuo de Solow mide directamente el progreso tecnológico.","Incierto","Es un residuo por construcción, una «medida de nuestra ignorancia»; leerlo como tecnología es una interpretación.","JV p. 46; clase 23-09 (residuo)"),
   (3,"La contabilidad del crecimiento de EE.UU. (1948-2010) muestra que casi todo el crecimiento viene de acumular capital.","F","Tabla 2.1: de 2,6 % anual, la PTF aporta 1,4; el capital por hora, 1,0.","JV pp. 46-47 (Tabla 2.1)"),
   (3,"La desaceleración de la productividad tras 1973 se explica sobre todo por menos acumulación de capital.","F","El aporte del capital cambió poco; la PTF cayó de 2,1 a 0,6.","JV p. 47 (Tabla 2.1)"),
   (1,"Ya se sabe con certeza por qué ocurrió la desaceleración de la productividad.","F","Hay varias explicaciones candidatas (energía, sectores, I+D, adaptación a TI) y ninguna es completa.","JV p. 48"),
   (2,"Según Young (1995), el milagro de Asia Oriental se debe sobre todo a una PTF excepcional.","F","Se debe sobre todo a la acumulación de factores (capital, educación, participación laboral).","JV pp. 49-50 (Fig. 2.15); slides clase 1, pp. 16-19"),
  ]),
]

EJERCICIOS = [
 ("1 · Una caída de la tasa de inversión","JV p. 51-52",
  "Una ley desincentiva el ahorro y la inversión, y s cae permanentemente de s′ a s″. La economía parte en estado estacionario y hay progreso técnico. Grafique ln y contra el tiempo con y sin el cambio de política, y haga el mismo gráfico para la tasa de crecimiento de y. ¿El cambio reduce permanentemente el nivel o la tasa de crecimiento de y?",
  "Figs. 2.10-2.13 (al revés); slides clase 1 (efecto nivel vs. crecimiento) y slides clase 2 (estática comparativa, cierre)."),
 ("2 · Un aumento de la fuerza de trabajo","JV p. 52",
  "Guerras, hambrunas o la unificación de dos economías mueven muchos trabajadores entre fronteras. ¿Qué efectos de corto y de largo plazo tiene un aumento único y permanente del stock de trabajo? Respóndalo con Solow con g = 0 y n > 0.",
  "Slides clase 2 (gráfico de Hiroshima y Nagasaki: la población vuelve a su tendencia); diagrama de Solow (Fig. 2.2)."),
 ("3 · Un impuesto al ingreso","JV p. 52",
  "Se aplica un impuesto τ al ingreso del trabajo y del capital, de modo que los hogares reciben (1−τ)Y. Partiendo del estado estacionario, describa qué pasa con el producto por trabajador en el corto y en el largo plazo.",
  "Estática comparativa de s (Fig. 2.4); slides clase 2."),
 ("4 · El maná cae más rápido","JV p. 52",
  "La tasa de progreso técnico sube permanentemente de g a g′. Grafique la tasa de crecimiento del producto por trabajador en el tiempo, poniendo atención a la dinámica de transición.",
  "Fig. 2.9 (diagrama con k̃); slides clase 2 (crecimiento de tendencia)."),
 ("5 · ¿Podemos ahorrar demasiado?","JV p. 52",
  "Con c = (1−s)y y Solow sin progreso técnico: ¿qué tasa de ahorro maximiza el consumo por trabajador de estado estacionario? ¿Cuál es el producto marginal del capital en ese estado estacionario? Muéstrelo en un diagrama de Solow con la función de producción, el consumo, el ahorro y una recta que indique el producto marginal del capital. ¿Se puede ahorrar demasiado?",
  "Es la regla de oro: Ayudantía 1, ej. 3; Phelps (1961). No se vio en clase; pregúntale a Droller si entra."),
 ("6 · Solow (1956) versus Solow (1957)","JV pp. 52-53",
  "Una economía con progreso técnico parte en estado estacionario con g = 2 %, que sube permanentemente a 3 %; α = 1/3. (a) ¿A qué tasa crece el producto por trabajador antes del cambio y en el largo plazo? (b) Haga la contabilidad del crecimiento (ec. 2.15, con B = A^(1−α)) antes del cambio y en la nueva senda balanceada: ¿cuánto del aumento se atribuye al capital por trabajador y cuánto a la PTF? (c) ¿Por qué el resultado de (b) da una imagen engañosa?",
  "JV §2.4 (p. 45-46); slides clase 1, pp. 41-42; clase 23-09 (residuo de Solow)."),
]

ANALISIS = [
 ("Tabla 1.1 (JV p. 4)","Compare Japón y Francia en PIB per cápita, PIB por trabajador y participación laboral, y explique por qué el orden se invierte.","Slides clase 1, pp. 20-31 (tablas de ricos, pobres, milagros y desastres)"),
 ("Tabla 1.1 y regla del 70 (JV pp. 4, 10)","China creció más rápido que EE.UU. entre 1960 y 2008 y aun así tiene un PIB por trabajador muy inferior. Explique por qué. ¿Cómo se lee la columna «años para duplicar» en los desastres de crecimiento?","Slides clase 1, pp. 32-42"),
 ("Fig. 1.3 (JV p. 12)","Explique la forma de «palo de hockey»: ¿qué representa la pendiente en un gráfico con escala logarítmica y qué hecho estilizado ilustra?","Slides clase 1, hecho 3; clase 23-09 (recta del crecimiento)"),
 ("Fig. 1.4 (JV p. 15)","¿Qué hecho de Kaldor ilustra el PIB per cápita de EE.UU. entre 1870 y 2008, y qué significan las desviaciones de la recta de tendencia?","Slides clase 1 (efectos transitorios)"),
 ("Fig. 2.2 (JV p. 29)","Dibuje el diagrama de Solow: ejes, curvas sy y (n+δ)k, k*, y explique qué pasa a la izquierda y a la derecha de k*. Agregue la función de producción y marque el consumo de estado estacionario.","Slides clase 2; instrucción de Droller"),
 ("Figs. 2.4 y 2.5 (JV pp. 31-32)","Compare un alza de s con un alza de n: ¿qué curva se desplaza y cómo (traslado vs. rotación)? Distinga desplazamiento de movimiento.","Slides clase 2 (estática comparativa)"),
 ("Fig. 2.8 (JV pp. 35-36)","Explique con el gráfico de k̇/k por qué una economía más pobre crece más rápido y qué supuesto hace falta para pasar de eso a «los pobres convergen».","Slides clase 2; clase 3 (convergencia)"),
 ("Figs. 2.12 y 2.13 (JV pp. 42-43)","Describa la trayectoria de ẏ/y y de ln y tras un alza permanente de s, marcando el momento del cambio y distinguiendo efecto nivel de efecto crecimiento.","Slides clase 1 (efecto nivel vs. crecimiento); cierre de las slides clase 2"),
 ("Tabla 2.1 (JV p. 47)","Compare 1948-73, 1973-95 y 1995-2000: ¿qué componente explica la desaceleración de la productividad y cuál la «nueva economía»?","Clase 23-09 (residuo de Solow)"),
 ("Fig. 2.15 (JV p. 50)","¿Qué significa estar sobre la línea de 45° y por qué los tigres asiáticos quedan lejos de ella?","Slides clase 1, pp. 16-19 (milagros)"),
]

TERMINOS = ["PPP y tipo de cambio de mercado (p. 5)","PIB per cápita vs. PIB por trabajador; tasa de participación (p. 6)","Regla del 70 (p. 10)","Escala logarítmica (pp. 11, 15)","Hechos de Kaldor (p. 14)",
 "Variables endógenas, exógenas y parámetros (p. 27)","Rendimientos constantes a escala vs. rendimientos decrecientes (pp. 22-23)","Profundización vs. ensanchamiento del capital (p. 28)","Estado estacionario (p. 29)","Estática comparativa (p. 30)",
 "Dinámica de transición (pp. 35-36)","Progreso técnico exógeno, Harrod-neutral, trabajo efectivo (pp. 36-39)","Senda de crecimiento balanceado (p. 38)","Efecto nivel vs. efecto crecimiento (p. 43)","Contabilidad del crecimiento, PTF, residuo de Solow (pp. 45-46)","Desaceleración de la productividad y nueva economía (pp. 47-48)"]

PAUTA_EJ = {
 "1": "Efecto nivel, no tasa: ln y cae a una recta paralela más baja. ẏ/y cae bajo g durante la transición y vuelve a g. k̃* baja.",
 "2": "Al impacto k = K/L cae (K está dado), y baja y el salario cae. Como sy > (n+δ)k, k sube de vuelta al mismo k*: en el largo plazo y* no cambia; Y agregado queda más alto.",
 "3": "La inversión pasa a s(1−τ)y: equivale a bajar la tasa de inversión. Al impacto y no cambia (k dado) y el consumo cae; luego k converge a un k* menor. Efecto nivel negativo; la tasa de largo plazo no cambia.",
 "4": "k̃* baja porque (n+g′+δ) sube. Al impacto ẏ/y salta solo en parte, a g + (1−α)(g′−g), y después sube gradualmente hasta g′. Efecto crecimiento permanente.",
 "5": "c* máximo cuando f′(k) = n+δ (regla de oro); con Cobb-Douglas, s_oro = α. El PMgK en ese EE es n+δ: la recta de pendiente n+δ es tangente a f(k). Sí se puede ahorrar demasiado: con s > s_oro, bajar s aumenta c hoy y en el EE (ineficiencia dinámica).",
 "6": "(a) 2 % antes y 3 % en el largo plazo. (b) Antes: αk̇/k = 1/3·2 ≈ 0,67 y Ḃ/B = (1−α)g ≈ 1,33. Después: 1,0 y 2,0. Del +1 pp, ≈ 1/3 se atribuye al capital y ≈ 2/3 a la PTF. (c) El capital crece más porque la tecnología crece más: en el fondo, todo el aumento se debe al progreso técnico.",
}

e = html.escape

def estrellas(n): return f'<span class="st">{"★"*n}</span>'

def guia():
    o = [f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>Guía de lectura · Control 1</title><style>{CSS}</style></head><body>"]
    o.append("<h1>Control 1 · Macroeconomía II · Guía de lectura (Jones-Vollrath)</h1>")
    o.append("<div class='sub'>Prof. Federico Droller · Control: miércoles 7-10-2026 · Lectura: Jones &amp; Vollrath, <i>Introduction to Economic Growth</i>, 3.ª ed., caps. 1 y 2 (programa: temas 1-3). "
             "Droller avisó que será <b>de lectura: solo comentes y quizá análisis, sin ejercicios matemáticos</b>. Esta guía trae solo enunciados con su cita; las respuestas están en el archivo «Pauta». "
             "Págs. = páginas impresas del libro.</div>")
    o.append("<div class='instr'>Cómo responder un comente: (1) V, F o Incierto en la primera línea; (2) el mecanismo del modelo; (3) si sirve, un gráfico con ejes, curvas y equilibrios nombrados, distinguiendo movimiento de desplazamiento; (4) la evidencia del libro (tabla o figura).</div>")
    o.append("<table><tr><th>Día</th><th>Qué hacer</th></tr>"
             "<tr><td><b>Lun 5-10</b></td><td>Grabar la clase y preguntar si entra la regla de oro (ej. 5). Leer el <b>cap. 1</b> (pp. 1-19) → comentes del bloque A. Leer el <b>§2.1</b> (pp. 20-36) → comentes del bloque B.</td></tr>"
             "<tr><td><b>Mar 6-10</b></td><td>Leer el <b>§2.2-2.4</b> (pp. 36-50) → comentes de los bloques C y D. Los <b>6 ejercicios de repaso</b>, explicados con palabras y gráficos. Las preguntas de análisis.</td></tr>"
             "<tr><td><b>Mié 7-10</b></td><td>15 min: términos de la última página y los comentes ★★★ en voz alta (1 min cada uno).</td></tr></table>")
    for i,(tit,lect,con,items) in enumerate(BLOQUES):
        o.append(f"<h2{' class=pb' if i in (1,) else ''}>{e(tit)}</h2>")
        o.append(f"<div class='con'><b>Leer:</b> {e(lect)}<br><b>Conecta con la clase:</b> {e(con)}</div>")
        o.append("<div class='box'><ol>")
        for st,af,_,_,cita in items:
            o.append(f"<li>{estrellas(st)} {e(af)} <b>Verdadero, Falso o Incierto.</b> <span class='cita'>— {e(cita)}</span></li>")
        o.append("</ol></div>")
    o.append("<h2 class='pb'>E · Ejercicios de repaso del libro (cap. 2, pp. 51-53)</h2>")
    o.append("<div class='sub'>Respóndelos como comente largo: mecanismo + gráfico, sin cálculo (salvo la lectura de tasas del ej. 6). Enunciados parafraseados del libro.</div>")
    for tit,pag,enun,con in EJERCICIOS:
        o.append(f"<div class='box'><b>{e(tit)}</b> <span class='cita'>— {e(pag)}</span><br>{e(enun)}<div class='con'><b>Conecta con:</b> {e(con)}</div></div>")
    o.append("<h2 class='pb'>F · Preguntas de análisis (figuras y tablas del libro)</h2><div class='box'><ol>")
    for fig,preg,con in ANALISIS:
        o.append(f"<li><b>{e(fig)}.</b> {e(preg)} <span class='cita'>— Conecta con: {e(con)}</span></li>")
    o.append("</ol></div>")
    o.append("<h2>G · Términos que tienes que saber definir (miércoles)</h2><div class='box'><ul class='chk'>")
    o += [f"<li>{e(t)}</li>" for t in TERMINOS]
    o.append("</ul></div>")
    o.append("<div class='sub' style='margin-top:6mm'>Fuentes: Jones y Vollrath (2013), <i>Introduction to Economic Growth</i>, 3.ª ed., caps. 1-2; slides clase 1 (21-09) y clase 2 (23-09) de Droller; notas de la clase del 23-09 y apuntes de la clase 3 (28-09); Control III de Principios de Macroeconomía (Droller, 11-6-2025); Ayudantía 1 (Puntarelli); Phelps (1961).</div></body></html>")
    return "\n".join(o)

def pauta():
    o = [f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>Pauta guía de lectura · Control 1</title><style>{CSS}</style></head><body>"]
    o.append("<h1>Pauta · Guía de lectura del Control 1</h1><div class='sub'>Mírala solo después de responder. Justificaciones parafraseadas de Jones-Vollrath, 3.ª ed. (págs. del libro).</div>")
    for tit,_,_,items in BLOQUES:
        o.append(f"<h3>{e(tit)}</h3><table><tr><th>#</th><th>Resp.</th><th>Justificación</th><th>Cita</th></tr>")
        for n,(st,_,r,j,c) in enumerate(items,1):
            o.append(f"<tr><td>{n}</td><td><b>{e(r)}</b></td><td>{e(j)}</td><td class='cita'>{e(c)}</td></tr>")
        o.append("</table>")
    o.append("<h3>E · Ejercicios de repaso</h3><table><tr><th>Ej.</th><th>Idea de la respuesta</th></tr>")
    o += [f"<tr><td>{k}</td><td>{e(v)}</td></tr>" for k,v in PAUTA_EJ.items()]
    o.append("</table></body></html>")
    return "\n".join(o)

(AQUI/"guia-lectura-control-1.html").write_text(guia(), encoding="utf-8")
(AQUI/"pauta-lectura-control-1.html").write_text(pauta(), encoding="utf-8")
print("ok")
