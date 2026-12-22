import sys,re,glob
base,w=sys.argv[1],int(sys.argv[2])
for k in sys.argv[3:]:
    s=open(glob.glob(base+'/txt/*'+k+'.txt')[0],encoding='utf-8').read()
    s=re.sub(r'Cite as:.*?\[DD Month YYYY\]\.','',' '.join(s.split()))
    s=re.sub(r'MIT OpenCourseWare.{0,200}?terms\.?','',s)
    print('=====',k)
    i=re.search(r'DO NOT WRITE.*?Total\s*__/\d+',s); s=s[i.end():] if i else s
    ms=[m.start() for m in re.finditer(r'(?<![\w(.$])[1-7]\. (?=[A-Z])|\([a-j]\) |\b[a-h]\. (?=[A-Z])',s)]
    for a,b in zip(ms,ms[1:]+[len(s)]):
        print('>',s[a:min(b,a+w)])
