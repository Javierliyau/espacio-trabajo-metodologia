import sys
from PIL import Image
fs=sys.argv[2:];ims=[Image.open(f).convert('RGB') for f in fs];w,h=ims[0].size;c=3
o=Image.new('RGB',((w+8)*c,(h+8)*((len(ims)+c-1)//c)),(90,90,90))
for k,i in enumerate(ims):o.paste(i,((k%c)*(w+8),(k//c)*(h+8)))
o.save(sys.argv[1])
