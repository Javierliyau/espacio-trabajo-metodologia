# A. Métodos para mejorar el motor de predicción de pruebas (22-12-2026)

Lectura: **[E]** = texto descargado y leídos extractos (no íntegro); **[R]** = solo resumen o fragmento de búsqueda. "No verificado" = no lo comprobé en la fuente.

## 1. Predicción de preguntas de examen

**No encontré** (inglés y chino; no prueba que no exista) ningún estudio revisado por pares que prediga con ML/LLM qué temas caerán y compare contra una línea base. Lo hallado sobre Gaokao, JEE, NEET y UPSC trata de LLMs que *responden* exámenes o de páginas comerciales de ponderaciones. Cifras como "86 %" o "85 %" de analizadores de pruebas pasadas miden clasificación o son publicidad, no pronóstico.

**F1. Holmes, Khan, Zanini, Black (Ofqual, dic. 2020), Predicting predictability, Ofqual/20/6872.** https://dera.ioe.ac.uk/37132/1/6714_1_predicting_predictability_fullreport.pdf [E]
- Profesores predijeron pruebas de historia, gobierno y política y psicología; el traslape con la prueba real fue en general de 40-50 % (una de gobierno cerca de 60 %). La predicción fue algo más precisa para el programa que los profesores *no* enseñaban.
- Comentarios codificados que citan "preguntas de pruebas pasadas": 38,5 % (gobierno), 46,7 % (historia), 34,5 % (psicología); "especificación": 14,4 / 13,3 / 13,4 %.
- Motor: referencia realista del techo humano (otro sistema y otra métrica, no comparable directamente). Pruebas pasadas y estructura del programa son las señales que la gente más usa.

**F2. Baird, Hopfenbeck, Elwood, Caro, Ahmed (2014), Predictability in the Irish Leaving Certificate, OUCEA/14/1.** URL no registrada. [E]
- Ninguna materia resultó muy problemáticamente predecible; algo en economía, francés y DCG. Quienes creían poder omitir temas rindieron significativamente peor en inglés y biología.
- Motor: la salida debe ser una prioridad de estudio, no una lista de temas omitibles.

**F3. Li et al. (ACM TOIS 2023), A Next Basket Recommendation Reality Check.** https://arxiv.org/pdf/2109.14233 [R]
- Analogía (qué ítems reaparecen): los métodos profundos a menudo pierden contra líneas base de frecuencia; ninguno gana siempre.
- Motor: frecuencia y recencia como campeón obligatorio.

## 2. Pocos datos

**F4. Gelman, Jakulin, Pittau, Su (2008), Ann. Appl. Stat. 2(4):1360-1383.** https://arxiv.org/pdf/0901.4011 [E]
- Predictores no binarios a media 0 y desviación 0,5; prior Cauchy(0; 2,5) (intercepto, escala 10). Supera a priors gaussiano y laplaciano en validación cruzada sobre un corpus. En ese corpus la escala 0,75 fue la mejor en promedio; 2,5 es el valor conservador y el óptimo varía por datos.
- Motor: si se aprenden pesos, usar escala fuerte (0,5-1) y elegirla a priori.

**F5. Puhr et al. (2017), Stat. Med. 36:2302-2317.** https://arxiv.org/abs/2101.07620 [R]
- Firth sesga la probabilidad media hacia 1/2 (infla eventos raros); FLIC (reajustar intercepto) y FLAC lo corrigen.
- Motor: no usar Firth sin esa corrección.

**F6. Wang, Hyndman, Li, Kang (2022), Forecast combinations: an over 50-year review.** https://arxiv.org/abs/2205.04216 [E]
- El promedio simple suele ganar a pesos sofisticados por el error de estimarlos; con historia corta, promedio simple, recortado o pesos sin covarianzas. Extremizar no siempre conviene en binarios (cita a Lichtendahl et al. 2022).
- Motor: no estimar pesos de ensamble con 25 pruebas.

**F7. Yao, Vehtari, Simpson, Gelman (2018), Bayesian Analysis.** https://arxiv.org/abs/1704.02030 [E]
- Recomienda stacking de distribuciones predictivas (BB-pseudo-BMA+ como alternativa barata); BMA falla cuando ningún modelo es el verdadero; la ponderación LOO es inestable con muestra chica.
- Motor: stacking solo como retador.

**F8. Riley et al. (2020), BMJ 368:m441.** [R]
- Reemplaza la regla de 10 eventos por parámetro con criterios de tamaño muestral (contracción objetivo >= 0,9). La advertencia de Van Calster (2020) de que la contracción no garantiza mejora: **no verificada**.

## 3. Agregación de juicios y LLMs

**F9. Baron, Mellers, Tetlock, Stone, Ungar (2014), Decision Analysis 11(2):133-145.** https://faculty.wharton.upenn.edu/wp-content/uploads/2015/07/2015---two-reasons-to-make-aggregated-probability-forecasts_1.pdf [E]
- t(p) = p^a/(p^a+(1-p)^a). En 80 preguntas, error leave-one-out, el Brier del promedio baja de .187 a .148 (expertos altos, a=2,43) y de .196 a .139 (bajos, a=3,08).
- Motor: aplica a promedios de fuentes con información distinta. Esas cifras no se trasladan; a se estima.

**F10. Satopää, Pemantle, Ungar, Modeling probability forecasts via information diversity.** https://economics.sas.upenn.edu/sites/default/files/filevault/event_papers/Satopaa_ungar.pdf [E]
- Brier: promedio .132, promedio de log-odds .128, agregador de información parcial .123. Cuánto extremizar depende del traslape de información.
- Motor: promediar en log-odds; fuentes muy correlacionadas casi no se extremizan.

**F11. Alur et al. (2025), AIA Forecaster.** https://arxiv.org/abs/2511.07678 [E]
- Brier: una corrida .1182; media de 10 .1140; recortada .1142; mediana .1138; rendimientos decrecientes pasadas unas pocas. Platt fijo .1076, extremización con d=raíz(3) .1085, sin ajuste cerca de .112. Los LLM se quedan cerca de 0,5. Ensamble con mercado: .106 contra .111 del mercado solo.
- Motor: pocas corridas y mediana; una fuente peor puede sumar si es distinta.

**F12. Halawi et al. (2024).** https://arxiv.org/abs/2402.18563 [E]
- Mejor LLM solo .208; su sistema .179; multitud .149; combinación multitud:sistema 4:1, .146. Recortada .1649, mediana .1651, media .1656, sin ensamble .1676.
- Motor: el ensamble aporta poco si las corridas se parecen.

**F13. Schoenegger et al. (2024), Wisdom of the silicon crowd.** https://arxiv.org/abs/2402.19379 [E]
- 12 LLMs, 31 preguntas: mediana .20 (azar .25, p=.026), humanos .19 (diferencia no significativa, poca potencia). Sesgo de asentimiento: media pronosticada 57,35 % con resoluciones casi balanceadas.
- Motor: corregir el nivel con la restricción de suma.

**F14. Karger et al. (ICLR 2025), ForecastBench.** https://arxiv.org/abs/2409.19839 [E]
- Superpronosticadores .096, público .121, mejor LLM .122 (p<.001 contra superpronosticadores).
- Motor: el juicio LLM es una señal, no un oráculo. Cifras de sucesos mundiales, no de pruebas.

**F15. Zhu, Griffiths (2024), Incoherent probability judgments in LLMs.** https://arxiv.org/abs/2401.16646 [R]
- Violan identidades de probabilidad, como los humanos. **No hallé evidencia** sobre si pedir listas exhaustivas de candidatos con probabilidad mejora frente a uno por uno.

## 4. Calibración

**F16. Kull, Silva Filho, Flach (AISTATS 2017), Beta calibration.** https://proceedings.mlr.press/v54/kull17a/kull17a.pdf [E]
- logit(p') = a·ln p - b·ln(1-p) + c. En 41 conjuntos nunca fue significativamente peor que Platt y fue mejor con Naive Bayes y AdaBoost. Platt no contiene la identidad y puede empeorar.
- Motor: tres parámetros, solo con más datos.

**F17. Niculescu-Mizil, Caruana, Obtaining calibrated probabilities from boosting.** https://arxiv.org/pdf/1207.1403 [R]
- Platt supera a isotónica con menos de unos 2000 casos.
- No verifiqué ningún mínimo muestral para temperature scaling. Juicio propio: sin isotónica; un parámetro contraído hacia la identidad. Los candidatos de una misma prueba no son independientes, así que el n efectivo está cerca de 25.

## 5. Comparación secuencial

**F18. Henzi, Ziegel (2022), Biometrika 109:647.** https://arxiv.org/abs/2103.08402 [E]
- E(y) = 1 + λ·[S(p,y)-S(q,y)] / |S(p,1{p>q}) - S(q,1{p>q})|, λ en (0,1]. El producto en el tiempo (horizonte 1) es válido con parada opcional. Nula fuerte: p no es peor que q en *cada* paso.

**F19. Choe, Ramdas, Comparing sequential forecasters.** https://arxiv.org/abs/2110.00115 [E]
- Nula débil (diferencia media): E_t(λ) = exp{λ·Σδ_i - ψ(λ)·V_t}, ψ(λ) = c^-2·(-ln(1-cλ) - cλ), V_t = Σ(δ_i-γ_i)^2, γ predecible, λ en [0,1/c), diferencias acotadas (|δ_i| <= c/2 en el teorema). Es más débil como evidencia que H-Z, a cambio de una nula menos exigente.

**F20. Waudby-Smith, Ramdas, Estimating means of bounded random variables by betting.** https://arxiv.org/abs/2010.09686 [E]
- Para X en [0,1] y media m: K+ = Π(1+λ_i(m)(X_i-m)), cubierta con K-; λ_t = sqrt(2 ln(2/α) / (σ²_{t-1}·t·ln(t+1))), truncado en c/m (c = 1/2 o 3/4).

**F21. Simulaciones propias (datos sintéticos, pruebas i.i.d.; no son evidencia empírica).** T=25, revisión desde t=8, una mirada por prueba nueva.

| Regla (modelos igual de buenos = falsos positivos) | Falsos positivos | Potencia, cambio chico / grande |
|---|---|---|
| IC 90 % revisado cada vez (actual) | 21,6 % | 99,6 / 89,9 % |
| IC 99 % cada vez | 8,8 % | 97,4 / 69,8 % |
| Tres miradas fijas (12, 18, 25), 2 % unilateral | 6,8 % | 98,3 / 73,5 % |
| Una mirada en t=25, IC 90 % | 6,7 % | 99,4 / 80,2 % |
| e-proceso, umbral 10 | 0,0 % | 74,6 / 17,3 % |

El nominal de la compuerta actual es 5 % unilateral. La potencia del e-proceso cae cuando los modelos divergen mucho, porque la cota crece.

## 6. Número fijo de preguntas y ranking

**F22. Chen, Liu (1997), Statistica Sinica 7:875-892.** [R]
- Bernoulli condicional: Bernoullis independientes condicionadas a suma n, pesos w_i = p_i/(1-p_i). Las fórmulas de abajo son estándar, escritas por mí.

## Recomendaciones ordenadas por valor esperado / costo

**1. Arreglar la compuerta (costo bajo, valor alto).**
- Evaluar solo cuando llega una prueba nueva y en miradas prefijadas (12, 18, 25; luego cada 6), con 2 % unilateral. Reajustar el plan si crecen los datos: el 6,8 % vale solo para la simulación.
- Fijar el retador antes de ver el resultado y guardar un registro sombra de p y q. Con K retadores, exigir K veces el umbral.
- Medidor opcional válido en cualquier momento (construcción propia a partir de H-Z), con una prueba como unidad, m candidatos, p campeón, q retador:

      d_t = (1/m) Σ [(q_i-y_i)² - (p_i-y_i)²]
      c_t = (1/m) Σ |p_i-q_i| · max(p_i+q_i, 2-p_i-q_i)     (se calcula antes del resultado; |d_t| <= c_t)
      x_t = -d_t/c_t   (0 si c_t=0)
      E_t = promedio sobre λ en {.1,.25,.5,.75,.95} de Π_{s<=t} (1 + λ·x_s)
      Promover si E_t >= 1/α

  Bajo H0 (E[d_t | pasado] >= 0 en cada t), por Ville, P(promover alguna vez) <= α. Contrasta una diferencia normalizada (pondera 1/c_t), no el Brier medio. Es muy conservador con n=25: usarlo como evidencia mostrada, no como única puerta. No usar una cota constante de peor caso (potencia casi nula en mi simulación).

**2. Línea base obligatoria (bajo).** Frecuencia y recencia con el Dirichlet jerárquico; cada señal o modelo debe ganarle en walk-forward.

**3. Imponer la suma (bajo-medio).** Si caen n temas:

      w_i = p_i/(1-p_i);   e_k(i) = e_k(i-1) + w_i · e_{k-1}(i-1)
      π_i = w_i · e_{n-1}(w sin i) / e_n(w)

  Aproximación barata: hallar b por bisección tal que Σ sig(logit p_i + b) = n. Si n es incierto, mezclar π sobre la distribución histórica de n. Tomar n de las plantillas; el Monte Carlo actual quizá ya lo cumpla (verificar Σπ_i = n).

**4. Ensamble sin pesos aprendidos (medio).** logit p = promedio (o mediana) de los logit de: línea base, modelo de señales y mediana de 3-10 juicios LLM o humanos; después aplicar la recomendación 3. Recortar p a [0,01; 0,99]. Entra como retador.

**5. Pesos aprendidos con prior fuerte (medio).** Logística penalizada con predictores a desviación 0,5 y prior centrado en los pesos manuales actuales, no en 0 (adaptación propia):

      minimizar  -Σ log-verosimilitud + Σ_j ln(1 + ((β_j-β_j^manual)/s)²),   s entre 0,25 y 0,75

  Contraer por ramo y profesor. Si se usa Firth, reajustar el intercepto.

**6. Calibración de un parámetro (bajo).** logit p' = a·logit p + b(n), con a contraído a 1 (por ejemplo penalización (ln a)²/(2·0,25²)) y b fijado por la suma. a>1 solo si el walk-forward muestra subconfianza. Sin isotónica.

**7. Métricas que sirven para estudiar (bajo).**
- recall@N ponderado = puntos de la prueba real en los N temas elegidos / puntos totales.
- NDCG@N = DCG/IDCG, DCG = Σ rel_r / log2(r+1).
- Ordenar por E[puntos_i] = π_i · E[puntos | cae] (razonamiento propio). Para estudiar, mejor puntos esperados por hora. Mantener Brier o log como criterio de promoción y el resto como informativo.

**8. Expectativas y experimentos (cero).** No prometer alta exactitud (profesores: 40-50 % de traslape, F1). Probar internamente si la lista exhaustiva de candidatos mejora al juicio tema por tema, con la recomendación 1 como árbitro.

**Orden sugerido:** 1, 2, 3 y 7 primero; 4 y 6 como retadores; 5 cuando haya más pruebas.
