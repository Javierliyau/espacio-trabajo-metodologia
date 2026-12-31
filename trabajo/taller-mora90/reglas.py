import pandas as pd,numpy as np,re,sys
sys.stdout.reconfigure(encoding='utf8')
s=pd.read_csv('sim.csv',encoding='utf8');s=s[s.err.isna()]
s=s[s.origen=='chile'];M=s[s.modelo!='ingenuo_est'].copy()
M['dD']=M.modelo.str.replace(r'\((\d),(\d),(\d)\)\((\d),(\d),(\d)\)',r'\2\5',regex=True)
M=M[(M.dD.str[0].isin(['0','1']))&(M.dD!='12')&(M.dD!='02')]
ing=s[s.modelo=='ingenuo_est'].set_index(['serie','o']).mp_f
def reglas(g):
    v=g[g.lb>.05]; w=v if len(v) else g
    dd=w.dD.value_counts()
    D='11' if g.acf_s_d1.iloc[0]>.35 else '10'
    a=w[w.dD==D] if (w.dD==D).any() else w
    r=w.sort_values('rm_t'); m=r.iloc[0].rm_t
    e=r[r.rm_t<=1.05*m]; e10=r[r.rm_t<=1.10*m]
    pick={'AIC (guía vieja)':a.sort_values('aic').iloc[0],'RMSE (Pfeng)':r.iloc[0],'RMSE; empate 5% -> AIC':e[e.dD==e.iloc[0].dD].sort_values('aic').iloc[0],'RMSE; empate 10% -> AIC':e10[e10.dD==e10.iloc[0].dD].sort_values('aic').iloc[0],'airline':g[g.modelo=='(0,1,1)(0,1,1)'].iloc[0] if (g.modelo=='(0,1,1)(0,1,1)').any() else r.iloc[0]}
    o={k:x.mp_f for k,x in pick.items()};o['mejor posible']=g.mp_f.min();o['validos']=len(v)
    o['coinciden']=pick['AIC (guía vieja)'].modelo==pick['RMSE (Pfeng)'].modelo;o['mod']=pick['RMSE (Pfeng)'].modelo
    return pd.Series(o)
T=M.groupby(['serie','o','s']).apply(reglas,include_groups=False);T['ingenuo est.']=[ing.get((a,b)) for a,b,_ in T.index]
for S,g in T.groupby('s'):
    n=g.drop(columns=['mod']).astype(float);print('\ns=',S,'casos',len(g),'sin válido',(g.validos==0).mean().round(2),'coinciden',n.coinciden.mean().round(2))
    print(n.drop(columns=['validos','coinciden']).agg(['median','mean']).round(2).T.to_string())
    d=n['RMSE (Pfeng)']-n['AIC (guía vieja)'];x=d[d!=0];print('RMSE gana a AIC en',(x<0).mean().round(2),'de',len(x)); print(g['mod'].value_counts().head(5).to_string())
