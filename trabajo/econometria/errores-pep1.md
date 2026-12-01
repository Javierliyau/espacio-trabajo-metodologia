# Lista de errores · PEP 1 Econometría II

Formato: ítem · qué escribí · **frase correcta** · marcas. Se pregunta tapado al inicio de cada sesión (`plan-paro.md` §4); con 2 aciertos seguidos sale de la lista. Llenada el 10-11 con lo que consta en la bitácora.
**R** = error recurrente (salió en 2 o más sesiones, o con seguridad alta): va primero en los 10 min de errores.

| # | Ítem | Qué escribí | Frase correcta | Marcas |
|---|---|---|---|---|
| 1 | R · WOE (3A y SM8) | Sin ×100: 0,693 | WOE = ln(% buenos / % malos) × 100 = 69,3 | ✗ 29-11 (−0,5108 sin ×100) · ✓ 29-11 (E3, con ×100) |
| 2 | R · IV, escala de Siddiqi | IV 0,163 = «alto» | < 0,02 no predictivo · 0,02-0,1 débil · **0,1-0,3 medio** · > 0,3 fuerte. 0,163 es medio | ✗ 29-11 (E3: IV 0,313 «medio»; es **fuerte**) |
| 3 | Tramos del WOE | < 10 por ≥ 10, < 5 por ≥ 5 | Copiar el signo del tramo tal como viene en la tabla antes de calcular | |
| 4 | IV después de fusionar | Faltó el IV total (0,154) y el porqué | Al fusionar tramos se pierde información, así que el IV baja o queda igual (0,163 → 0,154); nunca sube | |
| 5 | R · Logit, interpretación (P1 a) | «%» | Un cambio de probabilidad se dice en **puntos porcentuales** | ✓ 29-11 |
| 6 | Efecto parcial (P1 b) | 0,041 en vez de 0,0441; el porqué, al revés | EP = β · p(1 − p): depende del perfil, y es mayor mientras más cerca esté p de 0,5. Rehacer la cuenta con 4 decimales | |
| 7 | Sensibilidad | «De los predichos» | Sensibilidad = VP / (VP + FN): de los positivos **reales**. «De los predichos positivos» es la precisión | ✓ 29-11 (E2′, 0,76 con frase) |
| 8 | Mover el corte (d4) | Faltó el costo | Si un FN cuesta más que un FP, se **baja** el corte: sube la sensibilidad a costa de más FP | |
| 9 | R · Amenazas (4 casos) | Amenaza bien, sin dirección del sesgo | Cada amenaza cierra con «sobrestima» o «subestima» el efecto y por qué | ½ 29-11 (1.ª con dirección ✓, faltó la 2.ª) |
| 10 | Atrición | Justificada por el tamaño de la muestra | Es problema cuando **no es aleatoria** (salen distintos de tratados y de controles), no por dejar menos datos | |
| 11 | Muestra pequeña | La llamé sesgo | Es **imprecisión** (más varianza, intervalos anchos), no sesgo | |
| 12 | V/F MPL vs logit (5B-2) | Faltó cerrar | Los coeficientes no se comparan (pp contra log-odds); se comparan los **efectos marginales** (regla rápida: β_logit/4 ≈ β_MPL) | |
| 13 | R · Frase de interpretación (19-10, 3 veces) | Faltó «en promedio, con lo demás constante» | «Por cada unidad más de X, Y cambia en β [unidades o pp], en promedio, manteniendo lo demás constante» | ✗ 18-11 (P1b sin «ceteris paribus» ni pp) · ✗ 29-11 (sin «ceteris paribus» ni el perfil) |
| 14 | z de cada coeficiente (PEP final P1a, 18-11) | DESERTO: −1,3/0,40 = 3,25 (ee de la constante y sin signo) | z = β̂ / ee **de su propia fila**: −1,3/0,30 = **−4,33**; se compara \|z\| con 1,96 | ✗ 18-11 · ✓ 29-11 (pero H₀ al revés y crítico 1,6) |
| 15 | R · Efecto parcial de una dummy (P1b, 18-11; tablero Ec4) | P₀ − P₁ = +0,293, «aumenta si terminó» | EP de DESERTO = P(D=1) − P(D=0) = 0,4750 − 0,7685 = **−0,2935**: «desertar **reduce** la prob. de estar al día en 29,35 pp, ceteris paribus» | ✗ 18-11 · ✓ 29-11 |
| 16 | Por qué el EM cambia con el mismo β (P1c, 18-11) | «el modelo predice menos ingreso para el desertor» | EM = β·P(1−P), y P(1−P) es máxima (0,25) en P = 0,5. El desertor (P = 0,475) está más cerca de 0,5, donde la logística es más empinada ⇒ EM mayor | ✗ 18-11 · ½ 29-11 (dijo «más empinada», faltó P cerca de 0,5) |
| 17 | EM de una continua en unidades (P1c, 18-11) | 0,0445 y 0,0623 sin frase | «Cada \$100.000 más sube la prob. de estar al día en **4,45 pp** (terminó) y **6,23 pp** (desertó), ceteris paribus» | ✗ 18-11 |
| 18 | Prueba z: hipótesis y crítico (recup. 29-11) | «rechazamos H₀: β ≠ 0», «3,6 > 1,6» | **H₀: β = 0** (la nula es que no hay efecto); se rechaza si \|z\| > **1,96** al 5 % | ✗ 29-11 |
| 19 | 🟠 Titular odds vs probabilidad (E2′ P1d, 29-11, apuesta 2) | Odds = «malos por cada bueno»; titular corregido «reduce en 72,8 %» (lo arreglé con pistas) | Con y = 1 = paga, odds = P(paga)/P(no paga). e^(−1,3) = 0,2725: desertar multiplica las **odds** de pagar por 0,27 (−72,7 %), ceteris paribus. El titular habla de **probabilidad**: «reduce en 29,35 **pp** (de 76,85 % a 47,50 %)»; una probabilidad no cae más de 100 % | ✗ 29-11 |
| 20 | 🟠 Invertir y en logit (E2′ P1e, 29-11, apuesta 1) | Cambié el signo de ING, UNIV y DESERTO pero **no de la constante** ⇒ z = −3,6, P(mora) = 2,65 % | Cambian de signo **todos**, constante incluida: +1,2; −0,25; −0,4; +1,3 (ee iguales). P(mora) = 1 − 0,7685 = **0,2315**, porque Λ(−z) = 1 − Λ(z) | ✗ 29-11 |
| 21 | 🔴 R · Exactitud (E2′ P2a y P2b, 29-11, apuesta 3 en b) | Exactitud = 380/2.000 = 0,19; ingenuo = 0/2.000 = 0 | Exactitud = **todos los aciertos / total** = (VP + VN)/n = (380 + 1.170)/2.000 = **0,775**. Ingenuo «nadie en mora» acierta a los 1.500 al día: **0,75**. Con clases desbalanceadas la exactitud engaña (el modelo le gana solo por 2,5 pp): mirar sensibilidad, especificidad, AUC | ✗ 29-11 |
| 22 | 🟠 F1 omitido (E2′ P2a, 29-11, apuesta 2) | No lo calculé | F1 = 2·Prec·Sens/(Prec + Sens) = 2·0,5352·0,76/1,2952 = **0,628** | ✗ 29-11 |
| 23 | P3a, lo que no es cálculo (E3, 29-11) | Omití el signo esperado con su porqué y la tasa de malos de la cartera | Antes de la tabla: «más consultas ⇒ **más riesgo** (busca crédito en varias partes: necesita liquidez); el WOE debería **bajar**» + tasa de malos de la cartera = 2.000/10.000 = **20 %** (1,5 pts regalados) | ✗ 29-11 |
| 24 | 🟡 Elegir la fusión (E4 P3c, 1-12, con ayuda) | Dudé entre fusionar 2-3 o 6+ con 4-5 | El tramo que rompe es **4-5**; se fusiona con un vecino. Si ambas quedan monótonas, gana la que **pierde menos IV**: «2-5» (WOE −8,7; IV 0,2945, pasa de fuerte a **medio**) y no «4 o más» (IV 0,197). IV rápido: IV viejo − aportes fusionados + aporte nuevo | ✗ 1-12 |
| 25 | 🟡 Woeizar y dummies (E4 P3d, 1-12, con ayuda) | No sabía qué hacer | 5 consultas → tramo «2-5» → entra con **−8,7**. Factor: 4 tramos → **3 β** (k−1: con la constante, k dummies suman 1 ⇒ multicolinealidad perfecta). Woeizada: 1 β. y = 1 malo ⇒ β̂ **negativo** | ✗ 1-12 |
| 26 | 🟡 Escalamiento (E4 P3e, 1-12, con ayuda) | Paso a paso con ayuda | Factor = PDO/**ln 2** (duplicar odds) = 43,28; Offset = 620 − Factor·**ln 40** (ancla) = 460,34. 80:1 → 650; 20:1 → 590. Corte 560 = 2 PDO abajo ⇒ odds 10 ⇒ P(malo) = **1/11 = 9,09 %** | ✗ 1-12 |
