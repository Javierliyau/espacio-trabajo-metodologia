from lib import *
D="C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-31-taller-mora90/"
c=[('m','''# Taller de series de tiempo: Mora 90+ de una cartera de consumo
Econometría II · taller voluntario del profesor Pfeng, sin nota · plazo 31-12-2026, 12:00

> **Solución de estudio hecha con IA, después del plazo. No es la pauta del profesor ni sirve para entregar.** Inténtalo primero solo (etapas 4 a 7, unos 45 min) y abre esto para comparar.

El enunciado pide ocho etapas y que en cada una quede escrito **qué se vio, qué se decidió y por qué**.'''),
('c',IMP),
('c','''y = pd.read_excel("Mora90.xlsx", index_col=0)["Mora90"].asfreq("MS")
print(y.index[0].date(), "a", y.index[-1].date(), "|", len(y), "datos | faltantes:", y.isna().sum())
print("Primer valor:", y.iloc[0])
y = 100 * y                 # el archivo viene en proporción; se trabaja en %'''),
('m','''**Ojo con la unidad.** El enunciado define la mora multiplicada por 100, pero el archivo trae 0,027: Excel solo la *muestra* como 2,7 %. Se multiplica por 100 una vez y se deja escrito. Si no, el RMSE queda 100 veces más chico.

## 1. Exploración'''),
('c','''y.plot(title="Mora 90+ (%)"); plt.axvspan("2020-03", "2021-12", color="orange", alpha=.2); plt.show()
print(y.groupby(y.index.year).mean().round(2).to_string())
print("Máximo:", y.idxmax().date(), round(y.max(), 2), "| Mínimo:", y.idxmin().date(), round(y.min(), 2))
print("Mayores caídas mensuales:"); print(y.diff().nsmallest(5).round(2).to_string())
mes = np.log(y).diff()
print(pd.DataFrame({"2012-19": mes[:"2019"].groupby(mes[:"2019"].index.month).mean(),
                    "2022-26": mes["2022":].groupby(mes["2022":].index.month).mean()}).round(3).T.to_string())'''),
('m','''**Qué se ve**
- **Tendencia:** no hay una sola. Sube hasta 2013, baja lento hasta 2019, se desploma en 2020 y se recupera desde 2021-22.
- **Estacionalidad:** hay un patrón que se repite cada 12 meses. El mes de la caída más fuerte pasó de abril (2012-19) a octubre (2022-26), así que el patrón no es del todo estable.
- **Atípicos:** las caídas grandes de abril de 2018 y 2019 son parte del patrón estacional. Las de abril y octubre de 2020 no: la mora no se recupera en los meses siguientes.
- **Quiebre:** 2020 no es un error de datos, es un cambio de nivel que dura más de un año.

## 2. La pandemia y la ventana
**Contexto.** Con más desempleo se esperaría más mora, y pasó lo contrario. Los hogares recibieron liquidez (retiros de las AFP e IFE) y los bancos reprogramaron cuotas, lo que atrasa el paso a mora 90+. Al terminar esas ayudas, la mora se normalizó.

**Decisión: serie completa (2012-2026) para los tres modelos.** Razones: un SARIMA con *D* = 1 necesita varios ciclos anuales, y acotar a 2022 deja solo 44 meses para estimar. Costo: la varianza de 2020 ensancha los intervalos y supone que la dinámica antes y después es la misma. Por eso en la etapa 7 se repite el pronóstico con una ventana desde 2021.

> También es defendible acotar la ventana. Lo que se evalúa es el argumento y usar **la misma ventana** en los tres modelos.

## 3. Estacionariedad'''),
('c',FUN),
('c','''train, test = y[:-12], y[-12:]          # los últimos 12 meses se reservan desde aquí
ly = np.log(train)
raiz_unitaria(ly, "log(y)")
raiz_unitaria(ly.diff(), "Δ log(y)")
raiz_unitaria(ly.diff().diff(12), "ΔΔ12 log(y)")
correlogramas(ly.diff(), "Δ log(y)")'''),
('m','''**Hipótesis.** ADF: H0 = hay raíz unitaria. KPSS: H0 = es estacionaria. Van al revés, por eso se usan juntas.

| Serie | ADF | KPSS | Lectura |
|---|---|---|---|
| log(y) | no rechaza | rechaza | no estacionaria |
| Δ log(y) | rechaza | no rechaza | estacionaria en la parte regular |
| ΔΔ₁₂ log(y) | rechaza | no rechaza | estacionaria |

- **Logaritmo:** los cambios se leen como porcentajes, el pronóstico no puede ser negativo y la varianza se modera.
- ***d* = 1:** ADF y KPSS coinciden.
- ***D* = 1:** aunque Δ log(y) ya pasa las pruebas, su ACF en 12 (0,51) y 24 (0,49) casi no decae. ADF y KPSS no detectan eso: se ve en el correlograma.

## 4. Identificación'''),
('c','''correlogramas(ly.diff().diff(12), "ΔΔ12 log(y)")'''),
('m','''Banda: ±1,96/√151 = ±0,16.
- **Parte regular:** la ACF sale en 1 (0,34) y la PACF también (0,35). Candidatos: MA(1), MA(2) o AR(1).
- **Parte estacional:** la ACF sale en 12 (−0,46), negativa, y la PACF también (−0,37). Candidatos: SMA(1) o SAR(1).

Se combinan esas opciones, siempre con *d* = 1 y *D* = 1, para que el AIC se pueda comparar.

## 5. Estimación, sin mirar los últimos 12 meses'''),
('c',COMP),
('c','''modelos = [((0,1,1),(0,1,1)), ((0,1,2),(0,1,1)), ((1,1,0),(0,1,1)), ((0,1,2),(1,1,0)), ((1,1,0),(1,1,0))]
tabla = competir(y, modelos)
tabla'''),
('m','''Los cinco dejan residuos sin autocorrelación y tienen todos los parámetros significativos. Pasan a la competencia los **tres de menor AIC**: (0,1,2)(0,1,1)₁₂, (1,1,0)(0,1,1)₁₂ y (0,1,2)(1,1,0)₁₂.

*Detalle técnico:* al Ljung-Box se le quitan los primeros 13 residuos (los gasta la diferenciación, *d* + 12*D*) y los grados de libertad se corrigen con `model_df`.

## 6. Competencia
Regla del taller, **en este orden**: (a) residuos limpios y parámetros significativos al 5 %; (b) entre esos, menor **RMSE** en los 12 meses reservados; (c) si los RMSE son similares, menor **AIC**, y solo entre modelos con la misma transformación y las mismas diferencias.'''),
('c','''finales = tabla.nsmallest(3, "AIC").sort_values("RMSE"); print(finales.to_string())
rmse = lambda p: round(((test.values - p) ** 2).mean() ** 0.5, 3)
print("Ingenuo (último valor):", rmse(train.iloc[-1]), "| Ingenuo estacional:", rmse(train[-12:].values))'''),
('m','''**Gana (0,1,2)(1,1,0)₁₂, con RMSE 0,249.** El segundo tiene 0,321, un 29 % más: no son similares, así que **no se llega al AIC**. Si se eligiera por AIC ganaría otro modelo, (0,1,2)(0,1,1)₁₂. Ese es el error que esta regla castiga.

**Comparación honesta:** repetir el último valor da 0,259. El ganador le gana por muy poco en estos 12 meses.

### ¿Depende de los 12 meses elegidos?'''),
('c','''origenes = pd.date_range("2023-12-01", "2025-08-01", freq="2MS")
err = []
for o in origenes:
    tr, te = y[:o], y[o:][1:13]
    fila = {"ingenuo": te - tr.iloc[-1], "ingenuo estacional": te - tr[-12:].values}
    for orden, est in [((0,1,2),(1,1,0)), ((0,1,2),(0,1,1))]:
        fila[f"{orden}{est}12"] = te - np.exp(ARIMA(np.log(tr), order=orden, seasonal_order=est + (12,)).fit().forecast(12))
    err.append({k: (v ** 2).mean() ** 0.5 for k, v in fila.items()})
print(len(origenes), "cortes · RMSE medio"); print(pd.DataFrame(err).mean().round(3).to_string())'''),
('m','''Con 11 cortes, los dos SARIMA quedan iguales (0,293), le ganan al último valor (0,350) y **empatan con repetir el año anterior** (0,293). Conclusión: lo que ayuda es la estación, no el orden exacto, y una sola prueba de 12 meses decide en parte por azar. El taller no pide este paso, pero es una buena limitación para escribir.

## 7. Pronóstico con toda la muestra'''),
('c',FC),
('c','''m, f = pronosticar(y, (0,1,2), (1,1,0))
_, alt = pronosticar(y["2021":], (0,1,2), (1,1,0))
print(m.pvalues.round(3).to_string())
ax = y["2018":].plot(label="observada"); f["pronóstico"].plot(ax=ax, label="serie completa")
alt["pronóstico"].plot(ax=ax, label="ventana 2021+", style="--")
ax.fill_between(f.index, f["IC inf"], f["IC sup"], alpha=.2, label="IC 95 %"); ax.legend(); plt.show()
print(f.join(alt, rsuffix=" (2021+)").round(2).to_string())'''),
('m','''- Se reestima con los 176 datos: los últimos 12 meses son los más informativos para pronosticar.
- **Se espera 2,6 % en diciembre de 2026 y 3,3 % en agosto de 2027**, con IC 95 % de 1,7 % a 6,1 % al final.
- **Ventana alternativa (2021+):** 2,5 % y 3,1 %. El mensaje no cambia: la mora sube. Pero ahí los dos MA dejan de ser significativos (p = 0,36 y 0,31), otra razón para quedarse con la serie completa.
- El intervalo es asimétrico porque se calcula en logaritmos y después se aplica `exp`. En sentido estricto, `exp` del pronóstico entrega la mediana, no la media.

## 8. Conclusión para el área de riesgo
La mora 90+ cerró agosto de 2026 en 2,7 %. El modelo espera que siga subiendo, con altibajos estacionales, hasta cerca de **3,3 % en agosto de 2027**. Usar la serie completa o solo los datos desde 2021 lleva a la misma lectura.

La incertidumbre es grande: a 12 meses el rango va de 1,7 % a 6,1 %. Sirve para planificar provisiones con escenarios, no como meta puntual.

**Limitaciones**
1. El modelo solo mira la historia de la mora. No incluye desempleo, tasas ni cambios en la política de crédito.
2. Un shock como el de 2020, o una nueva ayuda estatal, no está previsto.
3. En los 12 meses de prueba apenas superó a repetir el último dato, y en 11 cortes distintos empató con repetir el año anterior. Conviene reestimar cada trimestre y vigilar el error.''')]
cuaderno(c,D+'taller-mora90-resuelto.ipynb')
