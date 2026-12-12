import re,glob,os,sys
D="C:/Users/javie/OneDrive/NotasDeVoz/Microeconomía II/Transcripciones/"
n=sys.argv[1]; w=int(sys.argv[2]); pat=re.compile(sys.argv[3],re.I)
f=[x for x in glob.glob(D+"*.txt") if "Clase %s "%n in x][0]
t=open(f,encoding="utf-8").read()
last=-1
for m in pat.finditer(t):
    if m.start()<last: continue
    a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
    ts=re.findall(r"\[(\d\d:\d\d:\d\d)\]",t[:m.start()]); print("[%s] …%s…"%(ts[-1] if ts else "?",t[a:b].replace("\n"," ")))
