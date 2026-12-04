import sys, textwrap, datetime as dt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
out = sys.argv[1]
E,S,I,L,P = "ev","st","inf","lib","past"
C = {E:"#c62828", S:"#1f4e9c", I:"#6a1b9a", L:"#2e7d32", P:"#9e9e9e"}
D = {
 (11,30):[(P,"PE-0 · E2′-E4′ · Historia")],
 (12,1):[(P,"E5 · Historia R1-R2")],
 (12,2):[(P,"Quiz · E6 · Historia")],
 (12,3):[(P,"M1 Macro · Historia R4")],
 (12,4):[(S,"4 clases · base 70 + 15 Econ."),(E,"Último día botón de pánico"),(L,"Pedir hora apoyo psicológico")],
 (12,5):[(S,"E8 + Historia P7-P8 · M-A Macro · PE-1 · E9"),(I,"Informe I-A 75′: revisión conjunta"),(S,"≈ 4 h 15")],
 (12,6):[(S,"Ensayo Econometría 80′ + rojos 30′"),(S,"20:00 fichas con Benjamín"),(I,"Informe I-B 75′: columna G y decisiones"),(S,"≈ 3 h 45")],
 (12,7):[(L,"FERIADO"),(S,"Fijar Historia · μ1′ · O1 Cournot-Bertrand · PE-2"),(S,"≈ 3 h 35")],
 (12,8):[(L,"FERIADO"),(S,"Econ. 2.ª y 3.ª pasada + M5 · O2 Stackelberg · PE-3"),(S,"≈ 3 h 35")],
 (12,9):[(S,"M-B Macro · PE-5 · O3 Micro (+ c₁≠c₂) · cajas"),(S,"≈ 2 h 20")],
 (12,10):[(E,"CONTROL 2 MICRO 13:45 · meta 5,0-5,8"),(S,"D−1 Econ. e Historia · ≈ 1 h")],
 (12,11):[(E,"PEP HISTORIA 11:25"),(E,"PEP ECONOMETRÍA 13:45"),(L,"Tarde libre")],
 (12,12):[(S,"Macro M-C + ensayo · μ2 · μ3"),(I,"Informe I-D 60′: revisar 4.1"),(S,"≈ 3 h 15")],
 (12,13):[(S,"Macro D−1 · μ4 · PE-4"),(S,"≈ 2 h · noche libre")],
 (12,14):[(E,"PEP MACRO 09:50 (probable)"),(S,"PE-6 simulacro *")],
 (12,15):[(S,"PE-7 errores · Micro PEP repaso *")],
 (12,16):[(E,"PEP POL. ECONÓMICA 08:15"),(S,"Micro D−1 *")],
 (12,17):[(E,"PEP 1 MICRO 13:45"),(L,"Tarde libre (X2 solo si falta)")],
 (12,18):[(I,"Informe I8 2 h: 4.2 y 5.1"),(S,"Sociología 1 *")],
 (12,19):[(I,"Informe I9 2 h: 5.2 + buzón"),(S,"Sociología 2 *")],
 (12,20):[(I,"Informe I10 2 h: Salas, CFA y avance"),(S,"Sociología 3 *")],
 (12,21):[(E,"ENTREGA AVANCE INFORME PE"),(S,"Sociología D−2 *")],
 (12,22):[(S,"Sociología D−1 *")],
 (12,23):[(E,"PRUEBA 2 SOCIOLOGÍA (50 %)")],
 (12,24):[(L,"Marcha blanca · libre")],
 (12,25):[(L,"Navidad · libre")],
 (12,26):[(I,"Informe I11 2 h: §6 Discusión (1)")],
 (12,27):[(I,"Informe I12 2 h: §6 (2) + §2-§3")],
 (12,28):[(I,"Informe I13 2 h: §1 Introducción")],
 (12,29):[(I,"Informe I14 2 h: §7 + resumen")],
 (12,30):[(I,"Informe I15 90′: lectura corrida"),(I,"→ VERSIÓN 1 COMPLETA")],
 (12,31):[(L,"Libre")],
 (1,1):[(L,"Año Nuevo · libre")],
 (1,2):[(L,"Libre (X3 solo si falta)")],
 (1,3):[(L,"Libre")],
}
start = dt.date(2026,11,30); today = dt.date(2026,12,4)
W,H = 7,5; cw,ch = 3.2,2.55
fig = plt.figure(figsize=(W*cw, H*ch+2.6), dpi=110)
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,W*cw); ax.set_ylim(-1.9, H*ch+1.05); ax.axis("off")
ax.text(W*cw/2, H*ch+0.62, "Diciembre 2026 · plan de estudio e informe (versión del vie 4-12)", ha="center", va="center", fontsize=22, weight="bold")
for k,n in enumerate(["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]):
    ax.text(k*cw+cw/2, H*ch+0.18, n, ha="center", va="center", fontsize=13, weight="bold", color="#333")
for w in range(H):
    for d in range(W):
        day = start + dt.timedelta(days=w*7+d)
        x0, y0 = d*cw, (H-1-w)*ch
        items = D.get((day.month, day.day), [])
        past = day < today
        anyev = any(c==E for c,_ in items)
        fc = "#f2f2f2" if past else ("#fdecea" if anyev else ("#f7f3fb" if d>=5 else "white"))
        if day.month == 1: fc = "#eef6ee" if not anyev else fc
        ax.add_patch(Rectangle((x0+0.04,y0+0.04), cw-0.08, ch-0.08, fc=fc, ec="#ff6f00" if day==today else "#bbbbbb", lw=4 if day==today else 1))
        lab = f"{day.day}" + (" ene" if day.month==1 else (" nov" if day.month==11 else ""))
        ax.text(x0+0.14, y0+ch-0.22, lab, fontsize=15, weight="bold", va="center", color="#9e9e9e" if past else "#222")
        if day==today: ax.text(x0+cw-0.14, y0+ch-0.22, "HOY", fontsize=11, weight="bold", color="#ff6f00", ha="right", va="center")
        y = y0+ch-0.52
        for c,txt in items:
            for j,line in enumerate(textwrap.wrap(txt, 30)):
                ax.text(x0+0.16, y, ("• " if j==0 else "   ")+line, fontsize=9.6, color=C[c], va="top", weight="bold" if c==E else "normal")
                y -= 0.26
            y -= 0.05
# legend + footer
lx = 0.2
for c,n in [(E,"Evaluación / entrega"),(S,"Estudio"),(I,"Informe de PE (Claude deja los borradores; tú revisas)"),(L,"Libre / descanso")]:
    ax.add_patch(Rectangle((lx,-0.42),0.25,0.25,fc=C[c])); ax.text(lx+0.35,-0.3,n,fontsize=11,va="center"); lx += 0.6+len(n)*0.105
foot = ["Enero: informe I16-I18 lun 4 a mié 6 (anexos, citas de C a V y formato) · PPT de Bauman (voluntario) mié 6 · PEP 2 de Macro lun 11 · entrega del informe mié 13 · PEP 2 de Micro jue 14 · PEP 2 de Historia vie 15 · suficiencias del 18 al 22",
        "* = propuesta: la semana del 14 todavía no tiene su archivo · Todos los días: descanso protegido (moverse 30 min, cierre de 2 min y noche libre) · Si un día se cae: primero lo opcional, después el informe extra; ensayos y vísperas no se cortan"]
for k,f in enumerate(foot): ax.text(0.2, -0.85-k*0.42, f, fontsize=11, va="center", color="#333")
fig.savefig(out, dpi=110); print(out)
