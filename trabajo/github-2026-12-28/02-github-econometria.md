# Econometría, estadística y R: material de alumnos y ayudantes (revisado el 28-12-2026)

## Para partir (solo esto)
1. Logit/probit: página 08 de Gaarbra, tabla "When you see this" (H1). 15 minutos.
2. DiD por escrito: Albouy (H5) y la nota de recitación de MIT (H6), 6 páginas entre las dos.
3. Si el código bloquea: R Bootcamp de Nickols (H3).

Etiquetas: **ESCRITO** = enseña a redactar la interpretación. **CÓDIGO** = sirve a quien se traba con R. "Leído": qué parte abrí. Nada se clonó ni se ejecutó.

**Hueco importante:** no encontré ninguna guía de alumnos o ayudantes de universidades top dedicada a ACF/PACF, ARIMA y raíz unitaria. Lo que hay para series de tiempo es de fuera de la lista (H1, H18) o de un profesor (H7).

## A. Método explicado o material que muestra un método

### H1. Econometrics Concept Map (Gaarbra) · ESCRITO
- https://github.com/Gaarbra/econ125 · seudónimo "Gaarbra", dice ser alumno de Claremont McKenna (README; no está en la lista pedida y la identidad está **sin confirmar**) · último cambio 14-12-2026 · 0 estrellas · sin licencia visible. [método explicado]
- Pasos: parte de un hecho aceptado → **predecir** respuesta con dirección, tamaño y unidades antes de abrir la solución → **chequeo** en un caso cambiado → **diagnóstico** del error si fallas. Cada página trae una tabla "frase del enunciado → qué significa → qué hacer → error típico".
- Plantillas de redacción (página 13): prueba de hipótesis = H0/H1 → estadístico con números → distribución y gl → valor crítico o p → decisión en palabras. Coeficiente = dirección, tamaño, unidades y "manteniendo fijo lo demás". Antes de calcular: escribir "lo que me piden es ___, medido en ___".
- Sirve: Econometría II, [página 08 logit/probit](https://github.com/Gaarbra/econ125/blob/HEAD/topics/08-binary-response-models.md) (APE/PEA; chequeo: el efecto marginal nunca supera el coeficiente, máximo 0,25·β en logit y 0,4·β en probit) y [página 12](https://github.com/Gaarbra/econ125/blob/HEAD/topics/12-trends-persistence-spurious-regression.md) (tendencia, estacionalidad, Dickey-Fuller, errores HAC). No vi ARIMA ni identificación ACF/PACF.
- **Advertencia:** el README y la página 08 dicen usar exámenes de práctica del profesor y citan preguntas "F2024/F2025". No comprobé si el curso permite republicarlas. Conviene usar solo el formato y no copiar esos ítems.
- Leído: README, partes de 08, 12, 13 y 14.

### H2. Secciones de Stat 139, Will Nickols · ESCRITO
- https://github.com/WillNickols/Stat139 · Nickols, doctorando en Bioestadística de Harvard (https://willnickols.com/) y jefe de sección del curso (README) · secciones 2022 y 2023; último cambio 09-01-2024 · 3 estrellas · MIT. [material que muestra un método]
- Pasos: cada semana trae hoja sin resolver (`handout`) y resuelta (`solutions`, con Rmd). La respuesta de una prueba se escribe: hipótesis en palabras y símbolos → estadístico y gl → p → rechazo y conclusión en contexto (ejemplo en la [sección 3](https://github.com/WillNickols/Stat139/tree/HEAD/Fall%202023/section3)). La sección 9 pide elegir la extensión del modelo para cada escenario y decir por qué (errores robustos, AR, correlación por bloques).
- Sirve: inferencia y justificación escrita en Econometría II. Es estadística (modelos lineales), no logit ni DiD.
- Leído: README, partes de secciones 3, 9 y 10.

### H3. Stat 111 y R Bootcamp, Will Nickols · CÓDIGO
- https://github.com/WillNickols/Stat111 · mismo autor · secciones 2023 y 2024; último cambio 28-05-2024 · 3 estrellas · MIT. [material que muestra un método]
- [R Bootcamp (PDF, 10 págs.)](https://github.com/WillNickols/Stat111/blob/HEAD/Spring%202024/R%20Bootcamp/R%20Bootcamp%20Handout/Nickols_R_Bootcamp.pdf): parte desde R Markdown; alterna explicación corta, ejemplo y casilla "TODO" para escribir una línea propia; muestra cómo pedir ayuda con `?funcion` y la consola. Hay versión resuelta.
- El autor anota que reemplazó las preguntas de código porque no funcionaban bien en formato de sección (README).
- Sirve: primer paso para el bloqueo con código. Leído: README y comienzo del Bootcamp.

### H4. Notas de sección ARE 212, Ed Rubin y ayudantes anteriores · CÓDIGO
- https://edrub.in/ARE212/notes.html · repo https://github.com/edrubin/ARE212 · Rubin las escribió como ayudante (GSI) en UC Berkeley; la página habla de "previous GSIs" y la información del curso lista sus horas de oficina. Hoy es profesor en Oregon (https://edrub.in/) · 2017-2018; último cambio 27-04-2018 · 18 estrellas · sin licencia visible. [material que muestra un método]
- Pasos: 0 instalar R → 1 cargar datos → 2 matrices → 3 escribir tu propio MCO y simular → 4 FWL y variable omitida → 5 pruebas t y F → 7 GLS/WLS → 8 asintótica por simulación → 9-10 errores estándar (robustos, temporales, clusterizados) → 11 IV. Cada sección con PDF y script.
- Sirve: simulaciones y errores estándar para Econometría II. Nivel posgrado; no hay sección de logit (figura como pendiente en el TODO) ni de DiD en el índice.
- Linaje: versiones anteriores de otros ayudantes en https://github.com/pbaylis/ARE212 (3 estrellas; él mismo remite a las de Rubin), https://github.com/danhammer/ARE212 y https://github.com/kendonB/ARE212.
- Leído: índice y README; no el cuerpo de las secciones. Versiones de R antiguas.

### H5. Nota de ayudantía de diferencias en diferencias, David Albouy · ESCRITO
- https://eml.berkeley.edu/~webfac/saez/e131_s04/diff.pdf · Albouy como GSI de Econ 131, UC Berkeley (encabezado) · 2004 · 4 págs. · sin licencia. [método explicado]
- Pasos: define la ecuación Y = α + β·T + γ·t + δ·(T·t) + ε → traduce cada letra a una frase → muestra por qué fallan "antes/después" y "tratado/control" solos → construye la doble diferencia → cierra con cuándo el estimador falla.
- Sirve: Econometría II, DiD. Es la mejor plantilla breve para justificar por escrito. Leído: partes (inicio, índice de secciones y problemas).

### H6. Recitación 14.32 de MIT, James Berry · ESCRITO
- https://ocw.mit.edu/courses/14-32-econometrics-spring-2007/pages/recitations/ (PDF DiD: https://ocw.mit.edu/courses/14-32-econometrics-spring-2007/241402474de1ad9da3b97c1938788dd7_rec_4_13.pdf) · Berry, ayudante de recitación; publicado por MIT OCW "con permiso" · 2007 · licencia Creative Commons de OCW. [método explicado]
- Pasos: tabla 2x2 (estado × período, con diferencias en los márgenes) → enunciar el supuesto causal (misma tendencia sin intervención) → cómo revisarlo con tendencias previas → segundo ejemplo experimental. La misma página tiene notas de correlación serial, FGLS y heterocedasticidad, e IV.
- Sirve: Econometría II, DiD y series. Leído: nota de DiD (2 págs., parcial); las otras, solo el título.

### H7. Diapositivas EC 421, Ed Rubin (profesor, Oregon; fuera de la lista)
- https://github.com/edrubin/EC421W19 · 2019 · 14 estrellas · sin licencia visible. No es material de alumno; va porque cubre el hueco de series.
- Carpetas 07 series de tiempo, 08 autocorrelación, 09 no estacionariedad (estacionariedad, paseo aleatorio), 12 datos de panel; cada una en HTML, PDF y Rmd.
- Leído: parte de la 09. No vi prueba Dickey-Fuller en el texto extraído de esa lectura.

### H8. Apuntes de clase de Chamberlain, Paul Goldsmith-Pinkham
- https://github.com/paulgp/GaryChamberlainLectureNotes · notas tomadas cuando era doctorando en Harvard (README); hoy el autor enseña en Yale · curso de 2010, último cambio 27-05-2021 · 312 estrellas · sin licencia comprobada. [solo apuntes]
- El autor explica cómo se encadenan las clases (1-3 marco, 6-9 inferencia) y que las últimas son problemas de repaso.
- Sirve poco antes de la PEP: nivel doctorado. Leído: README.

## B. Hojas de fórmulas y apuntes

### H9. Probability Cheatsheet (Harvard Stat 110)
- https://github.com/wzchen/probability_cheatsheet · William Chen, ex ayudante de Stat 110, con el profesor Blitzstein (README y PDF) · v2.0, 2015 · 3,2 mil estrellas · CC BY-NC-SA 4.0. [solo apuntes]
- 10 páginas: conteo, distribuciones, momentos. Base para logit (Bernoulli, normal); no es econometría. Leído: README y portada del PDF.

### H10. Statistics Cheatsheet CME 106 (Stanford)
- https://stanford.edu/~shervine/teaching/cme-106/cheatsheet-statistics · repo https://github.com/shervinea/stanford-cme-106-probability-and-statistics · Shervine Amidi (perfil: École Centrale Paris y Stanford) con Afshine Amidi · licencia 2018 · 901 estrellas · MIT. [solo apuntes]
- Estimación, intervalos, pruebas, regresión simple, en cajas cortas. Repaso de 10 minutos de inferencia. Leído: partes.

### H11. Cheatsheet de examen integrador, Jesper Bojeryd (UCLA)
- https://github.com/bojeryd91/Cheatsheet-Econometrics-comprehensive-exam · doctorado en UCLA (perfil; correo ucla.edu en el PDF) · 2019, último cambio 2021 · 1 estrella · sin licencia visible. [solo apuntes]
- 7 páginas de distribuciones y teoría, nivel doctorado. Sirve como ejemplo de hoja densa hecha por el propio alumno, poco como estudio. Leído: primera página.

### H12. Stat 139, sección semanal de rickystruong (Harvard)
- https://github.com/rickystruong/stat139-teaching · repositorio de ayudantía (README: "my teaching material"; la afiliación personal no sale en el perfil: **sin confirmar**) · otoño 2026, último cambio 08-10-2026 · 0 estrellas · sin licencia. [material que muestra un método]
- Formato: idea → definiciones → ejercicios; el `.tex` permite generar versión sin solución (`\solutionsfalse`), útil para intentar primero. Regresión múltiple con interpretación de coeficientes. No sé si el curso permite redistribuir las soluciones; usar con esa reserva. Leído: partes de la sección 5.

### H13. Secciones de Stat 139 (R), reaganmozer
- https://github.com/reaganmozer/Stat139 · código y datos por sección; afiliación y rol **sin confirmar** · último cambio 25-02-2020 · 1 estrella · sin licencia visible. [solo código] Leído: listado.

### H14. Apuntes de Econ 140, izzyweiss (UC Berkeley)
- https://github.com/izzyweiss/econ140LiSP24 · perfil: "UC Berkeley Economics" · primavera 2024 · 0 estrellas · sin licencia visible. [solo apuntes]
- Scripts de R por clase (simular datos, MCO, graficar). Ejemplo de estudiar simulando; sin explicación escrita. Leído: listado y comienzo de un script.

## C. Fuera de la lista pedida o no alumnos (útiles igual)

### H15. Hojas de econometría y series de Marcelo Moreno (Universidad Rey Juan Carlos, España)
- https://github.com/marcelomijas/econometrics-cheatsheet · último cambio 05-11-2026 · 179 estrellas · CC BY 4.0. [solo apuntes]
- [Series de tiempo, 3 págs.](https://github.com/marcelomijas/econometrics-cheatsheet/blob/HEAD/time-series-cheatsheet/time-series-cheatsheet-en.pdf): patrones ACF/PACF (AR(p): ACF decae y PACF corta en p; ARMA: ambas decaen; ACF que no decae = no estacionaria en media), estacionariedad, pruebas formales. **Es lo más directo que hallé para ACF/PACF.** Hay versión en español según el proyecto (no la abrí). Leído: partes.

### H16. Notas de laboratorio EC 421, CMLennon (Oregon) · CÓDIGO
- https://github.com/CMLennon/421-Lab-Notes · doctorando en economía de Oregon (perfil) · curso 2019 · 1 estrella · sin licencia visible. [material que muestra un método] Laboratorios desde objetos y funciones hasta repaso final. Leído: README.

### H17. Apuntes MITx 14.310x (curso en línea, no alumnos regulares de MIT)
- https://github.com/sylvaticus/14_310x_ClassNotes (11 módulos, 3 estrellas, 2023) y https://github.com/James-SR/MITx-14.310x (módulos 1-4, 2018) · sin licencia visible. [solo apuntes] Leído: README y listados.

### H18. Library of Statistical Techniques (LOST) · CÓDIGO
- https://lost-stats.github.io/Model_Estimation/GLS/logit_model.html · sitio comunitario, no de alumnos verificados · activo (14-12-2026) · GPL-2.0.
- "Keep in Mind" + código en varios lenguajes: el coeficiente logit no es efecto marginal; aproximación rápida β/4. Tiene además páginas de DiD, event study y efectos fijos. Leído: página logit y menú.

## D. Los 5 mejores
1. **H1 Gaarbra**: único con método completo (predecir, chequear, diagnosticar) y plantillas de redacción, en los temas de la PEP. Con la reserva de identidad y de las preguntas de examen.
2. **H5 Albouy**: en 4 páginas muestra cómo pasar de la ecuación DiD a frases.
3. **H6 Berry (MIT)**: tabla 2x2 y supuesto de tendencias; publicado con permiso.
4. **H2/H3 Nickols**: ayudante identificado, licencia MIT, hoja para intentar y luego comparar; Bootcamp para arrancar en R.
5. **H4 ARE 212**: la mejor ruta de código paso a paso (aunque de posgrado).

Para el hueco de ACF/PACF: H15.

## E. Patrones en 3 o más fuentes independientes
- **Versión sin resolver primero, solución después** (H1, H2, H3, H12). Encaja con el bloqueo para empezar: el primer paso es escribir un intento.
- **Secciones cortas, una por semana o por tema, con su propio ejemplo** (H2, H4, H6, H12, H16).
- **Cada coeficiente se traduce a una frase antes de seguir** (H1, H5, H12, H18).
- **Aprender el estimador simulando o escribiéndolo en R** (H1 con gráficos simulados, H4, H14).
- **Declarar el supuesto que hace válida la conclusión y cuándo falla** (H1, H5, H6).

Aplicación mínima que se desprende (síntesis mía, no probada por ninguna fuente): para cada salida de regresión escribir tres líneas, "me piden ___ en ___", "el número dice ___ (dirección, tamaño, unidades)", "vale si ___".

Ninguna de estas fuentes aporta evidencia de que su método mejore notas.

## F. No comprobado y búsquedas sin resultado
- Notas de Grace McCormack (Harvard Kennedy School), https://scholar.harvard.edu/files/gracemccormack/files/econometricsnotes.pdf: aparecen en buscadores con sección de logit/probit, pero el sitio respondió 403. No leídas.
- Sin hallazgos útiles para: secciones de Harvard Gov 2000/2002 o Gov 51; precepts de Princeton o secciones de Yale de pregrado; Stanford ECON 102B, Princeton ECO 312, Chicago ECON 21020; TA sessions de Columbia, NYU, UCLA, Michigan o Northwestern; guías de "cómo redactar la interpretación" de GSI de Berkeley o Yale; guía de estudiante para Stat 153 (Berkeley) o series de tiempo en Duke (solo aparecen tareas y proyectos).
- Repositorios de tareas resueltas de Stat 153 (nickglai, ohjooho, bryanpac) omitidos: pueden ser soluciones que el curso no permite compartir.
- La API de GitHub sin cuenta se agotó varias veces: algunas búsquedas de repositorios quedaron sin ejecutar (cheatsheet causal, "14.32 recitation", marginal effects, UCLA econ 103).
- Las licencias marcadas "sin licencia visible" se leyeron de la página del repo; no revisé archivo por archivo.
- No abrí los videos ni ejecuté código, así que no sé si los scripts antiguos corren en R actual.
