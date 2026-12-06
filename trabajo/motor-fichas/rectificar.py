"""Endereza las fotos de la tarjeta (perspectiva) a 2000x1250 px."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
U="C:/Users/javie/.claude/uploads/a6d89900-10a3-47f3-ad2f-12a70b6ea6c6/"
W,H=2000,1250
def coeffs(src,dst):
    # PIL perspective: maps output (dst) coords -> input (src)
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]);B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
for f,out in [("3bd918ac-image.jpg","frente"),("3b4fd6e4-image.jpg","reverso")]:
    im=Image.open(U+f).convert('RGB')
    hsv=np.asarray(im.convert('HSV')).astype(float)/255
    m=(hsv[...,1]<0.14)&(hsv[...,2]>0.62)
    m=ndi.binary_closing(m,iterations=8); m=ndi.binary_opening(m,iterations=4)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); k=np.argmax(sz)+1
    card=ndi.binary_fill_holes(lab==k)
    ys,xs=np.nonzero(card)
    tl=(xs[np.argmin(xs+ys)],ys[np.argmin(xs+ys)]); br=(xs[np.argmax(xs+ys)],ys[np.argmax(xs+ys)])
    tr=(xs[np.argmax(xs-ys)],ys[np.argmax(xs-ys)]); bl=(xs[np.argmax(ys-xs)],ys[np.argmax(ys-xs)])
    print(out,'esquinas',tl,tr,br,bl)
    c=coeffs([tl,tr,br,bl],[(0,0),(W,0),(W,H),(0,H)])
    r=im.transform((W,H),Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    r.save(f'recortes/rect_{out}.png')
