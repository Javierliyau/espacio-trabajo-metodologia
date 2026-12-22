import re, io
p = r'C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/entrega-v2-jorge/laminas_etapa3.tex'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace('\r\n', '\n')

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old, s.count(old))
    s = s.replace(old, new)

# \relax evita que beamer tome el primer {...} como subtitulo (no se mostraba)
s, k = re.subn(r'(\\begin\{frame\}\{[^\n]*\}\n)(\{\\small)', lambda m: m.group(1) + '\\relax\n' + m.group(2), s)
assert k == 3, k

rep(r'\var{step()} solo saca \var{BEA}.}' + '\n',
    r'\var{step()} solo saca \var{BEA}.}' + '\n' + r'\\[6pt]' + '\n' +
    r'{\small \textbf{\color{azul}M3 es el único modelo sin nada en naranjo.}}' + '\n')
rep(r'max totalheight=0.48\textheight', r'max totalheight=0.44\textheight')
rep(r'tasa de $Y=1$ (35,8\,\%).}' + '\n',
    r'tasa de $Y=1$ (35,8\,\%).}\\[3pt]' + '\n' +
    r'{\small \textbf{\color{azul}Lectora y Matemática 1 son las que más mueven la probabilidad.}}' + '\n')
rep(r'contra 35,1\,\% y 0,477 de M3 en WOE.}' + '\n',
    r'contra 35,1\,\% y 0,477 de M3 en WOE.}\\[8pt]' + '\n' +
    r'{\small \textbf{\color{azul}Puntajes y notas suben las chances; técnico-profesional y más edad las bajan.}}' + '\n')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
