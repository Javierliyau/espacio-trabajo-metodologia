def x1(p): return max(720-2*p,0)
def x2(p): return max(480-2*p,0)
g=[i/10 for i in range(1200,3601)]
p=max(g,key=lambda p:(p-120)*(x1(p)+x2(p))); print('unico',p,x1(p),x2(p),(p-120)*(x1(p)+x2(p)))
a=max(g,key=lambda p:(p-120)*x1(p)); b=max(g,key=lambda p:(p-120)*x2(p))
print('3er',a,b,x1(a),x2(b),(a-120)*x1(a)+(b-120)*x2(b),'solo g1',(a-120)*x1(a))
print('elast',2*a/x1(a),2*b/x2(b))
ec=lambda x:x*x/4
print('ET',ec(x1(p))+ec(x2(p))+(p-120)*(x1(p)+x2(p)), ec(x1(a))+ec(x2(b))+(a-120)*x1(a)+(b-120)*x2(b))
M=[[(3,3),(2,4),(1,2)],[(4,2),(1,1),(2,3)],[(2,1),(3,2),(1,4)]]
S=[[(5,4),(1,2),(2,1)],[(2,1),(3,5),(1,3)],[(1,3),(2,4),(6,2)]]
R=range(3)
for n,m in(('2026-1',M),('sim',S)):
  print(n,'EN',[(i,j) for i in R for j in R if m[i][j][0]==max(m[k][j][0] for k in R) and m[i][j][1]==max(m[i][k][1] for k in R)],
  'domA',[(i,k) for i in R for k in R if i!=k and all(m[i][j][0]<m[k][j][0] for j in R)],
  'domB',[(i,k) for i in R for k in R if i!=k and all(m[r][i][1]<m[r][k][1] for r in R)])
