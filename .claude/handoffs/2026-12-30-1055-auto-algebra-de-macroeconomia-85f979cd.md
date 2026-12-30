---
tema: algebra-de-macroeconomia
fecha: 2026-12-30 10:55
resumen: (auto, fin de sesion) ultimo pedido: pero en latex en el echat
---
Handoff automatico de la sesion `85f979cd-ab82-4c5c-9cbb-19e55bd1f31e` («Álgebra de macroeconomía»), 7 llamadas, contexto final 60.7k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- vamos a tener nuestra clase d emacro online anda aca mostrandome el algebra
- pero en latex en el echat

## Archivos creados o editados (leer primero los relevantes, por rango)
- (ninguno)

## Ultima respuesta de Claude (recortada)

## 1. Problema del hogar
Control: $c$. Estado: $b$. Supuesto: $\rho > n$.

$$\max_{c}\int_0^\infty e^{-(\rho-n)t}\,\frac{c^{1-\theta}-1}{1-\theta}\,dt \quad \text{s.a.} \quad \dot b = w + rb - c - nb$$

## 2. Hamiltoniano

$$H = e^{-(\rho-n)t}\,\frac{c^{1-\theta}-1}{1-\theta} + \nu\,(w + rb - c - nb)$$

## 3. Condiciones de primer orden

$$\frac{\partial H}{\partial c}=0 \;\Rightarrow\; e^{-(\rho-n)t}\,c^{-\theta} = \nu \tag{i}$$

$$\frac{\partial H}{\partial b}=-\dot\nu \;\Rightarrow\; \dot\nu = -\nu\,(r-n) \tag{ii}$$

$$\lim_{t\to\infty}\nu_t b_t = 0 \quad \text{(transversalidad)}$$

## 4. Ecuación de Euler

Logaritmo de (i):

$$-(\rho-n)t - \theta\ln c = \ln\nu$$

Derivar respecto a $t$:

$$-(\rho-n) - \theta\,\frac{\dot c}{c} = \frac{\dot\nu}{\nu}$$

Reemplazar (ii), donde se cancela $n$:

$$-(\rho-n) - \theta\,\frac{\dot c}{c} = -(r-n) \;\Rightarrow\; \boxed{\frac{\dot c}{c} = \frac{1}{\theta}\,(r-\rho)}$$

## 5. Firmas

$$f'(k) = r+\delta \qquad\qquad w = f(k) - k f'(k)$$

## 6. Cierre con $b = k$

$$\dot k = \underbrace{f(k) - k f'(k)}_{w} + \underbrace{[f'(k)-\delta]}_{r}\,k - c - nk$$

Se cancela $k f'(k)$:

$$\boxed{\dot k = f(k) - c - (n+\delta)k} \qquad \boxed{\frac{\dot c}{c} = \frac{1}{\theta}\,\big(f'(k)-\delta-\rho\big)}$$

## 7. Estado estacionario

$$\dot c = 0 \Rightarrow f'(k^*) = \rho+\delta \qquad\quad \dot k = 0 \Rightarrow c^* = f(k^*) - (n+\delta)k^*$$

$$f'(k_{oro}) = n+\delta, \quad \rho>n \;\Rightarrow\; k^* < k_{oro}$$

Con $f(k)=k^\alpha$:

$$k^*
