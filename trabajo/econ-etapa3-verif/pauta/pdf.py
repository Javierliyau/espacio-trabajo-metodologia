import markdown,pathlib,fitz
T=pathlib.Path(r"C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3")
D=pathlib.Path(__file__).parent
body=markdown.markdown((T/"2026-12-22-pauta-etapas-2-y-3.md").read_text(encoding="utf-8"),extensions=["tables","sane_lists"])
css="""@page{size:A4;margin:16mm 15mm}body{font-family:Calibri,Arial,sans-serif;font-size:10.5pt;line-height:1.35;color:#111}
h1{font-size:15pt;color:#0b3d6e;border-bottom:2px solid #0b3d6e;margin:14px 0 8px}h2{font-size:12pt;color:#0b3d6e;margin:12px 0 5px}
h1,h2{page-break-after:avoid}table{border-collapse:collapse;width:100%;margin:6px 0;font-size:9pt}
th,td{border:1px solid #999;padding:2px 5px;vertical-align:top}th{background:#e8eef5}tr{page-break-inside:avoid}hr{border:0;border-top:1px solid #ccc}"""
(D/"pauta.html").write_text(f"<!doctype html><meta charset='utf-8'><style>{css}</style>{body}",encoding="utf-8")
