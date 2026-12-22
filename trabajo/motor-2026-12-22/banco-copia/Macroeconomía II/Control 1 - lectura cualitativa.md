# Control 1 · Macroeconomía II · lectura cualitativa (NO sale del motor)

> Complemento de `PREDICCION - Control 1.md`. Ese archivo lo reescribe `predecir` en cada corrida; este no.
> Todo lo de aquí es juicio sobre evidencia citada, no probabilidad calibrada. Fecha: 2026-10-04.

## 1. Qué dice el motor (pre-registro 20261004-125206, v1.0)

Alcance U1-U3, `--entra U2,U3` (correo de Droller del 1-10: «sobre lo visto del modelo de Solow; revisen apuntes y el capítulo del libro»). Fuerza **débil: sin historia** (0 pruebas de Macro II en el banco; señales solo de la clase 2).

| Unidad | P(entra) | E[pts] |
|---|---|---|
| U3 Solow: población y crecimiento | 75 % | 41 % |
| U2 Modelo de Swan-Solow | 60 % | 30 % |
| U1 Hechos estilizados y herramientas mat. | 60 % | 29 % |

La corrida anterior (125152, sin `--entra`) ponía U1 primero solo porque la clase 2 dedicó 67 % del tiempo a U1. Ignorar eso: es un artefacto de que falta la clase 3 en `senales.json`.

## 2. Molde probable (juicio, con fuentes)

**Formato** (fuente: `datos/material/principios-macro-2025-droller/ANALISIS-EVALUACIONES.md` §b, Control III 2025/1): 50 min, 60 pts = numérico encadenado (a)…(j) 30 + gráfico 10 + 2 V/F 20. Encabezado fijo: «Nombre los ejes, los puntos de equilibrio y todas las curvas. Diferencie movimientos y desplazamientos».

**Reutilización** (misma fuente §c): ~83 % de los puntos del Control III salió de la guía de ayudantía con otros parámetros (α .3→.5, s .20→.25, n .15→.02; k0 = 4 en ambos). Lo esperable ahora: **Ayudantía 1 de Macro II (Puntarelli) ej. 2-4 con otros números**.

### Lo que hay que saber hacer (fuente → qué)

| Bloque | Fuente | Contenido |
|---|---|---|
| Numérico iterado | Control III 2025 q1 | Años 0-3: y_t = A k_t^α, i_t = s·y_t, k̇ = s f(k) − (δ+n)k, k_{t+1} = k_t + k̇ |
| EE simbólico → numérico | Control III i-j; Ayud. 1 ej. 2 | k* = (s/(δ+n))^{1/(1−α)}, y* = (s/(δ+n))^{α/(1−α)}, c* = (1−s)y* |
| **Regla de oro** | Ayud. 1 ej. 3 (Puntarelli pidió repasarlo, incl. s = 0,4) | f′(k_oro) = δ+n; s_oro = α en Cobb-Douglas; con s > s_oro el consumo **cae** (ineficiencia dinámica) |
| Demostración | Ayud. 1 ej. 4 | k̇/k = K̇/K − n → k̇/k = s A k^{α−1} − (δ+n); en EE ẏ/y = α·k̇/k = 0 |
| Derivadas de Cobb-Douglas | Ayud. 1 ej. 1 (U1) | PMgK, PMgL > 0 y decrecientes; RCE ⇔ α+β = 1 |
| Gráfico | Control III q2 | s f(k) y (δ+n)k; marcar k0…k3 y k*; desplazamientos por Δs o Δn |
| V/F «según el modelo visto en clase» | Control III q3-q4; clase 3 (28-09) | niveles vs tasas; corto vs largo plazo |

**Rasgos de Macro II que no tenía Principios** (fuente: slides clase 2, `datos/material/macroeconomia-ii/INDICE.md`; apuntes clase 3): progreso técnico A(t) = A(0)e^{gt} con senda de crecimiento balanceado (y crece a g); n·k como «dilución» (no depreciación); convergencia (Hiroshima/Nagasaki; países pobres crecen más rápido si comparten EE); derivación de k̇ por logaritmos.

### V/F candidatos (respuesta en el marco estándar; derivado, no oficial)

1. En EE las agregadas Y, K crecen a δ+n → **FALSO**: crecen a n (a n+g con tecnología). *Salió en 2025.*
2. Subir s da crecimiento per cápita solo en el corto plazo → **VERDADERO** (transición a un k* mayor; luego tasa 0). *Salió en 2025; Droller lo dijo en clase 3.*
3. Subir s siempre aumenta el consumo de largo plazo → **FALSO** (regla de oro: solo si s < s_oro).
4. Un alza de n reduce permanentemente la tasa de crecimiento de y → **FALSO**: baja el **nivel** y*; la tasa de largo plazo sigue siendo 0 (g con tecnología).
5. k* depende de k0 → **FALSO** (slides clase 2).
6. Con progreso técnico, en la senda balanceada y crece a g → **VERDADERO**.
7. El término n·k es depreciación física → **FALSO** (dilución del capital; clase 3).

## 3. Riesgos / no verificado

- Si entra U1 como pregunta propia (ej. 1 de la ayudantía: PMg y retornos a escala). Probable como inciso, no como bloque (juicio).
- Tecnología (g) se vio en slides; no sé si Droller la pondrá con número. En la guía de 2025 la pauta escribió δ+n+g con g = 0 implícito.
- La clase del lunes 5-10 puede traer señales directas: grabarla y correr `motor senales`.
