# Ramo
Econometría II, universidad pública chilena, pregrado de economía. La segunda y última prueba (40 % de la nota) evalúa TODA la materia del semestre.

# Modalidad de la PEP 2
Primero el profesor escribió «presencial, escrita, la misma modalidad de la PEP 1». Veinte minutos después corrigió: «perdón por la confusión, será "online"; tendrían la ventana completa para desarrollarla (de 8:00 a 11:30)». El ayudante había dicho 11 días antes: «online, tipo examen, toda la materia». Nadie dijo si es en R o a mano, ni si es individual, ni cómo se entrega.

# Cómo evalúa este mismo profesor cuando NO es en sala
1. Econometría I, prueba 1 (mayo): en grupo, 8 horas, en R. Base real de 172 mil alumnos entregada por él. PDF y script. Regresiones, interpretar con unidades, justificar antes de calcular.
2. Econometría I, prueba 2 (agosto): una parte ESCRITA en hoja con ejercicios de libro, más una parte PRÁCTICA a distancia, en parejas, un solo script de R. Tres secciones con bases chilenas reales entregadas (educación, delincuencia, vivienda); se elige una. Cada sección recorre casi todo el curso en 8 preguntas de 6 a 14 puntos, en el orden del programa: regresión simple, múltiple, dummies, interacciones, Chow, detección y corrección de heterocedasticidad, y una síntesis de 150 palabras con recomendación. «Las respuestas sin código no se corrigen como correctas». 10 % código, 90 % desarrollo.
3. Curso de programación, prueba 2 (agosto): individual, una mañana, script de R o Python por correo. Dos secciones con datos reales (acciones; encuesta de hogares).
4. Curso de programación, taller con nota (primavera): R, compras públicas, 21 preguntas cortas de código e interpretación.
5. Curso de programación, prueba final (noviembre): individual, script de R por correo, 11 preguntas, 60 puntos, una base real de nacimientos; muestra propia con semilla; hipótesis, valor p, conclusión al 5 %, comentar supuestos en dos o tres líneas.
En sala, en cambio, sus pruebas son a mano: ejercicios de libro, lectura de salidas, verdadero o falso.

# Laboratorios en R del semestre (ayudantías y clases)
Logit con MROZ; efectos parciales y ROC con MROZ; WOE e IV con German Credit; scorecard y políticas de corte con German Credit (también un script del profesor); DiD, primeras diferencias y efectos fijos con Fatalities, umbral y ROC; serie de desempleo de 8 meses. El profesor grabó un video en Python o R con el IMACEC (ARIMA y SARIMA). El trabajo en grupo del semestre, ya entregado, usó R con datos reales para logit y scoring.

# Qué cayó en la PEP 1 (recuerdo de un estudiante; puede faltar algo)
Cuatro ejercicios: (1) incinerador y precio de viviendas, diferencias en diferencias (Wooldridge ej. 13.3, base KIELMC); (2) participación laboral con hijos pequeños (Wooldridge ej. 17.1, base MROZ); (3) curva ROC; (4) verosimilitud. Los dos casos estaban a la vez en las láminas y como ejemplo desarrollado en Wooldridge. No recuerda WOE, scorecard ni experimentos. Los cuatro temas calzaron uno a uno con el simulacro que el ayudante subió una semana antes.

# Materia ya evaluada en la PEP 1 (vuelve a entrar)
MPL; logit y probit (Spector y Mazzeo, MROZ); efectos parciales; verosimilitud, razón de verosimilitudes y McFadden; matriz de confusión y ROC; scoring (WOE, IV, scorecard, PDO, KS, Gini; German Credit); experimentos (ECA, STAR, amenazas); diferencias en diferencias (Card y Krueger, KIELMC).

# Materia nueva desde la PEP 1
A. Panel (láminas del 29 de octubre, vistas al cierre): efectos fijos, primeras diferencias, efectos aleatorios, Hausman; ejemplo de muertes de tránsito e impuesto a la cerveza (Stock y Watson, base Fatalities). Poco tiempo de clase. Hubo un laboratorio de ayudantía de DiD con Fatalities.
B. Series de tiempo (láminas del 10 de diciembre, unas 70; una clase de 60 min más un video de 68 min): estacionariedad débil; ruido blanco; ACF y PACF y sus bandas ±1,96/√n; descomposición; AR(1), AR(p), raíces y círculo unitario; MA(q), invertibilidad; ARMA; caminata aleatoria; Dickey-Fuller y ADF con la tasa de letras del Tesoro (Wooldridge ej. 18.2, base INTQRT, t = −2,47 y con tendencia −3,07); Ljung-Box; AIC y BIC; ARIMA para la tasa de desocupación de Chile 2010-2024 (ARIMA(1,1,0), (1,1,3), SARIMA(1,1,3)(1,0,0)12, error de predicción); SARIMA y su forma multiplicada (24): (1,0,0)(1,0,0)12.
C. Video del profesor (IMACEC mensual): logaritmo, corte de entrenamiento y prueba, ACF y PACF, ADF y KPSS, d y D, tabla de candidatos con AIC, RMSE y MAPE, Ljung-Box, comparación, pronóstico.

# Señales
- Clase 7, el profesor: «en la prueba les puedo poner autocorrelogramas y preguntar qué posible proceso corresponde; este autocorrelograma va a aparecer».
- Guía de la ayudantía 7 (18 de diciembre), a mano: serie de desempleo de 8 meses; media por mitades, diferenciar, ACF de rezago 1, banda ±1,96/√n, AR(1), raíz, pronóstico a 2 pasos y MAE y MSE contra un modelo ingenuo.
- Video: «la demostración formal de no estacionariedad tiene que estar»; «AIC compara, no valida»; no comparar AIC con distinta diferenciación; error frecuente: diferenciar dos veces.
- Jueves 31 de diciembre hay un taller SIN nota, para preparar la PEP 2: recorrido práctico con una serie de tiempo nueva, ajustar candidatos ARIMA o SARIMA y elegir el mejor.
- «Saqué ejercicios del libro, lo hago a propósito» (sobre una prueba anterior). Libros: Wooldridge, Stock y Watson, Gujarati.
- Un caso chileno (servicios locales de educación y SIMCE, con DiD): «capaz que aparezca en la prueba»; no cayó en la PEP 1.
- Todavía no hay simulacro del ayudante para la PEP 2.
- Estilo de sus pruebas escritas: cálculo a mano desde datos dados, lectura de salidas, verdadero o falso justificado; cada número va seguido de «interprete».
