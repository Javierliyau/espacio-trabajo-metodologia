import sys, os, docx, pptx
D = sys.argv[1]; OUT = sys.argv[2]
for f in sorted(os.listdir(D)):
    p = os.path.join(D, f)
    base = os.path.splitext(f)[0]
    lines = []
    if f.endswith('.docx'):
        d = docx.Document(p)
        for para in d.paragraphs:
            if para.text.strip(): lines.append(para.text)
        for t in d.tables:
            for r in t.rows:
                lines.append(' | '.join(c.text.strip() for c in r.cells))
    elif f.endswith('.pptx'):
        pr = pptx.Presentation(p)
        for i, s in enumerate(pr.slides, 1):
            lines.append(f'--- diapositiva {i}')
            for sh in s.shapes:
                if sh.has_text_frame:
                    t = '\n'.join(pp.text for pp in sh.text_frame.paragraphs if pp.text.strip())
                    if t.strip(): lines.append(t)
                if getattr(sh, 'has_table', False) and sh.has_table:
                    for r in sh.table.rows:
                        lines.append(' | '.join(c.text.strip() for c in r.cells))
                if sh.shape_type == 13: lines.append('[imagen]')
            if s.has_notes_slide:
                n = s.notes_slide.notes_text_frame.text.strip()
                if n: lines.append('NOTAS: ' + n)
    else: continue
    with open(os.path.join(OUT, base + '.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))
    print(base, len(lines), sum(len(l) for l in lines))
