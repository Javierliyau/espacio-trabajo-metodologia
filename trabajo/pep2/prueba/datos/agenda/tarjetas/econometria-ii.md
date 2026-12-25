# Tarjetas · Econometría II

ramo: Econometría II
prueba: PEP 2

Fuentes: clase 7 (series de tiempo; el profesor avisó que pondrá correlogramas), lista de errores de la PEP 1 y estilo de Riquelme. Los números son propios y están recalculados por código (25-12).
Alcance confirmado: toda la materia del semestre, prueba online tipo examen.

## EC01 · Leer un correlograma (1) · grafico · 6 pts

### Pregunta
T = 200. ACF en los rezagos 1 a 5: 0,70 · 0,48 · 0,34 · 0,25 · 0,16. PACF: 0,70 · −0,02 · 0,03 · 0,04 · −0,05. a) Calcula las bandas. b) ¿Qué proceso es y de qué orden? c) Escribe el modelo con el parámetro aproximado. d) ¿Cómo compruebas que quedó bien?

### Pauta
- (1) a) ±1,96/√200 = ±0,139.
- (2) b) La ACF decae de a poco y la PACF corta después del rezago 1 ⇒ AR(1).
- (1) Decir los números: en la PACF solo 0,70 sale de la banda; la ACF baja como 0,7ᵏ.
- (1) c) Y_t = c + 0,7·Y_{t−1} + ε_t; estacionario porque |0,7| < 1.
- (1) d) Residuos como ruido blanco (Ljung-Box no rechaza) y menor AIC/BIC que las alternativas.

### Error típico
Mirar solo la ACF. En un AR manda el corte de la **PACF**; en un MA, el de la **ACF**.

## EC02 · DiD: dónde está el efecto · cuenta · 8 pts

### Pregunta
Matrícula (%): tratados 52 → 60; controles 48 → 51. a) Calcula el DiD. b) Escribe la regresión y el valor de los cuatro β. c) Con error estándar 2, ¿es significativo? d) Contrafactual y efecto relativo. e) ¿Qué está mal en mirar solo 52 → 60?

### Pauta
- (1) a) (60 − 52) − (51 − 48) = 5 puntos porcentuales.
- (3) b) Y = β₀ + β₁·T + β₂·Post + β₃·T·Post: β₀ = 48, β₁ = 4, β₂ = 3, β₃ = 5. Comprobación: 48 + 4 + 3 + 5 = 60.
- (1) c) t = 5/2 = 2,5 > 1,96 ⇒ significativo al 5 %.
- (2) d) Sin el programa: 52 + 3 = 55. Efecto relativo = 5/55 = 9,1 %.
- (1) e) Los 8 puntos incluyen 3 de tendencia común, que habrían ocurrido igual.

### Error típico
Poner β₃ = 8 (el cambio de los tratados). β₃ **es** el DiD: 5. Es el error 27, dicho con seguridad 3 de 3.

## EC03 · Exactitud, sensibilidad y F1 · cuenta · 7 pts

### Pregunta
1.000 clientes, 200 malos. El modelo marca malo a 180, y acierta en 120. a) Arma la matriz. b) Exactitud, sensibilidad, precisión y F1. c) ¿Cuánto acierta un modelo que dice «nadie es malo»? ¿Qué concluyes? d) Si no detectar a un malo cuesta 10 veces más, ¿subes o bajas el corte?

### Pauta
- (1) a) VP = 120, FP = 60, FN = 80, VN = 740.
- (3) b) Exactitud = 860/1.000 = 0,86; sensibilidad = 120/200 = 0,60; precisión = 120/180 = 0,667; F1 = 2·0,667·0,60/1,267 = 0,632.
- (2) c) 800/1.000 = 0,80 sin detectar a ninguno ⇒ con clases desbalanceadas la exactitud engaña.
- (1) d) Se baja: sube la sensibilidad, a costa de más falsos positivos.

### Error típico
Exactitud = VP/n, sin los VN (error 21). Y olvidar el 2 en el F1 (error 22).

## EC04 · Leer un correlograma (2) · grafico · 6 pts

### Pregunta
T = 100. ACF 1 a 4: −0,45 · 0,06 · −0,08 · 0,03. PACF: −0,45 · −0,25 · −0,15 · −0,10. a) Bandas. b) Proceso y orden, con el porqué. c) Escribe el modelo y di el signo del parámetro. d) ¿Por qué un MA(1) nunca podría tener una autocorrelación de 0,8 en el primer rezago?

### Pauta
- (1) a) ±0,196.
- (2) b) La ACF corta después del rezago 1 y la PACF decae ⇒ MA(1).
- (2) c) Y_t = μ + ε_t + θ·ε_{t−1}, con θ negativo (θ ≈ −0,63: ρ₁ = θ/(1+θ²) = −0,45, eligiendo |θ| < 1 para que sea invertible).
- (1) d) |ρ₁| = |θ|/(1+θ²) llega a lo más a 0,5.

### Error típico
Leer la caída de la PACF como «AR(2)». Lo que corta es la ACF: manda ella.

## EC05 · Logit: dar vuelta la dependiente · cuenta · 7 pts

### Pregunta
y = 1 si paga: z = 1 + 0,3·ING − 1,2·DESERTO. Cliente con ING = 2 (en cientos de miles) que desertó. a) P(paga). b) Reescribe el modelo con y = 1 si **no** paga y calcula P(mora). c) Interpreta el coeficiente de DESERTO en odds. d) ¿Por qué no se dice «baja 70 % la probabilidad»?

### Pauta
- (2) a) z = 1 + 0,6 − 1,2 = 0,4 ⇒ P = 0,599.
- (2) b) z = −1 − 0,3·ING + 1,2·DESERTO = −0,4 ⇒ P = 0,401 = 1 − 0,599. Cambian **todos** los signos, también el de la constante.
- (2) c) e^(−1,2) = 0,301: desertar multiplica las odds de pagar por 0,30 (−69,9 %), ceteris paribus.
- (1) d) Odds y probabilidad son cosas distintas; el cambio en probabilidad depende del perfil y se dice en puntos porcentuales.

### Error típico
Olvidar cambiar el signo de la constante (error 20). Comprobación en 5 segundos: las dos probabilidades suman 1.

## EC06 · Efecto marginal y perfil · cuenta · 5 pts

### Pregunta
En el mismo logit, el ingreso tiene β = 0,3 (por cada $100.000). Compara el efecto marginal para un cliente con P = 0,599 y otro con P = 0,90. Explica la diferencia e interpreta el primero en una frase con unidades.

### Pauta
- (2) EM = β·P(1 − P): 0,3·0,599·0,401 = 0,0721; y 0,3·0,9·0,1 = 0,027.
- (1) P(1 − P) es máxima en P = 0,5 (vale 0,25): ahí la logística es más empinada, y el primero está más cerca.
- (2) «Cada $100.000 más de ingreso sube la probabilidad de pagar en 7,2 puntos porcentuales, ceteris paribus.»

### Error típico
Escribir «7,2 %» en vez de puntos porcentuales, o dejar el número sin frase (errores 5 y 17).

## EC07 · Raíz unitaria y pronóstico · cuenta · 8 pts

### Pregunta
Desempleo mensual: ACF 0,97 · 0,94 · 0,91 · 0,88… Dickey-Fuller = −1,40 (crítico al 5 %: −2,86). a) ¿Es estacionaria? Hipótesis y conclusión. b) ¿Qué haces? c) En diferencias ajusta un AR(1) con φ = 0,5 y sin constante. Último dato: 8,0 %; último cambio: +0,4. Pronostica dos meses. d) ¿A qué valor converge?

### Pauta
- (2) a) H₀: raíz unitaria. −1,40 > −2,86 ⇒ no se rechaza ⇒ no estacionaria; coincide con la ACF, que casi no cae.
- (1) b) Primera diferencia (d = 1) y volver a mirar los correlogramas: ARIMA(1,1,0).
- (3) c) Cambios: 0,5·0,4 = 0,2 y 0,5·0,2 = 0,1 ⇒ 8,2 % y 8,3 %.
- (2) d) 8,0 + 0,4·(0,5/(1 − 0,5)) = 8,4 %: el pronóstico se aplana, sirve solo a corto plazo.

### Error típico
Decir «se acepta H₀». Se dice «no se rechaza». Y pronosticar el cambio sin sumarlo al nivel.

## EC08 · Placebo y errores agrupados · comente · 6 pts

### Pregunta
Antes del programa, los tratados subieron 2,0 y los controles 1,7 (error estándar de la diferencia: 0,9). a) ¿Qué muestra este placebo? b) ¿Demuestra las tendencias paralelas? c) ¿Por qué se agrupan los errores por colegio, y en qué se diferencia de agregar controles?

### Pauta
- (2) a) DiD placebo = 0,3, t = 0,33 ⇒ no se distingue de cero: tendencias paralelas **creíbles**.
- (1) b) No las demuestra: el supuesto es sobre lo que habría pasado **después** sin programa, y eso no se observa.
- (2) c) Alumnos de un mismo colegio comparten shocks ⇒ errores correlacionados ⇒ sin agrupar, el error estándar sale muy chico y se rechaza de más.
- (1) Los controles cambian otra cosa: reducen la varianza residual y ajustan diferencias de composición.

### Error típico
Mezclar las dos razones («agrupar para tener menos ruido»), error 31. Agrupar suele **agrandar** el error estándar.

## EC09 · AR(1) con números · cuenta · 6 pts

### Pregunta
Y_t = 2 + 0,6·Y_{t−1} + ε_t, con varianza de ε igual a 4. a) ¿Es estacionario? b) Media, varianza y autocorrelación de orden 2. c) Si Y_T = 8, pronostica T+1 y T+2, y di hacia dónde va.

### Pauta
- (1) a) Sí: |0,6| < 1.
- (3) b) Media = 2/(1 − 0,6) = 5; varianza = 4/(1 − 0,36) = 6,25; ρ₂ = 0,6² = 0,36.
- (2) c) 2 + 0,6·8 = 6,8; 2 + 0,6·6,8 = 6,08; converge a la media, 5.

### Error típico
Dar 2 como media: 2 es la constante. La media es c/(1 − φ).

## EC10 · Puntaje de crédito · cuenta · 6 pts

### Pregunta
Escala: 600 puntos equivalen a odds 50:1 (buenos por malo) y cada 20 puntos se duplican las odds. a) Factor y offset. b) Puntaje con odds 100:1. c) Con el corte en 560, ¿qué probabilidad de ser malo tiene el cliente justo en el corte?

### Pauta
- (2) a) Factor = 20/ln 2 = 28,85; offset = 600 − 28,85·ln 50 = 487,1.
- (1) b) 487,1 + 28,85·ln 100 = 620 (una duplicación más).
- (3) c) 560 son dos duplicaciones menos ⇒ odds = 12,5 ⇒ P(malo) = 1/13,5 = 7,4 %.

### Error típico
Calcular P(malo) = 1/12,5. Odds 12,5:1 son 12,5 buenos y 1 malo: el total es 13,5.

## EC11 · Efectos fijos: qué se pierde · comente · 5 pts

### Pregunta
Comente: «Con datos de panel, efectos fijos es siempre mejor que MCO agrupado, y además permite medir el efecto del sexo sobre el salario».

### Pauta
- (1) Falso en la segunda parte e incierto en la primera.
- (2) Al restar la media de cada persona se elimina todo lo que no cambia en el tiempo: la heterogeneidad no observada, y también el sexo.
- (1) Conviene si esa heterogeneidad se correlaciona con las X; si no, efectos aleatorios es más eficiente (se decide con Hausman).
- (1) No corrige lo que sí cambia en el tiempo y no se observa.

### Error típico
Contestar «Verdadero» porque efectos fijos «controla más». Primero, buscar qué variable desaparece.
