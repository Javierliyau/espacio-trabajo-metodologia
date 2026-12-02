"""Pasa calendario.md y plan-diciembre.md al mazo óptimo de Historia (2-12)."""
from pathlib import Path

A = Path("C:/Proyecto Metodologia de estudio/datos/agenda")
MAZO = "`material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md`"

CAMBIOS = {
    "calendario.md": [
        ("condiciones por confirmar; plan: `material/historia-economica-mundial/2026-11-06-metodo-fichas-pep-1.md` §9)",
         f"condiciones por confirmar; plan vigente: mazo óptimo, {MAZO}, 37 tarjetas repartidas en pareja). "
         "**Guía de preguntas:** el profesor dijo hace tiempo que subiría una parecida a la PEP; sin confirmar. Si llega, protocolo en el §5 del mazo"),
    ],
    "plan-diciembre.md": [
        ("- H1 R1 «¿Por qué GB?» · H2 R2 «trampa malthusiana» · H3 R4 «primera globalización» · H4 6 fichas C + ficha índice y pestañas",
         f"- **Rige el mazo óptimo (2-12, tarde):** {MAZO}. Son 37 tarjetas: R1, R2, R4 y R11 en nivel A (portada + tarjetas de argumento), "
         "R3, R5, R7, R8, R9, R10 y R12 en nivel B (1 tarjeta) y 11 fichas C. Nota esperada 5,6, con ~3 h por persona (copia + fijación). "
         "El texto de las tarjetas: `…-mazo-pep-1-bloque-1.md` (tú) y `…-bloque-2.md` (tu pareja)"),
        ("**Reparto definitivo (2-12, acordado con el compañero):** `material/historia-economica-mundial/2026-12-02-reparto-fichas-pareja.md`. "
         "**Tú** (bloque RI y globalización, ~135 min): H1 R1, H3 R4, **H6 R3** (ficha B), C-2, C-3, C-5 y C-6, y la ficha índice (H7). "
         "**Compañero** (bloque Malthus y entreguerras, ~145 min): H2 R2, **H8 R7** (Primera Guerra, con tu trabajo escrito de la L8), H5 Gran Depresión, C-1 y C-4. "
         "Intercambio el **dom 6 a las 20:00**, 2.ª pasada el lun 7",
         "**Reparto (2-12, tarde):** `material/historia-economica-mundial/2026-12-02-reparto-fichas-pareja.md`. "
         "**Tú** (U3 y U4, 19 tarjetas, 182 min): R1 y R4 en A; R3, R5 y R8 en B; C-2, C-3, C-4, C-5, C-6 y C-10; más la ficha índice. "
         "**Tu pareja** (U2, U5 y R9, 18 tarjetas, 179 min): R2 y R11 en A; R12, R7, R9 y R10 en B; C-1, C-11, C-12, C-13 y C-14. "
         "Tus días: mié 2 R1 · jue 3 R4 + C-3 + C-5 · vie 4 R5 + C-4 y R3 + C-10 · sáb 5 R8 + C-2 + C-6. "
         "Intercambio el **dom 6 a las 20:00** (ficha índice) · **lun 7 fijación** (~38) + leer las del otro (20) · "
         "**jue 10: reserva de 35 min c/u por si el profesor sube la guía** (mazo §5)"),
        ("| **jue 3** | E7 · H3 |", "| **jue 3** | E7 · H3 → **R4 + C-3 + C-5** (48) |"),
        ("| **vie 4** | E8 · H4 + ", "| **vie 4** | E8 · H4 → **R5 + C-4 · R3 + C-10** (36) + "),
        ("| **sáb 5** | E9 · M1 |", "| **sáb 5** | E9 · M1 · **R8 + C-2 + C-6** (24) |"),
        ("| **lun 7** (feriado) | 2.ª pasada de Historia · M2 |",
         "| **lun 7** (feriado) | **fijación de Historia** (38) + tarjetas de la pareja (20) · M2 |"),
        ("patrones de Historia D−1 (15) · *si no:* M5 · μ2 |",
         "patrones de Historia D−1 (15) · *si no:* M5 · μ2 · **Historia: 10 min con la pareja + reserva de la guía (35, solo si llegó)** |"),
    ],
}

for nombre, cambios in CAMBIOS.items():
    p = A / nombre
    t = p.read_text(encoding="utf-8")
    for viejo, nuevo in cambios:
        assert t.count(viejo) == 1, f"{nombre}: {t.count(viejo)} × {viejo[:50]!r}"
        t = t.replace(viejo, nuevo)
    p.write_bytes(t.encode("utf-8"))
    print(nombre, len(cambios), "cambios")
