---
id: mate-2/2024-2-pep-2-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: PEP 2 2024-2
temas: regla de L'Hôpital, límites algebraicos, aplicaciones de la derivada, asíntotas, ganancia marginal
fuentes: Mate 2/Originales/2024-2 PEP 2 - sin profesor [ambos].md
---
# PEP 2 · Mate 2 · 2024-2 · profesor ?

> Evaluación de cálculo en varias áreas: cálculo de límites indeterminados mediante la regla de L'Hôpital, estudio completo del comportamiento de una función (monotonía, extrema, concavidad, asíntotas) y un problema de aplicación económica para maximizar la utilidad.

## P1 · 20 ptos. · regla de L'Hôpital, límites algebraicos · calculo · media

**Enunciado**

Utilizando regla de l'Hôpital, calcule justificando sus pasos el siguiente límite

$$\lim_{x\to\infty}x\bigl(\ln(x+1)-\ln(x)\bigr)$$

**Pauta**

Podemos notar que al calcular directamente el límite no nos da una forma indeterminada para la regla de l'Hôpital. (1 pt)

Reescribimos el límite usando propiedades logarítmicas:

$$\ln(x+1)-\ln(x)=\ln\left(1+\frac{1}{x}\right).\ \text{(3 pt)}$$

Por lo tanto:

$$\lim_{x\to\infty}x\bigl(\ln(x+1)-\ln(x)\bigr)=\lim_{x\to\infty}x\ln\left(1+\frac{1}{x}\right).\ \text{(2 pt)}$$

Hacemos un cambio de variable $u=\frac{1}{x}$, con $u\to0^+$ cuando $x\to\infty$. (4 pt)

Resultando en

$$\lim_{x\to\infty}x\ln\left(1+\frac{1}{x}\right)=\lim_{u\to0^+}\frac{\ln(1+u)}{u}.\ \text{(3 pt)}$$

Si calculamos el límite anterior, nos da de la forma $\frac{0}{0}$. (1 pt)

Aplicamos la regla de L'Hôpital:

$$\lim_{u\to0^+}\frac{\ln(1+u)}{u}=\lim_{u\to0^+}\frac{\frac{1}{1+u}}{1}=\lim_{u\to0^+}\frac{1}{1+u}=1.\ \text{(4 pt)}$$

Concluyendo que

$$\lim_{x\to\infty}x\bigl(\ln(x+1)-\ln(x)\bigr)=1.\ \text{(2 pt)}$$

## P2 · 20 ptos. · aplicaciones de la derivada, asíntotas · desarrollo · media

**Enunciado**

Dada la función $f(x)=x^2+\dfrac{2}{x}$, con $x\neq0$, determine:

a) Intervalos de monotonía.

b) Máximos y mínimos relativos de la función.

c) Concavidad y puntos de inflexión.

d) Asíntotas y gráfica de la función.

**Pauta**

Al derivar se obtiene que

$$f'(x)=2x-\frac{2}{x^2}\ \text{(1 pt)}$$

para $f'(x)=0$, se obtiene la ecuación

$$2x-\frac{2}{x^2}=0\ \Rightarrow\ x^3-1=0$$

que al factorizar se obtiene que $(x-1)(x^2+x+1)=0$, es decir la solución es $x=1$, con $x\neq0$. (2 pt)

El análisis de la derivada entrega que:

Para $x\in\,]-\infty,0[$ se tiene que $f'(x)<0$, $f$ es decreciente en el intervalo $]-\infty,0[$. (1 pt)

Para $x\in\,]0,1[$ se tiene que $f'(x)<0$, $f$ es decreciente en el intervalo $]0,1[$. (1 pt)

Para $x\in\,]1,+\infty[$ se tiene que $f'(x)>0$, $f$ es creciente en el intervalo $]1,+\infty[$. (1 pt)

El punto de coordenadas $(1,3)$ es un mínimo de la función. (1 pt)

La segunda derivada de la función es

$$f''(x)=2+\frac{4}{x^3}\ \text{(2 pt)}$$

de la ecuación $f''(x)=0$ se obtienen las soluciones $x=-\sqrt[3]{2}$, con $x\neq0$. (1 pt)

Del análisis de la segunda derivada se tiene que:

Para $x\in\,]-\infty,-\sqrt[3]{2}[$ se tiene que $f''(x)>0$, $f$ tiene una concavidad positiva en el intervalo $]-\infty,-\sqrt[3]{2}[$. (1 pt)

Para $x\in\,]-\sqrt[3]{2},0[$ se tiene que $f''(x)<0$, $f$ tiene una concavidad negativa en el intervalo $]-\sqrt[3]{2},0[$. (1 pt)

Para $x\in\,]0,+\infty[$ se tiene que $f''(x)>0$, $f$ tiene una concavidad positiva en el intervalo $]0,+\infty[$. (1 pt)

además, se tiene que el punto $\bigl(-\sqrt[3]{2},f(-\sqrt[3]{2})\bigr)$ es un punto de inflexión. (2 pt)

Para las asíntotas verticales se tiene que

$$\lim_{x\to0^-}f(x)=\lim_{x\to0^-}\left(x^2+\frac{2}{x}\right)=-\infty$$

además,

$$\lim_{x\to0^+}f(x)=\lim_{x\to0^+}\left(x^2+\frac{2}{x}\right)=\infty$$

la recta $x=0$ es una asíntota vertical de la función. (1 pt)

Para asíntotas horizontales, se tiene que

$$\lim_{x\to+\infty}f(x)=\lim_{x\to+\infty}\left(x^2+\frac{2}{x}\right)=+\infty$$

por lo tanto, no tiene asíntota horizontal la función. (1 pt)

Para la asíntota oblicua, se tiene que

$$\lim_{x\to+\infty}\frac{f(x)}{x}=\lim_{x\to+\infty}\left(x+\frac{2}{x^2}\right)=+\infty$$

la función no posee asíntota oblicua. (1 pt)

Su gráfica es: [gráfico no transcribible; ver PDF] (2 pt)

## P3 · 20 ptos. · aplicaciones de la derivada, ganancia marginal · calculo · media

**Enunciado**

A través de mercadotecnia, una empresa estima que la función de precio $p$, en USD, asociada al nivel de producción mensual $q$ de cierta figura de acción viene dada por $p(q)=45-\sqrt{q}$. Si se estima que los costos fijos mensuales asociados a la producción de la figura son 1000 USD y que producir cada figura cuesta 6 USD, encuentre el nivel de producción de figuras que maximiza la utilidad de la empresa y encuentre dicha utilidad.

**Pauta**

Como $p(q)=45-\sqrt{q}$, tenemos que la función de ingreso es $I(q)=q\,p(q)=45q-q^{3/2}$ (2 pt).

Por otra parte, del enunciado se infiere que la función de costo total asociado al problema es $C(q)=1000+6q$ (2 pt). Con ello, la función de utilidad asociada al problema es:

$$U(q)=I(q)-C(q)\ \text{(2 pt)}$$
$$U(q)=45q-q^{3/2}-1000-6q\ \text{(2 pt)}$$
$$U(q)=-q^{3/2}+39q-1000$$

De ello se sigue que $U'(q)=-\dfrac{3}{2}\sqrt{q}+39$ (2 pt).

Igualando a cero, tenemos como solución $q=676$ (2 pt). Como además $U''(q)=-\dfrac{3}{4\sqrt{q}}$ (2 pt) y $U''(676)=-\dfrac{3}{104}<0$ (2 pt), se tiene que $q=676$ es el máximo local buscado (2 pt).

La utilidad máxima se obtiene con una producción de 676 figuras de acción mensuales, es decir, $U(676)=7788$ USD. (2 pt)
