import json, sys
from PIL import Image, ImageDraw
b = json.load(open('banco_ipad.json', encoding='utf-8'))
ch = sys.argv[1]; xs = b[ch]; C = 46; N = 25
im = Image.new('L', (C*N, C*((len(xs)+N-1)//N)), 255); dr = ImageDraw.Draw(im)
for k, e in enumerate(xs):
    g = Image.eval(Image.open(f"glifos_ipad/{e['f']}.png"), lambda v: 255-v)
    x, y = (k % N)*C, (k//N)*C
    im.paste(g.crop((0, 0, min(g.width, C-2), min(g.height, C-2))), (x, y + max(0, 34 - e['base'])))
    dr.text((x+1, y+34), str(k), fill=150)
im.save(sys.argv[2])
