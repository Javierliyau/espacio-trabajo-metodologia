import io
src = io.open("etapa3_modelo_logit.R", encoding="utf-8").read().split("\n")
body = [l for l in src if not l.lstrip().startswith("#")]
out = []
for l in body:
    if l.strip() == "" and (not out or out[-1].strip() == ""):
        continue
    out.append(l)
head = ["############## ECONOMETRÍA II — USACH #######################",
        "############## TRABAJO: ETAPA 3 #######################",
        "# Nombres: David Cuevas, Javier Li-Yau, Benjamín Lizana y Ana Nacif",
        "", "rm(list = ls())"]
while out and out[0].strip() == "": out.pop(0)
while out and out[-1].strip() == "": out.pop()
io.open("econometria_etapa3_codigo.R", "w", encoding="utf-8", newline="\n").write("\n".join(head + out) + "\n")
