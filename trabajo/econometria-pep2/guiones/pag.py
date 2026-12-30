import sys,re
t=open(sys.argv[1],encoding='utf-8',errors='replace').read().split('\f')
a,b=int(sys.argv[2]),int(sys.argv[3])
for i in range(a,b+1):
    print(f'## p{i}'); print('\n'.join(re.sub(r' {3,}','  ',l).strip() for l in t[i-1].split('\n') if l.strip()))
