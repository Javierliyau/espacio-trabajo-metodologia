"""Segunda pasada: corte guiado por plantillas (tus propias letras ya curadas)."""
import numpy as np, json, os, glob
from PIL import Image
from scipy import ndimage as ndi
from collections import Counter, defaultdict
from extraer import tinta, componentes, ancho_previo, T, P0, LINE
FW=96; R0,R1=int(LINE-1.0*P0),int(LINE+0.5*P0)
def feat_cols(sub):
    h,w=sub.shape; c=np.zeros((R1-R0,FW))
    if w>FW: off=(w-FW)//2; sub=sub[:,off:off+FW]; w=FW
    x=(FW-w)//2; c[:,x:x+w]=sub
    f=ndi.gaussian_filter(c,3)[::3,::3].ravel(); n=np.linalg.norm(f)
    return f/n if n>0 else f
# plantillas
PL=json.load(open('glifos/plantillas.json',encoding='utf-8')); TF=defaultdict(list)
for b in PL:
    g=np.asarray(Image.open('plantillas/'+b['f']+'.png')).astype(float)/255
    canvas=np.zeros((R1-R0,g.shape[1])); top=LINE-b['base']-R0
    y0=max(0,top); gy=y0-top; h=min(canvas.shape[0]-y0,g.shape[0]-gy)
    if h>0: canvas[y0:y0+h]=g[gy:gy+h]
    TF[b['ch']].append(feat_cols(canvas))
TF={k:np.array(v) for k,v in TF.items()}
WMED=defaultdict(list)
for b in PL: WMED[b['ch']].append(b['w'])
def ancho_esp(ch,esc):
    if ch in WMED and len(WMED[ch])>=2: return float(np.median(WMED[ch]))
    return ancho_previo(ch)*esc

def corte(A,proj,x0,x1,chars,ST=2):
    n=len(chars); W=x1-x0
    pri=np.array([ancho_previo(c) for c in chars]); esc=W/pri.sum()
    E=[ancho_esp(c,esc) for c in chars]
    # reescala esperados para que sumen W
    s=W/sum(E); E=[e*s for e in E]
    cost=proj[x0:x1+1]/(proj[x0:x1+1].max()+1e-6)
    pos=list(range(0,W,ST))+[W]; P=len(pos); INF=1e18
    best=np.full((n+1,P),INF); prv=np.zeros((n+1,P),int); best[0,0]=0
    cache={}
    def fs(a,b):
        k=(a,b)
        if k not in cache: cache[k]=feat_cols(A[R0:R1,x0+a:x0+b])
        return cache[k]
    for k in range(1,n+1):
        ch=chars[k-1]; e=E[k-1]
        for j in range(1,P):
            if k==n and j!=P-1: continue
            if k<n and j==P-1: continue
            xb=pos[j]; cc=0 if k==n else 1.2*cost[xb]
            for i in range(j-1,-1,-1):
                xa=pos[i]; w=xb-xa
                if w>2.0*e+4: break
                if w<0.4*e: continue
                if best[k-1,i]>=INF: continue
                wp=((w-e)/e)**2
                if ch in TF:
                    sim=float((TF[ch]@fs(xa,xb)).max()); sc=(1-sim)*3+0.3*wp
                else: sc=0.9+0.6*wp
                v=best[k-1,i]+sc+cc
                if v<best[k,j]: best[k,j]=v; prv[k,j]=i
    if best[n,P-1]>=INF: return None
    cuts=[P-1]; j=P-1
    for k in range(n,0,-1): j=prv[k,j]; cuts.append(j)
    return [x0+pos[c] for c in cuts[::-1]]

def main():
    for f in glob.glob('glifos/*.png'): os.remove(f)
    banco=[]; ok=mal=0
    for lado,lineas in T.items():
        for i,texto in lineas.items():
            band=np.asarray(Image.open(f'bandas/{lado}_{int(i):02d}.png').convert('RGB'))
            alpha,red=tinta(band); cs,lab=componentes(alpha)
            keep=np.isin(lab,[c[4] for c in cs]); A=alpha*ndi.binary_dilation(keep,iterations=2)
            proj=A[int(LINE-0.6*P0):int(LINE+0.05*P0)].sum(0)
            iv=[]
            for x0,x1,*_ in cs:
                if iv and x0<=iv[-1][1]+1: iv[-1][1]=max(iv[-1][1],x1)
                else: iv.append([x0,x1])
            palabras=[w for w in texto.split(' ') if w]; nsp=len(palabras)-1
            if len(iv)<len(palabras): mal+=len(palabras); continue
            gaps=[iv[j+1][0]-iv[j][1] for j in range(len(iv)-1)]
            cortes=sorted(np.argsort(gaps)[::-1][:nsp]); grupos=[]; s=0
            for c in cortes: grupos.append(iv[s:c+1]); s=c+1
            grupos.append(iv[s:])
            for w,g in zip(palabras,grupos):
                x0,x1=g[0][0],g[-1][1]
                unidad=(x1-x0)/sum(ancho_previo(c) for c in w)/P0
                if not (0.15<unidad<0.9): mal+=1; continue
                cuts=corte(A,proj,x0,x1,w)
                if cuts is None: mal+=1; continue
                ok+=1
                for ch,a,b in zip(w,cuts[:-1],cuts[1:]):
                    if ch=='¤': continue
                    sub=A[:,a:b]; ys=np.nonzero(sub.sum(1)>0.3)[0]
                    if len(ys)==0: continue
                    y0,y1=ys[0],ys[-1]+1; g_=sub[y0:y1]
                    sim=float((TF[ch]@feat_cols(A[R0:R1,a:b])).max()) if ch in TF else None
                    es_rojo=bool(red[y0:y1,a:b][g_>0.5].mean()>0.5) if (g_>0.5).any() else False
                    nombre=f'{lado}_{int(i):02d}_{a:04d}'
                    Image.fromarray((g_*255).astype('uint8')).save(f'glifos/{nombre}.png')
                    banco.append({'ch':ch,'f':nombre,'base':int(LINE-y0),'w':int(b-a),'h':int(y1-y0),'rojo':es_rojo,'palabra':w,'sim':sim})
    json.dump(banco,open('glifos/banco.json','w',encoding='utf-8'),ensure_ascii=False)
    print('palabras ok',ok,'mal',mal,'glifos',len(banco))
if __name__=="__main__": main()
