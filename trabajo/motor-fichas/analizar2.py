import sys, numpy as np
from PIL import Image
U="C:/Users/javie/.claude/uploads/a6d89900-10a3-47f3-ad2f-12a70b6ea6c6/"
for f,(x0,x1,y0,y1) in [("3bd918ac-image.jpg",(1000,1150,150,1450)),("3b4fd6e4-image.jpg",(1000,1150,250,1450))]:
    im=Image.open(U+f).convert('RGB'); print(f, im.size)
    hsv=np.asarray(im.convert('HSV')).astype(float)
    H,S,V=hsv[...,0]*360/255,hsv[...,1]/255,hsv[...,2]/255
    sl=(slice(y0,y1),slice(x0,x1))
    line=(H[sl]>195)&(H[sl]<240)&(S[sl]>0.10)&(V[sl]>0.55)
    paper=(S[sl]<0.10)&(V[sl]>0.75)
    p=line.mean(1); pp=paper.mean(1)
    # card edges: where paper fraction jumps
    ed=[y0+i for i in range(len(pp)) if pp[i]>0.5]
    print(' paper rows from',ed[0],'to',ed[-1])
    pk=[]
    for i in range(2,len(p)-2):
        if p[i]>0.35 and p[i]==max(p[i-2:i+3]): pk.append(y0+i)
    m=[]
    for q in pk:
        if m and q-m[-1][-1]<10: m[-1].append(q)
        else: m.append([q])
    L=[int(np.mean(g)) for g in m]; print(' lines',L); print(' diff',list(np.diff(L)))
    # line thickness: rows with p>0.35 per line
    print(' thick rows', [sum(1 for i in range(len(p)) if p[i]>0.35 and abs(y0+i-l)<8) for l in L][:8])
