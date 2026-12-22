import sys,glob,os,re,pymupdf
src,out=sys.argv[1],sys.argv[2]
for p in glob.glob(os.path.join(src,'*.pdf')):
    d=pymupdf.open(p)
    t="\n".join(pg.get_text() for pg in d)
    t=re.sub(r'\n{2,}','\n',t)
    name=os.path.basename(p)[:-4]
    open(os.path.join(out,name+'.txt'),'w',encoding='utf-8').write(t)
    print(name[-6:],len(d),len(t),'|',' '.join(t.split())[:110].encode('ascii','replace').decode())
