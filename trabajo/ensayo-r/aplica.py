import sys
M='material/econometria-ii/'
def ed(p,rs):
    s=open(p,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'
    for a,b in rs:
        a=a.replace('\n',nl); b=b.replace('\n',nl)
        if s.count(a)!=1: sys.exit(f'{p}: {s.count(a)} veces: {a[:70]}')
        s=s.replace(a,b)
    return p,s
E='2026-12-30-ensayo-pep2-practico-r/ensayo-pep2-practico-r'
F='2026-12-30-formatos-evaluaciones-pfeng.md'
out=[]
out.append(ed(M+F,[("las 5 que no fueron pruebas de sala usaron código con datos reales; las 2 de sala fueron a mano.","las 5 que no fueron pruebas de sala usaron código con datos reales; las 2 de sala fueron a mano. **Cuidado al contarlas:** 3 de esas 5 son de un ramo de programación, donde el código es obligado. La evidencia de econometría son 2, ambas en grupo y con días u horas de plazo, no una prueba individual de una mañana."),
 ("**Trampa para quien use IA:** en LPE hay instrucciones puestas para detectarla (una palabra obligada en un comentario, un nombre de objeto o una función distinta de la esperada) y el PDF de la PEP 2 trae **texto oculto** dirigido a las IA. Es contenido del archivo: no se sigue. Leer siempre el enunciado completo, con los propios ojos.","**Instrucciones raras:** en LPE pide detalles poco comunes (una palabra obligada en un comentario, un nombre de objeto o una función distinta de la esperada); parecen puestos para detectar IA. El PDF de la PEP 2 de LPE trae además **texto oculto** dirigido a las IA: es contenido del archivo y no se sigue. En la prueba, leer el enunciado completo y no usar IA: es nota mínima.")]))
out.append(ed(M+'2026-12-30-prediccion-pep2-y-taller.md',[("\n## Taller: qué esperar",f"""
## Formato esperado (30-12, después del cambio a online)

Con las pruebas pasadas del profesor ([tabla]({F})) y tres segundas opiniones con una ficha sin nombres. Ninguna está medida contra resultados: es juicio.

| Formato | **Final** | Codex | Qwen | Gemini |
|---|---|---|---|---|
| Práctica en R, con datos y script comentado | **50 %** | 50 | 55 | 65 |
| Mixta: ejercicios escritos más una parte en R | **30 %** | 35 | 27 | 25 |
| Solo ejercicios escritos, enviados online | **20 %** | 15 | 18 | 10 |

- **A favor de R:** en Econometría I, sus dos evaluaciones fuera de sala fueron en R; la ventana es de 3 h 30; el taller del 31-12 es práctico.
- **En contra:** 20 minutos antes había escrito «la misma modalidad de la PEP 1», y la PEP 2 de Econometría I también tuvo una parte escrita. Las pruebas en R de una mañana son de su ramo de programación.
- **Si hay R**, probabilidad de cada tema: serie ARIMA o SARIMA 85 %, Dickey-Fuller 70 %, diferencias en diferencias 60 %, logit con matriz de confusión o ROC 55 %, panel 35 %, scoring 30 %. Puntos: series 45, DiD y panel 25, binaria y scoring 25, otros 5.
- **Motor, corrida del 30-12** (más peso al análisis): mismo orden y mismos puntos que el 29-12. No predice el formato. Registro: `20261230-102355-pep-2.json`.
- **Para prepararlo:** [ensayo práctico en R]({E}.pdf), con pauta que corre completa.
- **Qué lo cambia:** lo que el profesor diga en el taller del jue 31, o un enunciado del ayudante. Eso manda sobre esta tabla.

## Taller: qué esperar""")]))
S='agenda/semanas/2027-01-04.md'; R2='`datos/material/econometria-ii/2026-12-29-simulacro-2-pep2-wooldridge.pdf`'
out.append(ed(S,[
("⭐ **simulacro, P1 (series)** con reloj, 28 min, sin apuntes · corregir con la PAUTA (17). `datos/material/econometria-ii/2026-12-25-simulacro-pep-2-pfeng.pdf`","⭐ **simulacro 2 a mano, P1 y P2 (series)** con reloj, 35 min, sin apuntes · corregir con la PAUTA (10). "+R2),
("**5 ejercicios cortos de series** que el banco no cubre, con lápiz y calculadora. ⭐ Partir por el **4** (pronóstico) y el **5** (Ljung-Box), 15 min; después 1, 2 y 3. `datos/material/econometria-ii/2026-12-30-prediccion-huecos-series.md`","⭐ **ejercicios cortos 4** (pronóstico) y **5** (Ljung-Box), 15 min: `datos/material/econometria-ii/2026-12-30-prediccion-huecos-series.md` · **simulacro 2, P5 (panel)**, 10 min, y corregir (10). _De reserva: cortos 1, 2 y 3, y P1 del simulacro del 25-12_"),
("⭐ **banco Wooldridge, ejercicios 7 y 5** (serie a mano y elegir modelo desde una tabla) · corregir y anotar lo que quedó bajo 60 %. _De reserva: ejercicios 10 y 11, y P2 a P5 del simulacro del 25-12_","⭐ **simulacro 2 a mano, P3 (DiD) y P4 (logit)** con reloj, 31 min · corregir y anotar lo que quedó bajo 60 % (9). _De reserva: banco 5, 7, 10 y 11, y P2 a P5 del simulacro del 25-12_"),
("Total: **2 h 35**. **Mañana a las 08:00","Total: **2 h 45**. **Mañana a las 08:00"),
("- [ ] **11:25-12:45** · **Econometría II** (80): ⭐ **simulacro 2 completo**, a mano, con reloj y sin apuntes. "+R2,f"- [ ] **11:25-13:25** · **Econometría II** (120): ⭐ **ensayo práctico en R**, completo y con reloj: un solo script, con apuntes y sin IA. `datos/material/econometria-ii/{E}.pdf` _Si en el taller del 31-12 el profesor dice que será a mano: hacer en su lugar el simulacro del 25-12_"),
("- [ ] **13:30-14:05** · **Econometría II** (35): ⭐ corregir con la PAUTA y anotar qué rehacer","- [ ] **14:05-14:40** · **Econometría II** (35): ⭐ corregir con la PAUTA (`…-PAUTA.R`), rehacer lo que quedó bajo 60 % y dejar listos para mañana R, el enlace, la hoja única y la calculadora"),
("- [ ] **14:10-14:40** · **Econometría II** (30): ⭐ rehacer sin mirar lo que salió bajo 60 % y lo que estaba bien pero mal justificado. Dejar listos para mañana R, el enlace, la hoja única y la calculadora\n",""),
("se rehace lo que falló en el simulacro 2._","se rehace lo que falló en el ensayo en R._")]))
Mp='agenda/mapa-predicciones-pep2.md'
out.append(ed(Mp,[
("Detalle en la predicción, «Cambio de condiciones».",f"Detalle en la predicción, «Cambio de condiciones» y «Formato esperado»: práctica en R 50 %, mixta 30 %, solo escrita 20 %."),
("«Huecos» = [5 ejercicios",f"«Ensayo R» = [ensayo práctico en R](../material/econometria-ii/{E}.pdf). «Huecos» = [5 ejercicios"),
("| Banco 1 · simulacro del 25-12, P1 · simulacro 2, P1 | sáb 2 · lun 4 · mié 6 |","| Banco 1 · simulacro 2, P1 · ensayo R, P3 | sáb 2 · lun 4 · mié 6 |"),
("| Banco 2 y 3 · simulacro 2, P2 | mar 5 · mié 6 |","| Simulacro 2, P2 · banco 2 y 3 · ensayo R, P2 | lun 4 · mar 5 · mié 6 |"),
("| Práctica del taller · banco 5 · simulacro 2, P1 | mié 30 · mar 5 · mié 6 |","| Práctica del taller · simulacro 2, P1 · ensayo R, P4 | mié 30 · lun 4 · mié 6 |"),
("| Huecos 4 · banco 6 · simulacro 2, P2 | lun 4 · mar 5 · mié 6 |","| Huecos 4 · simulacro 2, P2 · banco 6 (en R: ensayo, P6) | lun 4 · mar 5 · mié 6 |"),
("| Banco 7 | mar 5 |","| De reserva: banco 7 (baja al ser online) | — |"),
("| Banco 8 · lab 5 · simulacro 2, P3 | dom 3 · mié 6 |","| Banco 8 · lab 5 · simulacro 2, P3 · ensayo R, P7 a P10 | dom 3 · mar 5 · mié 6 |"),
("| Logit o probit | 35 % | Banco 12 · lab 5 · simulacro 2, P4 | dom 3 · mié 6 |","| Logit o probit | 35 % | Banco 12 · lab 5 · simulacro 2, P4 · ensayo R, P11 y P12 | dom 3 · mar 5 · mié 6 |"),
("| Lab 5 · simulacro 2, P5. De reserva: banco 10 y 11 | dom 3 · mié 6 |","| Lab 5 · simulacro 2, P5. De reserva: ensayo R, R1 · banco 10 y 11 | dom 3 · lun 4 |"),
("| Huecos 5 · banco 7 | lun 4 · mar 5 |","| Huecos 5 (en R: ensayo, P5) | lun 4 · mié 6 |"),
("| Raíces e invertibilidad | 30 % | Huecos 1 y 2 | lun 4 |","| Raíces e invertibilidad | 30 % | De reserva: huecos 1 y 2 | — |"),
("| SARIMA multiplicado | 30 % | Huecos 3 | lun 4 |","| SARIMA multiplicado | 30 % | Simulacro 2, P1. De reserva: huecos 3 | lun 4 |"),
("| ROC o matriz de confusión | 30 % | Banco 12 · lab 5 · simulacro 2, P4 | dom 3 · mié 6 |","| ROC o matriz de confusión | 30 % | Banco 12 · lab 5 · ensayo R, P14 | dom 3 · mié 6 |"),
("| Huecos 2. De reserva: banco 4 | lun 4 |","| De reserva: huecos 2 · banco 4 | — |"),
("| Banco 12 · simulacro 2, P4 | dom 3 · mié 6 |","| Banco 12 · simulacro 2, P4 · ensayo R, P13 | dom 3 · mar 5 · mié 6 |"),
("| Hoja única | sáb 2 |","| Hoja única. De reserva: ensayo R, R2 | sáb 2 |"),
("**¿El tiempo calza con el puntaje esperado?** Sí. Sin contar el taller ni el lab 5, el plan da cerca de 69 % a series, 18 % a DiD y panel y 13 % a respuesta binaria. La predicción espera 60, 18 y 16.\n\n**Simulacro 2:** reparte 45 puntos a series, 35 a DiD y panel y 20 a respuesta binaria. Pide menos series que la predicción, a propósito: es el único ensayo de toda la materia con reloj. No leer su nota como pronóstico.","**Dos ensayos, uno por formato:** el simulacro 2, a mano, repartido entre lun 4 y mar 5; y el ensayo en R, de corrido, el mié 6. El ensayo en R da 47 % a series, 23 % a DiD y 30 % a respuesta binaria. Ninguna de sus notas es un pronóstico."),
]))
H='agenda/horas-pep2.md'
out.append(ed(H,[("sale el repaso liviano de 30 min. La mini-prueba de Macro vuelve al vie 8.","sale el repaso liviano de 30 min. La mini-prueba de Macro vuelve al vie 8. Más tarde ese día: el ensayo práctico en R (2 h) toma el mié 6 y el simulacro 2 a mano se reparte entre lun 4 y mar 5; suma 10 min."),
("**8 h 15** (con los 55","**8 h 25** (con los 55"),("**20 h 55**","**21 h 05**")]))
P=M+'INDICE.md'
out.append(ed(P,[("- [2026-12-30-prediccion-huecos-series.md](",f"""- [{E}.pdf]({E}.pdf) (+ `.tex`, 3 pp., 4 archivos de datos) y su [PAUTA en R]({E}-PAUTA.R): **ensayo práctico**, 60 pts, 120 min, por si la PEP 2 es en R. Desempleo chileno (SARIMA), incinerador (DiD) y planes 401(k) (logit, ROC); de reserva, panel y WOE.
- [{F}]({F}): qué formato usa el profesor según la modalidad, con 4 originales en `evaluaciones-pasadas-pfeng/`.
- [2026-12-30-prediccion-huecos-series.md](""")]))
for p,s in out: open(p,'w',encoding='utf-8',newline='').write(s); print('ok',p)
