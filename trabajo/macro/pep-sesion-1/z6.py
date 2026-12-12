import glob,pymupdf
d=pymupdf.open(glob.glob("C:/Users/javie/Downloads/Pep Ses*1.pdf")[0]); k=455/1315
d[5].get_pixmap(matrix=pymupdf.Matrix(5,5),clip=pymupdf.Rect(40*k,60*k,620*k,1050*k)).save("z6.png")
d[3].get_pixmap(matrix=pymupdf.Matrix(8,8),clip=pymupdf.Rect(380*k,270*k,620*k,335*k)).save("z7.png")
