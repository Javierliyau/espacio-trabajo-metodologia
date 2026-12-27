import math
src=open("../calendario-medium/disenos.py",encoding="utf-8").read();exec(src[:src.index("def d1")])
S=lambda e:{"Econometría II":"Econo","Política Ec.":"Política","Historia Ec.":"Historia","Sociología Ec.":"Socio","Varios":"Sufic.","Programación":"Progra"}.get(e["r"],e["r"].replace(" II",""))
N={"pep":"PEP","control":"Control","trabajo":"Trabajo","clase":"Clase"};dd=lambda e:(F(e)-H).days;LET="LMMJVSD"
PE=[e for e in vi if e["t"]=="pep"];RO,AM,AZ,VE=(C[k][0] for k in("pep","control","trabajo","clase"))
def P(p,c,w=0,op=1):o.append(f'<path d="{p}" fill="{"none" if w else c}" stroke="{c if w else "none"}" stroke-width="{w}" opacity="{op}" stroke-linejoin="round" stroke-linecap="round"/>')
def ley(y,c=K,x0=20):
    for i,k in enumerate(N):x=x0+[0,48,111,174][i];O(x+4,y-4,4.5,C[k][0],1,f'stroke="{Q}"');T(x+12,y,N[k],10.5,c,700)
def fon(c=Q):R(0,0,338,354,c)
def a1():
    fon();R(0,292,338,62,CARA)
    for i in range(7):T(38+i*43.6,26,LET[i],11,K,700,"middle",.6)
    for i in range(35):
        d=L+D(i);x,y=38+i%7*43.6,49+i//7*36;v=de(d);p=d<H
        if v:O(x,y,16,C[v[0]["t"]][0],.35 if p else 1)
        if len(v)>1 and v[1]["t"]!=v[0]["t"]:O(x+12,y-11,5,C[v[1]["t"]][0],1,f'stroke="{Q}" stroke-width="1.5"')
        if d==H:O(x,y,15,"none",1,BORDE)
        T(x,y+5,d.day,15,C[v[0]["t"]][1] if v and not p else K,700 if v else 500,"middle",.4 if p and not v else 1)
    cara(28,227,1.55);R(16,273,306,56,RO,1,10);e=PE[0]
    T(30,308,F(e).day,34,Q,800);T(76,297,f"{DI[F(e).weekday()]} · {MES[F(e).month-1]}",12,Q,600);T(76,315,f'{e["r"]}, {e["q"]}',14,Q,800);T(308,308,f"{dd(e)} días",15,Q,800,"end");ley(346)
def a2():
    fon();T(18,32,"Ramo por semana",17,K,800);W=[L+D(7*i) for i in range(5)]
    for i,w in enumerate(W):T(104+i*46+21,54,f"{w.day} {MES[w.month-1]}",10.5,K,800 if i==0 else 600,"middle",1 if i==0 else .65)
    rs=[]
    for e in ev:
        if e["t"] in C and L<=F(e)<L+D(35) and e["r"] not in rs:rs.append(e["r"])
    al=250/len(rs)
    for j,r in enumerate(rs):
        y=62+j*al;T(18,y+al/2+4,"Suficiencia" if r=="Varios" else r,11,K,700)
        for i,w in enumerate(W):
            v=sorted([e for e in ev if e["t"] in C and e["r"]==r and w<=F(e)<w+D(7)],key=lambda e:list(C).index(e["t"]))
            x=104+i*46;R(x,y,43,al-3,C[v[0]["t"]][0] if v else K,(.4 if F(v[0])<H else 1) if v else .06)
            if v:T(x+21.5,y+al/2+4,f"{LET[F(v[0]).weekday()]} {F(v[0]).day}",13,K if F(v[0])<H else C[v[0]["t"]][1],800,"middle")
    ley(338,K,18)
def a3():
    fon("#241712");L2=L+D(7) if H.weekday()>=4 else L
    T(18,31,f"Dos semanas desde el {L2.day} {MES[L2.month-1]}",16,Q,800)
    for i in range(14):
        d=L2+D(i);v=de(d);c=i//7;x=14+c*157;y=44+i%7*43;k=v[0]["t"] if v else None
        R(x,y,153,40,C[k][0] if k else "#3b2a23");t=C[k][1] if k else Q
        T(x+9,y+15,DI[d.weekday()],10,t,600,"start",.8);T(x+9,y+33,d.day,18,t,800)
        for j,e in enumerate(v[:2]):T(x+45,y+(25 if len(v)==1 else 17+j*16),f"{S(e)}, {N[e['t']]}",12,t,700)
def a4():
    fon();T(18,34,"¿Cuánto falta?",19,K,800);cara(272,14,1);m=max(dd(e) for e in vi[:8])
    for i,e in enumerate(vi[:8]):
        y=54+i*36;w=60+190*dd(e)/m;c,t=C[e["t"]];R(0,y,w+20,31,c);T(18,y+22,dd(e),19,t,800);T(18+(12 if dd(e)<10 else 24),y+21,"d",11,t,600)
        s=f"{S(e)}, {N[e['t']]}"
        if w>190:T(w+10,y+20,s,13,t,700,"end")
        else:T(w+30,y+20,s,13,K,700)
def a5():
    R(0,0,338,354,"#ffe3c2");O(276,60,28,AM);v=vi[:8];n=len(v);p="M0 354 L0 300 "
    for i,e in enumerate(v):x=66+i*34;y=278-i*25;p+=f"L{x} {300-i*25} L{x} {y-6} "
    P(p+"L338 125 L338 354 Z",CARA)
    for i,e in enumerate(v):
        x=66+i*34;y=272-i*25;c,t=C[e["t"]];R(x,y,34 if i<n-1 else 36,354-y,c,1);R(x,y,34 if i<n-1 else 36,4,K)
        T(x+17,y+24,F(e).day,17,t,800,"middle");o.append(f'<text transform="translate({x+13},{y+34}) rotate(90)" font-size="12.5" font-weight="700" fill="{t}">{S(e)}</text>')
    R(0,300,66,54,CARA);R(0,300,66,4,K);cara(10,270,1);T(33,326,"hoy",13,K,800,"middle");T(20,40,"Subida a la meta",19,K,800);T(20,60,f"{len(PE)} PEP y {sum(e['t']=='trabajo' for e in vi)} trabajos",13,K,600)
def a6():
    fon()
    m=H.replace(day=1)
    for c in range(2):
        a=m if c==0 else (m+D(32)).replace(day=1);x0=16+c*158;R(x0-4,12,152,24,RO if c==0 else K,1,4);T(x0+72,29,"enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()[a.month-1],13,Q,800,"middle")
        for i in range(7):T(x0+10+i*20.7,51,LET[i],9,K,700,"middle",.6)
        d=a
        while d.month==a.month:
            i=(d.day-1+a.weekday());x=x0+10+i%7*20.7;y=66+i//7*22;v=de(d);p=d<H
            if v:R(x-9.5,y-9.5,19,19,C[v[0]["t"]][0],.4 if p else 1)
            if d==H:R(x-9,y-9,18,18,"none",1,0,BORDE)
            T(x,y+4,d.day,10.5,C[v[0]["t"]][1] if v and not p else K,800 if v else 500,"middle",.4 if p and not v else 1);d+=D(1)
    R(16,200,306,2,K)
    for i,e in enumerate(vi[:6]):
        y=210+i*22;R(16,y,5,17,C[e["t"]][0]);T(28,y+13,cu(e),12,K,800);T(92,y+13,f'{e["r"]}, {e["q"][:1].lower()+e["q"][1:] if e["t"]!="pep" else e["q"]}'.replace("Varios, ",""),12,K,500)
def a7():
    fon("#d94a26")
    for i,e in enumerate(vi[:4]):
        y=14+i*83;c,t=C[e["t"]];R(14,y,310,76,Q,1,8);R(14,y,74,76,K if c==RO else c,1,8);R(80,y,8,76,K if c==RO else c)
        tt=Q if c==RO else t;T(51,y+46,F(e).day,34,tt,800,"middle");T(51,y+64,f"{DI[F(e).weekday()]} · {MES[F(e).month-1]}",11,tt,600,"middle")
        T(102,y+31,e["r"],17,K,800);T(102,y+53,e["q"].replace(" del tema","")+(f" · {e['h']}" if e.get("h") else ""),12.5,K,500)
        for q in range(9):R(258,y+4+q*8,1.5,4,K,.5)
        T(291,y+42,dd(e),25,K,800,"middle");T(291,y+58,"días",11,K,600,"middle")
def a8():
    fon();cx,cy=169,177
    for i in range(35):
        d=H+D(i);v=de(d);a0,a1=[math.radians(-90+(i+z)*360/35) for z in(.06,.94)];r0,r1=(108,154) if v else (122,142)
        q=lambda r,a:f"{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}"
        P(f"M{q(r1,a0)} A{r1} {r1} 0 0 1 {q(r1,a1)} L{q(r0,a1)} A{r0} {r0} 0 0 0 {q(r0,a0)} Z",C[v[0]["t"]][0] if v else (K if i==0 else "#e3d8c3"))
        if v:a=(a0+a1)/2;T(cx+131*math.cos(a),cy+131*math.sin(a)+5,d.day,13,C[v[0]["t"]][1],800,"middle")
    e=PE[0];cara(146,92,1);T(cx,197,dd(e),78,RO,800,"middle");T(cx,219,"días para "+e["q"],13,K,600,"middle");T(cx,238,e["r"],15,K,800,"middle")
def a9():
    fon();T(18,34,"Carga por semana",18,K,800);b=296
    for i in range(6):
        w=L+D(7*i);x=18+i*51;v=[e for e in ev if e["t"] in C and w<=F(e)<w+D(7)];vis=set();y=b
        for e in sorted(v,key=lambda e:list(C).index(e["t"])):
            if (e["f"],e["r"]) in vis:continue
            vis.add((e["f"],e["r"]));h={"pep":56,"trabajo":34,"control":34,"clase":20}[e["t"]];y-=h;R(x,y,47,h-2,C[e["t"]][0],.4 if F(e)<H else 1);T(x+23.5,y+h/2+3,S(e),10.5,K if F(e)<H else C[e["t"]][1],700,"middle")
        if not v:T(x+23.5,b-10,"libre",11,K,600,"middle",.6)
        if w<=H<w+D(7):cara(x+4,y-28,.85)
        T(x+23.5,b+18,f"{w.day} {MES[w.month-1]}",11,K,800,"middle")
    R(18,b,302,3,K);ley(338,K,18)
def a10():
    fon("#3f8f4f");pos=[]
    for i in range(35):
        f=i//7;c=i%7;c=c if f%2==0 else 6-c;pos.append((39+c*43.3,76+f*61))
    P("M"+" L".join(f"{x} {y}" for x,y in pos),Q,30);T(20,36,"Tablero de enero" if L.month==12 or H.month==1 else "Tablero",19,Q,800);T(318,36,f"faltan {len(PE)} PEP",13,Q,700,"end")
    for i,(x,y) in enumerate(pos):
        d=H+D(i);v=de(d)
        if v:
            c,t=C[v[0]["t"]];O(x,y,19,c,1,f'stroke="{Q}" stroke-width="3"');T(x,y+2,d.day,14,t,800,"middle");T(x,y+12,S(v[0])[:5],8,t,700,"middle")
        elif i:T(x,y+5,d.day,12,K,600,"middle",.7)
    cara(pos[0][0]-23,pos[0][1]-20,1)
h='<meta charset=utf-8><style>body{margin:0;background:#d9d4cc;font-family:"Segoe UI";width:1080px}div{display:inline-block;margin:10px 0 6px 16px;vertical-align:top}b{display:block;margin:0 0 6px 4px;font-size:16px;color:#1d120e}svg{border-radius:24px;display:block}</style>'
for i,(n,f) in enumerate((("Póster grande",a1),("Ramo por semana",a2),("Dos semanas",a3),("Cuánto falta",a4),("Subida a la meta",a5),("Dos meses y lista",a6),("Boletos",a7),("Reloj de 35 días",a8),("Carga por semana",a9),("Tablero",a10)),1):
    o.clear();f();h+=f'<div><b>{i}. {n}</b><svg width=338 height=354 viewBox="0 0 338 354">{"".join(o)}</svg></div>'
open("disenos.html","w",encoding="utf-8").write(h)
