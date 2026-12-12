import re,io
B="C:/Espacio de trabajo Metodologia de estudio/trabajo/mr-salas/"
V="""02LNyZBtoKg|Cómo aprender inglés en 2026 (guía completa)|2026
tYg3KT1Z4ac|Cómo aprender un idioma en 2025 (guía y recursos gratis)|2025
YFsuefrt7e0|Aprende cualquier idioma en 6 pasos|2022
DpOnmWb2GXc|Cómo usar Anki en 2026 (tutorial)|2026
cC1vdU2RWF0|Una sesión real de Anki|2026
ZL7HJ5swB64|¿Por qué NO usar Anki?|2023
vPpggqoVNmc|Estás usando Anki mal|2026
0aheX08ot9U|Cómo se usa la lectura (sesión real)|2026
nsW2atsTgok|Mi rutina de 1 hora|2026
SkHNNVwgKQQ|Aprender con poco tiempo libre|2025
f2pHWeuM3rs|Mi rutina para aprender un idioma en 2024|2023
tHfhIRx5XpI|Olvídate de la rutina|2026
_ehTT9gUlrI|Cómo sumergirse desde cero|2024
99JDJeCovHs|Cómo usar Netflix|2022
whJMCU6_6Yg|Cómo aprender según tu nivel|2022
mUcOYa85-qA|Minado de oraciones|2024
T3ieOD2wwlk|Gramática: así se debe aprender|2024
j3yakXZ8wyI|La gramática es esencial|2022
iAgL8h-D6WQ|Cómo hablar en inglés|2026
Vq_ntAH9PVg|Cómo y cuándo empezar a hablar|2024
3Kooooued7w|Output: 3 formas de empezar a hablar|2022
c3KkO-3rN8A|Shadowing, ejemplo con japonés|2021
qER8XlYyLVU|Reto de pronunciación de 1 mes|2021
17Z0qMuMOzA|Flow-verlapping|2022
wiW-o6ycLfo|Los 5 errores con el input comprensible|2025
aXF6N7mIzLU|Cómo pensar en inglés y no traducir|2026
DRk72bOv3Pw|Todo sobre el input comprensible|2023
vm5Ecd5r880|El input comprensible no es magia|2025
YLEi6cH9hV8|Cómo aprendí japonés en menos de 1 año|2023
RDEnbtHvDFc|Cómo aprendí inglés|2026
B5GBBnj8m8I|Mi fracaso con el alemán|2025
-sP8FNeFRmA|Cómo aprendí inglés C2|2022
LQdQSVtqkmE|Francés en 3 meses, día 90|2024""".splitlines()
V=[v.split('|') for v in V]; assert len(V)==33
u=set()
def f(m):
    n=int(m[1]);u.add(n);i=V[n-1][0]
    if m[2] is None: return f"[[V{n}](https://www.youtube.com/watch?v={i})]"
    s=int(m[2]); return f"[[V{n} · {s//60}:{s%60:02d}](https://www.youtube.com/watch?v={i}&t={s}s)]"
t=io.open(B+"24-fuente.md",encoding="utf8").read()
t=re.sub(r"\{V(\d+)(?::(\d+))?\}",f,t)
L="| N.º | Video | Año |\n|---|---|---|\n"+"\n".join(f"| V{k+1} | [{a[1]}](https://www.youtube.com/watch?v={a[0]}) | {a[2]} |" for k,a in enumerate(V))
t=t.replace("@@LISTA@@",L)
io.open("C:/Proyecto Metodologia de estudio/metodologia-perry-mazur/24-metodo-mr-salas-idiomas.md","w",encoding="utf8",newline="\n").write(t)
print("sin citar:",[k for k in range(1,34) if k not in u], len(t))
d=[(10,15,15),(15,20,20),(20,25,25),(20,30,30),(20,35,35),(20,35,40),(20,35,45),(20,35,50)]
a=0
for k,x in enumerate(d,1): a+=sum(x)*7/60; print(k,sum(x),round(a,1))
print("semanas total",8+(250-a)/12.25,[round(250/h/30.4,1) for h in(.5,1,1.5,2)])
