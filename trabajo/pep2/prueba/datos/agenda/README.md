# Agenda de estudio

Sistema para organizar tiempos y fechas y dejar registro de lo que se trabaja cada día. Creado el 7-10-2026.

| Archivo | Qué es | Quién lo actualiza |
|---|---|---|
| `calendario.md` | **Fuente única de fechas**: evaluaciones, entregas, presentaciones, lecturas con clase. Estado de cada una | Claude, apenas el estudiante avisa un cambio o una fecha nueva |
| `horario.md` | Clases de la semana y ventanas de estudio | Solo si cambia el horario |
| `semanas/<lunes>.md` | Plan día a día de la semana, con casillas `- [ ]` | Se arma el fin de semana (o al planificar) y se marca a medida que se avanza |
| `bitacora/AAAA-MM.md` | Lo que se hizo cada día | Sola (handoffs y clases) + Claude al cerrar cada tarea |
| `repaso-espaciado.md` | Reglas para no olvidar lo estudiado entre pruebas (lista de errores, ramo foco + caja corta, mantenimiento post-PEP, barrido del domingo) y fechas de mantenimiento hasta enero | Claude, en el barrido del domingo |
| `plan-paro.md` | Plan para el paro: evidencia con fuentes, sesión diaria de 60 min, descanso, protocolo «avisaron una fecha», informe 3 | Claude, si cambia el paro o el método |
| `tablero-repaso.md` | Los 60 ítems de repaso (Micro, Macro, Econometría, Historia) con respaldo, aciertos y próxima fecha | Claude, al cerrar cada sesión de paro |
| `agenda.py` | Une todo | — |

## Comandos

```
PY="C:/Users/javie/AppData/Local/Python/pythoncore-3.14-64/python.exe"
$PY "C:/Proyecto Metodologia de estudio/datos/agenda/agenda.py" hoy            # clases, plan de hoy, atrasos y próximos 14 días
$PY ... hoy 2026-10-12 --breve                                                 # otro día, versión corta (7 días)
$PY ... anotar "Microeconomía II" "hice la guía 1 completa (ej. 1-6)" --min 55  # línea en la bitácora de hoy, con «⏱ 55 min»
$PY ... horas [--desde 2026-12-15]                                             # horas de estudio por ramo (suma los «⏱ N min»)
$PY ... sincronizar                                                            # pasa handoffs y clases nuevas a la bitácora
$PY ... integrar                                                               # copia las fechas de otros proyectos a calendario.md
$PY ... nueva-semana 2026-10-19                                                # crea la semana con clases y fechas ya puestas
```

## Cómo se usa en los chats

1. **Al abrir un chat** del espacio de trabajo, un hook corre `sincronizar` y `hoy --breve`: Claude parte sabiendo qué toca hoy, qué está atrasado y qué fechas vienen.
2. **«¿Qué hacemos hoy?»** → se responde con `agenda.py hoy`, no buscando en handoffs.
3. **Cambia o aparece una fecha** → se edita `calendario.md` (y el protocolo del ramo si corresponde) y se anota en la bitácora.
   - **Fechas del proyecto de emprendimiento:** no se editan en `calendario.md`, porque esa sección es una copia automática. Se cambian en `C:/Proyecto Emprendimiento Chile/calendario.md` y se corre `integrar`.
4. **Al terminar algo** → `anotar` con una línea concreta (qué se hizo, archivo creado, qué queda) **y `--min N`** (minutos reales de estudio del estudiante, sin pausas largas; si no se sabe, preguntar la hora de inicio y término) y marcar `[x]` en la semana. Desde el 15-12-2026 toda sesión de estudio lleva minutos; `horas` las suma por ramo. Antes de esa fecha casi no hay horas anotadas (piso estimado ~48 h del 21-09 al 15-12).
5. **Domingo o lunes** → `nueva-semana` y repartir lo que viene del calendario en los días, respetando las ventanas de `horario.md`. Lo no hecho de la semana anterior se arrastra o se marca `[~]`. Antes de repartir, leer `metodologia-perry-mazur/18-aprendizajes-de-sesiones.md` (qué reparto de sesiones funcionó en evaluaciones reales).

Las líneas de la bitácora que empiezan con _chat_ salen de los handoffs (proyecto, espacio de trabajo e Informe 43) y las _clase_ de `datos/clases/`; cada una lleva una marca oculta `<!-- h:… -->` / `<!-- c:… -->` para no repetirse. No borrar esas marcas.

Distinto de `datos/registro-sesiones.csv`, que mide sesiones de estudio para el experimento del método (minutos, aciertos, confianza); la bitácora es el diario de trabajo.
