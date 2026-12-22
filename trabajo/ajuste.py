import sys
from pathlib import Path
f=Path(sys.argv[1]); t=f.read_text(encoding="utf-8")
R=[
("dependía del crecimiento alemán. Muchos","dependía del crecimiento alemán y porque transferir recursos reales entre países sería muy difícil. Muchos"),
("element of uncertainty” (p. 38).","element of uncertainty” (p. 38). También discuten con la economía de manual, pues el ajuste de mercado tomó mucho más tiempo del que suponen los economistas (pp. 29 y 34)."),
("libre movilidad de trabajo y capital. Para","libre movilidad de trabajo y capital, mientras el Estado rara vez recaudaba más del 15 % del PIB (p. 21). Para"),
("reparaciones, y recién en 1924","reparaciones, hubo ocupaciones en 1921 y 1923, y recién en 1924"),
("ordenó los pagos (pp. 37-38).","ordenó los pagos (pp. 37-38). Así, los errores de juicio y de política se sumaron al daño de la guerra (p. 36)."),
("Gran Depresión. Vemos tres","Gran Depresión. Valoramos también su equilibrio frente a Keynes y su honestidad al admitir que se sabe poco de la banca internacional de la época (p. 28). Vemos tres"),
]
for a,b in R:
    assert t.count(a)==1,a
    t=t.replace(a,b)
f.write_text(t,encoding="utf-8")
