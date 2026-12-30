import warnings;warnings.filterwarnings("ignore")
import pandas as pd,numpy as np
from statsmodels.tsa.stattools import adfuller,kpss
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox
y=pd.read_csv("jj.csv",index_col="fecha",parse_dates=True)["jj"].asfreq("QS");l=np.log(y);tr,te=l[:-4],y[-4:]
print(len(tr),round(adfuller(tr,regression="ct")[1],3),round(kpss(tr,regression="ct")[1],3),round(adfuller(tr.diff().dropna())[1],3))
for o,so in [((1,1,2),(0,0,0,0)),((0,1,1),(1,1,0,4)),((0,1,1),(0,1,1,4))]:
    m=ARIMA(tr,order=o,seasonal_order=so).fit();f=np.exp(m.forecast(4));print(o,so,round(m.aic,1),round((abs(te-f)/te).mean()*100,2),acorr_ljungbox(m.resid[5:],[4,8])["lb_pvalue"].round(3).tolist())
