---
id: mate-2/2023-2-control-2-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Control 2 2023-2
temas: ingreso marginal, ganancia marginal, aplicaciones de la derivada, ecuaciones diferenciales, derivación implícita, derivación logarítmica, recta tangente, recta normal, reglas de derivación
fuentes: Mate 2/Originales/2023-2 Control 2 - sin profesor [ambos].md
---
# Control 2 · Mate 2 · 2023-2 · profesor ?

> Control de cálculo diferencial aplicado a administración y economía compuesto por 3 preguntas de desarrollo (20 puntos cada una, 60 puntos totales; 80 minutos). Evalúa aplicaciones marginales, ecuaciones diferenciales ordinarias, derivación implícita y rectas tangente y normal.

**Por confirmar:** La facultad se indica como FAE (comúnmente USACH o UDP), pero no se especifica la universidad explícitamente.

## P1 · 20 ptos. · ingreso marginal, ganancia marginal, aplicaciones de la derivada · calculo · baja

**Enunciado**

La demanda semanal de televisores para una empresa es

$$p(x)=180-0{,}006x,\qquad\text{con } 0\le x\le15000$$

donde $p$ es el precio en dólares y $x$ la cantidad demandada. La función de costo total, en dólares, para una producción de $x$ televisores es

$$C(x)=0{,}000002x^3-0{,}02x^2+120x+60000$$

a) Halle la función ingreso y la función ganancia (utilidad).

b) Halle la función de ingreso marginal y ganancia marginal.

c) Calcule ingreso y ganancia marginal para una venta de 2000 televisores. Interprete los resultados obtenidos.

**Pauta**

La función ingreso es

$$I(x)=x\cdot p(x)=180x-0{,}006x^2$$

y la función ganancia

$$G(x)=I(x)-C(x)=180x-0{,}006x^2-\left(0{,}000002x^3-0{,}02x^2+120x+60000\right)$$

es decir,

$$G(x)=-0{,}000002x^3+0{,}014x^2+60x-60000$$

Los ingresos marginales

$$I'(x)=180-0{,}012x\ \Rightarrow\ I'(2000)=156$$

es decir, por la producción de la unidad 2001 los ingresos se incrementan en 156 dólares.

La ganancia marginal

$$G'(x)=-0{,}000006x^2+0{,}028x+60\ \Rightarrow\ G'(2000)=92$$

por lo tanto, la ganancia se incrementa en 92 dólares por la producción de la unidad 2001.

## P2 · 20 ptos. · ecuaciones diferenciales, derivación implícita, derivación logarítmica · desarrollo · media

**Enunciado**

a) (10 ptos.) Verificar si $y(x)=(3x+4)e^{-2x}$, con $x\in\mathbb{R}$, es solución de la ecuación diferencial

$$y''(x)+4y'(x)+4y(x)=0$$

b) (10 ptos.) Se define una función $y=f(x)$ de forma implícita por la ecuación:

$$y^x=x^2+1$$

con $x>0$. Determine, si es que existe, el valor de $y'(1)$.

**Pauta**

a) La derivada se obtiene por

$$y'(x)=3e^{-2x}+(3x+4)e^{-2x}\cdot(-2)$$

es decir,

$$y'(x)=(-6x-5)e^{-2x}$$

la segunda derivada es

$$y''(x)=-6e^{-2x}+(-6x-5)e^{-2x}\cdot(-2)$$

es decir,

$$y''(x)=(12x+4)e^{-2x}$$

Al reemplazar en la ecuación diferencial se obtiene que

$$y''(x)+4y'(x)+4y(x)=(12x+4)e^{-2x}+4(-6x-5)e^{-2x}+4(3x+4)e^{-2x}$$

al factorizar por la exponencial

$$y''(x)+4y'(x)+4y(x)=(12x+4-24x-20+12x+16)e^{-2x}=0$$

por lo tanto, es solución de la ecuación.

b) Aplicando logaritmo natural a la ecuación inicial

$$\ln(y^x)=\ln(x^2+1)$$

por propiedades de logaritmo

$$x\cdot\ln(y)=\ln(x^2+1)$$

al derivar con respecto a $x$

$$\ln(y)+\frac{x}{y}\cdot y'=\frac{2x}{x^2+1}$$

Luego determinamos el valor de $y$ para calcular lo solicitado, tenemos que al reemplazar en $x=1$ se obtiene que

$$y^1=1^2+1\ \Rightarrow\ y=2$$

Reemplazamos el punto $(1,2)$:

$$\ln(2)+\frac{1}{2}\cdot y'=\frac{2}{1^2+1}$$

es decir, $\frac{1}{2}y'(1)=1-\ln(2)$, por lo tanto, $y'(1)=2-2\ln(2)$.

## P3 · 20 ptos. · recta tangente, recta normal, reglas de derivación · calculo · media

**Enunciado**

Sea la función $f(x)=\dfrac{4x-2}{x(x^2+1)}$, con $x\neq0$, determine la ecuación de la recta tangente y normal en el punto $x=-1$.

**Pauta**

Sea $f(-1)=3$. La derivada de la función se obtiene por

$$f'(x)=\frac{4(x^3+x)-(3x^2+1)(4x-2)}{(x^3+x)^2}=\frac{4x^3+4x-12x^3+6x^2-4x+2}{(x^3+x)^2}=\frac{-8x^3+6x^2+2}{(x^3+x)^2}$$

se obtiene que $m_T=f'(-1)=4$, la ecuación de la recta tangente es

$$y_T=4x+7$$

por otra parte, se tiene que $m_N=-\dfrac{1}{f'(-1)}=-\dfrac{1}{4}$, la ecuación de la recta normal es

$$y_N=-\frac{1}{4}x+\frac{11}{4}$$
