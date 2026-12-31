import sys
from lib import *
D="C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-31-ensayo-2-pep2-python/"
Q={}
Q['ini']='''# Ensayo 2 de la PEP 2 · Econometría II · en Python
**60 puntos · 120 minutos** · mismo estilo que el taller de Mora 90+ del profesor Pfeng, con otros datos

- Trabaja en este cuaderno: código en celdas de código y **respuestas en celdas de texto**, bajo cada pregunta.
- En cada paso escribe qué viste, qué decidiste y por qué. Un número sin interpretar vale la mitad.
- Puedes usar tus apuntes y la documentación. **Sin IA y sin abrir la pauta**: así se rinde la PEP.
- Es un ensayo de práctica hecho con IA; no es material del profesor.

| Parte | Tema | Puntos | Minutos |
|---|---|---|---|
| A | Serie de tiempo mensual, 8 etapas | 28 | 60 |
| B | Diferencia en diferencias | 14 | 25 |
| C | Probabilidad lineal, logit y clasificación | 18 | 35 |'''
Q['A']='''---
# Parte A. La tasa de desocupación en Chile (28 puntos, 60 min)
`empleo.csv`: desocupados y fuerza de trabajo, en **miles de personas**, mensual, marzo de 2010 a julio de 2026 (INE, vía Banco Central). Cada dato es el promedio de un trimestre móvil. El Ministerio del Trabajo pide un pronóstico de la **tasa de desocupación** a 12 meses.'''
P=[('A1','''## P1. Exploración (3 pts)
Construya la tasa en porcentaje, grafíquela y describa tendencia, estacionalidad, atípicos y quiebres.'''),
('A2','''## P2. La pandemia y la ventana (3 pts)
Explique qué pasó con la desocupación en 2020-2022 y por qué. Decida si usa la serie completa o acota la ventana, y justifique. Use la misma ventana en todos los modelos.'''),
('A3','''## P3. Estacionariedad (4 pts)
Con gráficos y pruebas ADF y KPSS (escriba las hipótesis), decida la transformación, *d* y *D*.'''),
('A4','''## P4. Identificación (3 pts)
Reserve los últimos 12 meses. Con la ACF y la PACF, proponga al menos tres modelos.'''),
('A5','''## P5. Estimación (5 pts)
Estime sus modelos sin los 12 meses reservados. Entregue una tabla con significancia, Ljung-Box y AIC.'''),
('A6','''## P6. Competencia (4 pts)
Elija el modelo con esta regla: (a) residuos sin autocorrelación y parámetros significativos al 5 %; (b) menor RMSE en los 12 meses reservados; (c) si los RMSE son similares, menor AIC. Compare el ganador con un pronóstico ingenuo.'''),
('A7','''## P7. Pronóstico (3 pts)
Reestime con toda la muestra y pronostique 12 meses con intervalo del 95 %. Compare con el pronóstico de una ventana alternativa.'''),
('A8','''## P8. Conclusión (3 pts)
En 5 a 8 líneas, para alguien que no sabe econometría: qué se espera, qué tan incierto es y dos limitaciones.'''),
('B','''---
# Parte B. Un incinerador y el precio de las casas (14 puntos, 25 min)
`viviendas.csv`: 321 casas vendidas en North Andover en 1978 y 1981 (Wooldridge, ejemplo 13.3). Después de 1978 corrió el rumor de que se construiría un incinerador; en 1981 empezó la obra.

`y81`: 1 si se vendió en 1981 · `nearinc`: 1 si está cerca · `lrprice`: log del precio real · `age`, `agesq`: antigüedad y su cuadrado · `lintst`: log de la distancia a la autopista · `lland`, `larea`: log del terreno y de la superficie · `rooms`, `baths`: piezas y baños.'''),
('B9','''## P9. La diferencia en diferencias a mano (3 pts)
Construya la tabla de 2×2 con el promedio de `lrprice` y calcule la diferencia en diferencias.'''),
('B10','''## P10. Regresión sin controles (4 pts)
Estime la regresión que entrega ese número, con errores robustos. Interprete el coeficiente en porcentaje, plantee las hipótesis y concluya al 5 %.'''),
('B11','''## P11. Regresión con controles (4 pts)
Agregue antigüedad (y su cuadrado), autopista, terreno, superficie, piezas y baños. ¿Qué cambió en el coeficiente y en su error estándar? Explique por qué, mirando la antigüedad promedio de cada grupo.'''),
('B12','''## P12. Supuesto (3 pts)
¿Qué supuesto permite leer ese coeficiente como el efecto del incinerador? Dé una razón concreta por la que podría fallar aquí. ¿Se puede comprobar con estos datos?'''),
('C','''---
# Parte C. ¿Quién tiene plan de ahorro para la jubilación? (18 puntos, 35 min)
`ahorro.csv`: 9.275 personas (Wooldridge, ejercicio C7.9, base 401KSUBS). La variable dependiente es `e401k`: 1 si su empleador le ofrece un plan.

`inc`: ingreso anual en miles de dólares · `age`: edad · `male`: 1 si es hombre.'''),
('C13','''## P13. Modelo de probabilidad lineal (4 pts)
a) (2) Estime `e401k` en función de `inc`, su cuadrado, `age`, su cuadrado y `male`, con errores robustos. ¿Por qué deben ser robustos?
b) (2) ¿Hay probabilidades estimadas fuera de [0, 1]? ¿Importa el sexo, dados el ingreso y la edad?'''),
('C14','''## P14. Logit (5 pts)
a) (3) Estime el mismo modelo con un logit. Calcule e interprete el efecto marginal promedio de mil dólares más de ingreso, tomando en cuenta el término al cuadrado.
b) (2) ¿Desde qué ingreso baja la probabilidad? ¿Qué tan relevante es ese tramo en la muestra?'''),
('C15','''## P15. Ajuste y prueba conjunta (4 pts)
Pruebe con la razón de verosimilitudes que la edad no importa (los dos términos a la vez). Reporte también el pseudo R² de McFadden y diga qué significa.'''),
('C16','''## P16. Clasificación (5 pts)
a) (2) Con su RUT como semilla, separe 70 % para estimar y 30 % para evaluar. Con corte 0,5, muestre la matriz de confusión fuera de muestra y calcule exactitud, sensibilidad y especificidad.
b) (2) Repita con corte 0,39, la proporción de personas con plan. ¿Qué se gana y qué se pierde?
c) (1) Reporte el área bajo la curva ROC. ¿Depende del corte?'''),
('R','''---
# Reserva (sin puntos: solo si sobra tiempo, o para otro día)
**R1. Panel con efectos fijos.** `capacitacion.csv`: empresas de Michigan, 1987 a 1989 (Wooldridge, ejercicio C14.3). Estime con efectos fijos por empresa (`fcode`) las horas de capacitación por trabajador (`hrsemp`) en función de `d88`, `d89`, `grant` (recibió subsidio ese año), `grant_1` (lo recibió el año anterior) y el log de `employ`. Interprete `grant` y `grant_1`. ¿Qué corrige el efecto fijo?

**R2. WOE e IV.** En `ahorro.csv`, corte `inc` en cuatro tramos por cuartiles. Calcule el WOE de cada tramo y el IV, con `e401k = 1` como «bueno». ¿Qué tan predictivo es el ingreso?''')]
S={}
S['A1']=[('c','''d = pd.read_csv("empleo.csv", index_col="mes", parse_dates=True).asfreq("MS")
y = 100 * d["desocupados"] / d["fuerza_trabajo"]
print(len(y), "datos | faltantes:", y.isna().sum(), "| media 2010-19:", round(y[:"2019"].mean(), 2), "| último:", round(y.iloc[-1], 2))
print("Mínimo:", y.idxmin().date(), round(y.min(), 2), "| Máximo:", y.idxmax().date(), round(y.max(), 2))
y.plot(title="Tasa de desocupación (%)"); plt.axvspan("2020-03", "2021-12", color="orange", alpha=.2); plt.show()'''),
('m','''**Pauta**
- (1) Tasa = 100 × desocupados / **fuerza de trabajo** (no la población).
- (1) Tendencia: baja hasta 5,8 % en 2013, sube lento hasta cerca de 7 % en 2019 y desde 2023 se mantiene alta (9,5 % en julio de 2026). Estacionalidad moderada: suele subir a comienzos de año y bajar hacia fin de año.
- (1) Quiebre: salta de 7,8 % en febrero a **13,1 % en julio de 2020**. No es un error de medición.''')]
S['A2']=[('m','''**Pauta**
- (1) Contexto: cierres y cuarentenas destruyeron empleo. La tasa se quedó corta, porque mucha gente dejó de buscar trabajo y salió de la fuerza laboral.
- (2) Decisión con argumento. Aquí: **serie completa**, porque da 185 datos para estimar en vez de 43 y varios ciclos anuales. Costo: el salto de 2020 infla la varianza. Acotar desde 2022 vale lo mismo si se argumenta (otro nivel, otra dinámica) y se reconoce que quedan pocos datos.
- *Contraste con el taller:* el mismo shock subió la desocupación y **bajó** la mora. No copies la explicación de un caso al otro.''')]
S['A3']=[('c',FUN),('c','''train, test = y[:-12], y[-12:]
ly = np.log(train)
raiz_unitaria(ly, "log(y)"); raiz_unitaria(ly.diff(), "Δ log(y)")
correlogramas(ly.diff(), "Δ log(y)")'''),
('m','''**Pauta**
- (1) ADF: H0 = raíz unitaria. KPSS: H0 = estacionaria.
- (1) En nivel, ADF no rechaza (0,27) y KPSS rechaza (0,01): no estacionaria. En Δ, ADF rechaza (0,002) y KPSS no (0,10): ***d* = 1**.
- (1) En el rezago 12 la ACF de Δ vale 0,23: sale de la banda (±0,14), pero es baja. Alcanza con un término estacional y ***D* = 0**. En Mora 90+ era 0,51 y no decaía, por eso ahí *D* = 1.
- (1) Logaritmo: cambios porcentuales y pronóstico siempre positivo. Trabajar en nivel también se acepta si se justifica.''')]
S['A4']=[('m','''**Pauta** (usa los correlogramas de P3)
- (1) Reservar agosto de 2025 a julio de 2026 **antes** de identificar.
- (1) ACF de Δ: 0,40 y 0,30 en los rezagos 1 y 2, y después se corta cerca de 0. PACF: 0,41, 0,16 y −0,33 en los rezagos 1 a 3. Sugiere **MA(2) o MA(3)**. Tiene sentido: el dato es un trimestre móvil, así que meses vecinos comparten encuestas.
- (1) Tres o más candidatos con *d* = 1, *D* = 0 y término estacional: (0,1,1), (0,1,2), (0,1,3), (1,1,0) y (1,1,2), con (1,0,0)₁₂ o (1,0,1)₁₂.''')]
S['A5']=[('c',COMP),('c','''modelos = [((0,1,1),(1,0,0)), ((1,1,0),(1,0,0)), ((0,1,2),(1,0,0)), ((0,1,3),(1,0,0)), ((0,1,3),(1,0,1)), ((1,1,2),(1,0,1))]
tabla = competir(y, modelos)
tabla'''),
('m','''**Pauta**
- (2) Al menos tres modelos estimados sin los 12 meses de prueba, con la misma ventana.
- (2) Tabla con significancia, Ljung-Box y AIC.
- (1) Lectura: (0,1,1)(1,0,0)₁₂ y (1,1,0)(1,0,0)₁₂ **quedan fuera**, porque su Ljung-Box da 0,000: dejan autocorrelación sin modelar.
- *Trampa de Python:* si sale `ConvergenceWarning`, el modelo no terminó de ajustarse. Se arregla con `fit(method_kwargs={"maxiter": 500})`. Sin eso, (1,1,2)(1,0,1)₁₂ muestra otro AIC y otro RMSE.''')]
S['A6']=[('c','''rmse = lambda p: round(((test.values - p) ** 2).mean() ** 0.5, 3)
print("Ingenuo (último valor):", rmse(train.iloc[-1]), "| Ingenuo estacional:", rmse(train[-12:].values))'''),
('m','''**Pauta**
- (1) **Primero el filtro (a).** El menor RMSE de toda la tabla es el de (0,1,1)(1,0,0)₁₂ (0,459), pero no pasa Ljung-Box. No puede ganar.
- (1) Entre los que pasan, el menor RMSE es el de **(0,1,3)(1,0,0)₁₂: 0,569**.
- (1) ¿Son similares? (0,1,3)(1,0,1)₁₂ tiene 0,614, un 8 % más, y mejor AIC (−786,6 contra −765,2). El taller no fija un umbral: di el tuyo. Con 5 % gana el primero; con 10 % se pasa al AIC y gana el segundo. **Ambas respuestas valen si el umbral queda escrito.** El AIC se puede comparar porque los dos usan log, *d* = 1 y *D* = 0.
- (1) El ingenuo estacional da **0,371** y le gana a todos. Hay que decirlo: el modelo sirve para describir la dinámica y dar un intervalo, no por su precisión en estos 12 meses.''')]
S['A7']=[('c',FC),('c','''m, f = pronosticar(y, (0,1,3), (1,0,0))
m2, alt = pronosticar(y["2022":], (0,1,1), (1,0,0))
print("Ventana 2022+, competencia:"); print(competir(y["2022":], [((0,1,1),(1,0,0)), ((1,1,0),(1,0,0)), ((0,1,2),(1,0,0))], [12]).to_string())
print("p al reestimar · completa:", m.pvalues.drop("sigma2").round(3).tolist(), "· 2022+:", m2.pvalues.drop("sigma2").round(3).tolist())
ax = y["2018":].plot(label="observada"); f["pronóstico"].plot(ax=ax, label="serie completa")
alt["pronóstico"].plot(ax=ax, label="ventana 2022+", style="--")
ax.fill_between(f.index, f["IC inf"], f["IC sup"], alpha=.2, label="IC 95 %"); ax.legend(); plt.show()
print(f.join(alt, rsuffix=" (2022+)").round(2).to_string())'''),
('m','''**Pauta**
- (1) Reestimar con los 197 datos y volver a la unidad original con `exp`.
- (1) Con (0,1,3)(1,0,0)₁₂: **9,4 % en diciembre de 2026 y 9,8 % en julio de 2027**, IC 95 % de 7,0 % a 13,7 % al final. El intervalo se abre con el horizonte porque *d* = 1.
- (1) Ventana 2022+, donde gana (0,1,1)(1,0,0)₁₂: 9,2 % y 10,0 %, IC de 8,5 % a 11,7 %. El mensaje es parecido y el intervalo más angosto, porque no incluye el salto de 2020. Dos cuidados: se estima con pocos datos y, al reestimar, el MA(1) deja de ser significativo (p = 0,25).
- Si elegiste (0,1,3)(1,0,1)₁₂, debería darte 8,8 % en diciembre y 9,6 % en julio.''')]
S['A8']=[('m','''**Pauta** (ejemplo de respuesta completa)

La desocupación fue de 9,5 % en julio de 2026. Se espera que siga en torno a ese nivel durante los próximos 12 meses y llegue a cerca de 9,8 % en julio de 2027. No hay señales de que vuelva pronto al 7 % de antes de la pandemia. La incertidumbre es alta: el valor podría estar entre 7,0 % y 13,7 %. Limitaciones: el modelo solo usa la historia de la tasa, sin crecimiento ni salarios; y en los 12 meses de prueba, repetir el valor del año anterior acertó más.

- (1) Qué se espera, con cifra y fecha. (1) Qué tan incierto es, con el intervalo. (1) Dos limitaciones concretas de **este** ejercicio, no genéricas.''')]
S['B9']=[('c','''import statsmodels.formula.api as smf
v = pd.read_csv("viviendas.csv")
t = v.pivot_table(index="nearinc", columns="y81", values="lrprice"); print(t.round(3).to_string())
print("DiD =", round((t.loc[1, 1] - t.loc[1, 0]) - (t.loc[0, 1] - t.loc[0, 0]), 4))'''),
('m','''**Pauta**
- (2) Lejos: 11,285 → 11,479 (+0,193). Cerca: 10,946 → 11,076 (+0,130).
- (1) DiD = 0,130 − 0,193 = **−0,063**.''')]
S['B10']=[('c','''r1 = smf.ols("lrprice ~ y81*nearinc", v).fit(cov_type="HC1", use_t=True)
print(r1.summary().tables[1])
print("efecto en %:", round(100 * (np.exp(r1.params["y81:nearinc"]) - 1), 1))'''),
('m','''**Pauta**
- (1) `lrprice ~ y81 + nearinc + y81·nearinc`; el coeficiente de la interacción es la DiD, −0,063.
- (1) Las casas cercanas se valorizaron cerca de **6,1 % menos** que las lejanas.
- (1) H0: δ = 0 contra H1: δ ≠ 0.
- (1) t = −0,66 y p = 0,51: no se rechaza al 5 %. No prueba que el efecto sea cero: el error estándar es grande.''')]
S['B11']=[('c','''r2 = smf.ols("lrprice ~ y81*nearinc + age + agesq + lintst + lland + larea + rooms + baths", v).fit(cov_type="HC1", use_t=True)
k = "y81:nearinc"
print(pd.DataFrame({"coef": [r.params[k] for r in (r1, r2)], "EE": [r.bse[k] for r in (r1, r2)], "p": [r.pvalues[k] for r in (r1, r2)],
                    "R2": [r.rsquared for r in (r1, r2)]}, index=["sin controles", "con controles"]).round(3).to_string())
print(v.pivot_table(index="nearinc", columns="y81", values="age").round(1).to_string())'''),
('m','''**Pauta**
- (1) El coeficiente pasa a **−0,132** (−12,3 %) y ahora es significativo (p = 0,029).
- (1) El error estándar baja (a 0,060) porque los controles explican el precio: el R² sube de 0,25 a 0,73.
- (2) Cambia el coeficiente porque cambió la **composición**: la antigüedad promedio de las casas cercanas vendidas cayó de 40 a 28 años entre 1978 y 1981 (en las lejanas, de 13 a 9). Se vendieron casas más nuevas, que valen más, y eso tapaba parte de la caída.''')]
S['B12']=[('m','''**Pauta**
- (1) **Tendencias paralelas:** sin el incinerador, el precio de las casas cercanas y lejanas habría cambiado igual.
- (1) Puede fallar si el barrio cercano ya venía perdiendo valor, o si el rumor ya había bajado los precios de 1978 (anticipación).
- (1) No se puede comprobar: hay un solo año antes. Con varios años previos se podría mirar si las tendencias eran parecidas, y aun así no sería una demostración.''')]
S['C13']=[('c','''h = pd.read_csv("ahorro.csv")
F = "e401k ~ inc + I(inc**2) + age + I(age**2) + male"
mpl = smf.ols(F, h).fit(cov_type="HC1", use_t=True)
print(pd.DataFrame({"coef": mpl.params, "p": mpl.pvalues}).round(6).to_string())
print("ajustados:", round(mpl.fittedvalues.min(), 3), "a", round(mpl.fittedvalues.max(), 3))'''),
('m','''**Pauta**
- a) (1) Coeficientes: `inc` 0,0124; `inc²` −0,0000616; `age` 0,0265; `age²` −0,000305; `male` −0,0035. (1) Robustos porque con *y* binaria la varianza es p(1 − p): **depende de x**, hay heterocedasticidad por construcción.
- b) (1) No: van de 0,03 a 0,70. (1) `male` no es significativo (p = 0,77): dados el ingreso y la edad, no hay diferencia por sexo.''')]
S['C14']=[('c','''lg = smf.logit(F, h).fit(disp=0); b = lg.params; p = lg.predict(h)
print(b.round(6).to_string())
ame = (p * (1 - p) * (b["inc"] + 2 * b["I(inc ** 2)"] * h["inc"])).mean()
maximo = -b["inc"] / (2 * b["I(inc ** 2)"])
print("efecto marginal promedio:", round(ame, 4), "| máximo en:", round(maximo, 1), "| sobre ese ingreso:", f"{(h['inc'] > maximo).mean():.1%}")'''),
('m','''**Pauta**
- a) (1) Logit: `inc` 0,0563 e `inc²` −0,000286. (1) Efecto marginal = p(1 − p)(β₁ + 2β₂·inc), promediado en la muestra. (1) **0,0071**: mil dólares más de ingreso suben la probabilidad en 0,7 puntos porcentuales, en promedio.
- b) (1) −β₁ / 2β₂ = **98,6 mil dólares**. (1) Cerca del 3 % de la muestra gana más que eso: el tramo de bajada casi no tiene datos.
- *Trampa de Python:* `lg.get_margeff()` trata `inc` e `inc²` como variables separadas y da otro número. Hay que calcularlo a mano.''')]
S['C15']=[('c','''from scipy.stats import chi2
lg0 = smf.logit("e401k ~ inc + I(inc**2) + male", h).fit(disp=0)
LR = 2 * (lg.llf - lg0.llf)
print("LR =", round(LR, 1), "| crítico:", round(chi2.ppf(.95, 2), 2), "| p =", f"{chi2.sf(LR, 2):.1e}", "| McFadden:", round(lg.prsquared, 3))'''),
('m','''**Pauta**
- (1) H0: β_age = β_age² = 0; dos restricciones.
- (2) LR = 2(ln L no restringido − ln L restringido) = **46,6** > 5,99: se rechaza, la edad importa.
- (1) McFadden = 0,072: el logit mejora 7,2 % la log-verosimilitud frente a un modelo solo con constante. **No** es el porcentaje de varianza explicada.''')]
S['C16']=[('c','''from sklearn.metrics import confusion_matrix, roc_auc_score
tr = h.sample(frac=.7, random_state=12345678); te = h.drop(tr.index)      # cambia la semilla por tu RUT sin dígito verificador
pt = smf.logit(F, tr).fit(disp=0).predict(te)
for corte in (0.5, 0.39):
    tn, fp, fn, tp = confusion_matrix(te["e401k"], pt > corte).ravel()
    print(f"corte {corte}: VN {tn} FP {fp} FN {fn} VP {tp} | exactitud {(tp+tn)/len(te):.2f} | sensibilidad {tp/(tp+fn):.2f} | especificidad {tn/(tn+fp):.2f}")
print("AUC:", round(roc_auc_score(te["e401k"], pt), 3))'''),
('m','''**Pauta** (tu semilla da números parecidos, no iguales; entre paréntesis, el rango en 60 semillas)
- a) (2) Exactitud 0,65 (0,63-0,67), sensibilidad 0,41 (0,36-0,43) y especificidad 0,80 (0,79-0,84).
- b) (1) Con 0,39: 0,64, 0,63 y 0,65. (1) Se detecta a más personas con plan, a cambio de más falsos positivos. El corte se elige según cuál error cuesta más.
- c) (1) AUC 0,68 (0,67-0,70). No depende del corte: resume todos los cortes a la vez.''')]
S['R']=[('c','''j = pd.read_csv("capacitacion.csv").dropna()
fe = smf.ols("hrsemp ~ d88 + d89 + grant + grant_1 + np.log(employ) + C(fcode)", j).fit()
print(pd.DataFrame({"coef": fe.params, "p": fe.pvalues}).loc[["d88", "d89", "grant", "grant_1", "np.log(employ)"]].round(3).to_string())
print(len(j), "observaciones,", j["fcode"].nunique(), "empresas")
g = h.groupby(pd.qcut(h["inc"], 4))["e401k"].agg(["sum", "count"])
buenos = g["sum"] / g["sum"].sum(); malos = (g["count"] - g["sum"]) / (g["count"] - g["sum"]).sum()
woe = np.log(buenos / malos); print(woe.round(2).to_string()); print("IV =", round(((buenos - malos) * woe).sum(), 2))'''),
('m','''**Pauta**
- **R1.** El subsidio suma unas **34 horas** por trabajador ese año (p < 0,001). El del año anterior no deja efecto (0,5; p = 0,90). El efecto fijo elimina todo lo que es propio de cada empresa y no cambia en el tiempo (gestión, rubro), que podría estar relacionado con pedir el subsidio.
- **R2.** WOE −0,97; −0,29; 0,30; 0,76: sube con el ingreso, sin saltos raros. IV = **0,39**: predictor fuerte según la regla usual (0,3 a 0,5).''')]
if __name__=='__main__':
    al=[('m',Q['ini']),('c',IMP),('m',Q['A'])]
    pa=[('m','# PAUTA · Ensayo 2 de la PEP 2 · en Python\n**No abrir antes de rendir el ensayo.** 60 puntos. Pauta hecha con IA y ejecutada de principio a fin; no es del profesor.\n\nPuntaje entre paréntesis. En la Parte A se aceptan otras decisiones si están justificadas y son coherentes entre sí.'),('c',IMP),('m',Q['A'])]
    T=dict(l.rstrip('\n').split('\t',1) for l in open('textos.txt',encoding='utf8')) if len(sys.argv)>1 else {}
    for k,e in P:
        pa.append(('m',e)); al.append(('m',e))
        for t,s in S.get(k,[]): pa.append((t,T.get(s,s).replace('\\n','\n') if s.startswith('@@') else s))
        if k not in('B','C'): al+=[('c',''),('m','**Respuesta:** ')]
    cuaderno(al,D+'ensayo-2-pep2.ipynb',False)
    cuaderno(pa,D+'PAUTA-ensayo-2-pep2.ipynb')
