"""Convierte apuntes Markdown al formato de marcas del motor (modo hoja GoodNotes).

Uso: python md_a_hoja.py salida.txt apunte1.md apunte2.md ...
Cada apunte empieza en página nueva. Estilo del estudiante: sin tildes (la ñ se queda),
títulos en rojo, subtítulos en azul, rótulos en negrita en azul y el texto en negro.
"""
import re, sys, unicodedata
from pathlib import Path

SALTAR = re.compile(r'notas de calidad|dudas de transcrip', re.I)


def sin_tildes(s):
    out = []
    for ch in s:
        if ch in 'ñÑ':
            out.append(ch); continue
        out.append(''.join(c for c in unicodedata.normalize('NFD', ch) if unicodedata.category(c) != 'Mn'))
    return ''.join(out)


def limpiar(s, negrita=True):
    s = re.sub(r'\s*\[\d\d:\d\d(:\d\d)?\]', '', s)                 # marcas de tiempo
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)                  # enlaces
    s = s.replace('`', '')
    for a, b in (('{', '('), ('}', ')'), ('¦', '|'), ('—', '-'), ('–', '-'), ('…', '...'),
                 ('“', '"'), ('”', '"'), ('‘', "'"), ('’', "'"), ('\u00a0', ' '), ('×', 'x')):
        s = s.replace(a, b)
    s = sin_tildes(s)
    if negrita:
        s = re.sub(r'\*\*(.+?)\*\*', lambda m: '{azul|' + m.group(1).replace('*', '') + '}', s)
    s = s.replace('**', '')
    s = re.sub(r'(?<![\w*])[*_]([^*_]+?)[*_](?![\w*])', r'\1', s)    # cursivas
    s = s.replace('*', '')
    return s.strip()


def convertir(md):
    out = []; saltar = False; comentario = False
    for ln in md.splitlines():
        t = ln.strip()
        if comentario:
            comentario = '-->' not in t; continue
        if t.startswith('<!--'):
            comentario = '-->' not in t; continue
        m = re.match(r'^(#{1,4})\s+(.*)', t)
        if m:
            nivel, tit = len(m.group(1)), m.group(2)
            saltar = bool(SALTAR.search(tit))
            if saltar:
                continue
            tit = limpiar(tit, negrita=False)
            if nivel == 1:
                out += ['!{rojo,onda|' + tit + '}', '']
            elif nivel == 2:
                out += ['', '!{rojo,sub|' + tit + '}']
            else:
                out += ['', '!{azul,sub|' + tit + '}']
            continue
        if saltar or t in ('---', '***'):
            continue
        if not t:
            if out and out[-1] != '':
                out.append('')
            continue
        sang = (len(ln) - len(ln.lstrip(' ')))//2
        m = re.match(r'^[*\-+]\s+(.*)', t)
        if m:
            # como en el iPad: • para la idea, flecha para la sub-idea
            out.append('>'*sang + ('• ¦' if sang == 0 else '-> ¦') + limpiar(m.group(1))); continue
        m = re.match(r'^(\d+)[.)]\s+(.*)', t)
        if m:
            out.append('>'*sang + m.group(1) + '. ¦' + limpiar(m.group(2))); continue
        out.append(limpiar(t.lstrip('> ')))
    # sin renglones en blanco entre viñetas seguidas
    res = []
    for i, x in enumerate(out):
        viñeta = ('• ', '-> ', '1', '2', '3', '4', '5', '6', '7', '8', '9')
        if x == '' and res and i + 1 < len(out) and res[-1].lstrip('>').startswith(viñeta) \
                and out[i+1].lstrip('>').startswith(viñeta[:2]):
            continue
        if x == '' and res and res[-1] == '':
            continue
        res.append(x)
    return res


def main():
    salida, entradas = sys.argv[1], sys.argv[2:]
    lineas = []
    for i, e in enumerate(entradas):
        if i:
            lineas.append('@pagina')
        lineas += convertir(Path(e).read_text(encoding='utf-8'))
    # una línea que empiece con % sería comentario para el motor
    lineas = [(' ' + x if x.startswith('%') else x) for x in lineas]
    Path(salida).write_text('% generado por md_a_hoja.py\n' + '\n'.join(lineas) + '\n', encoding='utf-8')
    print(f'{salida}: {len(lineas)} líneas')


if __name__ == '__main__':
    main()
