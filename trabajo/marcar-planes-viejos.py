# -*- coding: utf-8 -*-
"""Marca plan-pep-noviembre.md y plan-paro.md como cerrados por plan-diciembre.md."""
import io

AV = {
    r'C:/Proyecto Metodologia de estudio/datos/agenda/plan-pep-noviembre.md':
        '> **CERRADO el 29-11-2026.** El paro de carrera no bajó hasta el vie 27-11 y la vuelta quedó '
        'para el lun 30, con toda la semana del 30-11 al 4-12 en marcha blanca (sin evaluaciones de '
        'ningún tipo) y el calendario evaluativo reanudándose el mié 9-12. **Ninguna de las fechas de '
        'este plan —ni las del §3 ni las del §3 bis— existió.** Lo reemplaza '
        '`agenda/plan-diciembre.md`, que se queda con el formato de la sesión base y la lista de '
        'trozos. Se conserva como registro de lo que se ejecutó: 3,5 trozos de 26 (E1, M3, E2 a '
        'medias, μ1 con 2/10).',
    r'C:/Proyecto Metodologia de estudio/datos/agenda/plan-paro.md':
        '> **CERRADO el 29-11-2026: el paro terminó.** La votación INGECO del vie 27-11 bajó la '
        'paralización de carrera (227-34), terminó la adhesión al paro federativo (218-45) y validó '
        'las garantías académicas (244-13). Se volvió a clases el lun 30-11. El «modo paro» de este '
        'archivo ya no aplica; el plan vigente es `agenda/plan-diciembre.md`.',
}

for p, nota in AV.items():
    L = io.open(p, encoding='utf-8').read().split('\n')
    if L[0].startswith('> **CERRADO') or (len(L) > 2 and L[2].startswith('> **CERRADO')):
        print('ya marcado: %s' % p.rsplit('/', 1)[1])
        continue
    L[1:1] = ['', nota]           # justo despues del titulo
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
    print('marcado: %s' % p.rsplit('/', 1)[1])
