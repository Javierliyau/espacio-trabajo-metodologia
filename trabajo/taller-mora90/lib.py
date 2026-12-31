import nbformat as nbf,sys,os
from nbclient import NotebookClient
def cuaderno(celdas,ruta,correr=True):
    nb=nbf.v4.new_notebook();nb.metadata['kernelspec']={'name':'python3','display_name':'Python 3','language':'python'}
    nb.cells=[(nbf.v4.new_markdown_cell if t=='m' else nbf.v4.new_code_cell)(s.strip('\n')) for t,s in celdas]
    if correr: NotebookClient(nb,timeout=600,resources={'metadata':{'path':os.path.dirname(ruta)}}).execute()
    nbf.write(nb,ruta)
    for c in nb.cells:
        for o in c.get('outputs',[]):
            print((o.get('text') or o.get('data',{}).get('text/plain','')).rstrip()[:1500]);print('--')
IMP='''import warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox
warnings.filterwarnings("ignore")
plt.rcParams["figure.figsize"] = (10, 3.5)'''
FUN='''def raiz_unitaria(x, nombre):
    x = x.dropna()
    print(f"{nombre:<28} ADF p = {adfuller(x)[1]:.3f} | KPSS p = {kpss(x)[1]:.3f}")

def correlogramas(x, titulo, rezagos=36):
    fig, ax = plt.subplots(1, 2, figsize=(12, 3))
    plot_acf(x.dropna(), lags=rezagos, ax=ax[0], zero=False, title="ACF · " + titulo)
    plot_pacf(x.dropna(), lags=rezagos, ax=ax[1], zero=False, title="PACF · " + titulo)
    plt.show()'''
COMP='''def competir(y, modelos, rezagos=[12, 24]):
    """y en unidades originales; se estima en log y el RMSE se mide en puntos porcentuales."""
    train, test = np.log(y[:-12]), y[-12:]
    filas = []
    for orden, est in modelos:
        m = ARIMA(train, order=orden, seasonal_order=est + (12,)).fit(method_kwargs={"maxiter": 500})
        k = orden[0] + orden[2] + est[0] + est[2]              # parámetros ARMA estimados
        lb = acorr_ljungbox(m.resid[13:], lags=rezagos, model_df=k)["lb_pvalue"]
        pron = np.exp(m.forecast(12))                          # se vuelve a la unidad original
        filas.append({"modelo": f"{orden}{est}12", "p máx. parámetros": m.pvalues.drop("sigma2").max(),
                      "converge": m.mle_retvals["converged"], "Ljung-Box p mín.": lb.min(), "AIC": m.aic, "RMSE": ((test - pron) ** 2).mean() ** 0.5})
    t = pd.DataFrame(filas).set_index("modelo")
    t["pasa (a)"] = (t["p máx. parámetros"] < 0.05) & (t["Ljung-Box p mín."] > 0.05)
    return t.sort_values(["pasa (a)", "RMSE"], ascending=[False, True]).round(3)'''
FC='''def pronosticar(y, orden, est):
    m = ARIMA(np.log(y), order=orden, seasonal_order=est + (12,)).fit(method_kwargs={"maxiter": 500})
    g = m.get_forecast(12)
    t = np.exp(pd.concat([g.predicted_mean, g.conf_int(alpha=0.05)], axis=1))
    t.columns = ["pronóstico", "IC inf", "IC sup"]
    return m, t'''
