import sys,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from joblib import Parallel,delayed
from statsmodels.tsa.arima.model import ARIMA
y=pd.read_excel(sys.argv[1],index_col=0)['Mora90'].asfreq('MS')*100
d=y.diff()
print('dy medio por mes'); print(pd.DataFrame({'12-19':d[:'2019-12'].groupby(d[:'2019-12'].index.month).mean(),'22-26':d['2022-01':].groupby(d['2022-01':].index.month).mean()}).T.round(2).to_string())
M={'012-110':((0,1,2),(1,1,0,12)),'012-011':((0,1,2),(0,1,1,12)),'011-011':((0,1,1),(0,1,1,12)),'110-011':((1,1,0),(0,1,1,12)),'110-110':((1,1,0),(1,1,0,12)),'010-100':((0,1,0),(1,0,0,12)),'012':((0,1,2),(0,0,0,0))}
def one(ini,m,i):
    warnings.filterwarnings('ignore')
    tr=y[ini:].loc[:i]; te=y.loc[i:].iloc[1:13]
    if m=='ing': f=np.repeat(tr.iloc[-1],12)
    elif m=='ingest': f=tr[-12:].values
    else: f=np.exp(ARIMA(np.log(tr),order=M[m][0],seasonal_order=M[m][1]).fit().forecast(12)).values
    return ini,m,i,((te.values-f)**2).mean()**.5
O=pd.date_range('2023-12-01','2025-08-01',freq='2MS').union([pd.Timestamp('2025-08-01')])
J=[(a,m,i) for a in ('2012','2021') for m in M for i in O]+[('2012',m,i) for m in('ing','ingest') for i in O]
R=pd.DataFrame(Parallel(8)(delayed(one)(*j) for j in J),columns=['v','m','o','r'])
print(len(O)); P=R.pivot_table(index=['v','m'],columns='o',values='r'); P.columns=[c.strftime('%y%m') for c in P]; P['media']=P.mean(axis=1); print(P.round(2).to_string())
