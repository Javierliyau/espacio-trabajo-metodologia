import sys, random, collections, datetime as dt
sys.path.insert(0, "C:/Proyecto Metodologia de estudio/datos/agenda")
import repaso as R
BLOQ = {dt.date(2027,1,6): ["HI05"], dt.date(2027,1,10): ["HI07"], dt.date(2027,1,13): ["HI09", "HI10"]}
T = R.cargar(); cero = collections.Counter(); una = collections.Counter(); N = 0; mx = 0
for p in (.3, .6, .85):
    for s in range(60):
        az = random.Random(s); reg = []
        for k in range(18):
            d = R.INICIO + dt.timedelta(days=k); f = R._FECHAS.setdefault(d, R.fechas_prueba(d))
            ids, _ = R.elegir(d, T, reg, f); mx = max(mx, len(ids))
            for i in ids + [b for b in BLOQ.get(d, []) if b not in ids]:
                reg.append({"fecha": d, "id": i, "pct": 1.0 if az.random() < p else az.choice([.2, .5, .7]), "seguridad": 60, "ayuda": False})
        N += 1; v = collections.Counter(r["id"] for r in reg)
        for i in T: cero[i] += v[i] == 0; una[i] += v[i] == 1
print(N, "simulaciones, máximo", mx, "· sin ver", {i: round(100*c/N) for i, c in cero.items() if c}, "· una vez", {i: round(100*c/N) for i, c in una.items() if c > N/2})
