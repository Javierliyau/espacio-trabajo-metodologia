"""Relee los archivos guardados (no la tabla del otro script) y comprueba choques, plazos y calendario."""
import re, sys, datetime as dt
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
A = Path("C:/Proyecto Metodologia de estudio/datos/agenda"); sys.path.insert(0, str(A)); import agenda
mm = lambda h: int(h[:2])*60+int(h[3:]); err=[]; ses=[]; porramo={}
for p in sorted((A/"semanas").glob("*.md")):
    if p.stem < "2026-12-21": continue
    lun = dt.date.fromisoformat(p.stem); sec = agenda.secciones_semana(lun)
    if len(sec) != 7 or min(sec) != lun: err.append(f"{p.name}: {len(sec)} días")
    for d, ls in sec.items():
        if d < dt.date(2026,12,25): continue
        if sum("Descanso protegido" in l for l in ls) != 1: err.append(f"{d}: descanso")
        hechos = 0
        for l in ls:
            m = re.match(r"- \[ \] (?:\*\*(\d\d:\d\d)-(\d\d:\d\d)\*\* · )?\*\*([^*]+)\*\* \((\d+)\): (.*)", l)
            if not m: continue
            a,b,r,n,tx = m.groups(); n=int(n); ses.append((d,a,b,r,n,tx))
            if a and mm(b)-mm(a) != n: err.append(f"{d} {a}: minutos")
            if r != "Emprendimiento": hechos += n
            if d <= dt.date(2027,1,15): porramo[("repaso diario" if tx.startswith("**repaso diario") else r)] = porramo.get("repaso diario" if tx.startswith("**repaso diario") else r,0)+n
            for c in agenda.clases_del_dia(d) if d not in (dt.date(2026,12,25),dt.date(2027,1,1)) else []:
                x,y = mm(c[:5]), mm(c[6:11])
                if a and mm(a) < y and x < mm(b): err.append(f"{d} {a}-{b} {r} choca con {c}")
        tot = next((l for l in ls if l.startswith("> ") and "Total:" in l), "")
        m = re.search(r"Total: \*\*(?:(\d+) h ?)?(\d+)?(?: min)?\*\*", tot); q = (int(m[1] or 0)*60+int(m[2] or 0)) if m else 0
        if q != hechos: err.append(f"{d}: el total dice {q} y suma {hechos}")
busca = lambda t: [s for s in ses if t in s[5]]
P = {"Macroeconomía II":"2027-01-11","Microeconomía II":"2027-01-14"}
for r,f in P.items():
    s=[x for x in ses if x[3]==r and "simulacro completo" in x[5]][0]; print(r,"simulacro", (dt.date.fromisoformat(f)-s[0]).days,"días antes")
print("Bauman", busca("mandar el PPT de Bauman")[0][0], "| subir informe", busca("subirlo hoy")[0][0])
ev,_=agenda.calendario()
for e in ev:
    if "Informe 43 · sesión" in e["evento"]:
        k=re.search(r"sesión (\w+)",e["evento"])[1]; mins=int(re.search(r"\((\d+) min",e["evento"])[1])
        s=[x for x in ses if f"(plan v7) · sesión {k}**" in x[5]]
        if len(s)!=1 or (s[0][0],s[0][1],s[0][4])!=(e["fecha"],e["hora"],mins): err.append(f"calendario y semana no coinciden: sesión {k}")
print({k:f"{v//60} h {v%60:02d}" for k,v in sorted(porramo.items(), key=lambda x:-x[1])}); tot=sum(v for k,v in porramo.items() if k!="Emprendimiento"); print("total estudio hasta el 15-01:", tot//60,"h",tot%60, "| sesiones:", len(ses))
print("ERRORES:", err or "ninguno")
