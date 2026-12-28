# Macro II · método para la PEP 2 (lun 11-01-2027)

Preparado el 27-12-2026. PROY = `C:\Proyecto Metodologia de estudio`; MAT = `PROY\datos\material\macroeconomia-ii`.
**Las pautas de las preguntas propias están al final (§5). No bajes hasta haber respondido.**

## 1. Temario y formato

| Dato | Estado | Respaldo |
|---|---|---|
| PEP 2: lun 11-01, 35 % | Confirmado. Hora 09:50 asumida | `PROY\datos\agenda\calendario.md` |
| Alcance: Schumpeter, transferencia de tecnología (país en desarrollo) y Romer | **Supuesto, sin confirmar** | `MAT\2026-12-25-prediccion-pep-2-provisional.md` |
| Ramsey | Solo si se pasa entre el 28-12 y el 6-01 | mismo archivo |
| Si entra Solow | **No se sabe** | mismo archivo, último apartado |
| Formato de la PEP 1: 54 matemáticos, 34 alternativas, 12 respuesta breve, sin V/F | Confirmado para la PEP 1; para la PEP 2 es solo referencia | `MAT\2026-11-09-pep-1-droller-enunciado.md` |
| Programa del curso, temas 1 a 13 | Confirmado, pero no dice qué entra en cada PEP | `PROY\datos\programas\macroeconomia-ii-programa-oficial.md` |

No encontré ninguna PEP 2 anterior de Droller en el proyecto ni en `OneDrive\BancoEvaluaciones\Macroeconomía II` (solo Controles 1 a 3 y PEP 1 de 2026).

**Cómo pregunta** (de la PEP 1, la ayudantía 5 y el Control 3):
- Cadena por sectores: «Escriba el problema de la firma. Sea claro con la variable que elige. CPO». Luego monopolista, precio contra costo marginal, ganancia, arbitraje.
- Pide interpretar: cada término de la condición de arbitraje y qué significa la igualdad.
- Alternativas sobre el significado económico (arbitraje, por qué se usan todos los x_j, efecto de n).
- Repite: 62 de los 100 puntos de la PEP 1 ya estaban en los Controles 1-2 o en las ayudantías 2 y 4 (`MAT\2026-12-25-feedback-pep-1.md`).
- Corrige el mecanismo, no solo la letra: en el Control 1, 3 letras correctas sin mecanismo dieron 0 (`MAT\2026-12-04-feedback-controles-y-plan-pep-1.md`, E3).

## 2. Mapa de modelos

| Modelo | Ecuación clave | Mecanismo | Qué lo da vuelta | Se confunde con |
|---|---|---|---|---|
| **Schumpeter** (lo primero) | Y = K^α(A_i L_Y)^(1−α); p = r/α; π = α(1−α)Y; rP_A = π + Ṗ_A − μL_A·P_A; E[Ȧ/A] = γμL_A; en el SCB g = λn/(1−φ) | Una mejora reemplaza a la anterior; la ganancia paga la investigación, y el riesgo de ser reemplazado baja el valor de la patente | Sin reemplazo (μL_A·P_A = 0) el arbitraje toma la forma del de Romer. γ cambia saltos y nivel, no g | Romer: mejores bienes contra más bienes. En Romer π por firma crece a n; aquí π crece a g+n |
| **País en desarrollo** (h < A) | ḣ = μe^(ψu)A^γh^(1−γ); h/A = (μe^(ψu)/g)^(1/γ); y = h·(s/(n+g+δ))^(α/(1−α)) | Lejos de la frontera se aprende más rápido; al acercarse se frena hasta ḣ/h = g | Subir u, μ o s: efecto nivel. Solo g (la frontera) cambia la tasa de largo plazo | Solow con capital humano; γ de aquí con γ del salto en Schumpeter |
| **Romer** | Y = L_Y^(1−α)∫x_j^α dj; p = r/α; rP_A = π + Ṗ_A; g_A = λn/(1−φ) | La idea es no rival; la patente da poder de monopolio que financia I+D | Más s_R sube el nivel y la tasa solo en la transición (φ < 1). n sí cambia g | Schumpeter; también «n baja el nivel» de Solow con «n sube g» de Romer |
| **Solow con A** (base) | k̇/k = s·k^(α−1)·A^(1−α) − (n+δ); en el SCB g_y = g_k = g, g_Y = g+n | Rendimientos decrecientes del capital | s, n, δ: nivel y transición; g: tasa | Niveles contra tasas; per cápita contra agregado |
| **Ramsey** (solo si se pasa) | ċ/c = (f′(k) − δ − ρ)/θ; k̇ = f(k) − c − δk (sin n ni progreso técnico) | El hogar elige cuánto ahorrar comparando retorno e impaciencia | ρ o θ cambian la trayectoria; el ahorro deja de ser fijo | Solow. **Notación de Droller no vista** |

Ojo con la notación: la ayudantía 5 llama β al salto y las láminas lo llaman γ; en el Control 3, γ es el exponente del aprendizaje. Escribe al inicio qué es cada letra según el enunciado.

## 3. Cómo estudiar

### 3.1 Sesión tipo de 45 min (plantilla; no agrega sesiones)

| Min | Qué hacer |
|---|---|
| 0-2 | Sin apuntes: nombrar el modelo, qué se mueve y qué queda fijo |
| 2-10 | Hoja en blanco: agentes → problema de cada uno → CPO → equilibrio → SCB |
| 10-14 | Comparar con la pauta; marcar cada corte: no sabía / sabía y no apareció / no justifiqué |
| 14-17 | Ver **solo** el paso del primer corte; cerrar la pauta |
| 17-25 | Ejemplo con pasos que se quitan: copiar el enunciado y completar tú los dos últimos pasos; después los cuatro últimos; después todo |
| 25-35 | Una pregunta de prueba del modelo vecino o mezclada, con reloj |
| 35-40 | Corregir |
| 40-43 | Ecuación → gráfico → una frase de mecanismo → nivel contra tasa |
| 43-45 | Anotar 1-2 errores y dejarlos como tarjeta para el repaso |

Regla de cada flecha: escribir «porque…» con la ecuación. Si no puedes en 3 minutos, mira una línea de la pauta, no la solución entera. Claude no resuelve primero.

### 3.2 Qué hacer dentro de cada bloque ya agendado (`PROY\datos\agenda\semanas\`)

**Mié 30-12, 13:30-14:00 · ayudantía 5, preg. 1 a 7** (⭐)
- 0-2: escribir de memoria la cadena: bien final → demanda de x_i → monopolista → p → π.
- 2-20: resolver a libro cerrado (preg. 1-2: 5 min; 3-5: 8 min; 6-7: 5 min). Si te trabas 3 min, mirar solo esa línea y marcarla.
- 20-27: corregir con la pauta oficial.
- 27-30: rehacer en blanco el paso marcado.

**Lun 4-01, 12:50-13:20 · ayudantía 5, preg. 8 a 11** (⭐)
- 0-3: de memoria p, π y π = α(1−α)Y (recupera lo del 30-12).
- 3-18: resolver 8 a 11; en la 11, una frase por término.
- 18-24: corregir.
- 24-30: cerrar la pauta y derivar P_A = π/(r − n + μL_A(1−γ)); terminar con «en Romer es distinto porque…».

**Lun 4-01, 13:45-14:15 · Control 3 a libro cerrado** (⭐)
- 0-20, en este orden: preg. 6 (h/A) 5 min, 5 (y(t)) 6 min, 7 (tasa) 3 min, 2 (arbitraje) 3 min, 3-4 (agregación) 2 min, 1 (precio, ya practicado) 1 min.
- 20-27: corregir con `MAT\2026-12-23-control-3-romer-pais-en-desarrollo-solucion.md` (es solución propia, no pauta de Droller).
- 27-30: dibujar ḣ/h contra h/A y ln y en el tiempo al subir u.

**Vie 8-01, 08:15-09:25 · simulacro sin la pregunta 4** (70 min)
- Preg. 1 a 3: 40 min. Alternativas: 15. Respuesta breve: 8. Revisión: 7.
- En cada alternativa, una línea de porqué y seguridad de 0 a 100. No abrir la pauta.

**Sáb 9-01, 09:30-10:30 · corrección**
- 0-25: corregir con la pauta; clasificar cada punto perdido (las tres marcas de 3.1).
- 25-60: rehacer en blanco lo que salió bajo 60 %, primero lo que vale más puntos. Si sobra: preguntas propias 1 o 2.

**Dom 10-01, 09:30-10:00 · víspera**
- 0-15: h/A y y(t). 15-30: arbitraje, P_A y crecimiento esperado. Nada nuevo.
- Solo si se pasó Ramsey (hasta 10:15): escribir la regla de Keynes-Ramsey y decir qué es cada término.

**Repaso diario (ya agendado, compartido con otros ramos)**
- Si en la tanda toca Macro, responder a mano, completo, antes de ver la pauta.
- Las preguntas propias de abajo sirven como material; una por día como máximo, mezclando modelos. Orden sugerido: 1, 4, 2, 6, 3, 5.
- Después de cada clase hasta el 7-01: pedir 1 o 2 tarjetas de lo nuevo.

### 3.3 Las horas no alcanzan para todo

- Lo agendado (4 h 10, unas 5 h 40 con su parte del repaso) apunta según `horas-pep2.md` a 5,2 (4,7 a 5,4). Es juicio de Claude, no una medición, y la meta de `plan-enero.md` es 70 de 100.
- Motivos: (1) no hay bloque para lo que se pase entre el 28-12 y el 7-01; (2) Ramsey solo tiene 15 min en la víspera, que alcanzan para repasar y no para aprenderlo (`horas-pep2.md` §4 registra que una sesión de materia nueva tomó 88 min en vez de 46); (3) los bloques de 30 min de la ayudantía 5 quedan justos para resolver y corregir; (4) si la PEP 2 incluye Solow, no hay bloque para él.
- Si falta tiempo: primero los tres bloques ⭐; lo primero que se corta, según el plan, es el simulacro si entra Ramsey.
- Preguntar esta semana al profesor: si entra Solow, si entra Ramsey y el formato.

## 4. Seis preguntas propias (responder antes de ver §5)

No son del profesor. Imitan su estilo y evitan los números del simulacro.

**P1 (12 pts).** Schumpeter. (a) Demuestre qué fracción de Y se paga al trabajo, cuál al capital (r·x) y cuál queda como ganancia del monopolista. (b) Calcúlelas con α = 0,4 y verifique que suman 1. (c) ¿Por qué hay ganancia si el bien final es competitivo?

**P2 (14 pts).** Schumpeter en el SCB: r = 0,08, n = 0,01, salto γ = 0,2, μL_A = 0,1 (probabilidad agregada de innovar). (a) Encuentre g y la tasa de crecimiento de P_A, justificando. (b) Exprese P_A en función de π. (c) ¿Cuánto valdría P_A/π sin riesgo de reemplazo y con π creciendo solo a n, como en Romer, con los mismos r y n? Interprete.

**P3 (12 pts, alternativas con una línea de justificación).** En Schumpeter con φ < 1, s_R sube para siempre. Entonces:
(a) la tasa de crecimiento sube para siempre; (b) sube en la transición, vuelve a λn/(1−φ) y A queda en un nivel más alto; (c) no cambia ni la tasa ni el nivel; (d) sube para siempre solo si γ es grande.
Además: con λ = 0,75, φ = 0,5 y n = 0,01, ¿cuánto es g?

**P4 (14 pts).** País en desarrollo en su SCB, con g = 0,02, γ = 0,5, α = 1/3. μ se duplica para siempre. (a) ¿Cuánto cambia h/A de SCB? (b) ¿Cuánto crece h justo después del cambio? (c) ¿Cuánto crece y en ese instante? (d) ¿Y en el largo plazo? (e) ¿Cuánto más alto queda y, respecto de la senda sin cambio?

**P5 (12 pts).** Romer con x_j = x y K = Ax. (a) Llegue a Y = K^α(AL_Y)^(1−α). (b) Demuestre que π = α(1−α)Y/A. (c) Con K y L_Y fijos, A se duplica y α = 1/3: ¿qué pasa con la ganancia de cada monopolista? ¿Por qué?

**P6 (12 pts, respuesta breve).** Para Solow con A, país en desarrollo, Romer y Schumpeter: ¿cambia la tasa de crecimiento del producto por trabajador de largo plazo una subida permanente de (i) s, u o s_R, según el modelo; (ii) n? Explique la diferencia en tres frases.

## 5. Pautas

Verificadas a mano contra las ecuaciones de la ayudantía 5 (pauta oficial), las láminas schumpeterianas y la solución propia del Control 3. No las revisó el profesor.

**P1.** (a) CPO del trabajo: w = (1−α)Y/L_Y → wL_Y = (1−α)Y. CPO de x: p = αY/x → px = αY. El monopolista cobra p = r/α → r·x = (α/p)·px = α·αY = α²Y. π = px − rx = αY − α²Y = α(1−α)Y. Suma: (1−α) + α² + α(1−α) = 1. (b) Trabajo 0,60; capital 0,16; ganancia 0,24. (c) El que tiene poder de mercado es el intermedio: la patente le deja cobrar p > r; esa ganancia es el premio por innovar.

**P2.** (a) g = γμL_A = 0,02. π = α(1−α)Y crece a g + n = 0,03, y en el SCB r = π/P_A + Ṗ_A/P_A − μL_A es constante, así que π/P_A es constante y P_A crece a 0,03. (b) r = π/P_A + 0,03 − 0,10 → P_A = π/(0,08 − 0,03 + 0,10) = π/0,15 ≈ 6,67π. Chequeo: r − n + μL_A(1−γ) = 0,07 + 0,08 = 0,15. (c) π/(r − n) → 1/0,07 ≈ 14,3. Con reemplazo la patente vale menos de la mitad: se descuenta más fuerte. La comparación deja r y π iniciales iguales; no es un equilibrio completo de Romer.

**P3.** (b). E[Ȧ/A] = γθL_A^λ/A^(1−φ). Al saltar L_A sube la tasa; como A crece más rápido y φ < 1, el término cae hasta volver a λn/(1−φ). g = 0,75·0,01/0,5 = 0,015. γ no aparece.

**P4.** (a) h/A = (μe^(ψu)/g)^(1/γ) → se multiplica por 2^2 = 4. (b) ḣ/h = μe^(ψu)(A/h)^γ: antes era g; con μ doble y h/A aún igual es 2g = 0,04. (c) y = h·k̃^α, con k̃ = K/(hL). k̃̇/k̃ = s·k̃^(α−1) − δ − n − ḣ/h = (n+g+δ) − δ − n − 0,04 = −0,02. g_y = 0,04 + (1/3)(−0,02) ≈ 0,0333. (d) g = 0,02. (e) y = h·(s/(n+g+δ))^(α/(1−α)): solo cambia h/A, así que y queda 4 veces arriba.

**P5.** (a) Y = L_Y^(1−α)·A·x^α = L_Y^(1−α)·A·(K/A)^α = K^α(AL_Y)^(1−α). (b) Ingreso total de los intermedios Apx = αY; con p = r/α, π = (1−α)px = α(1−α)Y/A. (c) Y se multiplica por 2^(1−α) y π por 2^(−α) = 2^(−1/3) ≈ 0,79: baja. El producto sube, pero se reparte entre el doble de firmas. Es un ejercicio de K fijo; en equilibrio general r y K se ajustan.

**P6.** (i) No en ninguno (con φ < 1): solo nivel y transición. (ii) Solow y país en desarrollo: la tasa sigue en g; más n baja el nivel. Romer y Schumpeter: g = λn/(1−φ), más n sube la tasa. Porque en los dos primeros la tecnología de frontera viene de fuera del modelo y en los otros depende de cuántos investigan.

## 6. Cinco recursos externos

Ninguno es del curso ni usa exactamente su notación. No encontré una guía universitaria con solución sobre h < A que coincida con el Control 3.

| Recurso | Sirve para | Límite |
|---|---|---|
| [Oslo ECON4351, examen repetido 2023 con solución](https://www.uio.no/studier/emner/sv/oekonomi/ECON4351/previous-exams/econ4351_2023h_postponed_solutions.pdf) | Pregunta 3, Schumpeter: precio, monopolista, arbitraje de I+D | Monopolio de un período y gasto en I+D en bienes, no la versión Jones-Vollrath |
| [Lei Pan, problem set de Romer con solución](https://leipanecon.github.io/teaching/Problem%20set%204%20solution_romer.pdf) | No rivalidad, SCB, derivaciones paso a paso | Tiempo discreto, sin monopolistas y con efecto escala |
| [David Romer, Berkeley 202A, pauta PS5](https://eml.berkeley.edu/~dromer/e202a_sp99/ps5answers.pdf) | g_A con θ < 1, análogo a λn/(1−φ) | Posgrado, otra notación |
| [Levi Crews, UCLA ECON 164, semana 8](https://www.levicrews.com/files/e164_week8a.pdf) | Adopción de tecnología desde la frontera con capital humano | Láminas, no guía resuelta |
| [Lei Pan, problem set de Ramsey con solución](https://leipanecon.github.io/teaching/Problem%20set%203%20solution_rck.pdf) | Solo si entra Ramsey | Avanzado; revisé el enunciado, no toda la solución |

## 7. Fuentes sobre cómo estudiar

| Fuente | Efecto | Qué leí |
|---|---|---|
| Barbieri, Miller-Cotto, Clerjuste y Chawla (2023), [metaanálisis de ejemplos resueltos en matemática](https://oaks.kent.edu/hcri/meta-analysis-worked-examples-effect-mathematics-performance) | g = 0,48 (55 estudios). Con consignas de autoexplicación el efecto fue menor; mejor ejemplos correctos que erróneos | Resumen |
| Renkl, Atkinson, Maier y Staley (2002), [de ejemplos a problemas quitando pasos](https://eric.ed.gov/?q=Renkl+Atkinson+%22From+Example+Study+to+Problem+Solving%22+smooth+transitions) | Proponen quitar pasos gradualmente | Solo el resumen truncado, sin resultados. Que convenga quitar primero los últimos lo vi en un buscador, no lo verifiqué |
| Bisra y otros (2018), [metaanálisis de autoexplicación](https://gwern.net/doc/psychology/spaced-repetition/2018-bisra.pdf) | g = 0,55 (69 efectos) | Resumen y tabla de resultados |
| Brunmair y Richter (2019), [metaanálisis de intercalado](https://www.psychologie.uni-wuerzburg.de/fileadmin/06020400/2019/Brunmair_Richter_in_press__2019_META-ANALYSIS_OF_INTERLEAVED_LEARNING.pdf) | General g = 0,42; matemática g = 0,34 [0,11; 0,57] | Resumen y pasaje de resultados (versión en prensa) |
| Rohrer, Dedrick, Hartwig y Cheung (2020), [ensayo de intercalado en matemática](https://gwern.net/doc/psychology/spaced-repetition/2019-rohrer.pdf) | d = 0,83 (61 % contra 38 %) | Resumen y un pasaje; alumnos de 7.º básico |
| Yang, Luo, Vadillo, Yu y Shanks (2021), [pruebas de práctica en el aula](https://gwern.net/docs/spacedrepetition/2021-yang.pdf) | g = 0,499 (222 estudios) | Resumen |
| Karpicke y Blunt (2011), [recuperar contra hacer mapas conceptuales](https://www.bates.edu/research/files/2018/07/science.1199327.full_.pdf) | Recuperar rindió más, también en inferencias | Resumen e introducción; textos de ciencias, no modelos |

Lectura para este caso (inferencia mía): la hoja en blanco y las pruebas pasadas tienen el apoyo más directo. Los ejemplos resueltos sirven para entrar a un paso que no sale. Como el efecto de los ejemplos fue menor con consignas de autoexplicación, el «porque» va al corregir, sin alargar el estudio del ejemplo. Conectar ecuación, gráfico y mecanismo lo sostengo en cómo corrige Droller; **no** encontré ni abrí un estudio que lo mida en macro.

## 8. Dudas

1. Alcance y formato de la PEP 2: sin confirmar (Solow, Ramsey, temas 8 a 13 del programa).
2. Sin nota ni puntaje por pregunta de la PEP 1: no se sabe qué falló ahí.
3. Las clases registradas de Macro llegan hasta comienzos de noviembre; lo posterior lo inferí de láminas, ayudantía 5 y Control 3.
4. Los apuntes de Ramsey del año pasado son manuscritos sin texto extraíble: no los revisé.
5. El 6,7 del Control 2 fue en pareja y el Control 3 en parejas y con IA: no miden lo que sale solo.
