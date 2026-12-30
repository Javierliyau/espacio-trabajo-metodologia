import sys,re
D=sys.argv[1]; M='material/econometria-ii/'
def ed(f,pares):
    p=D+'/'+f; b=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in b; s=b.replace('\r\n','\n')
    for a,n in pares:
        assert s.count(a)==1,(f,s.count(a),a[:90])
        s=s.replace(a,n)
    if crlf: s=s.replace('\n','\r\n')
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',f)
def linea(f,ini):
    l=[x for x in open(D+'/'+f,encoding='utf-8').read().split('\n') if x.startswith(ini)]; assert len(l)==1,(f,ini,len(l)); return l[0]
pe='agenda/plan-enero.md'
ed(pe,[
('PEP 2, 40 %, en línea, toda la materia | **jue 7-01, provisional** (sin confirmar; la otra opción es el jue 14) | 70 de 100 | Correlogramas (avisados por el profesor) y justificar con números',
 'PEP 2, 40 %, **presencial y escrita**, toda la materia · taller ARIMA/SARIMA el jue 31-12 | **vie 8-01** (correo del 29-12), 13:45 por confirmar | 70 de 100 | Ejercicios de Wooldridge hechos con lápiz (en la PEP 1 cayeron del libro), correlogramas y justificar con números'),
('`…-pfeng` · **Historia:**','`…-pfeng` · **Econometría:** `2026-12-29-banco-wooldridge-pep2` y `2026-12-29-simulacro-2-pep2-wooldridge` · **Historia:**'),
('**Si cambia la fecha de Econometría:**\n\n','**Fecha de Econometría: resuelta el 29-12** (vie 8-01, presencial). Las semanas ya están movidas: la mini-prueba de Macro pasa al sáb 9 y la HI05 de Historia al mar 12.\n'),
(linea(pe,'- **Jue 7-01:** no cambia nada')+'\n',''),(linea(pe,'- **Jue 14-01, el mismo día que Micro**')+'\n',''),
('- **Otro día:** mover el simulacro a 3 o 4 días antes.\n',''),
])
ed('agenda/horas-pep2.md',[
('| Econometría II (40 %) | jue 7-01, provisional | 5 h 25 | **3 h 10** | 3,3 | 4,0 → 5,2 |','| Econometría II (40 %) | vie 8-01, 13:45 por confirmar | 3 h 10 | **7 h 20** (con 55 min para el taller del 31-12) | 3,3 | sin recalcular (con 3 h 10 era 4,0 → 5,2) |'),
('| **Total** | | **19 h 05** | **15 h 50** | | |','| **Total** | | **19 h 05** | **20 h** | | |'),
('## 1. Horas por prueba','> **Cambio del mar 29-12 en la noche** (Claude): el profesor fijó la PEP 2 de Econometría para el vie 8-01, presencial. Se le suman 4 h 10 con ejercicios de Wooldridge y un simulacro completo. Se ajustó a mano, sin volver a correr el optimizador. Los otros ramos conservan sus horas; solo cambian de día.\n\n## 1. Horas por prueba'),
('- **Cuando Econometría tenga fecha:** las reglas están en `plan-enero.md` §3.','- **Después del taller del jue 31-12:** si costó, el banco de Wooldridge parte por los ejercicios de series.'),
])
pr='programas/econometria-ii-protocolo-chat.md'; l=linea(pr,'| **PEP 2 (40 %): online')
ed(pr,[(l,'| **PEP 2 (40 %): vie 8-01-2027, presencial y escrita como la PEP 1, entra toda la materia del semestre.** Hora supuesta 13:45 (bloque V4, 80 min). Reemplaza al «online» del correo del 18-12. **En la PEP 1 cayeron ejercicios de Wooldridge casi textuales:** practicar con `material/econometria-ii/2026-12-29-banco-wooldridge-pep2.pdf` | V (correo de B. Pfeng 29-12: `material/econometria-ii/2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md`); la hora, C |')])
g=M+'2026-12-29-guia-taller-arima-sarima.md'
ed(g,[('**Antes de partir, preguntar por el chat del curso:** ¿se puede usar el cuaderno del profesor como base?, ¿R o Python?, ¿qué se entrega?','**Lo primero, buscar en el enunciado:** si se puede partir del cuaderno del profesor, si es en R o en Python y qué se entrega. Si no lo dice, se pregunta en la clase, al empezar.')])
c=M+'2026-12-12-contraste-prediccion-pep1-cimiento.md'
ed(c,[('Etiquetas: **[R]**','**Agregado el 29-12-2026:** el estudiante confirmó que el profesor puso los ejercicios «tal cual» de Wooldridge y que la prueba salió muy mal. Sigue sin haber enunciado, puntajes ni nota, así que el banco y los parámetros no se tocan. Lección para la PEP 2: el tema se había previsto; faltó resolver los ejercicios del libro con lápiz.\n\nEtiquetas: **[R]**')])
i=M+'INDICE.md'; s=open(D+'/'+i,encoding='utf-8').read(); filas=[x for x in s.split('\n') if x.startswith('| `20')]; u=filas[-1]; ul=[x for x in s.split('\n') if x.startswith('- [2026-12-25-simulacro-pep-2-pfeng.pdf]')][0]
ed(i,[(u,u+'''
| `2026-12-10-clase-series-de-tiempo-arima-sarima.pdf` | adjunto del 29-12 | Series de tiempo: ARIMA, SARIMA y correlogramas | Láminas de la clase del 10-12 | No |
| `2026-12-17-cuaderno-sarima-imacec-pfeng.ipynb` y `2026-12-17-imacec.csv` | adjuntos del 29-12 | Elegir un SARIMA para el IMACEC, en Python | Cuaderno del profesor y sus datos. **Modelo del taller del 31-12** | Nota: [clase 8](../../clases/2026-12-17-econometria-ii-clase-8-sarima-imacec.md) |
| `2026-12-18-ayudantia-7-guia-series-de-tiempo.pdf` y `2026-12-18-ayudantia-7-lab-series-de-tiempo.R` | adjuntos del 29-12 | Series de tiempo, en R | Guía y lab de la ayudantía 7 | El script es texto |'''),
('## Notas de clase relacionadas\n\n','## Notas de clase relacionadas\n\n- [Clase 8 (17-12)](../../clases/2026-12-17-econometria-ii-clase-8-sarima-imacec.md): video del SARIMA para el IMACEC, con minutos y correcciones\n'),
(ul,ul+'''
- [2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md](2026-12-29-correo-pfeng-taller-31-12-y-pep2-presencial.md): correo del profesor: **taller ARIMA/SARIMA el jue 31-12** y **PEP 2 el vie 8-01, presencial y escrita, toda la materia**.
- [2026-12-29-guia-taller-arima-sarima.md](2026-12-29-guia-taller-arima-sarima.md): guía propia del taller en 8 pasos, con práctica de 55 min y solución. Usa `2026-12-29-practica-taller-arima-sarima.R` y `2026-12-29-practica-jj.csv`.
- [2026-12-29-banco-wooldridge-pep2.pdf](2026-12-29-banco-wooldridge-pep2.pdf) (+ `.tex`, 8 pp.) y su [PAUTA](2026-12-29-banco-wooldridge-pep2-PAUTA.pdf): 12 ejercicios propios al estilo de Wooldridge, de toda la materia. No abrir la PAUTA antes de resolver.
- [2026-12-29-simulacro-2-pep2-wooldridge.pdf](2026-12-29-simulacro-2-pep2-wooldridge.pdf) (+ `.tex`, 3 pp.) y su [PAUTA](2026-12-29-simulacro-2-pep2-wooldridge-PAUTA.pdf): simulacro completo, 100 puntos en 80 min. Reservado para el mié 6-01.''')])
