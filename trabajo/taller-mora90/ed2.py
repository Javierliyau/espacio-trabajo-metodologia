import re
A="C:/Proyecto Metodologia de estudio/datos/agenda/"
def ed(f,reps):
    s=open(A+f,encoding='utf8',newline='').read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:80])
        s=s.replace(a,b)
    open(A+f,'w',encoding='utf8',newline='').write(s); print('ok',f)
ENS='`datos/material/econometria-ii/2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb`'
PAU='`PAUTA-ensayo-2-pep2.ipynb`'
# --- semana 4-01
ed('semanas/2027-01-04.md',[
("⭐ **simulacro 2 a mano, P1 y P2 (series)** con reloj, 35 min, sin apuntes · corregir con la PAUTA (10). `datos/material/econometria-ii/2026-12-29-simulacro-2-pep2-wooldridge.pdf`",
 "⭐ **taller del profesor (Mora 90+), etapas 3 a 7, en Python**, 35 min y sin mirar la solución: estacionariedad, candidatos, tabla, ganador con su regla y pronóstico · comparar con el resuelto (10). `datos/material/econometria-ii/2026-12-31-taller-mora90/` _Si ya lo hiciste el jue 31: comparar tu cuaderno (15) y simulacro 2, P1, a mano (30)_"),
("reserva; panel (P5) → mar 5. _Solo si no hiciste el taller del 31-12: 15:00-15:55, práctica de series en R con `jj`_",
 "reserva; simulacro 2, P1 y P2, a mano → mar 5"),
("⭐ **banco Wooldridge, ejercicios 2, 3 y 6 y, al final, el 1**, con lápiz y sin apuntes · corregir. En cada uno, dos puntajes: resultado y justificación. `datos/material/econometria-ii/2026-12-29-banco-wooldridge-pep2.pdf`",
 "⭐ **ensayo 2 en Python, parte A (series, P1 a P8)**, 60 min con reloj, con apuntes y sin IA. Es el tema con más puntos en la predicción. "+ENS),
("⭐ **simulacro 2, P5 (panel)**, 10 min, y corregir (5). _De reserva: P3 (DiD) y P4 (logit) a mano, y banco 5, 7, 8, 10, 11 y 12_",
 "⭐ corregir la parte A con "+PAU+" y anotar lo que quedó bajo 60 %"),
("⭐ **ensayo en R, parte A (series), 30 min con reloj**, con apuntes y sin IA · corregir con `…-PAUTA.R` lo que alcance. Es el tema con más puntos en la predicción. `datos/material/econometria-ii/2026-12-30-ensayo-pep2-practico-r/ensayo-pep2-practico-r.pdf`",
 "⭐ **simulacro 2 a mano, P1 y P2 (series)**, con reloj y sin apuntes · corregir lo que alcance. Cubre la parte escrita, que sigue siendo posible (35 %). `datos/material/econometria-ii/2026-12-29-simulacro-2-pep2-wooldridge.pdf` _De reserva, y primero si se avisa que es a mano: banco Wooldridge 2, 3, 6 y 1, y simulacro 2, P3 a P5_"),
("⭐ **ensayo práctico en R, partes B (DiD) y C (logit)**, con reloj, con apuntes y sin IA. `datos/material/econometria-ii/2026-12-30-ensayo-pep2-practico-r/ensayo-pep2-practico-r.pdf` _La parte A (series) va el mar 5. Si se avisa que la prueba es a mano: P3 y P4 del simulacro 2_",
 "⭐ **ensayo 2 en Python, partes B (DiD, 25 min) y C (logit, 35 min)**, con reloj, con apuntes y sin IA. "+ENS+" _Si se avisa que la prueba es a mano: P3 y P4 del simulacro 2. Si es solo en R: [ensayo en R](../../material/econometria-ii/2026-12-30-ensayo-pep2-practico-r/ensayo-pep2-practico-r.pdf), partes B y C_"),
("⭐ corregir con la PAUTA (`…-PAUTA.R`) y anotar lo que quedó bajo 60 %","⭐ corregir con "+PAU+" y anotar lo que quedó bajo 60 %"),
("_Si el taller de la mañana no se hizo: 30 min de la parte A del ensayo en R_","_Si el taller de la mañana no se hizo: panel (R1) y WOE (R2), la reserva del ensayo 2_"),
("dejar listo para mañana: internet, R, el enlace, la hoja única, la calculadora y **la hora exacta de la prueba**",
 "dejar listo para mañana: internet, **Python: que un `.ipynb` abra y corra**, R de respaldo, el enlace, la hoja única, la calculadora y **la hora exacta de la prueba**"),
])
ed('semanas/2026-12-28.md',[
("⭐ guardar el enunciado del taller y tu guion. Anotar lo que se diga de la PEP 2: **hora**, R o a mano,",
 "⭐ el enunciado y la base ya están guardados en `datos/material/econometria-ii/2026-12-31-taller-mora90/`; falta **tu cuaderno**, si lo hiciste. Anotar lo que se dijo de la PEP 2: **hora**, Python, R o a mano,"),
("⭐ **en R**, correr por bloques el laboratorio de la ayudantía 5 (diferencias en diferencias, efectos fijos, logit y ROC) y escribir una frase de interpretación por salida. La PEP 2 será online. `datos/material/econometria-ii/2026-10-30-ayudantia-5-lab-did-fatalities-logit-roc.R`",
 "⭐ **en Python**, abrir en VS Code y correr por bloques el cuaderno de equivalencias (el laboratorio 5 pasado de R a Python: diferencias en diferencias, efectos fijos, logit, ROC y WOE) y escribir una frase de interpretación por salida. El taller fue en Python. `datos/material/econometria-ii/2026-12-31-equivalencias-r-python/equivalencias-r-python.ipynb` _Si VS Code no lo corre: instalar la extensión «Jupyter» o abrirlo en Google Colab_"),
("reserva: esos temas van el mié 6 en R","reserva: esos temas van el mié 6 en Python"),
])
ed('plan-enero.md',[
("taller ARIMA/SARIMA el jue 31-12, optativo y sin nota |","taller de series ya hecho el 31-12, **en Python**: practicar en Python, con R de respaldo |"),
("y `2026-12-30-ensayo-pep2-practico-r/` (en R)","`2026-12-31-ensayo-2-pep2-python/` (**en Python, al estilo del taller; el principal**) y `2026-12-30-ensayo-pep2-practico-r/` (en R, de respaldo)"),
])
s=open(A+'calendario.md',encoding='utf8',newline='').read(); L=s.split('\n')
k=[i for i,l in enumerate(L) if l.startswith('| 2026-12-31 | 08:15 | Econometría II |')]; assert len(k)==1
l=L[k[0]]; assert l.count('| confirmado |')==1
l=l.replace('| confirmado |','| hecho |').replace('`material/econometria-ii/2026-12-29-guia-taller-arima-sarima.md` |','`material/econometria-ii/2026-12-29-guia-taller-arima-sarima.md`. **Enunciado recibido el 31-12:** Mora 90+ mensual, 8 etapas, cuaderno de Python por correo hasta las 12:00, voluntario. Guardado y resuelto en `material/econometria-ii/2026-12-31-taller-mora90/` |')
assert 'Enunciado recibido' in l; L[k[0]]=l
k=[i for i,l in enumerate(L) if l.startswith('| 2027-01-08 | — | Econometría II |')]; assert len(k)==1
a='No dice si es en R o a mano,'; assert L[k[0]].count(a)==1
L[k[0]]=L[k[0]].replace(a,'No dice si es en Python, en R o a mano (el taller del 31-12 fue en Python),')
open(A+'calendario.md','w',encoding='utf8',newline='').write('\n'.join(L)); print('ok calendario')
# --- mapa
f=A+'mapa-predicciones-pep2.md'; s=open(f,encoding='utf8',newline='').read()
i=s.index('## 2. Econometría'); j=s.index('## 3. Macro')
sec='''## 2. Econometría: tema, ejercicio y día

> **Cambió el 31-12**, con el taller del profesor a la vista. Formato: práctica con código 65 %, mixta 25 %, solo escrita 10 %. Lenguaje, si hay código: R o Python a elección 55 %, Python obligatorio 40 %, R obligatorio 5 %. Por eso se practica en Python. La columna «Prob.» supone que hay código; si es escrita, vale la tabla del [29-12](../material/econometria-ii/2026-12-30-prediccion-pep2-y-taller.md).

«Taller» = [Mora 90+, enunciado](../material/econometria-ii/2026-12-31-taller-mora90/enunciado-taller-pfeng.pdf). «Ensayo 2» = [ensayo en Python](../material/econometria-ii/2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb). «Equivalencias» = [de R a Python](../material/econometria-ii/2026-12-31-equivalencias-r-python/equivalencias-r-python.ipynb). «Simulacro 2» = [a mano](../material/econometria-ii/2026-12-29-simulacro-2-pep2-wooldridge.pdf). «Banco» = [banco Wooldridge](../material/econometria-ii/2026-12-29-banco-wooldridge-pep2.pdf). «Huecos» = [5 ejercicios cortos de series](../material/econometria-ii/2026-12-30-prediccion-huecos-series.md).

| Tema | Prob. | Dónde se practica | Día |
|---|---|---|---|
| Correlogramas (ACF y PACF) | **90 %** | Taller, etapa 4 · ensayo 2, P4 · simulacro 2, P1 | lun 4 · mar 5 |
| ADF y KPSS | **90 %** | Taller, etapa 3 · ensayo 2, P3 · simulacro 2, P2 | lun 4 · mar 5 |
| Elegir y estimar un ARIMA o SARIMA | **85 %** | Taller, etapa 5 · ensayo 2, P5 | lun 4 · mar 5 |
| Pronóstico con intervalo | **85 %** | Taller, etapa 7 · ensayo 2, P7 | lun 4 · mar 5 |
| Ljung-Box sobre los residuos | **75 %** | Taller, etapa 5 · ensayo 2, P5 · tarjeta EC12 | lun 4 · mar 5 |
| Elegir por RMSE fuera de muestra | **75 %** | Taller, etapa 6 · ensayo 2, P6 · tarjeta EC12 | lun 4 · mar 5 |
| Conclusión para no técnicos | **75 %** | Ensayo 2, P8 | mar 5 |
| Ventana de datos y pandemia | **60 %** | Ensayo 2, P2 · tarjeta EC13 | mar 5 |
| Diferencias en diferencias | **55 %** | Equivalencias · ensayo 2, P9 a P12 | dom 3 · mié 6 |
| Panel con efectos fijos | **55 %** | Equivalencias, 2 y 3. Si queda tiempo: ensayo 2, R1 | dom 3 · jue 7 |
| Logit o probit | **55 %** | Equivalencias, 4 · ensayo 2, P13 a P15 | dom 3 · mié 6 |
| ROC o matriz de confusión | 50 % | Equivalencias, 5 · ensayo 2, P16 | dom 3 · mié 6 |
| WOE, IV o scorecard | 30 % | Equivalencias, 6 · tarjeta EC10. De reserva: ensayo 2, R2 | dom 3 |

**Puntos esperados:** series 50 · DiD y panel 22 · logit y ROC 17 · scoring 6 · otros 5. El ensayo 2 reparte parecido: 47 % series, 23 % DiD y 30 % respuesta binaria. **Su nota no es un pronóstico.**

**Si avisan que es a mano:** primero simulacro 2, P3 a P5; después banco 2, 3, 6 y 1, y huecos 4 y 5.

'''
s=s[:i]+sec+s[j:]
r=[l for l in s.split('\n') if l.startswith('| Econometría II (vie 8-01, online) |')]; assert len(r)==1
s=s.replace(r[0],'| Econometría II (vie 8-01, online) | [Posterior al taller](../material/econometria-ii/2026-12-31-prediccion-pep2-post-taller.md), del 31-12 | [Online del 30-12](../material/econometria-ii/2026-12-30-prediccion-pep2-online.md) y registro del motor del 22-12. La del 29-12 queda solo para una prueba escrita | Media en series, baja en lo demás | **Jue 7-01**, tras el taller de práctica parecido a la PEP. Si el ayudante sube un simulacro, ese manda |')
a=[l for l in s.split('\n') if l.startswith('4. **El taller del jue 31 es la primera')]; assert len(a)==1
s=s.replace(a[0],'4. **El taller del 31-12 ya se comprobó:** ocurrieron 10 de los 11 rasgos previstos (Brier 0,091). Sube la confianza en la parte de series; no dice nada del resto de la materia.')
open(f,'w',encoding='utf8',newline='').write(s); print('ok mapa')
