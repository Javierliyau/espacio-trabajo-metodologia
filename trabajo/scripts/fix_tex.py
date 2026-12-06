import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
BS = chr(92)
s = s.replace('\r' + 'ojo{}', BS + 'rojo{}')
if BS + 'newcommand{' + BS + 'rojo}' not in s:
    s = s.replace(BS + 'newcommand{' + BS + 'up}',
                  BS + 'newcommand{' + BS + 'rojo}{' + BS + 'textcolor{red}{$' + BS + 'bullet$}}\n' + BS + 'newcommand{' + BS + 'up}', 1)
s = s.replace('→', '$' + BS + 'to$').replace('×', '$' + BS + 'times$')
print('no-latin1:', sorted({c for c in s if ord(c) > 255}))
open(p, 'w', encoding='utf-8', newline='\n').write(s)
