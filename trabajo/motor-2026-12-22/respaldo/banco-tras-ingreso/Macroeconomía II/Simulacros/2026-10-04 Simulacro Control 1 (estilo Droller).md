# Simulacro · Control 1 · Macroeconomía II (estilo Droller)

> Hecho a mano el 2026-10-04 sobre el molde del Control III de Principios 2025/1 y la Ayudantía 1 de Macro II.
> Números nuevos; pauta calculada con script (4 decimales). **50 minutos, 60 puntos, sin apuntes.**

Sea claro con los gráficos. Nombre los ejes, los puntos de equilibrio y todas las curvas. Diferencie movimientos y desplazamientos de las curvas.

## Pregunta 1 (30 puntos)

Considere el modelo de Solow visto en clase, con función de producción por trabajador y = f(k) = A k^0,5, A = 1. La tasa de ahorro/inversión es s = 0,3, la población crece a n = 0,02 y la tasa de depreciación es δ = 0,08. En el año 0 la economía tiene k₀ = 4.

a) Calcule el producto y la inversión por trabajador en el año 0.
b) Calcule la inversión de mantenimiento (δ+n)k en el año 0.
c) Calcule k̇ en el año 0 y el capital por trabajador del año 1.
d) Calcule y e i en el año 1.
e) Calcule k̇ en el año 1 y el capital del año 2.
f) Repita para el año 2 y obtenga k del año 3.
g) Encuentre k* e y* en función de los parámetros s, δ, n y α.
h) Reemplace los valores y calcule k*, y* y el consumo por trabajador c* de estado estacionario.
i) Un planificador benevolente puede elegir s. Encuentre el capital de la regla de oro k_oro, la tasa de ahorro que lo sostiene y el consumo c_oro.
j) Suponga que el gobierno sube el ahorro a s = 0,6. Calcule el nuevo c* y comente si es una buena política.

## Pregunta 2 (10 puntos)

Grafique (no tiene que ser a escala) la dinámica de la pregunta 1, marcando k de los años 0, 1, 2 y 3 y el estado estacionario. Luego muestre en el mismo gráfico qué pasa si la tasa de crecimiento de la población sube a n = 0,07, y calcule el nuevo k*.

## Pregunta 3 (10 puntos)

Verdadero o Falso. Según el modelo de Solow visto en clase, un aumento de la tasa de crecimiento de la población reduce de forma permanente la tasa de crecimiento del producto por trabajador.

## Pregunta 4 (10 puntos)

Verdadero o Falso. Según el modelo de Solow visto en clase, un país pobre siempre crecerá más rápido que un país rico.

---

# Pauta

**P1**

| Año | k | y = k^0,5 | i = 0,3·y | (δ+n)k | k̇ | c = y − i |
|---|---|---|---|---|---|---|
| 0 | 4,0000 | 2,0000 | 0,6000 | 0,4000 | 0,2000 | 1,4000 |
| 1 | 4,2000 | 2,0494 | 0,6148 | 0,4200 | 0,1948 | 1,4346 |
| 2 | 4,3948 | 2,0964 | 0,6289 | 0,4395 | 0,1894 | 1,4675 |
| 3 | 4,5842 | 2,1411 | 0,6423 | — | — | — |

- g) k̇ = 0 ⇒ s k*^α = (δ+n)k* ⇒ **k* = (s/(δ+n))^{1/(1−α)}**, **y* = (s/(δ+n))^{α/(1−α)}**.
- h) s/(δ+n) = 0,3/0,1 = 3 ⇒ **k* = 9, y* = 3, c* = 0,7·3 = 2,1**. Como k₀ = 4 < 9, k crece (k̇ > 0) y cada vez más lento: k̇/k = 5,0 %, 4,6 %, 4,3 %, 4,0 %.
- i) c* = f(k) − (δ+n)k ⇒ f′(k_oro) = δ+n ⇒ 0,5·k^{−0,5} = 0,1 ⇒ **k_oro = 25**; y_oro = 5; s_oro = (δ+n)k/y = 2,5/5 = **0,5 (= α)**; **c_oro = 5 − 2,5 = 2,5** > 2,1. La economía ahorra de menos.
- j) s = 0,6 ⇒ k* = 36, y* = 6, **c* = 0,4·6 = 2,4 < c_oro = 2,5**. Pasa la regla de oro (s > α): sube y*, pero la mantención (δ+n)k* = 3,6 crece más que el producto y se come el consumo (ineficiencia dinámica). Mejor elegir s = 0,5. (Ojo: s = 0,4 también da c* = 2,4, desde abajo.)

**P2.** Ejes: k (horizontal); y, i, (δ+n)k (vertical). Curvas: f(k), s f(k) cóncava y la recta (δ+n)k con pendiente 0,1. Entre k₀ = 4 y k* = 9, s f(k) queda sobre la recta y las flechas apuntan a la derecha (4 → 4,2 → 4,39 → 4,58 → 9). Con n = 0,07 la recta **rota hacia arriba** (pendiente 0,15): es un **desplazamiento** de la recta; s f(k) no cambia. Nuevo k* = (0,3/0,15)² = **4**, y* = 2. La economía se **mueve** a lo largo de s f(k) hacia el nuevo k*, con k̇ < 0 desde 9.

**P3. FALSO.** Un n mayor baja el **nivel** de k* e y* (más dilución del capital), pero en el nuevo EE la tasa de crecimiento per cápita vuelve a 0 (a g con progreso técnico). Lo que cae solo durante la transición es el crecimiento. Lo agregado (Y, K) crece más rápido en EE, a la nueva n.

**P4. FALSO (o «depende»).** Solow predice que se crece más rápido cuanto más lejos se está del **propio** EE: k̇/k = s k^{α−1} − (δ+n). Si los países comparten s, n, δ y A, el pobre crece más rápido (convergencia). Si el pobre tiene un EE más bajo (menos s, más n), puede estar cerca de él y crecer poco: convergencia condicional, no absoluta. Droller comentó en la clase 3 que los datos son ambiguos.

---

# Plan de estudio hasta el miércoles 7-10

| Día | Bloque | Qué |
|---|---|---|
| Dom 4-10 | 50 min + 20 corrección | Este simulacro cronometrado, sin apuntes. Corregir con la pauta y anotar dónde te equivocaste: fórmula, álgebra o interpretación. |
| Lun 5-10 | Clase + 40 min | **Grabar la clase** (posibles pistas del control). Después: rehacer de memoria la Ayud. 1 ej. 2-3 (k* = 0,819; c* = 0,753; k_oro = 1,462; s_oro = 0,30; tabla s = 0,2 / 0,3 / 0,4). |
| Mar 6-10 | 60 min | Control III 2025 q1 (α = 0,5, s = 0,25, n = 0,02, δ = 0,08, k₀ = 4 → k* = 6,25). Demostración del ej. 4 sin mirar. Gráficos de Δs, Δn y Δg, distinguiendo movimiento de desplazamiento. Lista de V/F de la lectura cualitativa. |
| Mié 7-10 | 15 min | Solo fórmulas: k*, y*, c*, f′(k_oro) = δ+n, s_oro = α, ẏ/y = α·k̇/k, agregadas a n (+g). |

Errores que hay que evitar: usar δ+n como tasa de las agregadas; olvidar que c = (1−s)y; confundir el desplazamiento de (δ+n)k con un movimiento a lo largo de s f(k).
