xelatex -interaction=nonstopmode laminas.tex >/dev/null; xelatex -interaction=nonstopmode laminas.tex | grep -E "^!|Overfull|Output"; grep "Missing char" laminas.log
mkdir -p $1; pdftoppm -r 130 -png laminas.pdf $1/l
"C:/Users/javie/AppData/Local/Python/pythoncore-3.14-64/python.exe" -I -c "
import sys,glob
from PIL import Image
d=sys.argv[1];fs=sorted(glob.glob(d+'/l*.png'));a=Image.open(fs[0]).size
for n in range(2):
    g=fs[n*6:n*6+6];W=Image.new('RGB',(a[0]*2+10,a[1]*3+20),'black')
    for k,f in enumerate(g):W.paste(Image.open(f),((k%2)*(a[0]+10),(k//2)*(a[1]+10)))
    W.save(f'{d}/h{n}.png')" $1
