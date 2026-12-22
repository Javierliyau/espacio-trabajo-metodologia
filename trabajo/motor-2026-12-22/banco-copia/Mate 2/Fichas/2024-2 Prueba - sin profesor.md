---
id: mate-2/2024-2-prueba-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Prueba 2024-2
temas: límites algebraicos, límites trigonométricos, racionalización, continuidad, límites laterales, ingreso marginal, ganancia marginal, aplicaciones de la derivada, asíntotas, reglas de derivación
fuentes: Mate 2/Originales/2024-2 Prueba - sin profesor [ambos].md
---
# Prueba · Mate 2 · 2024-2 · profesor ?

> Prueba optativa de reemplazo que evalúa cálculo de límites algebraicos y trigonométricos sin L'Hôpital, análisis de continuidad por tramos, aplicaciones de la derivada en economía (funciones marginales y optimización) y análisis completo de una función (dominio, asíntotas, monotonía, concavidad).

**Por confirmar:** En la pauta de la pregunta 1a el OCR indica '(22 pt)' al final del segundo límite, lo cual probablemente es una errata por '(6 pt)'.; El gráfico final de la pregunta 3e/3f no viene incluido en texto explicito ('gráfico no transcribible; ver PDF').

## P1a · 12 ptos. · límites algebraicos, límites trigonométricos, racionalización · calculo · media

**Enunciado**

Calcule, sin usar regla de l'Hôpital, los siguientes límites

$$\lim_{x\to0^-}\frac{5x^3}{\operatorname{sen}(x)\left(\sqrt{1+x^2}-1\right)}\qquad\qquad \lim_{x\to2^+}\frac{x-\sqrt{x+2}}{\sqrt{4x+1}-3}$$

**Pauta**

Tenemos

$$\lim_{x\to0^-}\frac{5x^3}{\operatorname{sen}(x)\left(\sqrt{1+x^2}-1\right)}\cdot\frac{\sqrt{1+x^2}+1}{\sqrt{1+x^2}+1}=\lim_{x\to0^-}\frac{x}{\operatorname{sen}(x)}\cdot\frac{5x^2\left(\sqrt{1+x^2}+1\right)}{x^2}=1\cdot5\cdot\left(\sqrt{1+0^2}+1\right)=10,\ \text{(6 pt)}$$

Resolvemos

$$\lim_{x\to2^+}\frac{x-\sqrt{x+2}}{\sqrt{4x+1}-3}=\lim_{x\to2^+}\frac{x-\sqrt{x+2}}{\sqrt{4x+1}-3}\cdot\frac{\sqrt{4x+1}+3}{\sqrt{4x+1}+3}\cdot\frac{x+\sqrt{x+2}}{x+\sqrt{x+2}}$$
$$=\lim_{x\to2^+}\frac{\bigl[x^2-(x+2)\bigr]\left(\sqrt{4x+1}+3\right)}{\bigl[(4x+1)-9\bigr]\left[x+\sqrt{x+2}\right]}=\lim_{x\to2^+}\frac{(x-2)(x+1)\left(\sqrt{4x+1}+3\right)}{4(x-2)\left(x+\sqrt{x+2}\right)}=\frac{18}{16}=\frac{9}{8}\ \text{(22 pt)}$$

## P1b · 8 ptos. · continuidad, límites laterales · desarrollo · media

**Enunciado**

Determine si existen valores de $a,b$ de modo que la función $f$ definida por:

$$f(x)=\begin{cases}\dfrac{5x^3}{\operatorname{sen}(x)\left(\sqrt{1+x^2}-1\right)} & \text{si } x<0\\[2mm] ax+b & \text{si } 0\le x\le2\\[2mm] \dfrac{x-\sqrt{x+2}}{\sqrt{4x+1}-3} & \text{si } 2<x\end{cases}$$

sea continua en todo $\mathbb{R}$. Justifique su respuesta.

**Pauta**

Podemos observar que en los intervalos $(-\infty,0)$, $(0,2)$ y $(2,+\infty)$ la función $f$ es continua ya que está compuesta por diferentes funciones que también son continuas en dichos intervalos. (1 pt)

Por otro lado, los puntos donde nos falta analizar la continuidad de $f$ son en $x=0$ y $x=2$.

Por lo hecho en el ítem anterior, tenemos que

$$\lim_{x\to0^-}f(x)=10\quad\text{y}\quad\lim_{x\to2^+}f(x)=\frac{9}{8}$$

Sólo nos falta estudiar lo siguiente

$$\lim_{x\to0^+}f(x)=\lim_{x\to0^+}(ax+b)=b\ \text{(1 pt)}$$
$$\lim_{x\to2^-}f(x)=\lim_{x\to2^-}(ax+b)=\lim_{x\to2^-}(ax+10)=2a+10\ \text{(2 pt)},$$

Igualamos los límites laterales respectivos

$$\lim_{x\to0^+}f(x)=\lim_{x\to0^-}f(x)\iff b=10\ \text{(2 pt)}$$
$$\lim_{x\to2^+}f(x)=\lim_{x\to2^-}f(x)\iff 2a+10=\frac{9}{8}\iff a=-\frac{71}{16}\ \text{(1 pt)}$$

Finalmente, para $a=-\frac{71}{16}$ y $b=10$ la función $f$ es continua en todo $\mathbb{R}$. (1 pt)

## P2 · 20 ptos. · ingreso marginal, ganancia marginal, aplicaciones de la derivada · calculo · media

**Enunciado**

La demanda semanal de un cierto equipo de música para una empresa es

$$p(x)=600-0{,}05x,\qquad 0\le x\le12000$$

donde $p$ es el precio en dólares y $x$ la cantidad demandada. La función de costo total semanal, en dólares, para una producción de $x$ equipos de música es

$$C(x)=0{,}000002x^3-0{,}03x^2+400x+80000$$

a) Halle la función ingreso $I$ y la función de utilidad $U$.

b) Halle la función de ingreso marginal, costo marginal y utilidad marginal.

c) Calcule $I'(1000)$, $C'(1000)$ y $U'(1000)$ e interprete los resultados.

d) Determine los posibles máximos y mínimos de $U$.

**Pauta**

a) La función ingreso es

$$I(x)=x\cdot p(x)=600x-0{,}05x^2\ \text{(1 pt)}$$

y la función utilidad

$$U(x)=I(x)-C(x)=600x-0{,}05x^2-\left(0{,}000002x^3-0{,}03x^2+400x+80000\right)$$

es decir,

$$U(x)=-0{,}000002x^3-0{,}02x^2+200x-80000\ \text{(2 pt)}$$

b) y c) Los ingresos marginales

$$I'(x)=600-0{,}1x\ \Rightarrow\ I'(1000)=500\ \text{(2 pt)}$$

es decir, por la producción de la unidad 1001 los ingresos se incrementan en 500 dólares. (2 pt)

Los costos marginales

$$C'(x)=0{,}000006x^2-0{,}06x+400\ \Rightarrow\ C'(1000)=346\ \text{(2 pt)}$$

es decir, por la producción de la unidad 1001 los costos se incrementan en 346 dólares. (2 pt)

La utilidad marginal

$$U'(x)=-0{,}000006x^2-0{,}04x+200\ \Rightarrow\ U'(1000)=154\ \text{(2 pt)}$$

por lo tanto, la utilidad se incrementa en 154 dólares por la producción de la unidad 1001. (2 pt)

d) Notemos que por el ítem anterior $U'(x)=0\iff-0{,}000006x^2-0{,}04x+200=0$ (1 pt)

Dónde podemos obtener las raíces de la cuadrática como:

$$x_1=\frac{-(-0.04)+\sqrt{0.0064}}{2(-0.000006)},\qquad x_2=\frac{-(-0.04)-\sqrt{0.0064}}{2(-0.000006)}\ \text{(1 pt)}$$

Donde $x_1<0$ y $x_2>0$, quedándonos sólo con $x_2$. (1 pt)

Luego,

$$U''(x)=-0.000012x-0.04\ \text{(1 pt)}$$

Evaluamos y tenemos que $U''(x_2)=-0.043<0$. Por lo tanto $x_2$ es un máximo. (1 pt)

## P3 · 20 ptos. · asíntotas, aplicaciones de la derivada, reglas de derivación · desarrollo · media

**Enunciado**

Considere la función $f:\mathbb{R}\to\mathbb{R}$ definida por $f(x)=\dfrac{3x^2+1}{x^2+4}$.

a) Dominio e intersecciones con los ejes coordenados.

b) Asíntotas, si existen. Indique las que no existen.

c) Puntos críticos y monotonía.

d) Valores extremos locales (máximos y mínimos).
\ne) Concavidad y puntos de inflexión.

f) Gráfica detallada.

**Pauta**

a) Dada la función $f(x)=\dfrac{3x^2+1}{x^2+4}$, tenemos que su dominio claramente es $\operatorname{Dom}(f)=\mathbb{R}$. (1 pt)

Mientras que las intersecciones con los ejes son:

Para $X$: $f(x)=0\iff\dfrac{3x^2+1}{x^2+4}=0$, lo que nunca ocurre para ningún $x$ real, pues $f(x)$ es una función positiva. (Es la división de dos cuadráticas positivas). (1 pt)

Para $Y$: $f(0)=\dfrac{3\cdot0^2+1}{0^2+4}=\dfrac{1}{4}$. Siendo la anterior la intersección con el eje $Y$. (1 pt)

b) Tenemos

Asíntota vertical: Dado que $\operatorname{Dom}(f)=\mathbb{R}$, observamos que no existe $a\in\mathbb{R}$ tal que:

$$\lim_{x\to a}f(x)=\lim_{x\to a}\frac{3x^2+1}{x^2+4}=\pm\infty.$$

Luego, $f$ no posee asíntotas verticales. (1 pt)

Asíntota horizontal: Se tiene:

$$\lim_{x\to\pm\infty}f(x)=\lim_{x\to\pm\infty}\frac{3x^2+1}{x^2+4}=\lim_{x\to\pm\infty}\frac{3+\frac{1}{x^2}}{1+\frac{4}{x^2}},$$

luego como:

$$\lim_{x\to\pm\infty}\left(3+\frac{1}{x^2}\right)=3\quad\text{y}\quad\lim_{x\to\pm\infty}\left(1+\frac{4}{x^2}\right)=1,$$

De este modo, se concluye que $y=3$ es asíntota horizontal para $f$. (1 pt)

Asíntotas oblicuas: Dado que existe asíntota horizontal, $f$ no posee asíntotas oblicuas. (1 pt)

c) Derivando la función $f$:

$$f'(x)=\frac{(3x^2+1)'\cdot(x^2+4)-(3x^2+1)\cdot(x^2+4)'}{(x^2+4)^2}=\frac{6x\cdot(x^2+4)-(3x^2+1)\cdot2x}{(x^2+4)^2}=\frac{22x}{(x^2+4)^2}.\quad(1)\ \text{(1 pt)}$$

Considerando

$$f'(x)=0\iff\frac{22x}{(x^2+4)^2}=0\iff4x=0\iff x=0.\ \text{(1 pt)}$$

Luego, $x=0$ es punto crítico de $f$. Para decidir si dicho punto encontrado es un máximo o mínimo de $f$ (o tal vez ninguna de las anteriores), analizamos el comportamiento de $f$ mediante la siguiente tabla:

| | $]-\infty,0[$ | $]0,+\infty[$ |
|---|---|---|
| $22x$ | $-$ | $+$ |
| $(x^2+4)^2$ | $+$ | $+$ |
| $f'$ | $-$ | $+$ |
| Monotonía | $\searrow$ | $\nearrow$ |

(1 pt)

De acuerdo a los resultados de la tabla: $f$ es decreciente para $x\in\,]-\infty,0[$. $f$ es creciente para $x\in\,]0,+\infty[$. (2 pt)

De acuerdo a lo obtenido en la tabla y al criterio de la primera derivada $f$ posee un mínimo en el punto $(0,f(0))$. (1 pt)

d) Derivando nuevamente $f$, de acuerdo a (1):

$$f''(x)=\frac{(22x)'\cdot(x^2+4)^2-(22x)\cdot\left[(x^2+4)^2\right]'}{(x^2+4)^4}=\frac{22\left(-3x^2+4\right)}{(x^2+4)^3}.\ \text{(2 pt)}$$

Considerando $f''(x)=0$:

$$\frac{22\left(-3x^2+4\right)}{(x^2+4)^3}=0\iff-3x^2+4=0\iff x=-\frac{2}{\sqrt3}\ \lor\ x=\frac{2}{\sqrt3}.\ \text{(1 pt)}$$

Luego, $x=-\frac{2}{\sqrt3}$ y $x=\frac{2}{\sqrt3}$ son puntos de inflexión de $f$. (1 pt)

Analizando la concavidad de la función:

| | $]-\infty,-\frac{2}{\sqrt3}[$ | $]-\frac{2}{\sqrt3},\frac{2}{\sqrt3}[$ | $]\frac{2}{\sqrt3},+\infty[$ |
|---|---|---|---|
| $\frac{2}{\sqrt3}-x$ | $+$ | $+$ | $-$ |
| $\frac{2}{\sqrt3}+x$ | $-$ | $+$ | $+$ |
| $(x^2+4)^3$ | $+$ | $+$ | $+$ |
| $f''$ | $-$ | $+$ | $-$ |
| Concavidad | $\cap$ | $\cup$ | $\cap$ |

(1 pt)

De acuerdo a lo obtenido en la tabla: $f$ es convexa para $x\in\,]-\frac{2}{\sqrt3},\frac{2}{\sqrt3}[$. $f$ es cóncava para $x\in\,]-\infty,-\frac{2}{\sqrt3}[$ y para $x\in\,]\frac{2}{\sqrt3},+\infty{[}$.

Es decir, en los puntos $\left(-\frac{\sqrt3}{3},f\left(-\frac{2}{\sqrt3}\right)\right)$ y $\left(\frac{2}{\sqrt3},f\left(\frac{\sqrt3}{3}\right)\right)$ hay cambios en la concavidad de la función. (1 pt)
\ne) Esboce el gráfico de la función.

Teniendo en cuenta el análisis anterior, esbozaremos la gráfica de $f$: [gráfico no transcribible; ver PDF] (2 pt)
