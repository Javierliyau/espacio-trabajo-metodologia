---
id: mate-2/2024-2-control-2-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Control 2 2024-2
temas: aplicaciones de la derivada, derivación implícita, linealización, teorema del valor medio, reglas de derivación
fuentes: Mate 2/Originales/2024-2 Control 2 - sin profesor [ambos].md
---
# Control 2 · Mate 2 · 2024-2 · profesor ?

> Evaluación de cálculo diferencial que incluye tres ejercicios de desarrollo: razón de cambio / tasas relacionadas, linealización de una función de costos para estimaciones, y verificación del teorema de Rolle en una función por partes.

## P1 · 20 ptos. · aplicaciones de la derivada, derivación implícita · calculo · media

**Enunciado**

Usted se prepara un vaso de su bebida favorita y cuando lo quiere mejorar con un poco de hielo, nota que una de las esferas de hielo comienza a derretirse de manera uniforme. Cuando la esfera de hielo tiene radio 5 [cm], ésta disminuye a una rapidez (velocidad) de 0,04 [cm/s]. ¿A qué rapidez (velocidad) disminuye el volumen de la esfera?

Ayuda: Recuerde que el volumen de una esfera es $V=\pi\cdot r^3$.

**Pauta**

Se sabe que $V=\pi\cdot r^3$, luego $\dfrac{dV}{dt}=3\pi r^2\cdot\dfrac{dr}{dt}$, pues tanto el volumen como el radio de la esfera van cambiando a través del tiempo. Además $\dfrac{dr}{dt}=-0{,}04$ [cm/s] (6 pt).

Luego

$$\frac{dV}{dt}=3\pi r^2\cdot\frac{dr}{dt}=3\pi\cdot 25\cdot(-0{,}04)\ \text{(5 pt)}=-3\pi\ [\text{cm}^3/\text{s}]\ \text{(5 pt)}$$

Así, la rapidez con la que disminuye el área del círculo formado por la onda es de $3\pi$ [cm³/s]. (5 pt)

## P2 · 20 ptos. · linealización, aplicaciones de la derivada · calculo · media

**Enunciado**

Los costos de producción $C$, en euros, de un cierto chip electrónico vienen dados por:

$$C(x)=\frac{2500}{x}-10-0{,}01x+0{,}0002x^2$$

donde $x$ es el número de chips producidos al día. Linealice los costos de producción en torno a $x=500$ y ocupe dicha linealización para estimar los costos de producción diarios del chip número 503.

**Pauta**

Tenemos que

$$C'(x)=-\frac{2500}{x^2}-0{,}01+0{,}0004x\ \text{(8 pt)},$$

por lo que $C'(500)=0{,}18$ EUR/chip (3 pt). Como además $C(500)=40$ EUR (2 pt), tenemos que la linealización de los costos de producción diarios es

$$L(x)=40+0{,}18(x-500)\ \text{(4 pt)},$$

de donde se concluye que $C(503)\approx L(503)=40+0{,}18\cdot3=40{,}54$ EUR. (3 pt)

## P3 · 20 ptos. · teorema del valor medio, aplicaciones de la derivada, reglas de derivación · desarrollo · media

**Enunciado**

Dada la función

$$f(x)=\begin{cases}\arctan\left(2x^2-x-1\right) & ;\ x\in\left[-\tfrac{1}{2},1\right]\\[1mm] 1-e^{x^3-4x^2+3x} & ;\ x\in(1,3]\end{cases}$$

Sabiendo que la función es continua y diferenciable en el dominio dado. Verifique la condición faltante del teorema de Rolle y, de ser así, encuentre los puntos $c\in\left(-\tfrac{1}{2},3\right)$ del teorema.

**Pauta**

Analizamos la condición faltante del teorema de Rolle:

1) Igualdad en los extremos. Calculamos el valor de la función en los extremos de los intervalos:

$$f\left(-\tfrac{1}{2}\right)=\arctan\left(2\left(-\tfrac{1}{2}\right)^2-\left(-\tfrac{1}{2}\right)-1\right)=\arctan(0)=0\ \text{(4 pt)}$$

Por otro lado, evaluamos las raíces del exponente, ya que si éste toma valor 0 se daría la igualdad:

$$f(3)=1-e^{3^3-4\cdot3^2+3\cdot3}=1-e^0=0\ \text{(4 pt)}$$

Por tanto $f(3)=0$, se cumple la condición. (2 pt)

2) Buscamos los puntos donde la derivada se anula. Para la primera rama, $c\in\left(-\tfrac{1}{2},1\right)$:

$$0=f'(c)=\frac{4c-1}{1+(2c^2-c-1)^2}\ \Rightarrow\ c=\frac{1}{4}\ \text{(3 pt)}$$

Para el tramo $c\in(1,3)$:

$$0=f'(c)=-e^{c^3-4c^2+3c}(3c^2-8c+3)$$
$$0=3\left(c-\frac{4+\sqrt7}{3}\right)\left(c-\frac{4-\sqrt7}{3}\right)\ \text{(3 pt)}$$

Así descartamos el punto $c=\frac{4-\sqrt7}{3}$ por estar fuera del intervalo (2 pt) y nos quedamos con el punto $c=\frac{4+\sqrt7}{3}$. (2 pt)
