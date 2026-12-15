---
tema: horas-de-estudio-por-ramo
fecha: 2026-12-15 18:56
resumen: (auto, fin de sesion) ultimo pedido: empeiza anotar todo desde ahora
---
Handoff automatico de la sesion `772f9462-79cb-4aa0-bd1a-ed7e3a2e9458` («Horas de estudio por ramo»), 25 llamadas, contexto final 95.3k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- cuantas horas hemos estudiado este semestre para cada ramo del dia que empezamos
- empeiza anotar todo desde ahora

## Archivos creados o editados (leer primero los relevantes, por rango)
- `C:\Proyecto Metodologia de estudio\datos\agenda\agenda.py`

## Ultima respuesta de Claude (recortada)

Listo: desde hoy cada sesión de estudio se anota con sus minutos, y hay un comando que los suma por ramo.

**Cómo funciona:**
- Al cerrar una sesión anoto `AG anotar "<ramo>" "<qué se hizo>" --min 55`. Eso agrega «⏱ 55 min» a la línea de la bitácora. Si no sé cuánto duró, te pregunto la hora de inicio y de término. Si una sesión queda sin minutos, el comando avisa que no se va a sumar.
- Para saber cuánto llevas: `AG horas`, o `AG horas --desde 2026-12-15 --hasta 2026-12-17` para un rango. Muestra horas y minutos por ramo, el total y qué sesiones quedaron sin minutos.
- Los nombres abreviados («micro», «macro», «polec») se guardan con el nombre completo del ramo, para que la suma no se separe.
- Lo probé en una copia de la bitácora y funciona. Ahora mismo marca **Microeconomía II: 1 h 37 min** (tu sesión de 05:30-07:07, que marqué de forma retroactiva).

**Archivos que edité:**
- [agenda.py](datos/agenda/agenda.py): la opción `--min` y el comando `horas`.
- [README.md](datos/agenda/README.md) de la agenda y [11-protocolo-chat-ramos.md](metodologia-perry-mazur/11-protocolo-chat-ramos.md): la regla de anotar los minutos, para que todos los chats de ramo la sigan. El README también deja anotado el piso de ~48 h que calculamos antes del 15-12.
- `CLAUDE.md` de este espacio: la misma regla, y que «¿cuántas horas llevamos?» se responde con `AG horas`.
- [bitacora/2026-12.md](datos/agenda/bitacora/2026-12.md): la marca en la sesión de Micro de hoy.

No hice commit de nada.

Las dos
