import json,sys
nb=json.load(open(sys.argv[1],encoding='utf-8'))
out=[]
for i,c in enumerate(nb['cells']):
    out.append(f"### [{i}] {c['cell_type']}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: out.append('>>> '+''.join(t)[:1800])
        if 'image/png' in o.get('data',{}): out.append('[IMG]')
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
print(nb['metadata'].get('kernelspec'),len(nb['cells']))
