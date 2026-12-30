import csv, os, sys, datetime as dt
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
D=lambda m,d,y=2027: dt.date(y,m,d)
RAMO={'E':('Econometría II',.40,D(1,7)),'M':('Macroeconomía II',.35,D(1,11)),'U':('Microeconomía II',.35,D(1,14)),'H':('Historia',.30,D(1,15))}
MIN=dict(E1=45,E2=45,E3a=40,E3b=40,E4=40,M1=30,M2=30,M3=30,M4=30,M5=25,M6=70,M7=60,MX=75,M8=30,U1=25,U2=80,U3=60,U4=25,H1=60,H2=30,H3=85,H4=30)
A=dict(E1=.30,E2=.40,E3=.60,E4=.45,M1=.35,M2=.25,M3=.30,M4=.25,M5=.12,M6=.20,M7=.30,M8=.10,U1=.25,U2=.40,U3=.60,U4=.20,H1=.50,H2=.25,H3=.70,H4=.10)
def leer(f):
    g={}
    for r in csv.reader(open(f,encoding='utf-8')):
        if len(r)==4: g[r[0].strip()]=float(r[2])
    return g
J={'plan 25-12':A}
for n in ('codex','jarvis'):
    if os.path.exists(n+'.csv'): J[n]=leer(n+'.csv')
def comp(g):
    g=dict(g); g['E3a']=.55*g['E3']; g['E3b']=.45*g['E3']; g['MX']=.85*(g['M6']+g['M7']); return g
J={k:comp(v) for k,v in J.items()}
MEDIA={s:float(np.mean([j[s] for j in J.values()])) for s in MIN}
dias=[D(12,30,2026)+dt.timedelta(i) for i in range(17)]
FIJO={D(12,30,2026):60,D(12,31,2026):30,D(1,2):55,D(1,3):20,D(1,5):25,D(1,6):10,D(1,9):45,D(1,12):30,D(1,15):30}
def tope(d,ex=0):
    if d in (D(1,1),D(1,7),D(1,14)): return 0
    if d==D(1,15): return 30
    if d==D(1,11): return 80
    return (135 if d.weekday()<3 else 90)-FIJO.get(d,0)
def p(d,modo):
    if modo=='igual': return 1.
    return .60 if d.weekday()<3 else .30
PREC=[('E2','E4'),('E3a','E3b'),('E3b','E4'),('M1','M2'),('M4','M5'),('M6','M7'),('M4','MX'),('M1','MX'),('MX','M8'),('U1','U2'),('U2','U3'),('U3','U4'),('H1','H3'),('H2','H3')]
REQ=[('M7','M6'),('U3','U2'),('U4','U3'),('E4','E3a'),('E3b','E3a')]
def resolver(g,lam,modo='real',examE=D(1,7),fuera=()):
    S=[s for s in MIN if s not in fuera]; X=[(s,i) for s in S for i in range(len(dias))]; k={x:j for j,x in enumerate(X)}
    c=np.zeros(len(X)); ub=np.ones(len(X))
    for (s,i),j in k.items():
        r,w,ex=RAMO[s[0]]; ex=examE if s[0]=='E' else ex; f=(ex-dias[i]).days
        if f<1 and not(s=='H4' and f==0): ub[j]=0
        if s in('M8','H4') and f>2: ub[j]=0
        if s in('U2','H3','MX','M6') and f<2: ub[j]=0
        c[j]=-(w*g[s]*p(dias[i],modo)*(1-.012*max(f,0)) - lam*MIN[s]/60)
    R,lo,hi=[],[],[]
    def add(d,l,h):
        v=np.zeros(len(X)); 
        for a,b in d.items(): v[k[a]]+=b
        R.append(v);lo.append(l);hi.append(h)
    for s in S: add({(s,i):1 for i in range(len(dias))},0,1)
    for i,d in enumerate(dias): add({(s,i):MIN[s] for s in S},0,tope(d))
    n=len(dias)
    for a,b in PREC:
        if a in S and b in S:
            for i in range(n):
                q={(b,t):1 for t in range(i+1)}
                for t in range(i,n): q[(a,t)]=q.get((a,t),0)+1
                same={('E3a','E3b'),('M1','M2'),('M4','M5')}
                if (a,b) in same: q={(b,t):1 for t in range(i+1)}|{(a,t):1 for t in range(i+1,n)}
                add(q,0,1)
    for a,b in REQ:
        if a in S and b in S: add({(a,i):1 for i in range(n)}|{(b,i):-1 for i in range(n)},-1,0)
    if 'MX' in S: 
        for z in('M6','M7'):
            if z in S: add({('MX',i):1 for i in range(n)}|{(z,i):1 for i in range(n)},0,1)
    r=milp(c,constraints=LinearConstraint(np.array(R),lo,hi),integrality=np.ones(len(X)),bounds=Bounds(0,ub),options=dict(time_limit=8,mip_rel_gap=.002))
    return {s:dias[i] for (s,i),j in k.items() if r.x is not None and r.x[j]>.5}
def resumen(sol,g):
    o={}
    for q in RAMO: o[q]=sum(g[s] for s in sol if s[0]==q)
    return o
if __name__=='__main__':
    print('Rendimiento: alza de nota FINAL por hora (media | por juez)')
    for s in sorted(MIN,key=lambda s:-RAMO[s[0]][1]*MEDIA[s]/MIN[s]):
        w=RAMO[s[0]][1]; print(f"{s:4}{MIN[s]:4} min  {w*MEDIA[s]*60/MIN[s]:.3f} | "+'  '.join(f"{w*j[s]*60/MIN[s]:.3f}" for j in J.values()))
    print('\nFrontera horas-alza (jueces promediados, cumplimiento real)')
    for lam in (0,.01,.015,.02,.025,.03,.04,.05):
        sol=resolver(MEDIA,lam); h=sum(MIN[s] for s in sol)/60; r=resumen(sol,MEDIA)
        print(f"λ={lam:.3f} {h:5.2f} h  "+' '.join(f"{q}+{v:.2f}" for q,v in r.items())+f"  suma final +{sum(RAMO[q][1]*v for q,v in r.items()):.2f}  fuera: {','.join(s for s in MIN if s not in sol)}")
    print('\nSesiones elegidas por juez (λ=0.02)')
    for n,g in J.items(): print(n, sorted(resolver(g,.02)))
    lam=float(sys.argv[1]) if len(sys.argv)>1 else .02
    for t,ex in (('Econometría jue 7',D(1,7)),('Econometría jue 14',D(1,14))):
        print(f'\nCalendario λ={lam} · {t}'); sol=resolver(MEDIA,lam,examE=ex)
        for d in dias:
            ss=[s for s in sol if sol[s]==d]
            if ss: print(d.strftime('%a %d-%m'),ss,sum(MIN[s] for s in ss),'min + fijo',FIJO.get(d,0))
