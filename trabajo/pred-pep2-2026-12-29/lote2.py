import lote, sys, json, re, time, threading
def armar2(t):
    p1=t.startswith("s1"); it=lote.P1 if p1 else lote.P2
    ctx=lote.rd("ficha_pep1.md" if p1 else "ficha_pep2.md")+(lote.rd("senal_ayudante.md") if t=="s1b" else "")
    return ctx+"\n# Tarea\nSimula 12 versiones distintas y realistas de "+("esa primera prueba" if p1 else "la PEP 2")+" (80 minutos, 4 o 5 ejercicios cada una), como las escribiría este profesor. No repitas la misma prueba 12 veces: la variedad entre versiones debe reflejar tu incertidumbre real. Para cada versión lista SOLO las claves de lo que lleva puntaje propio (normalmente 4 a 7 claves, contando el caso usado si está en la lista).\nClaves:\n"+"\n".join(f"- {k}: {v}" for k,v in it.items())+'\n\nResponde SOLO JSON: {"prob": {}, "pruebas": [[claves de la versión 1], ... 12 listas]}'
def hilo(prov,tr):
    for t,k in tr:
        f=lote.OUT/f"{t}-{prov}-{k}.json"
        if f.exists(): continue
        for i in range(2):
            t0=time.time()
            try: x=lote.llama(prov,armar2(t))
            except Exception as e: x="ERR "+repr(e)[:200]
            j=lote.parse(x); ok=bool(j and len(j.get("pruebas",[]))>=6)
            print(time.strftime("%H:%M:%S"),prov,t,k,"ok" if ok else "FALLA "+x[-140:].replace("\n"," "),f"{time.time()-t0:.0f}s",flush=True)
            if ok:
                n=len(j["pruebas"]); K=lote.P1 if t.startswith("s1") else lote.P2; j["prob"]={c:sum(c in q for q in j["pruebas"])/n for c in K}
                f.write_text(json.dumps(j,ensure_ascii=False),encoding="utf-8"); break
            time.sleep(20)
if __name__=="__main__":
    H=[]
    for p,c in {"codex":3,"gemini":1,"nvidia":1,"openrouter":1}.items():
        tr=[(t,k) for k in range(c) for t in ("s1a","s1b","s2")]
        for x in ([tr[0::3],tr[1::3],tr[2::3]] if p=="codex" else [tr]): h=threading.Thread(target=hilo,args=(p,x)); h.start(); H.append(h)
    [h.join() for h in H]; print("FIN")
