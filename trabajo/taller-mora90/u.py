import sys,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
from statsmodels.tsa.stattools import acf,pacf,adfuller,kpss
d=pd.read_csv('empleo.csv',index_col=0,parse_dates=True).asfreq('MS');u=100*d.desocupados/d.fuerza_trabajo
print('min',u.idxmin(),u.min().round(2),'max',u.idxmax(),u.max().round(2),u['2019-12':'2020-08'].round(1).tolist(),u.iloc[-1].round(2),'media 10-19',u[:'2019'].mean().round(2))
dd=np.log(u).diff();print('mes medio dlog',dd[:'2019'].groupby(dd[:'2019'].index.month).mean().round(3).tolist());print(u.diff().abs().nlargest(5).round(2).to_dict())
def f(ini,ms,out):
    w=u[ini:];z=np.log(w);tr,te=z[:-12],w[-12:];
    for n,x in(('niv',tr),('d1',tr.diff().dropna())):
        b=1.96/len(x)**.5;a=acf(x,nlags=24 if len(x)>60 else 14);p=pacf(x,nlags=14);print(ini,n,len(x),round(b,2),'adf',round(adfuller(x)[1],3),'kpss',round(kpss(x)[1],3),'acf',[round(float(a[i]),2) for i in(1,2,3,4,6,12)],'pacf',[round(float(p[i]),2) for i in(1,2,3,4,12)])
    for o,s in ms:
        m=ARIMA(tr,order=o,seasonal_order=s+(12,)).fit();k=sum(o)-o[1]+sum(s)-s[1]
        print(o,s,round(m.aic,1),round(((te-np.exp(m.forecast(12)))**2).mean()**.5,3),lb(m.resid[13:],lags=[12,24] if len(tr)>60 else [12],model_df=k)['lb_pvalue'].round(3).tolist(),m.pvalues.drop('sigma2').round(3).tolist())
    M=ARIMA(z,order=out[0],seasonal_order=out[1]+(12,)).fit();g=M.get_forecast(12);c=np.exp(g.conf_int());F=np.exp(g.predicted_mean);print('FC',out,M.pvalues.drop('sigma2').round(3).tolist(),[(str(F.index[i])[:7],round(F.iloc[i],2),c.iloc[i].round(2).tolist()) for i in(0,4,11)])
f('2010',[((0,1,3),(1,0,0)),((0,1,3),(1,0,1)),((1,1,2),(1,0,1)),((0,1,2),(1,0,0)),((0,1,1),(1,0,0)),((1,1,0),(1,0,0))],((0,1,3),(1,0,0)))
f('2010',[],((0,1,3),(1,0,1)))
f('2022',[((0,1,1),(1,0,0)),((1,1,0),(1,0,0)),((0,1,2),(1,0,0))],((0,1,1),(1,0,0)))
