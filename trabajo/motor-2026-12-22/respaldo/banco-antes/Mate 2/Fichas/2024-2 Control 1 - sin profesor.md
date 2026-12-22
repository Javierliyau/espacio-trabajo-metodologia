---
id: mate-2/2024-2-control-1-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Control 1 2024-2
temas: límites algebraicos, continuidad, límites laterales, teorema del valor medio
fuentes: Mate 2/Originales/2024-2 Control 1 - sin profesor [ambos].md
---
# Control 1 · Mate 2 · 2024-2 · profesor ?

> Control de Matemáticas II que consta de 3 preguntas de desarrollo con un tiempo límite de 80 minutos. Evalúa el cálculo de límites indeterminados del tipo e, análisis de continuidad por tramos para determinar constantes y la demostración de existencia de raíces mediante el teorema de Bolzano/valor medio.

## P1 · 20 ptos. · límites algebraicos · calculo · media

**Enunciado**

Calcular, si es que existe, el siguiente límite:

$$\lim_{x\to+\infty}\left(\frac{3x^2+x-1}{3x^2-2}\right)^{2x+1}$$

**Pauta**

Se trabaja algebraicamente la expresión:

$$\lim_{x\to+\infty}\left(\frac{3x^2+x-1}{3x^2-2}\right)^{2x+1}=\lim_{x\to+\infty}\left(\frac{3x^2-2+2+x-1}{3x^2-2}\right)^{2x+1}=\lim_{x\to+\infty}\left(1+\frac{x+1}{3x^2-2}\right)^{2x+1}=\lim_{x\to+\infty}\left(1+\frac{1}{\frac{3x^2-2}{x+1}}\right)^{2x+1}.$$

Se nota que $\lim_{x\to+\infty}\frac{3x^2-2}{x+1}=+\infty$, así que se necesita que esta misma expresión aparezca en el exponente:

$$\lim_{x\to+\infty}\left[\left(1+\frac{1}{\frac{3x^2-2}{x+1}}\right)^{\frac{3x^2-2}{x+1}}\right]^{\frac{x+1}{3x^2-2}(2x+1)}=\lim_{x\to+\infty}\left[\left(1+\frac{1}{\frac{3x^2-2}{x+1}}\right)^{\frac{3x^2-2}{x+1}}\right]^{\frac{2x^2+2x+x+1}{3x^2-2}}.$$

Basado en lo anterior y considerando que

$$\lim_{x\to+\infty}\left(1+\frac{1}{\frac{3x^2-2}{x+1}}\right)^{\frac{3x^2-2}{x+1}}=e,\qquad \lim_{x\to+\infty}\frac{2x^2+2x+x+1}{3x^2-2}=\frac{2}{3},$$

se concluye que

$$\lim_{x\to+\infty}\left(\frac{3x^2+x-1}{3x^2-2}\right)^{2x+1}=e^{2/3}.$$

## P2 · 20 ptos. · continuidad, límites laterales, límites algebraicos · calculo · media

**Enunciado**

Determine el valor de las constantes $A, B\in\mathbb{R}$, si existen, de modo que la función $f$ sea continua en todo $\mathbb{R}$. Donde $f$ está definida por

$$f(x)=\begin{cases}3+\operatorname{sen}\left(\dfrac{\pi}{1-x}\right) & \text{si } x<-1\\[2mm] Ax+B & \text{si } -1\le x\le 1\\[2mm] \dfrac{3x^2-2x-1}{x^2-1} & \text{si } x>1\end{cases}$$

**Pauta**

Para $x=-1$:

1) $f(-1)=A(-1)+B=-A+B$.

2) $\lim_{x\to-1^-}\left(3+\operatorname{sen}\frac{\pi}{1-x}\right)=4$; $\lim_{x\to-1^+}(Ax+B)=-A+B$.

3) La función $f$ será continua en $x=-1$ si $\lim_{x\to-1^-}f(x)=\lim_{x\to-1^+}f(x)=f(-1)$, es decir, $-A+B=4$.

Para $x=1$:

1) $f(1)=A(1)+B=A+B$.

2) $\lim_{x\to1^+}f(x)=\lim_{x\to1^+}\frac{3x^2-2x-1}{x^2-1}=\lim_{x\to1^+}\frac{(x-1)(3x+1)}{(x-1)(x+1)}=2$; $\lim_{x\to1^-}(Ax+B)=A+B$.

3) La función $f$ será continua en $x=1$ si $\lim_{x\to1^-}f(x)=\lim_{x\to1^+}f(x)=f(1)$. Es decir, $A+B=2$.

Uniendo ambas ecuaciones:

$$-A+B=4,\qquad A+B=2.$$

Resolviendo el sistema se llega a que $f$ es continua en $x=-1$ y $x=1$ si $A=-1$ y $B=3$.

## P3 · 20 ptos. · teorema del valor medio, continuidad · demostracion · media

**Enunciado**

Demuestre que la ecuación

$$\operatorname{sen}\left(\frac{\pi}{2}x\right)+\pi-\frac{7}{2}=0$$

tiene al menos una raíz real en el intervalo $(0,1)$.

**Pauta**

Sea $f$ la función definida por $f(x)=\operatorname{sen}\left(\frac{\pi}{2}x\right)+\pi-\frac{7}{2}$. Dado que la función es continua en el intervalo $(0,1)$, se tiene que

$$f(0)=\operatorname{sen}(0)+\pi-\frac{7}{2}=\pi-\frac{7}{2},$$

es decir, $f(0)<0$. Además,

$$f(1)=\operatorname{sen}\frac{\pi}{2}+\pi-\frac{7}{2}=1+\pi-\frac{7}{2}=\pi-\frac{5}{2},$$

es decir, $f(1)>0$. Por lo tanto, como $f(0)\cdot f(1)<0$, existe al menos un valor $c\in(0,1)$ tal que $f(c)=0$.
