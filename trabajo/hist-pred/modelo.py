"""Modelo de predicción PEP 1 Historia Económica Mundial (v3, 02-12-2026).

Cada pregunta de desarrollo cae primero en una unidad (peso por unidad) y luego
en un tema dentro de la unidad. Los pesos salen de una rúbrica explícita
(ver PESOS_* abajo) y se perturban con Dirichlet para medir la incertidumbre.
Formato incierto: 2 preguntas obligatorias, o elegir 2 de 3, o 2 de 4.
Cobertura: el tema tiene ficha A/B (1,0); hay ficha de otro tema de la misma
unidad (0,5, se responde con las fichas vecinas); nada (0).
"""
import itertools
import random

random.seed(20261202)

# --- Rúbrica por unidad (puntaje 0-3 en cada criterio) -----------------------
# ej = ejemplo del profesor · clase = tiempo de clase/diapositivas ·
# lect = páginas de lecturas obligatorias · alc = señal de alcance («hasta la GD»)
RUBRICA_U = {
    #       ej clase lect alc
    "U2": (1, 1, 1, 0),   # 24 diap.; L1+L4 39 pp; su ejemplo «explique trampa» es de pregunta CORTA
    "U3": (3, 3, 2, 0),   # ejemplo de desarrollo «factores RI en GB»; 56 diap.; L2+L3+L5 46 pp
    "U4": (1, 3, 3, 0),   # 44 diap. + mitad de clase 12; L6+L7+L9 102 pp
    "U5": (0, 1, 2, 3),   # 11 diap. (PGM, GD sin diap.); L8+L10 31 pp; el profesor fijó el corte «hasta la GD»
}
PESO_CRIT = (1.5, 1.0, 1.0, 1.0)

def pesos_unidad():
    s = {u: sum(w * c for w, c in zip(PESO_CRIT, v)) for u, v in RUBRICA_U.items()}
    t = sum(s.values())
    return {u: x / t for u, x in s.items()}

# --- Temas dentro de cada unidad (peso relativo dentro de la unidad) ---------
TEMAS = {
    "U2": {"R2 trampa malthusiana": 0.70, "R10 mercantilismo y protoindustria": 0.30},
    "U3": {"R1 ¿por qué GB?": 0.55, "R3 niveles de vida": 0.25, "R8 Gran Divergencia": 0.20},
    "U4": {"R4 factores 1.ª globalización": 0.33, "R5 patrón oro clásico": 0.32,
           "R6 migraciones": 0.15, "R9 capital extranjero": 0.20},
    "U5": {"R11 Gran Depresión: causas y propagación": 0.45, "R7 legado PGM": 0.35,
           "R12 ¿por qué falló el patrón oro en entreguerras?": 0.20},
}
UNIDAD = {t: u for u, d in TEMAS.items() for t in d}

FORMATOS = [(2, 0.55), (3, 0.30), (4, 0.15)]   # preguntas ofrecidas (se responden 2)
P_DISTINTA_UNIDAD = 0.85
KAPPA = 15  # concentración Dirichlet: menor = más incertidumbre


def dirichlet(base):
    g = {k: random.gammavariate(max(v * KAPPA, 1e-3), 1) for k, v in base.items()}
    t = sum(g.values())
    return {k: x / t for k, x in g.items()}


def elegir(d):
    r, acc = random.random(), 0.0
    for k, v in d.items():
        acc += v
        if r <= acc:
            return k
    return k


def prueba(pu, pt):
    n = random.choices([f for f, _ in FORMATOS], [p for _, p in FORMATOS])[0]
    qs, unidades = [], []
    while len(qs) < n:
        u = elegir(pu)
        if unidades and u in unidades and random.random() < P_DISTINTA_UNIDAD and len(set(unidades)) < 4:
            continue
        t = elegir(pt[u])
        if t in qs:
            continue
        qs.append(t); unidades.append(u)
    return qs


def cobertura(t, fichas):
    if t in fichas:
        return 1.0
    if any(UNIDAD[f] == UNIDAD[t] for f in fichas):
        return 0.5
    return 0.0


BANCO = []

def banco(sims=30000):
    if not BANCO:
        base_u = pesos_unidad()
        for _ in range(sims):
            pu = dirichlet(base_u)
            pt = {u: dirichlet(d) for u, d in TEMAS.items()}
            BANCO.append(prueba(pu, pt))
    return BANCO


def evaluar(fichas, sims=None):
    ambos = alguno = puntos = 0.0
    marg = {t: 0 for t in UNIDAD}
    B = banco()
    sims = len(B)
    for qs in B:
        for q in qs:
            marg[q] += 1
        cov = sorted((cobertura(q, fichas) for q in qs), reverse=True)[:2]
        ambos += cov[0] == 1 and cov[1] == 1
        alguno += cov[0] == 1
        puntos += sum(cov) / 2
    return ambos / sims, alguno / sims, puntos / sims, {t: c / sims for t, c in marg.items()}


if __name__ == "__main__":
    pu = pesos_unidad()
    print("Peso por unidad:", {u: round(v, 3) for u, v in pu.items()})
    _, _, _, marg = evaluar(set())
    print("\nP(el tema sale como desarrollo ofrecido):")
    for t, p in sorted(marg.items(), key=lambda x: -x[1]):
        print(f"  {p:5.1%}  {t}")
    print(f"  suma = {sum(marg.values()):.2f} preguntas ofrecidas en promedio")

    planes = {
        "v1 (solo R1 R2 R4)": {"R1 ¿por qué GB?", "R2 trampa malthusiana", "R4 factores 1.ª globalización"},
        "reparto actual (R1 R2 R3 R4 R7 R11)": {"R1 ¿por qué GB?", "R2 trampa malthusiana", "R3 niveles de vida",
            "R4 factores 1.ª globalización", "R7 legado PGM", "R11 Gran Depresión: causas y propagación"},
    }
    print()
    for nombre, f in planes.items():
        a, b, c, _ = evaluar(f)
        print(f"{nombre:45s} ambos {a:5.1%} · ≥1 {b:5.1%} · puntaje cubierto {c:5.1%}")

    # Búsqueda: mejor set de k fichas (k = 6, 7, 8) sobre todos los temas
    todos = list(UNIDAD)
    for k in (6, 7, 8):
        mejor = None
        for comb in itertools.combinations(todos, k):
            a, b, c, _ = evaluar(set(comb))
            if not mejor or a > mejor[0]:
                mejor = (a, b, c, comb)
        a, b, c, _ = evaluar(set(mejor[3]))
        print(f"\nÓptimo k={k}: ambos {a:5.1%} · ≥1 {b:5.1%} · puntaje {c:5.1%}")
        print("   ", " | ".join(mejor[3]))
