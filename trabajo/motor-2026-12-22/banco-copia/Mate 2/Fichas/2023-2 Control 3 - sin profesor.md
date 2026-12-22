---
id: mate-2/2023-2-control-3-sin-profesor
ramo: Mate 2
profesor: ?
evaluacion: Control 3 2023-2
temas: regla de L'Hôpital, límites trigonométricos, aplicaciones de la derivada, linealización, recta tangente, teorema del valor medio
fuentes: Mate 2/Originales/2023-2 Control 3 - sin profesor [ambos].md
---
# Control 3 · Mate 2 · 2023-2 · profesor ?

> Control de cálculo diferencial que evalúa el cálculo de límites mediante la regla de L'Hôpital, aproximación lineal (linealización) y la verificación geométrica/analítica del Teorema del Valor Medio. Consta de 3 preguntas de desarrollo de 20 puntos cada una.

**Por confirmar:** En P1 el enunciado y el segundo paso de L'Hôpital venían reconstruidos a partir de OCR defectuoso en la fuente.; En P3 el gráfico de la pauta no se encuentra transcrito en el archivo original.

## P1 · 20 ptos. · regla de L'Hôpital, límites trigonométricos, aplicaciones de la derivada · calculo · media

**Enunciado**

Utilizando la regla de L'Hôpital, calcule

$$\lim_{x\to0}\frac{\ln(1+x)-\operatorname{sen}(x)}{x\operatorname{sen}(x)}$$

[el OCR del enunciado viene revuelto; reconstruido a partir de la solución]

**Pauta**

Si evaluamos el límite, tenemos una indeterminación $\frac{0}{0}$, es decir, que podemos aplicar L'Hôpital:

$$\lim_{x\to0}\frac{\ln(1+x)-\operatorname{sen}(x)}{x\operatorname{sen}(x)}=\lim_{x\to0}\frac{\frac{d}{dx}\bigl(\ln(1+x)-\operatorname{sen}(x)\bigr)}{\frac{d}{dx}\bigl(x\operatorname{sen}(x)\bigr)}=\lim_{x\to0}\frac{\frac{1}{1+x}-\cos(x)}{\operatorname{sen}(x)+x\cos(x)}$$

$$=\lim_{x\to0}\frac{-\frac{1}{(1+x)^2}+\operatorname{sen}(x)}{\cos(x)+\cos(x)-x\operatorname{sen}(x)}=\frac{-\frac{1}{(1+0)^2}+\operatorname{sen}(0)}{\cos(0)+\cos(0)-0\operatorname{sen}(0)}=-\frac{1}{2}$$

[segundo paso de L'Hôpital reconstruido a partir del OCR; la pauta no lo escribe explícitamente]

Se concluye que

$$\lim_{x\to0}\frac{\ln(1+x)-\operatorname{sen}(x)}{x\operatorname{sen}(x)}=-\frac{1}{2}$$

## P2 · 20 ptos. · linealización, recta tangente, aplicaciones de la derivada · calculo · baja

**Enunciado**

Dada la función $f(x)=\sqrt[3]{3x+8}$, con $x\ge-\dfrac{8}{3}$. Utilice la linealización para estimar el valor de $\sqrt[3]{8{,}3}$.

**Pauta**

Si tomamos $a=0$, se tiene que

$$f(0)=\sqrt[3]{3\cdot0+8}=2$$

la derivada de la función es $f'(x)=\frac{1}{3}(3x+8)^{-2/3}\cdot3=(3x+8)^{-2/3}$.

Al reemplazar $x=0$:

$$f'(0)=(8)^{-2/3}=\frac{1}{4}$$

se obtiene que $f(x)\approx\frac{1}{4}(x-0)+2$, es decir,

$$f(x)\approx\frac{1}{4}x+2$$

al reemplazar por $x=0{,}1$ por lo tanto, el valor aproximado $f(0{,}1)=\sqrt[3]{8{,}3}\approx\frac{1}{4}\cdot0{,}1+2\approx2{,}025$.

## P3 · 20 ptos. · teorema del valor medio, recta tangente, aplicaciones de la derivada · desarrollo · media

**Enunciado**

Sea $f$ la función definida por $f(x)=x^2-6x$, con $x\in\mathbb{R}$. Verificar el Teorema del Valor Medio para la función $f$ en el intervalo $[3,6]$. Elabore un bosquejo de lo obtenido mostrando la gráfica de la función, la recta secante utilizada y la recta tangente.

**Pauta**

Se tiene que

$$f(3)=3^2-6\cdot3=-9,\qquad f(6)=6^2-6\cdot6=0$$

la pendiente de la recta secante es

$$m=\frac{f(6)-f(3)}{6-3}=\frac{0+9}{3}=3$$

la derivada de la función es $f'(x)=2x-6$; para $f'(x)=3$ se obtiene que $2x-6=3$, es decir $x=4{,}5$. Como $c=4{,}5$ pertenece al intervalo $]3,6[$, se verifica el TVM. Su gráfico es: [gráfico no transcribible; ver PDF]
