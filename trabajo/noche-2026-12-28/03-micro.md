# Microeconomía II (Mundaca): método para la PEP 2 del jue 14-01-2027

Hecho el 27-12-2026. PROY = `C:/Proyecto Metodologia de estudio`; MAT = `PROY/datos/material/microeconomia-ii`.

**Aviso:** la sección 6 trae preguntas con pauta. Responde a mano antes de bajar a la pauta.

## 0. Lo que cambia respecto del Control 1

Ya rendiste el Control 2: **6,1 (51/60)**: comentes 13/20, desarrollos 20/20, matemático 18/20 (`MAT/2026-12-17-feedback-control-2.md`). Lo practicado en blanco puntuó; lo solo leído no. De los 9 puntos perdidos, 8 fueron por el **orden de los modelos** (quién produce más, quién es más eficiente, un signo en Stackelberg). En el C1 (5,2): matemático 20/20, comentes 12/20, desarrollos 10/20; monopolio 37/40 y prácticas monopólicas 5/20.

## 1. Temario y formato

| Dato | Estado | Respaldo |
|---|---|---|
| Jue 14-01, 35 % | Confirmado (pizarra y correo 6-12) | `PROY/datos/agenda/calendario.md:76` |
| Alcance: desde oligopolio hasta lo visto el jue 7-01 (Stackelberg, Cournot, Bertrand, cártel, colusión y lo nuevo) | Confirmado | `calendario.md:76` |
| Hora 13:45 y duración 80 min | **Supuestos** | `calendario.md:76`; simulacro del 25-12 |
| 4 comentes de 5 pts + 2 análisis de 10 + 1 matemático de 20 = 60 | Patrón de sus pruebas; no anunciado para esta PEP | `MAT/banco-evaluaciones/ANALISIS - Mundaca.md`; fichas `2026-1` y `2026-2 Control 2 - Mundaca.md` |
| Información asimétrica | Solo si se ve hasta el 7-01 (**no confirmado**) | `MAT/banco-evaluaciones/PREDICCION - PEP 2.md`; programa oficial |
| Láminas: liderazgo en precio, Cournot con n y Herfindahl, Bertrand, cártel pp. 61-75, castigo pp. 76-85, ejercicio aplicado pp. 91-137 | Disponibles | `MAT/INDICE.md`; `2026-12-06-oligopolio-stackelberg.pdf`, `2026-12-06-cournot-bertrand-colusion.pdf` |

**Cómo pregunta.** Comentes V/F cortos sobre una comparación o un "porque" tramposo. Análisis: "explique la relación entre...", "explique por qué...". Matemático: demanda lineal, costos distintos (uno suele ser cuadrático), resolver 2 o 3 modelos, a veces graficar. En el C2 2026-2 tres preguntas repitieron literal las del C2 2026-1 (C3, C4, A1): practica las de 2026-1 (cártel aceptado por todas; dilema repetido un número fijo de veces).

**Cómo corrige.** El V/F solo no basta: dos comentes con V/F correcto y justificación contradictoria sacaron 2/5. La corrección del C2 fue generosa (al menos 4 errores sin descuento); no cuentes con eso. No hay pauta oficial suya de una PEP 2.

## 2. Qué modelo usar

Antes de calcular, escribe una línea: **variable · momento · veces · acuerdo · modelo**.

| Señal en el enunciado | Modelo | Primer paso | Alarma |
|---|---|---|---|
| "Eligen cantidades simultáneamente" | Cournot | Dos reacciones y cruzarlas | P debe quedar sobre CMg |
| "Una decide primero la cantidad", "observa", "líder" | Stackelberg | Reacción de la seguidora, **luego** sustituir en la líder | q líder > q Cournot (caso lineal estándar) |
| "Una fija el precio y las demás lo toman" | Liderazgo en precio | Oferta seguidora (p = CMg) y demanda residual | La líder hace IMg residual = CMg |
| "Compiten en precios", producto idéntico, sin límite de capacidad | Bertrand | Comparar CMg | CMg iguales: p = CMg. Distintos: la eficiente queda apenas bajo el CMg rival (lám. 45) |
| "Acuerdan", "maximizan juntas" | Cártel | IMg de mercado = CMg₁ = CMg₂ | Q menor que en Cournot |
| "¿Se sostiene?", "se repite sin fin", tasa r | Colusión repetida | Calcular πm, πd, πc | Quien se desvía enfrenta al rival **cumpliendo** |
| "Se repite N veces" (conocido) | Inducción hacia atrás | Resolver la última ronda | No hay cooperación en el juego estándar con un solo Nash |
| "Muchas empresas", "cuota", "concentración" | Cournot n + Lerner | L = s/elasticidad | HHI: fracciones o porcentajes, no mezclar |
| Matriz o árbol | Juegos | Mejor respuesta / inducción hacia atrás | Nash no es el mejor resultado conjunto |

Orden con demanda lineal, dos empresas e **iguales CMg constantes**: Q cártel < Cournot < Stackelberg < Bertrand; el precio al revés. Con costos distintos o cuadráticos no lo des por hecho: calcúlalo.

## 3. Pares que se confunden

| Par | Pregunta que los separa |
|---|---|
| Competencia monopolística / monopolio | ¿Pueden entrar otros con sustitutos cercanos? Si entran, en el largo plazo P = CMe (con P > CMg) |
| Competencia monopolística / oligopolio | ¿Mi decisión cambia lo que hará un rival identificable? |
| Cournot / Bertrand | ¿Qué elige cada empresa: cantidad o precio? |
| Cournot / Stackelberg | ¿Alguien **observa** la elección del otro antes de decidir? |
| Stackelberg / liderazgo en precio | ¿La líder fija cantidad o precio? |
| Cártel / monopolio | ¿Hay una empresa o varias, cada una con incentivo a desviarse? |
| Nash / estrategia dominante | ¿Es mejor ante **lo que hace** el otro, o ante **cualquier** cosa que haga? |
| Juego repetido finito / sin fin | ¿Hay una última ronda conocida? |
| Margen (Lerner) / cuota | L = (P − CMg)/P; s = q/Q; se unen por L = s/elasticidad |

## 4. Sesión tipo de 45 min

Plantilla de método, **no una sesión nueva**: se comprime en los bloques de la sección 5.

| Min | Qué haces |
|---|---|
| 0-4 | Hoja en blanco: tabla de los modelos (quién elige qué, orden de Q y P) |
| 4-6 | Corriges con las láminas; marcas lo errado |
| 6-12 | 4 enunciados de modelos distintos, revueltos: solo escribir **modelo + señal + primer paso**, sin calcular |
| 12-27 | Un matemático completo de ese grupo, sin apuntes |
| 27-31 | Cuatro alarmas: ¿Q entre monopolio y P = CMg? ¿quién produce más? ¿cuadra P = demanda? ¿el signo tiene sentido? |
| 31-37 | Un comente escrito: V/F, mecanismo con nombre, ecuación o desigualdad, remate |
| 37-42 | Corriges con pauta; clasificas cada error (modelo, álgebra, justificación) |
| 42-45 | Rehaces en blanco solo la línea fallada y agendas su vuelta a 2-4 días |

## 5. Qué hacer en los bloques ya agendados

Fuentes: `PROY/datos/agenda/semanas/`, `plan-enero.md`, `horas-pep2.md`. Son 175 min más el repaso diario. No se agrega nada.

**Repaso diario (parte de Micro).** El sistema elige qué toca; esto es el foco cuando salga Micro. Siempre 30 s de "modelo + señal" antes de responder.

| Semana | Foco |
|---|---|
| 28-12 al 3-01 | Orden de Q y P; los 4 modelos sobre una demanda (tarjeta MI01); Stackelberg con signos; cártel y desvío (MI02) |
| 4-01 al 10-01 | Comentes con mecanismo (C1 a C3 de abajo, uno por día); reparto del cártel con costos distintos (MI03); **una vez** liderazgo en precio; lo nuevo de clase |

**Jue 7-01, 16:40-16:50 (10).** 3 min anotar hasta dónde llegó; 5 min pedir 2 tarjetas de lo nuevo (si es información asimétrica: selección adversa frente a riesgo moral); 2 min "actualiza la predicción".

**Lun 11-01, 15:00-16:20 (80), simulacro.** No abras la pauta ni lo mires antes. Min 0-2: ordenar por puntaje. 2-28: matemático, con "modelo + señal" en cada inciso. 28-52: análisis. 52-72: comentes. 72-80: las cuatro alarmas. Anota tu seguridad (0-100) por pregunta.

**Mar 12-01, 14:10-15:10 (60).**
- 0-25: corregir con la pauta. Por cada punto perdido: modelo, álgebra, justificación o tiempo. En comentes, exige mecanismo con nombre.
- 25-60: rehacer sin mirar lo que salió bajo 60 %, partiendo por lo que más puntos vale. Si todo quedó sobre 60 %: rehacer el desvío del cártel y un comente.

**Mié 13-01, 11:25-11:50 (25).**
- 0-3: tabla de modelos en blanco.
- 3-20: rehacer de memoria lo peor del simulacro.
- 20-25: un comente de colusión con gráfico (si no hubo nada grave, son los 15 min que prevé el plan). Sin materia nueva.

### Si las horas no alcanzan (aparte)

- Para la meta del plan (5,6, rango 5,1-5,9, `horas-pep2.md` §1; es juicio de Claude, no una medición) los bloques sirven **si el repaso diario se hace**.
- Riesgos: el simulacro del 11-01 es el primer bloque largo, así que cártel y colusión solo se practican antes en el repaso; lo que se vea el 31-12 y el 7-01 casi no tiene tiempo asignado (el 31-12 ninguno fuera del repaso); liderazgo en precio depende de que salga en el repaso.
- Las 3 matemáticas de la sección 6 **no caben** (unos 45-60 min, estimación mía). Son opcionales; si haces una sola, M1, y como reemplazo de algo, no como sesión extra.
- Si entra información asimétrica, haría falta más tiempo del previsto; se revisa el 7-01.

## 6. Seis preguntas propias (estilo Mundaca; no son suyas)

**C1 (5).** "En un cártel con costos distintos, conviene que cada empresa produzca la mitad, porque así el reparto es justo y la ganancia conjunta es máxima."
**C2 (5).** "Una subida de la tasa de interés hace más fácil sostener la colusión."
**C3 (5).** "En Cournot, al entrar más empresas idénticas, cae la ganancia de cada una y por eso se vuelve más fácil sostener un cártel."

**M1 (20).** Demanda Q = 140 − p. Una empresa líder con costo marginal 10 fija el precio; una seguidora precio-aceptante tiene C₂ = q₂²/2. a) Precio, cantidades y beneficios (sin costo fijo). b) Compare con la líder como monopolista sin seguidora.

**M2 (20).** P = 130 − Q, costo marginal 10, n empresas idénticas. a) Cournot con n = 2 y n = 5: q, Q, P, π. b) HHI y verifique L = s/ε (ε en valor absoluto). c) Para cada n, ¿hasta qué r se sostiene el cártel en partes iguales con castigo de volver a Cournot para siempre?

**M3 (20).** P = 150 − Q, C₁ = 30q₁, C₂ = q₂². a) Cournot. b) Stackelberg con 1 líder. c) Bertrand, con la convención de las láminas. d) Ordene precios.

### Pautas (calculadas y revisadas con fracciones en Python)

**C1. Falso.** El cártel iguala CMg₁ = CMg₂ = IMg de mercado. Si con mitades los CMg difieren, pasar una unidad de la de mayor CMg a la otra baja el costo total con el mismo ingreso. La equidad se resuelve repartiendo ganancias, no producción. Excepción: costos idénticos y convexos, donde las mitades sí son óptimas.
**C2. Falso.** Sostenible si r ≤ (πm − πc)/(πd − πm). Desviarse da πd − πm hoy y cuesta πm − πc en cada período futuro. Con r más alta, el futuro pesa menos: aumenta la tentación.
**C3. Falso.** Cae la ganancia individual, pero la colusión se vuelve **más difícil**: cada una recibe una porción menor del monopolio y el desvío rinde relativamente más (ver M2: el r máximo baja de 8/9 a 5/9).

**M1.** a) Seguidora: p = CMg = q₂, así S = p. Residual: R = 140 − p − p = 140 − 2p, o p = 70 − q₁/2. IMg = 70 − q₁ = 10, q₁ = 60; p = 40; q₂ = 40; Q = 100. π₁ = (40 − 10)·60 = **1.800**; π₂ = 1.600 − 800 = **800**. b) 140 − 2q = 10, q = 65, p = 75. La seguidora baja el precio de 75 a 40.

**M2.** a) q = 120/(n+1). n = 2: q = 40, Q = 80, P = 50, π = 1.600. n = 5: q = 20, Q = 100, P = 30, π = 400.
b) n = 2: s = 0,5; HHI = 0,5 (5.000); ε = P/Q = 0,625; L = 40/50 = 0,8 = 0,5/0,625. n = 5: s = 0,2; HHI = 0,2 (2.000); ε = 0,3; L = 20/30 = 0,667 = 0,2/0,3.
c) Cártel: Q = 60, P = 70, πm por empresa = 3.600/n. n = 2: q = 30, πm = 1.800; desvío: q = (120 − 30)/2 = 45, πd = 2.025; r ≤ 200/225 = **8/9**. n = 5: q = 12, πm = 720; las otras producen 48, desvío q = 36, πd = 1.296; r ≤ 320/576 = **5/9**.

**M3.** a) R₁: q₁ = (120 − q₂)/2. R₂: 150 − q₁ − 2q₂ = 2q₂, q₂ = (150 − q₁)/4. q₁ = 330/7 = 47,14; q₂ = 180/7 = 25,71; P = 540/7 = 77,14; π₁ = 2.222,45; π₂ = 1.322,45.
b) π₁ = (120 − q₁ − (150 − q₁)/4)·q₁ = (82,5 − 0,75q₁)·q₁; q₁ = 55; q₂ = 23,75; P = 71,25; π₁ = 2.268,75; π₂ = 1.128,13.
c) p = CMg₁ = 30 (formalmente apenas bajo o igual, según el desempate); 2 produce donde p = CMg₂: q₂ = 15; q₁ = 105; π₁ = 0; π₂ = 450 − 225 = 225. Es la convención de la lám. de Bertrand del ejercicio aplicado; con costo cuadrático es una simplificación: dilo.
d) Cournot 77,14 > Stackelberg 71,25 > Bertrand 30.

## 7. Cinco recursos externos (con solución)

1. MIT 14.01, 2023, set 5: Cournot, cártel y desvío. https://ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2023/mit14_01_f23_pset5sol.pdf
2. U. de Oslo, ECON3220/4220: Cournot repetido con gatillo y factor de descuento (δ = 1/(1+r)). Nivel algo mayor. https://www.uio.no/studier/emner/sv/oekonomi/ECON4220/previous-exams/econ3220_4220_2025h_postponed_solutions.pdf
3. Berkeley Econ 101A, set 5: monopolio, oligopolio con n empresas y juegos. https://www.econ.berkeley.edu/sites/default/files/course-homepage/2014-04-23/answers/pset5solutions.pdf
4. U. de Victoria, Econ 203, examen de muestra, problema 4: Cournot, Bertrand y Stackelberg. https://web.uvic.ca/~bettyj/203/Practice_Final_2_answ.pdf
5. MIT 14.01 SC, set 7: Cournot y un V/F sobre cártel. https://ocw.mit.edu/courses/14-01sc-principles-of-microeconomics-fall-2011/79c9a31ed42fe706207db77fe0e4b8df_MIT14_01SCF11_soln07.pdf

Revisé partes de cada documento (enunciados y presencia de soluciones), no cada cálculo.

## 8. Fuentes sobre el método

| Fuente | Efecto | Qué leí | Límite |
|---|---|---|---|
| [Brunmair y Richter, 2019](https://www.psychologie.uni-wuerzburg.de/fileadmin/06020400/2019/Brunmair_Richter_in_press__2019_META-ANALYSIS_OF_INTERLEAVED_LEARNING.pdf), metaanálisis de intercalar | g = 0,42 global; matemática g = 0,34 (IC 0,11-0,57); más efecto si las categorías se parecen | Texto completo descargado: resumen y pasajes | Pocos estudios de matemática; no es economía |
| [Rohrer, Dedrick, Hartwig y Cheung, 2019](https://files.eric.ed.gov/fulltext/ED595322.pdf), ensayo aleatorizado | Intercalado 61 % vs 38 %, d = 0,83 | Texto completo descargado: resumen | 7.º básico |
| [Samani y Pan, 2021](https://escholarship.org/content/qt9cz788jm/qt9cz788jm.pdf), física universitaria | Mejora mediana 50 % y 125 %; d = 0,40 y 0,91 en aciertos en pruebas sorpresa | Texto completo descargado: pasajes | Sin ventaja clara en el midterm de la etapa 2; no es economía |
| [Alfieri, Nokes y Schunn, 2011](https://files.eric.ed.gov/fulltext/ED528947.pdf), casos contrastantes | d = 0,60 (IC 0,47-0,72) | Resumen extendido de congreso (versión previa al artículo de 2013) | El artículo de 2013 no lo abrí |
| [Bisra y otros, 2018](https://www.gwern.net/doc/psychology/spaced-repetition/2018-bisra.pdf), autoexplicación | g = 0,55 (IC 0,45-0,65) | Texto completo descargado: resumen y tabla | Varias materias |
| [Adesope y otros, 2017](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842), pruebas de práctica | Mejor que reestudiar; no vi la cifra | Resumen | Sin tamaño de efecto |
| [Emerson y Taylor, 2004](https://econpapers.repec.org/RePEc:wly:soecon:v:70:y:2004:i:3:p:672-693), experimentos de clase | Más ganancia en TUCE (unos 300 alumnos); sin cifra | Resumen | Microeconomía introductoria |
| [Dickie, 2006](https://stars.library.ucf.edu/scopus2000/8327), experimentos | Mejoran sin premio en nota; con premio el beneficio puede desaparecer; sin cifra | Resumen | Introductoria |
| [Li y Wong, 2018](https://files.eric.ed.gov/fulltext/EJ1198659.pdf), experimento de oligopolio antes de la teoría | +5,4 puntos en una pregunta de 20 | Texto completo descargado: resumen y resultados | Unos 60 alumnos, no aleatorizado puro |
| [Moore, 2011 aprox.](https://economicsnetwork.ac.uk/iree/v10n1/moore.pdf), nota docente | Sin efecto medido. Señala el error "colusión = monopolio con mitades" | Texto completo descargado: introducción y pasajes | Opinión docente; año según volumen, no verificado |

**Experimentos de clase:** con 18 días y sin curso que los juegue, no los recomiendo. Lo más cercano y barato: antes de ver la pauta de un cártel, decide a mano si "tú" te desviarías y calcula cuánto ganas.

**Errores típicos:** no encontré ningún estudio que mida errores de estudiantes en Cournot, Bertrand o Stackelberg. Los de este archivo vienen de tus pruebas corregidas y de Moore.

## 9. Dudas

- Duración, hora y formato de la PEP 2 sin confirmar.
- Qué se ve el 31-12 y el 7-01, y si entra información asimétrica.
- No hay nota registrada de la PEP 1 de Micro (17-12), así que no sé cuánto pesan juegos y repetición en tus errores actuales.
- Las fichas de sus pruebas no traen pauta oficial; la del C2 se armó desde fotos de la prueba corregida.
- Si el profesor usa "≤" o "<" en la condición de r, y qué desempate usa en Bertrand.
- La evidencia de método es de otras materias o de cursos introductorios: orienta, no predice tu nota.
