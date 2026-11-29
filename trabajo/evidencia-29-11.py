# -*- coding: utf-8 -*-
"""Anade el 10 (justificacion con la evidencia) y corrige el 2 de plan-diciembre.md."""
import io

P = r'C:/Proyecto Metodologia de estudio/datos/agenda/plan-diciembre.md'
T = io.open(P, encoding='utf-8').read()

VIEJO_ERR = ('- **Base (65 min):** 10 min de errores tapados (primero los **R**) + **trozo A** (25) '
             '+ 5 de pausa + **trozo B** (25). A los 65 min se para. Después, 10 min sin pantalla.')
NUEVO_ERR = ('- **Base (70 min):** **15 min de recuperación tapada** (primero los **R**) + **trozo A** (25) '
             '+ 5 de pausa + **trozo B** (25). A los 70 min se para. Después, 10 min sin pantalla. '
             '(Eran 10 min hasta el 29-11; se suben a 15 por la regla 3 de `metodologia-perry-mazur/16-evidencia-olvido-y-paro.md`, §10 de este plan.)')

VIEJO_CUR = ('- **Curva del olvido:** los ✗ vuelven tapados en los 10 min de errores a los **+2 y +5 días**.')
NUEVO_CUR = ('- **Curva del olvido:** los ✗ vuelven tapados en los 15 min de recuperación a los **+2, +5 y +10 días** '
             '(calendario creciente de la regla 1), y además **cada trozo entero se repite una segunda vez** en uno '
             'de los días libres antes de la PEP de su ramo: cerrado, solo lo que fue ✗ o quedó con seguridad < 80 %.')

for a, b in ((VIEJO_ERR, NUEVO_ERR), (VIEJO_CUR, NUEVO_CUR)):
    if a not in T:
        raise SystemExit('no encontrado: %s' % a[:60])
    T = T.replace(a, b, 1)

T = T.rstrip('\n') + '\n' + io.open(
    r'C:/Espacio de trabajo Metodologia de estudio/trabajo/seccion10.md', encoding='utf-8').read()
io.open(P, 'w', encoding='utf-8', newline='\n').write(T)
print('plan-diciembre.md: §2 corregido y §10 añadido (%d líneas)' % T.count('\n'))
