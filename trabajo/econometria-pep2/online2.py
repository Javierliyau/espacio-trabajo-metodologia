import re
C='2026-12-30-correos-pfeng-pep2-online-y-taller-sin-nota.md'; M='material/econometria-ii/'
def ed(f,subs):
    b=open(f,'rb').read().decode('utf-8'); crlf='\r\n' in b; t=b.replace('\r\n','\n')
    for a,n in subs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,n)
    open(f,'wb').write((t.replace('\n','\r\n') if crlf else t).encode('utf-8')); print('ok',f)
def lin(f,ini):
    r=[l.rstrip('\r') for l in open(f,encoding='utf-8').read().split('\n') if l.startswith(ini)]; assert len(r)==1,(f,ini,len(r)); return r[0]
h='agenda/horas-pep2.md'
l=lin(h,'> **Cambio del mar 29-12 en la noche**')
ed(h,[(l,l+'\n\n> **Cambio del mié 30-12** (Claude): la PEP 2 de Econometría será **online**, el **jue 7-01 de 08:00 a 11:30** si nadie objeta antes de las 12:00 de hoy. Entran 35 min de laboratorio en R (dom 3) y 15 para preparar el equipo; sale el repaso liviano de 30 min. La mini-prueba de Macro vuelve al vie 8.'),
('| Econometría II (40 %) | vie 8-01, 13:45 por confirmar | 5 h 25 | **7 h 55** (con 55 min para el taller del 31-12) |','| Econometría II (40 %) | jue 7-01, 08:00, online (si nadie objeta) | 5 h 25 | **8 h 15** (con los 55 min de series de hoy) |'),
('**20 h 35**','**20 h 55**')])
p='agenda/plan-enero.md'
ed(p,[('PEP 2, 40 %, **presencial y escrita**, toda la materia · taller ARIMA/SARIMA el jue 31-12 | **vie 8-01** (correo del 29-12), 13:45 por confirmar |','PEP 2, 40 %, **online**, toda la materia · taller ARIMA/SARIMA el jue 31-12, sin nota | **jue 7-01**, 08:00 a 11:30, si nadie objeta antes del mié 30 a las 12:00; si no, vie 8-01 |'),
('**Fecha de Econometría: resuelta el 29-12** (vie 8-01, presencial). Las semanas ya están movidas: la mini-prueba de Macro pasa al sáb 9 y la HI05 de Historia al mar 12.','**Fecha de Econometría (30-12): jue 7-01, online, de 08:00 a 11:30**, si nadie objeta antes de las 12:00 del mié 30. Las semanas ya están movidas: la mini-prueba de Macro queda el vie 8 y la HI05 de Historia el mar 12. Si pasa al vie 8, la nota de ese día dice qué se mueve.')])
m='agenda/mapa-predicciones-pep2.md'
ed(m,[('| Econometría II (vie 8-01) |','| Econometría II (jue 7-01, online, si nadie objeta) |'),('antes del 8-01, ese manda |','antes de la prueba, ese manda |'),
('## 2. Econometría: tema, ejercicio y día\n','## 2. Econometría: tema, ejercicio y día\n\n> **Desde el 30-12 la prueba es online**, y los porcentajes se hicieron pensando en una presencial a mano. Sube lo que se hace en R o leyendo salidas; baja el cálculo a mano. Detalle en la predicción, «Cambio de condiciones».\n'),
('«Huecos» = [5','«Lab 5» = [laboratorio en R de la ayudantía 5](../material/econometria-ii/2026-10-30-ayudantia-5-lab-did-fatalities-logit-roc.R). «Huecos» = [5'),
('| Banco 8 · simulacro 2, P3 |','| Banco 8 · lab 5 · simulacro 2, P3 |'),
('| Logit o probit | 35 % | Banco 12 ·','| Logit o probit | 35 % | Banco 12 · lab 5 ·'),
('| Simulacro 2, P5. De reserva: banco 10 y 11 | mié 6 |','| Lab 5 · simulacro 2, P5. De reserva: banco 10 y 11 | dom 3 · mié 6 |'),
('| ROC o matriz de confusión | 30 % | Banco 12 ·','| ROC o matriz de confusión | 30 % | Banco 12 · lab 5 ·'),
('Sin contar el taller, el plan da cerca de 69 % a series, 18 % a DiD y panel y 13 % a respuesta binaria.','Sin contar el taller ni el lab 5, el plan da cerca de 69 % a series, 18 % a DiD y panel y 13 % a respuesta binaria.'),
('mini-prueba 3a | lun 4 · sáb 9 |','mini-prueba 3a | lun 4 · vie 8 |'),('3.ª alternativa | lun 4 · sáb 9 |','3.ª alternativa | lun 4 · vie 8 |'),('mini-prueba 1 | dom 3 · sáb 9 |','mini-prueba 1 | dom 3 · vie 8 |'),('mini-prueba 2a | lun 4 · sáb 9 |','mini-prueba 2a | lun 4 · vie 8 |'),('| mié 30 · sáb 9 · dom 10 |','| mié 30 · vie 8 · dom 10 |')])
r=M+'2026-12-30-prediccion-pep2-y-taller.md'
ed(r,[('## Taller: qué esperar\n',f'''## Cambio de condiciones (30-12, después de emitida)

El profesor corrigió: la PEP 2 es **online**, con ventana de 08:00 a 11:30, el jue 7-01 si nadie objeta ([correos]({C})). Los porcentajes de arriba **no se tocan**, pero se hicieron pensando en una prueba presencial y a mano. A juicio de Claude, sin medirlo:

- **Sube:** trabajar con un archivo de datos, leer salidas y justificar por escrito; SLEP-SIMCE y otros casos chilenos. En Econometría I, sus dos evaluaciones para la casa fueron en R, con datos chilenos y entregando el código.
- **Baja:** serie corta a mano, Ljung-Box con cálculo, verdadero o falso.
- **Igual:** qué materia entra y el peso de las series. Los casos de Wooldridge siguen siendo posibles: sus datos están en el paquete `wooldridge` de R.
- **El taller del 31-12 ya no lleva nota ni se envía.** Es la mejor muestra de lo que puede pedir en la PEP 2.

## Taller: qué esperar
'''),('- PEP 2 8-01:','- PEP 2 (7 u 8-01):')])
g=M+'2026-12-29-guia-taller-arima-sarima.md'
ed(g,[('**Confirmado:** jueves 31-12, en horario de clases; va a la bolsa de talleres;',f'> **30-12: el taller se hace, pero sin nota y sin enviar** ([correos]({C})). Vale como ensayo de la PEP 2, que será online: hacerlo solo, con reloj, y guardar tu propio guion.\n\n**Confirmado:** jueves 31-12, en horario de clases;')])
i=M+'INDICE.md'
l=lin(i,'- [2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md]')
t=open(i,encoding='utf-8').read().split('\n')
a=[x for x in t if x.startswith('- [2026-12-30-prediccion-')]; assert len(a)==4
ed(i,[(l,f'- [{C}]({C}): **vigente.** Correos del profesor: **PEP 2 online**, jue 7-01 de 08:00 a 11:30 si nadie objeta; **taller del 31-12 sin nota y sin enviar**; notas de la PEP 1 por llegar.\n'+l.replace(': correo del profesor:',': _corregido por los correos de arriba._ Decía:')),(a[2]+'\n',''),(a[3] if a[3] in t and t[-1]!=a[3] else a[3],'')])
q='programas/econometria-ii-protocolo-chat.md'
l=lin(q,'| **PEP 2 (40 %): vie 8-01-2027')
ed(q,[(l,f'| **PEP 2 (40 %): online, entra toda la materia del semestre. Jue 7-01-2027, de 08:00 a 11:30**, si nadie objeta antes del mié 30-12 a las 12:00; si no, vie 8-01 en su bloque. El correo dice «jueves 8/enero», pero el jueves es 7. No dice si es en R o a mano ni si se puede usar material. En Econometría I, lo que tomó para la casa fue en R, con datos chilenos y código. **En la PEP 1 cayeron ejercicios de Wooldridge casi textuales:** practicar con `material/econometria-ii/2026-12-29-banco-wooldridge-pep2.pdf`. **Durante la prueba este chat no ayuda** (ver la fila de IA) | V (correos de B. Pfeng 29 y 30-12: `material/econometria-ii/{C}`); el día, C |')])
f=M+'2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md'
ed(f,[('## Lo que dice (textual)',f'> **Corregido por el profesor esa misma noche y el 30-12:** la PEP 2 es **online** (jue 7-01 si nadie objeta) y el taller va **sin nota**. Ver `{C}`.\n\n## Lo que dice (textual)')])
f=M+'2026-12-18-correo-riquelme-pep2-online-toda-la-materia.md'
l=lin(f,'> **Corregido el 29-12 por el profesor')
ed(f,[(l,f'> **Vale lo de este correo: online y toda la materia.** El 29-12 el profesor escribió «presencial» y esa misma noche lo corrigió a online. Fecha y detalles: `{C}`.')])
