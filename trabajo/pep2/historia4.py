from pathlib import Path
S = Path("C:/Proyecto Metodologia de estudio/datos/agenda/semanas")
C = [("2027-01-04.md", "una respuesta completa con reloj (25) · corregirla", "una respuesta completa con reloj (25), la HI05 (pídela en el chat) · corregirla"),
     ("2027-01-04.md", "(30): una respuesta con reloj, corregida contra la pauta de su tarjeta", "(30): la HI07 con reloj, corregida contra la pauta de su tarjeta"),
     ("2027-01-11.md", "(60): dos respuestas completas con reloj. _Si", "(60): dos respuestas completas con reloj, la HI09 y la HI10 (**la HI10 no alcanza a salir en el repaso diario**). _Si")]
import sys
for f, a, n in C:
    p = S / f; t = p.read_bytes().decode("utf-8")
    if n in t: print("ya", f); continue
    assert t.count(a) == 1, (f, t.count(a)); p.write_bytes(t.replace(a, n).encode("utf-8")); print("ok", f)
