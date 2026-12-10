"""Tarjetas 20x12,5 (PDF de una por página) -> A4 con 2 por hoja pegadas arriba a la izquierda.
Uso: python a4_halley.py tarjetas.pdf salida.pdf [dpi]   (dpi < 600 = copia liviana)"""
import sys, io, pymupdf
from PIL import Image
cm = 72/2.54; gris = (0.6, 0.6, 0.6)
src, dst = pymupdf.open(sys.argv[1]), pymupdf.open()
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 600
for i, p in enumerate(src):
    if i % 2 == 0:
        pg = dst.new_page(width=21*cm, height=29.7*cm)
        pg.draw_line((20*cm, 0), (20*cm, 25*cm), color=gris, width=0.4, dashes='[3 2] 0')
    y0 = (0 if i % 2 == 0 else 12.5)*cm
    r = pymupdf.Rect(0, y0, 20*cm, y0 + 12.5*cm)
    if dpi >= 600:
        pg.show_pdf_page(r, src, i)
    else:
        im = Image.open(io.BytesIO(src.extract_image(p.get_images()[0][0])['image']))
        im = im.resize((round(20/2.54*dpi), round(12.5/2.54*dpi)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=88, dpi=(dpi, dpi)); pg.insert_image(r, stream=b.getvalue())
    pg.draw_line((0, y0 + 12.5*cm), (21*cm, y0 + 12.5*cm), color=gris, width=0.4, dashes='[3 2] 0')
dst.save(sys.argv[2], deflate=True, garbage=3)
print(sys.argv[2], src.page_count, 'tarjetas', dst.page_count, 'hojas')
