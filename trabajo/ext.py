import sys,glob,os
from pptx import Presentation
from pptx.util import Emu
for f in sys.argv[1:]:
    p=Presentation(f);o=[]
    def walk(sh,L):
        for s in sh:
            if s.shape_type==6: walk(s.shapes,L);continue
            if s.has_text_frame:
                t=' / '.join(x.text.strip() for x in s.text_frame.paragraphs if x.text.strip())
                if t:L.append(t)
            if getattr(s,'has_table',False) and s.has_table:
                for r in s.table.rows:L.append(' | '.join(c.text.strip() for c in r.cells))
            if getattr(s,'has_chart',False) and s.has_chart:L.append('[GRAFICO]')
            if s.shape_type==13:L.append('[IMAGEN %dx%d]'%(s.width/9525,s.height/9525))
    for i,s in enumerate(p.slides,1):
        L=[];walk(s.shapes,L)
        if s.has_notes_slide and s.notes_slide.notes_text_frame and s.notes_slide.notes_text_frame.text.strip():L.append('NOTAS: '+s.notes_slide.notes_text_frame.text.strip())
        o.append('## D%d\n'%i+'\n'.join(L))
    n=os.path.basename(f)[:-5]+'.txt';open(n,'w',encoding='utf-8').write('\n\n'.join(o));print(n,len(p.slides),os.path.getsize(n))
