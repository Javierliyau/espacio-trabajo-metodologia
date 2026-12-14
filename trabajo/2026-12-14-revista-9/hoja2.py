from PIL import Image
import sys
a,b=int(sys.argv[1]),int(sys.argv[2])
L=[Image.open('rev/p-%02d.png'%i) for i in range(a,b+1)]
W,H=L[0].size;c=4;r=-(-len(L)//c)
s=Image.new('RGB',(W*c,H*r),'gray')
for k,i in enumerate(L):s.paste(i,((k%c)*W,(k//c)*H))
s.save('rev/h%d.png'%a)
