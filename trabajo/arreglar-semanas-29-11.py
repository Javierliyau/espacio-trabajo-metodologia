# -*- coding: utf-8 -*-
"""Cierra lo que quedo sin marcar del 16 al 28-11 y reescribe el dom 29."""
import io

BASE = r'C:/Proyecto Metodologia de estudio/datos/agenda/semanas/'
MOTIVO = ' → **no se hizo** (paro hasta el 27-11 y ocho dias sin estudio del 21 al 28); reabsorbido en `agenda/plan-diciembre.md`'


def cerrar(nombre, corte=None):
    """Pasa los '- [ ]' a '- [~]'. Si hay corte, solo hasta esa linea (excluida)."""
    p = BASE + nombre
    L = io.open(p, encoding='utf-8').read().split('\n')
    tope = len(L)
    if corte:
        for i, ln in enumerate(L):
            if ln.startswith(corte):
                tope = i
                break
    n = 0
    for i in range(tope):
        if L[i].startswith('- [ ] '):
            L[i] = '- [~] ' + L[i][6:] + MOTIVO
            n += 1
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
    print('%s: %d items cerrados como [~]' % (nombre, n))
    return L, p


# Semana del 16: se cierra completa (ya paso)
cerrar('2026-11-16.md')

# Semana del 23: se cierra hasta el sabado 28; el domingo 29 se reescribe
L, p = cerrar('2026-11-23.md', corte='### 2026-11-29')

# Cabecera honesta
for i, ln in enumerate(L):
    if ln.startswith('Plan dia a dia.') or ln.startswith('Plan día a día.'):
        L[i] = ('Plan día a día. `- [ ]` pendiente, `- [x]` hecho, `- [~]` movido (decir a qué día).\n\n'
                '> **Cerrada el 29-11.** El paro de carrera no bajó hasta el **vie 27-11** (votación INGECO) '
                'y la vuelta quedó para el **lun 30**, así que ninguna de las PEP supuestas de esta semana '
                'existió. Del lun 23 al sáb 28 no hubo estudio registrado: todo eso quedó como `[~]` y se '
                'reabsorbió en `agenda/plan-diciembre.md`. El dom 29 se reescribió con el plan nuevo.')
        break

# Domingo 29 nuevo
for i, ln in enumerate(L):
    if ln.startswith('### 2026-11-29'):
        L[i + 1:] = [
            '',
            'Clases: ninguna. **Mañana vuelven las clases (marcha blanca del lun 30 al vie 4: sin asistencia obligatoria y sin evaluaciones de ningún tipo).**',
            '',
            '- [ ] **Base 65 min**: E2′ (corregir E2 con la pauta, anotar seguridad) · E3 (P3 a-b) (`agenda/plan-diciembre.md` §6)',
            '- [ ] **PE-1** (45): las 6 columnas de Project Syndicate, lecturas #6-9 y #12, ~18 pp. (`agenda/plan-diciembre.md` §4)',
            '- [ ] Escribirle a Ana por la exposición de Bauman: la fecha del mié 2 se cayó con la marcha blanca, y conviene tener el guion listo para cuando el departamento dé la ventana nueva (5)',
            '- [ ] Dormir temprano: mañana a las 08:15 hay clase de Política Económica y hay que preguntarle a Salas la hora, la sala y qué páginas del IPoM entran',
            '',
        ]
        break

io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(L))
print('2026-11-23.md: cabecera y domingo 29 reescritos')
