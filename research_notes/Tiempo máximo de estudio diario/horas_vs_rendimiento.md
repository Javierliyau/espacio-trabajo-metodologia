# Horas de estudio (y de trabajo) vs rendimiento: evidencia empírica y techo diario

Nota para el redactor: usuario final = estudiante de economía en Chile, en semana de varias pruebas. Las cifras que sigue se marcan como **[causal]** (IV, experimento, diferencias en diferencias, panel con variación exógena) o **[correlacional]** (encuestas, autorreporte, corte transversal).

---

## 1. Tiempo de estudio vs notas en universitarios: ¿débil, lineal o cóncavo? ¿Por qué pesa más la calidad?

### Takeaway
En datos correlacionales la relación horas→notas es débil o nula (OLS ≈ 0), pero eso se debe sobre todo a sesgos (los más hábiles estudian menos, los que van mal estudian más para no hundirse). Cuando se aísla una variación exógena de horas (Stinebrickner, Berea), una hora diaria más de estudio, partiendo de unas 3 h/día, sube el GPA del primer semestre en ~0,36 puntos (sobre 4): un efecto grande. La calidad (motivación, técnicas, entorno sin distracciones, asistencia) predice tanto o más que la cantidad.

### Cited Findings
**Causal**
- Stinebrickner & Stinebrickner (NBER WP 13341, 2007; Berea Panel Study, alumnos de primer año, encuestas y diarios de tiempo diseñados para este fin). Instrumento: compañero de pieza asignado al azar que trae una consola de videojuegos. **OLS**: una hora diaria más de estudio sube el GPA de primer semestre solo **0,038**, no significativo (p ≈ 0,13), "similar en espíritu a la literatura previa". **IV**: una hora diaria más **causa +0,360 de GPA** (t = 1,963). Es decir, el estimador correlacional subestima el efecto unas 10 veces. **[causal]** — [NBER w13341 (PDF)](https://www.nber.org/system/files/working_papers/w13341/w13341.pdf)
- En esa misma muestra, +1 h/día de estudio equivale a ~0,67 DE del tiempo de estudio y tiene el mismo efecto sobre las notas que **+5,21 puntos de ACT** (1,40 DE en la muestra, 1,10 DE entre todos los que dan el ACT). Los tratados estudian **~3 h/día**, todos pasan **~3,5 h/día en clases** y trabajan **~2 h/día** en un programa obligatorio de work-study. Los compañeros con consola juegan **~36 min/día**. — [NBER w13341](https://www.nber.org/system/files/working_papers/w13341/w13341.pdf)
- Forma reducida reportada en prensa: los alumnos de primer año cuyo compañero trajo consola sacaron notas **0,241 más bajas** (escala de 4). Críticas: la consola podría afectar por otros canales además de las horas (Schuman). Los autores advierten que Berea es un college muy particular. — [Chronicle of Higher Education](https://www.chronicle.com/article/your-parents-are-correct-scholars-report-studying-pays-off/)
- Los mismos autores especulan con **concavidad o heterogeneidad**: los alumnos de alta habilidad "pueden alcanzar la nota máxima de un ramo con menos estudio", mientras que a los de baja habilidad una hora adicional les puede rendir más (o se ven obligados a estudiar más solo para "mantenerse a flote"). Es una hipótesis del paper, no una estimación. — [NBER w13341](https://www.nber.org/system/files/working_papers/w13341/w13341.pdf)
- Seguimiento: Mehta, Stinebrickner & Stinebrickner (NBER 25168, 2018) muestran efectos de pares sobre el rendimiento que operan a través del tiempo de estudio, verificado con diarios de tiempo. — [NBER w25168](https://nber.org/papers/w25168)
- Bonesrønning & Opstad (2012, *International Review of Economic Education*; escuela de negocios/economía noruega). Diferencias en diferencias con variación dentro del mismo alumno y el mismo ramo entre dos períodos: **las notas mejoran cuando el alumno pone más esfuerzo**. Efectos "considerables" pero **menores que los de Stinebrickner**. **[cuasi-causal]** — [RePEc IREE 2012](https://econpapers.repec.org/RePEc:che:ireepp:v:11:y:2012:i:2:p:46-63)
- Bonesrønning & Opstad (2015, *Applied Economics*): el esfuerzo de los estudiantes se puede manipular mucho cambiando el régimen de evaluación (por ejemplo, introduciendo un requisito de aprobación), y ese esfuerzo importa para el rendimiento. — [IDEAS/RePEc](https://ideas.repec.org/a/taf/applec/v47y2015i15p1511-1524.html)
- Rury & Carrell (2023, RCT registrado en AEA, curso masivo de Introducción a la Microeconomía, UC Davis). Informar a los alumnos sobre el retorno histórico del estudio subió el tiempo de estudio ~**7%** en todo el curso (impreciso), el tiempo en tareas **+12%** y la nota de tareas **+0,14 DE** antes de la siguiente prueba. El efecto sobre las **notas de prueba fue pequeño y no significativo** y se diluyó en el largo plazo. Lectura: más horas inducidas por información ≠ más nota de examen automáticamente. — [Rury & Carrell (PDF)](https://faculty.econ.ucdavis.edu/faculty/scarrell/study.pdf)

**Correlacional**
- Plant, Ericsson, Hill & Asberg (2005), *Contemporary Educational Psychology* 30(1):96-116. Marco de práctica deliberada. Muestra pequeña de una universidad (las fuentes secundarias reportan **84 u 88** alumnos; discrepancia no resuelta). **El tiempo de estudio no se relacionó con el GPA del semestre**. Sí hubo relaciones modestas con la asistencia y con estudiar en un entorno tranquilo y sin distracciones. El rendimiento queda determinado conjuntamente por el conocimiento previo, la calidad del estudio y la cantidad (una vez que se controla por calidad y conocimientos previos, la cantidad sí aporta algo). — [core.ac.uk (cita)](https://core.ac.uk/download/46959043.pdf); [GroupLens blog (resumen)](https://grouplens.org/blog/getting-good-grades/)
- Credé & Kuncel (2008), *Perspectives on Psychological Science* 3(6):425-453. Metaanálisis con **k = 344 estudios, N = 72.431**, 10 constructos de hábitos, habilidades y actitudes de estudio. **La motivación de estudio y las habilidades de estudio** son los correlatos más fuertes del GPA y de las notas por ramo. La ansiedad académica es un predictor negativo importante. Los inventarios de hábitos y actitudes **rivalizan con las pruebas estandarizadas y las notas previas** y tienen validez incremental sustancial ("tercer pilar"). — [APS](https://www.psychologicalscience.org/journals/perspectives/j.1745-6924.2008.00089.x/)
- Credé, Roch & Kieszczynka (2010, *Review of Educational Research*): la **asistencia a clases** predice las notas universitarias mejor que cualquier otro predictor conocido, incluidos SAT, notas de enseñanza media, hábitos y técnicas de estudio. — [RER/SAGE](https://journals.sagepub.com/doi/10.3102/0034654310362998)
- Masui et al. (2014), *Studies in Higher Education* 39(4):621-643. Universidad de Hasselt (Bélgica, **no Japón**), **168 alumnos, 14 cursos**. El tiempo de estudio **predijo las notas en la mayoría de los cursos**, incluso más allá de las características del alumno. Las características del curso predicen fuertemente cuánto se estudia. — [UHasselt (PDF)](https://documentserver.uhasselt.be/bitstream/1942/13747/1/SIHE_3_1.pdf)
- Schuman et al. (1985, Universidad de Michigan, "effort and reward"): usaron cuatro formas de medir el esfuerzo con el objetivo explícito de encontrar una relación positiva entre estudio y GPA, y **no encontraron un vínculo fuerte**. — [Chronicle](https://www.chronicle.com/article/your-parents-are-correct-scholars-report-studying-pays-off/)
- Hora & Oleson (2015), 61 alumnos STEM: muchos siguen usando estrategias de bajo impacto como releer. Citan a Nonis & Hudson (2010) dentro de la literatura sobre hábitos y tiempo de estudio. — [NSF PAR](https://par.nsf.gov/servlets/purl/10024810)

### Inferences
- Lo correcto es decir "débil en correlación, sustancial en causalidad". La relación cruda se ve plana porque estudian más los que tienen más dificultad (causalidad inversa) y porque la habilidad y la calidad del estudio varían mucho entre personas. Para un mismo alumno, una hora más de estudio enfocado sí rinde, al menos en el rango de ~2-4 h/día fuera de clases (Berea).
- No hay estimaciones causales de la forma funcional en rangos altos (8-12 h/día). La concavidad es plausible por fatiga y por el techo de la escala de notas (ver secciones 3 y 5), pero no está medida directamente en universitarios.
- La calidad domina por tres vías documentadas: (a) las habilidades y la motivación predicen tanto como el SAT; (b) la asistencia y un entorno sin distracciones salen significativos donde las horas no; (c) un empujón a la cantidad (Rury & Carrell) no se traduce en nota de examen si no cambia el cómo.
- Relevancia: para un estudiante de economía en semana de pruebas, una hora "limpia" (sin celular, con práctica de problemas tipo prueba) vale más que dos horas de releer. Pasar de ~3 a ~4-5 h/día de estudio real tiene respaldo causal. Pasar de 10 a 12 h no lo tiene.

### Gaps
- Tamaño muestral exacto de Stinebrickner (n de la muestra IV) y la cifra precisa de la primera etapa: los fragmentos extraídos sugieren que la consola reduce el estudio en ~0,4-0,5 h/día, pero no quedó verificado limpiamente.
- Nonis & Hudson (2010): no encontré el texto ni el abstract con cifras. Según la literatura (memoria, no verificado en esta sesión), reportan que el tiempo de estudio por sí solo no se relaciona directamente con el rendimiento y que interactúa con la habilidad y los hábitos.
- Credé & Kuncel: no obtuve la correlación específica del "tiempo de estudio" (como constructo de cantidad) con el GPA.
- Plant et al.: no verifiqué el n exacto (84 vs 88) ni los coeficientes.

---

## 2. Horas de estudio reales típicas y recomendaciones (regla de 2-3 h por hora de crédito)

### Takeaway
En EE.UU. el estudio fuera de clases cayó de ~24 h/semana (1961) a ~14 h/semana (2003), y NSSE sigue mostrando ~15 h/semana de "preparación de clases". Eso equivale a unas 2-2,5 h/día, muy por debajo de lo que pide la regla clásica de 2 h fuera de clase por cada hora de clase (~30 h/semana con carga completa).

### Cited Findings
- Babcock & Marks (2011, *Review of Economics and Statistics* 93(2):468-478; NBER WP 15954). Estudiantes de jornada completa en colleges de 4 años: clases + estudio sumaban **40 h/semana en 1961 y ~27 h/semana en 2003**. — [RePEc ReStat](https://econpapers.repec.org/RePEc:tpr:restat:v:93:y:2011:i:2:p:468-478); [RePEc NBER](https://econpapers.repec.org/RePEc:nbr:nberwo:15954)
- Solo estudio: de **~24 h/semana (1961) a ~14 h/semana (2003)**, una caída de ~10 h. Unas **8 de esas 10 h** se perdieron entre 1961 y 1981. La caída es transversal: no se explica por el trabajo remunerado, la elección de carrera ni los cambios en la composición de alumnos o instituciones, y aparece en todas las carreras y en todos los tipos y niveles de selectividad de college. — [EconLib](https://www.econlib.org/archives/2010/05/slacker_u.html); [BLS Monthly Labor Review](https://www.bls.gov/opub/mlr/2010/09/precis.pdf); [HERI/CIRP brief](https://heri.ucla.edu/PDFs/CIRP40th/CIRP40th%20Research%20Brief%20-%20BabcockMarks.pdf)
- NSSE (cifra antigua, c. 2011): **60% de los alumnos de primer año dedicaba ≤15 h/semana** a preparar clases. Entre los de último año, 58% ≤15 h y solo 14% ≥25 h. — [Chronicle (blog NSSE)](https://www.chronicle.com/blogs/brainstorm/new-nsse-data)
- NSSE, promedio de horas semanales de preparación de clases: **14,4 (2019), 14,3 (2020), 15,9 (2021), 14,8 (2022)**. — [NSSE Annual Results 2022](https://nsse.indiana.edu/research/annual-results/2022/access/s1.fig2.html)
- NSSE, tendencia 2004-2019: el % de alumnos de primer año con >15 h/semana subió de **34% (2004) a hasta 45% (2017)**. — [NSSE Longitudinal Trends](https://nsse.indiana.edu/research/annual-results/2019/longitudinal-trends-2004-2019.html)
- Noruega (NOKUT, Studiebarometeret 2015) compara las expectativas docentes de carga de trabajo con las horas reales de los alumnos (útil como contraste internacional). — [NOKUT (PDF)](https://www.nokut.no/globalassets/studiebarometeret/2016/studiebarometeret_2015_faculty_expectations_and_students_workload_3-2016.pdf)
- Japón: un análisis de la Universidad de Hiroshima sobre una encuesta a estudiantes japoneses reporta **~5 h/día de estudio autodirigido** (cifra de un resumen de búsqueda; no verifiqué la población ni la definición). — [Hiroshima U. repository](https://ir.lib.hiroshima-u.ac.jp/37022/files/15356)

### Inferences
- Benchmark para el usuario: el universitario promedio en EE.UU. estudia ~2 h/día fuera de clases. Los ~3 h/día de Berea ya están sobre el promedio, y con ese nivel base una hora extra todavía rendía mucho.
- La regla "2-3 h por hora de crédito" implica 30-45 h/semana fuera de clase con una carga completa (~15 h de clase), o sea 40-60 h/semana en total. Su techo superior coincide con la zona donde Pencavel encuentra rendimientos decrecientes (~49 h/semana) y con el umbral de daño en salud de OMS/OIT (55 h). La versión "3 h por crédito" sería insostenible como régimen permanente.
- En Chile el sistema de créditos SCT (1 SCT ≈ 24-31 h de trabajo total por semestre) es el análogo. No lo verifiqué en esta sesión.

### Gaps
- La regla "2 h fuera de clase por cada hora de clase" está en la definición federal de crédito de EE.UU. (34 CFR 600.2), pero no la verifiqué aquí con una fuente primaria. La versión "2-3 h" es una recomendación institucional común sin base empírica que haya encontrado.
- No encontré datos de horas de estudio de universitarios chilenos (por ejemplo, encuestas CNA o de universidades).

---

## 3. Períodos de examen y regímenes intensivos: cramming, preparación de USMLE/Bar, gaokao/Corea/Japón y daños documentados

### Takeaway
En la preparación intensiva mejor documentada (USMLE Step 1, ~6-8 semanas "dedicadas"), las horas diarias más allá de ~11-12 h no se asocian a mejores puntajes. Lo que sí predice el puntaje es la cantidad de preguntas de práctica resueltas, y el régimen se asocia a altas tasas autorreportadas de burnout, mal sueño y ansiedad. Las noches sin dormir se asocian a peor GPA (evidencia correlacional).

### Cited Findings
- Northwestern Feinberg, encuesta a la Promoción 2020: **las horas diarias de estudio durante el período dedicado no se asociaron significativamente al puntaje de Step 1**, y quienes estudiaron **≥12 h/día no sacaron puntajes notablemente más altos**. En cambio, **el número de preguntas de práctica distintas completadas se asoció positivamente al puntaje**. **[correlacional]** (Al intentar abrir la página dio 404; la cifra viene del resumen del motor de búsqueda.) — [Northwestern Feinberg survey results](https://www.feinberg.northwestern.edu/md-education/current-students/academic-support/preparation-resources/survey-results.html)
- Estudio institucional 2014-2015 ("Study Behaviors and USMLE Step 1 Performance: Implications of a Student Self-Directed Parallel Curriculum"): promedio de **~11 h/día de estudio** durante el período protegido. Varias conductas de estudio (no solo horas) se ligaron a mejor desempeño. — [PubMed 29065026](https://pubmed.ncbi.nlm.nih.gov/29065026/)
- Bienestar durante la preparación dedicada para Step 1/COMLEX Level 1: estudio en *BMC Medical Education* (2021) que documenta el deterioro del bienestar en ese período. — [BMC Med Educ 2021](https://bmcmededuc.biomedcentral.com/articles/10.1186/s12909-021-03055-2/tables/1)
- Thacher (2008, *Behavioral Sleep Medicine*), **n = 120**, St. Lawrence University: los que **nunca** habían hecho una noche en vela tenían GPA promedio **3,2**, contra **2,95** de los que sí. **[correlacional]**: no prueba causalidad. La procrastinación no se ligó a las noches en vela, aunque ambas se correlacionan con un GPA más bajo. — [AASM](https://aasm.org/college-students-who-pull-all-nighters-and-get-no-sleep-more-likely-to-have-a-lower-gpa/); [ScienceDaily](https://sciencedaily.com/releases/2007/11/071130162518.htm)
- Corea, hagwon: toque de queda de **22:00** para su funcionamiento (en Seúl se propuso extenderlo en 2008 y se retiró tras protestas). — [Korea Times 2008](https://www.koreatimes.co.kr/southkorea/20080609/hagwon-may-extend-operation-hours); [Monocle](https://monocle.com/magazine/issues/46/yes-we-cram)
- Corea: en 2022, el **78,3%** de los escolares asistía al menos a un hagwon, con un promedio de **7,2 h/semana** en ellos. — [Wikipedia: Hagwon](https://en.wikipedia.org/wiki/Hagwon)
- Corea: un grupo cívico citado por Korea Times afirma que los estudiantes pasan **70-80 h/semana** sentados estudiando. Es un dato de una ONG con agenda, no una estadística oficial. — [Korea Times 2016](https://www.koreatimes.co.kr/amp/southkorea/20160529/dispute-erupts-over-private-cram-school-closing-hours)
- Anécdota periodística: un alumno de 16 años que va al hagwon 4 veces por semana dice dormir **~6 h/noche**. — [Monocle](https://monocle.com/magazine/issues/46/yes-we-cram)

### Inferences
- El patrón de USMLE (puntaje plano por sobre ~11-12 h/día; lo que importa es el volumen de práctica activa) es la evidencia más cercana a un "techo diario en período de examen" en adultos jóvenes muy motivados. Sugiere que pasado cierto punto las horas extra no agregan nada, aunque no muestra el punto exacto.
- Para el usuario: en una semana con varias pruebas, priorizar la práctica de problemas y pruebas pasadas (análogo a los "practice questions" de USMLE) por sobre acumular horas. Proteger el sueño de la noche previa: la evidencia de noches en vela es correlacional, pero apunta en la misma dirección que la ciencia del sueño sobre consolidación de memoria.
- Los regímenes asiáticos muestran que 10-14 h/día son posibles durante años, pero la evidencia reunida aquí documenta sobre todo sueño corto y presión. No muestra que ese margen de horas mejore el aprendizaje más allá del ranking relativo.

### Gaps
- Hay resultados de búsqueda que mencionan que una encuesta de Nebraska atribuye a la preparación de Step 1 el burnout (79%) y la ansiedad o depresión significativa (61%), y que un estudio de Drexel (n = 102, alumnos de 3.º, todos aprobados) reporta mala calidad de sueño (75%) y ansiedad leve a moderada (68%) el mes previo. No pude vincular cada cifra a su URL primaria, así que quedan **sin verificar**.
- Un resumen de búsqueda menciona que una encuesta de South Texas encontró los puntajes medios más altos entre quienes reportaban **16-19 h/día**. Esto es inverosímil como horas efectivas (autorreporte); no verificado.
- Bar exam (horas de preparación vs aprobación), gaokao (horas y daños) y Japón (juku, "examination hell"): no obtuve fuentes con cifras en esta sesión.
- Una búsqueda indica que un estudio econométrico concluye que el toque de queda de los hagwon **no redujo** significativamente las horas ni el gasto en clases privadas. No identifiqué con certeza la URL primaria (posiblemente [core.ac.uk 78632704](https://core.ac.uk/download/78632704.pdf)).
- Experimentos de "cramming vs estudio espaciado" (efecto de espaciado, Cepeda et al. 2006/2008) no se buscaron aquí: probablemente los cubre otro investigador.

---

## 4. Burnout estudiantil (MBI-SS, Salmela-Aro) y sobrecarga → burnout → peor rendimiento

### Takeaway
El burnout académico se modela con tres dimensiones (agotamiento, cinismo, ineficacia o insuficiencia), adaptadas del burnout laboral de Maslach y Schaufeli. La evidencia longitudinal finlandesa muestra que el burnout predice menor compromiso (engagement) posterior, y las revisiones lo asocian a peor rendimiento. No encontré un estudio que ligue directamente horas de estudio → burnout → caída de notas con cifras.

### Cited Findings
- Salmela-Aro y colaboradores definen el burnout escolar como **agotamiento** (tensión crónica y fatiga ligadas a la escuela), **cinismo** (pérdida de interés por el trabajo escolar) e **insuficiencia** (menor sensación de logro), siguiendo el modelo laboral de Schaufeli. El compromiso se mide aparte (energía, dedicación, absorción). — [JYX Jyväskylä (PDF)](https://jyx.jyu.fi/bitstreams/3e880c5f-03ef-4e2e-899f-b67646859e89/download); [Univ. Michigan Deep Blue: modelo demandas-recursos](https://deepblue.lib.umich.edu/items/97cb3c6e-f968-4286-af63-05ef899138ea/full)
- Salmela-Aro & Upadyaya (2014, *British Journal of Educational Psychology*): datos de 4 olas con modelo cross-lagged; **el burnout escolar predice negativamente el compromiso posterior**. — [Typeset: School burnout and engagement in the context of demands-resources](https://typeset.io/pdf/school-burnout-and-engagement-in-the-context-of-demands-19vjt3wmlt.pdf)
- *Journal of Youth and Adolescence* (2021): estudio longitudinal de 5 años con **1.544 estudiantes finlandeses** sobre las raíces tempranas del burnout en la educación media superior. — [Springer JYA](https://link.springer.com/doi/10.1007/s10964-020-01331-w)
- Revisión que cita a Madigan & Curran (2020): el burnout tiene como consecuencia un **peor rendimiento académico**. — [PMC7875950](https://pmc.ncbi.nlm.nih.gov/articles/PMC7875950)
- Contexto de exámenes de alto riesgo: ver en la sección 3 el deterioro del bienestar durante la preparación de Step 1. — [BMC Med Educ 2021](https://bmcmededuc.biomedcentral.com/articles/10.1186/s12909-021-03055-2/tables/1)

### Inferences
- El mecanismo coherente con la evidencia es el modelo demandas-recursos: la sobrecarga sostenida (demanda alta sin recuperación) genera agotamiento, este erosiona el compromiso y la sensación de eficacia, y eso termina en peor rendimiento. En una semana puntual de pruebas el riesgo es menor que en un régimen de meses, pero el agotamiento agudo y la falta de sueño sí bajan la calidad de cada hora.
- La ansiedad académica es un predictor negativo del rendimiento según Credé & Kuncel (sección 1), lo que refuerza que estudiar más horas a costa de descanso puede ser contraproducente si sube la ansiedad.

### Gaps
- No obtuve el tamaño de efecto del metaanálisis de Madigan & Curran (*Educational Psychology Review*, 2020/2021) entre burnout y rendimiento (según la literatura, correlación negativa moderada; no verificado).
- No encontré datos de la MBI-SS (Schaufeli et al., 2002) con prevalencias en universitarios ni en Chile. Tampoco estudios que midan la dosis-respuesta horas de estudio → burnout.

---

## 5. Productividad de las horas de trabajo en trabajo intelectual y de otros tipos: Pencavel, Collewet & Sauermann, OMS/OIT

### Takeaway
La producción crece en proporción a las horas hasta ~48-49 h/semana. Desde ahí crece a tasa decreciente y toca un máximo cerca de 63 h (obreros de municiones, Primera Guerra Mundial). Un día de descanso semanal mejora el resultado. Incluso en jornadas cortas de call center la productividad por hora cae al alargar la jornada. Y ≥55 h/semana se asocia a +35% de riesgo de ACV y +17% de muerte por cardiopatía isquémica.

### Cited Findings
- Pencavel (IZA DP 8129, abril 2014; publicado después en *Economic Journal*, 2015), datos del British Health of Munition Workers Committee. **Bajo 49 h/semana, la producción es proporcional a las horas. Desde 49 h, sube a tasa decreciente y alcanza un máximo cerca de 63 h/semana.** — [IZA DP 8129 (PDF)](https://docs.iza.org/dp8129.pdf); [SIEPR](https://siepr.stanford.edu/publications/working-paper/productivity-working-hours)
- Pencavel: el descanso dominical ayuda. **Trabajar 6 días × 8 h (48 h) habría producido algo más que 70 h repartidas en 7 días.** El WEF resume el óptimo en "~48 h/semana". Advertencia: se trata de trabajo manual en condiciones de 1914-1918. — [Govexec/Quartz](https://www.govexec.com/management/2014/12/you-really-can-work-longer-hours-without-killing-your-productivity/101394/?oref=ge-next-story); [WEF](https://www.weforum.org/stories/2016/03/does-working-fewer-hours-make-you-more-productive/)
- Pencavel también estudió la relación entre recuperación, trabajo y productividad horaria. — [SIEPR: Recovery, Work and the Productivity of Working Hours](https://siepr.stanford.edu/publications/working-paper/recovery-work-and-productivity-working-hours)
- Collewet & Sauermann (2017, *Labour Economics* 47:96-106; IZA DP 10722). Call center holandés, **332 agentes**, panel diario desde mediados de 2008 hasta enero de 2010; la variación de horas proviene de la programación central de turnos. **Al alargar la jornada los agentes atienden más lento, es decir, la productividad por hora cae.** Hay una mejora moderada en la calidad de las llamadas que compensa en parte. **La fatiga importa incluso en trabajos mayormente part-time.** **[cuasi-causal]** — [RePEc Labour Econ](https://econpapers.repec.org/RePEc:eee:labeco:v:47:y:2017:i:c:p:96-106); [UCLouvain](https://research.dial.uclouvain.be/entities/publication/376d0408-d5ea-4cd2-9c93-7397425f09e0)
- OMS/OIT (mayo 2021; estimaciones para 2016): **398.000 muertes por ACV y 347.000 por cardiopatía isquémica** atribuibles a trabajar **≥55 h/semana** (≈745.000 en total). Comparado con 35-40 h, ≥55 h se asocia a **+35% de riesgo de ACV** y **+17% de riesgo de morir por cardiopatía isquémica**. Entre 2000 y 2016 las muertes por cardiopatía crecieron 42% y las de ACV 19%. El 72% de las muertes fueron de hombres. La OIT estima **479 millones** de expuestos (NPR reporta 488 millones; discrepancia menor). — [OMS](https://www.who.int/news/item/17-05-2021-long-working-hours-increasing-deaths-from-heart-disease-and-stroke-who-ilo); [OIT](https://www.ilo.org/resource/news/long-working-hours-can-increase-deaths-heart-disease-and-stroke-say-ilo-and); [NPR](https://www.npr.org/2021/05/17/997462169/thousands-of-people-are-dying-from-working-long-hours-a-new-who-study-finds)
- OMS/OIT recomiendan prohibir las horas extra obligatorias, fijar límites a la jornada y repartir las horas para que nadie trabaje más de 55 h/semana. — [OMS](https://www.who.int/news/item/17-05-2021-long-working-hours-increasing-deaths-from-heart-disease-and-stroke-who-ilo)

### Inferences
- El umbral de ~48-49 h/semana (~8 h/día con 6 días) viene de trabajo manual repetitivo. Para trabajo cognitivo exigente, como resolver problemas de economía, es razonable esperar un umbral igual o menor, porque la fatiga cognitiva y la pérdida de atención afectan antes a la precisión (Collewet & Sauermann ya muestran caída de productividad en jornadas cortas).
- El riesgo de salud de OMS/OIT es de exposición crónica (años), no de una semana de pruebas. Lo relevante para el usuario es la parte de productividad: las horas 9.ª, 10.ª y siguientes del día rinden menos, y un día con descanso puede producir más que 7 días seguidos.

### Gaps
- Kodz et al. (UK, Institute for Employment Studies, horas largas) y la literatura sobre horas extra y errores (residentes de medicina, enfermería, ACGME 80 h) no se buscaron por límite de llamadas.
- Cal Newport ("Deep Work") sostiene que el trabajo profundo sostenible ronda las ~4 h/día. Es una afirmación divulgativa que no verifiqué aquí con fuente primaria.
- No encontré la cifra exacta del Pencavel publicado (Economic Journal 2015) ni su estimación con datos contemporáneos.

---

## 6. Estimaciones directas de horas diarias óptimas o máximas efectivas de estudio

### Takeaway
No encontré ningún estudio que estime directamente un "óptimo" de horas diarias de estudio universitario con diseño causal. La evidencia indirecta converge en un techo de estudio enfocado de alrededor de 4-6 h/día como régimen sostenido, y de unas 8 a 10 h/día totales en picos cortos, con el puntaje plano por sobre ~11-12 h/día según los datos de Step 1.

### Cited Findings
- Stinebrickner: en torno a ~3 h/día de estudio (más ~3,5 h de clase y ~2 h de trabajo), la hora marginal todavía rinde mucho (+0,36 GPA). Los autores sugieren rendimientos menores para los alumnos más hábiles por efecto techo. — [NBER w13341](https://www.nber.org/system/files/working_papers/w13341/w13341.pdf)
- Step 1: las horas diarias en el período dedicado no se asocian al puntaje, y ≥12 h/día no da puntajes notablemente mayores; las preguntas de práctica sí. — [Northwestern Feinberg](https://www.feinberg.northwestern.edu/md-education/current-students/academic-support/preparation-resources/survey-results.html)
- Promedio de ~11 h/día en el período protegido de Step 1 en una cohorte institucional. — [PubMed 29065026](https://pubmed.ncbi.nlm.nih.gov/29065026/)
- Plant et al. (2005), en el marco de práctica deliberada de Ericsson: las horas de estudio de calidad (sin distracciones) importan más que las totales. El blog resumen dice que "una cantidad menor de estudio más enfocado fue más valiosa". — [GroupLens](https://grouplens.org/blog/getting-good-grades/)
- Producción laboral máxima cerca de 48-49 h/semana de trabajo proporcional, con el máximo absoluto en ~63 h (manual). — [IZA DP 8129](https://docs.iza.org/dp8129.pdf)

### Inferences
- **Propuesta de techo para el usuario (síntesis, no un hallazgo directo):**
  - Régimen semestral sostenido: 3-5 h/día de estudio fuera de clases, que con las clases suman unas 40-50 h/semana. Coincide con la zona proporcional de Pencavel y con el rango donde Stinebrickner encuentra retornos altos.
  - Semana de pruebas (pico de 5-7 días): hasta ~8-10 h/día de estudio total, de las cuales ~5-6 h de práctica activa en bloques con pausas. Por sobre ~10-12 h la evidencia de Step 1 sugiere un retorno marginal casi nulo, y la de noches en vela y burnout, un posible retorno negativo si recorta el sueño.
  - Regla operativa: la hora que se gana quitándole sueño a la noche previa a una prueba es probablemente la de menor (o negativo) retorno.
- Con varias pruebas en la misma semana, el problema es de asignación más que de total. Lo que sugieren las secciones 1 y 3 es distribuir las horas según la cercanía de cada prueba y el retorno marginal por ramo (más horas donde la nota esperada está lejos del techo, como en la heterogeneidad que plantea Stinebrickner) y usar práctica tipo prueba.

### Gaps
- No existe (o no encontré) un estudio causal que estime la curva completa horas/día → nota con rendimientos decrecientes o negativos en universitarios. Tampoco encuestas a los mejores alumnos con horas diarias verificadas por diario de tiempo.
- El dato de práctica deliberada de Ericsson, Krampe & Tesch-Römer (1993), según el cual los músicos de élite practican ~4 h/día en sesiones de ≤1 h y con siestas, es una referencia clásica para el techo diario, pero no la verifiqué en esta sesión.
- Carga cognitiva y fatiga mental en sesiones largas (por ejemplo, los efectos de la hora del día en pruebas de Sievertsen, Gino & Piovesan 2016, PNAS, con alumnos daneses que rinden peor más tarde en el día y mejoran tras una pausa): no se buscó; podría ser relevante.
