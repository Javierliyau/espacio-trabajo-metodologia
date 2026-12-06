import json, numpy as np
from collections import defaultdict
B=json.load(open('glifos/banco_ok.json',encoding='utf-8')); d=defaultdict(list)
for b in B: d[b['ch']].append(b['w'])
ref=np.median(d['o']) if 'o' in d else 30
W={ch:round(float(np.median(v))/ref,3) for ch,v in d.items() if len(v)>=3}
json.dump(W,open('glifos/anchos.json','w',encoding='utf-8'),ensure_ascii=False); print(W)
