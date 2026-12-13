import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=.05; dt=.1; T=np.arange(0,130,dt); az,ro='#1f4e9e','#c0392b'
f,ax=plt.subplots(1,2,figsize=(11,4.3),sharey=True)
for x,s0,t in((ax[0],.75,'Ahorra de más: s baja de 0,75 a 0,50'),(ax[1],.25,'Ahorra de menos: s sube de 0,25 a 0,50')):
    k=[(s0/D)**2]; c0=(1-s0)*k[0]**.5
    for _ in T[1:]: k.append(k[-1]+dt*(.5*k[-1]**.5-D*k[-1]))
    c=.5*np.array(k)**.5; print(s0,k[0],c0,c[0],c[-1])
    x.plot([-30,0],[c0,c0],color=az,lw=2.5); x.plot([0,130],[c0,c0],'--',color=az,lw=1.3)
    x.plot([0,0],[c0,c[0]],':',color=ro,lw=2); x.plot(T,c,color=ro,lw=2.5); x.axhline(5,color='gray',ls=':',lw=1)
    x.axvline(0,color='gray',lw=.6); x.text(62,c0-.35,'sin el cambio: 3,75',color=az)
    x.text(5,c[0]+(.12 if c[0]>5 else -.45),f'{c[0]:.1f}'.replace('.',','),color=ro)
    x.text(85,5.35 if s0>.5 else 5.12,'$c_{oro}$ = 5',color=ro)
    x.set(title=t,xlabel='t',ylim=(1.5,8.3)); x.set_xticks([0]); x.set_xticklabels(['$t_0$']); x.spines[['top','right']].set_visible(False)
ax[0].set_ylabel('c(t)'); plt.tight_layout(); plt.savefig('grafico-31-regla-de-oro.png',dpi=130)
