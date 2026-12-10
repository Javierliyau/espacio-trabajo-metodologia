"""Motor de tarjetas bibliográficas con la letra del estudiante.

Uso:
    python motor.py entrada.txt salida            -> salida.pdf + salida_frente.png (+ _reverso.png)
    python motor.py entrada.txt salida --sin-renglones   (solo tinta, para imprimir sobre una tarjeta Halley real)
    python motor.py entrada.txt salida --semilla 7

Formato de entrada (texto plano, UTF-8):
    # frente / # reverso        empieza una cara (si no hay, todo va al frente)
    una línea = un párrafo      el motor corta las líneas y llena los renglones
    línea vacía                 deja un renglón en blanco
    {rojo|texto}                tinta roja (por defecto, azul)
    {onda|texto}                subrayado ondulado    {sub|texto} subrayado recto
    {rojo,onda|texto}           estilos combinados; también {chico|...}
    ^{texto}  _{texto}          anotación chica encima / debajo de la palabra anterior
    barra invertida al final    corte forzado: el párrafo sigue en el renglón siguiente
    ¦                           marca de sangría: las líneas cortadas y el párrafo
                                siguiente que empiece con ¦ se alinean ahí (A) B) C))
    >                           al inicio del párrafo: sangría de primera línea (uno por ~1 cm)
    ->  =>  <<  >>  *           flecha, flecha de anotación (↳), comillas « », estrella ★
"""
import json, math, re, sys, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

AQUI = Path(__file__).parent
# ---------------- geometría (escala de la foto: 97,2 px/cm; 20 x 12,5 cm) ----------------
PX_CM = 97.2
W, H = 1944, 1215
PITCH = 51.9
CARAS = {'frente': dict(line0=144, n=20), 'reverso': dict(line0=106, n=21)}
LX0, LX1 = 14, W - 14            # extremos de los renglones
TX0, TX1 = 30, W - 40            # zona de escritura (TX1 = meta al justificar)
TX_MAX = W - 14                  # hasta donde se estira el estudiante si no le cabe
XH, CAP, DIG, DESC, SW = 25, 40, 33, 22, 4.3   # alturas medidas en el banco y grosor del trazo
ESPACIO = 0.55 * PITCH
# ---------------- colores (balance de blancos corregido) ----------------
PAPEL = np.array([247, 248, 245], float)
RENGLON = np.array([150, 186, 230], float)
TINTA = {'azul': (np.array([62, 98, 182], float), np.array([30, 58, 140], float)),
         'rojo': (np.array([214, 70, 96], float), np.array([176, 30, 58], float))}
LOGO = np.array([92, 162, 214], float)
POR_DEFECTO = 'azul'             # color sin marca (en la hoja GoodNotes: negro)
PLANO = False                    # tinta digital plana (GoodNotes) en vez de lápiz pasta
ESP_LETRA = 0.0                  # aire extra entre letras (px)
JUSTIF = 0.65                    # cuánto se estiran los renglones hacia el margen derecho (0 = borde libre)


# ---------------- modo hoja GoodNotes: A4 vertical cuadriculado ----------------
# Medido en los PDF reales de GoodNotes del estudiante (medir_goodnotes.py, Micro clase 1 y Macro clase 8):
# página 455 x 588 pt, cuadro de 16 pt, cuadrícula gris (0.82, 0.83, 0.83); tintas negro (0,0,0),
# azul (0,.48,1), rojo (.82,0,0); el borde inferior de los trazos cae a +0,03 cuadros de la línea
# (la letra se apoya SOBRE la línea); la x mide ~2,4-2,7 pt (0,16 del cuadro); letras muy separadas.
PT = 4.5                          # px por punto
G = 16*PT                         # lado del cuadro = 72 px
F_HOJA = 0.5                      # x de 25 px del banco -> 12,5 px = 0,17 cuadro
GRILLA = np.array([209, 211, 212], float)
GROSOR = 0.0                      # engrosado del trazo tras achicar la letra (0 = no)
SUB = 1.0                         # escala del subrayado (alto, onda y grosor)
SINT_PRIMERO = set()              # caracteres que se dibujan sintéticos aunque haya glifo real
IPAD = False                      # usar el banco de la letra real del iPad (extraer_ipad.py)
IPAD_MIN = 2                      # glifos mínimos de un carácter para preferir el banco iPad
# medido en 11 PDF de GoodNotes sobre la tinta misma: x 2,5 pt; aire entre letras ~0,3 pt (muchas se
# tocan); entre palabras 3,6 pt de mediana (p25 2,4, p75 4,9). No aprieta renglones: si no cabe, baja. El banco iPad deja la x en 25 px,
# o sea 10 px por punto real.
IPAD_X_PT = 2.5


def modo_hoja():
    global W, H, TX0, TX1, TX_MAX, CARAS, TINTA, POR_DEFECTO, PLANO, ESPACIO, ESP_LETRA, OX, OY, JUSTIF, GROSOR, SUB
    global F_HOJA, IPAD
    W, H = round(455*PT), round(588*PT)
    OX = OY = 0.0                                    # en GoodNotes las líneas caen en múltiplos de 16 pt
    filas = int(H//G)
    CARAS = {'hoja': dict(line0=2*G + 2, n=filas - 3, pitch=G)}   # base 2 px bajo la línea, como en lo medido
    TX0 = 2*G; TX1 = W - 1.5*G; TX_MAX = W - G
    TINTA = {k: (np.array(c, float),)*2 for k, c in
             {'negro': (0, 0, 0), 'azul': (0, 122, 255), 'rojo': (209, 0, 0), 'verde': (0, 153, 64)}.items()}
    POR_DEFECTO = 'negro'; PLANO = True; JUSTIF = 0.0; GROSOR = 0.55; SUB = 0.55
    ESPACIO = 0.6*G/F_HOJA                           # ~0,6 cuadro entre palabras
    ESP_LETRA = 0.09*G/F_HOJA                        # ~6 px de aire entre letras
    SINT_PRIMERO.update('.•')
    if (AQUI/'banco_ipad.json').exists():           # letra real del iPad: tamaño, trazo y aire medidos
        IPAD = True
        F_HOJA = IPAD_X_PT*PT/XH                     # x de 2,5 pt = 11 px = 0,16 cuadro
        GROSOR = 0.0                                 # el trazo ya es el de la pluma de GoodNotes
        ESPACIO = 36.0                               # 3,6 pt entre palabras (unidades del banco)
        TX1 = TX_MAX                                 # borde derecho libre, sin justificar ni apretar
        ESP_LETRA = 0.0                              # el aire entre letras va en render_palabra


def papel_hoja():
    img = np.ones((H, W, 3))*255.0
    a = np.zeros((H, W))
    for x in np.arange(OX, W, G):
        a[:, int(x)] = 1; a[:, min(W - 1, int(x) + 1)] = np.maximum(a[:, min(W - 1, int(x) + 1)], 0.5)
    for y in np.arange(OY, H, G):
        a[int(y), :] = 1; a[min(H - 1, int(y) + 1), :] = np.maximum(a[min(H - 1, int(y) + 1), :], 0.5)
    img[:] = img*(1 - a[..., None]) + GRILLA*a[..., None]
    return img


# ======================= trazos sintéticos =======================
def bez(p0, p1, p2, p3, n=18):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    return list(map(tuple, (1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3))


def arco(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx*math.cos(math.radians(a)), cy + ry*math.sin(math.radians(a)))
            for a in np.linspace(a0, a1, n)]


def trazar(paths, rng, sw=SW, rellenos=(), puntos=()):
    """paths en px, x hacia la derecha, y hacia ARRIBA desde la línea base. Devuelve (alpha, base)."""
    pts = [p for pa in paths for p in pa] + [p for po in rellenos for p in po] + [p[:2] for p in puntos]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    m = sw + 3
    x0, y1 = min(xs) - m, max(ys) + m
    w = int(max(xs) - x0 + m) + 1; h = int(y1 - min(ys) + m) + 1
    S = 4
    im = Image.new('L', (w*S, h*S), 0); d = ImageDraw.Draw(im)
    j = lambda: rng.normal(0, 0.35)
    tr = lambda p: ((p[0] - x0 + j())*S, (y1 - p[1] + j())*S)
    for pa in paths:
        q = [tr(p) for p in pa]
        ww = sw * rng.uniform(0.92, 1.08)
        d.line(q, fill=255, width=int(ww*S), joint='curve')
        for c in (q[0], q[-1]):
            r = ww*S/2; d.ellipse((c[0]-r, c[1]-r, c[0]+r, c[1]+r), fill=255)
    for po in rellenos:
        d.polygon([tr(p) for p in po], fill=255)
    for (px, py, r) in puntos:
        c = tr((px, py)); d.ellipse((c[0]-r*S, c[1]-r*S, c[0]+r*S, c[1]+r*S), fill=255)
    a = np.array(im.resize((w, h), Image.LANCZOS)).astype(float) / 255
    return np.clip(a, 0, 1), int(round(y1))


def sintetico(ch, rng):
    X, C, D = XH, CAP, DIG
    flecha_cab = lambda x, y, s=1: [(x - 2*s, y + 7*s), (x + 11*s, y), (x - 2*s, y - 7*s)]
    tabla = {
        '-': dict(paths=[[(1, X*.5), (12, X*.52)]]),
        '–': dict(paths=[[(1, X*.5), (16, X*.52)]]),
        '/': dict(paths=[[(1, -3), (13, C)]]),
        '=': dict(paths=[[(1, X*.35), (14, X*.35)], [(1, X*.7), (14, X*.7)]]),
        '+': dict(paths=[[(1, X*.5), (15, X*.5)], [(8, X*.15), (8, X*.85)]]),
        '·': dict(paths=[], puntos=[(3, X*.45, 3.0)]),
        '•': dict(paths=[], puntos=[(6, X*.45, 6.5)]),
        '.': dict(paths=[], puntos=[(3, 2.5, 3.0)]),
        ';': dict(paths=[[(4, 2), (2, -6)]], puntos=[(4, 2, 2.6), (4, X*.8, 2.4)]),
        '!': dict(paths=[[(3, C), (3, 10)]], puntos=[(3, 1, 2.5)]),
        '¡': dict(paths=[[(3, X), (3, -14)]], puntos=[(3, X+8, 2.5)]),
        '?': dict(paths=[arco(9, C-9, 8, 9, 160, -40) + bez((14, C-15), (9, C-20), (8, 18), (8, 12))], puntos=[(8, 1, 2.5)]),
        '¿': dict(paths=[bez((8, X), (8, 18), (0, 10), (2, 2)) + arco(9, 2, 7, 6, 180, 330)], puntos=[(8, X+8, 2.5)]),
        "'": dict(paths=[[(3, C), (2, C-10)]]),
        '"': dict(paths=[[(3, C), (2, C-10)], [(9, C), (8, C-10)]]),
        '→': dict(paths=[[(0, X*.5), (22, X*.55)]], rellenos=[flecha_cab(20, X*.55)]),
        '↳': dict(paths=[[(2, X+8), (2, X*.35), (16, X*.35)]], rellenos=[flecha_cab(14, X*.35, .9)]),
        '★': dict(paths=[], rellenos=[[(13 + 14*math.cos(math.radians(90 + k*36)) * (1 if k % 2 == 0 else .42),
                                        13 + 14*math.sin(math.radians(90 + k*36)) * (1 if k % 2 == 0 else .42))
                                       for k in range(10)]]),
        'z': dict(paths=[[(1, X), (15, X), (4, X*.42)] + bez((4, X*.42), (16, X*.5), (17, -8), (3, -16))]),
        'k': dict(paths=[[(3, C+2), (3, 0)], [(16, X), (4, X*.4), (16, 0)]]),
        'H': dict(paths=[[(2, C), (2, 0)], [(19, C), (19, 0)], [(2, C*.5), (19, C*.5)]]),
        'J': dict(paths=[[(17, C), (17, 9)] + arco(9, 9, 8, 9, 0, -180)[1:]]),
        'K': dict(paths=[[(2, C), (2, 0)], [(18, C), (3, C*.45), (18, 0)]]),
        'M': dict(paths=[[(2, 0), (3, C), (12, C*.3), (21, C), (22, 0)]]),
        'N': dict(paths=[[(2, 0), (2, C), (18, 0), (18, C)]]),
        'Q': dict(paths=[arco(12, C/2, 11, C/2, 0, 360, 40), [(13, 8), (22, -3)]]),
        'R': dict(paths=[[(2, 0), (2, C)] + arco(2, C*.75, 15, C*.25, 90, -90)[1:], [(6, C*.5), (18, 0)]]),
        'T': dict(paths=[[(0, C), (21, C)], [(10, C), (10, 0)]]),
        'Y': dict(paths=[[(1, C), (10, C*.5)], [(20, C), (10, C*.5), (10, 0)]]),
        'Z': dict(paths=[[(1, C), (18, C), (1, 0), (19, 0)]]),
        'O': dict(paths=[arco(12, C/2, 11, C/2, 0, 360, 40)]),
        '0': dict(paths=[arco(9, D/2, 8, D/2, 0, 360, 40)]),
        '5': dict(paths=[[(15, D), (4, D), (3, D*.55)] + bez((3, D*.55), (18, D*.75), (19, -2), (1, 3))]),
        '6': dict(paths=[bez((14, D), (4, D*.8), (0, 8), (5, 1)) + arco(9, 7, 7, 7, 200, -160)]),
    }
    t = tabla.get(ch)
    if t is None:
        return None
    return trazar(t['paths'], rng, rellenos=t.get('rellenos', ()), puntos=t.get('puntos', ()))


# ======================= banco de glifos reales =======================
def limpiar(a, base, ch='a'):
    a = np.clip((a - 0.08) / 0.92, 0, 1)
    lab, n = ndimage.label(a > 0.25)
    if n > 1:
        tot = a.sum()
        for k in range(1, n + 1):
            m = lab == k
            ys, xs = np.where(m)
            borde = xs.min() == 0 or xs.max() == a.shape[1] - 1
            lejos = ys.max() < base - 2*CAP or ys.min() > base + 2*DESC
            if (borde and a[m].sum() < 0.12*tot) or lejos or a[m].sum() < 0.01*tot:
                a[ndimage.binary_dilation(m, iterations=2)] = 0
    # restos del renglón borrado: trazos claros, de 1-3 px de alto, cerca de la base
    y0, y1 = max(0, base - 4), min(a.shape[0], base + 5)
    if not ch.islower():
        y1 = y0
    fino = (a > 0.12) & ~ndimage.binary_opening(a > 0.12, structure=np.ones((4, 1)))
    resto = fino & (a < 0.65)
    resto[:y0] = False; resto[y1:] = False
    a[ndimage.binary_dilation(resto, structure=np.ones((3, 1)))& (a < 0.7)] = 0
    cols = np.where(a.max(0) > 0.08)[0]; rows = np.where(a.max(1) > 0.08)[0]
    if len(cols) == 0:
        return None
    a = a[rows.min():rows.max()+1, cols.min():cols.max()+1]
    return a, base - rows.min()


def escalar(g, f, adelgazar=True):
    a, base = g
    h, w = a.shape
    im = Image.fromarray((a*255).astype(np.uint8)).resize((max(1, round(w*f)), max(1, round(h*f))), Image.LANCZOS)
    b = np.array(im).astype(float)/255
    if adelgazar and f > 1.15:   # que el trazo no engorde al agrandar
        b = np.clip(b*1.35 - 0.3*(f - 1), 0, 1)
    return b, round(base*f)


def pegar_h(g1, g2, solape):
    (a1, b1), (a2, b2) = g1, g2
    top = max(b1, b2); bot = max(a1.shape[0]-b1, a2.shape[0]-b2)
    w = a1.shape[1] + a2.shape[1] - solape
    out = np.zeros((top+bot, w))
    out[top-b1:top-b1+a1.shape[0], :a1.shape[1]] = a1
    seg = out[top-b2:top-b2+a2.shape[0], w-a2.shape[1]:]
    np.maximum(seg, a2, out=seg)
    return out, top


def encima(g, paths, rng, quitar_sobre=None):
    """Agrega trazos (tilde, virgulilla) sobre un glifo; y hacia arriba desde la base."""
    a, base = g
    a = a.copy()
    if quitar_sobre is not None:                       # p. ej. el punto de la i
        a[:max(0, base - quitar_sobre), :] = 0
    t, tb = trazar(paths, rng, sw=SW*0.85)
    top = max(base, tb); w = max(a.shape[1], t.shape[1])
    bot = max(a.shape[0]-base, t.shape[0]-tb)
    out = np.zeros((top+bot, w))
    out[top-base:top-base+a.shape[0], :a.shape[1]] = a
    seg = out[top-tb:top-tb+t.shape[0], :t.shape[1]]
    np.maximum(seg, t, out=seg)
    return out, top


class Banco:
    def __init__(self, rng):
        self.rng = rng
        self.real = {}
        if IPAD:
            self._cargar_ipad()
        for ch, xs in json.load(open(AQUI/'glifos/banco_final.json', encoding='utf-8')).items():
            if ch in self.real:                 # ya está con la letra del iPad
                continue
            gs = []
            for b in xs:
                a = np.array(Image.open(AQUI/'glifos'/(b['f'] + '.png'))).astype(float)/255
                g = limpiar(a, b['base'], ch)
                if g is not None:
                    gs.append(g)
            if ch in 'ij':                      # el punto de la i suele perderse al recortar
                gs = [self._punto(g) for g in gs]
            if gs:
                self.real[ch] = gs
        self.ultimo = {}
        try:
            self.fuente = ImageFont.truetype('C:/Windows/Fonts/Inkfree.ttf', 44)
        except OSError:
            self.fuente = ImageFont.load_default()

    def _cargar_ipad(self):
        """Glifos de la letra real del iPad: trazo vectorial limpio, sin cuadrícula ni vecinos.
        No se les agrega punto a la i: el estudiante casi nunca la puntea."""
        for ch, xs in json.load(open(AQUI/'banco_ipad.json', encoding='utf-8')).items():
            if len(xs) < IPAD_MIN:
                continue
            gs = []
            for b in xs:
                a = np.array(Image.open(AQUI/'glifos_ipad'/(b['f'] + '.png'))).astype(float)/255
                cols = np.where(a.max(0) > 0.08)[0]; rows = np.where(a.max(1) > 0.08)[0]
                if len(cols):
                    gs.append((a[rows.min():rows.max()+1, cols.min():cols.max()+1], b['base'] - rows.min()))
            if gs:
                self.real[ch] = gs

    def _punto(self, g):
        a, base = g
        if a[:max(0, base - XH - 2)].max(initial=0) > 0.3:
            return g
        cols = np.where(a[max(0, base - XH):base].max(0) > 0.3)[0]
        cx = (cols.min() + cols.max())/2 + 1 if len(cols) else a.shape[1]/2
        t, tb = trazar([], self.rng, puntos=[(0, 0, 2.7)])
        yt = base - XH - 11 - tb                      # fila superior del punto
        top = max(0, -yt); out = np.zeros((a.shape[0] + top, max(a.shape[1], int(cx) + t.shape[1])))
        out[top:top + a.shape[0], :a.shape[1]] = a
        xs = max(0, int(cx - t.shape[1]/2)); ys = yt + top
        seg = out[ys:ys + t.shape[0], xs:xs + t.shape[1]]
        np.maximum(seg, t[:seg.shape[0], :seg.shape[1]], out=seg)
        return out, base + top

    def _real(self, ch):
        gs = self.real.get(ch)
        if not gs:
            return None
        k = self.rng.integers(len(gs))
        if len(gs) > 1 and k == self.ultimo.get(ch):
            k = (k + 1 + self.rng.integers(len(gs) - 1)) % len(gs)
        self.ultimo[ch] = k
        return gs[k]

    def glifo(self, ch):
        r = self.rng
        if ch in SINT_PRIMERO:
            s = sintetico(ch, r)
            if s is not None:
                return s
        g = self._real(ch)
        if g is not None:
            return g
        ac = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U'}
        if ch in ac:
            b = self.glifo(ac[ch]); w = b[0].shape[1]; alto = (b[1] + 8) if ch.isupper() else XH + 6
            return encima(b, [[(w*.35, alto), (w*.35 + 9, alto + 12)]], r, quitar_sobre=XH + 3 if ch == 'í' else None)
        if ch in 'ñÑ':
            b = self.glifo('n' if ch == 'ñ' else 'N'); w = b[0].shape[1]; y = (XH if ch == 'ñ' else CAP) + 8
            return encima(b, [bez((1, y), (w*.3, y + 6), (w*.6, y - 5), (w - 1, y + 2))], r)
        if ch == 'ü':
            b = self.glifo('u'); w = b[0].shape[1]
            return encima(b, [[(w*.3, XH+7), (w*.3, XH+8)], [(w*.7, XH+7), (w*.7, XH+8)]], r)
        if ch == 'w':
            return pegar_h(self.glifo('v'), self.glifo('v'), int(SW + 2))
        if ch in '«»':
            s = '<' if ch == '«' else '>'
            return pegar_h(self.glifo(s), self.glifo(s), 4)
        escala = {'S': 's', 'U': 'u', 'V': 'v', 'X': 'x', 'W': 'w', 'Ñ': 'ñ'}
        if ch in escala:
            return escalar(self.glifo(escala[ch]), CAP / XH * 0.95)
        s = sintetico(ch, r)
        if s is not None:
            return s
        if ch.isupper() and self.real.get(ch.lower()):
            return escalar(self.glifo(ch.lower()), CAP / XH * 0.95)
        # último recurso: fuente manuscrita del sistema, al grosor de la tinta
        im = Image.new('L', (80, 90), 0); ImageDraw.Draw(im).text((10, 10), ch, font=self.fuente, fill=255)
        a = np.array(im).astype(float)/255
        return limpiar(a, 10 + self.fuente.getmetrics()[0])


# ======================= lectura del formato =======================
SUST = [('->', '→'), ('=>', '↳'), ('<<', '«'), ('>>', '»')]


def parsear(texto, estilo=frozenset()):
    """Devuelve lista de items: ('c', char, estilo) | ('anot', 'arriba'/'abajo', items) | ('sangria',)."""
    out = []; i = 0
    while i < len(texto):
        c = texto[i]
        if c in '^_' and texto[i+1:i+2] == '{':
            j = cierre(texto, i+1)
            out.append(('anot', 'arriba' if c == '^' else 'abajo', parsear(texto[i+2:j], (estilo - {'onda', 'sub', 'rojo'}) | {'chico'})))
            i = j + 1; continue
        if c == '{' and '|' in texto[i:cierre(texto, i)]:
            j = cierre(texto, i); bar = texto.index('|', i)
            nuevos = {s.strip() for s in texto[i+1:bar].split(',')}
            colores = {'rojo', 'azul', 'verde', 'negro'}
            base = estilo - colores if nuevos & colores else estilo
            out += parsear(texto[bar+1:j], frozenset(base | nuevos))
            i = j + 1; continue
        if c == '¦':
            out.append(('sangria',)); i += 1; continue
        if c == '⏎':
            out.append(('salto',)); i += 1; continue
        hecho = False
        for a, b in SUST:
            if texto.startswith(a, i):
                out.append(('c', b, estilo)); i += len(a); hecho = True; break
        if hecho:
            continue
        if c == '*' and (i == 0 or texto[i-1] in ' ¦{|'):
            out.append(('c', '★', estilo)); i += 1; continue
        out.append(('c', c, estilo)); i += 1
    return out


def cierre(t, i):
    n = 0
    for k in range(i, len(t)):
        if t[k] == '{': n += 1
        elif t[k] == '}':
            n -= 1
            if n == 0:
                return k
    raise ValueError('llave sin cerrar en: ' + t[i:i+40])


def palabras(items):
    """Agrupa en palabras: cada una = dict(chars=[(c, estilo)], anots=[...], sangria=bool, espacio_antes=bool)."""
    ps = []; cur = None; sang = False; salto = False
    for it in items:
        if it[0] == 'c' and it[1] == ' ':
            cur = None; continue
        if it[0] == 'sangria':
            cur = None; sang = True; continue
        if it[0] == 'salto':
            cur = None; salto = True; continue
        if it[0] == 'anot':
            (cur or (ps[-1] if ps else None) or {}).setdefault('anots', []).append(it)
            continue
        if cur is None:
            cur = dict(chars=[], anots=[], sangria=sang, salto=salto); sang = False; salto = False; ps.append(cur)
        cur['chars'].append((it[1], it[2]))
    return ps


# ======================= composición =======================
class Lienzo:
    def __init__(self):
        self.capas = {k: np.zeros((H, W)) for k in TINTA}

    def poner(self, a, x, y, color):
        """a = alpha; (x, y) = esquina superior izquierda (float)."""
        xi, yi = int(math.floor(x)), int(math.floor(y))
        fx, fy = x - xi, y - yi
        if fx or fy:
            a = ndimage.shift(np.pad(a, 1), (fy, fx), order=1)
            xi -= 1; yi -= 1
        h, w = a.shape
        x0, y0 = max(0, xi), max(0, yi); x1, y1 = min(W, xi+w), min(H, yi+h)
        if x1 <= x0 or y1 <= y0:
            return
        sub = a[y0-yi:y1-yi, x0-xi:x1-xi]
        cap = self.capas[color][y0:y1, x0:x1]
        cap[:] = 1 - (1 - cap)*(1 - np.clip(sub, 0, 1))

    def linea(self, pts, color, sw):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        x0, y0 = min(xs) - sw - 2, min(ys) - sw - 2
        S = 4; w = int(max(xs) - x0 + sw + 3); h = int(max(ys) - y0 + sw + 3)
        im = Image.new('L', (w*S, h*S), 0); d = ImageDraw.Draw(im)
        d.line([((x - x0)*S, (y - y0)*S) for x, y in pts], fill=255, width=int(sw*S), joint='curve')
        a = np.array(im.resize((w, h), Image.LANCZOS)).astype(float)/255
        self.poner(a, x0, y0, color)


def transformar(g, rng, f=1.0):
    a, base = g
    s = f * rng.normal(1, 0.035)
    rot = rng.normal(0, 1.4)
    h, w = a.shape
    pad = 4
    a = np.pad(a, pad)
    im = Image.fromarray((a*255).astype(np.uint8))
    im = im.resize((max(1, round((w+2*pad)*s)), max(1, round((h+2*pad)*s))), Image.LANCZOS)
    im = im.rotate(rot, resample=Image.BICUBIC, expand=False)
    b = np.array(im).astype(float)/255
    if GROSOR:      # al achicar la letra el trazo queda muy fino: se engrosa como la pluma de GoodNotes
        b = np.clip(np.maximum(b, GROSOR*ndimage.maximum_filter(b, 2)), 0, 1)
    base2 = (base + pad)*s
    cols = np.where(b.max(0) > 0.06)[0]
    if len(cols):
        b = b[:, cols.min():cols.max()+1]
    return b, base2


def color_de(est):
    for c in ('rojo', 'verde', 'azul', 'negro'):
        if c in est and c in TINTA:
            return c
    return POR_DEFECTO


def render_palabra(p, rng, banco, f):
    """Devuelve lista de (alpha, dx, base_px, color) y el ancho."""
    out = []; x = 0.0; prev = None
    for c, est in p['chars']:
        ff = f * (0.62 if 'chico' in est else 1.0)
        if c in '→↳★':
            ff = max(ff, 0.85*f)
        g = transformar(banco.glifo(c), rng, ff)
        if prev is not None and IPAD:          # aire real entre letras: 0,18 pt de mediana, a veces se tocan
            x += np.clip(rng.normal(2.8, 2.6), -2.5, 9) * ff
            if c in ',.:;·' or prev in '(«' or c in ')»':
                x += 1.5*ff
        elif prev is not None:
            x += (np.clip(rng.normal(1.0, 1.0), -1.5, 4) + ESP_LETRA) * ff
            if c in ',.:;·' or prev in '(«' or c in ')»':
                x += 1.5*ff
        dy = rng.normal(0, 0.9)
        out.append((g[0], x, g[1] - dy, color_de(est), est))
        x += g[0].shape[1]
        prev = c
    return out, x


def componer(texto_cara, cara, rng, banco, f=1.0, paginar=False):
    """paginar=True (hoja): al llenarse la página sigue en una nueva y devuelve la lista de lienzos.
    En ese modo, '@pagina' fuerza página nueva y '!' al inicio pide no dejar el párrafo (título)
    en los dos últimos renglones."""
    cfg = CARAS[cara]
    lin_y = lambda k: cfg['line0'] + k*cfg.get('pitch', PITCH)
    lz = Lienzo(); hojas = [lz]
    k = 0; sangria_x = None; avisos = []
    for parr in texto_cara.split('\n'):
        if paginar:
            if parr.strip() == '@pagina' or (parr.startswith('!') and k > cfg['n'] - 3):
                if k > 0:
                    lz = Lienzo(); hojas.append(lz); k = 0
                if parr.strip() == '@pagina':
                    continue
            parr = parr[1:] if parr.startswith('!') else parr
            if not parr.strip() and k == 0:
                continue
        if not parr.strip():
            k += 1; continue
        ind = 0
        while parr.startswith('>'):
            ind += PX_CM; parr = parr[1:]
        items = parsear(parr.strip())
        ps = palabras(items)
        if not ps:
            continue
        rend = [render_palabra(p, rng, banco, f) for p in ps]
        # --- cortar en renglones ---
        x = TX0 + ind; filas = [[]]; marg = TX0; esps = 0.0
        for p, (gl, ancho) in zip(ps, rend):
            if p['salto'] and filas[-1]:
                filas.append([]); x = marg; esps = 0.0
            esp = ESPACIO * f * (0.62 if all('chico' in e for _, e in p['chars']) else 1) * (rng.uniform(0.62, 1.4) if IPAD else rng.uniform(0.8, 1.25))
            if p['sangria']:
                if filas[-1]:
                    x += esp; esps += esp
                if not filas[-1] and sangria_x is not None and x <= TX0 + ind + 1:
                    x = sangria_x
                sangria_x = x; marg = x
            elif filas[-1]:
                x += esp; esps += esp
            # cabe si apretando los espacios hasta un 45 % menos alcanza
            if x + ancho > TX_MAX + (0 if IPAD else 0.45)*esps and filas[-1]:
                filas.append([]); x = marg; esps = 0.0
            filas[-1].append([p, gl, ancho, x])
            x += ancho
        # --- justificar a medias (o apretar) y dibujar ---
        for fi, fila in enumerate(filas):
            if k >= cfg['n']:
                if not paginar:
                    avisos.append(parr[:40]); break
                lz = Lienzo(); hojas.append(lz); k = 0
            if len(fila) > 1:
                holgura = TX1 - (fila[-1][3] + fila[-1][2])
                if holgura < 0:
                    esp_fila = sum(fila[q+1][3] - fila[q][3] - fila[q][2] for q in range(len(fila) - 1))
                    extra = max(holgura, -0.45*esp_fila) / (len(fila) - 1)
                elif fi < len(filas) - 1:
                    extra = JUSTIF * holgura / (len(fila) - 1)
                else:
                    extra = 0.0
                for q, it in enumerate(fila):
                    it[3] += extra * q
            y_base = lin_y(k) + 1.0
            incl = rng.normal(0, 0.0025)
            tramos = []
            for p, gl, ancho, x0 in fila:
                yb = y_base + incl*(x0 - TX0) + rng.normal(0, 1.0)
                for a, dx, base, col, est in gl:
                    lz.poner(a, x0 + dx, yb - base, col)
                    for s in ('onda', 'sub'):
                        if s in est:
                            tramos.append((s, x0 + dx, x0 + dx + a.shape[1], yb, col))
                for tipo, lado, sub_items in p.get('anots', []):
                    an_ps = palabras(sub_items)
                    ax = x0 + (6 if lado == 'arriba' else 0)
                    ay = yb - 0.62*PITCH if lado == 'arriba' else yb + 0.6*PITCH
                    for ap in an_ps:
                        agl, aw = render_palabra(ap, rng, banco, f)
                        for a, dx, base, col, est in agl:
                            lz.poner(a, ax + dx, ay - base, col)
                        ax += aw + ESPACIO*0.62*f
            dibujar_subrayados(lz, tramos, rng)
            k += 1
    return (hojas if paginar else lz), avisos


def dibujar_subrayados(lz, tramos, rng):
    # unir tramos contiguos del mismo tipo y color
    tramos.sort(key=lambda t: (t[0], t[4], t[1]))
    uni = []
    for t in tramos:
        if uni and uni[-1][0] == t[0] and uni[-1][4] == t[4] and t[1] - uni[-1][2] < 140:
            uni[-1] = (t[0], uni[-1][1], max(uni[-1][2], t[2]), uni[-1][3], t[4])
        else:
            uni.append(t)
    for tipo, xa, xb, yb, col in uni:
        xa -= 4; xb += 4
        if tipo == 'onda':
            per = rng.uniform(24, 30)*SUB**0.5; amp = rng.uniform(3.0, 4.2)*SUB; fase = rng.uniform(0, 6.3)
            xs = np.arange(xa, xb, 2.0)
            pts = [(x, yb + 10*SUB + amp*math.sin(2*math.pi*(x - xa)/per + fase) + 0.6*math.sin(x/53)) for x in xs]
        else:
            pts = [(xa, yb + 7*SUB + rng.normal(0, 1)), (xb, yb + 7*SUB + rng.normal(0, 1))]
        lz.linea(pts, col, SW*0.85*max(SUB, 0.6))


# ======================= papel, renglones, logo =======================
def papel(cara, rng, renglones=True):
    img = np.ones((H, W, 3)) * PAPEL
    yy, xx = np.mgrid[0:H, 0:W]
    if not BLANCO:      # blanco: fondo 255 puro, sin sombra ni grano (lo pone la hoja)
        luz = 1 - 0.018*((xx/W - 0.4)**2 + (yy/H - 0.45)**2)
        img *= luz[..., None]
        grano = ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), 0.8)*1.6 + ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), 6)*5
        img += grano[..., None]
    if renglones:
        cfg = CARAS[cara]
        for k in range(cfg['n']):
            y = cfg['line0'] + k*PITCH + rng.normal(0, 0.3)
            pend = rng.normal(0, 0.0004)
            yl = y + pend*(xx[0] - W/2)
            dist = np.abs(yy[int(y)-4:int(y)+5] - yl[None, :])
            a = np.clip(1.15 - dist/1.15, 0, 1) * (0.82 + 0.1*ndimage.gaussian_filter1d(rng.normal(0, 1, W), 15))[None, :]
            a[:, :LX0] = 0; a[:, LX1:] = 0
            seg = img[int(y)-4:int(y)+5]
            seg[:] = seg*(1 - a[..., None]) + RENGLON*a[..., None]
        logo(img)
    return img


def logo(img):
    """Logo HALLEY dibujado como vector: franja celeste, letras azules en cursiva y estrella a medio rellenar."""
    S = 4; w, h = 190, 56
    capa = Image.new('RGBA', (w*S, h*S), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    sup = bez((2, 30), (40, 18), (90, 12), (138, 13)); inf = bez((138, 36), (90, 37), (40, 38), (4, 35))
    d.polygon([(x*S, y*S) for x, y in sup + inf], fill=(165, 203, 232, 215))
    try:
        fu = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 19*S)
    except OSError:
        fu = ImageFont.load_default()
    txt = Image.new('RGBA', (130*S, 34*S), (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((6*S, 2*S), 'HALLEY', font=fu, fill=(48, 110, 178, 255))
    txt = txt.transform(txt.size, Image.AFFINE, (1, 0.28, -4*S, 0, 1, 0), resample=Image.BICUBIC)
    txt = txt.rotate(1.5, resample=Image.BICUBIC, center=(0, txt.size[1]))
    capa.alpha_composite(txt, (16*S, 11*S))
    cx, cy, R, r = 158, 27, 24, 10
    est = [(cx + (R if k % 2 == 0 else r)*math.cos(math.radians(-90 + k*36 + 8)),
            cy + (R if k % 2 == 0 else r)*math.sin(math.radians(-90 + k*36 + 8))) for k in range(10)]
    d.line([(x*S, y*S) for x, y in est + est[:1]], fill=(70, 145, 205, 255), width=int(2.6*S), joint='curve')
    mitad = Image.new('L', capa.size, 0)
    ImageDraw.Draw(mitad).polygon([(x*S, y*S) for x, y in est], fill=255)
    ImageDraw.Draw(mitad).rectangle((int((cx + 1)*S), 0, w*S, h*S), fill=0)
    llena = Image.new('RGBA', capa.size, (40, 100, 172, 255)); llena.putalpha(mitad)
    capa.alpha_composite(llena)
    capa = np.array(capa.resize((w, h), Image.LANCZOS)).astype(float)
    a = capa[..., 3:4]/255*0.92; rgb = capa[..., :3]
    x0, y0 = W - w - 40, H - h - 4
    seg = img[y0:y0+h, x0:x0+w]
    seg[:] = seg*(1 - a) + rgb*a


def entintar(img, lz, rng):
    tex = 1.0 if PLANO else 1 - 0.10*np.clip(ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), 1.2)*2.2, -1, 1)
    for col, (borde, nucleo) in TINTA.items():
        a = np.clip(lz.capas[col]*tex, 0, 1)
        tinta = borde[None, None, :]*(1 - a[..., None]) + nucleo[None, None, :]*a[..., None]
        img[:] = img*(1 - a[..., None]) + tinta*a[..., None]
    return img


# ======================= principal =======================
def leer(ruta):
    caras = {}; actual = 'frente'; buf = []
    for ln in Path(ruta).read_text(encoding='utf-8').splitlines():
        m = re.match(r'^#\s*(frente|reverso)\s*$', ln.strip(), re.I)
        if m:
            if buf:
                caras[actual] = '\n'.join(buf)
            actual = m.group(1).lower(); buf = []
        elif not ln.startswith('%'):
            if buf and buf[-1].endswith(chr(92)):
                buf[-1] = buf[-1][:-1].rstrip() + ' ⏎' + ln
            else:
                buf.append(ln)
    if buf:
        caras[actual] = '\n'.join(buf)
    return {k: v.strip('\n') for k, v in caras.items()}


def main():
    args = sys.argv[1:]
    sin = '--sin-renglones' in args
    sem = int(args[args.index('--semilla')+1]) if '--semilla' in args else 11
    pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i-1] != '--semilla')]
    entrada, salida = pos[0], pos[1]
    rng = np.random.default_rng(sem)
    if '--hoja' in args:
        modo_hoja()
    banco = Banco(rng)
    if '--hoja' in args:
        hoja(entrada, salida, rng, banco)
        return
    paginas = []
    for cara, txt in leer(entrada).items():
        for f in (1.0, 0.95, 0.9, 0.85, 0.8, 0.75):     # achica la letra si no cabe
            lz, avisos = componer(txt, cara, rng, banco, f)
            if not avisos:
                break
        if avisos:
            print(f'[{cara}] no cabe ni con la letra al 75 %: quedan fuera {len(avisos)} renglones')
        elif f < 1:
            print(f'[{cara}] la letra se achicó al {round(f*100)} % para que cupiera')
        img = entintar(papel(cara, rng, not sin), lz, rng)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        im = im.resize((2362, 1476), Image.LANCZOS)    # 20 x 12,5 cm a 300 dpi
        im.save(f'{salida}_{cara}.png', dpi=(300, 300))
        paginas.append(im)
        print(f'[{cara}] listo -> {salida}_{cara}.png')
    paginas[0].save(f'{salida}.pdf', save_all=True, append_images=paginas[1:], resolution=300)
    print(f'PDF -> {salida}.pdf ({len(paginas)} pág., 20 x 12,5 cm)')


def hoja(entrada, salida, rng, banco):
    """Hojas A4 verticales cuadriculadas tipo GoodNotes, varias páginas, un solo PDF."""
    modo_hoja()
    txt = '\n'.join(leer(entrada).values())
    print(f'letra: {"banco iPad (trazo real)" if IPAD else "banco Halley"}, escala {F_HOJA:.3f}', flush=True)
    hojas, _ = componer(txt, 'hoja', rng, banco, F_HOJA, paginar=True)
    paginas = []
    for i, lz in enumerate(hojas, 1):
        img = entintar(papel_hoja(), lz, rng)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        if i <= 3 or '--png' in sys.argv:
            im.save(f'{salida}_p{i:02d}.png')
        paginas.append(im)
        print(f'pág. {i} lista', flush=True)
    paginas[0].save(f'{salida}.pdf', save_all=True, append_images=paginas[1:], resolution=72*PT)
    print(f'PDF -> {salida}.pdf ({len(paginas)} pág., 455 x 588 pt cuadriculado como GoodNotes)')


BLANCO = '--blanco' in sys.argv
PAPEL_BLANCO = np.array([255, 255, 255], float)
PAPEL_AMARILLO = np.array([249, 246, 224], float)   # crema medido en la foto del 10-12 (papel 207,208,195 normalizado)


DPI_T = 600   # salida de las tarjetas: 600 dpi, JPEG 97 sin submuestreo de color (calidad de impresión)


def tarjetas(entrada, salida, rng, banco, ipad=False):
    """Apuntes largos en tarjetas Halley (crema), una tras otra, letra de lápiz pasta.
    Títulos en rojo (sin subrayar), rótulos en negrita en rojo (como en las tarjetas del estudiante),
    el resto en azul. Normal: 20 x 12,5 cm, 2 por hoja A4. ipad=True: 21 x 17,95 cm (alto = ancho del
    iPad 10), una por hoja A4 pegada arriba: los bordes de arriba y de los lados son los de la hoja y
    solo se corta abajo, en la línea punteada."""
    global PAPEL, W, H, TX0, TX1, TX_MAX, LX0, LX1
    import fitz, io
    PAPEL = PAPEL_BLANCO if BLANCO else PAPEL_AMARILLO
    cm = 72/2.54
    if ipad:
        ancho, alto = 21.0, 17.95
        W, H = round(ancho*PX_CM), round(alto*PX_CM)
        LX0, LX1 = 0, W
        TX0, TX1, TX_MAX = round(0.75*PX_CM), W - round(0.85*PX_CM), W - round(0.7*PX_CM)
        line0 = round(1.25*PX_CM)
        n = int((H - line0 - 0.75*PX_CM)//PITCH) + 1
        CARAS['tarjeta'] = dict(line0=line0, n=n)
    else:
        ancho, alto = 20.0, 12.5
        CARAS['tarjeta'] = dict(line0=CARAS['reverso']['line0'], n=CARAS['reverso']['n'])
    txt = '\n'.join(leer(entrada).values())
    txt = txt.replace('{azul|', '{rojo|')       # títulos en rojo sin subrayar
    hojas, _ = componer(txt, 'tarjeta', rng, banco, 1.0, paginar=True)
    doc = fitz.open(); a4 = fitz.open()
    for i, lz in enumerate(hojas, 1):
        img = entintar(papel('tarjeta', rng), lz, rng)
        px = (round(ancho/2.54*DPI_T), round(alto/2.54*DPI_T))
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize(px, Image.LANCZOS)
        if i <= 2 or '--png' in sys.argv:
            im.save(f'{salida}_t{i:02d}.png')
        buf = io.BytesIO(); im.save(buf, 'JPEG', quality=97, subsampling=0, dpi=(DPI_T, DPI_T)); jpg = buf.getvalue()
        pg = doc.new_page(width=ancho*cm, height=alto*cm); pg.insert_image(pg.rect, stream=jpg)
        if ipad:
            h4 = a4.new_page(width=21*cm, height=29.7*cm)
            h4.insert_image(fitz.Rect(0, 0, 21*cm, alto*cm), stream=jpg)
            h4.draw_line((0, alto*cm), (21*cm, alto*cm), color=(0.6, 0.6, 0.6), width=0.4, dashes='[3 2] 0')
            h4.insert_text((0.75*cm, alto*cm + 0.5*cm), 'cortar aqui (17,95 cm = ancho del iPad)', fontsize=7, color=(0.6, 0.6, 0.6))
        else:
            if i % 2 == 1:
                h4 = a4.new_page(width=21*cm, height=29.7*cm)
            y0 = (1.6 if i % 2 == 1 else 15.6)*cm
            h4.insert_image(fitz.Rect(0.5*cm, y0, 20.5*cm, y0 + 12.5*cm), stream=jpg)
            h4.draw_rect(fitz.Rect(0.5*cm, y0, 20.5*cm, y0 + 12.5*cm), color=(0.75, 0.75, 0.75), width=0.3, dashes='[2 2] 0')
        print(f'tarjeta {i} lista', flush=True)
    doc.save(f'{salida}.pdf', deflate=True); a4.save(f'{salida}-imprimir-a4.pdf', deflate=True)
    print(f'PDF -> {salida}.pdf ({len(hojas)} tarjetas de {ancho:g} x {alto:g} cm) y {salida}-imprimir-a4.pdf ({a4.page_count} hojas A4)')


if __name__ == '__main__':
    if '--tarjetas' in sys.argv:
        _a = [a for a in sys.argv[1:] if not a.startswith('--')]
        _rng = np.random.default_rng(11)
        tarjetas(_a[0], _a[1], _rng, Banco(_rng), ipad='--ipad' in sys.argv)
    else:
        main()
