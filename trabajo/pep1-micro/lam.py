import sys,re
f=sys.argv[1]; ns=[int(x) for x in sys.argv[2].split(',')]; mx=int(sys.argv[3])
ps=open(f,encoding='utf-8',errors='replace').read().split('\f')
for n in ns:
    t=' '.join(l.strip() for l in ps[n-1].splitlines() if l.strip())
    t=re.sub(r'(\w)[´`˜]\s?',r'\1',t); t=re.sub(r'\S*(png|epagn|fina)\S*','',t)
    print(f'[{n}]',re.sub(r'\s+',' ',t)[:mx])
