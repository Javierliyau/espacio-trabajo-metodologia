from fractions import Fraction as F
import itertools
def ml(a1,b1,a2,b2,c):
    """x_i = a_i - b_i p ; costo c por unidad"""
    a1,b1,a2,b2,c=map(F,(a1,b1,a2,b2,c)); r1,r2=a1/b1,a2/b2
    pu=((a1+a2)/(b1+b2)+c)/2
    q=lambda p,a,b:max(a-b*p,F(0))
    cand={p:(p-c)*(q(p,a1,b1)+q(p,a2,b2)) for p in (pu,(r1+c)/2,(r2+c)/2)}
    p=max(cand,key=cand.get); x1,x2=q(p,a1,b1),q(p,a2,b2)
    p1,p2=(r1+c)/2,(r2+c)/2; y1,y2=q(p1,a1,b1),q(p2,a2,b2)
    ec=lambda x,b:x*x/(2*b)
    out=dict(p=p,x1=x1,x2=x2,X=x1+x2,pi=(p-c)*(x1+x2),EC=(ec(x1,b1),ec(x2,b2)),solo1=((r1+c)/2,(p1-c)*y1),
      p1=p1,y1=y1,p2=p2,y2=y2,Y=y1+y2,pi3=(p1-c)*y1+(p2-c)*y2,EC3=(ec(y1,b1),ec(y2,b2)),
      e1=b1*p1/y1,e2=b2*p2/y2,L1=(p1-c)/p1,L2=(p2-c)/p2)
    out['ET']=out['pi']+sum(out['EC']); out['ET3']=out['pi3']+sum(out['EC3'])
    out['ETc']=ec(q(c,a1,b1),b1)+ec(q(c,a2,b2),b2); out['PIE']=out['ETc']-out['ET']; out['PIE3']=out['ETc']-out['ET3']
    return out
def show(n,d):
    print('##',n)
    for k,v in d.items(): print('  ',k, tuple(float(round(x,3)) for x in v) if isinstance(v,tuple) else float(round(v,3)))
show('Rapa Nui',ml(420,1,600,2,100)); show('PEP 26-1 club',ml(720,2,480,2,120)); show('Ayudantia 2',ml(360,1,240,1,60))
show('Exclusion',ml(420,1,300,2,100)); show('Practica',ml(500,1,480,2,80))
def en(M):
    n,m=len(M),len(M[0]); return [(i,j) for i in range(n) for j in range(m) if M[i][j][0]==max(M[k][j][0] for k in range(n)) and M[i][j][1]==max(M[i][k][1] for k in range(m))]
def dom(M):
    n,m=len(M),len(M[0]); 
    r=[(i,k) for i in range(n) for k in range(n) if i!=k and all(M[i][j][0]<M[k][j][0] for j in range(m))]
    c=[(j,k) for j in range(m) for k in range(m) if j!=k and all(M[i][j][1]<M[i][k][1] for i in range(n))]
    return 'filas dominadas (por)',r,'columnas dominadas (por)',c
P=[[(3,3),(2,4),(1,2)],[(4,2),(1,1),(2,3)],[(2,1),(3,2),(1,4)]]
R=[[(6,6),(3,7),(3,5)],[(7,2),(4,4),(2,3)],[(5,1),(2,0),(1,2)]]
for n,m in (('PEP 26-1',P),('Rapa Nui 3x3',R),('Rapa sin fila 3',R[:2])): print(n,'EN',en(m),dom(m))
# arbol en forma normal: filas entrante (Entrar, No), columnas LATAM (Acomodar, Guerra)
T=[[(4,6),(-3,2)],[(0,12),(0,12)]]; print('arbol EN',en(T))
print('=====v3')
show('PEP armada',ml(480,1,720,3,80))
A=[[(4,1),(2,3),(5,2)],[(3,4),(1,2),(4,0)],[(6,5),(1,1),(3,3)]]
print('armada EN',en(A),dom(A),'sin Medio',dom([A[0],A[2]]))
# costo cuadratico x^2/2
from fractions import Fraction as F
X=F(510)/F(5,2); x1=(420-X)/2; x2=300-X; print('cuad',X,x1,x2,x1+x2,420-x1,300-x2/2,(420-x1)*x1+(300-x2/2)*x2-X*X/2)
print('dos partes',10-100/50,0.5*(500-100)*8,'H4 perdida resid',float(ml(420,1,300,2,100)['EC3'][1]),'aero',float(ml(420,1,300,2,100)['pi3']-ml(420,1,300,2,100)['pi']))
print('formula excluido',((720/3)+100)/2,'cp X',420-100+600-200)
com=[.34,.34,.32,.24,.14,.14,.12,.10,.10,.10,.09,.07,.07,.05,.05,.05,.04,.04,.03,.03,.03,.03]
des=[.48,.38,.38,.13,.11,.10,.08,.08,.04,.04]; mat=[.80,.50,.40,.35,.15,.12,.12,.10,.08,.08,.04]
for n,b in (('com',com),('des',des),('mat',mat)):
    m=sum(b)/len(b); print(n,len(b),round(sum(b),2),[round(100*(m+p)/2) for p in b])
print('puntos',5*sum(com)+10*sum(des)+20*.8,'armada',5*sum(com[:4])+10*(.48+.38)+16)
