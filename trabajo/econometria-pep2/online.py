import re
C='2026-12-30-correos-pfeng-pep2-online-y-taller-sin-nota.md'
def ed(f,subs):
    b=open(f,'rb').read().decode('utf-8'); crlf='\r\n' in b; t=b.replace('\r\n','\n')
    for a,n in subs:
        assert t.count(a)==1,(f,t.count(a),a[:70]); t=t.replace(a,n)
    open(f,'wb').write((t.replace('\n','\r\n') if crlf else t).encode('utf-8')); print('ok',f)
def linea(f,ini,contiene=''):
    t=open(f,encoding='utf-8').read().split('\n')
    r=[l.rstrip('\r') for l in t if l.startswith(ini) and contiene in l]; assert len(r)==1,(f,ini,len(r)); return r[0]
cal='agenda/calendario.md'
pep=linea(cal,'| 2027-01-08 | 13:45 | Econometría II'); tal=linea(cal,'| 2026-12-31 | 08:15 | Econometría II')
ed(cal,[
(pep,f'| 2027-01-07 | 08:00 | Econometría II | **PEP 2 (40 %)**: **online**, ventana de **08:00 a 11:30**, y **entra toda la materia del semestre**. El profesor escribió «jueves 8/enero», pero el jueves es 7: comprobar la fecha cuando confirme. **Si alguien objeta antes del mié 30-12 a las 12:00, pasa al vie 8-01** en su bloque (13:45, supuesto). No dice si es en R o a mano, si se puede usar material ni cómo se entrega. **Choca 5 min con la presentación de la minuta (11:25): entregar a las 11:00** | confirmado (online y alcance) · por confirmar (día) | correo B. Pfeng 29-12, 22:53 · `material/econometria-ii/{C}` |\n| 2026-12-31 | — | Econometría II | **Nota de la PEP 1**: el profesor la manda el mié 30 o el jue 31. Al llegar, pegarla en el chat: con ella se recalcula cuánto hace falta en la PEP 2 | pendiente | correo B. Pfeng 30-12, 01:45 |'),
(tal,f'| 2026-12-31 | 08:15 | Econometría II | **Taller de Econometría, sin nota y sin enviar** (marcha blanca): elegir el mejor modelo ARIMA o SARIMA para una serie, como en el video del IMACEC. En horario de clase (08:15-11:10). El profesor lo da para preparar la PEP 2. Guía: `material/econometria-ii/2026-12-29-guia-taller-arima-sarima.md` | confirmado | correo B. Pfeng 30-12, 01:45 · `material/econometria-ii/{C}` |'),
('La PEP 2 de Econometría II es al día siguiente (vie 8-01)','**Ese mismo día es la PEP 2 de Econometría II, online, de 08:00 a 11:30**'),
('**jue 14-01** (ese día es la PEP 2 de Microeconomía II, 13:45)','**jue 14-01** (ese día es la PEP 2 de Microeconomía II, 13:45). Ojo: el jue 7 ya tiene la PEP 2 de Econometría II y la minuta'),
])
s='agenda/semanas/2026-12-28.md'
ed(s,[
('**práctica del taller de mañana** con la serie `jj`','**práctica de series en R** con la serie `jj` (el taller de mañana ya no lleva nota; esto sirve para la PEP 2, que será online)'),
(linea(s,'**Fecha:** **Taller de Econometría II'),'**Fecha:** **Taller de Econometría II, en horario de clase (08:15-11:10), sin nota y sin enviar**: elegir el mejor ARIMA o SARIMA. Aprovecharlo como ensayo de la PEP 2 online: hacerlo solo, con reloj, y terminar con tu propio guion guardado (serie → diferencias → ACF → ADF → candidatos → Ljung-Box → pronóstico)'),
('guardar el enunciado del taller y lo que entregaste (pégalo en el chat)','guardar el enunciado del taller y tu guion (pega el enunciado en el chat). Anotar lo que se diga de la PEP 2: día, R o a mano, si se puede usar material y cómo se entrega'),
('La presentación tiene que estar lista por si faltan expositores. Total: **1 h 30**.' if False else 'por si faltan expositores. Total: **1 h 30**.','por si faltan expositores. Total: **2 h 05**.'),
])
t=open(s,encoding='utf-8').read(); l=linea(s,'- [ ] **11:00-11:40** · **Econometría II**')
ed(s,[(l,l+'\n- [ ] **11:45-12:20** · **Econometría II** (35): ⭐ **en R**, correr por bloques el laboratorio de la ayudantía 5 (diferencias en diferencias, efectos fijos, logit y ROC) y escribir una frase de interpretación por salida. La PEP 2 será online. `datos/material/econometria-ii/2026-10-30-ayudantia-5-lab-did-fatalities-logit-roc.R`')])
w='agenda/semanas/2027-01-04.md'
L=lambda i,c='':linea(w,i,c)
rep=L('- [ ] **17:00-17:30** · **Econometría II**')
min1='**mini-prueba** con reloj y sin apuntes'
mp=L('- [ ] **09:40-10:30** · **Macroeconomía II**'); co=L('- [ ] **10:40-11:15** · **Macroeconomía II**')
t=open(w,encoding='utf-8').read()
i6=t.index('### 2027-01-06'); i7=t.index('### 2027-01-07'); i8=t.index('### 2027-01-08'); i9=t.index('### 2027-01-09')
def sub(x,a,n): assert x.count(a)==1,(x.count(a),a[:60]); return x.replace(a,n)
d6,d7,d8,d9=t[i6:i7],t[i7:i8],t[i8:i9],t[i9:]
d6=sub(d6,'Total: **2 h 15**. Historia pasa al mar 12: la PEP 2 de Econometría es el viernes.','Total: **2 h 35**. **Mañana a las 08:00, PEP 2 de Econometría, online.** Sin repaso diario: ese tiempo va a Econometría. Historia pasa al mar 12.')
r6=[x for x in d6.split('\n') if '**repaso diario**' in x][0]; d6=d6.replace(r6+'\n','')
d6=sub(d6,'a mano, con reloj y sin apuntes, igual que la prueba.','a mano, con reloj y sin apuntes.')
c6=[x for x in d6.split('\n') if 'corregir con la PAUTA y anotar qué rehacer mañana' in x][0]
d6=d6.replace(c6,c6.replace('anotar qué rehacer mañana','anotar qué rehacer')+'\n- [ ] **14:10-14:40** · **Econometría II** (30): ⭐ rehacer sin mirar lo que salió bajo 60 % y lo que estaba bien pero mal justificado. Dejar listos para mañana R, el enlace, la hoja única y la calculadora')
d7=sub(d7,'**Fecha:** Taller de Comunicación, 11:25:','**Fecha:** Econometría II, **08:00-11:30**: **PEP 2 (40 %)**, **online**, toda la materia. _Si alguien objetó antes del mié 30-12 a las 12:00, es el vie 8 a las 13:45: ver la nota del viernes_\n**Fecha:** Taller de Comunicación, 11:25:')
q=[x for x in d7.split('\n') if x.startswith('> Clases de 08:15')][0]
d7=d7.replace(q,'> **PEP 2 de Econometría de 08:00 a 11:30, y a las 11:25 presentas la minuta en la FAE783:** rendirla en la facultad o cerca y entregar a las 11:00. Es también el último día que entra en la PEP 2 de Micro. Total: **40 min**.')
f7=[x for x in d7.split('\n') if x.startswith('**Fecha:** Taller de Comunicación: **PEP 2 oral')][0]
d7=d7.replace(f7,f7+'\n\n- [ ] **07:35-07:50** · **Econometría II** (15): probar internet, abrir R, el enlace y la hoja única. Leer primero todo el enunciado y sus reglas sobre material e IA',1) if False else d7
a7=[x for x in d7.split('\n') if x.startswith('- [ ] **16:40-16:50**')][0]
d7=d7.replace(a7,'- [ ] **07:35-07:50** · **Econometría II** (15): probar internet y abrir R, el enlace y la hoja única. Al empezar, leer todo el enunciado y sus reglas. **Durante la prueba, ni este chat ni otro:** respuestas hechas con IA = nota mínima\n- [ ] **11:00-11:15** · **Econometría II** (15): ⭐ entregar y guardar el enunciado, tus respuestas y el guion; si no se puede descargar, escribir de memoria enunciados y puntajes\n'+a7)
d7=d7.replace(rep+'\n','')
f8=[x for x in d8.split('\n') if x.startswith('**Fecha:** Econometría II')][0]; d8=d8.replace(f8+'\n','')
q8=[x for x in d8.split('\n') if x.startswith('> **PEP 2 de Econometría')][0]
d8=d8.replace(q8,'> La PEP 2 de Econometría fue ayer. Total: **1 h 35**. _Si al final se rinde hoy (13:45): la mini-prueba y su corrección pasan al sáb 9, 09:40, y ayer a las 17:00 se rehace lo que falló en el simulacro 2._')
m8=[x for x in d8.split('\n') if x.startswith('- [~] Macroeconomía II')][0]
R=[x for x in d9.split('\n') if x.startswith('- [ ] **09:30-09:40** · **Varios**')][0]
d8=d8.replace(m8,'\n'.join([R.replace('09:30-09:40','12:50-13:00'),mp.replace('09:40-10:30','13:45-14:35'),co.replace('10:40-11:15','14:45-15:20')]))
for s0 in ('- [ ] **12:50-13:20** · **Econometría II**','- [ ] **15:05-15:20** · **Econometría II**'):
    x=[y for y in d8.split('\n') if y.startswith(s0)][0]; d8=d8.replace(x+'\n','')
q9=[x for x in d9.split('\n') if x.startswith('> Llega cargado')][0]
d9=d9.replace(q9,'> Total: **1 h 20**. _La mini-prueba de Macro volvió al vie 8; si no se hizo, va hoy a las 09:40 y colusión se corre al mié 13, 11:25._').replace(mp+'\n','- [~] Macroeconomía II · mini-prueba (50) y su corrección (35) → vie 8-01, 13:45\n',1).replace(co+'\n','',1)
n=t[:i6]+d6+d7+d8+d9; open(w,'w',encoding='utf-8',newline='\r\n' if b'\r\n' in open(w,'rb').read() else '\n').write(n); print('ok',w)
