import sys,re
# print question side: chunks at part markers, truncated
for f in sys.argv[1:]:
    s=' '.join(open(f,encoding='utf-8').read().split()); print('=====',f[-11:])
    cut=re.search(r'Solutions: |Solutions \(',s)
    ms=[m.start() for m in re.finditer(r'Problem \d|(?<![\d(.])[1-6]\. ?\(\d+ (?:points|pts)|\([a-f]\) ',s)]
    for a,b in zip(ms,ms[1:]+[len(s)]):
        print('>',s[a:min(b,a+120)])
