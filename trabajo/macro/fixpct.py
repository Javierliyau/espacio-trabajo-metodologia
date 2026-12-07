import sys
BS = chr(92)
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
t = t.replace(BS + chr(9) + 'ext{%}', BS + '%')      # backslash+TAB+"ext{%}" -> \%
t = t.replace(BS + ',' + BS + '%', BS + '%')          # \,\% -> \%
t = t.replace(BS + '%', BS + 'text{' + BS + '%}')     # \% -> \text{\%}
open(p, 'w', encoding='utf-8').write(t)
print('pct', t.count(BS + 'text{' + BS + '%}'), 'tabs', t.count(chr(9)))
