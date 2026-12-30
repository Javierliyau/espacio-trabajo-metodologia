import pandas as pd,numpy as np,sys
sys.stdout.reconfigure(encoding="utf-8"); d=pd.read_csv("sim.csv"); d["id"]=d.serie+"|"+d.o.astype(str)
NP=d[d.modelo.str.endswith("(0,0,0)")].modelo.unique()
P7=["(0,1,1)(0,1,1)","(1,1,0)(0,1,1)","(1,1,1)(0,1,1)","(2,1,0)(0,1,1)","(2,1,1)(0,1,1)","(0,1,1)(1,1,0)","(2,1,0)(1,1,0)"]
b=d.groupby("id").first(); print("casos",len(b),b.groupby(["origen","s"]).size().to_dict())
nonst=(b.adf_niv>.05)&(b.kpss_niv<.05); print("nivel: ADF no rechaza %.0f%% | KPSS rechaza %.0f%% | ambas %.0f%% | se contradicen %.0f%%"%tuple(100*x for x in((b.adf_niv>.05).mean(),(b.kpss_niv<.05).mean(),nonst.mean(),((b.adf_niv>.05)!=(b.kpss_niv<.05)).mean())))
print("Δy: ADF rechaza %.0f%%, KPSS no rechaza %.0f%% | ACF de Δy en s >0,5: %.0f%%; >0,3: %.0f%% | Fs>0,64: %.0f%%"%tuple(100*x for x in((b.adf_d1<.05).mean(),(b.kpss_d1>.05).mean(),(b.acf_s_d1>.5).mean(),(b.acf_s_d1>.3).mean(),(b.Fs>.64).mean())))
g={k:x.set_index("modelo") for k,x in d.groupby("id")}
rows=[]
for k,x in g.items():
    p=x.loc[[m for m in P7 if m in x.index and np.isfinite(x.aic.get(m,np.nan))]]; q=x.loc[[m for m in NP if m in x.index and np.isfinite(x.aic.get(m,np.nan))]]
    if len(p)<5 or len(q)<5: continue
    ok=p[p.lb>.05]; r=dict(id=k,est=b.acf_s_d1[k]>.5,s=b.s[k],chile=b.origen[k]=="chile",m_aic=p.aic.idxmin(),m_test=p.mp_t.idxmin(),nok=len(ok),arima=q.aic.idxmin())
    best=p.mp_f.min(); r["best"]=best
    for n,m in (("AIC",p.aic.idxmin()),("MAPE prueba",p.mp_t.idxmin()),("AIC con Ljung-Box ok",(ok if len(ok) else p).aic.idxmin()),("aerolínea",P7[0])): r["f_"+n]=p.mp_f[m]
    c=p[p.aic<=p.aic.min()+2]; r["f_AIC±2 y menor MAPE"]=p.mp_f[c.mp_t.idxmin()]; r["f_promedio lista"]=p.mp_f.mean()
    r["f_ARIMA sin estacional"]=q.mp_f[q.aic.idxmin()]; r["f_ingenuo estacional"]=x.mp_f["ingenuo_est"]; r["lb_arima"]=q.lb[q.aic.idxmin()]; r["lb_sar"]=p.lb[p.aic.idxmin()]; r["gana_t"]=p.mp_t[p.aic.idxmin()]<q.mp_t[q.aic.idxmin()]
    r["d_aic"]=p.aic.nsmallest(2).diff().iloc[1]; rows.append(r)
r=pd.DataFrame(rows); f=[c for c in r if c.startswith("f_")]
for n,z in (("CON patrón anual (ACF de Δy en s > 0,5)",r[r.est]),("SIN patrón anual claro",r[~r.est]),("mensuales con patrón",r[r.est&(r.s==12)]),("trimestrales con patrón",r[r.est&(r.s==4)])):
    print("\n",n,len(z)); 
    if not len(z): continue
    print("  MAPE futuro mediano:",{c[2:]:round(z[c].median(),2) for c in f}); print("  exceso medio sobre el mejor de la lista (pp):",{c[2:]:round((z[c]-z.best).mean(),2) for c in f})
    print("  AIC y MAPE eligen el mismo: %.0f%% | SARIMA(AIC) gana en prueba al ARIMA(AIC): %.0f%% | gana en futuro: %.0f%% | gana al ingenuo est.: %.0f%% | residuos ok: SARIMA %.0f%%, ARIMA %.0f%% | ningún candidato pasa LB: %.0f%% | 2.º a menos de 2 de AIC: %.0f%%"%tuple(100*v for v in((z.m_aic==z.m_test).mean(),z.gana_t.mean(),(z.f_AIC<z["f_ARIMA sin estacional"]).mean(),(z.f_AIC<z["f_ingenuo estacional"]).mean(),(z.lb_sar>.05).mean(),(z.lb_arima>.05).mean(),(z.nok==0).mean(),(z.d_aic<2).mean())))
    print("  elegidos por AIC:",(z.m_aic.value_counts(normalize=True)*100).round(0).astype(int).to_dict())
r.to_csv("sim_resumen.csv",index=False)
