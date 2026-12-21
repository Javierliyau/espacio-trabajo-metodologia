import re,sys,unicodedata
src,txt=sys.argv[1],sys.argv[2]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if c.isalpha() or c==' ')
    return re.sub(r'\s+',' ',s).strip()
T=open(txt,encoding='utf-8').read()
T=re.sub(r'=== p\. \d+ ===','',T)
T=re.sub(r'\d+','',T); NT=norm(T).replace(' ','')
for f in sys.argv[3:]:
    h=open(f"{src}/{f}",encoding='utf-8').read()
    h=re.sub(r'<div class="caja[^"]*">.*?</div>','',h,flags=re.S)
    for p in re.findall(r'<p>(.*?)</p>',h,flags=re.S):
        p=re.sub(r'<span class="(pag|marca)">.*?</span>','',p); p=re.sub(r'<[^>]+>','',p)
        for seg in re.split(r'\[…\]',p):
            n=norm(seg).replace(' ','')
            if len(n)<15 or n in NT: continue
            w=norm(seg).split(); lo=0
            # find longest matching prefix in words
            for k in range(1,len(w)+1):
                if ''.join(w[:k]) in NT: lo=k
                else: break
            print(f"{f} ROMPE tras: ...{' '.join(w[max(0,lo-4):lo])} | >> {' '.join(w[lo:lo+6])}")
