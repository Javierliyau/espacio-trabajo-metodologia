# Econometría II (Pfeng): método para la PEP 2 (40 %)

Preparado el 27-12-2026. Rutas relativas a `C:\Proyecto Metodologia de estudio`. No leas la sección 7 (pautas) antes de responder la 6.

## 1. Temario y formato

| Dato | Estado | Respaldo |
|---|---|---|
| Modalidad online y toda la materia del semestre | **Confirmado** | `datos/material/econometria-ii/2026-12-18-correo-riquelme-pep2-online-toda-la-materia.md` |
| Jueves 7-01 | **Provisional**: la fijó el estudiante el 27-12; falta el profesor. Alternativa: jue 14-01 | `datos/agenda/calendario.md:60` |
| Hora, duración, plataforma, apuntes, R, calculadora, forma de entrega | **No confirmado**. El mensaje para preguntarlo ya está redactado | `datos/agenda/plan-enero.md` §4 (lun 28) |
| Habrá correlogramas ACF y PACF para deducir proceso y orden | **Avisado por el profesor** (clase del 10-12) | `datos/clases/2026-12-10-econometria-ii-clase-7.md` |
| R es la herramienta del curso | Confirmado para el curso, **no** para esta prueba | protocolo del ramo (`datos/programas/econometria-ii-protocolo-chat.md`), slides clase 0 p. 8 |

**Temario**
1. Respuesta binaria: MPL, logit, probit, efectos parciales, odds, razón de verosimilitud (RV), McFadden, matriz de confusión, ROC/AUC.
2. Scoring: WOE, IV, tramificación, scorecard.
3. Evaluación de políticas: experimentos, validez, DiD, datos de panel.
4. Series de tiempo: estacionariedad, ruido blanco, ACF/PACF, AR, MA, ARMA, ARIMA, Dickey-Fuller, Ljung-Box, AIC/BIC.
5. Autocorrelación (en la lista del curso). Variables instrumentales solo «si alcanza el tiempo» (clase 6).

No hay notas de clases posteriores al 10-12: lo visto el 17, 24 y 31-12 hay que pedirlo a un compañero.

**Cómo pregunta**
- Cada número va con «interprete», con unidades y ceteris paribus; pide signo esperado antes de calcular y usa V/F justificados (`datos/material/econometria-ii/2026-10-19-estilo-evaluaciones-pfeng-econometria-i.md`, sobre Econometría I).
- Saca ejercicios de Wooldridge. En la PEP 1, según el recuerdo del estudiante: DiD (ej. 13.3), logit con MROZ (ej. 17.1), ROC y verosimilitud (`datos/material/econometria-ii/2026-12-12-contraste-prediccion-pep1-cimiento.md`).
- No hay una PEP 2 anterior de este ramo ni la parte escrita de la PEP 2 de Econometría I.

**Errores propios ya registrados** (correcciones del 7-12 y 10-12; ficha 23 §5): RV sin el 2 o sin la fórmula; P(1−P); confundir puntos porcentuales con %; omitir «en promedio»; comparar coeficientes entre MPL, logit y probit; falta el signo esperado y el porqué; McFadden bajo leído como «malo»; DiD fallado con la apuesta máxima.

## 2. Árbol para elegir método

Primera pregunta: **¿qué me piden: predecir en el tiempo, medir el efecto de algo, o explicar/clasificar un sí/no?**

- **Una variable observada en el tiempo** (predecir)
  - ¿Media y varianza estables? Mira el gráfico, la ACF (cae muy lento) y Dickey-Fuller (H0: raíz unitaria).
    - No: diferenciar y repetir (ARIMA con d = 1).
    - Sí: mira los correlogramas. PACF corta en p y ACF decae: AR(p). ACF corta en q y PACF decae: MA(q). Ambas decaen: ARMA, comparar AIC/BIC.
  - Después de estimar: Ljung-Box en residuos (H0: sin autocorrelación). Si rechaza, el modelo no sirve todavía.
- **Efecto de una política o tratamiento**
  - ¿Asignación al azar? Sí: diferencia de medias (regresión con dummy).
  - ¿Tratados y controles, antes y después? DiD. Antes de concluir: ¿tendencias paralelas plausibles?, ¿algo más cambió a la vez?, errores agrupados por unidad tratada.
  - ¿Las mismas unidades en varios períodos? Panel con efectos fijos de unidad y/o año. No se estima lo que no cambia en el tiempo (con efecto fijo de unidad); queda el sesgo de omitidas que sí cambian.
- **Y es 0/1**
  - Quiero probabilidades e interpretar rápido: MPL (puede salir de [0,1]; errores robustos).
  - Quiero probabilidades entre 0 y 1: logit (hay odds) o probit (tabla normal).
  - ¿Las variables aportan? Una: z. Varias: RV.
  - Quiero decidir a quién rechazar: matriz de confusión con un corte elegido por costos; ROC/AUC para ordenar sin fijar corte; WOE/IV para transformar y filtrar variables.
- **Y continua, sin nada de lo anterior**: MCO (con heterocedasticidad: errores robustos).

## 3. Plantilla de interpretación (cuatro frases, siempre)

1. **Coeficiente:** «En promedio, [una unidad más de X] se asocia con [cambio con signo y unidad] en [Y o P(Y=1)], manteniendo constante [las demás].» Usa «causa» solo si el diseño lo sostiene. En logit: β no es puntos porcentuales; calcula ΔP, β·P(1−P) o e^β (odds).
2. **Significancia:** «H0: β = 0; z = β/ee = __; frente a 1,96, [rechazo / no rechazo] al 5 %.» No rechazar no es «no hay efecto»; significativo no es «grande».
3. **Supuesto que lo invalida:** «Esta lectura se cae si [supuesto] falla, porque [canal y dirección].»

| Modelo | Qué escribir en el supuesto |
|---|---|
| MCO / logit | variable omitida correlacionada con X |
| DiD | tratados y controles habrían seguido tendencias paralelas |
| Panel con efectos fijos | no hay omitidas que cambien en el tiempo junto con X |
| AR / ARIMA | serie estacionaria (tras diferenciar) y residuos ruido blanco |

4. **Remate:** «Por lo tanto, [responde la pregunta literal del enunciado, con el número].»

## 4. Sesión tipo de 45 minutos

| Min | Qué se hace |
|---|---|
| 0-2 | Anotar qué se practica y la seguridad de 0 a 100 |
| 2-10 | Sin apuntes: árbol (sección 2) y las fórmulas del tema |
| 10-28 | Un ejercicio con reloj, escrito completo con las cuatro frases |
| 28-30 | Releer el enunciado: ¿respondí todas las partes?, ¿signo?, ¿unidad?, ¿remate? |
| 30-37 | Corregir con pauta; marcar en otro color; clasificar el error: concepto, cálculo, lectura o remate |
| 37-42 | Rehacer sin mirar solo lo que falló |
| 42-45 | Anotar un error y el día en que vuelve |

En el bloque de 80 min del 5-01 manda el plan vigente (52 de simulacro y 28 de corrección). En el de 40 min del 6-01: quitar 5 min del ejercicio.

**Código sin «no se me da»:** no se pide escribir desde cero. Se lee un bloque con rótulos, se dice en voz alta qué responde cada parte y después se completa una línea tapada.

```r
# A. Logit: estimar -> leer -> traducir a probabilidad
m <- glm(y ~ x1 + x2, family = binomial(link = "logit"), data = d)
summary(m)                               # signos y z
predict(m, newdata, type = "response")   # probabilidades, no z
# B. DiD: interacción -> error agrupado
r <- lm(y ~ tratado * post, data = d)    # el efecto es tratado:post
lmtest::coeftest(r, vcov = sandwich::vcovCL(r, cluster = ~ comuna))
# C. Serie: mirar -> diferenciar si hace falta -> estimar -> revisar residuos
acf(y); pacf(y); tseries::adf.test(y)
a <- arima(y, order = c(1, 0, 0))        # "intercept" es la media, no la constante
Box.test(residuals(a), lag = 10, type = "Ljung-Box", fitdf = 1)
```

Sobre el «intercept»: documentación de R, https://stat.ethz.ch/R-manual/R-devel/library/stats/html/arima.html (con d > 0 se ignora). Código ejecutado el 27-12 con datos simulados en R 4.5.2: corre sin errores (lmtest, sandwich y tseries ya están instalados).

## 5. Plan 28-12 a 6-01 sobre los bloques ya agendados

No se agregan sesiones. En el repaso diario (lo comparten varios ramos) la pregunta de Econometría puede ser una de la sección 6.

| Día | Bloque del plan vigente | Qué hacer dentro |
|---|---|---|
| lun 28 | Mensajes (15) y repaso (15) | Mandar el mensaje de Econometría: fecha, hora, duración, apuntes, R, forma de respuesta |
| mar 29 | 13:30-14:15, hoja única (45) | 25 min de memoria: árbol, cuatro frases y una fila por cada unidad de la sección 1. 20 min completar en otro color. Último minuto: marcar los 3 huecos más grandes |
| mié 30 | Repaso | Pregunta 2 (RV) |
| jue 31 | Clase telemática y repaso | En clase: anotar temas nuevos y preguntar formato. Repaso: pregunta 1 (logit) |
| vie 1 | Libre | Nada |
| sáb 2 | Repaso | Pregunta 3 (DiD) |
| dom 3 | Repaso | Pregunta 5 (serie con salida) |
| lun 4 | 11:25-12:10, simulacro P1 (45) | 28 min sin apuntes; 17 con la pauta. Para cada correlograma escribir: dónde corta, qué decae, bandas ±1,96/√T, conclusión |
| mar 5 | 13:30-14:50, P2 a P5 (80) | 52 + 28. Las cuatro frases en cada interpretación; anotar todo lo que quede bajo 60 % |
| mié 6 | 11:25-12:05, rehacer (40) | Primero lo bajo 60 %, sin mirar. Si sobra, pregunta 4 o 6. Sin materia nueva |
| jue 7 | Solo repaso | Si la prueba es hoy: repasar árbol y plantilla, nada más |

Simulacro: `datos/material/econometria-ii/2026-12-25-simulacro-pep-2-pfeng.pdf` (PAUTA aparte; cubre hasta el 23-12).

### ¿Alcanzan las horas? (aparte del plan)

Probablemente alcanzan justo para lo ya visto y **no** para aprender algo nuevo. Motivos: `horas-pep2.md` estima 5 h 25 para una nota de 5,3 (4,6 a 5,6) y la declara su estimación más débil; no hay bloque de R; la primera prueba cronometrada de series es 3 días antes; y el simulacro no cubre lo del 31-12. Cuándo reconsiderarlo (decide el estudiante): si el profesor confirma que hay que ejecutar R, o si P1 sale bajo 60 %. Cerca de 2 h extra es un juicio mío, no una medición.

## 6. Seis preguntas propias (datos inventados)

Cada una: seguridad 0-100, 10 a 15 min, sin apuntes.

**1. Logit.** P(crédito=1) = Λ(−1,2 + 0,08·ING − 0,9·DICOM), ING en cientos de miles de pesos; ee de DICOM = 0,25. a) Signo esperado de cada variable y por qué. b) Con ING = 15, probabilidad sin y con DICOM. c) Interprete DICOM en odds y en probabilidad. d) Efecto marginal del ingreso para cada grupo; ¿por qué difiere? e) ¿Es significativo DICOM?

**2. Verosimilitud.** Con n = 1.000: ln L solo constante = −693,1; modelo con 4 variables = −610,4; sin EDAD y SEXO = −614,9. a) Test global. b) Test de EDAD y SEXO. c) McFadden e interpretación. (χ² al 5 %: 2 gl = 5,99; 4 gl = 9,49.)

**3. DiD.** Puntaje promedio de liceos con y sin un programa que parte en 2025. Con programa: 560 (2024), 578 (2025). Sin programa: 590, 599. Error estándar agrupado del efecto: 5,5. a) DiD y contrafactual. b) Regresión y los cuatro coeficientes. c) Significancia e intervalo al 95 %. d) La brecha entre 2023 y 2024 cambió 1 punto (ee 4). ¿Demuestra tendencias paralelas? e) Ese año solo los liceos tratados extendieron la jornada. ¿Qué pasa con la conclusión?

**4. Clasificación.** 1.000 clientes, 100 morosos (positivo = moroso). Corte A: 20 morosos detectados y 10 buenos rechazados. Corte B: 70 detectados y 180 buenos rechazados. No detectar a un moroso cuesta 10; rechazar a un bueno, 1. a) Exactitud, sensibilidad y precisión. b) ¿Qué corte elige? c) ¿Por qué la exactitud engaña?

**5. Salida de R.** Serie mensual estacionaria, T = 100. PACF: 0,70 en el rezago 1 y nada relevante después; ACF decae. `arima(y, order = c(1,0,0))` entrega ar1 = 0,70 (ee 0,05) e intercept = 4,0. Último dato: 6,0. Ljung-Box de los residuos: p = 0,02. a) ¿Por qué AR(1)? b) Significancia de ar1. c) Pronostique 1 y 2 períodos y el largo plazo. d) ¿Qué dice Ljung-Box y qué hace?

**6. V/F, justifique.** a) «Un coeficiente logit no significativo demuestra que la variable no afecta.» b) «Un MA(1) con θ = 1,5 no es estacionario.» c) «Con efectos fijos por comuna no se puede estimar el coeficiente de una dummy "comuna tratada" que no cambia en el tiempo.»

## 7. Pautas (cálculos verificados con Python)

**1.** a) ING positivo (más capacidad de pago), DICOM negativo (señal de riesgo). b) z = 0, P = 0,500; z = −0,9, P = 0,289. c) e^−0,9 = 0,407: los odds caen 59,3 %. En probabilidad caen 21,1 puntos porcentuales para ese perfil. d) Sin DICOM 0,08·0,25 = 0,020; con DICOM 0,08·0,289·0,711 = 0,0164: 2,0 y 1,6 puntos porcentuales por $100.000 más. Difiere porque P(1−P) depende del punto y es máximo en 0,5. e) z = −0,9/0,25 = −3,6; se rechaza H0.

**2.** a) H0: las 4 pendientes son 0. RV = 2(−610,4 + 693,1) = 165,4 > 9,49: se rechaza. b) H0: β_EDAD = β_SEXO = 0. RV = 2(−610,4 + 614,9) = 9,0 > 5,99: se rechaza; aportan en conjunto. c) 1 − 610,4/693,1 = 0,119: la log-verosimilitud mejora 11,9 % respecto del modelo solo con constante. No es «11,9 % de la varianza» ni indica por sí solo que sea malo.

**3.** a) (578 − 560) − (599 − 590) = 9 puntos; contrafactual 560 + 9 = 569. b) y = β0 + β1·trat + β2·post + δ·trat·post: β0 = 590 (control, antes), β1 = −30 (brecha inicial), β2 = 9 (cambio común), δ = 9 (efecto). c) z = 9/5,5 = 1,64 < 1,96: no se rechaza; IC [−1,8; 19,8]. No prueba que el efecto sea cero: el intervalo admite efectos grandes. d) No: es compatible con tendencias paralelas, pero con ee 4 también con diferencias grandes, y el supuesto trata de lo que habría pasado en 2025 sin programa. e) La jornada se confunde con el programa: el 9 mide ambos y no se separan con estos datos; el sesgo es hacia arriba si la jornada sube el puntaje.

**4.** A: VP 20, FN 80, FP 10, VN 890: exactitud 91 %, sensibilidad 20 %, precisión 66,7 %. B: VP 70, FN 30, FP 180, VN 720: 79 %, 70 %, 28 %. Costos: A = 810, B = 480: B. La exactitud pesa igual ambos errores y con 10 % de morosos aprobar a todos ya da 90 % (costo 1.000).

**5.** a) PACF corta en 1 y ACF decae (bandas ±0,196). b) z = 14: significativo. c) 4 + 0,7·(6 − 4) = 5,4; 4 + 0,49·2 = 4,98; largo plazo 4,0 (la media). d) p < 0,05: se rechaza que no haya autocorrelación; falta dinámica. Probar AR(2) o ARMA(1,1), revisar residuos y comparar AIC/BIC; no usar aún los intervalos del pronóstico.

**6.** a) F: no rechazar H0 puede deberse a poca precisión; mirar el intervalo. b) F: un MA finito es estacionario; con |θ| > 1 no es invertible. c) V: no varía dentro de la comuna y la absorbe el efecto fijo. Sí se puede estimar su interacción con post.

## 8. Cinco recursos externos (páginas abiertas; no leídas completas)

1. Hanck y otros, *Introduction to Econometrics with R* (binaria, panel, DiD, series): https://www.econometrics-with-r.org/
2. *Using R, Python and Julia for Introductory Econometrics*, los ejemplos de Wooldridge en código: https://www.urfie.net/
3. *Forecasting: Principles and Practice*, cap. 9, ARIMA (usa otro paquete de R que el curso): https://otexts.com/fpp3/arima.html
4. *The Effect*, cap. 18, DiD y placebos: https://theeffectbook.net/ch-DifferenceinDifference.html
5. Seeing Theory, inferencia y regresión con simulaciones visuales: https://seeing-theory.brown.edu/

Con 3 h 30 son de consulta puntual, no de lectura.

## 9. Qué dice la investigación

| Fuente | Efecto | Leído | Uso y límite |
|---|---|---|---|
| Yang, Luo, Vadillo, Yu y Shanks (2021), pruebas de práctica en el aula, 48.478 estudiantes, 222 estudios. https://doi.org/10.1037/bul0000309 | g = 0,499 | Resumen | Simulacro y repaso; no es específico de econometría |
| Adesope, Trevisan y Sundararajan (2017). https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842 | Practicar con pruebas supera a reestudiar; sin cifra en lo leído | Resumen | Ídem |
| Cepeda, Vul, Rohrer, Wixted y Pashler (2008). https://pubmed.ncbi.nlm.nih.gov/19076480/ (texto vía Europe PMC) | Intervalo óptimo cerca de 20-40 % de la demora cuando es 1 semana | Resumen | Volver al error a los 2-4 días; eran datos verbales, no ejercicios |
| Brunmair y Richter (2019), mezclar tipos de problema. https://www.psychologie.uni-wuerzburg.de/fileadmin/06020400/2019/Brunmair_Richter_in_press__2019_META-ANALYSIS_OF_INTERLEAVED_LEARNING.pdf | g = 0,42 general; 0,34 en matemática | Resumen y fragmentos | Árbol y simulacro mezclado |
| Barbieri, Miller-Cotto, Clerjuste y Chawla (2023), ejemplos resueltos en matemática. https://oaks.kent.edu/hcri/meta-analysis-worked-examples-effect-mathematics-performance | g = 0,48; con pedir autoexplicación el efecto fue menor | Resumen | Ejemplo y luego ejercicio; no es econometría |
| Margulieux, Morrison y Decker (2020), ejemplos de código con rótulos de subobjetivo, curso de programación. https://par.nsf.gov/servlets/purl/10171482 | Pruebas cortas d = 0,44; promedio de exámenes d = 0,20 (p = 0,24, no significativo) | Texto completo, fragmentos | Rótulos en el código; no se probó en R ni estadística |
| Greenland y otros (2016), errores sobre valor p e intervalos. https://pmc.ncbi.nlm.nih.gov/articles/PMC4877414 (texto vía Europe PMC) | Sin tamaño de efecto | Texto completo, fragmentos | No significativo no es «sin efecto»; un IC 95 % ya calculado no tiene «95 % de probabilidad» de contener el valor |
| Sarkar e Islam (2020), simular distribuciones muestrales. https://ww2.amstat.org/meetings/proceedings/2020/data/assets/pdf/1505395.pdf | No mide efecto | Fragmentos | Predecir antes de simular; mirar simulaciones solo no basta, según estudios que citan |
| Briand y Hill (2013), Monte Carlo en Excel. https://ideas.repec.org/a/eee/ireced/v12y2013icp60-79.html | No informa efecto | Resumen | Cómo simular insesgamiento e intervalos |
| Cor y Brocks (2021), paso a examen con material abierto, Farmacia. https://pmc.ncbi.nlm.nih.gov/articles/PMC9760336 (resumen vía Europe PMC) | Finales relativamente más fáciles; el orden entre alumnos casi no cambió | Resumen | Online no asegura nota: estudiar como si fuera sin apuntes |

**Simulación (opcional, 3 min, solo si sobra):** antes de correr, predecir dónde quedará el promedio de β.

```r
b <- replicate(2000, { z <- rnorm(200); x <- z + rnorm(200); y <- 1 + 2*x + 3*z + rnorm(200); coef(lm(y ~ x))[2] })
mean(b); hist(b)   # cerca de 3,5 y no de 2: sesgo por omitir z (3 * 1/2)
```

No encontré evidencia controlada sobre enseñar DiD ni sobre simulación que aplique directamente a este plan.

## 10. Dudas

- Fecha, hora, duración, apuntes, R y forma de entrega de la PEP 2.
- En el audio del 10-12 las bandas quedaron como ±1,6/√n; las notas lo corrigen a 1,96. Usar 1,96 y confirmar.
- Qué se vio el 17, 24 y 31-12, y si entran autocorrelación de errores o variables instrumentales.
- El archivo de la semana lista laboratorio el vie 1-01, que es feriado y figura libre: probablemente no hay.
- El diagnóstico del ramo recomendaba ayuda externa (protocolo, «Método de estudio recomendado»): no hay bloque para consulta; el mensaje del lun 28 puede incluir las dudas.
