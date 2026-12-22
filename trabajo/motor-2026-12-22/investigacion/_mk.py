import json,os
def U(spec):
    # "nombre:ini-fin; ..."
    out=[]
    for i,s in enumerate(spec.split(';'),1):
        n,r=s.rsplit(':',1); a,b=r.split('-')
        out.append({"id":f"U{i}","nombre":n.strip(),"orden":i,"sesion_ini":int(a),"sesion_fin":int(b)})
    return out
def D(s):
    # "1:.6,2:.4" -> {"U1":.6,"U2":.4}
    if s is None: return None
    return {"U"+k.strip():float(v) for k,v in (p.split(':') for p in s.split(','))}
F={'v':'vf','a':'alternativas','c':'corta','n':'analisis','m':'matematico'}
def T(*l): return [{"nombre":n,"sesion":s,"unidades":D(u)} for n,s,u in l]
def Q(spec,origen=None):
    # "n pts units fmt [origen]" separated by |
    out=[]
    for q in spec.split('|'):
        p=q.split()
        o=p[4] if len(p)>4 else 'desconocido'
        out.append({"n":p[0],"puntos":None if p[1]=='-' else float(p[1]),"unidades":D(p[2] if ':' in p[2] else p[2]+':1'),"formato":F[p[3]],"origen":o})
    return out
def reparto(qs):
    acc={}
    for q in qs:
        w=q["puntos"] or 1
        for k,v in q["unidades"].items(): acc[k]=acc.get(k,0)+w*v
    t=sum(acc.values())
    return {k:round(v/t,3) for k,v in sorted(acc.items(),key=lambda x:int(x[0][1:]))}
def P(nombre,tipo,sesion,qs,practica=None,alcance=None):
    return {"nombre":nombre,"tipo":tipo,"sesion":sesion,"alcance_declarado":alcance,"practica":practica,"preguntas":qs}
def save(fn,curso,sem,prof,url,area,tot,un,ta,pr,notas):
    ids={u['id'] for u in un}
    for t in ta:
        assert set(t['unidades'])<=ids and abs(sum(t['unidades'].values())-1)<0.02,(fn,t)
    for p in pr:
        for q in p['preguntas']:
            assert set(q['unidades'])<=ids and abs(sum(q['unidades'].values())-1)<0.02,(fn,q)
    d=dict(curso=curso,semestre=sem,profesor=prof,url=url,area=area,sesiones_total=tot,unidades=un,tareas=ta,pruebas=pr,notas=notas)
    os.makedirs('corpus',exist_ok=True)
    json.dump(d,open('corpus/'+fn+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(fn,len(pr),sum(len(p['preguntas']) for p in pr),[sum((q['puntos'] or 0) for q in p['preguntas']) for p in pr])
