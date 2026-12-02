"""Chequeo de un archivo de bloque del mazo (2-12): tarjetas que faltan, largo y citas.

Uso:  PYTHONIOENCODING=utf-8 python chequear_bloque.py 1|2
"""
import re
import sys
from pathlib import Path

DIR = Path("C:/Proyecto Metodologia de estudio/datos/material/historia-economica-mundial")
ESPERADO = {
    "1": ["0 · R1", "A-01", "A-02", "A-03", "A-04", "0 · R4", "A-09", "A-10", "A-11", "A-12",
          "R3", "R5", "R8", "C-2", "C-3", "C-4", "C-5", "C-6", "C-10"],
    "2": ["0 · R2", "A-05", "A-06", "A-07", "A-08", "0 · R11", "A-13", "A-14", "A-15",
          "R12", "R7", "R9", "R10", "C-1", "C-11", "C-12", "C-13", "C-14"],
}
TOPE = {"0": 10, "A": 9, "B": 12, "C": 9}  # líneas de contenido (con holgura de 1-2)

n = sys.argv[1]
texto = (DIR / f"2026-12-02-mazo-pep-1-bloque-{n}.md").read_text(encoding="utf-8")
print(f"Bloque {n}: {len(texto.splitlines())} líneas · [verificar]: {texto.count('[verificar]')}")

tarjetas = []
actual = None
for linea in texto.splitlines():
    if linea.startswith("#"):
        m = re.match(r"#+\s*TARJETA\s+(.*)", linea)
        actual = [m.group(1).strip(), []] if m else None
        if actual:
            tarjetas.append(actual)
    elif actual is not None and linea.strip():
        actual[1].append(linea)


def tipo(h):
    if h.startswith("0"):
        return "0"
    if re.match(r"A-\d", h):
        return "A"
    if re.match(r"C-\d", h):
        return "C"
    return "B"


def clave(h, e):
    if e.startswith("0 · "):
        return h.startswith("0") and re.search(rf"\b{e[4:]}\b", h)
    if e.startswith("R"):
        return not h.startswith("0") and re.search(rf"\b{e}\b", h) and not re.match(r"[AC]-\d", h)
    return re.match(rf"{e}\b", h)


faltan = [e for e in ESPERADO[n] if not any(clave(h, e) for h, _ in tarjetas)]
print(f"Tarjetas encontradas: {len(tarjetas)} (esperadas {len(ESPERADO[n])}) · faltan: {faltan or 'ninguna'}")
for h, cuerpo in tarjetas:
    t = tipo(h)
    citas = sum(bool(re.search(r"\bp{1,2}\.\s*\d", l)) for l in cuerpo)
    avisos = []
    if len(cuerpo) > TOPE[t]:
        avisos.append(f"largo {len(cuerpo)} > {TOPE[t]}")
    if t == "A" and not citas:
        avisos.append("sin página citada")
    if "[verificar]" in "\n".join(cuerpo):
        avisos.append("[verificar]")
    print(f"  {t} · {h[:55]:55s} {len(cuerpo):2d} líneas · {citas} cita(s) {'⚠ ' + '; '.join(avisos) if avisos else ''}")
