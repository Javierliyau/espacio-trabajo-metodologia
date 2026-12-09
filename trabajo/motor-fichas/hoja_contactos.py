import json, sys
from PIL import Image, ImageDraw
b = json.load(open('banco_ipad.json', encoding='utf-8'))
chars = sys.argv[2] if len(sys.argv) > 2 else ''.join(sorted(b))
N = 18; C = 62
im = Image.new('L', (C*(N+1), C*len(chars)), 255); dr = ImageDraw.Draw(im)
for r, ch in enumerate(chars):
    dr.text((8, r*C + 20), ch, fill=0)
    for k, e in enumerate(b.get(ch, [])[:N]):
        g = Image.open(f"glifos_ipad/{e['f']}.png")
        g = Image.eval(g, lambda v: 255 - v)
        x = (k+1)*C; y = r*C
        im.paste(g.crop((0, 0, min(g.width, C-2), min(g.height, C-2))), (x, y + max(0, 44 - e['base'])))
        dr.line((x, y + 44, x + C - 4, y + 44), fill=200)
im.save(sys.argv[1])
