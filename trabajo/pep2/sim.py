import sys, collections
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[1] + "/..") 
import repaso
cero, una, mx = collections.Counter(), collections.Counter(), 0
N = 0
for p in (0.3, 0.6, 0.85):
    for s in range(60):
        v, m = repaso.simular(int(sys.argv[2]), p, s, True); N += 1; mx = max(mx, m)
        for i, n in v.items():
            cero[i] += n == 0; una[i] += n == 1
print(N, "simulaciones · máximo al día", mx)
print("sin ver:", {i: c for i, c in cero.items() if c} or "ninguna")
print("vistas una sola vez (% de veces):", {i: round(100*c/N) for i, c in una.items() if c > N/2})
