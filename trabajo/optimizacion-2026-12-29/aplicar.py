import re
from pathlib import Path
B=Path('C:/Proyecto Metodologia de estudio/datos/agenda')
REP=lambda h,x='':f"- [ ] **{h}** · **Varios** (10): **repaso diario**, 2 preguntas a mano, lo primero del día. Escribe «repaso» en el chat. _Día malo: una sola (5 min)_{x}"
def cambia(f,dias):
    p=B/'semanas'/f; t=p.read_text(encoding='utf-8')
    for fecha,(total,tareas) in dias.items():
        m=re.search(rf"^### {fecha} .*?(?=^### |\Z)",t,re.M|re.S); b=m.group(0)
        viejas=re.findall(r"^- \[.\] .*$",b,re.M)
        guarda=[v for v in viejas if 'Descanso protegido' in v or 'Emprendimiento' in v]
        nuevas=[]
        for x in tareas:
            if x.startswith('='):
                c=[v for v in viejas if x[1:] in v]; assert len(c)==1,(fecha,x,len(c)); nuevas.append(c[0])
            else: nuevas.append(x)
        lin=[l for l in b.rstrip('\n').split('\n') if l not in viejas]
        lin=[re.sub(r"Total: \*\*.*?\*\*( \([^)]*\))?( de estudio)?( \+ 5 min de Emprendimiento)?",f"Total: **{total}**",l) for l in lin]
        while lin and not lin[-1].strip(): lin.pop()
        orden=sorted(nuevas+[g for g in guarda if 'Descanso' not in g],key=lambda s:(re.search(r'\*\*(\d\d:\d\d)',s) or [0,'99'])[1])
        t=t.replace(b,'\n'.join(lin+['']+orden+[g for g in guarda if 'Descanso' in g])+'\n\n')
    p.write_text(t.rstrip('\n')+'\n',encoding='utf-8',newline='\n')
cambia('2026-12-28.md',{
'2026-12-29':('10 min',["=repaso diario","- [~] Econometría II · hoja única de repaso → mié 30-12, 13:50 (baja de 45 a 25 min)","- [~] Política Económica · Informe 43, sesión 3 → sáb 2-01, 11:00. _Si ya la hiciste, márcala `[x]` y borra la del sábado_"]),
'2026-12-30':('2 h 05',[REP('11:12-11:22'),"=sesión 4",
 "- [ ] **12:20-12:50** · **Macroeconomía II** (30): ⭐ **Ramsey, con la ayudantía de hoy**: rehacer a libro cerrado sus ejercicios y, de memoria, hamiltoniano → condiciones de primer orden → Euler, con una frase que explique cada paso. Apoyo: `datos/clases/2026-12-28-macroeconomia-ii-clase-9.md`. _El profesor repite casi textual sus ayudantías_",
 "- [ ] **13:30-13:45** · **Sociología Económica** (15): comprobar en el libro las 2 citas pendientes y **mandar el PPT de Bauman** al profesor (texto listo en `plan-enero.md` §4). Vale hasta +0,5 en la nota más baja: es lo que más rinde por minuto",
 "- [ ] **13:50-14:15** · **Econometría II** (25): **hoja única de todo el semestre, solo de memoria**; marcar con un círculo lo que no salga. Sirve para el taller de mañana y para elegir qué mirar antes del simulacro"]),
'2026-12-31':('40 min',[REP('12:50-13:00'),"- [ ] **13:00-13:30** · **Taller de Comunicación** (30): **minuta en pareja**: leer `minuta-y-presentacion.md` (material del Taller; basta con el PPT), elegir **un** tema y un destinatario y repartir el trabajo. _Reserva provisoria: el plazo no se conoce. Si es antes, se adelanta_"]),
'2027-01-02':('1 h 20',[REP('09:45-09:55'),"=sesión 5","=sesión 7","- [ ] **11:00-11:15** · **Política Económica** (15): **Informe 43 (plan v7) · sesión 3**: leer 3 páginas del DT 543, hacer tu ficha (`08-guia-dt543.md`) y marcar la fila 10"]),
'2027-01-03':('50 min',[REP('09:45-09:55'),"=un ensayo (10)","- [ ] **10:30-10:50** · **Macroeconomía II** (20): ⭐ a libro cerrado, la **ayudantía 5 (Schumpeter), preguntas 1 a 5** (`datos/material/macroeconomia-ii/2026-12-03-ayudantia-5-schumpeter.pdf`), y corregir con `2026-12-03-ayudantia-5-pauta-oficial.pdf`. La 6 y la 7 se dejan fuera: 18 % de probabilidad"]),
})
cambia('2027-01-04.md',{
'2027-01-04':('1 h 50',[REP('11:12-11:22'),"=simulacro, P1 (series)",
 "- [ ] **12:20-12:45** · **Macroeconomía II** (25): ⭐ a libro cerrado, la **ayudantía 5, preguntas 8 a 11**: probabilidad de innovar, crecimiento esperado, cuándo crece a tasa constante y la condición de arbitraje término por término. Corregir con la pauta oficial",
 "=**Control 3**"]),
'2027-01-05':('1 h 55',[REP('13:15-13:25'),
 "- [ ] **13:30-14:10** · **Econometría II** (40): ⭐ **simulacro, P2 y P3** con reloj, 26 min · corregir (14). En cada una, dos puntajes: resultado y justificación",
 "- [ ] **14:20-15:00** · **Econometría II** (40): ⭐ **simulacro, P4 y P5** con reloj, 26 min, aplicando lo corregido recién · corregir y anotar lo que quedó bajo 60 % (14)",
 "- [ ] **15:05-15:15** · **Varios** (10): escribirle a Droller por la ayudantía y pedirle respuesta antes del 15-01 (ver la fila del calendario)","=último ensayo"]),
'2027-01-06':('2 h',["=sesión 6",REP('11:12-11:22'),
 "- [ ] **11:25-12:05** · **Econometría II** (40): ⭐ rehacer sin mirar lo que salió bajo 60 % y lo que estaba bien pero mal justificado. _Va primero por si la PEP 2 es el jue 7_","=ver qué falló en la PEP 1"]),
'2027-01-07':('10 min',["=anotar hasta dónde llegó"]),
'2027-01-08':('1 h 35',[
 "- [ ] **08:15-09:05** · **Macroeconomía II** (50): ⭐ **mini-prueba** con reloj y sin apuntes. Del simulacro, solo: **1 (a, b) · 2 (a, b) · 3 (a, b) · primera y tercera alternativa**. Al final, en una hoja, la **MA11 de Ramsey** (pídela en el chat). No mires las demás. `datos/material/macroeconomia-ii/2026-12-25-simulacro-pep-2-droller.pdf`",
 REP('12:50-13:00'),
 "- [ ] **13:00-13:35** · **Macroeconomía II** (35): ⭐ corregir con la PAUTA (15) y rehacer sin mirar lo que salió bajo 60 % o mal justificado (20)","=sesión 7"]),
'2027-01-09':('1 h 45',[REP('09:30-09:40'),
 "- [ ] **09:40-10:05** · **Macroeconomía II** (25): **Ramsey, segunda parte**: dibujar de memoria el diagrama de fase, explicar cada flecha, por qué k* queda bajo la regla de oro y en qué se diferencia de Solow (el hogar elige cuánto ahorrar)",
 "- [ ] **10:15-10:40** · **Microeconomía II** (25): **colusión**: factor de descuento crítico y un comente con gráfico (slides 06, pp. 114-126). Fue lo más débil del curso en 2026-1","=sesión 8a"]),
'2027-01-10':('1 h',[REP('09:30-09:40'),
 "- [ ] **09:45-10:05** · **Macroeconomía II** (20): de memoria y a mano, solo lo que falló en la mini-prueba y **Euler (Ramsey)**. Si no falló nada: arbitraje y crecimiento esperado de Schumpeter","=HI07 con reloj"]),
})
cambia('2027-01-11.md',{
'2027-01-11':('1 h 20',["=simulacro completo"]),
'2027-01-12':('1 h 40',[REP('13:15-13:25'),"=sesión 8b","=corregir el simulacro"]),
'2027-01-13':('2 h',[REP('11:12-11:22'),"=rehacer limpio","=simulacro completo","=corregir con la PAUTA y anotar"]),
'2027-01-14':('0 min',[]),
})
# tarjetas
p=B/'tarjetas/macroeconomia-ii.md'; t=p.read_text(encoding='utf-8').rstrip('\n')
if 'MA11' not in t:
    t+='''

## MA11 · Ramsey: del hamiltoniano a Euler · demostracion · 8 pts

### Pregunta
Un hogar maximiza ∫ e^(−(ρ−n)t)·(c^(1−θ) − 1)/(1−θ) dt, sujeto a ḃ = w + (r − n)·b − c. a) Escribe el hamiltoniano y di cuál es la variable de control y cuál la de estado. b) Demuestra ċ/c = (r − ρ)/θ. c) Explica en palabras qué pasa si r > ρ y qué hace θ.

### Pauta
- (2) a) H = e^(−(ρ−n)t)·u(c) + ν·[w + (r − n)·b − c]. Control: c. Estado: b (los activos). ν es el valor sombra de un activo más.
- (2) b) ∂H/∂c = 0 ⇒ e^(−(ρ−n)t)·c^(−θ) = ν.
- (1) ν̇ = −∂H/∂b = −(r − n)·ν.
- (1) Con logaritmos y derivando la primera: −(ρ − n) − θ·ċ/c = ν̇/ν = −(r − n) ⇒ ċ/c = (r − ρ)/θ. La n se cancela.
- (1) c) Si r > ρ, ahorrar rinde más de lo que pesa la impaciencia: el hogar posterga consumo y este crece.
- (1) θ alto = quiere un consumo parejo (baja sustitución entre períodos, 1/θ), así que el consumo reacciona poco a r − ρ.

### Error típico
Escribir Euler de memoria o poner ν̇ = +∂H/∂b. La PEP pide llegar al resultado y decir qué significa.

## MA12 · Ramsey contra la regla de oro · breve · 6 pts

### Pregunta
En Ramsey sin progreso tecnológico: a) ¿qué condición cumple k* en el estado estacionario y de dónde sale? b) ¿Cuál cumple el capital de la regla de oro? c) Demuestra cuál es mayor y explica por qué al hogar no le conviene llegar a la regla de oro.

### Pauta
- (2) a) ċ = 0 en ċ/c = (f'(k) − δ − ρ)/θ ⇒ f'(k*) = δ + ρ.
- (1) b) La regla de oro maximiza c = f(k) − (n + δ)·k ⇒ f'(k_oro) = n + δ.
- (2) c) Como ρ > n (para que la utilidad sea finita), f'(k*) > f'(k_oro); con f'' < 0 queda k* < k_oro.
- (1) El hogar es impaciente: acumular más daría más consumo mañana, pero no compensa lo que se deja de consumir hoy.

### Error típico
Decir «k* es menor» sin usar f'' < 0, o confundir k* de Ramsey con el de Solow, donde el ahorro viene dado.
'''
    t=t.replace("Falta: lo que se vea entre el 28-12 y el 6-01.","MA11 y MA12 salen de la clase 9 (Ramsey, 28-12) y están derivadas por Claude.\nFalta: lo que se vea entre el 30-12 y el 6-01.")
    p.write_text(t.rstrip('\n')+'\n',encoding='utf-8',newline='\n')
# tope del repaso
p=B/'repaso.py'; t=p.read_text(encoding='utf-8')
t=t.replace('SUBE_TOPE = dt.date(2027, 1, 4)         # la semana del 28-12 es de marcha blanca\n','TOPE = 2                                # 10 min al día (29-12): con 3 se ven las mismas tarjetas, solo se repiten más\n').replace('return 3 if d < SUBE_TOPE else 4','return TOPE')
p.write_text(t,encoding='utf-8',newline='\n')
# calendario
p=B/'calendario.md'; t=p.read_text(encoding='utf-8')
a=re.search(r"^\| 2026-12-31 \| 08:15 \| Econometría II .*\n",t,re.M).group(0)
if 'Ayudantía de Ramsey' not in t:
    t=t.replace(a,a+"| 2026-12-30 | 09:50 | Macroeconomía II | **Ayudantía de Ramsey** con Bastián (parte matemática). Guardar los ejercicios: el profesor repite casi textual sus ayudantías en la PEP. Hora asumida: el bloque de la clase | por confirmar (hora) | clase 9, 28-12 |\n")
    p.write_text(t,encoding='utf-8',newline='\n')
