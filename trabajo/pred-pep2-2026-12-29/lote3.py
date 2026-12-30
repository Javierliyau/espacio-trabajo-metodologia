import re, lote, sys, json, time, threading
B1={"rls":"regresión simple e interpretación","rlm":"regresión múltiple","dummy":"variables dummy","interac":"interacciones","chow":"contraste de Chow","bpw":"Breusch-Pagan o White","robust":"errores robustos","mcp":"mínimos cuadrados ponderados","log":"forma logarítmica","cuadr":"término cuadrático","matriz":"MCO con matrices","fw":"Frisch-Waugh","omit":"sesgo por variable omitida","multi":"multicolinealidad","norm":"prueba de normalidad","fglobal":"F global","r2aj":"R2 ajustado","colas":"elegir una o dos colas según teoría","practica":"significancia práctica contra estadística","pred":"predicción con los coeficientes propios","escala":"cambio de unidades o escalamiento","ic":"calcular un intervalo de confianza","graf":"hacer un gráfico","reco":"síntesis o recomendación de política","teoria":"verdadero o falso o alternativas","chile":"datos chilenos","datos":"el profesor entrega la base","secc":"varias secciones con bases distintas","elegir":"el alumno elige qué sección responder","script":"se entrega solo un script, sin PDF","semilla":"muestra propia con semilla","hip":"escribir H0 y H1","nombre":"nombre de archivo exigido","indiv":"individual"}
Y1=dict(rls=1,rlm=1,dummy=1,interac=1,chow=1,bpw=1,robust=1,mcp=1,log=1,cuadr=0,matriz=0,fw=0,omit=1,multi=1,norm=0,fglobal=1,r2aj=1,colas=1,practica=1,pred=1,escala=0,ic=0,graf=0,reco=1,teoria=0,chile=1,datos=1,secc=1,elegir=1,script=1,semilla=0,hip=1,nombre=1,indiv=0)
B2={"chile":"datos chilenos","datos":"el profesor entrega la base","secc":"varias secciones con bases distintas","elegir":"el alumno elige qué sección responder","script":"un solo script de R","nombre":"nombre de archivo exigido","correo":"entrega por correo","ia":"IA penalizada con nota mínima","cod":"5 a 10 % por orden del código","indiv":"individual","semilla":"muestra propia con semilla","graf":"hacer un gráfico","limp":"limpiar datos o valores perdidos","ic":"intervalo de confianza","hip":"escribir H0 y H1 y concluir al 5 %","dosmed":"comparar dos medias o dos proporciones","chi":"prueba de independencia","norm":"prueba de normalidad","anova":"análisis de varianza","reg":"estimar una regresión","sup":"comentar o verificar supuestos","comp":"comparar con un valor conocido","reco":"recomendación a un tercero","bucle":"escribir un bucle o una función"}
Y2=dict(chile=1,datos=1,secc=0,elegir=0,script=1,nombre=1,correo=1,ia=1,cod=1,indiv=1,semilla=1,graf=1,limp=1,ic=1,hip=1,dosmed=1,chi=1,norm=1,anova=1,reg=None,sup=1,comp=1,reco=0,bucle=None)
FO={"r":"todo práctico en R con datos","mixta":"ejercicios escritos más una parte en R","escrita":"solo ejercicios escritos, enviados online"}
R={"serie":"estimar y elegir un ARIMA o SARIMA","adf":"ADF, Dickey-Fuller o KPSS","acf":"graficar e interpretar ACF y PACF","ljung":"Ljung-Box o diagnóstico de residuos","pron":"pronosticar fuera de muestra y medir el error","desc":"descomponer o describir tendencia y estación","logit":"estimar logit o probit","efpar":"efectos marginales","mpl":"MPL y comparación con logit","matriz":"matriz de confusión con un umbral","roc":"curva ROC o AUC","lr":"razón de verosimilitudes o McFadden","woe":"WOE o IV","score":"scorecard, KS o Gini","did":"estimar un DiD","tend":"discutir tendencias paralelas o causalidad","fe":"panel con efectos fijos o primeras diferencias","haus":"efectos aleatorios o Hausman","rob":"errores robustos o agrupados","eca":"experimento o balance entre grupos","reco":"síntesis o recomendación en palabras","teoria":"pregunta conceptual sin código","mano":"cálculo a mano con números dados"}
D={"chile":"alguna base chilena","libro":"base de Wooldridge, Stock y Watson o un paquete de R","lab":"repite una base ya usada en laboratorio o clase","macro":"serie macro chilena (IMACEC, desocupación, IPC, PIB)","slep":"caso SLEP y SIMCE","secc":"varias secciones con bases distintas","elegir":"el alumno elige qué sección responder","semilla":"muestra propia con semilla","indiv":"individual","script":"entrega un script de R","datos":"el profesor entrega el archivo"}
W={k:lote.P2[k] for k in ("correlo","adf","amano","pronos","tabla","ljung","sarima","raices","momentos","panel","did","logit","efpar","mv","roc","woe","score","eca","vf")}
L=lambda d:"\n".join(f"- {k}: {v}" for k,v in d.items())
CAL="Sé calibrado: usa la tasa base de lo que este profesor ya hizo y no pongas todo alto. "
def armar(t):
    if t in("bt1","bt2"):
        d=B1 if t=="bt1" else B2
        return lote.rd(f"ficha_{t}.md")+"\n# Tarea\nPara cada clave da la probabilidad (0 a 1) de que aparezca explícitamente. "+CAL+"\nClaves:\n"+L(d)+'\n\nResponde SOLO JSON válido: {"prob": {clave: número}}'
    c=lote.rd("ficha_online.md")
    if t=="o1": return c+"\n# Tarea\nPronostica la PEP 2 online. "+CAL+"\nformato (suman 1):\n"+L(FO)+"\n\ncon_r: probabilidad de cada clave SI la prueba tiene una parte en R:\n"+L(R)+"\n\nrasgos: SI tiene una parte en R:\n"+L(D)+"\n\nescrita: probabilidad de cada clave SI es solo escrita:\n"+L(W)+'\n\nResponde SOLO JSON válido: {"formato":{},"con_r":{},"rasgos":{},"escrita":{},"puntos_r":{"series":n,"did_panel":n,"binaria":n,"scoring":n,"otros":n},"preguntas":[8 a 11 enunciados probables de una línea, en orden, para la versión en R]}'
    return c+"\n# Tarea\nSimula 12 versiones distintas y realistas de la PEP 2 online, como las escribiría este profesor. La variedad entre versiones debe reflejar tu incertidumbre real, también en el formato. Para cada versión da el formato (r, mixta o escrita) y SOLO las claves de lo que lleva puntaje propio.\nClaves:\n"+L({**R,**D})+'\n\nResponde SOLO JSON válido: {"pruebas":[{"f":"r","k":["serie","adf"]}, ... 12]}'
def parse(t):
    m=re.search(r"\{.*\}",t,re.S)
    if not m: return None
    for c in (m.group(0),re.sub(r",\s*([}\]])",r"\1",m.group(0))):
        try: return json.loads(c)
        except Exception: pass
def ok(t,j):
    if not j: return False
    return len(j.get("pruebas",[]))>=8 if t=="o2" else (len(j.get("con_r",{}))>15 if t=="o1" else len(j.get("prob",{}))>15)
def hilo(p,tr):
    for t,k in tr:
        f=lote.OUT/f"{t}-{p}-{k}.json"
        if f.exists(): continue
        for i in range(2):
            t0=time.time()
            try: x=lote.llama(p,armar(t))
            except Exception as e: x="ERR "+repr(e)[:200]
            j=parse(x); o=ok(t,j)
            print(time.strftime("%H:%M:%S"),p,t,k,"ok" if o else "FALLA "+x[-160:].replace("\n"," "),f"{time.time()-t0:.0f}s",flush=True)
            if o: f.write_text(json.dumps(j,ensure_ascii=False),encoding="utf-8"); break
            time.sleep(20)
if __name__=="__main__":
    H=[]
    for p,c in {"codex":3,"gemini":2,"nvidia":2}.items():
        tr=[(t,k) for k in range(c) for t in ("bt1","o1","o2","bt2")]
        for x in ([tr[i::3] for i in range(3)] if p=="codex" else [tr[i::2] for i in range(2)]): h=threading.Thread(target=hilo,args=(p,x)); h.start(); H.append(h)
    [h.join() for h in H]; print("FIN")
