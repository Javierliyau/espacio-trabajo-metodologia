# texto completo abierto: uso ft.py salida.txt doi  (Europe PMC XML)
import sys,re,json,urllib.request,urllib.parse
out,doi=sys.argv[1],sys.argv[2]
def g(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}); return urllib.request.urlopen(r,timeout=40).read().decode('utf8','replace')
j=json.loads(g('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&query='+urllib.parse.quote(f'DOI:"{doi}"')))
rs=j['resultList']['result']
if not rs: print(doi,'sin registro'); sys.exit()
p=rs[0].get('pmcid'); print(doi,p,rs[0].get('title','')[:90])
if not p: sys.exit()
try:
    x=g(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/fullTextXML')
except Exception as e: print('  error',e); sys.exit()
x=re.sub(r'<ref-list.*?</ref-list>','',x,flags=re.S)
x=re.sub(r'</(p|title|sec|td|tr)>','\n',x); x=re.sub(r'<[^>]+>',' ',x)
x=re.sub(r'[ \t]+',' ',x); x=re.sub(r'\n\s*\n+','\n',x)
open(out,'w',encoding='utf8').write(x); print('  ok',len(x))
