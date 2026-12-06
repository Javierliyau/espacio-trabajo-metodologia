"""Control de calidad automatico del banco de glifos."""
import json, numpy as np
from PIL import Image
from collections import defaultdict
P0=60
B=json.load(open('glifos/banco.json',encoding='utf-8'))
XH=set("acemnorsuvwxz"); ASC=set("bdfhklt"); DESC=set("gjpqy")
def carga(b):
    g=np.asarray(Image.open('glifos/'+b['f']+'.png')).astype(float)/255
    return g
def norm(g,b):
    # caja fija relativa a la linea base: x centrado, y de -1.0P a +0.5P
    H=int(1.5*P0); W=int(1.2*P0); out=np.zeros((H,W))
    top=int(P0-b['base']); x=(W-g.shape[1])//2
    ys,xs=max(0,top),max(0,x)
    gy0=ys-top; gx0=xs-x
    h=min(H-ys,g.shape[0]-gy0); w=min(W-xs,g.shape[1]-gx0)
    if h>0 and w>0: out[ys:ys+h,xs:xs+w]=g[gy0:gy0+h,gx0:gx0+w]
    from scipy import ndimage as ndi
    return ndi.gaussian_filter(out,3)
por=defaultdict(list)
for b in B: por[b['ch']].append(b)
bueno=[]; razones=defaultdict(int)
for ch,L in por.items():
    ok=[]
    for b in L:
        g=carga(b); arriba=b['base']/P0; abajo=(b['h']-b['base'])/P0
        ink=g.sum()
        if ink<25: razones['poca tinta']+=1; continue
        if ch in XH and (arriba>0.62 or abajo>0.18): razones['x-alto']+=1; continue
        if ch in ASC and arriba<0.6: razones['sin asc']+=1; continue
        if ch in DESC and abajo<0.2: razones['sin desc']+=1; continue
        if ch in XH|ASC and abajo>0.25: razones['desc raro']+=1; continue
        if ch.isalpha() and ch.islower() and arriba<0.22: razones['bajo']+=1; continue
        ok.append(b)
    if len(ok)>=3:
        V=[norm(carga(b),b).ravel() for b in ok]; V=[v/ (np.linalg.norm(v)+1e-9) for v in V]
        S=np.array([[a@c for c in V] for a in V]); sc=(S.sum(1)-1)/(len(V)-1)
        med=np.median(sc); ws=np.array([b['w'] for b in ok]); mw=np.median(ws)
        keep=[]
        for b,s,w in zip(ok,sc,ws):
            if s<med-0.12: razones['forma']+=1; continue
            if not (0.6*mw<w<1.55*mw): razones['ancho']+=1; continue
            b['score']=float(s); keep.append(b)
        ok=keep
    bueno+=ok
json.dump(bueno,open('glifos/banco_ok.json','w',encoding='utf-8'),ensure_ascii=False)
print('quedan',len(bueno),'de',len(B),dict(razones))
from collections import Counter
print(sorted(Counter(b['ch'] for b in bueno).items(),key=lambda t:t[1]))
