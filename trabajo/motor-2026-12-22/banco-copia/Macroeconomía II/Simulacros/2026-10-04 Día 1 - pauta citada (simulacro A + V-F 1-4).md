# Día 1 (dom 4-10) · Pauta citada · Simulacro A + V/F 1-4

> Complementa a «2026-10-04 Simulacro Control 1 (estilo Droller).md». Sirve para **corregir después** de hacer el simulacro con reloj (50 min, sin apuntes).
> Cada inciso dice qué hacer, cuánto da y **dónde está en el material del curso**.

**Fuentes y cómo se citan**
- **[S2 p.N]**: slides clase 2 «Swan-Solow», Droller, 23-09-2026 (`datos/material/macroeconomia-ii/2026-09-23-clase-2-solow.pdf`). N = página del PDF.
- **[C3 hh:mm:ss]**: transcripción de la clase 3, 28-09-2026 (`NotasDeVoz/Macroeconomía II/Transcripciones/Clase 3 …28-09.txt`).
- **[BSM p.N]**: Barro y Sala-i-Martin, *Economic Growth*, 2.ª ed., cap. 1. N = página del libro (= página del PDF − 18), en `textos/Macroeconomia_II/T02-03_Solow/32_BarroSalaIMartin_Cap1-2.pdf`.
- **[Solow56 p.N]**: Solow, «A Contribution to the Theory of Economic Growth», *QJE* 70(1), 1956, pp. 65-94 (`21_Solow1956_QJE.pdf`).
- **[Phelps61 p.N]**: Phelps, «The Golden Rule of Accumulation: A Fable for Growthmen», *AER* 51(4), 1961, pp. 638-643 (`22_Phelps1961_GoldenRule.pdf`).

---

## Pregunta 1 (30 pts) · y = k^0,5, s = 0,3, n = 0,02, δ = 0,08, k₀ = 4

**La ecuación que se usa en todo el ejercicio:** k̇ = s·f(k) − (δ+n)·k.
- Derivación con logaritmos: ln k = ln K − ln L ⇒ k̇/k = K̇/K − L̇/L = sY/K − δ − n ⇒ k̇ = s·y − (δ+n)·k **[S2 pp. 4-7, ecs. 7-19]**.
- Es la «ecuación diferencial fundamental» del modelo **[BSM p. 30, ec. 1.13]**. En el original de Solow (sin depreciación) es ṙ = sF(r,1) − nr **[Solow56 p. 69, ec. 6]**.
- Droller pidió partir «siempre de la pura definición» (k = K/L) al pasar de variables agregadas a variables por trabajador **[C3 00:01:25]**.

### a-f) Dinámica año a año (tiempo discreto: k_{t+1} = k_t + k̇_t)

| Año | k | y = √k | i = s·y | (δ+n)k | k̇ = i − (δ+n)k | k̇/k | c = y − i |
|---|---|---|---|---|---|---|---|
| 0 | 4,0000 | 2,0000 | 0,6000 | 0,4000 | 0,2000 | 5,0 % | 1,4000 |
| 1 | 4,2000 | 2,0494 | 0,6148 | 0,4200 | 0,1948 | 4,6 % | 1,4346 |
| 2 | 4,3948 | 2,0964 | 0,6289 | 0,4395 | 0,1894 | 4,3 % | 1,4675 |
| 3 | 4,5842 | 2,1411 | 0,6423 | 0,4584 | 0,1839 | 4,0 % | 1,4988 |

- Así lo hizo Droller en la pizarra: produce → ahorra → descuenta depreciación → nuevo k, «un gráfico para cada día» **[C3 00:29-00:31]**. Es el mismo formato del Control III 2025, P1 (Principios, Droller).
- **Para comentar (suma puntos):** k sube, pero k̇/k baja cada año (5,0 → 4,6 → 4,3 → 4,0 %). La razón son los **rendimientos decrecientes**: con k bajo, el producto medio f(k)/k es alto, y entonces la inversión por unidad de capital s·f(k)/k también lo es **[BSM p. 39]**; **[S2 p. 17, ec. 26]**: k̇/k = s/k^{1−α} − (δ+n).

### g) k* e y* en función de los parámetros
k̇ = 0 ⇒ s·k^α = (δ+n)·k ⇒ k^{1−α} = s/(δ+n)

- **k\* = (s/(δ+n))^{1/(1−α)}** **[S2 p. 11, ecs. 20-24]**; condición de EE s·f(k\*) = (n+δ)·k\* **[BSM p. 34, ec. 1.20]**.
- **y\* = (k\*)^α = (s/(δ+n))^{α/(1−α)}**.
- Ojo con **[S2 p. 23, ec. 45]**: ahí el exponente de y(t) aparece como 1/(1−α). Es una errata, porque en la p. 22 (ec. 43) el mismo resultado tiene α/(1−α). En la prueba usa **α/(1−α)** para y\*.

### h) Valores
s/(δ+n) = 0,3/0,1 = 3 ⇒ **k\* = 3² = 9 · y\* = 3 · c\* = (1−s)·y\* = 0,7·3 = 2,1**.
- c\* = (1−s)·f(k\*) **[BSM p. 34]**. Como k₀ = 4 < 9, k̇ > 0 y la economía sube hacia k\* **[S2 p. 10]**.

### i) Regla de oro
c\*(s) = f(k\*) − (δ+n)·k\* ⇒ dc\*/dk\* = 0 ⇒ **f′(k_oro) = δ+n** **[BSM p. 35, ecs. 1.21-1.22]**.
- 0,5·k^{−0,5} = 0,1 ⇒ √k = 5 ⇒ **k_oro = 25 · y_oro = 5**.
- s_oro = (δ+n)·k/y = 2,5/5 = **0,5 = α**. En Cobb-Douglas la tasa de ahorro de oro es la participación del capital: **s = a** es «la regla de oro de la acumulación» **[Phelps61 p. 642, ec. 12]**.
- **c_oro = 5 − 2,5 = 2,5 > 2,1** ⇒ con s = 0,3 la economía **ahorra de menos** respecto de la regla de oro.
- Droller lo planteó como la pregunta de cuál «debería ser el consumo máximo» **[C3 00:51:54]**. La transcripción automática dice «Lexinix» y «la peca de Gordes»: lo más probable es que sea Phelps y «la regla de oro».

### j) s = 0,6
s/(δ+n) = 6 ⇒ **k\* = 36, y\* = 6, c\* = 0,4·6 = 2,4 < 2,5**.
- **No es buena política:** s = 0,6 > s_oro = 0,5. Sube y\*, pero la inversión de mantención (δ+n)k\* = 3,6 se come más que lo que sube el producto. Esa zona es **dinámicamente ineficiente**: si se baja s hasta s_oro, el consumo sube **en todo momento** **[BSM p. 36, fig. 1.3]**.
- Droller: más ahorro da más PIB, pero «si ustedes ahorran, dejan de consumir», y la utilidad viene del consumo **[C3 00:50:49]**.
- Detalle fino: s = 0,4 también da c\* = 2,4 (por debajo de la regla de oro). Mismo c\*, pero con s = 0,4 subir el ahorro sí mejora el consumo de largo plazo, y con s = 0,6 bajarlo mejora el consumo de inmediato y en el largo plazo.

---

## Pregunta 2 (10 pts) · Gráfico

**Ejes:** k en el eje horizontal; y, s·f(k), (δ+n)k en el vertical. **Curvas con nombre:** f(k), s·f(k) (cóncava) y (δ+n)·k (recta desde el origen con pendiente 0,1) **[BSM p. 28, fig. 1.1]**; **[S2 pp. 9-10]**.

1. Marca k₀ = 4 < k₁ = 4,2 < k₂ = 4,39 < k₃ = 4,58 < k\* = 9, con flechas hacia la derecha. El tramo vertical entre s·f(k) y la recta es k̇, y se achica al acercarse a k\* **[C3 00:31:18]**.
2. **n sube a 0,07:** la recta (δ+n)k **rota hacia arriba** (pendiente 0,15). Eso es un **desplazamiento** de la recta; s·f(k) no se mueve **[BSM p. 34]**: «an increase in n or δ moves the (n+δ)·k line upward».
3. Nuevo **k\* = (0,3/0,15)² = 4**, y\* = 2. Desde k = 9 la economía **se mueve a lo largo** de s·f(k) hacia la izquierda (k̇ < 0) hasta el nuevo cruce.

Instrucción de Droller: nombrar ejes, equilibrios y curvas, y **distinguir movimiento de desplazamiento**.

---

## Pregunta 3 (10 pts) · «Un aumento de n reduce de forma permanente la tasa de crecimiento del producto por trabajador»

**FALSO.**
- Un n mayor baja el **nivel** de k\* e y\* por la mayor dilución del capital **[S2 p. 12]**: k\* «is declining with the population growth rate, n».
- En el nuevo EE, la tasa de crecimiento per cápita vuelve a 0, o a g si hay progreso técnico. Los cambios de s, n, δ «do not affect the steady-state growth rates» **[BSM p. 34]**. Son efectos de nivel, no de crecimiento **[S2 p. 23]**.
- Lo que cae es el crecimiento **durante la transición**. Las variables agregadas (Y, K) crecen *más* rápido en el nuevo EE, a la nueva n **[BSM p. 34]**.
- Evidencia que mostró Droller: los países con mayor n tienen menor PIB por trabajador **[S2 p. 14]**; apuntes clase 3 [00:41:37].

## Pregunta 4 (10 pts) · «Un país pobre siempre crecerá más rápido que un país rico»

**FALSO** (la palabra «siempre» lo hace falso).
- Solow predice que se crece más rápido cuanto más lejos se está **del propio EE**: k̇/k = s·k^{α−1} − (δ+n) **[S2 p. 17]**; **[C3 00:57:34]**: «mientras más lejos estén del equilibrio… más fuerte crece la economía».
- Si los dos países comparten s, n, δ y A, el pobre crece más rápido (convergencia absoluta). Si el rico ahorra más, puede estar proporcionalmente más lejos de *su* EE y crecer más rápido que el pobre **[BSM p. 48, fig. 1.10]**. El modelo predice **convergencia condicional** **[BSM p. 48]**.
- Datos: en una muestra amplia de países no se cumple la convergencia absoluta; sí se cumple en la OCDE y entre los estados de EE.UU. **[BSM pp. 44-47]**. Droller: entre los países pobres «se encuentra de todo», unos crecen al 9 % y otros al 1 % **[C3 01:00:19]**.

---

## V/F 1-4 en voz alta (20 min)

**1. «En EE las per cápita (y, k) crecen a tasa 0, mientras que las agregadas (Y, K) crecen a tasa (δ+n).»** (Control III 2025, P3, literal)
**FALSO.** La primera mitad es correcta, la segunda no. Y = y·L ⇒ Ẏ/Y = ẏ/y + L̇/L = 0 + n. Las agregadas crecen a **n**, no a δ+n: «K, Y, and C grow in the steady state at the rate of population growth, n» **[BSM p. 34]**. La depreciación δ no es una tasa de crecimiento: es parte de lo que la inversión tiene que cubrir. Es la trampa típica de Droller.

**2. «Un aumento de s genera crecimiento en y, k en el corto plazo, pero no en el largo plazo.»** (Control III 2025, P4, literal)
**VERDADERO.** Al subir s, s·f(k) se desplaza hacia arriba, k\* sube y en k_viejo se tiene k̇ > 0, así que hay crecimiento transitorio **[S2 p. 16]**. En el nuevo EE ẏ/y = α·k̇/k = 0 **[S2 p. 18, ecs. 27-28]**. Es un efecto nivel **[S2 p. 23]**; **[BSM p. 34]**. Droller: «hay crecimiento por un plazo» **[C3 00:49:08]**. Matiz para el puntaje completo: el *nivel* de y sí queda permanentemente más alto.

**3. «Ahorrar más siempre aumenta el consumo por trabajador de largo plazo.»** (Ayud. 1, ej. 3)
**FALSO.** c\*(s) = f(k\*) − (δ+n)k\* sube con s solo hasta s_oro (f′(k) = δ+n) y después baja **[BSM pp. 35-36, figs. 1.2-1.3]**. Ejemplo del simulacro: s = 0,3 → c\* = 2,1; s = 0,5 → 2,5; s = 0,6 → 2,4. En Cobb-Douglas, s_oro = α **[Phelps61 p. 642]**.

**4. «En EE, k e y dejan de crecer. Demuéstrelo con ecuaciones.»** (Ayud. 1, ej. 4)
1. EE: k̇/k es constante. Como k̇/k = s·f(k)/k − (δ+n) y s, n, δ son constantes, f(k)/k tiene que ser constante.
2. d/dt [f(k)/k] = −[(f(k) − k·f′(k))/k]·(k̇/k). Como f − k·f′ = salario > 0, la única opción es **k̇/k = 0** **[BSM p. 34, nota 12]**.
3. Con Cobb-Douglas: ln y = α·ln k ⇒ **ẏ/y = α·k̇/k = 0** **[S2 p. 18, ecs. 27-28]**. También c = (1−s)y ⇒ ċ/c = 0.

---

### Errores que costarían puntos (sacados de la corrección)
1. Decir que las agregadas crecen a δ+n (crecen a **n**).
2. Llamar «depreciación» a n·k. Es **dilución del capital**: el capital se reparte entre más trabajadores **[C3 00:18:26]**; **[BSM p. 30]**: «effective depreciation». En Solow (1956) ni siquiera hay δ y el término nr igual aparece **[Solow56 p. 69]**.
3. Olvidar c = (1−s)·y y restar (δ+n)k a y fuera del EE (fuera del EE, c = y − i, no y − (δ+n)k).
4. Usar la errata 1/(1−α) de la slide 23 para y\*.
5. En el gráfico de Δn, mover s·f(k) en vez de rotar la recta.

**Puntaje de hoy:** ____ / 60 · Errores: fórmula ____ · cuenta ____ · interpretación ____
