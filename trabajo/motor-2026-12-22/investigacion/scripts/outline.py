import sys,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
item=re.compile(r'^\s*(\(?[0-9a-z]{1,2}[.)]|\([ivx]+\)|Problem|Question)\s')
out=[];keep=0;seen=set()
for l in t.split('\n'):
    s=l.strip()
    if item.match(l) or re.search(r'\(\d+\s*(points?|pts)',l): keep=2
    if keep and len(re.findall('[A-Za-z]',s))>8:
        k=s[:80]
        if k not in seen: seen.add(k);out.append(s[:100])
        keep-=1
    elif item.match(l): out.append(s[:100])
print('\n'.join(out)[int(sys.argv[2]):int(sys.argv[2])+5600])
