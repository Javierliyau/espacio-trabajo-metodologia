import sys,re,html,urllib.request
out,u=sys.argv[1],sys.argv[2]
r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64)','Accept':'text/html'})
try: x=urllib.request.urlopen(r,timeout=25).read().decode('utf8','replace')
except Exception as e: print(u,'error',e); sys.exit()
x=re.sub(r'<(script|style|svg|nav|footer)[\s\S]*?</\1>',' ',x)
i=x.find('id="article-body"'); 
m=re.search(r'<(article|main)[\s\S]*</\1>',x); x=m.group(0) if m else x
x=re.sub(r'</(p|h\d|li|div|tr)>','\n',x); x=html.unescape(re.sub(r'<[^>]+>',' ',x))
x=re.sub(r'[ \t\xa0]+',' ',x); x=re.sub(r'\n\s*\n+','\n',x)
open(out,'w',encoding='utf8').write(x); print(u[:80],len(x))
