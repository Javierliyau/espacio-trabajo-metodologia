# Plan de arranque y ajustes al plan de enero (propuesta, 27-12-2026)

Parte de `datos/agenda/plan-enero.md`, `horas-pep2.md` y las semanas del 28-12, 4-01 y 11-01. No cambia la agenda ni suma minutos. No repite lo que ya está en las fichas 16, 20, 21 y 28.

## 1. El problema es partir

Del propio plan: lunes a miércoles se cumple 50 %, jueves a domingo 26 %, desde las 17:00 1 de 24. Son asociaciones, no causas, pero mandan dónde poner la ayuda: en los días flojos y antes de las 17:00.

### Sistema de 3 pasos

**Paso 1. Una frase la noche anterior** (va dentro del cierre de 2 min que ya existe).

> «Cuando **[termine la clase de X / llegue a la biblioteca]**, abro **[archivo]** y escribo a mano la primera línea de **[tarea]**. Si pienso "lo hago después", **escribo solo la pregunta**.»

- El disparador es un hecho (termina la clase), no solo una hora.
- Planes «si-entonces»: d = 0,65 sobre lograr la meta en 94 estudios; d = 0,61 sobre el problema de no empezar (F1).
- Nombrar el obstáculo antes (contraste mental + si-entonces): g = 0,34, con posible sesgo de publicación (F2).

**Paso 2. Una cita con otra persona a hora fija.**

- Un compañero, en la biblioteca o por videollamada: al empezar, cada uno dice qué va a hacer (1 min); al terminar, manda foto de la hoja con su puntaje.
- No hace falta que estudien el mismo ramo.
- Citas propuestas (dentro de ventanas que ya tiene el plan):

| Cuándo | Hora | Por qué |
|---|---|---|
| lun y mié | 11:20 (sale de Macro) | El compañero puede ser del curso |
| jue 31-12 | 12:50 | Día flojo |
| vie 8-01 | 08:15 | Simulacro de Macro, la sesión ⭐ en día flojo |
| sáb 9-01 | 09:30 | Corrección del simulacro |

- Evidencia: en un experimento de campo (n = 774), pagar por ir al gimnasio **solo si iba con un amigo** dio cerca de 35 % más visitas que pagar por ir solo (F3). Es gimnasio con dinero, no estudio.
- Para «estudiar con alguien mirando» (body doubling) no encontré ensayos controlados con estudio; lo que hay es encuesta y un piloto. Tratarlo como prueba de dos semanas.
- Si nadie puede: mandar a alguien el mensaje «parto a las 11:20, te mando foto a las 11:40». Anotar y reportar el avance ayudó en general (d = 0,40, más si se informa a otro y queda escrito) (F4).

Mensaje listo:
> ¿Te tinca estudiar juntos hasta las PEP? Lunes y miércoles a las 11:20, 30-60 min, cada uno lo suyo. Al final nos mostramos lo que salió. Si un día no puedes, avisas y ya.

**Paso 3. Partir con una sola pregunta del repaso, y que la racha cuente partidas.**

- La primera cosa del día es siempre **una** pregunta de «repaso». Con eso el día ya cuenta. Después se sigue o no.
- La racha cuenta **días en que partiste**, no minutos ni notas. Marca visible en papel.
- **2 comodines por semana**. Las metas con reservas limitadas se sostienen mejor tras un fallo (F5). Ver una racha rota baja las ganas de seguir, menos si se puede reparar (F6).
- Puntaje a la vista: el de cada pregunta (ya lo da `repaso.py`).
- Recompensa inmediata al cerrar el bloque: algo chico que elijas (música, café, un capítulo). El disfrute inmediato predice persistir más que el premio lejano (F7); juntar un gusto con la tarea subió 10-14 % la probabilidad de ir al gimnasio en la semana (F8).
- **El descanso no es premio**: la recompensa es un extra. El descanso protegido se toma igual, se haya cumplido o no (por la culpa que ya afecta el sueño o el ánimo).

## 2. Reglas de espaciado para 8 a 18 días

Desde el 28-12: Econometría 10 días (7-01, provisional), Macro 14, Micro 17, Historia 18.

| Regla | Número | Base |
|---|---|---|
| Separación entre primer estudio y repaso | Prueba a 1-3 semanas: 2 a 5 días. **Es inferencia mía**: se midió 1 día para 7 días de plazo y 11 días para 35 (F9, datos triviales, un solo repaso) | F9 |
| Reaprendizaje | 1 recuerdo correcto por sesión, en al menos 3 sesiones en días distintos | F10 |
| Los intervalos de `repaso.py` (2, 5, 10...) | **Dejarlos**: un acierto el 29-12 vuelve el 31-12, el 5-01 y, si la prueba es después, el 15-01. Ya da 3 encuentros antes de la prueba en la mayoría | plan |
| Tarjetas nuevas | Crear al menos 3 días antes de la prueba, para verlas 2 veces | inferencia |
| Intercalar | Mezclar tipos de ejercicio **dentro** de un ramo (g = 0,42 global, 0,34 en matemática; en textos expositivos, ambiguo). **Entre ramos no encontré evidencia**: ordenar por fecha y peso | F11 |
| Preguntar antes de leer (pretest) | Sirve para lo preguntado (g = 0,54), casi nada para lo demás (g = 0,04). Usarlo en tarjetas de materia nueva, leyendo después la respuesta | F12 |
| Sueño | No recortarlo para estudiar. Lo que se asoció con la nota fue el sueño de la semana y el mes previos, no el de la última noche (F13); cada hora extra de sueño promedio, +0,07 de GPA (F14); en escolares, la noche que se sacrifica sueño por estudiar va seguida de más problemas al día siguiente (F15). Todo correlacional | F13-F15 |

## 3. Cambios concretos al plan vigente

Ordenados por importancia. Ninguno suma minutos.

| # | Qué | Cuándo | Por qué | Qué sale a cambio |
|---|---|---|---|---|
| 1 | El repaso pasa a ser **lo primero** de cada día y abre con 1 pregunta | Todos los días (hoy el 28-12 va después de los mensajes y el 4-01 después del simulacro) | Es la tarea más chica: sirve de arranque | Cambia el orden, nada más |
| 2 | Agregar las citas con otra persona (tabla del paso 2) | lun, mié, jue 31, vie 8, sáb 9 | El problema es partir | Estudiar solo en esas horas |
| 3 | Frase si-entonces en el cierre | Cada noche | F1, F2 | Reemplaza pensar «qué hago mañana» |
| 4 | Si Econometría pasa al jue 14: **no** poner el simulacro de Historia el jue 14 de 17:45 a 18:45 | Solo en ese escenario | Tarde, jueves y después de dos pruebas: la peor combinación de tus datos | El simulacro de Historia se queda el mié 13 a las 13:30; el repaso de Econometría toma las 11:25 y el rehacer de Micro (25 min) se junta con la corrección del mar 12 |
| 5 | Días con 4 ítems (30-12, 4, 5, 6-01): mostrar máximo 3 | Esas fechas | Los planes largos te frenan | 30-12: el envío de Bauman se hace como trámite al salir de clase. 4-01: las dos sesiones de Macro son un solo ítem. 5-01: el mensaje a Droller, trámite. 6-01: anotar comentarios queda dentro de la clase. Es presentación: la carga no baja, y según tus datos el número de tareas casi no cambia el resultado |
| 6 | No aceptar clases particulares la víspera de prueba o presentación; máximo 1 por semana en semanas de PEP (tope que ya trae `clases-particulares/reglas.json`) | 5-01 (presentas el 6), 6-01, 10-01, 13-01, 14-01 | Proteger sueño y simulacros | Ofrecer otro horario. La única confirmada (lun 28, 15:00) no cambia |

Sin cambios: tope diario, feriado del 1-01, días libres, ⭐ y orden entrega → prueba cercana → repaso.

## 4. Si se pierde un día

1. Gastar un comodín. La racha sigue. Perder una oportunidad no afectó de forma apreciable la formación de un hábito (F16).
2. No recuperar en la tarde, ni duplicar el día siguiente.
3. Si lo perdido era ⭐, ocupa el lugar de algo no ⭐ en la mañana del próximo lunes a miércoles. Si no era ⭐, se suelta. Entregas con plazo van siempre.
4. Dos días seguidos: al tercero solo 1 pregunta, con la otra persona a hora fija.
5. Sin autocastigo: culparse del corte hace que pese más (F6).

## 5. Ansiedad y movimiento

- **Escritura expresiva antes de la prueba:** no contar con ella. El estudio famoso (Ramirez y Beilock 2011) **no se replicó** (F17). Si te calma, 10 min no hacen daño, pero no es parte del plan.
- Las intervenciones para ansiedad ante pruebas sí mostraron efecto (ansiedad g = -0,76; rendimiento g = 0,37), con sesgo de publicación y reportes débiles; la más apoyada es la conductual, que se hace con un profesional (F18).
- **Ejercicio:** un metaanálisis halló mejor memoria con ejercicio antes o después de estudiar, mayor si es después (F19). Calza con los 20-30 min del descanso: ponerlos después del bloque.
- Pausas: ver ficha 20.

## 6. Retractado o que no se debe usar

- **Ariely y Wertenbroch 2002** (plazos autoimpuestos): **retractado el 2-09-2026** (registro Crossref, F20). La ficha 28 ya lo dice. Por eso este plan no usa compromisos con multa ni plazos propios como si estuvieran probados.

## 7. Fuentes

«Completo» = tuve el texto y leí las partes relevantes, no necesariamente entero. Retractaciones: consulté Crossref para F1 (metaanálisis original), F2-F9, F11-F19; ninguna registrada. F10 (guía web) no tiene registro ahí.

| F | Fuente | Efecto | Qué leí |
|---|---|---|---|
| F1 | Gollwitzer y Sheeran, «Implementation Intentions» (resumen de su metaanálisis de 2006). https://cancercontrol.cancer.gov/sites/default/files/2020-06/goal_intent_attain.pdf | d = 0,65; no empezar d = 0,61 | Completo del resumen de autores, no el metaanálisis original |
| F2 | Wang, Wang y Gai 2021, Front. Psychol. https://doi.org/10.3389/fpsyg.2021.565202 | g = 0,336; 21 estudios | Completo |
| F3 | Gershon, Cryder y Milkman 2025, Manag. Sci. 71(1). https://econpapers.repec.org/RePEc:inm:ormnsc:v:71:y:2025:i:1:p:584-594 | ~35 % más visitas | Resumen |
| F4 | Harkin et al. 2016, Psychol. Bull. https://doi.org/10.1037/bul0000025 | d = 0,40; 138 estudios | Resumen |
| F5 | Sharif y Shu 2021, OBHDP. https://anderson-review.ucla.edu/wp-content/uploads/2021/03/Sharif-Shu_EmergencyReserveFailure_OBHDP2019.pdf | Más persistencia tras fallar con reservas | Completo |
| F6 | Silverman y Barasch 2023, J. Consum. Res. https://udspace.udel.edu/items/42ce576b-8e1f-429a-8541-e29e48dbcfbb | Racha intacta > rota; 7 estudios | Resumen |
| F7 | Woolley y Fishbach 2017, PSPB. https://doi.org/10.1177/0146167216676480 | Sin cifra en el resumen | Resumen |
| F8 | Kirgios et al. 2020, OBHDP. https://faculty.wharton.upenn.edu/wp-content/uploads/2017/07/TemptationBundling.pdf | +10-14 %; n = 6.792; enseñar la técnica agregó poco sobre solo dar el audiolibro | Completo |
| F9 | Cepeda et al. 2008, Psychol. Sci. https://escholarship.org/uc/item/0kp5q19x | Brecha óptima 1, 11, 21, 21 días para plazos 7, 35, 70, 350; +10 % y +59 % frente a no espaciar (7 y 35 días) | Completo (versión en prensa) |
| F10 | Dunlosky, Greve, Badali, Wissman y Rawson, guía de reaprendizaje sucesivo. https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-successive-relearning-dunlosky-greve-badali-wissman-rawson.pdf | Recomendación práctica | Completo |
| F11 | Brunmair y Richter 2019, Psychol. Bull. https://www.psychologie.uni-wuerzburg.de/fileadmin/06020400/2019/Brunmair_Richter_in_press__2019_META-ANALYSIS_OF_INTERLEAVED_LEARNING.pdf | g = 0,42; matemática 0,34 | Completo (en prensa) |
| F12 | St. Hilaire, Chan y Ahn 2024, Psychon. Bull. Rev. https://par.nsf.gov/servlets/purl/10511812 | g = 0,54 / 0,04 | Completo |
| F13 | Okano et al. 2019, npj Sci. Learn. https://doi.org/10.1038/s41539-019-0055-z | ~25 % de la varianza; n = 88 | Resumen |
| F14 | Creswell et al. 2023, PNAS. https://www.cmu.edu/dietrich/psychology/behavioral-health-lab/Papers%20and%20CV/Creswell%20et%20al.,%202023%2054.pdf | +0,07 GPA por hora | Completo |
| F15 | Gillen-O'Neel, Huynh y Fuligni 2013, Child Dev. https://doi.org/10.1111/j.1467-8624.2012.01834.x | n = 535 escolares | Resumen |
| F16 | Lally et al. 2010, Eur. J. Soc. Psychol. https://doi.org/10.1002/ejsp.674 | 18-254 días; un fallo no pesó | Resumen |
| F17 | Camerer et al. 2018, Nat. Hum. Behav.; registro https://forrt.org/flora-replication-atlas/doi/10.1126/science.1199427/ | Réplica fallida | Registro de la réplica; original solo resumen |
| F18 | Huntley et al. 2019, J. Anxiety Disord. https://doi.org/10.1016/j.janxdis.2019.01.007 | g = -0,76 / 0,37; 44 ensayos | Resumen |
| F19 | Qazi et al. 2024, Front. Cogn. https://doi.org/10.3389/fcogn.2024.1367569 | Sin cifra citada (ilegible en mi extracción) | Resumen |
| F20 | Aviso de retractación, Psychol. Sci. https://doi.org/10.1177/09567976261488042 ; análisis https://datacolada.org/138 | Retractado | Metadatos Crossref; entrada de Data Colada resumida |

## 8. Dudas

1. **Econometría 7-01 es provisional.** Confirmarlo cambia el cambio 4.
2. Las horas de Macro, Micro e Historia son asumidas.
3. ¿Hay alguien que pueda las mañanas de lunes y miércoles? Sin eso, el paso 2 queda en el mensaje de aviso.
4. El 50 % / 26 % puede reflejar qué tareas se ponían cada día, no solo el día.
5. No sé qué clases particulares nuevas pueden llegar.
6. Casi ningún estudio de arranque, rachas o compañía es con universitarios preparando pruebas a dos semanas. Son apuestas razonables; revisar el 4-01: ¿cuántos días partiste de los 7?
7. No pude abrir las versiones de editorial de Rawson 2022, Higham 2022 ni el metaanálisis Sheeran 2024; no los uso.
