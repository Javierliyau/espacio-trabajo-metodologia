# Romer con lambda=1, phi=0, n=0,02; s_R se duplica en t=0 -> A(t)=2e^{nt}-1 (A(0)=1)
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
n=.02; plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False})
G,R,B="#666666","#c0392b","#1f5fa8"
u=np.linspace(-40,0,50); t=np.linspace(0,160,800); A=2*np.exp(n*t)-1; g=2*n*np.exp(n*t)/A
assert abs(g[0]-.04)<1e-9 and g[-1]<.0205 and np.all(np.diff(g)<0)
f,(p,q)=plt.subplots(1,2,figsize=(13,5.6))
p.axhline(n,color=G,ls="--",lw=1.5); p.plot(u,0*u+n,color=B,lw=3); p.plot([0,0],[n,2*n],":",color=B,lw=2); p.plot(t,g,color=B,lw=3)
p.plot(0,2*n,"o",color=B,ms=8)
p.text(5,.0402,"salta: más investigadores",color=B); p.text(48,.0275,"vuelve a bajar: $A^{1-\\phi}$ crece\nmás rápido que $L_A^{\\lambda}$",color=B)
p.text(160,.0183,"la tasa de largo plazo no cambió",color=G,ha="right")
p.set_yticks([n]); p.set_yticklabels([r"$\frac{\lambda n}{1-\phi}$"],fontsize=18); p.set_ylim(.014,.044); p.set_ylabel(r"$g_A=\dot A/A$")
p.set_title("1. La tasa: sube y vuelve",loc="left",fontweight="bold")
T=np.linspace(-40,160,50); q.plot(T,n*T,color=G,lw=2.5); q.plot(T[T>=-40],n*T+np.log(2),"--",color=R,lw=2)
q.plot(u,n*u,color=B,lw=3); q.plot(t,np.log(A),color=B,lw=3); q.plot(0,0,"o",color=B,ms=8)
q.annotate("",(120,2.4+np.log(2)),(120,2.4),arrowprops=dict(arrowstyle="<->",color="black",lw=1.8)); q.text(122,2.12,"efecto nivel",fontweight="bold",va="center")
q.text(84,1.35,"sendero viejo",color=G); q.text(5,2.1,"sendero nuevo\n(misma pendiente)",color=R); q.text(6,-.32,"trayectoria real",color=B)
q.set_yticks([]); q.set_ylabel(r"$\ln A(t)$"); q.set_title("2. El que piden: ln A(t)",loc="left",fontweight="bold")
for a in(p,q):
    a.axvline(0,color="#bbbbbb",lw=1,zorder=0); a.set_xticks([0]); a.set_xticklabels([r"$t_0$: sube $s_R$"]); a.set_xlabel("tiempo"); a.set_xlim(-40,165)
f.tight_layout(); f.savefig("grafico-p4c-sube-sr.png",dpi=130,bbox_inches="tight")
