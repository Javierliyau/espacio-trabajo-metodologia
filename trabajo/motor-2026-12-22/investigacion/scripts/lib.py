import json
OUT="C:/Espacio de trabajo Metodologia de estudio/trabajo/motor-2026-12-22/investigacion/corpus/"
def mix(s):
    # "U1" o "U1:.5,U2:.5"
    if ':' not in s: return {s:1.0}
    return {k.strip():float(v) for k,v in (x.split(':') for x in s.split(','))}
FMT={'v':'vf','a':'alternativas','c':'corta','n':'analisis','m':'matematico'}
def Q(spec,origen=None):
    # "n pts fmt mix [origen]; ..."
    out=[]
    for it in spec.split(';'):
        p=it.split()
        if not p: continue
        out.append({"n":p[0],"puntos":None if p[1]=='-' else float(p[1]),"unidades":mix(p[3]),"formato":FMT[p[2]],"origen":p[4] if len(p)>4 else "desconocido"})
    return out
def dist(qs):
    d={};T=sum((q['puntos'] or 1) for q in qs)
    for q in qs:
        for u,f in q['unidades'].items(): d[u]=d.get(u,0)+(q['puntos'] or 1)*f/T
    return {k:round(v,3) for k,v in sorted(d.items())}
def units(spec):
    out=[]
    for i,(n,a,b) in enumerate(spec,1): out.append({"id":f"U{i}","nombre":n,"orden":i,"sesion_ini":a,"sesion_fin":b})
    return out
def tasks(spec): return [{"nombre":n,"sesion":s,"unidades":mix(m)} for n,s,m in spec]
def P(nombre,tipo,sesion,alc,qs,practica=None):
    return {"nombre":nombre,"tipo":tipo,"sesion":sesion,"alcance_declarado":alc,"practica":practica,"preguntas":qs}
def save(fn,d):
    ids={u['id'] for u in d['unidades']}
    for x in d['tareas']+[q for p in d['pruebas'] for q in p['preguntas']]:
        assert set(x['unidades'])<=ids and abs(sum(x['unidades'].values())-1)<0.02,(fn,x)
    json.dump(d,open(OUT+fn,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(fn,len(d['pruebas']),'pruebas',sum(len(p['preguntas']) for p in d['pruebas']),'preg',[sum((q['puntos'] or 0) for q in p['preguntas']) for p in d['pruebas']])
