import os, shutil, zipfile, io, glob
import pymupdf
from pptx import Presentation
T = r'C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii'
V = T + '/etapa-3/entrega-v2-jorge'
D = T + '/etapa-3/para-drive'
Z = T + '/etapa-3/Econometria_para_Drive.zip'
shutil.copy('tex/laminas_etapa3.pdf', V + '/laminas_etapa3.pdf')
shutil.copy('tex/laminas_etapa3.pdf', V + '/laminas_solo_etapa3.pdf')

doc = pymupdf.open(V + '/laminas_etapa3.pdf')
prs = Presentation(V + '/presentacion_etapa3.pptx')
assert len(prs.slides) == len(doc) == 11
for i, s in enumerate(prs.slides):
    pics = [sh for sh in s.shapes if sh.shape_type == 13]
    assert len(pics) == 1
    rid = pics[0]._element.blipFill.blip.rEmbed
    z = 2560 / doc[i].rect.width
    s.part.related_part(rid)._blob = doc[i].get_pixmap(matrix=pymupdf.Matrix(z, z)).tobytes('png')
prs.save(V + '/presentacion_etapa3.pptx')

e2 = pymupdf.open(T + '/etapa-2/enviado/PPT etapa 2 Econometria.pdf')
out = pymupdf.open(); out.insert_pdf(e2); out.insert_pdf(doc)
out.save(V + '/laminas_video_etapas_2_y_3.pdf', garbage=3, deflate=True)
print('combinado', len(out))

n = 0
for root, _, files in os.walk(D):
    for f in files:
        src = os.path.join(V, f)
        if os.path.exists(src) and 'ya enviada' not in root:
            shutil.copy(src, os.path.join(root, f)); n += 1
print('copiados', n)
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(D):
        for f in files:
            p = os.path.join(root, f)
            zf.write(p, os.path.relpath(p, D))
with zipfile.ZipFile(Z) as zf:
    assert zf.testzip() is None
    for i in zf.infolist():
        igual = os.path.exists(os.path.join(V, os.path.basename(i.filename)))
        mismo = igual and zf.read(i.filename) == open(os.path.join(V, os.path.basename(i.filename)), 'rb').read()
        print(i.filename, i.file_size, 'igual a entrega' if mismo else ('DISTINTO' if igual else '-'))

# montaje del pptx para revisar
from PIL import Image
prs = Presentation(V + '/presentacion_etapa3.pptx')
m = Image.new('RGB', (1500, 4 * 281), 'white')
for i, s in enumerate(prs.slides):
    pic = [sh for sh in s.shapes if sh.shape_type == 13][0]
    im = Image.open(io.BytesIO(pic.image.blob)).convert('RGB').resize((498, 280))
    m.paste(im, ((i % 3) * 501, (i // 3) * 282))
    print(i + 1, s.notes_slide.notes_text_frame.text[:60])
m.save('montaje.png')
