import sys; sys.path.insert(0,"lab"); 
import wf
M=wf.M
for d in wf.D: M.construir_items(d["ramo"],d["ind"],d["temario"])
