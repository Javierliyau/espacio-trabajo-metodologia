"""Separa las letras de las bandas enderezadas y las etiqueta con la transcripcion.
Corte de palabras pegadas: programacion dinamica (tinta en la columna + ancho esperado)."""
import numpy as np, json, os, glob
from PIL import Image
from scipy import ndimage as ndi
from collections import Counter
P0=60; LINE=int(1.35*P0)
T=json.load(open('transcripcion.json',encoding='utf-8'))
ANGOSTA=set("il.,:;'()!1|·tfrj¡")
ANCHA=set("mwMW%")
import os as _os
_W={}
if _os.path.exists('glifos/anchos.json'): _W=json.load(open('glifos/anchos.json',encoding='utf-8'))
def ancho_previo(ch):
    if ch in _W: return _W[ch]
    if ch in ANCHA: return 1.55
    if ch in ANGOSTA: return 0.45 if ch in ".,:;'·|!¡" else 0.62
    if ch.isupper() or ch.isdigit(): return 1.1
    return 1.0

def tinta(band):
    a=band.astype(float); R,G,B=a[...,0],a[...,1],a[...,2]
    M=np.minimum(R,G)
    bg=ndi.maximum_filter(M,size=(31,61)); bg=ndi.uniform_filter(bg,31)
    dark=np.clip((bg-M-70)/np.maximum(bg-65-70,20),0,1)
    dark[ndi.minimum_filter(bg,size=(1,81))<165]=0
    m=dark>0.15
    hor=ndi.binary_opening(m,structure=np.ones((1,45)))
    thick=ndi.binary_opening(m,structure=np.ones((7,1)))
    cruce=ndi.binary_dilation(thick,structure=np.ones((3,3)))
    sr=ndi.binary_dilation(hor&~cruce,structure=np.ones((3,1)))
    dark=dark*(~sr)
    return dark,(R-G>45)

def componentes(alpha):
    lab,n=ndi.label(alpha>0.32,structure=np.ones((3,3)))
    cs=[]
    for k,sl in enumerate(ndi.find_objects(lab),1):
        if sl is None: continue
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop
        if (lab[sl]==k).sum()<10: continue
        if y1<LINE-0.55*P0 or y0>LINE+0.08*P0: continue
        cs.append((x0,x1,y0,y1,k))
    return sorted(cs),lab

def corte_dp(proj,x0,x1,chars):
    """divide [x0,x1) en len(chars) tramos; costo = tinta en el corte + desvio de ancho."""
    n=len(chars); W=x1-x0
    if n==1: return [x0,x1]
    pri=np.array([ancho_previo(c) for c in chars]); esc=W/pri.sum()
    cost=proj[x0:x1]/ (proj[x0:x1].max()+1e-6)
    INF=1e18; best=np.full((n+1,W+1),INF); prev=np.zeros((n+1,W+1),int); best[0,0]=0
    for k in range(1,n+1):
        e=pri[k-1]*esc
        lo=max(1,int(0.35*e)); hi=int(2.2*e)+2
        for x in range(1,W+1):
            if k<n and x>=W: continue
            if k==n and x!=W: continue
            cc=0 if k==n else 3.0*cost[x]
            for w in range(lo,min(hi,x)+1):
                b=best[k-1,x-w]
                if b>=INF: continue
                v=b+cc+((w-e)/e)**2
                if v<best[k,x]: best[k,x]=v; prev[k,x]=x-w
    if best[n,W]>=INF: return None
    cuts=[W]; x=W
    for k in range(n,0,-1): x=prev[k,x]; cuts.append(x)
    return [x0+c for c in cuts[::-1]]

def main():
    os.makedirs('glifos',exist_ok=True)
    for f in glob.glob('glifos/*.png'): os.remove(f)
    banco=[]; gl=[]; gp=[]; ok=mal=0
    for lado,lineas in T.items():
        for i,texto in lineas.items():
            band=np.asarray(Image.open(f'bandas/{lado}_{int(i):02d}.png').convert('RGB'))
            alpha,red=tinta(band); cs,lab=componentes(alpha)
            keep=np.isin(lab,[c[4] for c in cs]); A=alpha*ndi.binary_dilation(keep,iterations=2)
            proj=A[int(LINE-0.6*P0):int(LINE+0.05*P0)].sum(0)   # zona media para cortar
            # intervalos de tinta (union de componentes solapados en x)
            iv=[]
            for x0,x1,*_ in cs:
                if iv and x0<=iv[-1][1]+1: iv[-1][1]=max(iv[-1][1],x1)
                else: iv.append([x0,x1])
            palabras=[w for w in texto.split(' ') if w]; nsp=len(palabras)-1
            if len(iv)<len(palabras): mal+=len(palabras); continue
            gaps=[iv[j+1][0]-iv[j][1] for j in range(len(iv)-1)]
            cortes=sorted(np.argsort(gaps)[::-1][:nsp])
            grupos=[]; s=0
            for c in cortes: grupos.append(iv[s:c+1]); s=c+1
            grupos.append(iv[s:])
            gp+= [gaps[j]/P0 for j in cortes]
            for w,g in zip(palabras,grupos):
                x0,x1=g[0][0],g[-1][1]
                # ancho plausible?
                pri=sum(ancho_previo(c) for c in w); unidad=(x1-x0)/pri/P0
                if not (0.22<unidad<0.75): mal+=1; continue
                cuts=corte_dp(proj,x0,x1,w)
                if cuts is None: mal+=1; continue
                ok+=1
                for ch,a,b in zip(w,cuts[:-1],cuts[1:]):
                    if ch=='¤': continue
                    sub=A[:,a:b]; ys=np.nonzero(sub.sum(1)>0.3)[0]
                    if len(ys)==0: continue
                    y0,y1=ys[0],ys[-1]+1
                    g_=sub[y0:y1]
                    es_rojo=bool(red[y0:y1,a:b][g_>0.5].mean()>0.5) if (g_>0.5).any() else False
                    nombre=f'{lado}_{int(i):02d}_{a:04d}'
                    Image.fromarray((g_*255).astype('uint8')).save(f'glifos/{nombre}.png')
                    banco.append({'ch':ch,'f':nombre,'base':int(LINE-y0),'w':int(b-a),'h':int(y1-y0),'rojo':es_rojo,'palabra':w})
    json.dump(banco,open('glifos/banco.json','w',encoding='utf-8'),ensure_ascii=False)
    cnt=Counter(b['ch'] for b in banco)
    print('palabras ok',ok,'mal',mal,'glifos',len(banco))
    print('gap palabra (xP) p10/50/90',np.percentile(gp,[10,50,90]).round(3))
    print(''.join(sorted(cnt)))
    print(sorted(cnt.items(),key=lambda t:t[1])[:30])

if __name__=="__main__": main()
