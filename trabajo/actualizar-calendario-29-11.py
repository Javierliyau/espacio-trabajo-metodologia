# -*- coding: utf-8 -*-
import io

p = r'C:/Proyecto Metodologia de estudio/datos/agenda/calendario.md'
L = io.open(p, encoding='utf-8').read().split('\n')


def setline(n, text):          # n = número de línea 1-based
    L[n - 1] = text


F = ('comunicado CEIC 27-11 (garantías y calendario referencial) · comunicado de la carrera '
     '«Retorno a clases lunes 30 de noviembre» · resultados INGECO 27-11 (vía estudiante 29-11)')

setline(36, '| 2026-11-25 | 23:59 | Varios | **Fin del paro FEUSACH** (votado el 18-11: 6134 a favor, 1229 en contra). La carrera siguió paralizada hasta la votación INGECO del vie 27-11, que con 270 votos **bajó la paralización de carrera** (227 no a seguir), **terminó la adhesión a la paralización federativa** (218 sí) y **validó las garantías académicas** (244 sí, 13 no). **Retorno a clases el lun 30-11** | hecho | ' + F + ' |')

setline(40, '| 2026-11-25 | 16:55 | Sociología Económica | **Cayó dentro del paro: no se expuso ese día.** **Empiezan las exposiciones** (35 %; ≤ 15 min; ventana 25-11 al 09-12, antes 18-11 al 09-12). Exponían Daniel (Lujo, Sombart) y Rafael (Necesidades secundarias, Baudrillard); el estudiante no expone este día. **La ventana choca con la marcha blanca (30-11 al 4-12, sin evaluaciones ni trabajos de ningún tipo): de la ventana original solo queda el mié 9-12, así que el departamento tiene que correrla** | cancelado (movida): paro, y después marcha blanca; ventana nueva sin aviso | PDF de fechas asignadas (plataforma, 13-11): `material/sociologia-economica/instrucciones-exposiciones.md` · ' + F + ' |')

setline(41, '| 2026-11-23 | 09:50 | Macroeconomía II | **PEP 1 (35 %), fecha tentativa que no se rindió:** el lun 23 la universidad seguía en paro. Fecha nueva dentro del período de PEP (mié 9 al dom 20-12). Esperar el aviso de Droller | cancelado (movida): paro hasta el 27-11 y marcha blanca del 30-11 al 4-12 | escenario provisional del estudiante (13-11) · ' + F + ' |')

setline(42, '| 2026-11-26 | 13:45 | Microeconomía II | Control 2. **No se rindió: el 26 seguía el paro de carrera, y la marcha blanca (30-11 al 4-12) no permite evaluaciones de ningún tipo.** Fecha nueva desde el mié 9-12; la distribución diaria de las evaluaciones menores se acuerda con la sección por mayoría simple (garantía 2) | cancelado (movida): paro y marcha blanca | slides de repaso p. 3 · ' + F + ' |')

setline(43, '| 2026-11-26 | 08:15 | Econometría II | **PEP 1 (35 %), fecha más probable que no se rindió:** el 26 seguía el paro de carrera (bajó el vie 27). Fecha nueva dentro del período de PEP (mié 9 al dom 20-12); los jueves hay 2 bloques (J1-J2). Esperar a Pfeng | cancelado (movida): paro hasta el 27-11 y marcha blanca del 30-11 al 4-12 | escenario provisional del estudiante (13-11) · ' + F + ' |')

setline(44, '| 2026-11-26 | 13:45 | Microeconomía II | **PEP 1 (35 %), fecha posible que no se rindió** (paro y después marcha blanca). Fecha nueva dentro del período de PEP (mié 9 al dom 20-12); el jueves de la tarde hay 2 bloques. La reagenda el departamento | cancelado (movida): paro y marcha blanca | escenario provisional del estudiante (13-11) · ' + F + ' |')

setline(45, '| 2026-11-27 | 11:25 | Historia Económica Mundial | **PEP 1, fecha tentativa que no se rindió** (el 27 fue el día de la votación que bajó el paro). **Se pueden llevar los apuntes en hojas de notas bibliográficas** (dato del estudiante 13-11; condiciones por confirmar; plan: `material/historia-economica-mundial/2026-11-06-metodo-fichas-pep-1.md` §9). Fecha nueva dentro del período de PEP (mié 9 al dom 20-12), bloque V3 del viernes o M2-M3 del martes. Esperar el aviso del profesor | cancelado (movida): paro y marcha blanca | escenario provisional del estudiante (13-11) · ' + F + ' |')

setline(46, '| 2026-12-02 | 16:55 | Sociología Económica | **EXPOSICIÓN del estudiante, en dupla con Ana: «Consumismo» (Zygmunt Bauman)** (35 %; **≤ 15 min** entre los dos; apoyo visual opcional). **No se expone el mié 2: cae en la marcha blanca (30-11 al 4-12), donde no se rinde ninguna evaluación ni se solicitan o califican trabajos de ningún tipo (garantía 7).** Mismo día exponía la dupla Verónica y Benjamín (Ahorro, Miller). Criterios: pertinencia, comprensión evidente, claridad y gestión del tiempo. **Fecha nueva desde el mié 9-12; ojo: el mié 9 ya tiene la PEP de Política Económica y la regla de «una PEP por día» no cubre las exposiciones.** Esperar al departamento | cancelado (movida): marcha blanca; fecha nueva sin aviso | PDF de fechas asignadas (plataforma, 13-11) · ' + F + ' |')

setline(47, '| 2026-12-09 | 08:15 | Política Económica | **PEP ÚNICA** de lecturas y materias de clases (**20 %**: el programa lo repartía entre dos pruebas; ahora es una sola). Entran las **13 lecturas obligatorias en verde** (materias 1-17) y las materias de clases de las ppt que el profesor va enviando. Hora asumida 08:15 (bloque de la clase del miércoles), sala sin confirmar. **El mié 9-12 es justo el día en que se reanuda el calendario evaluativo, así que la fecha se sostiene y es la primera evaluación del período.** Lecturas y plan: `material/politica-economica/2026-11-09-lecturas-pep-unica.md` | confirmado (fecha); hora y sala por confirmar | correo Víctor Salas 5-11 · ' + F + ' |')

nuevas = [
    '| 2026-11-27 | 09:30 | Varios | **Votación INGECO (270 votos): se baja la paralización de carrera, termina la adhesión al paro federativo y se validan las garantías académicas** (244 a favor, 13 en contra). Las garantías se presentaron esa mañana en la reunión con el decano y solo valían si se volvía a más tardar el lun 30-11 | hecho | ' + F + ' |',
    '| 2026-11-30 | 08:15 | Varios | **RETORNO A CLASES.** Empieza la **marcha blanca: lun 30-11 al vie 4-12** (el comunicado de la carrera dice «hasta el 5-12»; las garantías CEIC, «hasta el vie 4»). Hay clases, **sin exigencia de asistencia** y **sin evaluaciones de ningún tipo**: no se rinde nada ni se solicitan o califican trabajos. Esta semana sirve para preguntar a cada profesor la fecha de su PEP y qué materia entra | confirmado | ' + F + ' |',
    '| 2026-12-04 | — | Varios | **Último día del «botón de pánico»** (desinscripción excepcional de asignaturas), habilitado solo durante la semana de marcha blanca. En esa misma semana los equipos docentes entregan **las calificaciones pendientes** de las evaluaciones ya rendidas | pendiente (decisión del estudiante) | ' + F + ' |',
    '| 2026-12-07 | — | Varios | **Feriado** (lunes 7, según el calendario referencial del CEIC) | confirmado | ' + F + ' |',
    '| 2026-12-08 | — | Varios | **Feriado** (Inmaculada Concepción) | confirmado | ' + F + ' |',
    '| 2026-12-09 | — | Varios | **Se reanuda el calendario evaluativo.** «PEP 1 con clases» del **mié 9 al vie 11-12**, y el **período PEP va del 9 al 20-12**. Reglas: pruebas solo en horario de clases, **no después de las 18:00** ni en fin de semana; **no más de una PEP por día en un mismo nivel**; cada PEP pondera **menos del 40 %** | confirmado | ' + F + ' |',
    '| 2026-12-21 | — | Varios | **Clases normales** del lun 21 al mié 23-12 | confirmado | ' + F + ' |',
    '| 2026-12-24 | — | Varios | **Marcha blanca de Navidad y Año Nuevo**: jue 24-12 y del lun 28 al jue 31-12 (clases sin asistencia obligatoria y sin evaluaciones). Vie 25-12 y vie 1-1: feriados | confirmado | ' + F + ' |',
    '| 2027-01-04 | — | Varios | **Período de PEP 2**: del lun 4 al vie 8 y del lun 11 al vie 15 de enero (el período se marca del 4 al 17 de enero) | confirmado | ' + F + ' |',
    '| 2027-01-18 | — | Varios | **Pruebas de suficiencia**: del lun 18 al vie 22 de enero. **Habilitadas en todas las asignaturas**, sin mirar el porcentaje de reprobación; se accede con nota **≥ 3,0**; son optativas, sin justificación, y la nota máxima de aprobación es **4,0** | confirmado | ' + F + ' |',
    '| 2027-03-30 | — | Varios | **Nuevo plazo de entrega de la tesis** en Ingeniería Comercial (antes: este semestre). Las defensas se coordinan después | confirmado | ' + F + ' |',
]

L[47:47] = nuevas
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
print('calendario.md: 9 filas editadas, %d filas nuevas, %d lineas' % (len(nuevas), len(L)))
