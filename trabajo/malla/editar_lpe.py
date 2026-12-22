import sys
sys.stdout.reconfigure(encoding='utf8')
P=r"C:\Proyecto Metodologia de estudio\datos\carrera\2026-12-21-malla-electivos-minors-y-magister.md"
H=r"C:\Espacio de trabajo Metodologia de estudio\.claude\handoffs\2026-12-21-2131-malla-magister.md"
def leer(f): return open(f,encoding='utf8',newline='').read()
def guardar(f,t): open(f,'w',encoding='utf8',newline='').write(t)
raw=leer(P); nl='\r\n' if '\r\n' in raw else '\n'
L=raw.split(nl)
def idx(pref):
    r=[i for i,x in enumerate(L) if x.startswith(pref)]
    assert len(r)==1,(pref,r); return r[0]
L[idx("- **7.º base:**")]="- **7.º (2027-1), 30 SCT:** Programación 5 · Análisis Macro 10 (V+VI, si se aprueba la vía) · Taller de Habilidades I 4 · 2 electivos livianos ~11. El tercer electivo liviano pasa al 8.º, que sube a unos 35-36 SCT."
L[idx("- **Econometría Avanzada I se suma en el 7.º solo si**")]="- **Econometría Avanzada I no va en el 7.º**: va después de aprobar Programación, en el primer semestre en que se dicte. Costo: quedarían 5 ramos del magíster antes de titularse en vez de 6; el sexto iría en 2029, junto a la tesis."
i=idx("- Verano: desde el 25-01")
L[i]="- Verano: del lun 25-01 al vie 26-02, 1 hora de lunes a viernes (25 h). Detalle abajo."
bloque="""
### Análisis de Lenguajes de Programación para Economistas (21-12)
Fuentes: PEP 1 y PEP 2 (Kevin Hernández), una prueba de suficiencia, la actividad de portafolios y el programa 2026 (Javier Espinosa; ayudante en ambos casos, Alex Espinaza). **No se sabe quién lo dictará en 2027.**

- **El ramo [V]:** cód. 352466, 5.º nivel. 6 h pedagógicas de clase + 4 h cronológicas de trabajo autónomo por semana. Programa 2026: PEP 1 35 %, PEP 2 30 %, 4-5 controles 25 %, participación 10 %. Se dictó en 2026-1; no se sabe si también en segundos semestres.
- **Qué piden [V]:** importar y limpiar, NA, filtros, tablas, promedios simples y ponderados, gráficos, simulación e imputación, regresión con interacciones y categoría base, y lo mismo en Python con pandas. Portafolios en Python (beta, frontera eficiente) aparece en la actividad y en la suficiencia. PEP 1 fue solo R; PEP 2, R y Python. Usar IA en las pruebas = nota mínima.
- **Dificultad [S]:** media en contenido (la estadística ya la vio en Econometría), alta para él por escribir sin ayuda, por los dos lenguajes y porque los ejercicios son encadenados.
- **Preparación anterior [S]:** los scripts de la suficiencia van del 30-08 al 2-09, o sea unos 4 días. Eso sirve para reconocer código, no para escribirlo.
- **Carga en el semestre [S]:** 10 h semanales = 4 de clase + 6 propias (4 sesiones de 60 min + 1 de 2 h con un ejercicio de prueba, solo y con reloj).

| Semana de verano | Contenido | Prueba del viernes, sin IA |
|---|---|---|
| 25-01 | R: vectores, tipos, factores, NA, importar | Importar y describir una base |
| 1-02 | dplyr: filtrar, agrupar, cruzar, promedios ponderados | PEP 1, ej. 1, primera mitad |
| 8-02 | Gráficos, ciclos, funciones, simulación e imputación | PEP 1, ej. 2 |
| 15-02 | Regresión: interacciones, categoría base, interpretación | PEP 2, parte I |
| 22-02 | Python: lo mismo con pandas | PEP 2, parte II |

- **Regla de práctica:** 10 min de ejemplo, 40 escribiendo desde cero, 10 corrigiendo. La IA explica errores después del intento; no escribe la solución.
- **Meta al 26-02:** 5,0 o más en las partes I y II de la PEP 2, solo. Si no llega, se toma igual, pero con 1 electivo liviano en vez de 2.
- **Por confirmar:** por qué reprobó; resultado de la suficiencia de septiembre y si cuenta como oportunidad (la intranet muestra 1 reprobación); si hay otra suficiencia en marzo; su formato (el README de `mi-proyecto-r` dice en papel, 60 min; el PDF pide un notebook con entrega al día siguiente)."""
L[i+1:i+1]=bloque.split('\n')
guardar(P,nl.join(L))
h=leer(H); n2='\r\n' if '\r\n' in h else '\n'
h=h.replace("fecha: 2026-12-21 21:31","fecha: 2026-12-21 (actualizado tras analizar Programación)")
a=h.index("- Programación va sí o sí en 2027-1"); b=h.index(n2,a)
h=h[:a]+"- Programación va sí o sí en 2027-1, con Análisis Macro (si se aprueba), Taller I y 2 electivos livianos: 30 SCT. Econometría Avanzada I va después de aprobarla."+h[b:]
a=h.index("Preguntar al estudiante en qué lenguaje"); b=h.index(n2,a)
h=h[:a]+"Confirmar con el estudiante el plan de verano (25-01 al 26-02, tabla en el archivo de carrera, «Análisis de Lenguajes de Programación») y agendarlo. Preguntarle por qué reprobó y cómo terminó la suficiencia de septiembre."+h[b:]
guardar(H,h)
print(len(h.splitlines()),'líneas handoff'); 
