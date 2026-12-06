import sys, numpy as np, motor
from PIL import Image, ImageDraw
b = motor.Banco(np.random.default_rng(0))
chars = sys.argv[1]; out = sys.argv[2]
CW, RH, N = 44, 80, 24
im = Image.new('L', (30 + N*CW, RH*len(chars)), 255); d = ImageDraw.Draw(im)
for r, ch in enumerate(chars):
    d.text((4, r*RH + 30), ch, fill=0)
    for k, (a, base) in enumerate(b.real.get(ch, [])[:N]):
        s = min(1, (CW-4)/a.shape[1], (RH-14)/a.shape[0])
        g = Image.fromarray(((1-a)*255).astype(np.uint8)).resize((max(1, int(a.shape[1]*s)), max(1, int(a.shape[0]*s))))
        y = r*RH + int(52 - base*s)
        im.paste(g, (30 + k*CW, max(r*RH, y)))
        d.text((30 + k*CW, r*RH + 66), str(k), fill=120)
        d.line((30 + k*CW, r*RH + 52, 30 + k*CW + CW - 6, r*RH + 52), fill=190)
im.save(out)
