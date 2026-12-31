import sys,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore');sys.stdout.reconfigure(encoding='utf8')
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
from statsmodels.tsa.stattools import acf,pacf,adfuller,kpss
def corr(n,x,L=36):
    b=1.96/len(x)**.5;a=acf(x,nlags=L);p=pacf(x,nlags=min(L,len(x)//2-1))
    print(n,len(x),'banda',round(b,3),'ACF sale',{i:round(a[i],2) for i in range(1,L+1) if abs(a[i])>b},'| PACF sale',{i:round(p[i],2) for i in range(1,min(L,len(p)-1)+1) if abs(p[i])>b and i<=25},'adf',round(adfuller(x)[1],3),'kpss',round(kpss(x)[1],3))
def corre(y,mods,ini,alts,l,win):
    g=np.log if l else (lambda v:v);h=np.exp if l else (lambda v:v)
    w=y[ini:];tr,te=g(w[:-12]),w[-12:]
    print('train',tr.index[0].date(),tr.index[-1].date(),len(tr))
    corr('nivel',tr,24);corr('d1',tr.diff().dropna(),36 if len(tr)>100 else 18);corr('d1D1',tr.diff().diff(12).dropna(),36 if len(tr)>100 else 14)
    for o,s in mods:
        m=ARIMA(tr,order=o,seasonal_order=s+(12,)).fit();k=o[0]+o[2]+s[0]+s[2];f=h(m.forecast(12))
        r=m.resid[13:];print(o,s,'AIC',round(m.aic,1),'RMSE',round(((te-f)**2).mean()**.5,3),'MAPE',round((abs(te-f)/te).mean()*100,1),'LB',lb(r,lags=[12,24] if len(r)>50 else [12],model_df=k)['lb_pvalue'].round(3).tolist(),{a:(round(m.params[a],3),round(m.pvalues[a],3)) for a in m.params.index if a!='sigma2'})
    print('ing',round(((te.values-w[-24:-12].values)**2).mean()**.5,3),'ult',round(((te-w.iloc[-13])**2).mean()**.5,3))
    for a in alts:
        M=ARIMA(g(y[a:]),order=win[0],seasonal_order=win[1]+(12,)).fit();q=M.get_forecast(12);c=h(q.conf_int())
        t=pd.DataFrame({'f':h(q.predicted_mean),'lo':c.iloc[:,0],'hi':c.iloc[:,1]}).round(2);t.index=t.index.strftime('%y-%m');print(a,{x:(round(M.params[x],2),round(M.pvalues[x],3)) for x in M.params.index if x!='sigma2'});print(t.T.to_string())
y=pd.read_excel(sys.argv[1],index_col=0)['Mora90'].asfreq('MS')*100
corre(y,[((0,1,2),(1,1,0)),((0,1,2),(0,1,1)),((1,1,0),(0,1,1)),((0,1,1),(0,1,1)),((1,1,0),(1,1,0)),((0,1,2),(0,0,0))],'2012',['2012','2021'],True,((0,1,2),(1,1,0)))
d=pd.read_csv('empleo.csv',index_col=0,parse_dates=True).asfreq('MS');u=100*d.desocupados/d.fuerza_trabajo
print('\n=====U');corre(u,[((0,1,1),(1,0,0)),((1,1,0),(1,0,0)),((0,1,2),(1,0,0)),((0,1,1),(0,1,1)),((0,1,1),(0,0,0))],'2022',['2022','2010'],False,((0,1,1),(1,0,0)))
