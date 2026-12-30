# Plan de enero 2027 (PEP 2)

Creado el **vie 25-12-2026** por Claude. **Reemplaza a `plan-diciembre.md` para todo lo que viene desde el dom 27-12.** Las fechas mandan desde `calendario.md`; el día a día está en `semanas/2026-12-28.md`, `2027-01-04.md` y `2027-01-11.md`.

## 1. Por qué es distinto a los planes anteriores

- **Dato corregido el 26-12:** de los planes anteriores se marcó como hecho el **37 %** de las tareas (91 de 247), sin contar las 287 que se movieron de día. El «15 %» de antes contaba las movidas como no hechas. **Lo que más separa es cuándo:** lunes a miércoles, 50 %; jueves a domingo, 26 %; desde las 17:00, 1 de 24. La cantidad de tareas por día casi no cambia el resultado. Por eso dos sesiones ⭐ de Macro pasaron del fin de semana al mié 30-12 y al lun 4-01, y la de Historia salió de la tarde del jueves. El máximo de 4 tareas y 2 h 35 por día se mantiene por prudencia. Se revisa con `agenda.py cumplimiento`.
- En las pruebas corregidas, la respuesta final está bien ~86 % de las veces, pero la **justificación solo 38 a 50 %**. Por eso todo es escribir la respuesta completa y corregirla con pauta, no releer.
- Dos piezas, nada más: **repaso diario** (10 min, 2 preguntas, lo primero del día) y **un simulacro con reloj por ramo**, 3 a 4 días antes de la prueba, con dos vueltas: hacerlo y rehacer lo que salió bajo 60 %.

- **Cada sesión tiene hora** (25-12), dentro de las ventanas del protocolo y sin chocar con clases. Si un día no calza, se conserva el orden de las tareas, no la hora. **Recalculado el 29-12:** unas 21 h 20 desde el 30-12, contando informe y trámites; 15 h 50 son para las cuatro PEP. **Detalle, mínimo (⭐) y cálculo: `horas-pep2.md`.**
- El informe 43 sigue el plan v7 (unas 4 h 25) y no el del 20-12. Lo que se liberó fue a Econometría (mar 29-12) y Macro (mié 30-12 y lun 4-01: la ayudantía 5 de Schumpeter y el Control 3, que son lo más probable según `material/macroeconomia-ii/2026-12-25-prediccion-pep-2-provisional.md`).

## 2. Qué se juega en cada ramo

| Ramo | Qué falta | Fecha | Meta en el simulacro | Dónde se ganan puntos |
|---|---|---|---|---|
| Econometría II | PEP 2, 40 %, **online**, toda la materia · taller ARIMA/SARIMA el jue 31-12, optativo y sin nota | **vie 8-01**, hora por confirmar | 70 de 100 | Ejercicios de Wooldridge hechos con lápiz (en la PEP 1 cayeron del libro), correlogramas y justificar con números |
| Macroeconomía II | PEP 2, 35 % | lun 11-01, 09:50 | 70 de 100 | 54 de 100 puntos fueron demostraciones en la PEP 1: escribirlas de memoria |
| Microeconomía II | PEP 2, 35 % | jue 14-01, 13:45 | 42 de 60 | Oligopolio y colusión fue lo más débil en 2026-1, sobre todo por tiempo: partir por el matemático de 20 puntos |
| Historia Económica | PEP 2, 30 % | vie 15-01, 11:25 | 70 de 100 | La PEP 1 fue un **4,2** y no se sabe por qué: sin ver la corregida, se estudia a ciegas. Con el resto en 6,0 hace falta un **4,5** para terminar con 5,0 |
| Política Económica | Presentación e informe 43 | mié 6-01 · mié 13-01 | — | Se trabaja en su propio proyecto (`/retomar informe-43`) |
| Sociología Económica | **Mandar el PPT de Bauman (ya está hecho)** | hasta el mié 6-01 | — | Hasta +0,5 en la nota parcial más baja: **hasta +0,25 en la nota final por unos 15 minutos**. Antes de mandarlo, comprobar en el libro las 2 citas que quedaron pendientes el 22-12 |

**Qué predicción vale en cada ramo y dónde se practica cada tema:** [`mapa-predicciones-pep2.md`](mapa-predicciones-pep2.md).

## 3. Reglas

1. **Repaso diario:** escribe «repaso» en el chat. Una pregunta a la vez, a mano, con tu seguridad de 0 a 100 antes de ver la pauta. El sistema elige qué toca y cuándo vuelve.
2. **Día malo:** una sola pregunta (5 min). Lo no hecho no se acumula.
3. **Simulacros:** con reloj y sin apuntes. La PAUTA se abre solo al terminar. No los mires antes: pierden su valor.
4. **Si falta tiempo, el orden es:** entrega con plazo → prueba más cercana → repaso → lo demás.
5. **Sin materia nueva la víspera.** El descanso protegido no se negocia.
6. **Después de cada clase hasta el 7-01:** pedir en el chat 1 o 2 tarjetas de lo nuevo. **Los simulacros de Macro y Micro no cubren lo que se pase entre el 28-12 y el 7-01.**

**Simulacros** (enunciado y PAUTA en PDF, en `datos/material/<ramo>/`): `2026-12-25-simulacro-pep-2-droller` · `…-mundaca` · `…-pfeng` · **Econometría:** `2026-12-29-banco-wooldridge-pep2` y `2026-12-29-simulacro-2-pep2-wooldridge` (a mano) y `2026-12-30-ensayo-pep2-practico-r/` (en R) · **Historia:** `2026-12-26-simulacro-pep-2-robles`, **provisional**: sale de las lecturas 11 a 14 y de las láminas 10 y 11, y su formato y puntajes son supuestos. También hay **8 tarjetas** (Bretton Woods, comercio y desarrollo, fin de la planificación, China, época dorada, petróleo y estanflación), hechas con las lecturas obligatorias y las láminas. **Láminas 10 (época dorada) y 11 (crisis del petróleo) guardadas el 28-12** y sumadas al simulacro y a las tarjetas (HI11 y HI12).

**Fecha de Econometría: vie 8-01, online, hora por confirmar** (el 30-12 pasó del jue 7 al vie 8). El jue 7 en la mañana, lo más probable es un taller de práctica parecido a la PEP, con IA permitida. Las semanas ya están movidas: la mini-prueba de Macro queda el sáb 9 y la HI05 de Historia el mar 12.

**Si llega una guía de Historia** (la de la PEP 1 llegó 7 días antes; revisar el vie 8-01): pegarla en el chat ese mismo día. Claude la cruza con las 8 tarjetas y el simulacro, escribe las que falten y cambia las preguntas. **Lo que diga la guía manda sobre el simulacro.** **Formato avisado el 29-12 por el curso:** trae **alternativas** y quizás es individual (sin confirmar). El simulacro solo tiene desarrollos y conceptos: le falta una parte de alternativas.

## 4. Mensajes listos para copiar

> **28-12, decisión del estudiante:** no quiere escribirles a los profesores con preguntas. Espera lo que digan en clase o por correo y avisa. No proponer estos mensajes de nuevo; sigue vigente solo lo del PPT de Bauman (Ana y el envío a Sociología).

**A Ana (lun 28):**
> Hola, Ana. El PPT de Bauman quedó listo sobre tu diseño (12 láminas). ¿Me das el visto bueno para mandarlo? El plazo es el miércoles 6 de enero y puede subir hasta 0,5 la nota más baja. Si no me dices nada raro, lo mando el miércoles 30 a nombre de los dos.

**Al profesor de Sociología (mié 30)** · roberto.hernandez@usach.cl · asunto: «material de la exposición» · adjuntar `material/sociologia-economica/exposiciones/Consumismo_Bauman_Nacif_Li-Yau.pptx`
> Estimado profesor: adjunto la presentación voluntaria sobre consumismo (Zygmunt Bauman), que preparé con Ana Nacif, según la Propuesta 1. Cualquier comentario es bienvenido. Saludos.

**A Econometría, profesor o ayudante (lun 28):**
> Estimado profesor: ¿ya están definidos el día y la hora de la PEP 2? También quería confirmar cuánto dura, si se pueden usar apuntes y R, y si se responde a mano o en un archivo. Muchas gracias.

**Al profesor de Historia (lun 28)** · claudio.robles@usach.cl
> Estimado profesor: me gustaría revisar mi PEP 1 corregida para entender en qué fallé antes de la PEP 2. ¿Cuándo podría verla? También quería confirmar qué temas y lecturas entran el viernes 15 de enero, y si se rinde en pareja y con apuntes, como la anterior. ¿Subirá una guía de preguntas, como la de la PEP 1? Por último, ¿dónde puedo bajar las láminas posteriores a la de América Latina y la crisis de 1929? Muchas gracias.

**A la profesora del Taller: ya no hace falta, respondió por correo el 29-12** · · marisol.olivares@usach.cl
> Estimada profesora: muchas gracias por el material. ¿Cuál es el plazo para entregar la minuta y qué día serían las presentaciones? También quería confirmar que en el J3 hacemos la minuta en pareja sobre la exposición de OPPES, y qué evaluación completa el 30 % restante de la nota. Saludos.

**Al profesor de Macro (lun 28, o en la clase):**
> Estimado profesor: ¿qué temas entran en la PEP 2 del lunes 11 de enero? ¿Mantiene el formato de la PEP 1 (desarrollo, alternativas y una respuesta breve)? Muchas gracias.

**A quien haya tomado Micro con Mundaca en 2026-1:**
> Hola. ¿Tienes guardada la PEP 2 o el Control 3 de Mundaca del semestre pasado? Me sirve una foto. A cambio te mando los simulacros con pauta que armé.

El último importa: en 2026-2, Mundaca se apoyó en la prueba equivalente del semestre anterior, y la PEP 2 y el Control 3 de 2026-1 son los que faltan en el banco.

## 5. Marcador

Anotar después de cada simulacro. Si un ramo llega a su meta, baja a solo repaso diario y su tiempo pasa al más atrasado.

| Ramo | Simulacro (puntaje) | Justificación (%) | Segunda vuelta | Nota de la PEP 2 |
|---|---|---|---|---|
| Econometría II | | | | |
| Macroeconomía II | | | | |
| Microeconomía II | | | | |
| Historia Económica | — | | | |
