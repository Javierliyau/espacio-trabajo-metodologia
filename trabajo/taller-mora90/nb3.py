from lib import *
D="C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-31-equivalencias-r-python/"
c=[('m','''# De R a Python: la materia que no es series de tiempo
Para la PEP 2 de Econometría II. El taller del profesor Pfeng exigió un cuaderno de Python, y el laboratorio de la ayudantía 5 se hizo en R. Aquí está lo mismo en Python, con los mismos datos y **los resultados de R al lado**. Las equivalencias de series están en la [guía del taller](../2026-12-29-guia-taller-arima-sarima.md).

**Cómo usarlo (35 min):** corre cada bloque, tapa la lectura, escribe tu frase de interpretación y compara.

| Qué | R | Python |
|---|---|---|
| Regresión | `lm(y ~ x, d)` | `smf.ols("y ~ x", d).fit()` |
| Cuadrado, log, interacción | `I(x^2)` · `log(x)` · `a*b` | `I(x**2)` · `np.log(x)` · `a*b` |
| Errores robustos | `coeftest(m, vcovHC(m, "HC1"))` | `.fit(cov_type="HC1", use_t=True)` |
| Errores agrupados | `vcovHC(m, cluster = "group")` | `.fit(cov_type="cluster", cov_kwds={"groups": d["id"]})` |
| Efectos fijos | `plm(..., model = "within")` | `y ~ x + C(id)` |
| Efectos fijos de tiempo | `effect = "twoways"` | `y ~ x + C(id) + C(year)` |
| Hausman | `phtest(fe, re)` | Mundlak: agregar la media de *x* por grupo |
| Logit, probit | `glm(..., family = binomial)` | `smf.logit(...)` · `smf.probit(...)` |
| Efecto marginal promedio | `mean(p*(1-p)) * b` | `m.get_margeff().summary()` |
| Razón de verosimilitudes | `lrtest(m0, m1)` | `2*(m1.llf - m0.llf)` y `chi2.sf` |
| McFadden | `1 - logLik(m)/logLik(m0)` | `m.prsquared` |
| Matriz de confusión | `table(y, p > 0.5)` | `confusion_matrix(y, p > 0.5)` |
| Área bajo la curva ROC | `auc(roc(y, p))` | `roc_auc_score(y, p)` |'''),
('c','''import numpy as np, pandas as pd, matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from scipy.stats import chi2
from sklearn.metrics import confusion_matrix, roc_auc_score, roc_curve
d = pd.read_csv("transito.csv")        # 48 estados de EE. UU., 1982 a 1988 (Fatalities, paquete AER)
w = pd.read_csv("mroz.csv")            # 753 mujeres casadas (mroz, Wooldridge)
print(d.shape, w.shape); print(d.head(3).to_string())'''),
('m','''## 1. Regresión simple con errores robustos
¿Un impuesto más alto a la cerveza baja las muertes de tránsito? (`fatalityrate`: muertes por cada 10.000 habitantes)'''),
('c','''m1 = smf.ols("fatalityrate ~ beertax", d[d["year"] == 1988]).fit(cov_type="HC1", use_t=True)
print(m1.summary().tables[1])'''),
('m','''**R:** 0,439, error robusto 0,128. **Lectura:** los estados con impuesto más alto tienen *más* muertes. No es causal: faltan variables propias de cada estado (caminos, cultura de conducción).

## 2. Diferencias entre dos años'''),
('c','''a = d[d["year"] == 1988].set_index("state"); b = d[d["year"] == 1982].set_index("state")
dif = pd.DataFrame({"dy": a["fatalityrate"] - b["fatalityrate"], "dx": a["beertax"] - b["beertax"]})
print(smf.ols("dy ~ dx", dif).fit().params.round(3).to_string())'''),
('m','''**R:** −1,041. **Lectura:** al restar, desaparece todo lo que es fijo en cada estado, y el signo se da vuelta. Un dólar más de impuesto se asocia con 1,04 muertes menos por cada 10.000 habitantes.

## 3. Efectos fijos, con errores agrupados'''),
('c','''grupos = {"groups": d["state"].astype("category").cat.codes}
F1, F2 = "fatalityrate ~ beertax + C(state)", "fatalityrate ~ beertax + C(state) + C(year)"
filas = {}
for nombre, f in [("estado", F1), ("estado y año", F2)]:
    n = smf.ols(f, d).fit(); g = smf.ols(f, d).fit(cov_type="cluster", cov_kwds=grupos, use_t=True)
    filas[nombre] = [n.params["beertax"], n.bse["beertax"], n.pvalues["beertax"], g.bse["beertax"], g.pvalues["beertax"]]
print(pd.DataFrame(filas, index=["coef", "EE normal", "p normal", "EE agrupado", "p agrupado"]).round(4).to_string())'''),
('m','@@FE@@'),
('c','''d["media_tax"] = d.groupby("state")["beertax"].transform("mean")
mk = smf.ols("fatalityrate ~ beertax + media_tax", d).fit(cov_type="cluster", cov_kwds=grupos, use_t=True)
print(mk.summary().tables[1])'''),
('m','''**Hausman a la Mundlak.** El coeficiente de `beertax` es el mismo de efectos fijos (−0,656). Si `media_tax` es significativa, lo propio de cada estado está relacionado con el impuesto: **efectos fijos, no aleatorios**. En R, `phtest` dice lo mismo: 18,4 con p < 0,001.

**Ojo con `summary()`:** con `C(state)` salen 47 filas de estados. Imprime solo tu coeficiente, y no comentes el R², que viene inflado por esas variables.

## 4. Logit
¿Qué explica que una mujer casada trabaje? (`inlf` = 1 si trabaja)'''),
('c','''F = "inlf ~ nwifeinc + educ + exper + I(exper**2) + age + kidslt6 + kidsge6"
lg = smf.logit(F, w).fit(disp=0); p = lg.predict(w)
print(pd.DataFrame({"coef": lg.params, "p": lg.pvalues, "razón de chances": np.exp(lg.params)}).round(4).to_string())
print(lg.get_margeff().summary().tables[1])
lg0 = smf.logit("inlf ~ nwifeinc + educ + exper + I(exper**2) + age", w).fit(disp=0)
LR = 2 * (lg.llf - lg0.llf)
print("LR hijos:", round(LR, 2), "| p:", f"{chi2.sf(LR, 2):.1e}", "| McFadden:", round(lg.prsquared, 4))'''),
('m','''**R:** `kidslt6` −1,443; efecto marginal promedio −0,258; `educ` 0,039; LR 62,02; McFadden 0,220. **Lectura:** un hijo menor de 6 años más baja la probabilidad de trabajar en unos 26 puntos porcentuales, en promedio.

**Trampa:** `get_margeff()` trata `exper` y su cuadrado como dos variables separadas. Para una variable con cuadrado: `(p*(1-p)*(b1 + 2*b2*x)).mean()`.

## 5. Clasificación y curva ROC'''),
('c','''for corte in (0.5, 0.4):
    vn, fp, fn, vp = confusion_matrix(w["inlf"], p > corte).ravel()
    print(f"corte {corte}: VN {vn} FP {fp} FN {fn} VP {vp} | exactitud {(vp+vn)/len(w):.2f} | sensibilidad {vp/(vp+fn):.2f} | especificidad {vn/(vn+fp):.2f}")
x, s, _ = roc_curve(w["inlf"], p); plt.figure(figsize=(4, 4)); plt.plot(x, s); plt.plot([0, 1], [0, 1], "--")
plt.xlabel("1 − especificidad"); plt.ylabel("sensibilidad"); plt.title(f"AUC = {roc_auc_score(w['inlf'], p):.3f}"); plt.show()'''),
('m','''**R:** 207, 118, 81 y 347 con corte 0,5; AUC 0,801. **Lectura:** al bajar el corte sube la sensibilidad y baja la especificidad. El AUC no depende del corte.

**Orden de la matriz en Python:** filas = real, columnas = predicho, y `ravel()` entrega VN, FP, FN, VP.

## 6. WOE e IV'''),
('c','''def woe_iv(x, y, tramos=4):
    t = pd.crosstab(pd.qcut(x, tramos, duplicates="drop"), y)
    buenos, malos = t[1] / t[1].sum(), t[0] / t[0].sum()
    woe = np.log(buenos / malos)
    return woe.round(3), round(((buenos - malos) * woe).sum(), 3)
woe, iv = woe_iv(w["educ"], w["inlf"]); print(woe.to_string()); print("IV =", iv)'''),
('m','''**Aquí:** `educ` da un IV de 0,089, débil por sí sola. Salen 3 tramos y no 4 porque muchas personas tienen 12 años de educación y los cortes se repiten.

**Lectura del IV:** menos de 0,02 no sirve · 0,02 a 0,1 débil · 0,1 a 0,3 medio · 0,3 a 0,5 fuerte · más de 0,5, sospechoso. Di siempre qué grupo llamaste «bueno»: si lo das vuelta, cambia el signo del WOE, no el IV.

## 7. Antes de entregar un cuaderno
1. **Reiniciar y ejecutar todo** (*Restart & Run All*). Si una celda depende de otra que borraste, aquí se cae.
2. El nombre exacto que pida el enunciado. En el taller fue `Apellido_RUT.ipynb`.
3. Cada pregunta con su título en una celda de texto, y la respuesta debajo de su código.
4. Leer los datos con ruta relativa (`"archivo.csv"`), no con la carpeta de tu computador.''')]
import re,subprocess
if __name__=='__main__':
    fe=open('fe.txt',encoding='utf8').read() if os.path.exists('fe.txt') else 'x'
    cuaderno([(t,fe if s=='@@FE@@' else s) for t,s in c],D+'equivalencias-r-python.ipynb')
