from pathlib import Path
R=Path("C:/Proyecto Metodologia de estudio")
def tras(rel, ancla, nuevo, antes=False):
    p=R/rel; t=p.read_bytes().decode("utf-8"); E="\r\n" if "\r\n" in t else "\n"; L=t.split(E)
    k=[i for i,l in enumerate(L) if l.startswith(ancla)]
    assert len(k)==1,(rel,ancla,k)
    n=nuevo.split("\n")
    if [x for x in n if x][0] in L: print("ya estaba:",rel); return
    i=k[0]+(0 if antes else 1); L[i:i]=n
    p.write_bytes(E.join(L).encode("utf-8")); print("ok:",rel)
M="datos/material/"
S="2026-12-25-simulacro-pep-2"
tras(M+"macroeconomia-ii/INDICE.md","| `2026-11-08-simulacro-pep-1-droller.pdf`",
f"| `{S}-droller.pdf` / `.tex` y `{S}-PAUTA.pdf` / `.tex` | 25-12-2026 (propio) | **PEP 2 (11-01)** | Simulacro propio de la PEP 2, con reloj, 100 pts, y su pauta con puntaje por paso. **No cubre lo que se pase entre el 28-12 y el 6-01.** La pauta se abre solo al terminar | — |")
tras(M+"microeconomia-ii/INDICE.md","| `2026-12-06-prediccion-final-control-2-mundaca.tex/.pdf`",
f"| `{S}-mundaca.tex/.pdf` y `{S}-PAUTA.tex/.pdf` | (propio) | **U4 oligopolio · PEP 2 (14-01)** | Simulacro propio de la PEP 2, con reloj, 60 pts, más una pregunta de reserva de información asimétrica, y su pauta con puntaje por paso. **No cubre lo que se pase entre el 28-12 y el 7-01.** La pauta se abre solo al terminar | — |")
tras(M+"econometria-ii/INDICE.md","- [2026-12-14-correo-riquelme-plazo-etapa-3-y-video.md]",
f"- [{S}-pfeng.pdf]({S}-pfeng.pdf) (+ `.tex`) y su pauta aparte [{S}-PAUTA.pdf]({S}-PAUTA.pdf) (+ `.tex`): simulacro propio de la PEP 2, 100 pts (series de tiempo 35, DiD 20, logit 20, scoring 16, V/F 9). Los correlogramas y la tabla AIC/BIC salen de series simuladas en R ([{S}-correlogramas.pdf]({S}-correlogramas.pdf)). La pauta se abre solo al terminar.")
A="datos/agenda/"
tras(A+"README.md","| `tablero-repaso.md`",
"""| `plan-enero.md` | **Plan vigente desde el 27-12** (PEP 2): qué se juega por ramo, reglas, mensajes listos y marcador | Claude, al cambiar una fecha o cerrar un simulacro |
| `repaso.py` | **Repaso diario** (parte el 28-12): elige las tarjetas del día, muestra la pauta y agenda cuándo vuelve cada una. Reemplaza a `tablero-repaso.md` y al barrido del domingo | — |
| `tarjetas/<ramo>.md` | Preguntas del repaso con su pauta por puntos (formato en las vecinas) | Claude: 1 o 2 después de cada clase |
| `tarjetas/registro.csv` | Cada respuesta del repaso: puntaje, seguridad y próxima fecha. Se crea con el primer `nota` | Solo `repaso.py`; no editar a mano |""")
tras(A+"README.md","Distinto de `datos/registro-sesiones.csv`",
"""## Repaso diario (cuando el estudiante escribe «repaso»)

```
$PY "C:/Proyecto Metodologia de estudio/datos/agenda/repaso.py" hoy             # qué preguntas tocan hoy
$PY ... pauta EC01                                                             # solo después de que respondió
$PY ... nota EC01 5/6 --seg 80 --letra si [--ayuda] [--obs "qué faltó"]        # --letra: si acertó la respuesta final
$PY ... cierre --min 18                                                        # al terminar: una línea a la bitácora
$PY ... estado                                                                 # avance por ramo
$PY ... revisar                                                                # después de agregar o cambiar tarjetas
```

1. **Una pregunta a la vez.** El estudiante responde a mano y da su seguridad (0-100) **antes** de ver la pauta. No se dan pistas; si las pide, se anota `--ayuda`.
2. Se corrige con los puntos de la pauta, sin regalar los pasos que no escribió, y se dice en una frase qué faltó.
3. Con 80 % o más y sin ayuda vuelve en 2, 5, 10, 18 y 30 días; entre 60 y 79 %, o con ayuda, en 2 días; bajo 60 %, mañana.
4. **Día malo: una sola pregunta.** Lo no hecho no se acumula.
5. Las fechas de las pruebas salen de `calendario.md`: al cambiarlas ahí, el repaso se reordena solo.
""",antes=True)
tras("metodologia-perry-mazur/11-protocolo-chat-ramos.md","7. **Descanso protegido**",
"8. **Repaso diario** (desde el 28-12-2026; [`datos/agenda/README.md`](../datos/agenda/README.md) § Repaso diario). Si el estudiante escribe «repaso», se corre `repaso.py hoy` y se hace una pregunta a la vez, con su seguridad antes de la pauta. **Al cerrar cada clase nueva o al corregir una prueba, agregar 1 o 2 tarjetas** en `datos/agenda/tarjetas/<ramo>.md` con el formato de las vecinas (pregunta, puntos y pauta por paso) y correr `repaso.py revisar`. Reemplaza al tablero de repaso y al barrido del domingo.")
tras(A+"tablero-repaso.md","# Tablero de repaso",
"\n> **Reemplazado desde el 28-12-2026 por `repaso.py`** (ver `README.md` § Repaso diario). Queda como registro; no agregar ítems aquí.")
tras(A+"repaso-espaciado.md","# Repaso espaciado entre ramos",
"\n> **Desde el 28-12-2026 el repaso lo lleva `repaso.py`** (ver `README.md` § Repaso diario). Este archivo queda como respaldo del método; sus fechas y el barrido del domingo ya no rigen.")
tras(A+"plan-diciembre.md","# Plan de diciembre 2026",
"\n> **Desde el dom 27-12-2026 rige `plan-enero.md`.** Este queda como registro.")
p=R/"metodologia-perry-mazur/18-aprendizajes-de-sesiones.md"; t=p.read_bytes().decode("utf-8")
if "## A4 ·" not in t:
    n="""
## A4 · Los planes se cumplen poco y la justificación pierde más puntos que el resultado (revisión del 25-12)

**Caso:** revisión hecha por Claude de las semanas de la agenda y de las pruebas corregidas del banco, antes de armar enero. No es algo que haya dicho el estudiante.

**Qué se vio:**
- Se marcó como hecho cerca del **15 %** de los ítems planeados, y el **27 %** en los días con 1 a 4 ítems. Puede haber trabajo hecho sin marcar.
- En las pruebas corregidas, la respuesta final está bien ~**86 %** de las veces, pero la justificación solo **38 a 50 %**.

**Reglas [diseño, sin probar todavía]:**
- **Máximo 4 tareas y 2 h 35 por día**, en vez del tope de 3 h de A3.
- **Practicar escribiendo la respuesta completa** y corregirla por puntos, con la justificación aparte del resultado.
- **Dos piezas y nada más:** repaso diario de 15 a 20 min y un simulacro con reloj por ramo, 3 a 4 días antes, con segunda vuelta de lo que salió bajo 60 %.

**Por probar:** comparar en `datos/agenda/plan-enero.md` §5 el puntaje de cada simulacro con la nota de la PEP 2, y ver con `repaso.py estado` si sube la justificación. Si en la primera semana se hacen menos de 3 repasos, bajar a una tarjeta diaria.
"""
    t=t.rstrip("\n")+"\n"+n; p.write_bytes(t.encode("utf-8")); print("ok: 18")
