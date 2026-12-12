import sys,re
t=open(sys.argv[1],encoding='utf-8').read().split('\f')
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,p in enumerate(t[a-1:b],a):
    if 'Contenido:' in p[:400]: continue
    L=[]
    for l in p.split('\n'):
        l=re.sub(r'\s+',' ',l).strip()
        l=re.sub(r"´([aeiou])",lambda m:{'a':'á','e':'é','i':'í','o':'ó','u':'ú'}[m[1]],l).replace('´ı','í').replace('o´','ó').replace('u´','ú').replace('n˜','ñ')
        if not l or 'Mundaca C' in l or l.startswith('final_pag') : continue
        if len(re.findall('[A-Za-zá-ú]{3,}',l))<2: continue
        L.append(l)
    print(f'[{i}]',' / '.join(L)[:int(sys.argv[4]) if len(sys.argv)>4 else 600])
