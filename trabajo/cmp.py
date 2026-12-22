import sys,zipfile,subprocess
from docx import Document
a,b,pdf=sys.argv[1:]
A,B=zipfile.ZipFile(a),zipfile.ZipFile(b)
print("partes distintas HEAD/actual:",[n for n in set(A.namelist())|set(B.namelist()) if n not in A.namelist() or n not in B.namelist() or A.read(n)!=B.read(n)])
n=lambda s:"".join(s.split())
ta=n("".join(p.text for p in Document(a).paragraphs)); tb=n("".join(p.text for p in Document(b).paragraphs))
tp=n(subprocess.run(["pdftotext","-enc","UTF-8",pdf,"-"],capture_output=True).stdout.decode("utf-8"))
print("texto HEAD==actual:",ta==tb," actual==PDF 17-12:",tb==tp)
