import json,os
CORPUS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','corpus')
FMT={'v':'vf','a':'alternativas','c':'corta','n':'analisis','m':'matematico'}
def Q(spec,probpts=None):
    """'n pts unit tipo fmt' separated by ';' ; pts '-' = null"""
    out=[]
    for it in spec.split(';'):
        if not it.strip(): continue
        n,p,u,t,f=it.split()
        d={"n":n,"puntos":None if p=='-' else float(p) if '.' in p else int(p),"unidad":u,"tipo_ejercicio":t,"formato":FMT[f]}
        if probpts:
            k=n.rstrip('abcdefghijkl') or n
            if k in probpts: d["puntos_problema"]=probpts[k]
        out.append(d)
    return out
def P(anio,sem,num,prof,qs): return {"anio":anio,"semestre":sem,"numero":num,"profesor":prof,"preguntas":qs}
def save(name,curso,area,url,unidades,pruebas,notas):
    for p in pruebas:
        ns=[q["n"] for q in p["preguntas"]]
        assert len(ns)==len(set(ns)),(p["numero"],p["semestre"],ns)
        for q in p["preguntas"]: assert q["unidad"] in unidades,q
    d={"curso":curso,"area":area,"url":url,"unidades":unidades,"pruebas":pruebas,"notas":notas}
    json.dump(d,open(os.path.join(CORPUS,name),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    frac(d)
def frac(d):
    by={}
    for p in d["pruebas"]: by.setdefault(p["numero"],[]).append(p)
    tot=[0,0,0,0]; same=[0,0,0]; dif=[0,0,0]
    for num,l in by.items():
        l.sort(key=lambda p:(p["anio"],0 if p["semestre"].startswith('Spring') else 1))
        for a,b in zip(l,l[1:]):
            T={q["tipo_ejercicio"] for q in a["preguntas"]}; U={q["unidad"] for q in a["preguntas"]}
            n=len(b["preguntas"]); t=sum(q["tipo_ejercicio"] in T for q in b["preguntas"]); u=sum(q["unidad"] in U for q in b["preguntas"])
            tot[0]+=t; tot[1]+=u; tot[2]+=n
            if a["profesor"] and b["profesor"]:
                g=same if a["profesor"]==b["profesor"] else dif
                g[0]+=t; g[1]+=u; g[2]+=n
            print(f'  {num}: {a["semestre"]}->{b["semestre"]} tipo {t}/{n} unidad {u}/{n}')
    print(d["curso"],'pruebas',len(d["pruebas"]),'preg',sum(len(p["preguntas"]) for p in d["pruebas"]),
          'TOTAL tipo %.2f unidad %.2f (n=%d)'%(tot[0]/tot[2],tot[1]/tot[2],tot[2]),'mismo prof',same,'distinto',dif)
