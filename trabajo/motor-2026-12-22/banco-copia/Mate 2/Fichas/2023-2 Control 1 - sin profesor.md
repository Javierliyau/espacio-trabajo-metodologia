---
id: mate-2/2023-2-control-1-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Control 1 2023-2
temas: identidades trigonométricas, límites algebraicos, racionalización, límites laterales, límites trigonométricos
fuentes: Mate 2/Originales/2023-2 Control 1 - sin profesor [ambos].md
---
# Control 1 · Mate 2 · 2023-2 · profesor ?

> Control de Matemáticas II compuesto por 3 preguntas prácticas de 20 puntos cada una (total 60 puntos, 80 minutos). Evalúa demostración de identidades trigonométricas, cálculo de límites indeterminados con racionalización y límites trigonométricos laterales para determinar la existencia del límite.

**Por confirmar:** En la pauta de la P3, la variable 'm' del enunciado fue cambiada por 'n' a lo largo de la solución.

## P1 · 20 ptos. · identidades trigonométricas · demostracion · baja

**Enunciado**

Utilizando identidades trigonométricas pruebe que

$$\bigl(\sec(\alpha)-\tan(\alpha)\bigr)^2=\frac{1-\operatorname{sen}(\alpha)}{1+\operatorname{sen}(\alpha)}$$

**Pauta**

Tenemos

$$\bigl(\sec(\alpha)-\tan(\alpha)\bigr)^2=\sec^2(\alpha)-2\sec(\alpha)\tan(\alpha)+\tan^2(\alpha)\ \text{(3 pt)}$$
$$=\frac{1}{\cos^2(\alpha)}-\frac{2\operatorname{sen}(\alpha)}{\cos^2(\alpha)}+\frac{\operatorname{sen}^2(\alpha)}{\cos^2(\alpha)}\ \text{(3 pt)}$$
$$=\frac{1-2\operatorname{sen}(\alpha)+\operatorname{sen}^2(\alpha)}{\cos^2(\alpha)}\ \text{(3 pt)}$$
$$=\frac{\bigl(1-\operatorname{sen}(\alpha)\bigr)^2}{1-\operatorname{sen}^2(\alpha)}\ \text{(3 pt)}$$
$$=\frac{\bigl(1-\operatorname{sen}(\alpha)\bigr)\bigl(1-\operatorname{sen}(\alpha)\bigr)}{\bigl(1-\operatorname{sen}(\alpha)\bigr)\bigl(1+\operatorname{sen}(\alpha)\bigr)}\ \text{(3 pt)}$$
$$=\frac{1-\operatorname{sen}(\alpha)}{1+\operatorname{sen}(\alpha)}\ \text{(4 pt)}$$

## P2 · 20 ptos. · límites algebraicos, racionalización · calculo · media

**Enunciado**

Calcular

$$\lim_{x\to a}\frac{\sqrt{x-b}-\sqrt{a-b}}{x^2-a^2}$$

**Pauta**

En primer lugar si evaluamos:

$$\lim_{x\to a}\frac{\sqrt{x-b}-\sqrt{a-b}}{x^2-a^2}=\frac{\sqrt{a-b}-\sqrt{a-b}}{a^2-a^2}=\frac{0}{0}\ \text{(2 pt)}$$

Entonces, resolvemos el límite:

$$\lim_{x\to a}\frac{\sqrt{x-b}-\sqrt{a-b}}{x^2-a^2}=\lim_{x\to a}\frac{\sqrt{x-b}-\sqrt{a-b}}{x^2-a^2}\cdot\frac{\sqrt{x-b}+\sqrt{a-b}}{\sqrt{x-b}+\sqrt{a-b}}\ \text{(3 pt)}$$
$$=\lim_{x\to a}\frac{(x-b)-(a-b)}{(x-a)(x+a)\left(\sqrt{x-b}+\sqrt{a-b}\right)}\ \text{(3 pt)}$$
$$=\lim_{x\to a}\frac{(x-a)}{(x-a)(x+a)\left(\sqrt{x-b}+\sqrt{a-b}\right)}\ \text{(4 pt)}$$
$$=\frac{1}{2a\cdot\left(\sqrt{a-b}+\sqrt{a-b}\right)}\ \text{(4 pt)}$$
$$=\frac{1}{2a\cdot2\sqrt{a-b}}\ \text{(2 pt)}$$
$$=\frac{1}{4a\sqrt{a-b}}\ \text{(2 pt)}$$

## P3 · 20 ptos. · límites laterales, límites trigonométricos · calculo · media

**Enunciado**

Dada la función

$$f(x)=\begin{cases}\dfrac{\operatorname{sen}(10x)-\operatorname{sen}(mx)}{x}, & \text{si } x<0\\[2mm] \dfrac{2x^2+7}{2}, & \text{si } x\ge0\end{cases}$$

Determine el valor de $m\in\mathbb{R}$, si existe, para que $\lim_{x\to0}f$ exista.

**Pauta**

Sabemos que para que el límite de $f$ exista en $x=0$, necesitamos que sus límites laterales existan y sean iguales. (3 pt)

Así, calculamos los límites laterales.

Tenemos $\lim_{x\to0^+}\dfrac{2x^2+7}{2}=\dfrac{7}{2}$. (3 pt)

Notamos que $\lim_{x\to0^-}\dfrac{\operatorname{sen}(10x)-\operatorname{sen}(nx)}{x}=\dfrac{0}{0}$ (2 pt), resolvemos el límite:

$$\lim_{x\to0^-}\frac{\operatorname{sen}(10x)-\operatorname{sen}(nx)}{x}=\lim_{x\to0^-}\left(\frac{\operatorname{sen}(10x)}{x}-\frac{\operatorname{sen}(nx)}{x}\right)=\lim_{x\to0^-}\left(\frac{\operatorname{sen}(10x)}{x}\cdot\frac{10}{10}-\frac{\operatorname{sen}(nx)}{x}\cdot\frac{n}{n}\right)\ \text{(3 pt)}$$
$$=\lim_{x\to0^-}\left(10\cdot\frac{\operatorname{sen}(10x)}{10x}-n\cdot\frac{\operatorname{sen}(nx)}{nx}\right)\ \text{(3 pt)}$$
$$=10-n\ \text{(2 pt)}$$

Luego

$$\frac{7}{2}=10-n\iff n=\frac{13}{2}\ \text{(2 pt)}$$

Por lo tanto, para que el límite de $f$ exista, basta con que $n=\dfrac{13}{2}$. (2 pt)
