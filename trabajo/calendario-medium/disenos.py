import datetime as dt,json,subprocess,sys,os
ev=json.loads(subprocess.run([sys.executable,"C:/Proyecto Metodologia de estudio/datos/agenda/vista.py"],capture_output=True).stdout.decode())
H=dt.date.today();L=H-dt.timedelta(days=H.weekday());D=dt.timedelta
Q,K,CARA="#fff6e2","#1d120e","#e07a5a"
C={"pep":("#dc3a1c",Q),"control":("#ffd45a",K),"trabajo":("#1c62bd",Q),"clase":("#3f8f4f",Q)}
MES="ene feb mar abr may jun jul ago sep oct nov dic".split();DI="Lun Mar Mié Jue Vie Sáb Dom".split()
por={}
for e in ev:
    if e["t"] in C: por.setdefault(e["f"],[]).append(e)
for v in por.values(): v.sort(key=lambda e:list(C).index(e["t"]))
de=lambda d:por.get(d.isoformat(),[])
vi=[e for e in ev if e["t"] in C and e["f"]>=H.isoformat() and not e.get("ok")]
F=lambda e:dt.date.fromisoformat(e["f"])
cu=lambda e:f"{DI[F(e).weekday()]} {F(e).day}/{F(e).month}"
o=[]
def R(x,y,w,h,c,op=1,rx=0,st=""):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" fill-opacity="{op}" rx="{rx}" {st}/>')
def O(x,y,r,c,op=1,st=""):o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" {st}/>')
def T(x,y,s,z,c=K,b=600,a="start",op=1):o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{b}" text-anchor="{a}" opacity="{op}">{s}</text>')
def cara(x,y,s=1,ojo=K):
    R(x+6*s,y,34*s,24*s,CARA);R(x,y+6*s,46*s,9*s,CARA);R(x+14*s,y+6*s,4*s,8*s,ojo);R(x+28*s,y+6*s,4*s,8*s,ojo)
    for q in(9,16,26,33):R(x+q*s,y+24*s,4*s,6*s,CARA)
BORDE=f'stroke="{K}" stroke-width="2"'
def d1():
    R(0,0,338,158,Q)
    for i in range(7):T(32+i*42.5+20,17,"LMMJVSD"[i],10,K,700,"middle",.6)
    for i in range(35):
        d=L+D(i);x,y=32+(i%7)*42.5,23+i//7*26;v=de(d);p=d<H
        R(x,y,40,23,C[v[0]["t"]][0] if v else K,(.35 if p else 1) if v else (.05 if d.month%2==0 else .11))
        if len(v)>1 and v[1]["t"]!=v[0]["t"]:R(x,y+19,40,4,C[v[1]["t"]][0],.35 if p else 1)
        T(x+20,y+16,d.day,13,C[v[0]["t"]][1] if v and not p else K,700 if v or d==H else 500,"middle")
        if d==H:R(x+1,y+1,38,21,"none",1,0,BORDE)
        if i%7==0:
            if i==0 or any((d+D(j)).day==1 for j in range(7)):T(17,y+16,MES[(d+D(6)).month-1 if i else d.month-1],11,K,700,"middle")
def d2():
    e=next(x for x in vi if x["t"]=="pep");n=(F(e)-H).days;R(0,0,338,158,Q);R(0,0,122,158,C["pep"][0])
    T(61,88,n,76,Q,800,"middle");T(61,110,"días para" if n!=1 else "día para",13,Q,600,"middle");T(61,128,"PEP 2",15,Q,800,"middle");T(61,144,e["r"],11.5,Q,600,"middle")
    for i in range(21):
        d=L+D(i);x,y=136+(i%7)*27,14+i//7*24;v=de(d);p=d<H
        R(x,y,24,21,C[v[0]["t"]][0] if v else K,(.35 if p else 1) if v else .07)
        T(x+12,y+15,d.day,11,C[v[0]["t"]][1] if v and not p else K,700 if v else 500,"middle")
        if d==H:R(x+1,y+1,22,19,"none",1,0,BORDE)
    for i,x in enumerate([x for x in vi if x is not e][:3]):
        y=94+i*20;R(136,y,4,15,C[x["t"]][0]);T(146,y+12,cu(x),11.5,K,700);T(196,y+12,x["r"]+", "+x["q"].split()[0].lower().replace("pep","PEP 2"),11.5)
def d3():
    R(0,0,338,158,"#ffe3c2");R(0,104,338,54,CARA);R(0,101,338,6,K)
    T(16,24,"Lo que viene",15,K,800);n=28;X=lambda d:30+(d-H).days*(284/n)
    for i in range(n+1):
        d=H+D(i);R(X(d)-.75,107,1.5,9 if d.weekday()==0 else 4,K)
        if d.weekday()==0:T(X(d),129,f"{d.day}",11.5,K,700,"middle");T(X(d),142,MES[d.month-1],10,K,600,"middle")
    fin=[0,0,0];B=[]
    for d in sorted({F(e) for e in vi if (F(e)-H).days<=n}):
        v=de(d)[0];s={"Econometría II":"Econo","Política Ec.":"Política","Historia Ec.":"Historia","Varios":"Sufic."}.get(v["r"],v["r"].replace(" II",""));w=len(s)*6.4+10;x=X(d)-1
        k=next((k for k in range(3) if fin[k]<=x),None)
        if k is None:continue
        fin[k]=x+w+3;B.append((x,34+k*22,w,s,C[v["t"]]))
    for x,y,w,s,c in B:R(x,y,2,101-y,K)
    for x,y,w,s,c in B:R(x,y,w,18,c[0]);T(x+w/2,y+13,s,11,c[1],700,"middle")
    cara(8,72,.98)
def d4():
    R(0,0,338,158,K)
    for i in range(14):
        d=(L if H.weekday()<4 else L+D(7))+D(i);x,y=9+(i%7)*46,9+i//7*71;v=de(d)
        c,t=C[v[0]["t"]] if v else ("#3a2a22",Q);R(x,y,44,69,c)
        T(x+6,y+13,"LMMJVSD"[i%7],10,t,600,"start",.8);T(x+6,y+35,d.day,21,t,800)
        for j,e in enumerate(v[:2]):
            s={"Econometría II":"Econo","Política Ec.":"Política","Historia Ec.":"Historia","Sociología Ec.":"Socio"}.get(e["r"],e["r"].replace(" II",""))
            T(x+5,y+50+j*13,s,9.5,t,700)
            if len(v)==1:T(x+5,y+62,{"pep":"PEP","control":"Control","trabajo":"Trabajo","clase":"Clase"}[e["t"]],9.5,t,500)
        if d==H:R(x+1,y+1,42,67,"none",1,0,f'stroke="{Q}" stroke-width="2"')
def d5():
    R(0,0,338,158,Q);R(0,128,338,30,CARA);cara(248,8,1.05)
    R(212,38,114,110,"#dc3a1c",1,9);R(217,56,104,87,Q,1,4)
    e=vi[0];d=F(e);T(269,52,f"{DI[d.weekday()]} · {MES[d.month-1]}",11.5,Q,700,"middle");T(269,104,d.day,46,K,800,"middle");T(269,121,e["r"],11.5,K,700,"middle");T(269,135,e["q"],11,C[e["t"]][0],800,"middle")
    for i in range(7):T(24+i*27,18,"LMMJVSD"[i],10,K,700,"middle",.6)
    for i in range(35):
        d=L+D(i);x,y=24+(i%7)*27,34+i//7*21;v=de(d);p=d<H
        if v:O(x,y,9.8,C[v[0]["t"]][0],.35 if p else 1)
        if d==H:O(x,y,9,"none",1,BORDE)
        T(x,y+4,d.day,10.5,C[v[0]["t"]][1] if v and not p else K,700 if v else 500,"middle",.45 if p and not v else 1)
    for i,(k,n) in enumerate((("pep","PEP"),("control","Control"),("trabajo","Trabajo"),("clase","Clase"))):
        x=[14,56,111,166][i];O(x+4,144,4.5,C[k][0],1,f'stroke="{Q}" stroke-width="1"');T(x+12,148,n,10,K,700)
h='<meta charset=utf-8><style>body{margin:0;background:#d9d4cc;font-family:"Segoe UI";width:730px}div{display:inline-block;margin:10px 0 6px 16px;vertical-align:top}b{display:block;margin:0 0 6px 4px;font-size:15px;color:#1d120e}svg{border-radius:24px;display:block}</style>'
for i,(n,f) in enumerate((("Mosaico",d1),("Cuenta regresiva",d2),("Camino",d3),("Dos semanas",d4),("Póster",d5)),1):
    o.clear();f();h+=f'<div><b>{i}. {n}</b><svg width=338 height=158 viewBox="0 0 338 158">{"".join(o)}</svg></div>'
open("disenos.html","w",encoding="utf-8").write(h)
