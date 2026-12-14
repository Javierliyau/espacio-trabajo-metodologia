import sys,glob,os
from pptx import Presentation
from pptx.util import Emu
D=r"C:/Users/javie/Downloads"
def walk(shapes,out):
    for s in shapes:
        if s.shape_type==6: walk(s.shapes,out); continue
        if s.has_text_frame and s.text_frame.text.strip():
            out.append(s.text_frame.text.strip())
        if getattr(s,'has_table',False) and s.has_table:
            for r in s.table.rows: out.append(" | ".join(c.text.strip() for c in r.cells))
        if getattr(s,'has_chart',False) and s.has_chart: out.append("[GRAFICO]")
        if s.shape_type==13: out.append("[IMAGEN]")
        if s.shape_type in (3,7,10,12) and not s.has_text_frame: out.append("[OBJ %s]"%s.shape_type)
for i,f in enumerate(sorted(x for x in glob.glob(D+"/*.pptx") if any(k in x for k in ("Infla","Parte","crecimiento")))):
    p=Presentation(f); o=[f"# {os.path.basename(f)} ({len(p.slides)} slides) mod={p.core_properties.modified}"]
    for n,s in enumerate(p.slides,1):
        out=[]; walk(s.shapes,out)
        hid=s._element.get('show')=='0'
        o.append(f"\n## S{n}{' [OCULTA]' if hid else ''}\n"+"\n".join(out))
        if s.has_notes_slide and s.notes_slide.notes_text_frame and s.notes_slide.notes_text_frame.text.strip(): o.append("NOTAS: "+s.notes_slide.notes_text_frame.text)
    t="\n".join(o); open(f"ppt/{i}.txt","w",encoding="utf8").write(t); print(i,os.path.basename(f),len(p.slides),len(t)//4,"tok")
