M="C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/"
def ed(f,reps):
    s=open(M+f,encoding='utf8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70])
        s=s.replace(a,b)
    open(M+f,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if crlf else s); print('ok',f)
N='2026-12-31-prediccion-pep2-post-taller.md'
ed(N,[
("Una serie mensual chilena (mora de 90 días o más), ocho etapas y un cuaderno con código y respuestas escritas.","Una serie mensual (mora de 90 días o más de una cartera de consumo, 2012 a 2026), ocho etapas y un cuaderno con código y respuestas escritas."),
("(a) residuos limpios en Ljung-Box y parámetros significativos al 5 %;","(a) residuos limpios en Ljung-Box y parámetros significativos al 5 %, justificando cualquier excepción;"),
("4. ACF, PACF y al menos tres modelos candidatos.","4. ACF, PACF y candidatos; de ahí, los tres mejores compiten con la misma ventana."),
("6. Pronóstico con intervalo y conclusión para alguien que no sabe econometría.","6. Pronóstico con intervalo del 95 %, comparado con el de otra ventana, y conclusión para el área de riesgo: qué se espera, qué tan incierto es y qué limitaciones tiene."),
("| Serie chilena | 75 % | Sí, por el contexto |","| Serie chilena | 75 % | Sí, por el contexto: el enunciado no nombra el país |"),
("Equivalencias, secciones de panel · ensayo 2, R1","[Equivalencias R y Python](2026-12-31-equivalencias-r-python/equivalencias-r-python.ipynb), secciones 2 y 3 · ensayo 2, R1"),
("| Gráficos ACF y PACF, y leerlos | 80 % | **90 %** | Ensayo 2, P4","| Gráficos ACF y PACF, y leerlos | 80 % | **90 %** | [Ensayo 2](2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb), P4"),
("| Ensayo 2, P5 · taller, etapa 5 |","| Ensayo 2, P5 · [taller resuelto](2026-12-31-taller-mora90/taller-mora90-resuelto.ipynb), etapa 5 |"),
("- **En contra:** el 30-12 escribió «la misma modalidad de la PEP 1».","- **En contra:** el 30-12 escribió «la misma modalidad de la PEP 1», y la PEP 2 de Econometría I tuvo además una parte escrita."),
])
ed('2026-12-30-prediccion-pep2-y-taller.md',[
("## En breve\n","> **31-12: el taller ya se hizo.** Para la PEP 2 en computador, la tabla vigente es la [predicción posterior al taller]("+N+"). Esta queda para el caso de una prueba escrita.\n\n## En breve\n"),
("- Taller 31-12:\n","- Taller 31-12: ocurrieron **10 de 11** rasgos (Brier 0,091; 0,25 si se da 50 % a todo). Falló solo «es la tasa de desocupación» (25 %). Tres aciertos (d = 1, logaritmo y SARIMA) dependen de nuestra propia solución. No se previó que fuera en Python ni que eligiera por RMSE. Detalle en la [predicción posterior al taller]("+N+").\n"),
])
ed('2026-12-30-prediccion-pep2-online.md',[
("## En breve\n","> **31-12: reemplazada** por la [predicción posterior al taller]("+N+"), con más peso a la prueba práctica y a Python. Siguen sirviendo las trampas por base y la regla para elegir D.\n\n## En breve\n"),
])
ed('2026-12-29-guia-taller-arima-sarima.md',[
("> **30-12: el taller se hace, pero optativo","> **31-12: el taller ya se hizo.** [Enunciado](2026-12-31-taller-mora90/enunciado-taller-pfeng.pdf) · [resuelto en Python](2026-12-31-taller-mora90/taller-mora90-resuelto.ipynb) · [ensayo 2, con otros datos](2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb). Esta guía sigue sirviendo para la PEP 2; **la regla para elegir se corrigió** con la del profesor, y al final hay una sección con lo que agregó el taller.\n\n> **30-12: el taller se hace, pero optativo"),
("**No dicho:** lenguaje (él usa Python; el ayudante, R), entrega, hora exacta y si se puede usar código propio.","**Lo que no se sabía y resultó:** en **Python**, un cuaderno `Apellido_RUT.ipynb` con las respuestas en celdas de texto, por correo al ayudante con copia al profesor, hasta las 12:00."),
("| 7 | Tabla: AIC, RMSE y MAPE de prueba; significancia; Ljung-Box |","| 7 | Tabla: RMSE de prueba, AIC, significancia y Ljung-Box |"),
("**Regla para elegir (paso 7), en este orden:** 1) descartar los que dejan autocorrelación en los residuos; 2) entre los que quedan, menor AIC con la misma d y D; 3) si la diferencia es menor que 2 puntos, el más simple con todos los coeficientes significativos; 4) confirmar que su error de prueba no sea claramente peor.",
"**Regla para elegir (paso 7), la del profesor en el taller:** 1) descartar los que dejan autocorrelación en los residuos o tienen parámetros no significativos al 5 %, y justificar cualquier excepción; 2) entre los que quedan, **menor RMSE** en los 12 meses reservados; 3) si los RMSE son similares, menor AIC, solo entre modelos con la misma transformación, d y D. Él no dice cuánto es «similares»: escriba su umbral antes de mirar la tabla (por ejemplo, a menos de 10 % del mejor). **Si la prueba da otra regla, manda esa.**"),
("- **Si AIC y MAPE eligen distinto,** es lo normal: coinciden en 1 de cada 8 casos. Decida por AIC (misma d y D) y dígalo.","- **Si AIC y RMSE eligen distinto,** es lo normal: coinciden en cerca de 1 de cada 6 casos. Decida por RMSE, como pide el taller, y dígalo. En la simulación eso resultó mejor en las mensuales y algo peor en las trimestrales, sin ser concluyente."),
("7. **Elegir solo por MAPE.** Con 4 o 12 datos de prueba, el orden de los modelos cambia por azar.","7. **Elegir por RMSE sin filtrar antes.** El de menor error puede tener residuos sucios o parámetros que no son significativos. Y con 4 o 12 datos de prueba el orden cambia por azar: dígalo como limitación."),
("## Trampas\n","""## Lo que agregó el taller real

- **Ventana y pandemia.** Decir qué pasó en 2020-2022, elegir serie completa o ventana corta, y usar **la misma** en todos los modelos. Al final, comparar el pronóstico con el de otra ventana.
- **Tres finalistas.** Se estiman varios y compiten los tres mejores, en una tabla.
- **Unidades.** Revisar si el dato viene en proporción (0,026) o en porcentaje (2,6 %) antes de informar el RMSE.
- **Ingenuo estacional.** No lo pide, pero conviene: repetir el último año es la vara mínima.
- **Convergencia.** Si aparece `ConvergenceWarning`, `ARIMA(...).fit(method_kwargs={"maxiter": 500})`.
- **Conclusión para el área de riesgo.** Qué se espera, qué tan incierto es y qué limitaciones tiene, sin jerga.
- **Antes de guardar:** *Reiniciar y ejecutar todo*.

## Trampas
"""),
("**Paso 8.** Reestimado","> **31-12, con la regla del taller cambia el ganador:** (0,1,1)(1,1,0)₄ tiene RMSE 0,462 y **(1,1,0)(0,1,1)₄**, 0,316. Los dos pasan Ljung-Box y sus parámetros son significativos, así que gana el segundo. Lo de arriba responde a elegir por AIC.\n\n**Paso 8.** Reestimado"),
])
ed('2026-12-30-formatos-evaluaciones-pfeng.md',[
("| Econometría I, control 1 |","| Econometría II, taller de series (31-12) | Distancia, individual, voluntario y sin nota, **cuaderno de Python** (`.ipynb`) por correo | Mora 90+ mensual, 8 etapas, código y respuestas escritas ([enunciado](2026-12-31-taller-mora90/enunciado-taller-pfeng.pdf)) |\n| Econometría I, control 1 |"),
("**Patrón:** las 5 que no fueron pruebas de sala usaron código con datos reales; las 2 de sala fueron a mano. **Cuidado al contarlas:** 3 de esas 5 son de un ramo de programación, donde el código es obligado. La evidencia de econometría son 2, ambas en grupo y con días u horas de plazo, no una prueba individual de una mañana.",
"**Patrón:** las 6 que no fueron pruebas de sala usaron código; las 2 de sala fueron a mano. **Cuidado al contarlas:** 3 de esas 6 son de un ramo de programación, donde el código es obligado. La evidencia de econometría son 3: dos en grupo, con horas o días de plazo, y el taller del 31-12, que es individual pero sin nota. Ninguna es una prueba individual con nota de una mañana."),
])
ed('2026-12-30-correos-pfeng-pep2-online-y-taller-sin-nota.md',[
("- **Taller del jue 31-12:** se hace igual, **optativo y sin nota**, con retroalimentación después.","- **Taller del jue 31-12:** se hace igual, **optativo y sin nota**, con retroalimentación después. **Lo que pidió al final:** pese a decir «sin enviar», aceptaba entregas voluntarias por correo hasta las 12:00, en un cuaderno de Python ([enunciado](2026-12-31-taller-mora90/enunciado-taller-pfeng.pdf))."),
])
s=open(M+'INDICE.md',encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in s else '\n'
L=s.replace('\r\n','\n').split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('- [2026-12-30-correos-pfeng'))
new=["- ["+N+"]("+N+"): **predicción vigente de la PEP 2**, hecha con el taller del profesor a la vista: formato, lenguaje, temas con dónde practicarlos, 9 preguntas probables y puntaje de la predicción del taller (10 de 11).",
"- [2026-12-31-taller-mora90/](2026-12-31-taller-mora90/): taller de series del profesor (31-12). [Enunciado](2026-12-31-taller-mora90/enunciado-taller-pfeng.pdf), `Mora90.xlsx` y [solución propia en Python](2026-12-31-taller-mora90/taller-mora90-resuelto.ipynb), no oficial.",
"- [2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb](2026-12-31-ensayo-2-pep2-python/ensayo-2-pep2.ipynb) y su [PAUTA](2026-12-31-ensayo-2-pep2-python/PAUTA-ensayo-2-pep2.ipynb): **ensayo 2, en Python**, 60 pts, 120 min, al estilo del taller: desocupación de Chile, incinerador y logit; panel y WOE de reserva. No abrir la PAUTA antes de resolver.",
"- [2026-12-31-equivalencias-r-python/equivalencias-r-python.ipynb](2026-12-31-equivalencias-r-python/equivalencias-r-python.ipynb): de R a Python lo que no es series: DiD, efectos fijos, logit, ROC y WOE, con los datos del laboratorio 5 y resultados comprobados contra R."]
L[i:i]=new
s='\n'.join(L)
for a,b in [("**predicción de la PEP 2 en formato online**","_reemplazada el 31-12._ Predicción de la PEP 2 en formato online"),("): **predicción vigente** de la PEP 2 y del taller","): predicción del 29-12, para una prueba **escrita**, y del taller")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(M+'INDICE.md','w',encoding='utf8',newline='').write(s.replace('\n',nl)); print('ok indice')
