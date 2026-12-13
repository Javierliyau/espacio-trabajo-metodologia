import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
a,s,g,D=.5,.2,.02,.08
ks=(s/D)**(1/(1-a)); k0=ks/2; gk=s*k0**(a-1)-D
print(ks,ks**a,k0,gk,g+gk,g+a*gk,k0**a/ks**a-1)
dt=.05; T=np.arange(0,100,dt); k=[k0]
for _ in T[1:]: k.append(k[-1]+dt*(s*k[-1]**a-D*k[-1]))
k=np.array(k); ly=g*T+a*np.log(k); gy=g+a*(s*k**(a-1)-D); t0=np.array([-25,0])
az,ro='#1f4e9e','#c0392b'
f,(A,B)=plt.subplots(1,2,figsize=(11,4.3))
tt=np.array([-25,100]); A.plot(tt,g*tt+a*np.log(ks),'--',color=az,lw=1.5,label='Sin catástrofe (pendiente g = 2 %)')
A.plot(t0,g*t0+a*np.log(ks),color=az,lw=2.5); A.plot([0,0],[a*np.log(ks),ly[0]],':',color=ro,lw=2); A.plot(T,ly,color=ro,lw=2.5,label='Con catástrofe')
A.annotate('cae de golpe\n29,3 %',(0,.62),(12,.52),color=ro,arrowprops=dict(arrowstyle='->',color=ro))
A.annotate('más empinada,\nvuelve a la MISMA recta',(40,ly[800]),(45,1.0),color=ro,arrowprops=dict(arrowstyle='->',color=ro))
A.set(title='ln y(t): altura = nivel, pendiente = tasa',xlabel='t',ylabel='ln y(t)'); A.legend(frameon=False,loc='upper left',fontsize=9)
B.plot(t0,[2,2],color=az,lw=2.5); B.plot([0,0],[2,gy[0]*100],':',color=ro,lw=2); B.plot(T,gy*100,color=ro,lw=2.5); B.plot([0,100],[2,2],'--',color=az,lw=1.3)
B.annotate('salta a 3,66 %',(0,gy[0]*100),(12,3.65),color=ro,arrowprops=dict(arrowstyle='->',color=ro)); B.text(52,1.83,'g = 2 %',color=az)
B.set(title='Tasa de crecimiento de y, justo después y en adelante',xlabel='t',ylabel='% anual',ylim=(1.5,4))
for x in(A,B):
    x.axvline(0,color='gray',lw=.7); x.set_xticks([0]); x.set_xticklabels(['$t_0$']); x.spines[['top','right']].set_visible(False)
A.set_yticks([]); plt.tight_layout(); plt.savefig('grafico-catastrofe-1IId.png',dpi=130)
