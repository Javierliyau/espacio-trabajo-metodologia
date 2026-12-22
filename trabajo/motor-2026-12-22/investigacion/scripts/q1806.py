import sys,glob,re,os
# questions only: text of each exam with solutions trimmed
for p in sorted(glob.glob(sys.argv[1]+'/*'+sys.argv[2]+'.txt')):
    s=' '.join(open(p,encoding='utf-8').read().split())
    print('=====',os.path.basename(p),len(s))
    out=s[:int(sys.argv[3])]
    print(out)
