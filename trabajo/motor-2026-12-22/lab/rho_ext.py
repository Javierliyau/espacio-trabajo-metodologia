"""rho externo: P(unidad de la pregunta) = rho*reparto de la prueba homologa anterior + (1-rho)*parejo en el alcance."""
import json,glob,math,re
from collections import Counter,defaultdict
R=[i/20 for i in range(20)]; tot=defaultdict(float); totT=[0,0,0]
for f in sorted(glob.glob("../investigacion/corpus/rep-*.json")):
    d=json.load(open(f,encoding="utf-8")); g=defaultdict(list)
    for p in d["pruebas"]: g[p["numero"]].append(p)
    ll=defaultdict(float); n=pares=rep=repbase=0
    todos=[q["tipo_ejercicio"] for p in d["pruebas"] for q in p["preguntas"]]
    for num,ps in g.items():
        ps.sort(key=lambda p:(p["anio"],"Fall" in str(p["semestre"])))
        S={q["unidad"] for p in ps for q in p["preguntas"]}
        for a,b in zip(ps,ps[1:]):
            pares+=1; h=Counter(q["unidad"] for q in a["preguntas"]); m=sum(h.values()); ta={q["tipo_ejercicio"] for q in a["preguntas"]}
            for q in b["preguntas"]:
                n+=1; rep+=q["tipo_ejercicio"] in ta
                for r in R: ll[r]+=math.log(r*h[q["unidad"]]/m+(1-r)/len(S))/len(b["preguntas"])*5  # ~5 preguntas efectivas por prueba
    for r in R: tot[r]+=ll[r]
    b=max(R,key=lambda r:ll[r]); ok=[r for r in R if ll[r]>ll[b]-1.92]
    print(d["curso"],"pruebas",len(d["pruebas"]),{k:len(v) for k,v in g.items()},"pares",pares,"rho",b,"IC~",ok[0],ok[-1],"mismo tipo de ejercicio",round(rep/max(1,n),2))
b=max(R,key=lambda r:tot[r]); ok=[r for r in R if tot[r]>tot[b]-1.92]; print("TOTAL rho",b,"IC~",ok[0],ok[-1])
