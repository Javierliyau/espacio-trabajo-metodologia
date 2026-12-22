---
id: microeconomia-ii/2024-2-control-3-campos
ramo: Microeconomía II
profesor: Campos
evaluacion: Control 3 2024-2
temas: juegos secuenciales, inducción hacia atrás, dilema del prisionero
fuentes: Microeconomía II/Originales/2024-2 Control 3 - Campos [ambos].pdf
---
# Control 3 · Microeconomía II · 2024-2 · Campos

> Control de Teoría de Juegos de 2 preguntas de desarrollo. Evalúa juegos estáticos y dinámicos en forma normal y extensa, análisis de estrategias dominantes, inducción hacia atrás, incentivo al compromiso y relación con el dilema del prisionero.

**Por confirmar:** El diagrama de árbol manuscrito en la pregunta 1b) está insertado como imagen de baja resolución, pero el texto explicativo de la resolución es claro.

## P1 · 4 puntos · juegos secuenciales, inducción hacia atrás · desarrollo · media

**Enunciado**

Considere el siguiente juego sobre el proceso de adopción de estándares en televisión de alta definición (TVAD). EEUU y Japón deben decidir simultáneamente si invertir un valor alto o bajo en investigación sobre TVAD. Si ambos países escogen un valor bajo los pagos son (4, 3) para EEUU y Japón, respectivamente; si EEUU elige un nivel bajo y Japón un nivel alto, entonces los pagos son (2, 4); si, en cambio, EEUU escoge un valor alto y Japón un valor bajo, los pagos son (3,2). Finalmente, si ambos países escogen un nivel alto, los pagos son (1, 1).

a) ¿Hay alguna estrategia dominante en este juego? ¿Encuentre todos los equilibrios de Nash de este juego?
b) Suponga ahora que EEUU tiene la opción de comprometerse a una estrategia antes de la decisión de Japón. Es decir, Japón toma una decisión después de observar la decisión de EEUU. Represente este nuevo juego en la forma que le parezca más conveniente. ¿Cuál es el resultado más probable de este nuevo juego?
c) ¿Estaría EEUU dispuesto a pagar por comprometerse a una estrategia antes que Japón? ¿Cuánto estaría dispuesto a pagar? Justifique su respuesta.

**Pauta**

a) El juego en su forma normal es:

| | VB | VA |
|---|---|---|
| **VB** | (4, 3) | (2, 4) |
| **VA** | (3, 2) | (1, 1) |

Para EEUU VB es una estrategia dominante. Japón no tiene estrategias dominantes, ya que su mejor respuesta depende de la estrategia elegida por EEUU.
Existe un equilibrio de Nash, (VB, VA), el cual se obtiene analizando las funciones de mejor respuesta, y los pagos son (2, 4).

b) En este caso el juego se transforma en un juego dinámico de información completa, el cual puede ser representado en la forma de un árbol de decisiones. El juego se resuelve por inducción hacia atrás.
El equilibrio obtenido por inducción hacia atrás es: (VA, VB) y los pagos son (3, 2).

c) Al pasar del juego estático al dinámico EEUU aumenta sus pagos de 2 a 3. Por lo tanto, lo máximo que estaría dispuesto a pagar para mover primero es 1 (el incremento en sus beneficios, (3-2)).

## P2 · 2 puntos · dilema del prisionero · desarrollo · baja

**Enunciado**

Responda brevemente los problemas siguientes, justificando su respuesta:

a) Tres parejas se reúnen para cenar. Antes de cenar, todas las parejas están de acuerdo en pagar en partes iguales la cuenta. Después de volver a casa, cada pareja se queja de lo mucho que ha costado la cena y del exceso de comida ingerida. ¿Puede explicar la causa de estas quejas? ¿Cuál es su relación con el dilema del prisionero?

b) En un juego estático de información completa, siempre existe un equilibrio de Nash, pero no necesariamente es único.

**Pauta**

a) Para cada una de las parejas gastar mucho es una estrategia dominante, ya que pagan solo un tercio de lo que gastan y si pidieran pocos alimentos de todas maneras pagarían parte del gasto de las otras parejas. Por lo tanto, todas terminan gastando en exceso comparado con el caso en que cada pareja pagara su cuenta. En resumen, las parejas gastan mucho y si, coordinadamente, hubiesen decido limitar los gastos antes de cenar, entonces todos estarían mejor. En consecuencia, está presente el dilema del prisionero.

b) Falso, en juegos estáticos de información completa puede haber un equilibrio, múltiples equilibrios y también ningún equilibrio. Sería conveniente que ilustraran esto último con un juego simple. Por ejemplo, “batalla de los géneros algún tiempo después”, juego en el que no hay equilibrio de Nash.

| | Cine | Teatro |
|---|---|---|
| **Cine** | 2, -1 | 0, 1 |
| **Teatro** | 0, 2 | 1, -2 |
