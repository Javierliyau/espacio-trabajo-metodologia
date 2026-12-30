import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, pathlib, time, sys
from multiprocessing import Pool
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller, kpss, acf
from statsmodels.tsa.seasonal import STL
from statsmodels.stats.diagnostic import acorr_ljungbox
T=pathlib.Path(__file__).parent; D=pathlib.Path("C:/Proyecto Metodologia de estudio/datos")
def series():
    S={}; r=pd.read_csv(T/"series_r.csv")
    for (n,s),g in r.groupby(["serie","s"]): S[n]=(int(s),g.y.values,"libro")
    S["IMACEC"]=(12,pd.read_csv(D/"material/econometria-ii/2026-12-17-imacec.csv").imacec.values,"chile")
    for f,s in (("bcch_pib_actividad_volumen_ref2018_quarterly",4),("bcch_pib_gasto_volumen_ref2018_quarterly",4),("bcch_ine_ene_fuerza_trabajo_monthly",12),("bcch_ine_ene_tasa_desocupacion_desest_monthly",12),("ine_ene_horas_trimovil_monthly",12)):
        d=pd.read_csv(D/f"informe-pe/datos-crudos/{f}.csv")
        for n,g in d.groupby("serie"):
            v=g.sort_values("fecha").valor.astype(float).values
            if len(v)>=100 and np.isfinite(v).all() and (v>0).all() and "desestac" not in n.lower() and not (f.startswith("ine_") and "Mujeres" in n or "Hombres" in n): S[f"{f.split('_')[1] if 'pib' not in f else 'pib'}|{n}"[:60]]=(s,v,"chile")
    return S
A=[(1,1,0),(0,1,1),(2,1,0),(0,1,2),(1,1,1),(2,1,1),(1,1,2),(2,1,2)]
E=[((0,1,1),(0,1,1)),((1,1,0),(0,1,1)),((1,1,1),(0,1,1)),((2,1,0),(0,1,1)),((2,1,1),(0,1,1)),((0,1,1),(1,1,0)),((2,1,0),(1,1,0)),((1,0,0),(0,1,1)),((1,0,1),(0,1,1)),((1,1,1),(1,0,1)),((0,1,1),(0,2,1))]
def uno(a):
    n,s,y,org,o=a; h=12 if s==12 else 8; y=y[:len(y)-o*h][-(204 if s==12 else 124):]; ly=np.log(y); tr=ly[:-2*h]; out=[]
    if len(tr)<4*s: return []
    st=STL(tr,period=s,robust=True).fit(); Fs=max(0,1-np.var(st.resid)/np.var(st.resid+st.seasonal)); d1=np.diff(tr)
    k=lambda x,r: kpss(x,regression=r,nlags="auto")[1]
    base=dict(serie=n,s=s,origen=org,o=o,n=len(tr),Fs=Fs,adf_niv=adfuller(tr,regression="ct")[1],kpss_niv=k(tr,"ct"),adf_d1=adfuller(d1)[1],kpss_d1=k(d1,"c"),acf_s_d1=acf(d1,nlags=s)[s])
    sn=lambda z,h: np.resize(z[-s:],h)
    rm=lambda p,r: float(np.sqrt(np.mean((np.exp(p)-np.exp(r))**2))); mp=lambda p,r: float(np.mean(np.abs(np.exp(p)/np.exp(r)-1))*100)
    out.append(dict(base,modelo="ingenuo_est",aic=np.nan,lb=np.nan,rm_t=rm(sn(tr,h),ly[-2*h:-h]),mp_t=mp(sn(tr,h),ly[-2*h:-h]),rm_f=rm(sn(ly[:-h],h),ly[-h:]),mp_f=mp(sn(ly[:-h],h),ly[-h:]),seg=0))
    for od,se in [(x,(0,0,0)) for x in A]+E:
        t0=time.time()
        try:
            tnd="t" if (od[1]+se[1])==1 and se[1]==1 else None
            m=ARIMA(tr,order=od,seasonal_order=(*se,s) if any(se) else (0,0,0,0),trend=tnd).fit(method_kwargs=dict(maxiter=60))
            r=m.resid[s+1:]; lb=acorr_ljungbox(r,lags=[2*s if len(r)>6*s else s],model_df=od[0]+od[2]+se[0]+se[2]).lb_pvalue.iloc[0]
            m2=m.apply(ly[:-h]); p,q=m.forecast(h),m2.forecast(h)
            out.append(dict(base,modelo=f"{od}{se}".replace(" ",""),aic=m.aic,lb=lb,rm_t=rm(p,ly[-2*h:-h]),mp_t=mp(p,ly[-2*h:-h]),rm_f=rm(q,ly[-h:]),mp_f=mp(q,ly[-h:]),seg=time.time()-t0))
        except Exception as e: out.append(dict(base,modelo=f"{od}{se}".replace(" ",""),err=str(e)[:60]))
    return out
if __name__=="__main__":
    sys.stdout.reconfigure(encoding="utf-8"); S=series(); print(len(S),"series:",", ".join(S)[:1500],flush=True)
    J=[(n,s,y,org,o) for o in range(3) for n,(s,y,org) in S.items()]; R=[]; t0=time.time()
    with Pool(6) as p:
        for i,r in enumerate(p.imap_unordered(uno,J)):
            R+=r
            if i%15==14: pd.DataFrame(R).to_csv(T/"sim.csv",index=False); print(i+1,"/",len(J),f"{time.time()-t0:.0f}s",flush=True)
    pd.DataFrame(R).to_csv(T/"sim.csv",index=False); print("FIN",len(R),f"{time.time()-t0:.0f}s")
