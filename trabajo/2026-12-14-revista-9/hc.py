import sys
from PIL import Image
fs=sys.argv[2:];W=960;n=len(fs)
ims=[Image.open(f).convert('RGB') for f in fs];ims=[i.resize((W,i.height*W//i.width)) for i in ims]
h=max(i.height for i in ims);o=Image.new('RGB',(W*2+10,(h+10)*((n+1)//2)))
for k,i in enumerate(ims):o.paste(i,((k%2)*(W+10),(k//2)*(h+10)))
o.save(sys.argv[1])
