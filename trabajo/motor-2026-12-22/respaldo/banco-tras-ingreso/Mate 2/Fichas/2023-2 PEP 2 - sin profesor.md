---
id: mate-2/2023-2-pep-2-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: PEP 2 2023-2
temas: regla de L'Hôpital, racionalización, límites algebraicos, aplicaciones de la derivada, asíntotas, reglas de derivación, ganancia marginal
fuentes: Mate 2/Originales/2023-2 PEP 2 - sin profesor [ambos].md
---
# PEP 2 · Mate 2 · 2023-2 · profesor ?

> Segunda prueba parcial compuesta por 3 preguntas de desarrollo de 20 puntos cada una (60 puntos totales), evaluando cálculo de límites con L'Hôpital, estudio completo de una función racional y optimización de utilidad de un monopolista.

## P1 · 20 ptos. · regla de L'Hôpital, racionalización, límites algebraicos · calculo · media

**Enunciado**

Utilizando la regla de l'Hôpital, calcule el siguiente límite

$$\lim_{x\to+\infty}\left(x-\sqrt{x^2-x}\right)$$

**Pauta**

Primero notemos que el límite es de la forma $\infty-\infty$, entonces no podemos usar la regla de l'Hôpital, tendremos que arreglar la función,

$$\lim_{x\to+\infty}\left(x-\sqrt{x^2-x}\right)=\lim_{x\to+\infty}\left(x-\sqrt{x^2-x}\right)\cdot\frac{x+\sqrt{x^2-x}}{x+\sqrt{x^2-x}}=\lim_{x\to+\infty}\frac{x^2-x^2+x}{x+\sqrt{x^2-x}}=\lim_{x\to+\infty}\frac{x}{x+\sqrt{x^2-x}}$$

ahora nuestro límite es de la forma $\frac{\infty}{\infty}$ y podemos aplicar la regla, es decir,

$$\lim_{x\to+\infty}\frac{x}{x+\sqrt{x^2-x}}\overset{l'H}{=}\lim_{x\to+\infty}\frac{(x)'}{\left(x+\sqrt{x^2-x}\right)'}=\lim_{x\to+\infty}\frac{1}{1+\frac{2x-1}{2\sqrt{x^2-x}}}=\lim_{x\to+\infty}\frac{1}{1+\frac{x\left(2-\frac{1}{x}\right)}{2x\sqrt{1-\frac{1}{x}}}}=\frac{1}{1+1}=\frac{1}{2}$$

por lo tanto, se tiene que,

$$\lim_{x\to+\infty}\left(x-\sqrt{x^2-x}\right)=\frac{1}{2}\ \text{(2 pt)}$$

## P2 · 20 ptos. · aplicaciones de la derivada, asíntotas, reglas de derivación · desarrollo · media

**Enunciado**

Considere la función $f(x)=\dfrac{x^2+1}{x^2-4}$. Determine:

a) Dominio e intersección con los ejes.

b) Puntos críticos.

c) Monotonía y valores extremos.

d) Intervalos de concavidad y puntos de inflexión.
\ne) Asíntotas.

f) Bosquejo de la gráfica.

**Pauta**

a) Tenemos $\operatorname{Dom}f:\mathbb{R}-\{-2,2\}$. (1 pt) Mientras que los interceptos:

Si $x=0\Rightarrow y=-\dfrac{1}{4}$. (1 pt)

Si $y=0\Rightarrow\nexists x$. (1 pt)

Solo intersecta a $\left(0,-\dfrac{1}{4}\right)$.

b) Derivamos

$$f'(x)=\frac{2x(x^2-4)-(x^2+1)(2x)}{(x^2-4)^2}$$
$$f'(x)=\frac{2x\left[(x^2-4)-(x^2+1)\right]}{(x^2-4)^2}$$
$$f'(x)=\frac{2x\cdot(-5)}{(x^2-4)^2}=\frac{-10x}{(x^2-4)^2}\ \text{(2 pt)}$$

Utilizando el teorema de Fermat

$$\frac{-10x}{(x^2-4)^2}=0\Rightarrow x=0\ \text{(1 pt)}$$

Así, los puntos críticos son $x=\{-2,0,2\}$. (1 pt)

c) Hacemos la tabla de signo con la primera derivada

| Factor | $]-\infty,-2[$ | $]-2,0[$ | $]0,2[$ | $]2,+\infty[$ |
|---|---|---|---|---|
| $-10x$ | $+$ | $+$ | $-$ | $-$ |
| $(x^2-4)^2$ | $+$ | $+$ | $+$ | $+$ |
| $f'(x)$ | $+$ | $+$ | $-$ | $-$ |

(2 pt)

De esta manera

$f$ es creciente cuando $x\in\,]-\infty,-2[\,\cup\,]-2,0]$. (1 pt)

$f$ es creciente cuando $x\in\,]0,2[\,\cup\,]2,+\infty[$. (1 pt)

d) Derivamos nuevamente

$$f'(x)=\frac{-10x}{(x^2-4)^2}\iff f''=\frac{-10(x^2-4)^2+10x\cdot2(x^2-4)\cdot2x}{(x^2-4)^4}$$
$$\iff f''(x)=\frac{-10(x^2-4)\left[(x^2-4)-4x^2\right]}{(x^2-4)^4}$$
$$\iff f''(x)=\frac{-10\left(-3x^2-4\right)}{(x^2-4)^3}$$
$$\iff f''(x)=\frac{10\left(3x^2+4\right)}{(x^2-4)^3}\ \text{(1 pt)}$$

Igualamos a cero

$$f''(x)=\frac{10\left(3x^2+4\right)}{(x^2-4)^3}=0$$

Resultando que la función no tiene puntos de inflexión con su segunda derivada. Generamos la tabla de signo

| Factor | $]-\infty,-2[$ | $]-2,2[$ | $]2,+\infty[$ |
|---|---|---|---|
| $10(3x^2+4)$ | $+$ | $+$ | $+$ |
| $(x^2-4)^3$ | $+$ | $-$ | $+$ |
| $f''(x)$ | $+$ | $-$ | $+$ |

(2 pt)

Luego

$f$ es convexa cuando $x\in\,]-\infty,-2[\,\cup\,]2,+\infty[$. (1 pt)

$f$ es cóncava cuando $x\in\,]-2,2[$. (1 pt)
\ne) Asíntotas verticales:

$$\lim_{x\to2^\pm}\frac{x^2+1}{x^2-4}=\pm\infty$$
$$\lim_{x\to-2^\pm}\frac{x^2+1}{x^2-4}=\pm\infty$$

Por lo tanto $x=\pm2$ es asíntota vertical. (1 pt)

Asíntota horizontal:

$$\lim_{x\to\infty}\frac{x^2+1}{x^2-4}=1$$

Así $y=1$ es una asíntota horizontal. (1 pt)

f) Bosquejo: [gráfico no transcribible; ver PDF] (2 pt)

## P3 · 20 ptos. · aplicaciones de la derivada, ganancia marginal · desarrollo · media

**Enunciado**

Para el producto de un monopolista, la función de demanda y la función costo promedio, son respectivamente

$$p(q)=\frac{40}{\sqrt{q}},\qquad c(q)=\frac{1}{3}-\frac{2000}{q}$$

donde $q$ es la cantidad del producto en unidades.

a) Encuentre la producción que maximiza la utilidad.

b) ¿Cuál es la utilidad máxima?

c) Determine el precio que maximiza la utilidad.

**Pauta**

Sabemos que $I(q)=p(q)\cdot q$ y $C(q)=c(q)\cdot q$, entonces tenemos que

$$U(q)=I(q)-C(q)$$
$$U(q)=\frac{40}{\sqrt{q}}\cdot q-\left(\frac{1}{3}-\frac{2000}{q}\right)\cdot q$$
$$U(q)=40q^{1/2}-\frac{1}{3}q+2000$$

a) 
$$U'(q)=\frac{20}{\sqrt{q}}-\frac{1}{3}$$

ahora calculamos el punto crítico,

$$\frac{20}{\sqrt{q}}-\frac{1}{3}=0$$
$$\frac{20}{\sqrt{q}}=\frac{1}{3}$$
$$60=\sqrt{q}$$
$$3600=q$$

ahora para saber si es máximo o mínimo, haremos el criterio de la segunda derivada, es decir,

$$U''(q)=-\frac{10}{\sqrt{q^3}}$$
$$U''(3600)=-\frac{10}{\sqrt{3600^3}}<0$$

entonces $q=3600$ es un máximo relativo.

La producción que maximiza la utilidad es de 3600 unidades.

b) La utilidad máxima es

$$U(3600)=40\sqrt{3600}-\frac{1}{3}(3600)+2000=3200$$

La utilidad máxima es de \$3200.

c) El precio que maximiza la utilidad es cuando $q=3600$, es decir,

$$p(3600)=\frac{40}{\sqrt{3600}}=\frac{4}{6}=0{,}66$$

el precio que maximiza es \$0,66.
