import sys,re
A=sys.argv[1]
def ed(f,pares):
    p=A+'/'+f; b=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in b; s=b.replace('\r\n','\n')
    for a,n in pares:
        assert s.count(a)==1,(f,s.count(a),a[:90])
        s=s.replace(a,n)
    if crlf: s=s.replace('\n','\r\n')
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',f,len(pares))
M='`datos/material/econometria-ii/'
cal=open(A+'/calendario.md',encoding='utf-8').read().split('\n')
fp=[l for l in cal if l.startswith('| 2027-01-07 | — | Econometría II | **PEP 2 (40 %)**')]; ft=[l for l in cal if l.startswith('| 2026-12-31 | 08:15 | Econometría II | **Taller de Econometría**')]
assert len(fp)==1 and len(ft)==1
ed('calendario.md',[
(fp[0],'| 2027-01-08 | 13:45 | Econometría II | **PEP 2 (40 %)**: **presencial y escrita**, igual que la PEP 1, y **entra toda la materia del semestre** (correo del profesor, 29-12; reemplaza al «online» del 18-12). Hora supuesta: bloque del viernes, 13:45-15:05, 80 min como la PEP 1; el correo no la dice | confirmado (día, modalidad y alcance) · por confirmar (hora y sala) | correo B. Pfeng 29-12 · `material/econometria-ii/2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md` |'),
(ft[0],'| 2026-12-31 | 08:15 | Econometría II | **Taller de Econometría**: elegir el mejor modelo ARIMA o SARIMA para una serie, como en el video del IMACEC. Se resuelve **en horario de clase** (08:15-11:10) y **suma a la bolsa de talleres**. No se sabe el lenguaje, qué se entrega ni si se puede usar IA: mirarlo en el enunciado. Preparación: `material/econometria-ii/2026-12-29-guia-taller-arima-sarima.md` | confirmado (día, tema y nota) · por confirmar (entrega) | correo B. Pfeng 29-12 |'),
(' Mismo día que la PEP 2 de Econometría II (provisional)',' La PEP 2 de Econometría II es al día siguiente (vie 8-01)'),
])
ed('semanas/2026-12-28.md',[
('es la mejor de la semana. Total: **2 h 05**.','es la mejor de la semana. Total: **2 h 35**. _Si no alcanza, se corre la sesión 4 del Informe 43 al sáb 2; la práctica del taller no._'),
('- [ ] **13:50-14:15** · **Econometría II** (25): **hoja única de todo el semestre, solo de memoria**; marcar con un círculo lo que no salga. Sirve para el taller de mañana y para elegir qué mirar antes del simulacro',
 '- [ ] **13:50-14:45** · **Econometría II** (55): ⭐ **práctica del taller de mañana** con la serie `jj`, siguiendo los 8 pasos de '+M+'2026-12-29-guia-taller-arima-sarima.md`. Al final, comparar con la solución de la misma guía\n- [~] Econometría II · hoja única del semestre → sáb 2-01, 11:20'),
('- [ ] **14:30-14:35** · **Emprendimiento** (5)','- [ ] **14:50-14:55** · **Emprendimiento** (5)'),
('**Fecha:** **Taller de Econometría II en la mañana** (hora asumida 08:15, por confirmar)','**Fecha:** **Taller de Econometría II, en horario de clase (08:15-11:10)**: elegir el mejor ARIMA o SARIMA; suma a la bolsa de talleres. Tener a mano la guía y el cuaderno del profesor, si el enunciado lo permite'),
('> Mañana telemática y tarde suspendida. Total: **40 min**.\n','> Mañana telemática y tarde suspendida. Total: **45 min**.\n\n- [ ] **11:10-11:15** · **Econometría II** (5): guardar el enunciado del taller y lo que entregaste (pégalo en el chat)'),
('### 2027-01-02 · sáb\n\n> Total: **1 h 20**.','### 2027-01-02 · sáb\n\n> Total: **2 h 05**.'),
('- [ ] **12:05-12:10** · **Emprendimiento** (5): chat 3',
 '- [ ] **11:20-11:45** · **Econometría II** (25): **hoja única de todo el semestre, solo de memoria**; marcar con un círculo lo que no salga\n- [ ] **11:50-12:10** · **Econometría II** (20): ⭐ **banco Wooldridge, ejercicio 1**, con lápiz y sin apuntes; corregir con la PAUTA. '+M+'2026-12-29-banco-wooldridge-pep2.pdf`\n- [ ] **12:15-12:20** · **Emprendimiento** (5): chat 3'),
('tiene que estar lista por si faltan expositores. Total: **50 min**.','tiene que estar lista por si faltan expositores. Total: **1 h 30**.'),
('La 6 y la 7 se dejan fuera: 18 % de probabilidad','La 6 y la 7 se dejan fuera: 18 % de probabilidad\n- [ ] **11:00-11:40** · **Econometría II** (40): **banco Wooldridge, ejercicios 8 y 12**, y corregir con la PAUTA'),
])
s4=open(A+'/semanas/2027-01-04.md',encoding='utf-8').read()
hist=re.search(r'- \[ \] \*\*13:30-14:30\*\* · \*\*Historia Económica Mundial\*\* \(60\): (.*)\n',s4)
fpep=re.search(r'\*\*Fecha:\*\* Econometría II: \*\*PEP 2 \(40 %\)\*\*.*\n',s4)
mini=re.search(r'- \[ \] \*\*08:15-09:05\*\* · (\*\*Macroeconomía II\*\* \(50\).*)\n',s4)
ed('semanas/2027-01-04.md',[
('- [ ] **13:30-14:10** · **Econometría II** (40): ⭐ **simulacro, P2 y P3** con reloj, 26 min · corregir (14). En cada una, dos puntajes: resultado y justificación',
 '- [ ] **13:30-14:10** · **Econometría II** (40): ⭐ **banco Wooldridge, ejercicios 2, 3 y 6**, con lápiz y sin apuntes · corregir. En cada uno, dos puntajes: resultado y justificación. '+M+'2026-12-29-banco-wooldridge-pep2.pdf`'),
('- [ ] **14:20-15:00** · **Econometría II** (40): ⭐ **simulacro, P4 y P5** con reloj, 26 min, aplicando lo corregido recién · corregir y anotar lo que quedó bajo 60 % (14)',
 '- [ ] **14:20-15:00** · **Econometría II** (40): ⭐ **banco Wooldridge, ejercicios 10 y 11** · corregir y anotar lo que quedó bajo 60 %. _P2 a P5 del simulacro del 25-12 quedan de reserva_'),
('> Presentas a las 08:15. Total: **2 h**.','> Presentas a las 08:15. Total: **2 h 15**. Historia pasa al mar 12: la PEP 2 de Econometría es el viernes.'),
('- [ ] **11:25-12:05** · **Econometría II** (40): ⭐ rehacer sin mirar lo que salió bajo 60 % y lo que estaba bien pero mal justificado. _Va primero por si la PEP 2 es el jue 7_',
 '- [ ] **11:25-12:45** · **Econometría II** (80): ⭐ **simulacro 2 completo**, a mano, con reloj y sin apuntes, igual que la prueba. '+M+'2026-12-29-simulacro-2-pep2-wooldridge.pdf`\n- [ ] **13:30-14:05** · **Econometría II** (35): ⭐ corregir con la PAUTA y anotar qué rehacer mañana'),
(hist.group(0),'- [~] Historia Económica Mundial · respuesta HI05 con reloj (60) → mar 12-01, 15:20\n'),
(fpep.group(0),''),
('Es el último día que entra en la PEP 2 de Micro. Total: **10 min**.','Es el último día que entra en la PEP 2 de Micro. Mañana, PEP 2 de Econometría: nada nuevo. Total: **40 min**.'),
('escribir también «actualiza la predicción de Macro y Micro»','escribir también «actualiza la predicción de Macro y Micro»\n- [ ] **17:00-17:30** · **Econometría II** (30): ⭐ rehacer sin mirar lo que salió bajo 60 % en el simulacro 2 y lo que estaba bien pero mal justificado'),
(re.search(r'> La mini-prueba va a la hora.*\n',s4).group(0),'> **PEP 2 de Econometría a las 13:45** (hora supuesta). La mañana queda libre de estudio de otros ramos. Total: **45 min**.\n'),
('**Fecha:** Historia Económica Mundial: **Ver si el profesor subió','**Fecha:** Econometría II, 13:45: **PEP 2 (40 %)**, presencial y escrita, toda la materia. Hora supuesta (bloque V4, 80 min); confirmar hora y sala\n**Fecha:** Historia Económica Mundial: **Ver si el profesor subió'),
(mini.group(0),'- [~] Macroeconomía II · mini-prueba (50) y su corrección (35) → sáb 9-01, 09:40\n'),
('- [ ] **12:50-13:00** · **Varios** (10): **repaso diario**, 2 preguntas a mano, lo primero del día. Escribe «repaso» en el chat. _Día malo: una sola (5 min)_\n- [ ] **13:00-13:35** · **Macroeconomía II** (35): ⭐ corregir con la PAUTA (15) y rehacer sin mirar lo que salió bajo 60 % o mal justificado (20)\n',
 '- [ ] **12:50-13:20** · **Econometría II** (30): repaso liviano: la hoja única y los errores del simulacro 2. Hoy no hay repaso diario. Llevar lápiz, calculadora y credencial\n- [ ] **15:05-15:20** · **Econometría II** (15): ⭐ al salir, escribir de memoria **todos los enunciados y puntajes** (en la PEP 1 no se hizo y se perdió el dato)\n'),
('### 2027-01-09 · sáb\n\n> Total: **1 h 45**.','### 2027-01-09 · sáb\n\n> Llega cargado porque la mini-prueba de Macro venía del viernes. Total: **2 h 45**. _Si no alcanza, se corre colusión al mié 13, 11:25._'),
('- [ ] **09:40-10:05** · **Macroeconomía II** (25): **Ramsey, segunda parte**','- [ ] **09:40-10:30** · '+mini.group(1)+'\n- [ ] **10:40-11:15** · **Macroeconomía II** (35): ⭐ corregir con la PAUTA (15) y rehacer sin mirar lo que salió bajo 60 % o mal justificado (20)\n@@RAMSEY@@'),
('- [ ] **10:15-10:40** · **Microeconomía II** (25): **colusión**','- [ ] **12:20-12:45** · **Microeconomía II** (25): **colusión**'),
('- [ ] **11:15-12:00** · **Política Económica** (45)','- [ ] **11:25-12:10** · **Política Económica** (45)'),
('> Víspera de Macro: nada nuevo. Total: **1 h**.','> Víspera de Macro: nada nuevo. Total: **1 h 25**.'),
('- [ ] **10:50-11:20** · **Historia Económica Mundial** (30)','@@R2@@- [ ] **10:50-11:20** · **Historia Económica Mundial** (30)'),
])
p=A+'/semanas/2027-01-04.md'; b=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in b else '\n'
m=re.search(r'@@RAMSEY@@(.*?)\r?\n',b); b=b.replace(m.group(0),''); b=b.replace('@@R2@@','- [ ] **10:15-10:40** · **Macroeconomía II** (25): **Ramsey, segunda parte**'+m.group(1)+nl)
b=b.replace('- [ ] **12:20-12:45** · **Microeconomía II**','@@C@@',1)
lc=re.search(r'@@C@@.*?\r?\n',b).group(0); b=b.replace(lc,''); i=re.search(r'- \[ \] \*\*11:25-12:10\*\* · \*\*Política Económica\*\* \(45\).*?\r?\n',b); b=b[:i.end()]+lc.replace('@@C@@','- [ ] **12:20-12:45** · **Microeconomía II**')+b[i.end():]
assert '@@' not in b; open(p,'w',encoding='utf-8',newline='').write(b)
s11=open(A+'/semanas/2027-01-11.md',encoding='utf-8').read()
q=re.search(r' _Si la PEP 2 de Econometría es el jue 14[^_]*_',s11); print('nota mié 13:',q.group(0) if q else None)
mc=re.search(r'- \[ \] \*\*14:10-15:10\*\* · \*\*Microeconomía II\*\* \(60\).*\n',s11).group(0)
ed('semanas/2027-01-11.md',([(q.group(0),'')] if q else [])+[
(mc,mc+'- [ ] **15:20-16:20** · **Historia Económica Mundial** (60): '+hist.group(1)+'\n'),
('se sube hoy, un día antes del plazo. Total: **1 h 40**.','se sube hoy, un día antes del plazo. Total: **2 h 40**.')])
