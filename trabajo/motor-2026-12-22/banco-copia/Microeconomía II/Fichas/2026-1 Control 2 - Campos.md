---
id: microeconomia-ii/2026-1-control-2-campos
ramo: Microeconomía II
profesor: Campos
evaluacion: Control 2 2026-1
temas: competencia de Cournot, bienestar social, dilema del prisionero
fuentes: Microeconomía II/Originales/2026-1 Control 2 - Campos [ambos].pdf
---
# Control 2 · Microeconomía II · 2026-1 · Campos

> Control de Microeconomía II que evalúa competencia oligopólica de Cournot con fusiones horizontales e impacto en bienestar, y teoría de juegos en forma normal aplicada a provisión de bienes públicos / externalidades con equilibrio de Nash e ineficiencia social.

## P1 · competencia de Cournot, bienestar social · calculo · media

**Enunciado**

1. Considere una industria en la que operan tres empresas con funciones de costos dadas por: $C_i(q_i) = c_i q_i$, donde $c_1 = c_2 = 6$ y $c_3 = 8$. La demanda de mercado es representada por la función: $Q(p) = 120 - p$.

a. Calcule precio, cantidades y beneficios en el equilibrio del juego a la Cournot.
Pista: en equilibrio la producción de las empresas 1 y 2 deben ser iguales.

b. Repita sus cálculos suponiendo que las empresas 1 y 2 se fusionan. ¿Quién gana y quién pierde respecto de la situación a)?

c. Suponga ahora que se fusionan las empresas 1 y 3, y que la empresa resultante produce con los mismos costos de la empresa 1. Repita sus cálculos.

d. Dado que realiza una fusión, ¿qué fusión es preferible desde el punto de vista de la sociedad: entre las empresas 1 y 2 o entre las empresas 1 y 3? ¿Qué puede concluir de sus resultados?

**Pauta**

a. Cada empresa enfrenta el siguiente problema:
$$\max_{q_i} \pi_i(q_i, q_{-i}) = (120 - q_i - q_{-i})q_i - c_i q_i$$
Donde $q_{-i}$ representa la suma de la producción de las dos empresas distintas de $i$.

c.p.o.
$$\frac{\partial \pi_i}{\partial q_i} = 120 - 2q_i - q_{-i} - c_i = 0 \implies q_i = \frac{120 - c_i - q_{-i}}{2} = R_i(q_{-i})$$

Luego, las funciones de reacción de cada empresa son:
$$q_1 = \frac{114 - q_2 - q_3}{2}; \quad q_2 = \frac{114 - q_1 - q_3}{2}; \quad q_3 = \frac{112 - q_1 - q_2}{2}$$

Para resolver podemos utilizar que en equilibrio $q_1 = q_2$. Luego, las funciones de reacción 1 y 3 se transforman en:
$$q_1 = \frac{114 - q_1 - q_3}{2} \quad \text{y} \quad q_3 = \frac{112 - q_1 - q_1}{2}$$

Al resolver se obtiene: 
$$q_1^C = q_2^C = 29; \quad q_3^C = 27 \implies Q^C = 85 \implies P^C = 35$$

Luego,
$$\pi_1 = \pi_2 = (35 - 6) * 29 = 841 \quad \text{y} \quad \pi_3 = (35 - 8) * 27 = 729$$

b. Suponiendo que de la fusión de las empresas 1 y 2 se obtiene la empresa 1 y utilizando las mismas funciones de reacción genéricas obtenidas en parte a), se tiene:
$$q_1 = \frac{114 - q_3}{2} \quad \text{y} \quad q_3 = \frac{112 - q_1}{2}$$

Al resolver se obtiene:
$$q_1^C = \frac{116}{3} \quad \text{y} \quad q_3^C = \frac{110}{3} \implies Q^C = \frac{226}{3} \implies P^C = \frac{134}{3} \cong 44,7$$

Luego,
$$\pi_1 = \left(\frac{134}{3} - 6\right) * \frac{116}{3} = \frac{13.456}{9} \cong 1.495,1 \quad \text{y} \quad \pi_3 = \left(\frac{134}{3} - 8\right) * \frac{110}{3} = \frac{12.100}{9} \cong 1.344,4$$

Respecto del equilibrio en a):
- Empeoran su situación las empresas fusionadas, ya que beneficios de la empresa fusionada es menor que la suma de los beneficios de las empresas 1 y 2 obtenidas en el caso a).
- Mejora la empresa 3. La razón es que la fusión reduce el grado de competencia del mercado.
- Empeoran los consumidores, ya que el precio de equilibrio aumenta.

c. Suponiendo que de la fusión de las empresas 1 y 3 se obtiene la empresa 1 y utilizando las funciones de reacción genéricas obtenidas en parte a), se tiene:
$$q_1 = \frac{114 - q_2}{2} \quad \text{y} \quad q_2 = \frac{114 - q_1}{2}$$

Al resolver se obtiene:
$$q_1^C = q_2^C = 38 \implies Q^C = 76 \implies P^C = 44$$

Luego,
$$\pi_1 = \pi_2 = (44 - 6) * 38 = 1.444$$

d. Es preferible la fusión entre las empresas 1 y 3 (en vez de 1 y 2), ya que la fusión genera ganancias en eficiencia y, por lo tanto, el precio aumenta menos. Luego, el bienestar de los consumidores y la eficiencia son mejores con la fusión entre las empresas 1 y 3.

## P2 · dilema del prisionero, bienestar social · calculo · media

**Enunciado**

2. La municipalidad de Providencia está organizando una operación llamada “Providencia Verde”. En una calle sin salida, cada familia que posee una casa recibe dos árboles. Solo dos vecinos tienen casa en esa calle. Cada uno debe decidir cuantos árboles plantar en su jardín (en cuyo caso los árboles no se pueden ver desde la calle) y cuantos en la entrada de su casa (en cuyo caso los árboles se ven desde la calle). Los árboles que se pueden ver desde la calle contribuyen a revalorizar el barrio. El Vecino 2 valora más que el Vecino 1 los árboles que se ven desde la calle ya que tiene la intención de vender su casa próximamente. Se supone que la decisión es privada y que una vez que se plantan los árboles, ya no es posible cambiarlos de lugar. Sean $x_1$ y $x_2$ el número de árboles que el Vecino 1 y el Vecino 2, respectivamente, deciden poner en su jardín. Sea $x_C$ el número de árboles que se pueden ver desde la calle ($x_C = 4 - x_1 - x_2$). La función de utilidad del Vecino 1 está dada por $U_1(x_1, x_C) = x_1(1,5 + x_C)$ y la del Vecino 2 por $U_2(x_2, x_C) = x_2(1,5 + ax_C)$, donde $a = 1,4$.

a. Represente este juego en forma normal y encuentre todos los equilibrios de Nash en estrategias puras.

b. ¿Maximizan los equilibrios encontrados en la pregunta 1 la utilidad social definida por $U_T(x_1, x_2) = U_1(x_1, x_C) + U_2(x_2, x_C)$? Justifique su respuesta.

**Pauta**

a. Este juego en su forma normal incluye:
- Jugadores: Vecino 1 y Vecino 2.
- Estrategias: $x_i = \{0, 1, 2\}, \quad i = 1,2$
- Pagos: $U_1(x_1, x_C) = x_1(1,5 + x_C)$ y $U_2(x_2, x_C) = x_2(1,5 + ax_C)$.

Al representar el juego en la forma de una matriz de pagos, obtenemos:

| Vecino 1 \ Vecino 2 | $x_2 = 0$ | $x_2 = 1$ | $x_2 = 2$ |
| :--- | :---: | :---: | :---: |
| **$x_1 = 0$** | $(0; 0)$ | $(0; 5,7)$ | $(0; 8,6)$ |
| **$x_1 = 1$** | $(4,5; 0)$ | $(3,5; 4,3)$ | $(2,5; 5,8)$ |
| **$x_1 = 2$** | $(7; 0)$ | $(5; 2,9)$ | **$(3; 3)$** |

Al analizar las funciones de mejor respuesta, se concluye:
Cada jugador tiene una estrategia dominante, $x_2 = x_1 = 2$, ya que esa es la mejor respuesta independiente de la estrategia elegida por los otros jugadores.

Por lo tanto, existe un único equilibrio de Nash, donde cada jugador elige su estrategia dominante: $\text{EN} = \{(2,2)\}$ con pagos $(3; 3)$.

b. La función de utilidad social corresponde a la suma de la utilidad de cada uno de los jugadores. En el equilibrio de Nash la utilidad social es 6.

Por lo tanto, si existe un resultado donde la suma de las utilidades es mayor a 6 significa que no se maximiza el bienestar social. Podemos ver que eso ocurre para varios resultados. Por ejemplo, si el resultado es $(1; 1)$ la utilidad social es 7,8.

Luego, el equilibrio de Nash no maximiza la utilidad social. De hecho, la utilidad social se maximiza con el resultado $(0; 2)$ con utilidad social igual a 8,6.
