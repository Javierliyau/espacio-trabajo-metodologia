import sys,re
s=' '.join(open(sys.argv[1],encoding='utf-8').read().split()); w=int(sys.argv[2])
ms=[m.start() for m in re.finditer(r'(?<![\w(.$])[1-9]\. (?=[A-Z])|\([a-j]\) |(?<![\w(])[a-j]\) |\b[A-Z][a-z]+ Question',s)]
for a,b in zip(ms,ms[1:]+[len(s)]): print('>',s[a:min(b,a+w)])
