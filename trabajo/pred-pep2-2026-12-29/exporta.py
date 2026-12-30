import sim,numpy as np,csv
S=sim.series(); w=csv.writer(open('todas.csv','w',newline='')); w.writerow(['id','s','y'])
for n,(s,y,*_) in S.items():
    h=12 if s==12 else 8
    for o in range(3):
        z=y[:len(y)-o*h][-(204 if s==12 else 124):]
        if len(z)-2*h<4*s: continue
        [w.writerow([f"{n}|{o}",s,v]) for v in z]
