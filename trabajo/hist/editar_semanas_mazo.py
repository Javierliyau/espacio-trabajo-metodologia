"""Pone al día las semanas del 30-11 y del 7-12 con el calendario del mazo óptimo (2-12)."""
from pathlib import Path

BASE = Path("C:/Proyecto Metodologia de estudio/datos/agenda/semanas")
MAZO = "`material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md`"
B1 = "`material/historia-economica-mundial/2026-12-02-mazo-pep-1-bloque-1.md`"
REPARTO = "`material/historia-economica-mundial/2026-12-02-reparto-fichas-pareja.md`"

CAMBIOS = {
    "2026-11-30.md": [
        # mié 2: H1
        ("- [ ] **1 · Base 70 min**: E5 (P5 a-c) · **H1** (ficha R1 «¿Por qué GB?», viene del mar 1; es de tu mitad) + puntos y hora (`agenda/plan-diciembre.md` §6)",
         "- [ ] **1 · Base 70 min**: E5 (P5 a-c) · **H1 = R1 nivel A** (ficha R1 «¿Por qué GB?», viene del mar 1; es de tu mitad): "
         f"el caso y las 5 tarjetas ya están escritos ({B1}), **falta copiarlas a mano** (~36) + puntos y hora (`agenda/plan-diciembre.md` §6)"),
        # mié 2: mazo hecho + avisar a la pareja (después del ítem 0)
        ("Las fichas se intercambian el **dom 6** para la 2.ª pasada del lun 7",
         "Las fichas se intercambian el **dom 6** para la 2.ª pasada del lun 7{NL}"
         "- [x] **Mazo de Historia (con Claude, 2-12)**: cantidad y diseño óptimos (37 tarjetas: 4 preguntas en nivel A, 7 en B y 11 fichas C; "
         f"nota esperada 5,6), reparto nuevo y protocolo si el profesor sube la guía → {MAZO}{{NL}}"
         "- [ ] **0b · Avisarle a tu pareja el reparto nuevo y mandarle su bloque** (5): el borrador del mensaje está en "
         f"{REPARTO} y el archivo que se le manda es `…-mazo-pep-1-bloque-2.md`. Tiene que ser hoy: su bloque empieza el jue 3"),
        # jue 3: R4 + C-3 + C-5
        ("- [ ] **Base 70 min**: E6 (P5 d-f) · **μ1′** (repetir C1-C2; vuelve a su día porque H2 se adelantó al mié 2) + puntos y hora (`agenda/plan-diciembre.md` §3 y §6)",
         "- [ ] **Base 70 min**: E6 (P5 d-f) · **μ1′** (repetir C1-C2; vuelve a su día porque H2 se adelantó al mié 2) + puntos y hora (`agenda/plan-diciembre.md` §3 y §6){NL}"
         f"- [ ] **Historia · R4 nivel A + C-3 + C-5** (~48, copia a mano): portada + A-09 a A-12 y las dos fichas C, de {B1} "
         "(calendario: `…-mazo-optimo-pep-1.md` §4)"),
        # vie 4: preguntas en clase de Historia
        ("(si no se pueden, H3-H5 se responden de memoria con reloj, §3)",
         f"(si no se pueden, H3-H5 se responden de memoria con reloj, §3; si limita la cantidad o solo deja citas: {MAZO} §3) "
         "y **si va a subir la guía de preguntas** que anunció (si llega: mismo archivo, §5)"),
        # vie 4: base
        ("- [ ] **Base 70 min**: E7 (P2 c-e y P6) · H3 (ficha R4 «primera globalización») + puntos y hora (`agenda/plan-diciembre.md` §6)",
         "- [ ] **Base 70 min**: E7 (P2 c-e y P6) · **Historia: R5 B + C-4 y R3 B + C-10** (~36; R4, que iba aquí como H3, pasó al jue 3: "
         "mazo óptimo §4) + puntos y hora (`agenda/plan-diciembre.md` §6)"),
        # sáb 5: base
        ("- [ ] **Base ~55 min**: E8 (P4 a-b) · **H4, tu mitad** (3 de las 6 fichas C; la ficha índice y las pestañas, cuando tengas las del compañero) + puntos y hora (`agenda/plan-diciembre.md` §6)",
         "- [ ] **Base ~55 min**: E8 (P4 a-b) · **Historia: R8 B + C-2 + C-6** (~24; antes H4; la ficha índice pasa al dom 6) + puntos y hora (`agenda/plan-diciembre.md` §6)"),
        # dom 6: intercambio + índice
        ("si dio < 4,5, la meta baja a 5,2 por escrito (`agenda/plan-diciembre.md` §2 ter)",
         "si dio < 4,5, la meta baja a 5,2 por escrito (`agenda/plan-diciembre.md` §2 ter){NL}"
         f"- [ ] **Historia, 20:00: intercambio de fotos con tu pareja → ficha índice con las pestañas** (15, aparte de los 140) ({MAZO} §3)"),
    ],
    "2026-12-07.md": [
        # lun 7: fijación
        ("**2.ª pasada de Historia** (las fichas cerradas: la tesis de cada una en voz alta sin mirar; las que no salgan vuelven el mié 9)",
         "**fijación de Historia** (~38: tapar cada tarjeta propia y decir su «porque → entonces» antes de leerla; "
         f"las que no salgan vuelven el mié 9; {MAZO} §4)"),
        # lun 7: tarjetas de la pareja
        ("- [ ] **Fichas del compañero** (20): leer H2, H5 y sus 3 fichas C (intercambiadas el dom 6), marcar dudas y armar la ficha índice con las pestañas si falta. Entran a la 2.ª pasada",
         "- [ ] **Tarjetas de tu pareja** (20): leer sus 18 (bloque 2: R2, R11, R12, R7, R9, R10 y 5 fichas C, intercambiadas el dom 6), "
         "marcar dudas y armar la ficha índice si no quedó el dom 6"),
        # mié 9: tesis
        ("**tesis de las fichas de Historia** en voz alta (15)",
         "**tesis de las portadas y las B de Historia** en voz alta, sin mirar (15)"),
        # jue 10: D−1 + reserva de la guía
        ("el trozo del ramo con mayor brecha (M5 ya se hizo el mar 8) + puntos y hora (`agenda/plan-diciembre.md` §6)",
         "el trozo del ramo con mayor brecha (M5 ya se hizo el mar 8) + puntos y hora (`agenda/plan-diciembre.md` §6){NL}"
         "- [ ] **Historia D−1**: portadas y B (15, si no se hizo arriba) · 10 min con tu pareja (cada uno le explica al otro una pregunta de su bloque) · "
         f"**reserva de la guía** (35, solo si el profesor la subió: {MAZO} §5; si no llegó, opcional: un desarrollo con reloj, 22, con el mazo en la mano)"),
    ],
}

for nombre, cambios in CAMBIOS.items():
    p = BASE / nombre
    texto = p.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in texto else "\n"
    for viejo, nuevo in cambios:
        n = texto.count(viejo)
        assert n == 1, f"{nombre}: {n} coincidencias de {viejo[:60]!r}"
        texto = texto.replace(viejo, nuevo.replace("{NL}", nl))
    p.write_bytes(texto.encode("utf-8"))
    print(f"{nombre}: {len(cambios)} cambios")
