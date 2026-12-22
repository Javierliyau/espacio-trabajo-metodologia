import re, glob, io, sys
M = r'C:/Proyecto Metodologia de estudio/datos/material/econometria-ii'
T = r'C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii'
def leer(p):
    s = io.open(p, encoding='utf-8', errors='replace').read()
    if p.endswith('.ipynb'):
        import json
        s = '\n'.join(''.join(c['source']) for c in json.loads(s)['cells'] if c['cell_type'] == 'code')
    return '\n'.join(l for l in s.splitlines() if not l.strip().startswith('#'))
clase = {p.split('\\')[-1][11:-2][:28]: leer(p) for p in glob.glob(M + '/*.R') + glob.glob(M + '/*.ipynb')}
enviado = leer(glob.glob(T + '/etapa-2/enviado/*.R')[0])
s = leer(T + '/etapa-3/entrega-v2-jorge/econometria_etapa3_codigo.R')
cat = io.open(T + '/etapa-2-version-david.tex', encoding='utf-8').read()
i = cat.find('LPE & '); cat = cat[i-200:i+2500].replace('\\', '')
funs = sorted(set(re.findall(r'([A-Za-z_][A-Za-z0-9_.]*)\(', s)))
ops = ['%>%', '%in%', '%%', '%/%']
for f in funs + ops:
    pat = re.escape(f) + (r'\s*\(' if f in funs else '')
    pre = r'(?<![A-Za-z0-9_.])' if f in funs else ''
    donde = [k for k, v in clase.items() if re.search(pre + pat, v)]
    e2 = bool(re.search(pre + pat, enviado))
    c = bool(re.search(r'cod\{' + re.escape(f) + r'\}', cat))
    print(f'{f:16s} clase={len(donde)} cat={int(c)} e2={int(e2)} {donde[:2] if donde else ""}')
print('archivos clase:', list(clase))
