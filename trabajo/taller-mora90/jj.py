from lib import IMP;exec(IMP)
import sys
y=pd.read_csv(sys.argv[1]);y=y['jj'];y.index=pd.period_range('1960Q1',periods=len(y),freq='Q').to_timestamp();y=y.asfreq('QS')
for o,s in [((0,1,1),(1,1,0)),((0,1,1),(0,1,1)),((2,1,1),(0,1,1)),((1,1,0),(0,1,1))]:
    m=ARIMA(np.log(y[:-4]),order=o,seasonal_order=s+(4,)).fit(method_kwargs={'maxiter':500});e=y[-4:]-np.exp(m.forecast(4));print(o,s,round(m.aic,1),'RMSE',round((e**2).mean()**.5,3),'MAPE',round((e/y[-4:]).abs().mean()*100,2),m.pvalues[:-1].round(3).tolist())
