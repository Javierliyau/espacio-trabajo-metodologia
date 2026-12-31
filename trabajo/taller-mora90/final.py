import sys,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
y=pd.read_excel(sys.argv[1],index_col=0)['Mora90'].asfreq('MS')*100
for ini in ('2012','2021','2022'):
    w=y[ini:];z=np.log(w);tr,te=z[:-12],w[-12:]
    for o,s in [((0,1,2),(1,1,0,12)),((1,1,0),(0,1,1,12)),((0,1,1),(0,1,1,12)),((0,1,2),(0,1,1,12)),((1,1,0),(1,1,0,12)),((0,1,0),(1,0,0,12))]:
        m=ARIMA(tr,order=o,seasonal_order=s).fit();k=o[0]+o[2]+s[0]+s[2]
        L=lb(m.resid[13:],lags=[12,24] if len(tr)>45 else [12],model_df=k)['lb_pvalue'].round(3).tolist()
        r=(((te-np.exp(m.forecast(12)))**2).mean())**.5
        M=ARIMA(z,order=o,seasonal_order=s).fit();g=M.get_forecast(12);f=np.exp(g.predicted_mean);ci=np.exp(g.conf_int())
        print(ini,o,s[:3],'AIC',round(m.aic,1),'RMSE',round(r,3),'LB',L,'p',m.pvalues.drop('sigma2').round(3).tolist(),'| dic26',round(f.iloc[3],2),'ago27',round(f.iloc[-1],2),ci.iloc[-1].round(2).tolist(),'p2',M.pvalues.drop('sigma2').round(3).tolist())
