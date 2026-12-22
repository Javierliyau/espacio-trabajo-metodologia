---
id: macroeconomia-ii/2026-2-control-1-droller
ramo: Macroeconomía II
profesor: Droller
evaluacion: Control 1 2026-2
temas: Modelo de Solow, Dinámica de k, Estado estacionario, Senda de crecimiento balanceado, Destrucción de capital, Transición/convergencia, Cambio en n
fuentes: Macroeconomía II/Originales/2026-2 Control 1 - Droller [ambos].pdf, Macroeconomía II/Originales/2026-2 Control 1 - Droller [enunciado].md
---
# Control 1 · Macroeconomía II · 2026-2 · Droller

> Control de lectura de Macroeconomía II (Droller, 2026-2), rendido el 26-10-2026, texto oficial con pauta. Modelo de Solow sin progreso técnico: P1 derivar k̇/k = s·y/k − (δ+n) y graficar s·y/k contra n+δ (12 pts); P2 definir sendero de crecimiento balanceado (12); P3-P5 verdadero/falso con el mismo gráfico: terremoto que destruye la mitad de K (F: el crecimiento es rápido al inicio), dos países con igual y que crecen distinto (F: s_X > s_Y), caída de n (V: acelera en el corto plazo, igual g de largo plazo). Total 60 pts.

## P1 · 12 puntos · Modelo de Solow, Dinámica de k, Estado estacionario · desarrollo · media

**Enunciado**

Considere el modelo de Solow sin progreso tecnológico ($\dot{A}/A = 0$). La función de producción es $y = k^{\alpha}$.

(a) Escriba una ecuación que defina $\dot{k}/k$ en función de $s, y, \delta, n$.
(b) Muestre en un gráfico, utilizando la función de (a) que el crecimiento es distinto de cero fuera del estado estacionario. Explique brevemente.

**Pauta**

(a) Con $\dot{K} = sY - \delta K$, $k = K/L$ y $\dot{L}/L = n$, la ley de movimiento del capital por trabajador es $\dot{k} = sy - (\delta + n)k$.
Dividiendo por $k$:
$$\frac{\dot{k}}{k} = s\frac{y}{k} - (\delta + n) = s k^{\alpha-1} - (\delta + n).$$

(b) Graficamos las dos funciones del lado derecho de la ecuación: la curva $s y/k = s k^{\alpha-1}$, que es decreciente en $k$ (productividad marginal del capital decreciente, $\alpha < 1$), y la recta horizontal $n + \delta$, que es constante. El crecimiento $\dot{k}/k$ es la distancia vertical entre ambas.

[Gráfico de $\frac{\dot{k}}{k}$ versus $k$ que muestra la curva decreciente $s y/k = s k^{\alpha-1}$ cruzándose con la constante $n + \delta$ en $k^*$. Para $k_0 < k^*$, la distancia da $\dot{k}/k > 0$. Para $k_1 > k^*$, la distancia da $\dot{k}/k < 0$.]

**Explicación.**
- Si $k < k^*$ (por ejemplo $k_0$): la curva está *sobre* la recta, $s y/k > n + \delta$, luego $\dot{k}/k > 0$ y el capital crece.
- Si $k > k^*$ (por ejemplo $k_1$): la curva está *bajo* la recta, $s y/k < n + \delta$, luego $\dot{k}/k < 0$ y el capital decrece.
- Sólo en $k^*$, donde ambas se cruzan, la distancia es cero: $\dot{k}/k = 0$. Es el estado estacionario.
- El crecimiento (o decrecimiento) es mayor mientras más lejos esté $k$ de $k^*$, porque la distancia entre las dos funciones es mayor. A medida que $k$ se acerca a $k^*$ la distancia se achica, y la economía converge a $\dot{k}/k = 0$.

## P2 · 12 puntos · Senda de crecimiento balanceado, Modelo de Solow · desarrollo · baja

**Enunciado**

Defina qué es un sendero de crecimiento balanceado.

**Pauta**

**Respuesta.** Una situación en la que el capital, el producto, el consumo y la población crecen a tasas constantes. En el modelo de Solow, a lo largo de este sendero $y$ y $k$ crecen a la misma tasa, $g_y = g_k = g$, la del progreso tecnológico (que es cero si no hay progreso tecnológico).

## P3 · 12 puntos · Destrucción de capital, Modelo de Solow, Transición/convergencia · verdadero-falso · media

**Enunciado**

Verdadero o Falso. Justifique su respuesta. Suponga que una economía que se encontraba en su estado estacionario sufre un importante terremoto que destruye (únicamente) la mitad de su stock de capital. Entonces esta economía empezará a crecer y alcanzará nuevamente su estado estacionario en el largo plazo. El crecimiento al comienzo será lento y luego a medida que se recupere crecerá con más fuerza hasta alcanzar el equilibrio de largo plazo.

**Pauta**

**Falso.** Es correcto que la economía vuelve a su estado estacionario, pero no que el crecimiento sea lento al comienzo. Tras el terremoto $k < k^*$, y como la productividad marginal del capital es decreciente, la curva $s y/k = s k^{\alpha-1}$ está muy por encima de la recta $n + \delta$: la brecha, y por lo tanto $\dot{k}/k$, es máxima al comienzo. El crecimiento es rápido al inicio y se va desacelerando, con aumentos de $k$ e $y$ cada vez menores, a medida que $k$ se acerca a $k^*$ y la brecha se cierra.

## P4 · 12 puntos · Modelo de Solow, Transición/convergencia · verdadero-falso · media

**Enunciado**

Verdadero o Falso. Justifique su respuesta. Suponga que los países X e Y tienen el mismo nivel de PIB per-cápita. También tienen la misma función de producción, crecimiento poblacional, crecimiento tecnológico y tasa de depreciación. En el país X el PIB per-cápita está creciendo, mientras que en el país Y el PIB per-cápita está cayendo. Entonces la tasa de inversión debe ser menor en el país X que en Y.

**Pauta**

**Falso.** El crecimiento del capital es $\dot{k}/k = s \frac{y}{k} - (\delta + n + g)$. Como ambos países tienen la misma función de producción, el mismo PIB per cápita y los mismos $n$, $\delta$ y $g$, la única diferencia posible es la tasa de inversión $s$. En X el capital crece, así que $s_X y/k > \delta + n + g$; en Y decrece, así que $s_Y y/k < \delta + n + g$. Luego $s_X > s_Y$: la tasa de inversión debe ser *mayor* en X, no menor.

## P5 · 12 puntos · Cambio en n, Modelo de Solow, Senda de crecimiento balanceado · verdadero-falso · media

**Enunciado**

Verdadero o Falso. Justifique su respuesta. En el modelo de Solow visto en clase, si la población disminuye su crecimiento poblacional (piense en familias que solo tienen dos hijos, en vez de 7 hijos cómo se observaba antes), entonces vamos a observar un aceleramiento del crecimiento en el corto plazo, pero a la vez el mismo crecimiento de largo plazo en el sendero de crecimiento balanceado.

**Pauta**

**Verdadero.** Una caída de $n$ desplaza la recta $n + \delta$ hacia abajo, mientras la curva $s y/k$ no cambia. En el $k$ inicial, la curva queda sobre la nueva recta, luego $\dot{k}/k > 0$: el crecimiento se acelera en el corto plazo, mientras $k$ sube hacia un nuevo estado estacionario $k^*$ mayor. En el largo plazo, en el sendero de crecimiento balanceado $y$ y $k$ crecen a $g$, la tasa de progreso tecnológico, que no depende de $n$. Por lo tanto, $n$ tiene un efecto sobre el nivel, pero no sobre el crecimiento de largo plazo.
