# Ronda 2 · temas sin material: series de tiempo, crecimiento, oligopolio (28-12-2026)

Fecha de consulta: 28-12-2026. Casi nada es repositorio con estrellas: son páginas de curso. «Parte leída» = texto bajado y revisado por tramos, no entero. Las copias entre comillas salen de ese texto. Las fórmulas pierden símbolos al extraer el PDF: verificar en el original antes de copiarlas.

**Para partir (solo una cosa por ramo)**
- Econometría II: cuestionario 1 de Michigan, pregunta Q4-01 (A1).
- Macro II: preguntas de efecto escala de MIT 14.06 (B1).
- Micro II: problema 2 de MIT 14.20 (C1).

## A. Series de tiempo (Econometría II)

### A1. Cuestionario 1 con soluciones razonadas · STATS/DATASCI 531 · el mejor para escribir
- https://ionides.github.io/531w25/quiz/quiz1-sol.pdf (curso: https://ionides.github.io/531w25/)
- Edward L. Ionides, U. of Michigan, profesor (la página lo nombra). Invierno 2025. Licencia: CC0 (archivo LICENSE del sitio). [material que muestra un método]. Parte leída.
- Qué hace: alternativas con la instrucción «circle one letter answer and provide some supporting reasoning». La solución dice por qué vale una y por qué no las otras. Temas: raíz unitaria, ARMA, diagnóstico (ACF, QQ-plot).
- Sirve: Q1 (diferenciar o modelar tendencia; qué prueba y qué no prueba el ADF) y Q4 (leer ACF). Saltar Q5 (frecuencia).
- Cómo justifica: hipótesis nula y alternativa, qué deja fuera el test y por qué eso importa con estos datos. «The ADF test has a null hypothesis of a unit root linear model and an alternative of a stationary linear model, so neither of these describes a nonlinear trend.» Sobre una ACF: «The usual interpretation of the sample ACF assumes that variance and covariance depend only on lag [...] but the plot does not check this.»
- El mismo sitio publica cuestionario 2 con solución y soluciones de tareas 1–7 (enlaces vistos en la portada, no abiertos). Usa R y es de máster: tomar solo Q1 y Q4.

### A2. Comentarios de revisión sobre informes de alumnos (errores de redacción reales)
- https://ionides.github.io/531w24/midterm_project/ · ejemplos: https://ionides.github.io/531w24/midterm_project/project03/comments.html y .../project06/comments.html
- Informes de alumnos de Michigan publicados de forma anónima por el curso, con comentarios de revisión («Strengths / Points for consideration»). Invierno 2024. La portada de la versión 2025 declara CC; en 2024 no revisé licencia. [material que muestra un método]. Leídos 2 comentarios.
- Sirve: lista de frases que bajan nota. Ejemplo: «Having made this test, and not rejected the null, why do you proceed to remove a trend? According to the ADF model, one should take a difference instead.» Otros: comparar coeficientes con unidades distintas; dar lectura causal; decir que los residuos son «casi normales» con colas largas; no decir cuál es la nula del KPSS.
- Uso: escribir la interpretación propia de un gráfico y revisarla contra esos cuatro.

### A3. Reglas para identificar ARIMA · Duke
- https://people.duke.edu/~rnau/arimrule.htm y https://people.duke.edu/~rnau/411arim2.htm (orden de diferenciación)
- Bob Nau, Duke (notas de su curso; la página lo identifica). Metadatos de 2014. Sin licencia declarada en lo leído. [método explicado]. Leída la página de reglas; la otra por partes.
- Pasos: primero cuántas diferencias (ACF positiva hasta muchos rezagos: diferenciar; lag 1 en -0,5 o menos: posible sobrediferenciación), luego AR según dónde corta la PACF y MA según dónde corta la ACF. «BEWARE OF OVERDIFFERENCING.»
- Sirve: plantilla de respuesta «observo X en ACF/PACF, por la regla Y propongo Z». Son reglas prácticas, no un test.

### A4. Recitaciones MIT 14.384 (solo si falta teoría)
- https://ocw.mit.edu/courses/14-384-time-series-analysis-fall-2013/pages/recitations/
- MIT OCW, otoño 2013, posgrado. CC BY-NC-SA 4.0. [solo apuntes]. Leí el índice, no los PDF. Nivel muy sobre la PEP.

## B. Crecimiento (Macro II)

### B1. Pauta de tarea con respuestas en prosa · MIT 14.06 · el mejor de crecimiento
- https://web.mit.edu/14.06/www/ps_4_sols.pdf
- Prof. Marios Angeletos, TA José Tessada (portada). Primavera 2005. Sin licencia declarada. [material que muestra un método]. Parte leída.
- Modelo de variedades (línea Romer). La pregunta 2 es escrita: por qué hay efecto escala, «would you use a country's population as the variable to measure L? Explain», y cómo quitarlo.
- Cómo justifica: mecanismo en cadena (tamaño → demanda → ganancias → I+D → ideas), luego dónde falla la medida y por qué. La respuesta 3 descarta una vía falsa antes de dar la buena: «without (monopoly) rents there is not incentive to create new blueprints.»

### B2. Tarea 3 de MIT 14.05 (preguntas, sin pauta)
- https://ocw.mit.edu/courses/14-05-intermediate-macroeconomics-fall-2025/mit14_05_f25_pset3.pdf
- MIT OCW, otoño 2025, intermedio. Licencia OCW (no la vi en el PDF). [material]. Parte leída.
- Ejercicio 1: patentes y Bertrand; termina en «explain a key benefit and a key cost of IPR» y pide describir otros dos mecanismos. Ejercicio 2: cambio técnico dirigido (probablemente fuera de tu PEP).
- Sirve: práctica con forma de prueba. Puente con Micro II.

### B3. Diapositivas 14.05: progreso técnico endógeno y destrucción creativa
- https://ocw.mit.edu/courses/14-05-intermediate-macroeconomics-fall-2025/mit14_05_f25_lecture11.pdf
- Christian Wolf, MIT (portada). Otoño 2025. [solo apuntes]. Parte leída.
- Sirve: argumento corto a dos lados (externalidad de conocimiento contra robo de negocio: ¿muy poca o demasiada investigación?). Nombra a Schumpeter y Aghion-Howitt. «Creative destruction generates a business stealing effect.»

### B4. Romer: diapositivas EC502 (fuera de la lista: Boston University)
- https://masaofukui.github.io/EC502_2026_topic3.pdf
- Masao Fukui; afiliación a BU sin confirmar en lo que leí. 2026. Sin licencia declarada. [solo apuntes]. Parte leída.
- Sirve: Romer con población creciente contrastado con datos («Are ideas getting harder to find?»), con preguntas «Why?» entre láminas. Útil para escribir la crítica del efecto escala.

### B5. Recitación 4 de 14.452: modelo schumpeteriano resuelto
- https://ocw.mit.edu/courses/14-452-economic-growth-fall-2016/be89c59ea4e926ad3514fa75c616baa7_MIT14_452F16_rec4.pdf
- Ludwig Straub, MIT (portada; la tarea se menciona como del curso). Diciembre 2016, doctorado. [material que muestra un método]. Parte leída.
- Sirve solo como orden de resolución: estado, producción, ganancias, libre entrada, Euler. Matemática muy sobre tu nivel.

**Vacío:** no encontré material de curso sobre **transferencia de tecnología / distancia a la frontera** con preguntas resueltas. Salieron solo artículos. El libro de Jones tiene el problema, pero las copias halladas son PDF de terceros y no las enlazo. Fuente probable: el apunte o ayudantía del propio ramo.

## C. Oligopolio, colusión, juegos repetidos (Micro II)

### C1. Pauta de cárteles · MIT 14.20
- https://ocw.mit.edu/courses/14-20-industrial-organization-and-public-policy-spring-2003/2d561c393f46723ea22288416b2da5fa_ps2_sol.pdf (índice: .../pages/assignments/, con recitaciones «Dynamic Games» y «Cartels»)
- MIT OCW, primavera 2003. CC BY-NC-SA 4.0 (índice). [material que muestra un método]. Parte leída.
- Pasos: beneficio de cooperar, de desviarse y de castigo; comparar valores presentes; despejar el factor de descuento. Repite con rezago de detección de 2 periodos (el umbral sube de 0,5294 a 0,7276) y con Bertrand.
- Sirve: esqueleto de la respuesta. Dice poco en palabras: agregar una frase económica por paso.

### C2. Sección de GSI: grim trigger paso a paso · Berkeley
- http://www.annemeng.com/uploads/5/6/6/6/56666335/section.9.handout.pdf
- Anne Meng, GSI en UC Berkeley: su página (http://www.annemeng.com/teaching.html) lista el curso y el premio «Outstanding Graduate Student Instructor», 2012-2013. Nota del 12-11-2013, Econ 110/PoliSci 135. Sin licencia. [método explicado]. Parte leída.
- Sirve: la condición en una frase, lista para copiar la estructura: «The left-hand side is the future benefit of staying in the cooperative regime over the punishment regime, discounted over time. The right-hand side is the present benefit of defecting over cooperating.»

### C3. Verdadero/falso/incierto con explicación · MIT 14.01SC
- https://www.ocw.mit.edu/courses/14-01sc-principles-of-microeconomics-fall-2011/79c9a31ed42fe706207db77fe0e4b8df_MIT14_01SCF11_soln07.pdf
- MIT OCW, 2011. Licencia OCW. [material que muestra un método]. Parte leída.
- «No credit will be given without an explanation». La respuesta sobre el cártel: incentivo individual a producir más de la mitad del monopolio, por lo tanto «such an agreement cannot be sustained without some sort of enforcement.»
- Patrón: veredicto, incentivo, consecuencia. Tres frases.

### C4. Cournot y cártel con «intuición económica» · MIT 14.01
- https://live.ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2023/mit14_01_f23_pset5sol.pdf
- MIT OCW, otoño 2023. Licencia OCW. [material]. Parte leída.
- V/F «Explain your answers» y caso OPEP: cantidad, precio, desviarse o cumplir. Las explicaciones son de una o dos líneas: piso, no modelo de redacción completa.

### C5. Open Yale Courses, ECON 159, clases 21–22 · Ben Polak
- https://oyc.yale.edu/economics/econ-159/lecture-22 (video, audio y transcripción)
- Yale, grabado en otoño 2007. Términos de uso no comercial (https://oyc.yale.edu/terms; licencia exacta no comprobada). [método explicado]. Leída la descripción y el inicio de la transcripción.
- Sirve: por qué la amenaza debe ser creíble (equilibrio perfecto en subjuegos) y el castigo de un periodo frente al grim trigger.

### C6. Recitación 10 de MIT 14.15J: repetido infinito contra finito
- https://ocw.mit.edu/courses/14-15j-networks-spring-2018/pages/lecture-and-recitation-notes/recitation-10-notes/
- MIT OCW, primavera 2018, pregrado. Autor de la nota no identificado. [material]. Parte leída.
- Sirve: pregunta, estrategia, verificación de no desviarse; ejemplos de cártel de lisina y Unilever/P&G.

### C7. Qué facilita la colusión · Caltech EC 105
- http://www.its.caltech.edu/~mshum/ec105/matt5.pdf
- Matt Shum (URL y pie de lámina), Caltech. Año no visto. Sin licencia. [solo apuntes]. Parte leída.
- Sirve: para «discuta qué industrias coluden más»: capacidad flexible, monitoreo, incertidumbre de demanda, homogeneidad del producto.

## Búsquedas sin resultado útil
- Repositorios o páginas de alumnos de ECON 104/144 (UCLA, Berkeley) con tareas de series: nada verificable. Un informe en RPubs de «Econ 144» no dice la universidad; no lo incluyo.
- Ayudantías de crecimiento en github.io con pauta Romer/Schumpeter.
- Handouts de colusión de Harvard, Yale o Princeton.
- DeLong (Berkeley) tiene repos de Econ 135, pero es historia del crecimiento con notebooks; no revisados en detalle.

## Los 5 mejores
1. A1, cuestionario de Michigan: muestra por qué cada alternativa falla, que es justo lo que se te cae al justificar.
2. C2, sección de Meng: la condición de colusión dicha en palabras.
3. B1, pauta 14.06: respuestas en prosa sobre Romer con mecanismo completo.
4. A2, comentarios de revisión: errores de redacción concretos al interpretar series.
5. C1, pauta 14.20: procedimiento completo de cártel con dos variantes.

## Patrones en 3 o más fuentes
- **Veredicto primero, luego el porqué** (A1, C3, C4, B1).
- **Nombrar el supuesto o la hipótesis nula antes de concluir** (A1, A2, C1).
- **Colusión = comparar ganancia inmediata de desviarse con pérdida futura del castigo** (C1, C2, C6).
- **La explicación es parte del puntaje y se pide en el enunciado** (A1, C3, C4).

Plantilla de 3 líneas que sale de esto (síntesis mía, no está en ninguna fuente): 1) Respuesta. 2) Porque [supuesto o nula] + [mecanismo o incentivo]. 3) Por lo tanto [consecuencia]; no permite concluir [límite].

## No comprobado
- MIT 14.12 (pauta 4 de colusión y capítulo 13 sobre cárteles implícitos): aparecen en el buscador, pero los enlaces dieron 404.
- MIT 14.01 otoño 2018, pauta 6: 404.
- Cuestionario 2 y soluciones de tareas de Michigan: enlazados, no abiertos.
- Ningún hallazgo tiene evidencia de que mejore notas; son materiales, no estudios.
- No revisé las políticas de integridad de cada curso. Todo lo citado está publicado por el propio curso, profesor o ayudante.
- Quedan 16 hallazgos (no 20): preferí no rellenar.
