import sys
p = sys.argv[1]
L = open(p, encoding='utf-8').read().split('\n')
i = next(k for k, l in enumerate(L) if l.startswith("| `2026-12-03-pautas-o1-o2-control-2.md`"))
L[i + 1:i + 1] = [
    "| `2026-12-05-simulacro-control-2-mundaca.tex/.pdf` y `…-PAUTA.tex/.pdf` | (propio) | **U4 oligopolio · Control 2** | Simulacro de 60 pts con el formato de Mundaca, más una reserva y su pauta. **Actualizado el 6-12:** se suman RC5 (igualar precios), RC6 (quién lidera) y **RM3, con el estilo de su ejercicio aplicado** (P = 120 − x, C₁ = 6x₁, C₂ = 3x₂²) | No |",
    "| `2026-12-06-prediccion-final-control-2-mundaca.tex/.pdf` | (propio) | **U4 oligopolio · Control 2** | Predicción final en PDF (4 pp.): correo del 6-12, cambios por las slides 05 y 06, caja, comentes, análisis y matemático con probabilidades, resultados del ejercicio de las slides y plan O1-O3 | No |",
]
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
print('ok')
