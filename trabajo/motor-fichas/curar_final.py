"""Arma glifos/banco_final.json con la curación a ojo de las hojas g1-g4."""
import json
def top(B, ch, N=24):
    return sorted([b for b in B if b['ch'] == ch], key=lambda b: -(b.get('sim') or 0))[:N]
OK = json.load(open('glifos/banco_ok.json', encoding='utf-8'))
RAW = json.load(open('glifos/banco.json', encoding='utf-8'))
# minúsculas (hojas g1/g2 desde banco_ok): excluir o conservar índices
EXCL = {'a': [12,14,16,17,22,23], 'c': [23], 'd': [13,15,17,19,22,23], 'e': [7,8,13,23],
        'm': [17,21,22,23], 'o': [3,6,7,8,11,15,17,18], 'p': [21], 'r': [5,11,14,15,16,19], 's': [22,23]}
KEEP = {'b': [0,1,2,3,4], 'f': [0,1], 'g': [0,1,3], 'h': [0,1,2], 'j': [0], 'q': [0],
        'u': [0,1,2,3,9,11,13,15,22], 'v': [0,1,3,5,6,7], 'x': [0,1,2,3,4,5], 'y': [0,1,2,3,4,5,7], 'z': []}
TODAS = 'iltn'
# mayúsculas, dígitos y puntuación (hojas g3/g4 desde banco)
KEEP_RAW = {'A': [0,1,3], 'B': [0], 'C': [0,1,2], 'D': [0], 'E': [0,1,5], 'F': [2], 'G': [0,1],
            'I': [0], 'L': [0,4], 'P': [0,1], '1': [0,1,2,3,5,6], '2': [1], '3': [0,1], '4': [0,2],
            '7': [0,1], '8': [1,2,3], '9': [0,2,3], '%': [0], '&': [0], '(': [0,1,2,6],
            ')': [0,1,2,3,7,9], ',': [7], '.': [0,1,2], ':': [2,3,5,6], '<': [0,1], '>': [0,1]}
out = {}
for ch in sorted(set(b['ch'] for b in OK)):
    if not ch.islower():
        continue
    xs = top(OK, ch)
    if ch in KEEP:   sel = [xs[k] for k in KEEP[ch] if k < len(xs)]
    elif ch in EXCL: sel = [b for k, b in enumerate(xs) if k not in EXCL[ch]]
    else:            sel = xs
    out[ch] = sel
for ch, ks in KEEP_RAW.items():
    xs = top(RAW, ch)
    out[ch] = [xs[k] for k in ks if k < len(xs)]
# segunda pasada, sobre la hoja ya limpia (recortes/f1.png)
EXCL2 = {'a': [7,11,12,13,17], 'd': [1,4,8,9,17], 'g': [1], 'h': [2], 'o': [7], 'p': [11,17,18],
         'r': [10,12,13,14], 'u': [0,5], 'y': [6]}
for ch, ks in EXCL2.items():
    out[ch] = [b for k, b in enumerate(out[ch]) if k not in ks]
out = {k: v for k, v in out.items() if v}
json.dump(out, open('glifos/banco_final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in out.items()})
