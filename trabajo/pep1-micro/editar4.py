P='C:/Proyecto Metodologia de estudio/datos/'
def ed(f,pares):
    t=open(P+f,encoding='utf-8',newline='').read()
    for a,b in pares:
        assert t.count(a)==1,(f,t.count(a),a[:70]); t=t.replace(a,b)
    open(P+f,'w',encoding='utf-8',newline='').write(t)
V3='2026-12-12-prediccion-final-pep-1-mundaca-v3.pdf'; V2='2026-11-09-prediccion-final-pep-1-mundaca.pdf'
M='material/microeconomia-ii/'
ed(M+V3[:-3]+'tex',[
 ("y el control trajo esa misma estructura: un costo lineal, uno cuadrático y dos modelos.","y el control trajo esa misma estructura: costos distintos, uno de ellos cuadrático, y dos modelos."),
 ("Mat.: un costo lineal y otro «como $10q^2$»; dos modelos","Mat.: costos distintos, uno «como $10q^2$»; dos modelos")])
ed('agenda/calendario.md',[(f"Material: `{M}{V2}` | confirmado (fecha y alcance",f"Material: `{M}{V3}` (v3; reemplaza la del 9-11) | confirmado (fecha y alcance")])
ed('agenda/plan-diciembre.md',[(f"desde `{V2}` (4 comentes",f"desde `{V3}` (la PEP armada está en su §9 y la pauta en §11; 4 comentes")])
ed(M+'2026-12-12-caso-central-pep-1-rapa-nui.md',[(f"según `{V2}`.",f"según `{V2}`. Desde el 12-12 rige la v3, `{V3}`, que desarrolla este caso con todas las cuentas.")])
t=open(P+'programas/microeconomia-ii-protocolo-chat.md',encoding='utf-8',newline='').read()
a="Úsalo en las sesiones μ antes que Ozempic."; assert t.count(a)==1
nl='\r\n' if '\r\n' in t else '\n'
t=t.replace(a,a+nl+nl+f"**Predicción vigente de la PEP 1: `datos/{M}{V3}` (v3, 12-12-2026).** Regla nueva: Mundaca repite la prueba homóloga del semestre anterior (matemático en los 2 controles de 2026-2 y un desarrollo casi literal en cada uno), y los comentes nuevos salen de las frases de cierre de sus láminas. No abras ni muestres la §11 (pauta) antes del ensayo del mar 15.")
open(P+'programas/microeconomia-ii-protocolo-chat.md','w',encoding='utf-8',newline='').write(t)
