import sys, os, pptx
p, out, slides = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')]
os.makedirs(out, exist_ok=True)
pr = pptx.Presentation(p)
for i, s in enumerate(pr.slides, 1):
    if i not in slides: continue
    k = 0
    for sh in s.shapes:
        if sh.shape_type == 13:
            k += 1
            im = sh.image
            fn = os.path.join(out, f's{i:02d}_{k}.{im.ext}')
            open(fn, 'wb').write(im.blob)
            print(fn, len(im.blob), sh.width, sh.height)
