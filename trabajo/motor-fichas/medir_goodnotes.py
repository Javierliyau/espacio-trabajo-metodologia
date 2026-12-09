"""Mide la letra real del estudiante en un PDF exportado de GoodNotes (trazos vectoriales).
Uso: python medir_goodnotes.py archivo.pdf [pag ...]
Reporta: tamaño de página, cuadrícula, grosor y colores de tinta, y dónde cae la base de cada
renglón respecto de la línea de la cuadrícula (en fracción del cuadro).
"""
import sys
from collections import Counter
import pymupdf as fitz
import numpy as np

doc = fitz.open(sys.argv[1])
pags = [int(x) for x in sys.argv[2:]] or range(min(len(doc), 6))
for pn in pags:
    pg = doc[pn]
    print(f'== pág {pn}  {pg.rect.width:.0f} x {pg.rect.height:.0f} pt')
    dr = pg.get_drawings()
    finos, tinta = [], []
    for d in dr:
        r = d['rect']; w = d.get('width') or 0; c = d.get('color') or d.get('fill')
        if c is None:
            continue
        if (r.width > pg.rect.width*0.9 and r.height < 1) or (r.height > pg.rect.height*0.9 and r.width < 1):
            finos.append((r, w, c))
        else:
            tinta.append((r, w, tuple(round(x, 2) for x in c)))
    hs = sorted({round(r.y0, 1) for r, _, _ in finos if r.height < 1})
    if len(hs) > 3:
        paso = np.median(np.diff(hs))
        print(f'  cuadrícula: {len(hs)} líneas horiz., paso {paso:.2f} pt, color {finos[0][2]}, grosor {finos[0][1]}')
    else:
        paso = 16.0
        print('  cuadrícula no vectorial (¿imagen?); asumo 16 pt')
        hs = list(np.arange(0, pg.rect.height, 16.0))
    print(f'  trazos de tinta: {len(tinta)}; grosores {Counter(round(w, 2) for _, w, _ in tinta).most_common(4)}')
    print(f'  colores {Counter(c for _, _, c in tinta).most_common(5)}')
    # alturas de trazo y posición del borde inferior respecto de la línea de cuadrícula
    hs_a = np.array(hs)
    alt = np.array([r.height for r, _, _ in tinta if 0.5 < r.height < paso*1.5 and r.width < paso*1.5])
    if len(alt):
        print(f'  alto de trazo (pt): p25 {np.percentile(alt, 25):.2f}  mediana {np.median(alt):.2f}  p75 {np.percentile(alt, 75):.2f}  (cuadro {paso:.1f})')
    fondos = []
    for r, _, _ in tinta:
        if 1.5 < r.height < paso and r.width < paso:
            k = np.argmin(np.abs(hs_a - r.y1)); fondos.append((r.y1 - hs_a[k])/paso)
    if fondos:
        f = np.array(fondos)
        print('  borde inferior del trazo − línea más cercana (en cuadros): ' +
              '  '.join(f'p{q} {np.percentile(f, q):+.2f}' for q in (10, 25, 50, 75, 90)))
        hist = np.histogram(f, bins=np.linspace(-0.5, 0.5, 11))[0]
        print('  histograma (-0.5..+0.5):', list(hist))

