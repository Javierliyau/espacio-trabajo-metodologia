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
off=struct.unpack_from('<I',cu,16)[0]; per={}; docref=None
while off:
    b=off+8; last,ver,prev,pd,doc=struct.unpack_from('<IIIII',D,b)
    docref=docref or doc
    _,_,t,l=rec(pd); q=pd+8; e=q+l
    while q<e:
        x=struct.unpack_from('<I',D,q)[0]; q+=4; base=x&0xFFFFF; c=x>>20
        for k in range(c): per.setdefault(base+k,struct.unpack_from('<I',D,q)[0]); q+=4
    off=prev
dp=per[docref]; _,_,_,dl=rec(dp); n=0; out=[]
for p,v,i,t,l in atoms(dp+8,dp+8+dl):
    if t==0xFF0 and i==0:
        cur=None; S=[]
        for a,v2,i2,t2,l2 in atoms(p+8,p+8+l):
            if t2==0x3F3: cur=[struct.unpack_from('<I',D,a+8)[0],[]]; S.append(cur)
            elif t2 in(0xFA0,0xFA8) and cur: cur[1].append(txt(a,t2,l2))
        for ref,T in S:
            n+=1; sp=per[ref]; _,_,_,sl=rec(sp); T=list(T); pic=0; hid=''
            for a,v2,i2,t2,l2 in atoms(sp+8,sp+8+sl):
                if t2 in(0xFA0,0xFA8):
                    x=txt(a,t2,l2)
                    if x and x not in T: T.append(x)
                if t2==0xF00A and i2==75: pic+=1
                if t2==0x3F9 and struct.unpack_from('<H',D,a+8+10)[0]&4: hid=' [OCULTA]'
            out.append(f"\n## S{n}{hid}\n"+"\n".join(x for x in T if x and x!='*')+(f"\n[IMAGENES {pic}]" if pic else ''))
s="\n".join(out); open(sys.argv[2],'w',encoding='utf8').write(s); print(n,'laminas',len(s)//4,'tok')
