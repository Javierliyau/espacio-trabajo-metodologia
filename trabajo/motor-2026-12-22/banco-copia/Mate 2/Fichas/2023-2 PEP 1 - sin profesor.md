---
id: mate-2/2023-2-pep-1-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: PEP 1 2023-2
temas: límites algebraicos, racionalización, límites trigonométricos, identidades trigonométricas, límites laterales, continuidad, asíntotas
fuentes: Mate 2/Originales/2023-2 PEP 1 - sin profesor [ambos].md
---
# PEP 1 · Mate 2 · 2023-2 · profesor ?

> Primera prueba parcial que evalúa cálculo de límites al infinito (exponenciales y con raíces), continuidad de funciones por tramos con funciones trigonométricas y determinación de asíntotas horizontales y verticales. Consta de 3 preguntas de desarrollo con ponderación total de 60 puntos.

## P1a · 10 ptos. · límites algebraicos · calculo · media

**Enunciado**

Calcule el valor de $L\in\mathbb{R}$ si se sabe que

$$L=\lim_{x\to+\infty}\left(\frac{x+4}{x+2}\right)^{(2x+1)}$$

**Pauta**

Se puede escribir el límite por

$$L=\lim_{x\to+\infty}\left(1+\frac{x+4}{x+2}-1\right)^{(2x+1)}\ \text{(2 pt)}$$

al sumar se obtiene que

$$L=\lim_{x\to+\infty}\left(1+\frac{2}{x+2}\right)^{(2x+1)}\ \text{(2 pt)}$$

al ordenar el exponente

$$L=\lim_{x\to+\infty}\left[\left(1+\frac{2}{x+2}\right)^{(x+2)}\right]^{\frac{2x+1}{x+2}}\ \text{(4 pt)}$$

por lo tanto, $L=(e^2)^2=e^4$ (2 pt).

## P1b · 10 ptos. · límites algebraicos, racionalización · calculo · media

**Enunciado**

Si

$$\lim_{x\to+\infty}\left(\sqrt{x^2+3ax}-\sqrt{x^2+ax}\right)=6,\quad\text{con } a>0.$$

Determine el valor de $a$.

**Pauta**

Al multiplicar por el factor $\dfrac{\sqrt{x^2+3ax}+\sqrt{x^2+ax}}{\sqrt{x^2+3ax}+\sqrt{x^2+ax}}$, se obtiene que

$$L=\lim_{x\to+\infty}\frac{(x^2+3ax)-(x^2+ax)}{\sqrt{x^2+3ax}+\sqrt{x^2+ax}}\ \text{(4 pt)}$$

es decir,

$$L=\lim_{x\to+\infty}\frac{2ax}{\sqrt{x^2+3ax}+\sqrt{x^2+ax}}$$

dividiendo por $x$ el numerador y denominador (2 pt)

$$L=\lim_{x\to+\infty}\frac{2a}{\sqrt{1+\frac{3a}{x}}+\sqrt{1+\frac{a}{x}}}\ \text{(2 pt)}$$

por lo tanto, $L=\dfrac{2a}{2}=6$, es decir $a=6$. (2 pt)

## P2 · 20 ptos. · límites trigonométricos, identidades trigonométricas, límites laterales, continuidad · calculo · media

**Enunciado**

Se define la función

$$f(x)=\begin{cases}\dfrac{1-\cos(2x)}{x^2} & \text{si } x<0\\[2mm] ax+b & \text{si } 0\le x\le2\\[2mm] \dfrac{3-\sqrt{x^2+5}}{x-2} & \text{si } x>2\end{cases}$$

Determine los valores de $a$ y $b$ en $\mathbb{R}$, si existen, de forma que $f$ sea continua en todos los reales.

**Pauta**

Estudiando la continuidad en $x=0$ se tiene que $f(0)=b$ (1 pt) además,

$$\lim_{x\to0^-}f(x)=\lim_{x\to0^-}\frac{1-\cos(2x)}{x^2}\ \text{(1 pt)}$$

por identidades trigonométricas

$$\lim_{x\to0^-}f(x)=\lim_{x\to0^-}\frac{1-\cos^2(x)+\operatorname{sen}^2(x)}{x^2}=\lim_{x\to0^-}\frac{2\operatorname{sen}^2(x)}{x^2}\ \text{(1 pt)}$$

es decir, $\lim_{x\to0^-}f(x)=2$. (2 pt) Además,

$$\lim_{x\to0^+}f(x)=\lim_{x\to0^+}(ax+b)\ \text{(1 pt)}$$

es decir, $\lim_{x\to0^+}f(x)=b$. (2 pt) Como $\lim_{x\to0^-}f(x)=\lim_{x\to0^+}f(x)=f(0)$ se concluye que $b=2$. (2 pt)

Estudiando la continuidad en $x=2$ se tiene que $f(2)=2a+b$ (1 pt) además,

$$\lim_{x\to2^-}f(x)=\lim_{x\to2^-}(ax+b)\ \text{(1 pt)}$$

es decir, $\lim_{x\to2^-}f(x)=2a+b$. (2 pt) También se tiene que

$$\lim_{x\to2^+}f(x)=\lim_{x\to2^+}\frac{3-\sqrt{x^2+5}}{x-2}\ \text{(1 pt)}$$

al multiplicar por el factor $\dfrac{3+\sqrt{x^2+5}}{3+\sqrt{x^2+5}}$ se obtiene

$$\lim_{x\to2^+}f(x)=\lim_{x\to2^+}\frac{4-x^2}{(x-2)\left(3+\sqrt{x^2+5}\right)}=\lim_{x\to2^+}\frac{-(x+2)}{3+\sqrt{x^2+5}}\ \text{(2 pt)}$$

es decir, $\lim_{x\to2^+}f(x)=-\dfrac{2}{3}$. (1 pt) Como $\lim_{x\to2^-}f(x)=\lim_{x\to2^+}f(x)=f(2)$, se tiene que $2a+b=-\dfrac{2}{3}$ dado que $b=2$, se obtiene que $a=-\dfrac{4}{3}$. (2 pt)

De estas manera para que $f$ sea continua en todo $\mathbb{R}$ se debe tener que $a=-\dfrac{4}{3}$ y $b=2$.

## P3a · 10 ptos. · límites algebraicos, asíntotas · calculo · baja

**Enunciado**

Dada la función

$$f(x)=\frac{c\cdot x^2+x-3}{6x^2-5x-1},\quad\text{para } x\neq1 \text{ y } x\neq-\frac{1}{6},$$

con $c$ una constante real.

Si se sabe que la recta $y=\dfrac{1}{3}$ es una asíntota horizontal de la función, determine el valor de $c\in\mathbb{R}$.

**Pauta**

Para obtener una asíntota horizontal se calcula el límite

$$\lim_{x\to+\infty}f(x)=\lim_{x\to+\infty}\frac{c\cdot x^2+x-3}{6x^2-5x-1}=\frac{c}{6}\ \text{(6 pt)}$$

es decir, $\dfrac{c}{6}=\dfrac{1}{3}$, por lo tanto $c=2$. (4 pt)

## P3b · 10 ptos. · límites laterales, asíntotas · calculo · media

**Enunciado**

Dada la función

$$f(x)=\frac{c\cdot x^2+x-3}{6x^2-5x-1},\quad\text{para } x\neq1 \text{ y } x\neq-\frac{1}{6},$$

con $c$ una constante real.

Obtenga las asíntotas verticales de la función para el valor de $c$ obtenido. Justifique sus respuestas.

**Pauta**

Las posibles asíntotas verticales son las rectas $x=1$ y $x=-\dfrac{1}{6}$. Para $x=1$ se tiene que

$$\lim_{x\to1^-}f(x)=\lim_{x\to1^-}\frac{2x^2+x-3}{6x^2-5x-1}=\lim_{x\to1^-}\frac{2x+3}{6x+1}=\frac{5}{7}\ \text{(2 pt)}$$

además,

$$\lim_{x\to1^+}f(x)=\lim_{x\to1^+}\frac{2x^2+x-3}{6x^2-5x-1}=\lim_{x\to1^+}\frac{2x+3}{6x+1}=\frac{5}{7}\ \text{(2 pt)}$$

por lo tanto, la recta $x=1$ no es una asíntota vertical de la función. (1 pt)

Para la recta $x=-\dfrac{1}{6}$ se tiene que

$$\lim_{x\to-\frac{1}{6}^-}f(x)=\lim_{x\to-\frac{1}{6}^-}\frac{2x^2+x-3}{6x^2-5x-1}=\lim_{x\to-\frac{1}{6}^-}\frac{2x+3}{6x+1}=-\infty\ \text{(4 pt)}$$

por lo tanto, la recta $x=-\dfrac{1}{6}$ es una asíntota vertical de la función. (1 pt)
