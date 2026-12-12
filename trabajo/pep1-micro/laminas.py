import re,collections
from pypdf import PdfReader
r=PdfReader("C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-11-01-teoria-de-juegos.pdf")
print(len(r.pages))
T=[(i+1,(p.extract_text() or "")) for i,p in enumerate(r.pages)]
for k in ["prisionero","secuencial","hacia atr","creíble","repetid","dominad","múltiples|multiples","sexos","compromiso"]:
    print(k,[i for i,t in T if re.search(k,t,re.I)])
for i,t in T:
    l=[x.strip() for x in t.splitlines() if x.strip()]
    if l and i%1==0 and re.search("prisionero|secuencial|creíble|repetid",t,re.I): print(i,l[0][:80])
