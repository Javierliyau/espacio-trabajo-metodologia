import glob,pymupdf
d=pymupdf.open(glob.glob("C:/Users/javie/Downloads/Pep Ses*1.pdf")[0])
k=455/1315
for n,pg,(a,b,c,e) in [("z1",0,(470,900,980,1560)),("z1b",0,(20,1300,470,1620)),("z2",1,(0,340,1100,1080)),("z3",2,(0,340,1310,980)),("z4",3,(0,290,1100,1240)),("z5",4,(560,570,1140,1270))]:
    d[pg].get_pixmap(matrix=pymupdf.Matrix(6,6) if b-a<9 else pymupdf.Matrix(1800/((c-a)*k),1800/((c-a)*k)),clip=pymupdf.Rect(a*k,b*k,c*k,e*k)).save(n+".png")
