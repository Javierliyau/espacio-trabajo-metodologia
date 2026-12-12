from fractions import Fraction as F
import itertools
def chk(n, a, b):
    print(("OK  " if a == b else "MAL ") + n, a, "" if a == b else f"esperado {b}")

# --- C1
chk("C1 eps", F(1)/(F(100, 250)), F(5, 2))

# --- juegos
def nash(m):
    r, c = len(m), len(m[0])
    return [(i, j) for i in range(r) for j in range(c)
            if all(m[i][j][0] >= m[k][j][0] for k in range(r)) and all(m[i][j][1] >= m[i][k][1] for k in range(c))]
def dom_f(m):
    r, c = range(len(m)), range(len(m[0]))
    return [(i, k) for i in r for k in r if i != k and all(m[i][j][0] < m[k][j][0] for j in c)]
def dom_c(m):
    r, c = range(len(m)), range(len(m[0]))
    return [(j, k) for j in c for k in c if j != k and all(m[i][j][1] < m[i][k][1] for i in r)]
# A1: filas No entrar/Entrar; columnas Acomodar/Guerra
a1 = [[(1, 9), (1, 9)], [(5, 4), (-2, 2)]]
chk("A1 Nash", nash(a1), [(0, 1), (1, 0)])
a2 = [[(5, 4), (1, 2), (2, 1)], [(2, 1), (3, 5), (1, 3)], [(1, 3), (2, 4), (6, 2)]]
chk("A2 filas dominadas", dom_f(a2), [])
chk("A2 columnas dominadas", dom_c(a2), [(2, 1)])
a2b = [f[:2] for f in a2]
chk("A2 tras quitar Derecha", dom_f(a2b), [(2, 1)])
chk("A2 reducida sin mas dominadas", (dom_f(a2b[:2]), dom_c(a2b[:2])), ([], []))
chk("A2 Nash", nash(a2), [(0, 0), (1, 1)])
# RA2 compromiso
def sub(no, ac, gu):
    r = ac if ac[1] > gu[1] else gu
    return r if r[0] > no[0] else no
sin, con = sub((0, 15), (5, 7), (-4, 3)), sub((0, 11), (5, 3), (-4, 5))
chk("RA2 sin invertir", sin, (5, 7)); chk("RA2 invirtiendo", con, (0, 11))

# --- monopolio con 2 grupos x_i = a_i - b_i p
def EC(a, b, p):
    x = max(F(0), a - b * p); return x * x / (2 * b)
def unico(g, c):
    # busca en todos los tramos, costo c*x
    best = None
    for s in ([0], [1], [0, 1]):
        A, B = sum(g[i][0] for i in s), sum(g[i][1] for i in s)
        p = (F(A, B) + c) / 2
        x = [max(F(0), a - b * p) for a, b in g]
        pi = (p - c) * sum(x)
        if best is None or pi > best[0]: best = (pi, p, x)
    return best
def tercer(g, c):
    p = [(F(a, b) + c) / 2 for a, b in g]
    x = [a - b * q for (a, b), q in zip(g, p)]
    return sum((q - c) * y for q, y in zip(p, x)), p, x
def rejilla(g, cost):
    top = max(F(a, b) for a, b in g)
    return max((lambda X: (float(q) * X - cost(X), float(q)))(sum(max(0.0, a - b * float(q)) for a, b in g))
               for q in (top * k / 6000 for k in range(6001)))
g = [(500, 1), (700, 2)]
u, t = unico(g, 100), tercer(g, 100)
chk("III a", u, (67500, 250, [250, 200])); chk("III b", t, (71250, [300, 225], [200, 250]))
print("rejilla III", rejilla(g, lambda X: 100 * X))
chk("III eps", [b * p / x for (a, b), p, x in zip(g, t[1], t[2])], [F(3, 2), F(9, 5)])
chk("III EC", [EC(*g[0], u[1]), EC(*g[1], u[1]), EC(*g[0], t[1][0]), EC(*g[1], t[1][1])], [31250, 10000, 20000, 15625])
chk("III ET", (u[0] + 41250, t[0] + 35625), (108750, 106875))
chk("III excluir a 350", 250 * 150, 37500)
g = [(400, 1), (320, 2)]
u, t = unico(g, 60), tercer(g, 60)
chk("RM1 a", u, (28900, 230, [170, 0])); chk("RM1 ambos", (150 - 60) * (720 - 450), 24300)
print("rejilla RM1", rejilla(g, lambda X: 60 * X))
chk("RM1 b", t, (33900, [230, 110], [170, 100]))
chk("RM1 EC", [EC(*g[0], 230), EC(*g[1], 230), EC(*g[1], 110)], [14450, 0, 2500])
# RM2 costo X^2/4
x1, x2 = F(100), F(100); X = x1 + x2
chk("RM2 IMg=CMg", (300 - 2 * x1, 200 - x2, X / 2), (100, 100, 100))
p1, p2 = 300 - x1, 200 - x2 / 2
chk("RM2 p, pi", (p1, p2, p1 * x1 + p2 * x2 - X * X / 4), (200, 150, 25000))
chk("RM2 eps/L", (p1 / x1, 2 * p2 / x2, (p1 - 100) / p1, (p2 - 100) / p2), (2, 3, F(1, 2), F(1, 3)))
X = F(200); p = (700 - X) / 3
chk("RM2 unico", (F(700, 3) - F(2, 3) * X, p, 300 - p, 400 - 2 * p, p * X - X * X / 4), (100, F(500, 3), F(400, 3), F(200, 3), F(70000, 3)))
print("rejilla RM2", rejilla([(300, 1), (400, 2)], lambda X: X * X / 4))
# RM3
x = F(25); p = 120 - 2 * x
chk("RM3 a", (120 - 4 * x, p, (p - 20) * x, (120 - p) * x / 2, (p - 20) * (50 - x) / 2), (20, 70, 1250, 625, 625))
chk("RM3 b", (120 - 20) * F(50) / 2, 2500)
chk("RM3 d", 1250 + 625, 1875)
