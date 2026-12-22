import pathlib

P = pathlib.Path(r"C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/2026-12-22-pauta-etapas-2-y-3.md")
t = P.read_text(encoding="utf-8")


def tramo(inicio, fin, nuevo):
    global t
    a = t.index(inicio)
    b = t.index(fin, a)
    t = t[:a] + nuevo + t[b:]


tramo("**Ejemplo a mano (TP_DUMMY)", "**Descuenta:** no justificar los IV",
"""**Ejemplo a mano (TP_DUMMY), por si piden calcular un WOE.** Cifras exactas de la tramificación de la Etapa 2 (`bins_adj`, base completa).

| Tramo | Total | Y=1 | Y=0 | % de los 1 | % de los 0 | WOE | IV del tramo |
|---|---|---|---|---|---|---|---|
| TP = sí | 39.882 | 9.103 | 30.779 | 15,11 % | 28,37 % | ln(15,11/28,37) = −0,630 | 0,0835 |
| TP = no | 128.832 | 51.131 | 77.701 | 84,89 % | 71,63 % | ln(84,89/71,63) = +0,170 | 0,0225 |
| Total | 168.714 | 60.234 | 108.480 | 100 % | 100 % | | **0,106** |

IV = (0,1511 − 0,2837)(−0,630) + (0,8489 − 0,7163)(0,170) = 0,0835 + 0,0225 = **0,106**.

""")

tramo("`split_df`, 70/30, semilla 2026.", "## B2.",
"""`split_df`, 70/30, semilla 2026, **antes** de tramificar: `woebin` se calcula solo con entrenamiento y se lleva al test con `woebin_ply`.

| Muestra | N | Y=1 | Tasa |
|---|---|---|---|
| Entrenamiento | 117.838 | 42.139 | 35,8 % |
| Test | 50.876 | 18.095 | 35,6 % |

Al calcular solo con entrenamiento, algunos cortes difieren de los de la Etapa 2: CLEC 440, 520, 640 y 760 (antes 440, 540, 600 y 700) y notas 5,35, 5,55, 6,0 y 6,35 (antes 5,5, 5,8, 6,0 y 6,3). M1, TP y edad no cambian.

IV en entrenamiento: CLEC 0,743 · M1 0,636 · Notas 0,394 · TP 0,109 · DEPENDENCIA_3 0,104 · Edad 0,049 · BEA 0,033 · RINDE_M2 0,023.

**Descuenta:** estimar con toda la base, tramificar antes de separar, no fijar semilla. **Estado:** ✔.

""")

tramo("- M3: z = ", "## B4.",
"""- M3: z = −0,577 + 0,550 CLEC + 0,449 M1 + 0,416 NOTAS + 0,345 TP + 0,131 EDAD (cada una en WOE).

**Estado:** ✔ el signo está explicado y el informe escribe la ecuación.

## B3. Tres modelos alternativos (20 pts)

- **M1:** las 8 variables.
- **M2:** `step()` por AIC en ambas direcciones; saca solo BEA (7). Por AIC se queda una variable si su p es menor que 0,157, por eso conserva RINDE_M2.
- **M3:** juicio experto, 5 variables con signo correcto y significativas.
- **Top 6 (referencia):** la receta del script de clase (6 mayores IV). No cuenta como cuarto candidato.

| Variable | M1 | M2 | Top 6 | M3 |
|---|---|---|---|---|
| Intercepto | −0,578 | −0,578 | −0,577 | −0,577 |
| CLEC | 0,551 | 0,551 | 0,552 | 0,550 |
| M1 | 0,458 | 0,458 | 0,453 | 0,449 |
| NOTAS | 0,417 | 0,417 | 0,415 | 0,416 |
| TP | 0,349 | 0,349 | 0,353 | 0,345 |
| DEPENDENCIA_3 | −0,037 (p 0,102) | −0,037 (p 0,097) | −0,036 (p 0,105) | no entra |
| EDAD | 0,131 | 0,131 | 0,131 | 0,131 |
| BEA | 0,000 (p 0,995) | no entra | no entra | no entra |
| RINDE_M2 | −0,077 (p 0,091) | −0,077 (p 0,091) | no entra | no entra |

Los demás coeficientes tienen p < 0,001.

Por qué salen tres variables (β según qué más está en el modelo):

| Variable | Sola | + CLEC | + CLEC + M1 | + las 5 de M3 |
|---|---|---|---|---|
| DEPENDENCIA_3 | 1,000 | 0,253 | 0,003 | −0,036 |
| BEA | 1,000 | 0,361 | 0,267 | 0,010 |
| RINDE_M2 | 1,000 | 0,539 | −0,067 | −0,075 |

**Descuenta:** tres modelos casi iguales sin lógica, no explicar el signo contrario. **Estado:** ✔.

""")

tramo("| Modelo | Var. | AIC |", "**Descuenta:** elegir «porque sí»",
"""| Modelo | Var. | AIC | BIC | McFadden | KS | AUC | Gini | Signo contrario | p > 0,05 |
|---|---|---|---|---|---|---|---|---|---|
| M1 | 8 | 132.193 | 132.280 | 0,1399 | 0,3530 | 0,740 | 0,4796 | 2 | 3 |
| M2 | 7 | **132.191** | 132.268 | 0,1399 | 0,3530 | 0,740 | 0,4795 | 2 | 2 |
| Top 6 | 6 | 132.191 | 132.259 | 0,1398 | 0,3526 | 0,740 | 0,4794 | 1 | 1 |
| **M3** | 5 | 132.192 | **132.250** | 0,1398 | 0,3525 | 0,740 | 0,4795 | 0 | 0 |

McFadden = 1 − ln L(modelo) / ln L(solo intercepto). Es casi igual en los cuatro, así que no desempata.

**Elegido: M3.** Empata en discriminación, es el único sin signos contrarios ni variables no significativas, usa menos variables y tiene el menor BIC.

""")

tramo("| Modelo | KS train | KS test |", "## B6.",
"""| Modelo | KS train | KS test | Gini train | Gini test | Caída (pts) |
|---|---|---|---|---|---|
| M1 | 0,3530 | 0,3506 | 0,4796 | 0,4770 | 0,25 |
| M2 | 0,3530 | 0,3506 | 0,4795 | 0,4770 | 0,25 |
| Top 6 | 0,3526 | 0,3505 | 0,4794 | 0,4770 | 0,24 |
| M3 | 0,3525 | 0,3506 | 0,4795 | 0,4770 | 0,25 |

Referencias de clase 5: KS sobre 35 % (M3: 35,3 % train, 35,1 % test) y caída del Gini bajo 10 puntos.

**AUC 0,739 en test (0,740 en train):** «aceptable» según la escala de la clase 3 (0,7 a 0,8).

**Matriz de confusión de M3**, corte 0,358 (tasa de entrenamiento):

| | Train Ŷ=0 | Train Ŷ=1 | Test Ŷ=0 | Test Ŷ=1 |
|---|---|---|---|---|
| Y = 0 | 47.762 | 27.937 | 20.630 | 12.151 |
| Y = 1 | 11.838 | 30.301 | 5.078 | 13.017 |

| Indicador (test) | Cálculo | Valor |
|---|---|---|
| Exactitud | (20.630 + 13.017) / 50.876 | 66,1 % |
| Sensibilidad | 13.017 / 18.095 | 71,9 % |
| Especificidad | 20.630 / 32.781 | 62,9 % |
| Precisión | 13.017 / 25.168 | 51,7 % |
| F1 | 2 × precisión × sensibilidad / (suma) | 0,602 |

Decir siempre 0 acierta 64,4 %: en exactitud el modelo gana por poco; su aporte es la sensibilidad.

**Corte que maximiza el KS:** 0,31 en train y 0,32 en test. Con 0,32 en test: sensibilidad 78,2 %, especificidad 56,8 %, precisión 50,0 %, exactitud 64,4 %. Se mantiene 0,358 porque se fijó de antemano y no se ajusta mirando test.

**Calibración en test (quintiles de la probabilidad predicha):**

| Quintil | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Predicha (%) | 9,1 | 22,7 | 35,5 | 47,8 | 63,8 |
| Observada (%) | 6,9 | 24,4 | 38,1 | 48,3 | 60,2 |

La observada sube en el mismo orden y la diferencia máxima es 3,6 puntos.

**Descuenta:** usar 0,5 sin pensarlo, no comparar train con test. **Estado:** ✔.

""")

tramo("| Variable | Cambio | Desde | Hasta | EPP |", "**M3 con las variables originales**",
"""| Variable | Cambio | Desde | Hasta | EPP |
|---|---|---|---|---|
| CLEC | menos de 440 → 760 o más | 11,1 % | 49,2 % | +38,2 pp |
| M1 | menos de 460 → 920 o más | 17,4 % | 49,8 % | +32,3 pp |
| Notas | menos de 5,35 → 6,35 o más | 23,7 % | 40,9 % | +17,2 pp |
| TP | no → sí | 36,8 % | 31,5 % | −5,3 pp |
| Edad | menos de 228 → 228 o más meses | 35,9 % | 33,8 % | −2,1 pp |

""")

tramo("M3, 5 variables; test:", "---\n\n# Parte C.",
"""M3, 5 variables; test: KS 35,1 %, Gini 0,477, AUC 0,739, sensibilidad 71,9 %. Límites: KS apenas sobre 35 %; precisión 51,7 %; Y = 0 mezcla a quien postuló sin lograrlo con quien no postuló; son asociaciones. **Estado:** ✔.

""")

tramo("| Punto débil | Qué responder |", "---\n\n# Parte E.",
"""| Punto débil | Qué responder | ¿Se puede arreglar? |
|---|---|---|
| McFadden ≈ 0,140, bajo el 0,20 que la ayudantía 2 da como ajuste sólido | Está en la tabla. El criterio fue discriminación (KS y Gini), como en scoring | No |
| KS 35,1 % en test, apenas sobre 35 % | Cumple sin holgura; está escrito en los límites | No |
| El corte 0,358 no es el que maximiza el KS (0,32) | Se fijó antes de mirar test; el informe muestra qué cambia con 0,32 | No |
| El modelo auxiliar (sin tramos) discrimina un poco más: KS 35,8 % y Gini 0,485 en test | Se usa solo para interpretar; el elegido es M3 en WOE, la metodología de clase, que trata no linealidad, perdidos y atípicos. La diferencia es chica | No |
| Los tramos de la Etapa 3 no son los de la Etapa 2 | En la 3 se tramifica solo con entrenamiento, para que el test no participe | No; es la corrección pedida |
| Y = 0 incluye a 55.361 que no postularon | Es la definición del trabajo; parte de lo que se distingue es postular o no | No |
| IV sobre 0,5 en CLEC y M1 | Se conocen antes de postular; no son información del resultado | No |
| Dependencia: defendida en la Etapa 2 y sacada en la 3 | En la 2 competía con el ingreso del colegio; en la 3, con los puntajes, queda en −0,036 (p 0,105) | No |
| M2 tiene menor AIC que M3 | Solo 1,5 puntos, y conserva dos variables con signo contrario y no significativas al 5 % | No |

La Etapa 2 ya se envió: lo de esa etapa es solo para la defensa.

""")

cambios = [
    ("**¿Qué significa el intercepto −0,578?** Con todos los WOE en 0, la probabilidad es 1 / (1 + e^0,578) ≈ 36 %",
     "**¿Qué significa el intercepto −0,577?** Con todos los WOE en 0, la probabilidad es 1 / (1 + e^0,577) ≈ 36 %"),
    ("El Gini casi no cae de train a test (0,05 puntos en M3).",
     "El Gini casi no cae de train a test (0,25 puntos en M3)."),
    ("separar la decisión de postular de la de quedar.\n",
     "separar la decisión de postular de la de quedar.\n"
     "31. **¿Por qué tramificaron después de separar?** Para que los cortes y los WOE no usen información del test.\n"
     "32. **¿Qué es la calibración?** Comparar la probabilidad que predice el modelo con la tasa observada, por grupos (aquí, quintiles).\n"
     "33. **¿Qué es el R² de McFadden?** Cuánto mejora la log verosimilitud frente al modelo solo con intercepto: 0,140 aquí. No es un porcentaje de varianza explicada.\n"),
    ("5 en M3 · partición 70/30 · KS 35,6 % · AUC 0,740 · Gini 0,479 · corte 0,358 · sensibilidad 71,7 % · exactitud 66,3 % · precisión 51,9 %.",
     "5 en M3 · partición 70/30 · en test: KS 35,1 % · AUC 0,739 · Gini 0,477 · corte 0,358 · sensibilidad 71,9 % · exactitud 66,1 % · precisión 51,7 %."),
    ("Material de estudio del grupo; no es parte de la entrega.",
     "Material de estudio del grupo; no es parte de la entrega. Las cifras de la Etapa 3 son las de la versión corregida (`entrega-v2-jorge/`)."),
]
for viejo, nuevo in cambios:
    assert t.count(viejo) == 1, viejo
    t = t.replace(viejo, nuevo)

P.write_text(t, encoding="utf-8")
print("ok", len(t.splitlines()))
