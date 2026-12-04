import sys
base = "C:/Proyecto Metodologia de estudio/datos/agenda/"
R = [
 ("calendario.md",
  "(dato del estudiante 13-11; condiciones por confirmar; plan vigente: mazo óptimo, `material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md`, 37 tarjetas repartidas en pareja). **Guía de preguntas:** el profesor dijo hace tiempo que subiría una parecida a la PEP; sin confirmar. Si llega, protocolo en el §5 del mazo",
  "(dato del estudiante 13-11; condiciones por confirmar). **Guía de estudio: llegó el 4-12** (16 conceptos + 15 preguntas, `material/historia-economica-mundial/profesor-2026-12-04/`). **Plan vigente: mazo definitivo** (`material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md`): 14 tarjetas, 1 por pregunta (estudiante P1, P6, P7, P8, P9 = R1, P10, P11; Benjamín P2, P3·P4, P5, P12, P13, P14, P15), conceptos ★ al reverso y ficha índice; nota esperada 5,3 con ~266 min de pareja. Reemplaza al mazo óptimo del 2-12"),
 ("semanas/2026-11-30.md",
  "y **si va a subir la guía de preguntas** que anunció (si llega: mismo archivo, §5)",
  "· **la guía llegó (4-12) → rige el mazo definitivo** (`material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md`; lo que falta preguntar está en su §11: hora, condiciones de las fichas, formato y si es una hoja por pareja)"),
 ("semanas/2026-11-30.md",
  "**Historia: R5 B + C-4 y R3 B + C-10** (~36; R4, que iba aquí como H3, pasó al jue 3: mazo óptimo §4)",
  "**Historia: P11 + P10 del mazo definitivo** (~47, frente + ★; reemplaza R5 + C-4 y R3 + C-10, que se cancelan: `material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md` §5-6; texto en `…-mazo-definitivo-bloque-1.md`)"),
 ("semanas/2026-11-30.md",
  "**Historia: R8 B + C-2 + C-6** (~24; antes H4; la ficha índice pasa al dom 6)",
  "**Historia: P7 + P8** (~41; P7 son 6 min si R4 ya está copiada: solo el reverso) y, si alcanza, **P6 + P1** (~32; si no, lun 7 temprano) (reemplaza R8 + C-2 + C-6: mazo definitivo §6)"),
 ("semanas/2026-11-30.md",
  "**Historia, 20:00: intercambio de fotos con tu pareja → ficha índice con las pestañas** (15, aparte de los 140) (`material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md` §3)",
  "**Historia, 20:00: intercambio de fotos con Benjamín → ficha índice** (10, aparte de los 140; se copia tal cual del `material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md` §7)"),
 ("semanas/2026-12-07.md",
  "**fijación de Historia** (~38: tapar cada tarjeta propia y decir su «porque → entonces» antes de leerla; las que no salgan vuelven el mié 9; `material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md` §4)",
  "**fijación de Historia** (~22: tapar el frente de cada una de tus 7 tarjetas y decir la tesis y sus «porque → entonces», más los 8 ★ en voz alta; las que no salgan vuelven el mié 9 · + leer las 7 de Benjamín y marcar dudas, 20 · si P6 y P1 quedaron del sáb, van antes, ~32; `material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md` §6)"),
 ("semanas/2026-12-07.md",
  "**tesis de las portadas y las B de Historia** en voz alta, sin mirar (15)",
  "**las 14 tesis de Historia** en voz alta, sin mirar (15)"),
 ("semanas/2026-12-07.md",
  "**Historia D−1**: portadas y B (15, si no se hizo arriba) · 10 min con tu pareja (cada uno le explica al otro una pregunta de su bloque) · **reserva de la guía** (35, solo si el profesor la subió: `material/historia-economica-mundial/2026-12-02-mazo-optimo-pep-1.md` §5; si no llegó, opcional: un desarrollo con reloj, 22, con el mazo en la mano)",
  "**Historia D−1** (~30): 10 min con Benjamín (cada uno le explica al otro su tarjeta más probable: P11 y P2) · **1 respuesta escrita con reloj** (20, P14 o P11, con la tarjeta en la mano) (`material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md` §6; la reserva de la guía ya no hace falta: la guía llegó el 4-12)"),
 ("plan-diciembre.md",
  "- **Rige el mazo óptimo (2-12, tarde):**",
  "- **Desde el 4-12 rige el MAZO DEFINITIVO** (el profesor subió la guía de estudio): `material/historia-economica-mundial/2026-12-04-mazo-definitivo-pep-1.md`. Son **14 tarjetas, 1 por pregunta de la guía** (frente = respuesta de desarrollo nivel B, reverso = conceptos ★) + ficha índice. **Tú:** P9 = R1 (hecha), P11, P10, P7, P8, P6 y P1 (120 min) · **Benjamín:** P2, P15, P12, P3·P4, P14, P13 y P5 (136 min). Nota esperada 5,3 (el mazo viejo, 4,35). Días: vie 4 P11 + P10 · sáb 5 P7 + P8 (+ P6 + P1) · dom 6 20:00 fotos + ficha índice · lun 7 fijación (~22) + leer las de Benjamín (20) · mié 9 las 14 tesis · jue 10 10 min juntos + 1 respuesta con reloj. **Lo que sigue en esta viñeta y la siguiente quedó reemplazado.**\n- ~~Rige el mazo óptimo (2-12, tarde):~~"),
]
for f, old, new in R:
    p = base + f
    s = open(p, encoding="utf-8").read()
    n = s.count(old)
    if n != 1:
        print("NO", f, n, old[:60]); continue
    open(p, "w", encoding="utf-8", newline="").write(s.replace(old, new))
    print("ok", f)
