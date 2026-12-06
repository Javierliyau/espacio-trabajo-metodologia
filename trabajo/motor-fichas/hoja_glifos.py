import json, sys
from PIL import Image, ImageDraw, ImageFont
B=json.load(open((sys.argv[3] if len(sys.argv)>3 else 'glifos/banco.json')+'',encoding='utf-8'))
chars=sys.argv[1]; out=sys.argv[2]; N=24; CW=50; RH=78
F=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',22)
im=Image.new('RGB',(40+N*CW,RH*len(chars)),'white'); d=ImageDraw.Draw(im)
for r,ch in enumerate(chars):
    d.text((6,r*RH+20),ch,font=F,fill=(200,0,0))
    xs=sorted([b for b in B if b['ch']==ch],key=lambda b:-(b.get('sim') or 0))[:N]
    for k,b in enumerate(xs):
        g=Image.open('glifos/'+b['f']+'.png'); s=min(1,(CW-4)/g.width, (RH-20)/g.height)
        g=g.resize((max(1,int(g.width*s)),max(1,int(g.height*s))))
        inv=Image.eval(g,lambda v:255-v)
        y=r*RH+int((58-b['base'])*s) if s==1 else r*RH+3
        im.paste(inv,(40+k*CW,max(r*RH,y)))
        d.text((40+k*CW,r*RH+62),str(k),fill=(0,150,0))
        d.line((40+k*CW,r*RH+58,40+k*CW+CW-6,r*RH+58),fill=(150,180,230))
    d.line((0,r*RH+RH-1,im.width,r*RH+RH-1),fill=(230,230,230))
im.save(out)
