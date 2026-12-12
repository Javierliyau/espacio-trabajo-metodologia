import re,glob,os,sys
D="C:/Users/javie/OneDrive/NotasDeVoz/Microeconomía II/Transcripciones/"
pat=re.compile(r"\b(prueba|pruebas|pep|control(?:es)?|examen|certamen|evaluaci[oó]n|preguntar|les (?:voy a )?pregunt\w+|comentes?|verdadero|falso|ojo|acu[eé]rdense|recuerden|importante|fundamental|clave|[eé]nfasis|no se (?:les )?olvide\w*|no olviden|t[ií]pic[oa]|siempre (?:se )?(?:me )?(?:equivocan|confunden)|confund\w+|error com[uú]n|apr[eé]nd\w+|an[oó]ten\w*|entra|va a entrar|ejercicio\w* (?:de|tipo))\b",re.I)
for f in sorted(glob.glob(D+"*.txt")):
    t=open(f,encoding="utf-8").read().splitlines()
    h=[(i,l) for i,l in enumerate(t) if pat.search(l)]
    print("##",os.path.basename(f)[:12],"lineas",len(t),"hits",len(h), "ej:",repr(t[min(5,len(t)-1)][:90]))
