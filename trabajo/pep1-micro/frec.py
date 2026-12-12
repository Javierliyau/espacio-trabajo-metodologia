import re,glob,os
D="C:/Users/javie/OneDrive/NotasDeVoz/Microeconomía II/Transcripciones/"
K={"Lerner/elasticidad/inelast":r"lerner|elasticidad|inel[aá]stic|tramo el[aá]stico","nunca en tramo inelastico":r"(nunca|siempre)[^.]{0,60}(inel[aá]stic|tramo el[aá]stico)","perdida irrecuperable":r"(p[eé]rdida|deficiencia)[^.]{0,25}(recuperable|recuperar|eficiencia)","Pareto":r"pareto","monopolio natural/CMe":r"monopolio natural|costo medio","barreras":r"barrera","3er grado":r"tercer grado","1er/perfecta":r"primer grado|discriminaci[oó]n perfecta","2do grado":r"segundo grado|tipo alto|tipo bajo","sustitutos/diferenc":r"sustitut|diferenciaci[oó]n","Nash":r"na(sh|tch|ch)\b","dominada/dominante":r"dominad|dominante"}
fs=[f for f in sorted(glob.glob(D+"Clase [1-6]*.txt"))]
print(" "*28,*[os.path.basename(f)[6] for f in fs],sep="\t")
for k,p in K.items(): print(k.ljust(28),*[len(re.findall(p,open(f,encoding="utf-8").read(),re.I)) for f in fs],sep="\t")
