import sys,warnings,itertools,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from joblib import Parallel,delayed
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
from statsmodels.tsa.stattools import acf,adfuller,kpss
y=pd.read_excel(sys.argv[1],index_col=0)['Mora90'].asfreq('MS')*100
def fit(tr,te,o,s,log):
    z=np.log(tr) if log else tr
    try:
        m=ARIMA(z,order=o,seasonal_order=s+(12,)).fit()
        k=o[0]+o[2]+s[0]+s[2]; b=o[1]+12*s[1]
        r=m.resid[b+(12 if s[1]==0 and False else 0):]
        f=m.forecast(12); f=np.exp(f) if log else f
        pv=m.pvalues.drop('sigma2')
        L=lb(r,lags=[12,24],model_df=k)['lb_pvalue'] if k<12 else [np.nan]*2
        return dict(o=o,s=s,log=log,aic=m.aic,rmse=((te-f)**2).mean()**.5,mape=(abs(te-f)/te).mean()*100,lb12=L.iloc[0],lb24=L.iloc[1],pmax=pv.max() if len(pv) else 0,k=k)
    except Exception as e: return dict(o=o,s=s,log=log,aic=np.nan,err=str(e)[:40])
G=[(o,s) for o in itertools.product(range(4),[1],range(4)) for s in [(0,0,0),(1,0,0),(0,0,1),(1,0,1),(0,1,1),(1,1,0),(1,1,1),(0,1,0),(2,1,0)] if o[0]+o[2]<=4]
G+= [(o,s) for o in [(1,0,0),(2,0,0),(1,0,1),(2,0,1),(3,0,0),(1,0,2)] for s in [(0,1,1),(1,1,0)]]
pd.set_option('display.width',200)
for ini,fin in [('2012-01',None),('2021-01',None),('2022-01',None),('2012-01','2020-02')]:
    w=y[ini:fin];tr,te=w[:-12],w[-12:]
    d=tr.diff().dropna();a=acf(d,nlags=24)
    sn=np.sqrt(((te.values-tr[-12:].values)**2).mean());na=np.sqrt(((te-tr.iloc[-1])**2).mean())
    print(f'\n##### {ini} a {fin} n={len(w)} acf dy 12={a[12]:.2f} 24={a[24]:.2f} adf={adfuller(tr)[1]:.3f} kpss={kpss(tr)[1]:.3f} | dy adf={adfuller(d)[1]:.3f} kpss={kpss(d)[1]:.3f} | ing.est RMSE={sn:.3f} ingenuo={na:.3f}')
    R=pd.DataFrame(Parallel(-1)(delayed(fit)(tr,te,o,s,l) for o,s in G for l in (False,True)))
    R['D']=[x[1] for x in R.s]; R['d']=[x[1] for x in R.o]
    for l in (False,True):
        q=R[(R.log==l)]
        ok=q[(q.lb12>.05)&(q.lb24>.05)&(q.pmax<.05)]
        print(f'-- log={l} pasan {len(ok)}/{len(q)}; top AIC D=1, D=0, y los que pasan por RMSE')
        for t in (q[(q.D==1)&(q.d==1)].nsmallest(4,'aic'),q[(q.D==0)].nsmallest(3,'aic'),ok.nsmallest(7,'rmse')):
            print(t[['o','s','aic','rmse','mape','lb12','lb24','pmax']].round(3).to_string(header=False,index=False))
