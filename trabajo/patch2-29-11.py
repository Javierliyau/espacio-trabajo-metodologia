# -*- coding: utf-8 -*-
"""Corrige la aritmetica de huecos del 10.3 y coloca las segundas pasadas en los dias libres."""
import io

A = r'C:/Proyecto Metodologia de estudio/datos/agenda/plan-diciembre.md'
S = r'C:/Proyecto Metodologia de estudio/datos/agenda/semanas/2026-12-07.md'


def sub(path, viejo, nuevo):
    T = io.open(path, encoding='utf-8').read()
    if viejo not in T:
        raise SystemExit('no encontrado en %s: %s' % (path.rsplit('/', 1)[1], viejo[:70]))
    io.open(path, 'w', encoding='utf-8', newline='\n').write(T.replace(viejo, nuevo, 1))
    print('ok: %s' % path.rsplit('/', 1)[1])


# 1. Aritmetica honesta de los huecos
sub(A,
    '- **Y aquí está el hallazgo.** Sobran ~8 días, o sea **~16 huecos de trozo**. La tentación es',
    '- **Y aquí está el hallazgo.** 20 días × 2 huecos = 40; los 24 trozos nuevos y los dos ensayos '
    'ocupan ~26, así que sobran **~14 huecos**. Pero están mal repartidos: casi todos caen después '
    'del dom 13, y las PEP de Econometría (jue 10) e Historia (vie 11) llegan antes. Para esas dos '
    'la segunda pasada tiene que entrar en los **feriados del lun 7 y mar 8**, que es justo donde el '
    'calendario 2-5-10 la pide; para Macro y Micro (PEP del 14 al 17) entra en los días 14 al 18, que '
    'están libres. La tentación es')

# 2. Regla de reordenamiento
sub(A,
    '## 8. Lo que está en riesgo y no es un trozo',
    '- **La segunda pasada no se negocia.** Antes de cada PEP, cada trozo de ese ramo vuelve una vez '
    'más, cerrado y solo con lo que fue ✗ o quedó con seguridad < 80 %. Si un día hay que elegir '
    'entre un trozo nuevo y la segunda pasada de uno viejo, **gana la segunda pasada** (§10.2): un '
    'trozo visto tres veces vale más que dos vistos una vez.\n\n'
    '## 8. Lo que está en riesgo y no es un trozo')

# 3. Lunes 7 y martes 8 (feriados): segunda pasada de Historia y Econometria
sub(S,
    '- [ ] **PE-9** (90)',
    '- [ ] **Segunda pasada de Historia** (30): las 10 fichas cerradas, decir la tesis de cada una en '
    'voz alta sin mirar; las que no salgan vuelven mañana (`agenda/plan-diciembre.md` §10.2)\n'
    '- [ ] **PE-9** (90)')

sub(S,
    '- [ ] **PE-10** (90)',
    '- [ ] **Segunda pasada de Econometría** (30): solo los ✗ del ensayo del dom 6 y lo que quedó con '
    'seguridad < 80 %, cerrado (`agenda/plan-diciembre.md` §10.2)\n'
    '- [ ] **PE-10** (90)')

# 4. Sabado 12: el colchon pasa a ser segunda pasada de Macro y Micro
sub(S,
    '- [ ] Colchón: aquí entra lo que se haya caído en la semana (incluido el ensayo de Econometría del dom 6)',
    '- [ ] **Segunda pasada de Macro y Micro** (30): los ✗ de M4-M7 y de μ1-μ4, cerrados '
    '(`agenda/plan-diciembre.md` §10.2)\n'
    '- [ ] Colchón: aquí entra lo que se haya caído en la semana (incluido el ensayo de Econometría del dom 6)')
