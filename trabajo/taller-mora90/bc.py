import sys,numpy as np,pandas as pd,statsmodels.formula.api as smf
from sklearn.metrics import confusion_matrix,roc_auc_score
from scipy.stats import chi2
k=pd.read_csv('viviendas.csv');print(k.pivot_table(index='nearinc',columns='y81',values='lrprice').round(3))
r1=smf.ols('lrprice ~ y81*nearinc',k).fit(cov_type='HC1',use_t=True);print(r1.params['y81:nearinc'].round(4),r1.pvalues['y81:nearinc'].round(3),r1.tvalues['y81:nearinc'].round(2))
r2=smf.ols('lrprice ~ y81*nearinc+age+agesq+lintst+lland+larea+rooms+baths',k).fit(cov_type='HC1',use_t=True);print(r2.params['y81:nearinc'].round(4),r2.bse['y81:nearinc'].round(3),r2.pvalues['y81:nearinc'].round(3),r1.rsquared.round(2),r2.rsquared.round(2))
h=pd.read_csv('ahorro.csv');F='e401k ~ inc+I(inc**2)+age+I(age**2)+male'
m=smf.ols(F,h).fit(cov_type='HC1',use_t=True);print(m.params.round(6).to_dict(),m.pvalues['male'].round(2),m.fittedvalues.min().round(3),m.fittedvalues.max().round(3))
l=smf.logit(F,h).fit(disp=0);b=l.params;p=l.predict(h);print(b.round(6).to_dict(),(p*(1-p)*(b['inc']+2*b['I(inc ** 2)']*h.inc)).mean().round(5),-b['inc']/2/b['I(inc ** 2)'],l.prsquared.round(3))
l0=smf.logit('e401k ~ inc+I(inc**2)+male',h).fit(disp=0);LR=2*(l.llf-l0.llf);print(l.llf.round(1),l0.llf.round(1),LR.round(1),chi2.ppf(.95,2).round(2),chi2.sf(LR,2))
res=[]
for sd in [12345678]+list(range(60)):
    tr=h.sample(frac=.7,random_state=sd);te=h.drop(tr.index);q=smf.logit(F,tr).fit(disp=0).predict(te);o=[]
    for u in (.5,.39):
        tn,fp,fn,tp=confusion_matrix(te.e401k,q>u).ravel();o+=[(tp+tn)/len(te),tp/(tp+fn),tn/(tn+fp)]
    res.append(o+[roc_auc_score(te.e401k,q)])
R=pd.DataFrame(res);print(R.iloc[0].round(2).tolist());print(R.min().round(2).tolist(),R.max().round(2).tolist())
j=pd.read_csv('capacitacion.csv').dropna();j['le']=np.log(j.employ);e=smf.ols('hrsemp ~ d88+d89+grant+grant_1+le+C(fcode)',j).fit();print(e.params[['grant','grant_1']].round(2).tolist(),e.pvalues[['grant','grant_1']].round(3).tolist(),len(j),j.fcode.nunique())
