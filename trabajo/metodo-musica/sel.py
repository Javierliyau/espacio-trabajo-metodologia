import sys,re
t=open(sys.argv[1],encoding='utf8').read().split('\n- ')
seen=set()
for k in sys.argv[2:]:
    for b in t:
        if k.lower() in b.split('\n')[0].lower() and b[:60] not in seen:
            seen.add(b[:60]); h,_,r=b.partition('\n'); print('##',h[:150]); print(re.split(r'\n# Q',r)[0].strip()[:1500]); break
