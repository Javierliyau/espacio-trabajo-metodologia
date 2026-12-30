import sys
D=sys.argv[1]; M='material/econometria-ii/'
def ed(f,pares):
    p=D+'/'+f; b=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in b; s=b.replace('\r\n','\n')
    for a,n in pares:
        assert s.count(a)==1,(f,s.count(a),a[:80])
    for a,n in pares: s=s.replace(a,n)
    if crlf: s=s.replace('\n','\r\n')
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',f)
s4=open(D+'/agenda/semanas/2027-01-04.md',encoding='utf-8').read(); c3=[l for l in s4.split('\n') if '**13:45-14:15** · **Macroeconomía II** (30)' in l][0]; mac=[l for l in s4.split('\n') if '**09:45-10:05** · **Macroeconomía II** (20)' in l][0]
ed('agenda/semanas/2027-01-04.md',[
('por si faltan expositores. Total: **1 h 50**.','por si faltan expositores. Total: **2 h 25**.'),
(c3,c3+'\n- [ ] **14:20-14:55** · **Econometría II** (35): **5 ejercicios cortos de series** que el banco no cubre, con lápiz y calculadora. ⭐ Partir por el **4** (pronóstico) y el **5** (Ljung-Box), 15 min; después 1, 2 y 3. `datos/material/econometria-ii/2026-12-30-prediccion-huecos-series.md`'),
(mac,mac+'. Cerrar con **Romer contra Schumpeter en 5 líneas** (39 % en la predicción)')])
ed('agenda/horas-pep2.md',[('**7 h 20** (con 55 min para el taller del 31-12)','**7 h 55** (con 55 min para el taller del 31-12)'),('| **Total** | | **19 h 05** | **20 h** | | |','| **Total** | | **19 h 05** | **20 h 35** | | |'),('Se le suman 4 h 10 con ejercicios de Wooldridge y un simulacro completo.','Se le suman 4 h 45 con ejercicios de Wooldridge, 5 ejercicios cortos de series (30-12) y un simulacro completo.')])
ed('agenda/plan-enero.md',[('## 3. Reglas\n','**Qué predicción vale en cada ramo y dónde se practica cada tema:** [`mapa-predicciones-pep2.md`](mapa-predicciones-pep2.md).\n\n## 3. Reglas\n')])
g=M+'2026-12-29-guia-taller-arima-sarima.md'
ed(g,[('## Trampas\n','''## Qué esperar y qué probar primero

Sale de la [predicción del taller](2026-12-30-prediccion-pep2-y-taller.md): el recorrido del profesor corrido sobre 76 series, 224 casos. Es una guía práctica, no una regla del profesor: **en la respuesta, justifique con el correlograma.**

- **Lo más probable:** serie mensual (75 %), chilena (75 %), con d = 1 (75 %) y un SARIMA como mejor modelo (60 %).
- **¿D = 1?** Mire la ACF de Δy en el rezago s.

| ACF de Δy en s | Qué hacer | Qué pasó en la simulación |
|---|---|---|
| Más de 0,5 | D = 1 | Ningún ARIMA sin estación dejó residuos limpios (0 de 146) |
| Entre 0,2 y 0,5 | Probar los dos | Residuos limpios en 9 de 42 |
| Menos de 0,2 | Basta un ARIMA | Residuos limpios en 34 de 36 |

- **Primeros candidatos si D = 1.** Mensual: (0,1,1)(0,1,1)₁₂ y (2,1,1)(0,1,1)₁₂. Trimestral: (2,1,0)(0,1,1)₄ y (1,1,0)(0,1,1)₄.
- **Si dice «desestacionalizada»,** no fuerce D = 1.
- **Si AIC y MAPE eligen distinto,** es lo normal: coinciden en 1 de cada 8 casos. Decida por AIC (misma d y D) y dígalo.
- **Si ningún modelo pasa Ljung-Box** (29 % de las mensuales), elija el mejor y escriba esa limitación. No agregue parámetros sin fin.
- **Compare con repetir el último año.** En las mensuales empata con el SARIMA; si su modelo no le gana, dígalo.

## Trampas
''')])
i=M+'INDICE.md'; s=open(D+'/'+i,encoding='utf-8').read(); u=[x for x in s.split('\n') if x.startswith('- [2026-12-29-simulacro-2-pep2-wooldridge.pdf]')][0]
ed(i,[(u,u+'''
- [2026-12-30-prediccion-pep2-y-taller.md](2026-12-30-prediccion-pep2-y-taller.md): **predicción vigente** de la PEP 2 y del taller, con probabilidades por tema y una simulación sobre 76 series. Se cruza con el plan en [mapa-predicciones-pep2.md](../../agenda/mapa-predicciones-pep2.md).
- [2026-12-30-prediccion-huecos-series.md](2026-12-30-prediccion-huecos-series.md): 5 ejercicios cortos de series, con pauta, de lo que el banco no pide (35 min).''')])
