import io, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from PIL import Image
base = Path.home()/"OneDrive/BancoEvaluaciones/Microeconomía II"
out = Path(sys.argv[1])
pruebas = [("Control 1","Control 1","Control 1"),("Control 2","Control 2","Control 2"),
           ("PEP 1","PEP 1","PEP 1"),("Examen Suficiencia","Examen","Examen de Suficiencia")]
w = PdfWriter()
for rec, orig, titulo in pruebas:
    n = len(w.pages)
    for p in PdfReader(base/f"Reconstruidas/2026-1 {rec} - Mundaca.pdf").pages: w.add_page(p)
    w.add_outline_item(f"{titulo} 2026-1 (limpia)", n)
anexo = None
for rec, orig, titulo in pruebas:
    fotos = sorted((base/f"Originales/2026-1 {orig} - Mundaca [enunciado]").glob("p*.jpeg"))
    imgs = [Image.open(f).convert("RGB") for f in fotos]
    buf = io.BytesIO(); imgs[0].save(buf, "PDF", resolution=150, save_all=True, append_images=imgs[1:])
    n = len(w.pages)
    for p in PdfReader(buf).pages: w.add_page(p)
    if anexo is None: anexo = w.add_outline_item("Anexo: fotos originales", n)
    w.add_outline_item(f"{titulo} (fotos)", n, parent=anexo)
with open(out,"wb") as f: w.write(f)
print(len(w.pages), "paginas", out.stat().st_size//1024, "KB")
