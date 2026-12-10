"""Tarjetas LaTeX del mazo PEP 1 (frente/reverso) -> formato de marcas del motor.

Uso: python tex_a_hoja.py salida.txt orden.json
Cada tarjeta: el frente empieza en tarjeta nueva y el reverso en otra («P2 · reverso»).
Se omiten las cajas «caso» y «nota» (no se copian).
"""
import re, sys, json
from pathlib import Path
from md_a_hoja import convertir

EST = '\u2605'


def arg(s, i):
    """Devuelve (contenido, fin) del grupo {…} que empieza en s[i]."""
    assert s[i] == '{', s[i:i+30]
    d = 0
    for j in range(i, len(s)):
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if d == 0:
                return s[i+1:j], j + 1
    raise ValueError('llave sin cerrar')


def macro(s, nombre, f):
    """Reemplaza \\nombre{x} por f(x), con llaves balanceadas."""
    out, i, pat = [], 0, '\\' + nombre + '{'
    while True:
        k = s.find(pat, i)
        if k < 0:
            return ''.join(out) + s[i:]
        x, fin = arg(s, k + len(pat) - 1)
        out.append(s[i:k]); out.append(f(macro(x, nombre, f))); i = fin


def inline(s):
    s = s.replace('\\{', '(').replace('\\}', ')')
    for n in ('underline', 'emph', 'normalfont', 'textnormal'):
        s = macro(s, n, lambda x: x)
    s = macro(s, 'textcolor', lambda x: '')          # \textcolor{c}{x}: el color se cae, queda {x}
    s = macro(s, 'textbf', lambda x: '**' + x.replace('**', '') + '**')
    s = macro(s, 'textit', lambda x: x)
    s = macro(s, 'f', lambda x: '(' + x + ')')
    for a, b in ((r'\pq{}', '**porque**'), (r'\pq', '**porque**'), (r'\Ent{}', '**entonces**'),
                 (r'\Ent', '**entonces**'), (r'\ent', '->'), (r'\sube{}', 'sube '), (r'\sube', 'sube '),
                 (r'\baja{}', 'baja '), (r'\baja', 'baja '), (r'\est{}', '@EST@'), (r'\est', '@EST@'),
                 (r'\ojo', 'OJO'), (r'\pct{}', '%'), (r'\pct', '%'), (r'\,', ' '), (r'\%', '%'),
                 (r'\&', 'y'), (r'\$', '$'), (r'\textasciitilde', '~'), ('~', ' '), (r'\ldots', '...'),
                 (r'$\rightarrow$', '->'), (r'$\uparrow$', 'sube '), (r'$\downarrow$', 'baja '),
                 (r'$\bigstar$', '@EST@'), (r'$\times$', 'x'), (r'$\approx$', '~'), (r'$\geq$', '>='),
                 (r'$\leq$', '<='), ('---', '-'), ('--', '-'), ('``', '"'), ("''", '"'),
                 (r'\footnotesize', ''), (r'\small', ''), (r'\noindent', ''), (r'\par', ''),
                 (r'\\', ' ')):
        s = s.replace(a, b)
    s = re.sub(r'\$([^$]*)\$', r'\1', s)
    s = re.sub(r'\\[a-zA-Z]+\*?', '', s)                # comandos sueltos que queden
    s = s.replace('{', '').replace('}', '')
    s = s.replace('OJO', '**Ojo**')
    return re.sub(r'[ \t]+', ' ', s).strip()


def cuerpo_md(tex):
    """itemize/enumerate -> viñetas markdown (con nivel), resto -> párrafos."""
    tex = re.sub(r'(?<!\\)%.*', '', tex)
    tex = re.sub(r'\\begin\{(itemize|enumerate)\}(\[[^\]]*\])?', '\n@BEGIN\n', tex)
    tex = re.sub(r'\\end\{(itemize|enumerate)\}', '\n@END\n', tex)
    tex = re.sub(r'\\item\[([^\]]*)\]', lambda m: '\n@ITEM ' + m.group(1) + ' ', tex)
    tex = tex.replace('\\item', '\n@ITEM ')
    nivel, out, actual = 0, [], None

    def cerrar():
        nonlocal actual
        if actual is not None:
            out.append(actual)
        actual = None
    for ln in tex.split('\n'):
        t = ln.strip()
        if t == '@BEGIN':
            cerrar(); nivel += 1; continue
        if t == '@END':
            cerrar(); nivel -= 1; continue
        if t.startswith('@ITEM'):
            cerrar(); actual = '  '*(nivel-1) + '- ' + inline(t[5:]); continue
        if not t:
            if actual is None and out and out[-1] != '':
                out.append('')
            continue
        if actual is not None:
            actual += ' ' + inline(t)
        else:
            out.append(inline(t))
    cerrar()
    return '\n'.join(out)


def entorno(s, nombre):
    m = re.search(r'\\begin\{' + nombre + r'\}(\{[^}]*\}\{(?:[^{}]|\{[^{}]*\})*\})?(.*?)\\end\{' + nombre + r'\}', s, re.S)
    return m.group(2) if m else None


def tarjetas_tex(path):
    s = Path(path).read_text(encoding='utf-8')
    s = s.split('\\begin{document}', 1)[1].split('% Ficha índice')[0]
    res = {}
    for trozo in s.split('\\cabecera')[1:]:
        args, i = [], 0
        for _ in range(5):
            x, i = arg(trozo, i); args.append(x)
        cod, tit, uni = inline(args[2]), inline(args[3]), inline(args[4])
        frente, reverso = entorno(trozo, 'frente'), entorno(trozo, 'reverso')
        res[cod] = dict(tit=tit, uni=uni.split()[0], frente=cuerpo_md(frente), reverso=cuerpo_md(reverso))
    return res


# ---------------- modo mínimo (--minimo) ----------------
REF = re.compile(r'^(L\d|D\d|d\.|cl\.|clase\b|pp?\.|fig|\d+[A-Z]\b|9B|8GD|7PGM|Imp\b|Preindustriales|Impactos)')


def sin_citas(t):
    """Quita de los paréntesis las referencias (L1 p. 4, D17, cl.12...) y deja autores y años."""
    def f(m):
        trozos = [x.strip() for x in re.split(r'[;,]', m.group(1))]
        quedan = [x for x in trozos if x and not REF.match(x)]
        return ('\u27e8' + ', '.join(quedan) + '\u27e9') if quedan else ''
    prev = None
    while prev != t:
        prev, t = t, re.sub(r'\s*\(([^()]*)\)', f, t)
    t = t.replace('\u27e8', ' (').replace('\u27e9', ')')
    sang = t[:len(t) - len(t.lstrip(' '))]
    return sang + re.sub(r'\s+([.,;])', r'\1', re.sub(r'  +', ' ', t.lstrip(' ')))


def bloques(md):
    """Agrupa viñetas de primer nivel con sus sub-viñetas."""
    out = []
    for ln in md.split('\n'):
        if not ln.strip():
            continue
        if ln.startswith('- ') or not out or not ln.startswith(' '):
            out.append([ln])
        else:
            out[-1].append(ln)
    return out


FUERA = re.compile(r'^- \*{0,2}(Cierre|Ojo|Orden|Otras|Cita|\*?Otras)', re.I)


def min_frente(md):
    return '\n'.join(sin_citas(l) for b in bloques(md) if not FUERA.match(b[0]) for l in b)


def min_reverso(md, cod):
    bs = bloques(md)
    est = [b for b in bs if '@EST@' in b[0]]
    if est:          # solo los conceptos de la guía, con su «qué es»
        return '\n'.join(sin_citas(l) for b in est for l in [b[0]] + [x for x in b[1:] if 'Qué es' in x])
    if 'P3' in cod:  # el reverso de P3·P4 es la respuesta de P4
        return min_frente(md)
    return ''


def a_hoja(md):
    return [x.replace('@EST@', EST) for x in convertir(md)]


def main():
    salida, orden = sys.argv[1], json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    todas = {}
    for f in orden['tex']:
        todas.update(tarjetas_tex(f))
    minimo = '--minimo' in sys.argv
    lineas = []
    for item in orden['orden']:
        if lineas:
            lineas.append('@pagina')
        if 'md' in item:                     # tarjeta ya escrita en markdown (índice, R1)
            md = Path(item['md']).read_text(encoding='utf-8')
            lineas += a_hoja(min_frente(md) if minimo else md); continue
        t = todas[item['cod']]
        if minimo:   # frente y conceptos seguidos, sin saltar de tarjeta
            md = f"# {t['tit']} ({item['cod']} · {t['uni']})\n\n{min_frente(t['frente'])}"
            rev = min_reverso(t['reverso'] or '', item['cod'])
            if rev:
                md += f"\n\n### {'P4' if 'P3' in item['cod'] else 'Conceptos @EST@'}\n\n{rev}"
            lineas += a_hoja(md); continue
        lineas += a_hoja(f"# {t['tit']} ({item['cod']} · {t['uni']})\n\n{t['frente']}")
        if t['reverso'] and t['reverso'].strip():
            lineas += ['@pagina'] + a_hoja(f"# {item['cod']} · reverso: conceptos ({t['uni']})\n\n{t['reverso']}")
    lineas = [(' ' + x if x.startswith('%') else x) for x in lineas]
    Path(salida).write_text('% generado por tex_a_hoja.py\n' + '\n'.join(lineas) + '\n', encoding='utf-8')
    print(f'{salida}: {len(lineas)} líneas · {len(todas)} tarjetas leídas: {", ".join(todas)}')


if __name__ == '__main__':
    main()
