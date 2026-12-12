import sys,json,urllib.request,urllib.parse,re
for t in sys.argv[1:]:
    u='https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&redirects=1&format=json&titles='+urllib.parse.quote(t)
    r=urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'})
    p=list(json.loads(urllib.request.urlopen(r,timeout=30).read())['query']['pages'].values())[0]
    x=p.get('extract','')
    print('\n###',p['title'],len(x)); print(x[:900])
    for s in re.split(r'(?<=[.])\s+',x[900:]):
        if re.search(r'lyric|about a|about the|theme|meaning|tracks?\b',s,re.I): print(' *',s.strip()[:260].replace('\n',' '))
