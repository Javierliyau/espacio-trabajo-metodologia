import sys, pptx, re
from lxml import etree
p, slides = sys.argv[1], [int(x) for x in sys.argv[2].split(',')]
pr = pptx.Presentation(p)
for i, s in enumerate(pr.slides, 1):
    if i not in slides: continue
    xml = etree.tostring(s._element).decode()
    texts = re.findall(r'<a:t>([^<]*)</a:t>', xml)
    rels = [r.reltype.split('/')[-1] + ':' + (r.target_ref if r.is_external else r.target_part.partname) for r in s.part.rels.values()]
    print(f'# {i}', [sh.shape_type for sh in s.shapes], rels)
    # diagram/chart text
    for r in s.part.rels.values():
        if not r.is_external and ('diagram' in r.reltype or 'chart' in r.reltype):
            t = re.findall(rb'<a:t>([^<]*)</a:t>', r.target_part.blob)
            print('   ', r.reltype.split('/')[-1], ' | '.join(x.decode('utf-8','ignore') for x in t)[:1500])
