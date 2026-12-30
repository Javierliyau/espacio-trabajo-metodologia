import json,urllib.request,concurrent.futures as cf,sys
def g(a):
    ind,y=a
    try:
        r=urllib.request.Request(f'https://mindicador.cl/api/{ind}/{y}',headers={'User-Agent':'Mozilla/5.0'})
        return ind,[(x['fecha'][:10],x['valor']) for x in json.load(urllib.request.urlopen(r,timeout=20))['serie']]
    except Exception as e: return ind,[('err',str(e)[:60])]
out={}
with cf.ThreadPoolExecutor(8) as ex:
    for ind,s in ex.map(g,[(i,y) for i in('tasa_desempleo','ipc') for y in range(2009,2027)]): out.setdefault(ind,[]).extend(s)
for i,s in out.items():
    s=sorted(set(map(tuple,s))); json.dump(s,open(i+'.json','w')); print(i,len(s),s[:14],s[-8:])
