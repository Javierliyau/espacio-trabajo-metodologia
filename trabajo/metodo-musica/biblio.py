import re,json,urllib.request,urllib.parse,html
extra={'Catherine Hamilton':'10.1016/j.system.2024.103350','Pricilla Karen Murphy':'10.1037/a0015576','Elizabeth Hellmuth Margulis':'10.1073/pnas.2110406119'}
out=[]
for l in open('refs.txt',encoding='utf8'):
    l=l.strip()
    if not l: continue
    d=next((v for k,v in extra.items() if l.startswith(k)),None)
    if not d:
        m=re.search(r'(10\.\d{4,5}/\S+)$',l); d=m.group(1) if m else None
    if not d: print('SIN DOI',l); continue
    u='https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')
    try: j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=40).read())['message']
    except Exception as e: print('ERR',d,e); continue
    au=[a.get('family') or a.get('name','') for a in j.get('author',[])]
    a=au[0] if len(au)==1 else ' y '.join(au) if len(au)==2 else au[0]+' y otros'
    ys=[j[k]['date-parts'][0][0] for k in('published-print','published-online','issued') if k in j]
    t=html.unescape(re.sub('<[^>]+>','',j['title'][0])); t=re.sub(r'\s+',' ',t)
    if t.isupper(): t=t.capitalize()
    c=html.unescape((j.get('container-title') or [''])[0])
    out.append((a,min(ys) if 0 else ys[0],t,c,d))
out.sort(key=lambda x:x[0])
open('biblio.md','w',encoding='utf8',newline='\n').write('\n'.join(f'- {a} ({y}). {t}. *{c}*. [{d}](https://doi.org/{d})' for a,y,t,c,d in out)+'\n')
print(len(out))
for a,y,t,c,d in out: print(a,y,'|',c[:40],'|',d)
