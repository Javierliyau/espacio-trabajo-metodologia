import sys, numpy as np
from PIL import Image
for path in sys.argv[1:]:
    im = Image.open(path).convert('RGB'); a = np.asarray(im).astype(float)
    print(path[-14:], im.size)
    hsv = np.asarray(im.convert('HSV')).astype(float)
    H,S,V = hsv[...,0]*360/255, hsv[...,1]/255, hsv[...,2]/255
    # card region: bright & low sat
    paper = (V>0.80)&(S<0.10)
    rows = paper.mean(1); cols = paper.mean(0)
    ys = np.where(rows>0.5)[0]; xs = np.where(cols>0.3)[0]
    y0,y1,x0,x1 = ys.min(),ys.max(),xs.min(),xs.max()
    print(' card bbox', x0,y0,x1,y1, 'ratio', (x1-x0)/(y1-y0))
    c = (slice(y0,y1), slice(x0,x1))
    A=a[c]; h,s,v=H[c],S[c],V[c]
    def med(m,name):
        if m.sum()==0: print(' ',name,'none'); return
        print(f'  {name:12s} n={m.sum():7d} rgb={np.median(A[m],0).astype(int)} p25={np.percentile(A[m],25,0).astype(int)}')
    med(paper[c],'papel')
    ink_b = (h>200)&(h<250)&(s>0.45)&(v<0.75)
    line = (h>195)&(h<235)&(s>0.12)&(s<0.45)&(v>0.70)
    red = ((h<15)|(h>340))&(s>0.45)&(v>0.45)
    med(ink_b,'tinta azul'); med(line,'renglon'); med(red,'tinta roja')
    # ruled line rows (central columns to avoid curl)
    mid = line[:, int(line.shape[1]*0.45):int(line.shape[1]*0.55)]
    prof = mid.mean(1)
    pk=[i for i in range(1,len(prof)-1) if prof[i]>0.25 and prof[i]>=prof[i-1] and prof[i]>=prof[i+1]]
    # merge close
    m=[];
    for p in pk:
        if m and p-m[-1][-1]<8: m[-1].append(p)
        else: m.append([p])
    L=[int(np.mean(g)) for g in m]
    print('  renglones (y rel):', L)
    print('  espaciado:', np.diff(L))
