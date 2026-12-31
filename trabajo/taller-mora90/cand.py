import sys,warnings,itertools,numpy as np,pandas as pd
warnings.filterwarnings('ignore');sys.stdout.reconfigure(encoding='utf8')
from joblib import Parallel,delayed
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
from statsmodels.tsa.stattools import acf,pacf,adfuller,kpss
d=pd.read_csv('C:/Proyecto Metodologia de estudio/datos/informe-pe/datos-crudos/bcch_ine_ene_fuerza_trabajo_monthly.csv')
p=d.pivot_table(index='fecha',columns='serie',values='valor');p.index=pd.to_datetime(p.index)
b='Población de 15 años y más > Fuerza de trabajo Total'
o=pd.DataFrame({'desocupados':p[b+' > Desocupados'],'fuerza_trabajo':p[b]}).asfreq('MS')
print(o.isna().sum().sum(),len(o));o.index.name='mes';o.round(2).to_csv('empleo.csv')
o=o.round(2);y=100*o.desocupados/o.fuerza_trabajo
print(y.groupby([y.index.year,y.index.month]).first().unstack().round(1).to_string())
def fit(tr,te,od,s,l):
    warnings.filterwarnings('ignore');z=np.log(tr) if l else tr
    try:
        m=ARIMA(z,order=od,seasonal_order=s+(12,)).fit();k=od[0]+od[2]+s[0]+s[2]
        f=m.forecast(12);f=np.exp(f) if l else f;L=lb(m.resid[13:],lags=[12,24] if len(tr)>50 else [12],model_df=k)['lb_pvalue']
        return dict(o=od,s=s,aic=round(m.aic,1),rmse=round(((te-f)**2).mean()**.5,3),lb=L.round(3).tolist(),lbm=L.min(),pm=round(m.pvalues.drop('sigma2').max(),3))
    except Exception as e: return dict(o=od,s=s,aic=np.nan,rmse=np.nan,lb=[],lbm=0,pm=1)
G=[(x,s) for x in [(1,1,0),(0,1,1),(2,1,0),(0,1,2),(1,1,1),(2,1,1),(1,1,2),(0,1,3),(3,1,0),(1,1,3)] for s in [(0,0,0),(0,1,1),(1,1,0),(1,0,0),(1,0,1)]]
for ini in ('2010','2021-07','2022-01'):
    w=y[ini:];tr,te=w[:-12],w[-12:]
    for n,x in dict(y=tr,dy=tr.diff().dropna(),ddy=tr.diff().diff(12).dropna()).items():
        a=acf(x,nlags=24);q=pacf(x,nlags=13);print(ini,n,len(x),'adf',round(adfuller(x)[1],3),'kpss',round(kpss(x)[1],3),'acf',a[[1,2,3,4,12,24]].round(2),'pacf',q[[1,2,3,12]].round(2))
    print('ingenuo est',round(((te.values-tr[-12:].values)**2).mean()**.5,3),'ultimo',round(((te-tr.iloc[-1])**2).mean()**.5,3))
    for l in (False,True):
        R=pd.DataFrame(Parallel(8)(delayed(fit)(tr,te,a,s,l) for a,s in G));ok=R[(R.lbm>.05)&(R.pm<.05)]
        print('log',l,'pasan',len(ok));print(ok.sort_values('rmse').head(6).drop(columns='lbm').to_string(index=False,header=False));print(' LB ok, top AIC');print(R[R.lbm>.05].sort_values('aic').head(4).drop(columns='lbm').to_string(index=False,header=False))
