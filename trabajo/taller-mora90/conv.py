import warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from statsmodels.tsa.arima.model import ARIMA
d=pd.read_csv('empleo.csv',index_col=0,parse_dates=True).asfreq('MS');u=np.log(100*d.desocupados/d.fuerza_trabajo)
y=np.log(100*pd.read_excel('C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-31-taller-mora90/Mora90.xlsx',index_col=0)['Mora90'].asfreq('MS'))
for n,z,ms in(('u',u,[((0,1,2),(1,0,0)),((0,1,3),(1,0,0)),((0,1,3),(1,0,1)),((1,1,2),(1,0,1))]),('mora',y,[((0,1,1),(0,1,1)),((0,1,2),(0,1,1)),((1,1,0),(0,1,1)),((0,1,2),(1,1,0)),((1,1,0),(1,1,0))])):
    for o,s in ms:
        m=ARIMA(z[:-12],order=o,seasonal_order=s+(12,)).fit(method_kwargs={'maxiter':50});m2=ARIMA(z[:-12],order=o,seasonal_order=s+(12,)).fit(method_kwargs={'maxiter':500})
        print(n,o,s,m.mle_retvals['converged'],round(m.aic,2),m2.mle_retvals['converged'],round(m2.aic,2),round(((np.exp(z[-12:])-np.exp(m2.forecast(12)))**2).mean()**.5,3))
