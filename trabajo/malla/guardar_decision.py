import sys
base=sys.argv[1]
def leer(p):
    t=open(p,encoding='utf-8',newline='').read(); return t.replace('\r\n','\n'), '\r\n' in t
def esc(p,t,crlf):
    open(p,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t)
def cambia(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)

p=base+'/carrera/2026-12-21-malla-electivos-minors-y-magister.md'
t,c=leer(p)
sec='''## Cómo decidir 2027-1 [S]: empezar por aquí
**Nada está decidido.** Los planes A, B y C son propuestas; el detalle está en «Escenarios para 2027-1».

**Fechas**
- **Toma de ramos: entre el 16 y el 22 de enero de 2027**, estimación del estudiante (21-12), por confirmar con el calendario oficial.
- 5-01: correo a Droller, pidiendo respuesta antes del 15-01.
- 15-01: sesión de decisión (30 min) con esta tabla llena.
- 18 al 22-01: suficiencias, en la misma semana que la toma. Puede que falten notas finales: decidir con lo que haya y anotar qué es provisorio.

**Datos que faltan (llenar)**

| De qué depende | Dato al 15-01 | Qué cambia |
|---|---|---|
| Micro II | ___ | Reprobado → plan C |
| Vía del magíster aprobada por escrito | ___ | Sin aprobación → plan B |
| Macro II, nota final | ___ | Bajo 5,0 → plan B |
| Qué ramos se dictan en 2027-1, y si Programación está | ___ | Sin Análisis Macro → plan B. Sin Programación → rehacer el semestre |
| Por cuántos electivos vale cada ramo, y sus SCT | ___ | Por dos: ruta de un año posible. Por uno: 2 o 3 ramos en total |
| Período para modificar o botar ramos después del 26-02 | ___ | Ver «Programación» |
| Horas de la ayudantía | ___ | Una sola, si cabe en la carga |

**Orden para decidir**
1. ¿Micro II aprobado? No → **C**.
2. ¿Vía por escrito, Análisis Macro dictado y Macro II en 5,0 o más? Las tres → **A**. Falta una → **B**.
3. Si a la fecha de la toma falta la aprobación → inscribir **B** y preguntar si se puede cambiar después.

**Programación (corrige la regla del 26-02).** La toma es antes del curso de verano, así que esa prueba no puede decidir la inscripción.
- Con período de modificación: inscribir A con 2 electivos livianos y, si el 26-02 no llega a 5,0, botar uno.
- Sin período de modificación: elegir en enero entre 1 y 2 electivos livianos, según cuánto se comprometa con el verano.

**Dos ramos del magíster a la vez (Macro + Micro): descartado por defecto.** Una de sus condiciones era la prueba del 26-02. Se reabre solo si se cumple el resto de las condiciones y se puede botar un ramo en marzo sin que cuente como reprobado.

'''
t=cambia(t,'## Fuentes\n',sec+'## Fuentes\n')
t=cambia(t,'Si no llega, se toma igual, pero con 1 electivo liviano en vez de 2.','Si no llega, se toma igual; el ajuste de electivos depende de si hay período de modificación (ver «Cómo decidir 2027-1»).')
t=cambia(t,'5. **PDF de la nueva resolución**','''5. ¿Hasta cuándo se puede modificar la inscripción o botar un ramo sin que cuente como reprobado? ¿También los del magíster?
6. ¿Qué requisitos piden los ramos de profundización? ¿Cuántas horas semanales tiene la ayudantía?
7. **PDF de la nueva resolución**''')
esc(p,t,c)

p=base+'/agenda/calendario.md'
t,c=leer(p)
L=t.split('\n')
i=[k for k,l in enumerate(L) if l.startswith('| 2027-01-05 ') and 'Droller' in l]; assert len(i)==1
i=i[0]
L[i]=cambia(L[i],'Sumar las preguntas sobre los ramos del magíster:','**Pedir respuesta antes del 15-01**, porque la toma de ramos sería del 16 al 22-01. Sumar las preguntas sobre los ramos del magíster («Preguntas para Droller»):')
f='`datos/carrera/2026-12-21-malla-electivos-minors-y-magister.md`'
L[i+1:i+1]=[
f'| 2027-01-15 | — | Varios | **Decidir los ramos de 2027-1** (30 min): llenar la tabla «Cómo decidir 2027-1» con notas y respuesta de Droller, y elegir plan A, B o C. {f} | pendiente | propuesta de Claude, 21-12 |',
'| 2027-01-16 | — | Varios | **Toma de ramos 2027-1**: entre el 16 y el 22 de enero. Se cruza con las suficiencias (18 al 22-01). Buscar la fecha oficial y si hay período de modificación | por confirmar (estimación) | estimación del estudiante, 21-12 |',
f'| 2027-02-26 | — | Varios | **Revisar la carga de 2027-1**: si hizo el plan de verano de Programación y no llegó a 5,0 en la prueba, botar un electivo, si se puede modificar. {f} | pendiente | propuesta de Claude, 21-12 |']
esc(p,'\n'.join(L),c)

p='C:/Espacio de trabajo Metodologia de estudio/.claude/handoffs/2026-12-21-2131-malla-magister.md'
t,c=leer(p)
t=cambia(t,'fecha: 2026-12-21 (actualizado tras analizar Programación)','fecha: 2026-12-21 (actualizado con la fecha de la toma de ramos)')
t=cambia(t,'la vía aún no es oficial y se decide con las notas de 2026-2.','nada decidido; se decide el 15-01, antes de la toma de ramos (16 al 22-01, por confirmar).')
a=t.index('## Próximo paso exacto'); b=t.index('## Pendientes')
t=t[:a]+'''## Próximo paso exacto
- Antes del 5-01: nada obligatorio. El 5-01: redactar con el estudiante el correo a Droller (ayudantía + preguntas del archivo), con respuesta antes del 15-01.
- El 15-01: llenar la tabla de «Cómo decidir 2027-1» y elegir A, B o C.

'''+t[b:]
t=cambia(t,'- 5-01: redactar con el estudiante el correo a Droller (ayudantía + preguntas del archivo).\n','- Confirmar la fecha oficial de la toma de ramos y si hay período de modificación.\n- Plan de verano de Programación (25-01 al 26-02): ofrecido, sin respuesta; no está en la agenda. Preguntar por qué reprobó y cómo terminó la suficiencia de septiembre.\n')
t=cambia(t,'- Fines de enero: decidir con las notas cuántos ramos del magíster tomar.\n','')
t=cambia(t,'- El archivo de `datos/carrera/`: «Situación','- El archivo de `datos/carrera/`: primero «Cómo decidir 2027-1» y «Escenarios para 2027-1»; si hace falta, «Situación')
esc(p,t,c)
