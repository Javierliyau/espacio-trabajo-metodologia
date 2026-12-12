# uso: doi.py salida.md N doi...  -> ficha con resumen (OpenAlex, luego Semantic Scholar, luego Europe PMC)
import urllib.request,json,urllib.parse,sys,time
def g(u):
    for k in range(2):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=40))
        except Exception as e: err=str(e); time.sleep(2)
    return {"err":err}
def ab(x):
    i=x.get("abstract_inverted_index") or {}
    return " ".join(k for p,k in sorted((p,k) for k,v in i.items() for p in v))
out=open(sys.argv[1],"a",encoding="utf8"); N=int(sys.argv[2])
for d in sys.argv[3:]:
    w=g("https://api.openalex.org/works/doi:"+d); a=ab(w); src="OA"
    if not a:
        s=g("https://api.semanticscholar.org/graph/v1/paper/DOI:"+d+"?fields=title,abstract,tldr"); a=s.get("abstract") or ""; src="S2"
        if not a:
            e=g("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=DOI:%22"+urllib.parse.quote(d)+"%22"); r=(e.get("resultList") or {}).get("result") or []
            a=(r[0].get("abstractText") if r else "") or ""; src="EPMC"
        if not a and s.get("tldr"): a="[tldr] "+s["tldr"]["text"]; src="S2"
    j=((w.get("primary_location") or {}).get("source") or {}).get("display_name")
    h=f"- {', '.join(z['author']['display_name'] for z in w.get('authorships',[])[:5])} ({w.get('publication_year')}) {w.get('title')} · {j} · {d} · citas {w.get('cited_by_count')} · {src} {w.get('err','')} · {(w.get('open_access') or {}).get('oa_url')}"
    out.write(h+"\n  "+a+"\n"); print(h[:270]); print("   ",a[:N] if N>0 else "...")
