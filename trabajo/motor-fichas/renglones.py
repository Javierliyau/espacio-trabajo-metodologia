"""Detecta los renglones (curvos) en la foto original y endereza cada banda de texto."""
import numpy as np, json, sys
from PIL import Image
from scipy import ndimage as ndi
from scipy.signal import find_peaks
U="C:/Users/javie/.claude/uploads/a6d89900-10a3-47f3-ad2f-12a70b6ea6c6/"
FOTOS={"frente":"3bd918ac-image.jpg","reverso":"3b4fd6e4-image.jpg"}
P0=60  # pitch de salida (px por renglon) en las bandas enderezadas

def polilineas(a):
    R,G,B=[a[...,i] for i in range(3)]
    line=((B-R>25)&(R>90)&(G>120)).astype(float)
    H,W=line.shape; xs=list(range(80,W-80,30)); peaks={}
    for x in xs:
        prof=ndi.gaussian_filter1d(line[:,x-25:x+25].mean(1),1.5)
        pk,_=find_peaks(prof,height=0.18,distance=28)
        peaks[x]=pk
    # semillas en la columna central
    xc=xs[len(xs)//2]; lines=[]
    for y0 in peaks[xc]:
        pts={xc:float(y0)}
        for direction in (1,-1):
            y=float(y0); slope=0.0; x=xc; miss=0
            idx=xs.index(xc)
            while 0<=idx+direction<len(xs):
                idx+=direction; x=xs[idx]; pred=y+slope*30*direction
                pk=peaks[x]
                if len(pk):
                    j=np.argmin(abs(pk-pred))
                    if abs(pk[j]-pred)<10:
                        ny=float(pk[j]); slope=0.7*slope+0.3*((ny-y)/(30*direction))*1; y=ny; pts[x]=y; miss=0; continue
                miss+=1; y=pred
                if miss>6: break
        if len(pts)>15: lines.append(pts)
    # a polilinea densa
    out=[]
    for pts in lines:
        k=sorted(pts); ys=np.array([pts[i] for i in k])
        ys=ndi.median_filter(ys,5)
        out.append((np.array(k),ys))
    out.sort(key=lambda t:np.median(t[1]))
    # quitar duplicados
    dedup=[]
    for t in out:
        if dedup and abs(np.median(t[1])-np.median(dedup[-1][1]))<20: continue
        dedup.append(t)
    return dedup

if __name__=="__main__":
    meta={}
    for nombre,f in FOTOS.items():
        im=Image.open(U+f).convert('RGB'); a=np.asarray(im).astype(float); H,W=a.shape[:2]
        L=polilineas(a)
        X=np.arange(W)
        Ys=[np.interp(X,k,ys) for k,ys in L]
        spans=[(int(k.min()),int(k.max())) for k,_ in L]
        print(nombre,len(L),'renglones; medianas',[int(np.median(y)) for y in Ys])
        # bandas: texto sobre el renglon i (entre i-1 e i)
        bandas=[]
        for i in range(len(Ys)):
            p=(Ys[i]-Ys[i-1]) if i>0 else (Ys[1]-Ys[0])
            p=ndi.uniform_filter1d(p,101)
            v=np.arange(-int(1.35*P0),int(0.65*P0))  # filas relativas al renglon
            yy=Ys[i][None,:]+v[:,None]*(p[None,:]/P0)
            xx=np.broadcast_to(X[None,:],yy.shape)
            band=np.stack([ndi.map_coordinates(a[...,c],[yy,xx],order=1,mode='nearest') for c in range(3)],-1)
            Image.fromarray(band.clip(0,255).astype('uint8')).save(f'bandas/{nombre}_{i:02d}.png')
            bandas.append({'i':i,'y_med':float(np.median(Ys[i])),'x0':spans[i][0],'x1':spans[i][1],'pitch':float(np.median(p))})
        meta[nombre]=bandas
    json.dump(meta,open('bandas/meta.json','w'),indent=1)
