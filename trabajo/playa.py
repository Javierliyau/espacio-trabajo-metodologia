import re
from pathlib import Path
A=Path("C:/Proyecto Metodologia de estudio/datos/agenda")
def rd(p): return p.read_bytes().decode("utf-8").replace("\r\n","\n")
def wr(p,t,crlf): p.write_bytes((t.replace("\n","\r\n") if crlf else t).encode("utf-8"))
class F:
    def __init__(s,p): s.p=p; s.crlf=b"\r\n" in p.read_bytes(); s.t=rd(p)
    def r(s,a,b):
        assert s.t.count(a)==1,(s.p.name,s.t.count(a),a[:90]); s.t=s.t.replace(a,b)
    def linea(s,ini,b):
        ls=s.t.split("\n"); i=[k for k,l in enumerate(ls) if l.startswith(ini)]
        assert len(i)==1,(s.p.name,len(i),ini)
        ls[i[0]:i[0]+1]=[b] if b is not None else []; s.t="\n".join(ls)
    def dia(s,f,cuerpo):
        m=re.search(rf"(### {f} [^\n]*\n)(.*?)(?=\n### |\Z)",s.t,re.S); assert m,f
        s.t=s.t[:m.start(2)]+"\n"+cuerpo.strip("\n")+"\n"+s.t[m.end(2):]
    def ok(s): wr(s.p,s.t,s.crlf)
DESC="- [ ] **Descanso protegido:** moverse 20-30 min sin celular · cierre de 2 min (plan marcado, primer paso de mañana, culpa 0-10) · después, nada de estudio"
REP="**Varios** (10): **repaso diario**, 2 preguntas a mano, lo primero del día. Escribe «repaso» en el chat. _Día malo: una sola (5 min)_"
INF="C:/Proyecto Informe PIB Tendencial/trabajo/maraton-2026-12-21/50-v7"
w=F(A/"semanas/2026-12-28.md")
w.dia("2026-12-30",f"""Clases: 08:15-09:35 Política Económica · 09:50-11:10 Macroeconomía II (EF303)
> **Esta noche: viaje a la playa (vuelta: en la casa el dom 3).** Hoy se adelanta lo que tocaba el fin de semana. Total: **2 h 20**, y terminar antes de las 16:30. **Si hay que salir antes, solo las ⭐ (1 h 35).**

- [ ] **13:40-13:50** · {REP}
- [ ] **13:50-14:05** · **Sociología Económica** (15): ⭐ comprobar en el libro las 2 citas pendientes y **mandar el PPT de Bauman** al profesor (texto listo en `plan-enero.md` §4). Vale hasta +0,5 en la nota más baja. _Mandarlo hoy: el plazo es el mié 6, el día de la presentación_
- [ ] **14:05-14:20** · **Taller de Comunicación** (15): ⭐ dos mensajes. **Grupo B:** quién manda los nombres a la profesora · votar si la clase de mañana es en vivo o grabada (grabada deja libre desde las 11:15) · **PEP 2 oral (35 %):** quiénes son los 4 que presentan, el tema, y pedir el jue 14-01. **Pareja o trío de la minuta:** tema, destinatario y quién escribe qué; se escribe el dom 3 y se manda el lun 4
- [ ] **14:25-15:10** · **Política Económica** (45): ⭐ **Informe 43 · presentación**: decir en voz alta las láminas 7 a 11 (15) · presentar completa una vez, mirando la guía cuando haga falta, y las cinco respuestas de la página 7 (30). Todo sale de `{INF}/aprender/aprende-presentacion.pdf`
- [ ] **15:20-15:45** · **Econometría II** (25): **hoja única de todo el semestre, solo de memoria**; marcar con un círculo lo que no salga. _Adelantada del sáb 2; partir por series, que es el taller de mañana_
- [ ] **15:50-16:10** · **Macroeconomía II** (20): ⭐ a libro cerrado, la **ayudantía 5 (Schumpeter), preguntas 1 a 5** (`datos/material/macroeconomia-ii/2026-12-03-ayudantia-5-schumpeter.pdf`), y corregir con `2026-12-03-ayudantia-5-pauta-oficial.pdf`. La 6 y la 7 se dejan fuera: 18 % de probabilidad. _Adelantada del dom 3_
- [~] Política Económica · Informe 43, sesión 4 (25) → sáb 9-01: se lee el informe una sola vez, con los comentarios ya aplicados
- [~] Macroeconomía II · Ramsey (30) → mié 6-01, 14:05: el 30-12 no hubo ayudantía
- [~] Econometría II · práctica de series en R con `jj` (55) → la reemplaza el taller de mañana. _Si no haces el taller: lun 4-01, 15:00_
- [ ] **16:10-16:20** · **Econometría II** (10): ⭐ **dejar listo el computador para la playa:** que R abra con sus paquetes, guardar en el equipo la guía del taller (`datos/material/econometria-ii/2026-12-29-guia-taller-arima-sarima.md`), cargador, y datos del celular por si falla el wifi
{DESC}
""")
w.dia("2026-12-31",f"""Clases: 08:15-11:10 Econometría II (J1-J2) · 11:25-12:45 Taller de Comunicación (J3, FAE783) · tarde suspendida
**Fecha:** **Taller de Econometría II, desde la playa, en horario de clase (08:15-11:10), optativo y sin nota**, con retroalimentación después: elegir el mejor ARIMA o SARIMA. Aprovecharlo como ensayo de la PEP 2 online: hacerlo solo, con reloj, y terminar con tu propio guion guardado (serie → diferencias → ACF → ADF → candidatos → Ljung-Box → pronóstico)
**Fecha:** Taller de Comunicación: clase sobre la presentación en economía, **en vivo o grabada** según la encuesta del curso
> **Playa.** Lo único de estudio es el taller; después, libre. Total: **5 min**.

- [ ] **11:10-11:15** · **Econometría II** (5): ⭐ guardar el enunciado del taller y tu guion. Anotar lo que se diga de la PEP 2: **hora**, R o a mano, si se puede usar material y cómo se entrega. _Pegarlo en el chat puede esperar al domingo_
- [~] Varios · repaso diario → dom 3: descanso
- [~] Taller de Comunicación · minuta (30) → dom 3-01, 10:40
{DESC}
""")
w.dia("2027-01-01","""> Año Nuevo, feriado. **Playa.**

- [ ] **Libre**
""")
w.dia("2027-01-02","""> **Playa: libre, sin repaso ni pendientes.** Todo lo de este día ya tiene otro lugar.

- [ ] **Libre**
- [~] Política Económica · Informe 43, sesiones 3, 4 y 7 (55) → sáb 9-01, dentro de los 45 min de lectura (plan vigente del informe)
- [~] Econometría II · hoja única (25) → adelantada al mié 30-12
- [~] Econometría II · banco Wooldridge, ejercicio 1 (20) → mar 5-01, 13:30
- [~] Emprendimiento · chat 3 (60) → sáb 16-01, después de las PEP
""")
w.dia("2027-01-03",f"""> De vuelta en la casa. El lun 4 empieza el período de PEP 2 y la presentación tiene que estar lista por si faltan expositores. Total: **2 h**. **Si llegas tarde o cansado:** las ⭐ y un solo ensayo (1 h 30).
> **Clase particular de mate 3** (movida desde el mié 30-12): falta la hora. Supuesto: en la tarde. Si es en la mañana, se conserva el orden de las tareas, después de la clase.

- [ ] **10:30-10:40** · {REP}
- [ ] **10:40-11:20** · **Taller de Comunicación** (40): ⭐ **escribir la minuta**: elegir un tema y un destinatario si falta, y dejar el borrador de una página con dos alternativas, una limitación y una recomendación. `datos/material/taller-comunicacion/actividades/minuta-y-presentacion.md`
- [ ] **11:30-12:05** · **Econometría II** (35): ⭐ **en R**, correr por bloques el laboratorio de la ayudantía 5 (diferencias en diferencias, efectos fijos, logit y ROC) y escribir una frase de interpretación por salida. La PEP 2 será online. `datos/material/econometria-ii/2026-10-30-ayudantia-5-lab-did-fatalities-logit-roc.R`
- [ ] **12:15-12:50** · **Política Económica** (35): **Informe 43 · dos ensayos con cronómetro, sin guía** · copiar láminas y PDF al computador y a un pendrive
- [~] Macroeconomía II · ayudantía 5, preguntas 1 a 5 (20) → adelantada al mié 30-12. _Si no se hizo: lun 4, junto con las 8 a 11_
- [~] Econometría II · banco Wooldridge 8 y 12 (40) → reserva: esos temas van el mié 6 en R
{DESC}
""")
w.ok()
v=F(A/"semanas/2027-01-04.md")
v.r("por si faltan expositores. Total: **1 h 50**.","por si faltan expositores. Total: **2 h 15**.")
v.r("_Solo si no hiciste el taller del 31-12: 14:20-15:15, práctica de series en R con `jj`_","_Solo si no hiciste el taller del 31-12: 15:00-15:55, práctica de series en R con `jj`_")
i=v.t.index("- [~] Econometría II · ejercicios cortos 4 y 5")
v.t=v.t[:i]+"""- [ ] **14:25-14:50** · **Taller de Comunicación** (25): ⭐ cerrar la **minuta** con tu pareja o trío, revisar contra la rúbrica, poner **los nombres** y **mandarla hoy**. _El plazo es mañana a las 11:59, en plena clase de Historia_
- [ ] **14:50-14:55** · **Emprendimiento** (5): mandar el mensaje a los 2 proveedores del Estado (parte 4 de la hoja del sábado). _Hobby: no cuenta como estudio ni se arrastra_
"""+v.t[i:]
v.linea("**Fecha:** Taller de Comunicación: **entregar la minuta antes","**Fecha:** Taller de Comunicación: **vence la minuta, 11:59 a. m.**, con los nombres. Mandada el lun 4; si no, antes de la clase de las 08:15")
v.r("mañana presentas a las 08:15. Total: **1 h 30**.","mañana presentas a las 08:15. Total: **1 h 50**.")
v.r("- [ ] **13:30-14:10** · **Econometría II** (40): ⭐ **banco Wooldridge, ejercicios 2, 3 y 6**","- [ ] **13:30-14:30** · **Econometría II** (60): ⭐ **banco Wooldridge, ejercicios 2, 3 y 6 y, al final, el 1**")
v.r("- [ ] **14:15-14:30** · **Econometría II** (15)","- [ ] **14:40-14:55** · **Econometría II** (15)")
v.r("Presentas a las 08:15. Total: **2 h 00**.","Presentas a las 08:15. Total: **2 h 15**.")
i=v.t.index("- [~] Historia Económica Mundial · respuesta HI05")
v.t=v.t[:i]+"""- [ ] **14:45-15:00** · **Taller de Comunicación** (15): ⭐ presentar la minuta dos veces en voz alta, máx. 5 min y sin leer · subir la slide a la intranet, si hay. _Si la PEP 2 oral quedó para mañana y presentas tú: 30 min más, para ensayar tu parte_
"""+v.t[i:]
v.r("**presentar la minuta** (máx. 5 min; slide ya subida a la intranet)","**presentar la minuta** (máx. 5 min; slide subida el mié 6)")
v.r("""**Informe 43 (plan v7) · sesión 8a**: revisar los cambios hechos por los comentarios y la declaración de uso de IA (15) · releer todo el cuerpo (30)""","""**Informe 43 · lectura única del informe**, con los comentarios de Salas y Alex ya aplicados (antes, pedirlo con `/retomar informe-43`) · incluye la página del DT 543 (fila 10) y el visto bueno de las filas del cuaderno que sigan sin marcar. _Una fila sin marcar bloquea la entrega_""")
v.r("Víspera de Macro: nada nuevo. Total: **1 h 25**.","Víspera de Macro: nada nuevo. Total: **1 h 25** (1 h 55 si presentas en la PEP 2 oral del Taller).")
i=v.t.rindex("- [ ] **Descanso protegido:**")
v.t=v.t[:i]+"- [ ] **11:30-12:00** · **Taller de Comunicación** (30): guion de tu parte de la **PEP 2 oral**, **solo si eres uno de los 4 que presentan** el jue 14-01\n"+v.t[i:]
v.ok()
x=F(A/"semanas/2027-01-11.md")
x.r("· **sesión 8b**: leer el PDF final por última vez (15)","· **sesión 8b**: visto bueno por sección y declaración de uso de IA (15)") if "· **sesión 8b**" in x.t else x.r("sesión 8b**: leer el PDF final por última vez (15)","sesión 8b**: visto bueno por sección y declaración de uso de IA (15)")
x.r("Vence el informe 43 (ya subido ayer). Total: **2 h**.","Vence el informe 43 (ya subido ayer). Total: **2 h** (2 h 15 si presentas en el Taller).")
i=x.t.index(DESC,x.t.index("### 2027-01-13"))
x.t=x.t[:i]+"- [ ] **15:10-15:25** · **Taller de Comunicación** (15): ensayar en voz alta tu parte de la PEP 2 oral, **solo si presentas**\n"+x.t[i:]
x.r("> Total: **10 min**.","> Terminaron las PEP. Total: **10 min**, más el chat de Emprendimiento.")
i=x.t.index(DESC,x.t.index("### 2027-01-16"))
x.t=x.t[:i]+"- [ ] **10:15-11:15** · **Emprendimiento** (60): chat 3 con `/retomar emprende`: completar el perfil y explicar HSE, T3 y T4 con tus palabras. _Hobby: no cuenta como estudio ni se arrastra_\n"+x.t[i:]
x.ok()
c=F(A/"calendario.md")
def fila(ini,cambios):
    ls=c.t.split("\n"); k=[j for j,l in enumerate(ls) if l.startswith(ini)]
    assert len(k)==1,(len(k),ini); l=ls[k[0]]
    for a,b in cambios:
        assert l.count(a)>=1,(ini,a); l=l.replace(a,b,1)
    ls[k[0]]=l; c.t="\n".join(ls)
c.linea("| 2027-01-03 | — | Clases particulares |",None)
fila("| 2026-12-30 | — | Clases particulares |",[("2026-12-30","2027-01-03"),("(1 de 2, para la PEP 2 del 08-01)","(antes mié 30-12; para la PEP 2 del 08-01). Falta saber si sigue en pie una segunda clase"),("chat con el alumno 28-12","estudiante 30-12 · chat con el alumno 28-12")])
P="| Política Económica | **Informe 43 · sesión "
fila("| 2026-12-28 | 11:55 "+P+"2",[("| pendiente |","| cancelado: la reemplaza la lectura única del sáb 9-01 (plan vigente del informe, 27-12) |")])
fila("| 2027-01-02 | 11:00 "+P+"3",[("| pendiente |","| cancelado: entra en la lectura del sáb 9-01 |")])
fila("| 2026-12-30 | 14:25 "+P+"4",[("| pendiente |","| cancelado: entra en la lectura del sáb 9-01 |")])
fila("| 2027-01-02 | 10:35 "+P+"7",[("| pendiente |","| cancelado: visto bueno de las filas el sáb 9-01 |")])
ls=c.t.split("\n")
k=[j for j,l in enumerate(ls) if l.startswith("| 2026-12-30 | 13:50 "+P+"5")]; assert len(k)==1
src="| pendiente | `plan-v7.md` del proyecto del informe (plan vigente desde el 27-12) · ajuste por la playa, 30-12 |"
ls[k[0]:k[0]+1]=["| 2026-12-30 | 14:25 | Política Económica | **Informe 43 · presentación (45 min):** láminas 7 a 11 en voz alta, una pasada completa con guía y las cinco respuestas "+src,
 "| 2027-01-03 | 12:15 | Política Económica | **Informe 43 · dos ensayos con cronómetro (35 min)**, sin guía (antes sáb 2-01) "+src]
c.t="\n".join(ls)
k=[l for l in c.t.split("\n") if l.startswith("| 2027-01-09 | 11:15 "+P+"8a")]; assert len(k)==1
c.r(k[0],"| 2027-01-09 | 11:25 | Política Económica | **Informe 43 · lectura única del informe (45 min)**, con los comentarios ya aplicados: incluye la página del DT 543 (fila 10) y el visto bueno de las filas del cuaderno sin marcar, porque una fila sin marcar bloquea la entrega "+src)
i=c.t.index("| 2026-12-31 | 11:25 | Taller de Comunicación")
c.t=c.t[:i]+"| 2026-12-30 | — | Varios | **Viaje a la playa**: sale en la noche; de vuelta en la casa el **dom 3-01**. Jue 31 solo el taller de Econometría (lleva el computador); vie 1 y sáb 2, libres, sin estudio | confirmado | estudiante 30-12 |\n| 2027-01-04 | 14:25 | Taller de Comunicación | **Mandar la minuta** (plazo real: mar 5-01, 11:59 a. m.). Se escribe el dom 3 | pendiente | propuesta de Claude, 30-12 |\n"+c.t[i:]
c.ok()
e=F(Path("C:/Proyecto Emprendimiento Chile/calendario.md"))
e.r("| 2027-01-02 | — | **Chat 3,","| 2027-01-16 | — | **Chat 3 (antes sáb 02-01),")
e.r("| 2027-01-02 | — | Escribir a los 2 proveedores","| 2027-01-04 | — | Escribir a los 2 proveedores")
e.ok()
h=F(A/"horas-pep2.md")
h.r("## 1. Horas por prueba","""> **Ajuste por la playa, mié 30-12, 13:20** (Claude): jue 31 solo el taller; vie 1 y sáb 2 libres. **Ninguna PEP pierde horas.** Econometría sigue en 5 h 05: mié 30 25 · dom 35 · lun 45 · mar 75 · mié 80 · jue 40 · vie 5. Schumpeter 1 a 5 se adelanta al mié 30. Solo baja el repaso diario (2 días, 20 min). El informe pasa a su plan vigente del 27-12, más corto.

## 1. Horas por prueba""")
h.ok()
n=F(A/"plan-enero.md")
n.r("- El informe 43 sigue el plan v7 (unas 4 h 25) y no el del 20-12.","- **Playa, del mié 30-12 en la noche al dom 3-01** (ajuste del 30-12): jue 31 solo el taller; vie 1 y sáb 2 libres. Lo del sábado se repartió entre el mié 30, el mar 5 y el sáb 9.\n- El informe 43 sigue el plan vigente desde el 27-12 (`plan-v7.md`, primer cuadro): antes de presentar, solo ensayos; una lectura el sáb 9 y la entrega el mar 12.")
n.ok()
