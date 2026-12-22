from PIL import Image
import glob
f=sorted(glob.glob('build/p-*.png'));I=[Image.open(x) for x in f];w,h=I[0].size
s=Image.new('RGB',(w*3+20,(h+10)*((len(I)+2)//3)),'gray')
for i,m in enumerate(I): s.paste(m,((i%3)*(w+10),(i//3)*(h+10)))
s.save('build/grid.png');print(len(I),s.size)
