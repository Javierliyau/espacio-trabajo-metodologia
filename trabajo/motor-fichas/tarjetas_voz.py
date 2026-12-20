"""Tarjetas para leer en voz alta, de pie: letra del estudiante más grande y nítida, fondo blanco puro,
2 por hoja A4 a todo el ancho (21 x 14,85 cm): un solo corte por hoja, en la mitad.
Uso: python tarjetas_voz.py guion.txt salida.pdf [carpeta_png]
Guion: '@@ color | conjunto | título | indicación' abre tarjeta; cada línea siguiente es una idea."""
import io, sys
from pathlib import Path
import numpy as np, pymupdf
from PIL import Image
from scipy import ndimage
import motor as m

PXC = 60.0                        # px del banco por cm: x de 25 px = 4,2 mm (en los apuntes eran 2,6)
DPI = 400
ANCHO, ALTO = 21.0, 14.85
MARGEN = 1.6
m.W, m.H = round(ANCHO*PXC), round(ALTO*PXC)
m.TINTA = {'azul': (np.array([24, 52, 150.]),)*2, 'negro': (np.array([22, 22, 26.]),)*2, 'rojo': (np.array([190, 24, 48.]),)*2}
RENGLON = np.array([205, 221, 240.])
PITCH, AIRE = 60.0, 0.36          # alto del renglón y aire entre ideas (en renglones)
X0, X1 = MARGEN*PXC, (ANCHO - MARGEN)*PXC
ESP = 24.0
m.ESP_LETRA = 1.6                 # letras un poco más separadas


class RngCalmo:
    """Menos temblor que en los apuntes: mismas letras, más parejas."""
    def __init__(s, r): s.r = r
    def normal(s, mu, sd, *a): return s.r.normal(mu, sd*0.5, *a)
    def __getattr__(s, k): return getattr(s.r, k)


def filas_de(texto, rng, banco, f, x0):
    ps = m.palabras(m.parsear(texto))
    r = [m.render_palabra(p, rng, banco, f) for p in ps]
    anchos = [a for _, a in r]; n = len(ps); cab = X1 - x0; e = ESP*f
    # corte parejo: minimiza el blanco al cuadrado y evita una palabra sola al final
    mejor = [0.0] + [1e18]*n; de = [0]*(n + 1)
    for j in range(1, n + 1):
        w = -e
        for i in range(j - 1, -1, -1):
            w += anchos[i] + e
            if w > cab and i < j - 1: break
            c = 0 if j == n else (cab - w)**2
            if j == n and j - i == 1 and i > 0: c += 1e6
            if mejor[i] + c < mejor[j]: mejor[j] = mejor[i] + c; de[j] = i
    cortes = []; j = n
    while j: cortes.append((de[j], j)); j = de[j]
    return [r[i:j] for i, j in reversed(cortes)]


def tarjeta(color, conjunto, titulo, indic, ideas, num, total, rng, banco):
    m.POR_DEFECTO = color
    f = 1.0
    while True:
        bloques = [(filas_de('{rojo|%s}' % titulo, rng, banco, f*1.12, X0), X0, f*1.12, None)]
        if indic:
            bloques.append((filas_de('{rojo|(%s)}' % indic, rng, banco, f*0.74, X0), X0, f*0.74, None))
        for t in ideas:
            b = filas_de('• ' + t, rng, banco, f, X0 + 26*f)
            bloques.append((b, X0, f, 'idea'))
        p = PITCH*f
        alto = sum(len(b[0]) for b in bloques)*p + (len(bloques) - 1)*AIRE*p
        if alto <= m.H - 2*1.0*PXC: break
        f -= 0.03
    lz = m.Lienzo(); y = (m.H - alto)/2 + 0.78*p; reng = []
    for nb, (filas, x0, ff, tipo) in enumerate(bloques):
        for k, fila in enumerate(filas):
            x = x0 + (26*f if tipo and k else 0)
            for q, (gl, an) in enumerate(fila):
                for a, dx, base, col, est in gl:
                    lz.poner(a, x + dx, y - base, col)
                x += an + (ESP*f if not (tipo and k == 0 and q == 0) else 26*f - an)
            if x - ESP*f > X1 + 6: print('  se pasa del margen:', titulo, nb, k)
            reng.append(y + 5); y += p
        y += AIRE*p
    # rótulo chico arriba a la derecha: sirve para ordenarlas si se caen
    gls = [m.render_palabra(w, rng, banco, 0.62) for w in m.palabras(m.parsear('{rojo|%s: %d de %d}' % (conjunto, num, total)))]
    x = X1 - sum(a for _, a in gls) - 13*(len(gls) - 1)
    for gl, an in gls:
        for a, dx, base, col, est in gl: lz.poner(a, x + dx, 0.95*PXC - base, col)
        x += an + 13
    # a tamaño de impresión: la tinta se agranda y se le afila el borde
    Wp, Hp = round(ANCHO/2.54*DPI), round(ALTO/2.54*DPI); esc = Wp/m.W
    img = np.full((Hp, Wp, 3), 255, np.float32)
    for yr in reng:
        c = round(yr*esc); img[c-1:c+2, round(X0*esc):round(X1*esc)] = RENGLON
    for col, capa in lz.capas.items():
        if capa.max() == 0: continue
        a = np.asarray(Image.fromarray(capa.astype(np.float32), 'F').resize((Wp, Hp), Image.BICUBIC))
        a = ndimage.gaussian_filter(a, 1.1)
        a = np.clip((a - 0.30)/0.22, 0, 1)[..., None]
        img = img*(1 - a) + m.TINTA[col][0].astype(np.float32)*a
    print(f'{conjunto} {num}: letra {f:.2f}, {sum(len(b[0]) for b in bloques)} renglones', flush=True)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


ent, sal = sys.argv[1], sys.argv[2]
T = []
for ln in Path(ent).read_text(encoding='utf-8').splitlines():
    if ln.startswith('@@'):
        c, g, t, i = [s.strip() for s in ln[2:].split('|', 3)]; T.append([c, g, t, i, []])
    elif ln.strip(): T[-1][4].append(ln.strip())
rng = RngCalmo(np.random.default_rng(11)); banco = m.Banco(rng)
tot = {}; cuenta = {}
for t in T: tot[t[1]] = tot.get(t[1], 0) + 1
doc = pymupdf.open(); cm = 72/2.54; pg = None; lado = 0; previo = None
for t in T:
    cuenta[t[1]] = cuenta.get(t[1], 0) + 1
    im = tarjeta(*t, cuenta[t[1]], tot[t[1]], rng, banco)
    if lado == 0 or t[1] != previo:
        pg = doc.new_page(width=21*cm, height=29.7*cm); lado = 0
    b = io.BytesIO(); im.save(b, 'JPEG', quality=93, subsampling=0, dpi=(DPI, DPI))
    pg.insert_image(pymupdf.Rect(0, lado*ALTO*cm, 21*cm, (lado + 1)*ALTO*cm), stream=b.getvalue())
    if lado == 0: pg.draw_line((0, ALTO*cm), (21*cm, ALTO*cm), color=(.6, .6, .6), width=.4, dashes='[3 3] 0')
    lado = 1 - lado; previo = t[1]
doc.save(sal, deflate=True)
import re
for g in tot:
    n = sum(len(re.sub(r'\{rojo\||\}', '', ' '.join(t[4])).split()) for t in T if t[1] == g)
    print(g, tot[g], 'tarjetas', n, 'palabras ~%.1f min' % (n/130))
print(sal, doc.page_count, 'hojas')
