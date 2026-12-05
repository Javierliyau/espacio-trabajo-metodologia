import sys, collections
sys.path.insert(0, sys.argv[1])
import guia_v4 as g
dev, kdev, cidx, kc = g.banco(n=60000)
cods = list(g.PREG) + [f"otra-{u}" for u in g.UNID]
pares = collections.Counter(); prueba = collections.Counter()
for s in range(len(dev)):
    qs = [cods[i] for i in dev[s] if i >= 0]
    for a in range(len(qs)):
        for b in range(a+1, len(qs)):
            pares[tuple(sorted((qs[a], qs[b])))] += 1
    if len(qs) == 2: prueba[tuple(sorted(qs))] += 1
n = len(dev); n2 = sum(prueba.values())
print("PARES (aparecen juntas en la prueba):")
for p, c in pares.most_common(10): print(p, round(100*c/n, 1))
print("PRUEBA EXACTA (formato 2 obligatorias, % del total):")
for p, c in prueba.most_common(8): print(p, round(100*c/n, 2))
print("formato 2 oblig", round(100*n2/n,1))
