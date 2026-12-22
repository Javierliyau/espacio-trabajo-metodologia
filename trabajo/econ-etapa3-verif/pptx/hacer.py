import sys, io, fitz
from pptx import Presentation
from pptx.util import Emu

src, pptx_out, pdf_out = sys.argv[1:4]
doc = fitz.open(src)
r = doc[0].rect
prs = Presentation()
prs.slide_width = Emu(12192000)
prs.slide_height = Emu(int(12192000 * r.height / r.width))
# quien expone cada lamina (guion: lamina del video = lamina E3 + 9)
quien = {1:"Ana",2:"Ana",3:"Ana",4:"Javier",5:"Javier",6:"Benjamín",7:"Benjamín",8:"Benjamín",9:"David",10:"David",11:"David"}
for i, page in enumerate(doc, 1):
    zoom = 2560 / page.rect.width
    png = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False).tobytes("png")
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(io.BytesIO(png), 0, 0, prs.slide_width, prs.slide_height)
    s.notes_slide.notes_text_frame.text = f"Expone: {quien[i]} (guion, lámina {i+9})"
prs.save(pptx_out)
doc.save(pdf_out)
print(len(doc), r.width, r.height)
# hoja de contacto para revisar
from PIL import Image
chk = Presentation(pptx_out)
ims = [Image.open(io.BytesIO(sh.image.blob)) for sl in chk.slides for sh in sl.shapes]
w, h = 640, int(640 * r.height / r.width)
hoja = Image.new("RGB", (w*3, h*4), "gray")
for k, im in enumerate(ims):
    hoja.paste(im.resize((w-4, h-4)), ((k%3)*w, (k//3)*h))
hoja.save("hoja.png")
