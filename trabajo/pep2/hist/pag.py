import sys,re
sys.stdout.reconfigure(encoding="utf-8")
f=sys.argv[1]; a,b=map(int,sys.argv[2].split("-"))
P=open(f"L{f}.txt",encoding="utf-8").read().split("\f")
for i in range(a,b+1):
    t=re.sub(r"-\n","",P[i-1]); t=re.sub(r"\s+"," ",t); print(f"[p{i}] {t}")
