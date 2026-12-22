import re, sys, zipfile, os
from pypdf import PdfReader
E = sys.argv[1]
pat = re.compile(r"\bIA\b|\bAI\b|(?i:inteligencia\s+artificial|chat\s?gpt|\bgpt\b|\bclaude\b|anthropic|openai|copilot|gemini|\bllm\b|asistente\s+virtual)")
def hits(t): return [t[max(0,m.start()-40):m.end()+40].replace("\n"," ") for m in pat.finditer(t)]
for n in ["informe_etapa3.pdf","guion_video.pdf","laminas_video_etapas_2_y_3.pdf","laminas_solo_etapa3.pdf"]:
    r = PdfReader(os.path.join(E,n)); txt = [p.extract_text() or "" for p in r.pages]
    print(n, "| pags", len(r.pages), "| sin texto", sum(len(t.strip())<20 for t in txt), "| menciones", hits("\n".join(txt)))
    print("   metadatos:", dict(r.metadata or {}))
for n in ["presentacion_etapa3.pptx"]:
    z = zipfile.ZipFile(os.path.join(E,n))
    x = " ".join(re.sub(r"<[^>]+>"," ", z.read(f).decode("utf-8","ignore")) for f in z.namelist() if f.endswith(".xml") and ("slide" in f or "docProps" in f))
    print(n, "| menciones", hits(x))
    if "docProps/core.xml" in z.namelist(): print("   autor:", re.sub(r"<[^>]+>"," ", z.read("docProps/core.xml").decode()).split()[:12])
for n in ["econometria_etapa3_codigo.R","econometria_etapa2_codigo_final_final.R"]:
    print(n, "| menciones", hits(open(os.path.join(E,n),encoding="utf-8").read()))
