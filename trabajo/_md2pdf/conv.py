import re,sys
src=open(sys.argv[1],encoding='utf-8').read()
src=re.sub(r'<!--.*?-->\s*','',src,flags=re.S)
def inline(s):
    parts=re.split(r'(\$[^$]+\$)',s); out=[]
    for p in parts:
        if p.startswith('$'): out.append(p); continue
        p=p.replace('%',r'\%').replace('&',r'\&').replace('#',r'\#').replace('_',r'\_')
        p=p.replace('→',r'$\rightarrow$')
        out.append(p)
    s=''.join(out)
    s=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',s)
    return s
def math(m): return m.replace('%',r'\%')
T=[r'\documentclass[10pt]{extarticle}',r'\usepackage[a4paper,margin=1.25cm]{geometry}',r'\usepackage{amsmath,amssymb,array,tabularx,enumitem,titlesec,xcolor}',r'\usepackage[spanish,es-noshorthands]{babel}',r'\setlist{nosep,leftmargin=1.3em}',r'\titlespacing*{\section}{0pt}{6pt}{3pt}',r'\titlespacing*{\subsection}{0pt}{5pt}{2pt}',r'\setlength{\parindent}{0pt}\setlength{\parskip}{1.5pt}\pagenumbering{gobble}',r'\begin{document}']
lines=src.split('\n'); i=0; env=None
def close():
    global env
    if env: T.append(r'\end{%s}'%env); env=None
while i<len(lines):
    l=lines[i].rstrip()
    if l.startswith('$$'):
        close(); body=l[2:]
        while not re.search(r'\$\$',body):
            i+=1; body+='\n'+lines[i]
        inside,_,after=body.partition('$$')
        tag=re.search(r'\((6\.\d+)\)',after)
        T.append(r'\['+math(inside.strip())+(r'\qquad(%s)'%tag.group(1) if tag else '')+r'\]')
    elif l.startswith('|'):
        close(); rows=[]
        while i<len(lines) and lines[i].startswith('|'):
            c=[x.strip() for x in re.split(r'(?<!\\)\|',lines[i].strip()[1:-1])]
            if not set(''.join(c))<=set('-: '): rows.append(c)
            i+=1
        i-=1; n=len(rows[0])
        spec={3:'p{3.2cm}XX',4:'p{2.6cm}XXX',5:'p{0.3cm}XlXX'}.get(n,'X'*n)
        if rows[0][0]=='#': spec='p{0.3cm}p{4.3cm}p{2.6cm}XX'
        T.append(r'{\footnotesize\renewcommand{\arraystretch}{1.25}\begin{tabularx}{\linewidth}{'+spec+r'}\hline')
        for k,r in enumerate(rows):
            T.append(' & '.join(inline(x) if not k else inline(x) for x in r)+r'\\ \hline')
        T.append(r'\end{tabularx}}\par')
    elif l.startswith('#'):
        close(); lv=len(l)-len(l.lstrip('#'))
        cmd={1:r'\section*',2:r'\subsection*'}.get(lv,r'\subsubsection*')
        T.append(cmd+'{'+inline(l.lstrip('# '))+'}')
    elif re.match(r'^(\d+\.|-) ',l):
        kind='enumerate' if l[0].isdigit() else 'itemize'
        if env!=kind: close(); env=kind; T.append(r'\begin{%s}'%kind)
        T.append(r'\item '+inline(re.sub(r'^(\d+\.|-) ','',l)))
    elif not l: close(); T.append('')
    else: close(); T.append(inline(l)+r'\par')
    i+=1
close(); T.append(r'\end{document}')
open('guia.tex','w',encoding='utf-8').write('\n'.join(T))
