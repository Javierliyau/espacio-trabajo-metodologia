---
id: microeconomia-ii/2024-2-control-4-campos
ramo: Microeconomía II
profesor: Campos
evaluacion: Control 4 2024-2
temas: competencia de Cournot, modelo de Stackelberg, competencia de Bertrand, maximización de beneficios
fuentes: Microeconomía II/Originales/2024-2 Control 4 - Campos [ambos].pdf
---
# Control 4 · Microeconomía II · 2024-2 · Campos

> Control sobre modelos de competencia oligopólica. Evalúa el cálculo de equilibrios de Cournot, Stackelberg y Bertrand con costos asimétricos, además de la teoría tras la paradoja de Bertrand.

**Por confirmar:** El documento indica 'Organización Industrial A-01', pero se usó 'Microeconomía II' por instrucción del usuario.; En la pregunta 1d, la pauta asume que el precio de equilibrio es levemente inferior al costo marginal de la empresa menos eficiente ($20 - \epsilon$).

## P1 · 4 puntos · competencia de Cournot, modelo de Stackelberg, competencia de Bertrand, maximización de beneficios · calculo · media

**Enunciado**

1. Considere un mercado en el que existen dos empresas, A y B, que producen el mismo bien homogéneo. Ambas empresas compiten eligiendo simultáneamente la cantidad producida. La demanda de mercado es:

$$Q(p) = 120 - p$$

donde $p$ es el precio del producto y $Q$ es la cantidad total producida por ambas empresas, es decir, $Q = q_A + q_B$, donde $q_A$ es la cantidad producida por la empresa A y $q_B$ es la cantidad producida por la empresa B.
Las funciones de costo de producción de ambas empresas son las siguientes:
a. Empresa A: $C_A(q_A) = 10q_A$
b. Empresa B: $C_B(q_B) = 20q_B$

a. Obtenga la función de mejor respuesta de cada una de las empresas. En su respuesta defina función de mejor respuesta.
b. Encuentre el equilibrio del mercado si las empresas compiten a la Cournot: precio, cantidad producida total y beneficios de cada empresa.
c. ¿Cuánto estaría dispuesta a pagar la empresa A para elegir su nivel de producción antes que la empresa B?
d. ¿Cuál sería el equilibrio del mercado si las empresas compitieran a la Bertrand, esto es, eligiendo precios en vez de cantidad producida? Encuentre precio de equilibrio, cantidad total y beneficios de cada empresa.

**Pauta**

a. Cada empresa maximiza beneficios suponiendo constante la producción del competidor. De problema de maximización de beneficios se obtienen las siguientes funciones de mejor respuesta:
$q_A = \frac{110-q_B}{2}$ y $q_B = \frac{100-q_A}{2}$
La función de mejor respuesta muestra la estrategia óptima (producción) de cada empresa para cada posible estrategia (producción) de los otros jugadores.

b. Al resolver el sistema de funciones de mejor respuesta se obtiene la cantidad producida por cada empresa en el equilibrio a la Cournot (equilibrio de Nash). El equilibrio es:
$q_A^C = 40$ y $q_B^C = 30 \Rightarrow Q^C = 70 \Rightarrow P^C = 50 \Rightarrow \pi_A = 1600$ y $\pi_B = 900$.

c. Este equilibrio se encuentra por inducción hacia atrás. En el segundo período la empresa B, después de observar la producción de la empresa A, elige su nivel de producción con el objetivo de maximizar sus beneficios. Formalmente, su problema es:
Max $\pi_B(q_A, q_B) = (120 - Q)q_B - 20q_B = (120 - q_A - q_B)q_B - 20q_B$
c.p.o. $\frac{\partial \pi_B}{\partial q_B} = 120 - q_A - 2q_B - 20 = 0 \Rightarrow q_B = \frac{100-q_A}{2}$
En el primer período la empresa A determina su nivel de producción óptimo anticipando la conducta óptima de la empresa B en el segundo período. El problema es:
Max $\pi_A(q_A, q_B) = (120 - Q)q_A - 10q_A = (120 - q_A - q_B)q_A - 10q_A$ sujeto a $q_B = \frac{100-q_A}{2}$
Al reemplazar $q_B$ en la función objetivo se obtiene:
Max $\pi_A(q_A) = (120 - q_A - \frac{100-q_A}{2})q_A - 10q_A = 60q_A - \frac{q_A^2}{2}$
c.p.o. $\frac{\partial \pi_A}{\partial q_A} = 60 - q_A = 0 \Rightarrow q_A^S = 60$
Luego, $q_B^S = \frac{100-60}{2} = 20 \Rightarrow Q^S = 80 \Rightarrow P^S = 40 \Rightarrow \pi_A^S = 40 * 60 - 10 * 60 = 1.800$
Por lo tanto, $\Delta \pi_A = 1.800 - 1.600 = 200$ y, por lo tanto, la empresa A estaría dispuesta a pagar hasta $200 por mover primero, es decir ser el líder del mercado.

d. La empresa A tiene costos más bajos, lo que implica que no estará presente la paradoja de Bertrand. En este caso, el equilibrio es:
$P_A^B = 20 - \epsilon \cong 20 \Rightarrow$ la empresa B queda fuera del mercado.
Por lo tanto, $Q_A \cong 120 - 20 = 100 \Rightarrow \pi_A \cong 20 * 100 - 10 * 100 = 1.000$

## P2 · 2 puntos · competencia de Bertrand · desarrollo · baja

**Enunciado**

2. De acuerdo al modelo de Bertrand visto en clases, la competencia en precios conduce los beneficios económicos a cero, tal como en un mercado competitivo, cuando hay solo dos competidores en el mercado. ¿Por qué no observamos esto a mundo en el mundo real?

**Pauta**

El modelo de Bertrand considera una serie de supuestos que generan la paradoja de Bertrand. Sin embargo, en el mundo real las empresas tratan de escapar de la paradoja de Bertrand mediante diferentes estrategias. Las más importantes son:
- Diferenciación de productos.
- Colusión explícita o tácita.
- Restricciones de capacidad
- Costos asimétricos.
(En caso de dudas, revisar el capítulo 8 del libro de Cabral, páginas 258-260).
