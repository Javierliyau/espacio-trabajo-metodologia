---
id: mate-2/2024-2-pep-1-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: PEP 1 2024-2
temas: asíntotas, límites algebraicos, reglas de derivación, ecuaciones diferenciales, derivación implícita
fuentes: Mate 2/Originales/2024-2 PEP 1 - sin profesor [ambos].md
---
# PEP 1 · Mate 2 · 2024-2 · profesor ?

> Evaluación parcial que mide cálculo de asíntotas (verticales y oblicuas), regla de la cadena para derivación, comprobación de soluciones de ecuaciones diferenciales y derivación implícita. Consta de 3 preguntas de desarrollo con pauta detallada.

**Por confirmar:** En la pregunta 3b, el enunciado pide calcular y'(1,1), pero la pauta evalúa en el punto (-1,1).; En P1 la pauta incluye aclaraciones sobre erratas del OCR en los valores -720 y 120.

## P1 · 20 ptos. · asíntotas, límites algebraicos · calculo · media

**Enunciado**

Sea la función $f:A\to\mathbb{R}$, definida por

$$f(x)=\frac{x^3-x^2-2x}{x^2+x-12}$$

determine, si existen, todas las posibles asíntotas a la gráfica de la función $f$.

**Pauta**

Primero que todo, tenemos que

$$f(x)=\frac{x^3-x^2-2x}{x^2+x-12}=\frac{x(x+1)(x-2)}{(x-3)(x+4)}.$$

Por lo tanto, el dominio es $A=\mathbb{R}\setminus\{-4,3\}$. Así, tenemos los candidatos a asíntotas verticales. (2 pt)

Asíntotas verticales: Para $x=-4$, tenemos

$$\lim_{x\to-4^{\pm}}\frac{x(x+1)(x-2)}{(x-3)(x+4)}=\frac{-72}{0}\ \text{(2 pt)}\quad[\text{el OCR entrega "}-720\text{"}]$$

Como el límite no existe, tenemos que $x=-4$ es asíntota vertical. (1 pt)

Para $x=3$, tenemos que

$$\lim_{x\to3^{\pm}}\frac{x(x+1)(x-2)}{(x-3)(x+4)}=\frac{12}{0}\ \text{(2 pt)}\quad[\text{el OCR entrega "}120\text{"}]$$

Como el límite no existe, tenemos que $x=3$ es asíntota vertical. (1 pt)

Asíntotas horizontales: Calculamos el límite

$$\lim_{x\to\pm\infty}\frac{x(x+1)(x-2)}{(x-3)(x+4)}=\infty\ \text{(4 pt)}$$

Lo anterior, debido al límite notable de polinomios racionales. Así, $f$ no tiene asíntotas horizontales. (2 pt)

Asíntotas oblicuas: Calculamos la posible asíntota horizontal [sic], para esto comenzamos con la pendiente:

$$m=\lim_{x\to\pm\infty}\frac{f(x)}{x}=\lim_{x\to\pm\infty}\frac{\frac{x(x+1)(x-2)}{(x-3)(x+4)}}{x}=\lim_{x\to\pm\infty}\frac{(x+1)(x-2)}{(x-3)(x+4)}=\lim_{x\to\pm\infty}\frac{x^2-x-2}{x^2+x-12}=1\ \text{(2 pt)}$$

Luego, el coeficiente de posición:

$$n=\lim_{x\to\pm\infty}\bigl(f(x)-m\cdot x\bigr)=\lim_{x\to\pm\infty}\left(\frac{x(x+1)(x-2)}{(x-3)(x+4)}-x\right)=\lim_{x\to\pm\infty}\frac{x(x+1)(x-2)-x(x-3)(x+4)}{(x-3)(x+4)}=\lim_{x\to\pm\infty}\frac{-2x^2+10x}{x^2+x-12}=-2\ \text{(2 pt)}$$

De esta manera, la asíntota oblicua es $y=x-2$. (2 pt)

## P2 · 20 ptos. · reglas de derivación · calculo · media

**Enunciado**

Si $f(x+3)=g(x^2)$, hallar $g'(4)$ sabiendo además que $f'(5)=8$.

**Pauta**

Derivando tenemos:

$$f'(x+3)(x+3)'=g'(x^2)(x^2)'\ \text{(5 pt)}$$
$$f'(x+3)(1)=g'(x^2)(2x)$$
$$f'(x+3)=g'(x^2)(2x)\ \text{(5 pt)}$$

Como $f'(5)=8$ entonces $x=2$ (5 pt):

$$f'(5)=g'(4)(2\cdot2)$$
$$8=g'(4)\cdot4$$
$$g'(4)=2\ \text{(5 pt)}$$

## P3a · 10 ptos. · ecuaciones diferenciales, reglas de derivación · demostracion · media

**Enunciado**

Demuestre que $y(x)=(4x-3)e^{-2x}$ es solución de la ecuación diferencial

$$y''(x)+4y'(x)+4y(x)=0$$

**Pauta**

La primera derivada es

$$y'(x)=4e^{-2x}-2(4x-3)e^{-2x}=(10-8x)e^{-2x}\ \text{(4 pt)}$$

la segunda derivada es

$$y''(x)=-8e^{-2x}-2(10-8x)e^{-2x}=(16x-28)e^{-2x}\ \text{(4 pt)}$$

al reemplazar en la ecuación diferencial, se obtiene que

$$y''(x)+4y'(x)+4y(x)=(16x-28)e^{-2x}+4(10-8x)e^{-2x}+4(4x-3)e^{-2x}=0\ \text{(2 pt)}$$

por lo tanto, es solución de la ecuación.

## P3b · 10 ptos. · derivación implícita · calculo · alta

**Enunciado**

Se define de manera implícita $y=y(x)$, donde se cumple la siguiente ecuación:

$$x\ln(y)=e^{x+y}-x^2+y^3$$

Calcule $y'(1,1)$.

**Pauta**

Derivando a ambos lados respecto de $x$ y despejando $y'$, resulta:

$$\ln(y)+\frac{xy'}{y}=e^{x+y}(1+y')-2x+3y^2y'\ \text{(3 pt)}$$
$$\frac{xy'}{y}-e^{x+y}y'-3y^2y'=e^{x+y}-\ln(y)-2x$$
$$\left(\frac{x}{y}-e^{x+y}-3y^2\right)y'=e^{x+y}-\ln(y)-2x$$
$$y'=\frac{e^{x+y}-\ln(y)-2x}{\frac{x}{y}-e^{x+y}-3y^2}\ \text{(5 pt)}$$

En $(-1,1)$ nos queda $y'=-\frac{3}{5}$ (2 pt). [el OCR entrega "$-35$"; la pauta evalúa en $(-1,1)$ mientras el enunciado pide $y'(1,1)$]
