import pandas as pd,numpy as np,glob
a=pd.concat([pd.read_csv(f) for f in glob.glob("autop/*.csv")]); print(len(a))
for n,z in(("mensual",a[a.s==12]),("trimestral",a[a.s==4])):
    if len(z)==0: continue
    print(n,len(z),"mediana MAPE auto %.2f D1 %.2f sin %.2f ing %.2f"%tuple(z[c].median() for c in("a_mp","b_mp","x_mp","ing")),"D",z.a_D.value_counts().to_dict(),"d",z.a_d.value_counts().to_dict(),"LB<5%% auto %.0f D1 %.0f sin %.0f"%tuple(100*(z[c]<.05).mean() for c in("a_lb","b_lb","x_lb")),"auto gana ing %.2f; D1 gana ing %.2f"%((z.a_mp<z.ing).mean(),(z.b_mp<z.ing).mean()))
for lo,hi in((-1,.2),(.2,.5),(.5,1)):
    z=a[(a.acs>=lo)&(a.acs<hi)]; w=z[z.a_D==0]
    print("acf",lo,hi,len(z),"auto D=1 %.2f"%(z.a_D==1).mean(),"| donde auto dejó D=0:",len(w),"D1 mejora %.2f"%(w.b_mp<w.a_mp).mean() if len(w) else "", {c:round(z[c].median(),2) for c in("a_mp","b_mp","x_mp","ing")})
