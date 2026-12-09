"""Banco de glifos de la letra REAL del estudiante en el iPad (GoodNotes, trazos vectoriales).
Uso: python extraer_ipad.py muestras/*.pdf
- Cada palabra viene de la capa OCR invisible del PDF (get_text('words')).
- Los trazos de tinta de la palabra se agrupan por solape en x (el estudiante escribe letra separada).
  Si hay tantos grupos como letras, se asigna una letra a cada grupo.
- La etiqueta OCR se valida contra el vocabulario de las clases registradas (con corrección m<->n,
  porque el OCR de Apple lee su 'n' como 'm').
- Cada glifo se re-dibuja solo (sin vecinos, cuadrícula ni resaltador) y se rasteriza a una escala
  que deja la x de 25 px (= XH del motor). Formato de salida igual al de glifos/banco_final.json.
"""
import sys, json, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
import pymupdf as fitz
from PIL import Image

AQUI = Path(__file__).parent
OUT = AQUI/'glifos_ipad'; OUT.mkdir(exist_ok=True)
XH_PX = 25
BAJAN = set('gjpqyf,;')          # letras que bajan de la línea
ALTAS = set('bdfhklt') | set('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
CHICAS = set('acemnorsuvwxz')


def sin_tilde(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def vocabulario():
    v = Counter()
    for p in Path('C:/Proyecto Metodologia de estudio/datos/clases').glob('*.md'):
        for w in re.findall(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+', p.read_text(encoding='utf-8', errors='ignore')):
            v[sin_tilde(w.lower())] += 1
    return {w for w, n in v.items() if n >= 1}


def validar(w, voc):
    """Devuelve la palabra corregida (solo letras/dígitos) o None. Palabras con puntuación pegada
    se descartan: la coma o el paréntesis quedarían dentro del glifo de la última letra."""
    if not w or not re.fullmatch(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+', w):
        return None
    if w.isdigit():
        return w
    k = sin_tilde(w.lower())
    if k in voc:
        return w
    # el OCR lee 'n' como 'm': prueba todas las combinaciones (pocas)
    pos = [i for i, c in enumerate(w) if c in 'mn']
    if 0 < len(pos) <= 4:
        for mask in range(1, 1 << len(pos)):
            l = list(w)
            for j, i in enumerate(pos):
                if mask >> j & 1:
                    l[i] = 'n' if l[i] == 'm' else 'm'
            c = ''.join(l)
            if sin_tilde(c.lower()) in voc:
                return c
    return None


def es_tinta(d):
    if d['type'] != 'f' or d.get('fill') is None:
        return False
    c = d['fill']
    if min(c) > 0.78:                       # blanco / cuadrícula
        return False
    if c[0] > 0.9 and c[1] > 0.9:           # resaltador amarillo
        return False
    return True


def grupos(trazos):
    """Agrupa trazos por solape en x (con unión transitiva)."""
    ts = sorted(trazos, key=lambda d: d['rect'].x0)
    gs = []
    for d in ts:
        r = d['rect']
        if gs:
            g = gs[-1]; x1 = max(t['rect'].x1 for t in g)
            ancho = min(r.width, x1 - min(t['rect'].x0 for t in g))
            sol = x1 - r.x0
            if sol > 0.25*max(0.3, ancho) or r.width < 0.6 and sol > 0:   # puntos/tildes encima
                g.append(d); continue
        gs.append([d])
    return gs


def dibujar(paths, escala, margen=1.0):
    rs = fitz.Rect(paths[0]['rect'])
    for p in paths[1:]:
        rs |= p['rect']
    rs = fitz.Rect(rs.x0 - margen, rs.y0 - margen, rs.x1 + margen, rs.y1 + margen)
    doc = fitz.open(); pg = doc.new_page(width=rs.width, height=rs.height)
    sh = pg.new_shape(); o = rs.tl
    for p in paths:
        for it in p['items']:
            if it[0] == 'l':
                sh.draw_line(it[1] - o, it[2] - o)
            elif it[0] == 'c':
                sh.draw_bezier(it[1] - o, it[2] - o, it[3] - o, it[4] - o)
            elif it[0] == 're':
                sh.draw_rect(it[1] - o)
            elif it[0] == 'qu':
                q = it[1]; sh.draw_quad(fitz.Quad(q.ul - o, q.ur - o, q.ll - o, q.lr - o))
        sh.finish(fill=(0, 0, 0), color=None, even_odd=p.get('even_odd', False),
                  closePath=p.get('closePath', True))
    sh.commit()
    pix = pg.get_pixmap(matrix=fitz.Matrix(escala, escala), colorspace=fitz.csGRAY, alpha=False)
    a = 255 - np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    return a, rs


def color_nombre(c):
    c = tuple(round(x, 2) for x in c)
    return {(0.0, 0.0, 0.0): 'negro', (0.82, 0.0, 0.0): 'rojo', (0.0, 0.48, 1.0): 'azul'}.get(c, 'otro')


MAYUS_OK = set('HILS')   # D y T salían mezcladas con '1)' y π      # las demás mayúsculas del OCR resultaron ser otra cosa (β, μ, flechas, x)


def descriptor(a, base, n=16):
    """Forma (tinta recortada, centrada y sin media, para que el coseno discrimine) + posición
    respecto de la línea base (arriba/abajo en x-alturas) + ancho relativo."""
    from scipy import ndimage
    m = a > 60
    ys, xs = np.where(m)
    if len(ys) == 0:
        return np.zeros(n*n + 3), 0.0
    c = a[ys.min():ys.max()+1, xs.min():xs.max()+1].astype(float)
    h, w = c.shape; L = max(h, w)
    sq = np.zeros((L, L)); sq[(L - h)//2:(L - h)//2 + h, (L - w)//2:(L - w)//2 + w] = c
    v = np.array(Image.fromarray(sq.astype(np.uint8)).resize((n, n), Image.BILINEAR), float)
    v = ndimage.gaussian_filter(v, 0.7).ravel(); v -= v.mean(); v /= np.linalg.norm(v) + 1e-9
    geo = np.array([(base - ys.min())/XH_PX, (ys.max() - base)/XH_PX, w/XH_PX])*0.25
    out = np.concatenate([v, geo])
    return out/np.linalg.norm(out), w/XH_PX


def filtrar(xs):
    """Marca como malos los glifos lejos de la forma típica de su carácter (recortes mal etiquetados)."""
    if len(xs) < 4:
        return [True]*len(xs)
    ds = [descriptor(a, b) for a, b, *_ in xs]
    V = np.array([d[0] for d in ds]); R = np.array([d[1] for d in ds])
    tip = np.median(V @ V.T, axis=1)                # parecido típico con los demás
    mad = np.median(np.abs(tip - np.median(tip))) + 1e-6
    corte = np.median(tip) - 4.0*1.4826*mad
    rm = np.median(R)
    H = np.array([np.ptp(np.where((a > 60).any(1))[0]) if (a > 60).any() else 0 for a, *_ in xs], float)
    hm = np.median(H)
    # posición vertical: arriba y abajo de la tinta respecto de la línea base (en x-alturas)
    P = []
    for a, base, *_ in xs:
        ys = np.where((a > 60).any(1))[0]
        P.append(((base - ys.min())/XH_PX, (ys.max() - base)/XH_PX) if len(ys) else (0, 0))
    P = np.array(P); pm = np.median(P, axis=0)
    dp = np.abs(P - pm).max(1)
    return [bool(t >= corte and 0.5*rm <= r <= 1.9*rm and 0.6*hm <= h <= 1.6*hm and d <= 0.4)
            for t, r, h, d in zip(tip, R, H, dp)]


PARECIDOS = [set(x) for x in ('l1Iij|', 'o0Oaá', 'sS5', 'cC', 'xX', 'uUv', 'z2Z', 'gq9', 'tf', 'nm', 'DO0', 'ñn', 'óo')]


def clasificar(pre):
    """Filtro por clase + verificación cruzada: si un glifo se parece más a la forma típica de OTRA
    letra (no confundible) que a la suya, es un recorte mal etiquetado."""
    D = {ch: [descriptor(a, b) for a, b, *_ in xs] for ch, xs in pre.items()}
    ok = {ch: filtrar(xs) for ch, xs in pre.items()}
    medias = {}
    for ch, ds in D.items():
        V = np.array([d[0] for d, k in zip(ds, ok[ch]) if k])
        if len(V) >= 4:
            m = V.mean(0); medias[ch] = m/np.linalg.norm(m)
    cs = list(medias); M = np.array([medias[c] for c in cs])
    for ch, ds in D.items():
        if ch not in medias:
            continue
        conf = set().union(*[g for g in PARECIDOS if ch in g]) | {ch}
        otras = [i for i, c in enumerate(cs) if c not in conf]
        for k, (v, _) in enumerate(ds):
            if not ok[ch][k]:
                continue
            s = M @ v; propia = s[cs.index(ch)]
            if otras and s[otras].max() > propia:
                ok[ch][k] = False
    return ok


def main(pdfs):
    voc = vocabulario()
    cand = []          # (doc, ch, paths, baseline_pt, palabra, color)
    xh_doc = {}
    stats = Counter()
    gaps_letra, gaps_pal = defaultdict(list), defaultdict(list)
    for ruta in pdfs:
        doc = fitz.open(ruta); nombre = Path(ruta).stem
        xhs = []
        for pn, pg in enumerate(doc):
            tinta = [d for d in pg.get_drawings() if es_tinta(d) and d['rect'].height < 20 and d['rect'].width < 30]
            ws = pg.get_text('words')
            prev = None
            for x0, y0, x1, y1, w, b, l, n in ws:
                stats['palabras'] += 1
                caja = fitz.Rect(x0 - 0.6, y0 - 2.5, x1 + 0.6, y1 + 2.5)
                tr = [d for d in tinta if caja.contains(fitz.Point((d['rect'].x0 + d['rect'].x1)/2,
                                                                   (d['rect'].y0 + d['rect'].y1)/2))]
                if not tr:
                    continue
                gs = grupos(tr)
                # espacio entre palabras del mismo renglón
                if prev and prev[0] == (b, l) and n == prev[1] + 1:
                    gaps_pal[nombre].append(min(t['rect'].x0 for t in tr) - prev[2])
                prev = ((b, l), n, max(t['rect'].x1 for t in tr))
                pal = validar(w, voc)
                if pal is None:
                    stats['no_valida'] += 1; continue
                if len(gs) != len(pal):
                    stats['n_distinto'] += 1; continue
                stats['ok'] += 1
                # línea base de la palabra: fondo mediano de las letras que no bajan
                fondos = [max(t['rect'].y1 for t in g) for g, c in zip(gs, pal) if c.lower() not in BAJAN]
                if not fondos:
                    continue
                base = float(np.median(fondos))
                for g, c in zip(gs, pal):
                    ch = sin_tilde(c) if c not in 'ñÑ' else c
                    if c.lower() in CHICAS and not any(t['rect'].height < 1.2 and t['rect'].y1 < base - 2 for t in g):
                        xhs.append(base - min(t['rect'].y0 for t in g))
                    # ¿lleva tilde dibujada? (trazo chico y alto, separado)
                    tilde = sin_tilde(c) in 'aeou' and any(
                        t['rect'].y1 < base - 0.9*np.median(xhs or [2.4]) - 0.2 and t['rect'].height < 1.6 for t in g)
                    if tilde:
                        ch = {'a': 'á', 'e': 'é', 'o': 'ó', 'u': 'ú'}.get(ch, ch)
                    col = color_nombre(g[0]['fill'])
                    cand.append((nombre, ch, g, base, pal, col))
                for g1, g2 in zip(gs, gs[1:]):
                    gaps_letra[nombre].append(min(t['rect'].x0 for t in g2) - max(t['rect'].x1 for t in g1))
        xh_doc[nombre] = float(np.median(xhs))
        print(f'{nombre}: x = {xh_doc[nombre]:.2f} pt; aire entre letras mediana '
              f'{np.median(gaps_letra[nombre]):.2f} pt (p25 {np.percentile(gaps_letra[nombre],25):.2f}, '
              f'p75 {np.percentile(gaps_letra[nombre],75):.2f}); entre palabras mediana '
              f'{np.median(gaps_pal[nombre]):.2f} pt (p25 {np.percentile(gaps_pal[nombre],25):.2f}, '
              f'p75 {np.percentile(gaps_pal[nombre],75):.2f})')
    print(dict(stats))
    for f in OUT.glob('*.png'):
        f.unlink()
    pre = defaultdict(list)
    for nombre, ch, g, base, pal, col in cand:
        esc = XH_PX / xh_doc[nombre]                 # px por pt para que la x mida 25 px
        a, rs = dibujar(g, esc)
        if a.max() < 60:
            continue
        pre[ch].append((a, round((base - rs.y0)*esc), pal, col, nombre))
    buenos = clasificar(pre)
    banco = defaultdict(list); cont = Counter(); fuera = Counter()
    for ch, xs in pre.items():
        if ch.isupper() and ch not in MAYUS_OK:
            fuera[ch] += len(xs); continue
        for (a, b, pal, col, nombre), ok in zip(xs, buenos[ch]):
            if not ok:
                fuera[ch] += 1; continue
            cont[ch] += 1
            f = f'{nombre}_{ord(ch):04x}_{cont[ch]:03d}'
            Image.fromarray(a).save(OUT/(f + '.png'))
            banco[ch].append(dict(ch=ch, f=f, base=b, w=a.shape[1], h=a.shape[0],
                                  palabra=pal, color=col, x_pt=round(xh_doc[nombre], 3)))
    print('descartados por forma:', ' '.join(f'{c}:{n}' for c, n in sorted(fuera.items())))
    med = {n: dict(x_pt=xh_doc[n], letra_pt=float(np.median(gaps_letra[n])),
                   palabra_pt=float(np.median(gaps_pal[n]))) for n in xh_doc}
    json.dump(dict(banco), open(AQUI/'banco_ipad.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(med, open(AQUI/'medidas_ipad.json', 'w', encoding='utf-8'), indent=1)
    print(f'{sum(cont.values())} glifos, {len(cont)} caracteres:')
    print(' '.join(f'{c}:{n}' for c, n in sorted(cont.items())))


if __name__ == '__main__':
    main(sys.argv[1:])
