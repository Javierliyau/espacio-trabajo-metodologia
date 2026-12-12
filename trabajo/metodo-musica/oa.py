# Busca en OpenAlex y guarda resumen. uso: oa.py <salida.md> <n> "consulta" ["consulta"...]
import urllib.request,json,urllib.parse,sys,time
def g(u):
    for k in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=40))
        except Exception as e: err=e; time.sleep(2)
    return {"results":[],"err":str(err)}
def ab(x):
    i=x.get("abstract_inverted_index") or {}
    return " ".join(k for p,k in sorted((p,k) for k,v in i.items() for p in v))
out=open(sys.argv[1],"a",encoding="utf8"); n=int(sys.argv[2])
for q in sys.argv[3:]:
    r=g(f"https://api.openalex.org/works?per-page={n}&search="+urllib.parse.quote(q))
    out.write(f"\n# Q: {q} {r.get('err','')}\n"); print("\n# Q:",q,r.get('err',''))
    for w in r["results"]:
        s=((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        a=", ".join(z["author"]["display_name"] for z in w["authorships"][:4])
        oa=(w.get("open_access") or {}).get("oa_url")
        h=f"- {a} ({w['publication_year']}) {w['title']} · {s} · {w['doi']} · citas {w['cited_by_count']} · OA {oa}"
        out.write(h+"\n  "+ab(w)+"\n")
        print(f"- {a[:60]} ({w['publication_year']}) {(w['title'] or '')[:130]} · {s} · {(w['doi'] or '')[16:]} · c{w['cited_by_count']} · {'OA' if oa else '-'} · ab{len(ab(w))}")
