import glob,pymupdf
print(glob.glob("C:/Users/javie/Downloads/Pep Ses*"))
d=pymupdf.open(glob.glob("C:/Users/javie/Downloads/Pep Ses*1.pdf")[0]);print(len(d))
for i,p in enumerate(d):
    print(i+1,[round(v) for v in p.rect],len(p.get_text()),len(p.get_images()),repr(p.get_text()[:80]))
    z=1700/max(p.rect.width,p.rect.height); p.get_pixmap(matrix=pymupdf.Matrix(z,z)).save(f"p{i+1:02d}.png")
