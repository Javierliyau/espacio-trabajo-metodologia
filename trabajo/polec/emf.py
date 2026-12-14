import sys,struct
F=open(sys.argv[1],'rb').read(); ss=1<<struct.unpack_from('<H',F,30)[0]
sec=lambda n:F[(n+1)*ss:(n+2)*ss]
u=lambda b:list(struct.unpack('<%dI'%(len(b)//4),b))
nf,dst=struct.unpack_from('<II',F,44); cut,mf,nmf,dif,nd=struct.unpack_from('<IIIII',F,56)
dl=u(F[76:512])
while dif<0xFFFFFFFC: x=u(sec(dif)); dl+=x[:-1]; dif=x[-1]
fat=[]
for x in dl:
    if x<0xFFFFFFFC: fat+=u(sec(x))
def ch(n):
    r=[]
    while n<0xFFFFFFFC: r.append(sec(n)); n=fat[n]
    return b''.join(r)
dr=ch(dst); E={}
for k in range(0,len(dr),128):
    nl=struct.unpack_from('<H',dr,k+64)[0]
    if nl: E[dr[k:k+nl-2].decode('utf-16le')]=struct.unpack_from('<IQ',dr,k+116)
mini=ch(E['Root Entry'][0]); mfat=u(ch(mf))
def st(nm):
    n,z=E[nm]
    if z>=cut: return ch(n)[:z]
    r=b''
    while n<0xFFFFFFFC: r+=mini[n*64:n*64+64]; n=mfat[n]
    return r[:z]
D=st('PowerPoint Document'); cu=st('Current User')
def rec(p): v,t,l=struct.unpack_from('<HHI',D,p); return v&15,v>>4,t,l
def atoms(p,end):
    while p+8<=end:
        v,i,t,l=rec(p)
        yield p,v,i,t,l
        if v==15: yield from atoms(p+8,min(p+8+l,end))
        p+=8+l
def txt(p,t,l):
    b=D[p+8:p+8+l]
    return (b.decode('utf-16le','replace') if t==0xFA0 else b.decode('latin1')).replace('\r','\n').replace('\x0b','\n').strip()
import zlib
P=st('Pictures'); q=0;k=0
while q+8<=len(P):
    v,t,l=struct.unpack_from('<HHI',P,q); b=P[q+8:q+8+l]; k+=1; q+=8+l
    if t in(0xF01A,0xF01B):
        for off in(50,66):
            try: d=zlib.decompress(b[off:]); break
            except zlib.error: d=None
        if d:
            if t==0xF01B:
                x=struct.unpack_from('<iiii',b,off-30); w,h=x[2]-x[0],x[3]-x[1]
                import array
                hd=struct.pack('<IHhhhhHI',0x9AC6CDD7,0,0,0,min(w,32000),min(h,32000),1440,0); hd+=struct.pack('<H',__import__('functools').reduce(lambda a,c:a^c,struct.unpack('<10H',hd))); d=hd+d
            open(f'ppt2/im/v{k}.'+('emf' if t==0xF01A else 'wmf'),'wb').write(d); print(k,len(d))
