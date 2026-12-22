import sys,re
n=lambda s:re.sub(r"\W+","",s.replace("\u00ad","")).lower()
s=n(open(sys.argv[2],encoding="utf-8",errors="replace").read())
for q in re.findall("“(.*?)”",open(sys.argv[1],encoding="utf-8").read()): print(n(q) in s, q[:60])
