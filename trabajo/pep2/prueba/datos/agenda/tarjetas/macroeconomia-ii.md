# Tarjetas · Macroeconomía II

ramo: Macroeconomía II
prueba: PEP 2

Fuentes: Control 3 (23-12), láminas «El modelo schumpeteriano», JV caps. 5 y 6, lista de errores de la PEP 1 (ítems 2-4 y 7-11). Notación de Droller. Los números son propios y están recalculados por código (25-12).
Falta: lo que se vea entre el 28-12 y el 6-01. Después de cada clase se agregan 1 o 2 tarjetas al final.

## MA01 · Precio del monopolista intermedio · cuenta · 7 pts

### Pregunta
En un país en desarrollo, Y = L^(1−α)·∫₀ʰ x_j^α dj. Cada bien intermedio lo produce un monopolista que transforma 1 unidad de capital (cuesta r) en 1 unidad de x_j.
a) Obtén la demanda inversa p_j. b) Plantea el problema del monopolista y demuestra el precio. c) Con α = 1/3 y r = 0,06, calcula p e interpreta el margen.

### Pauta
- (2) a) CPO del bien final respecto de x_j: p_j = α·L^(1−α)·x_j^(α−1).
- (1) b) max p_j(x_j)·x_j − r·x_j.
- (2) CPO: p'x + p = r ⇒ p(1 + p'x/p) = r; la elasticidad de la demanda inversa es α − 1 ⇒ p·α = r ⇒ p = r/α.
- (1) c) p = 0,06/(1/3) = 0,18.
- (1) El precio es 3 veces el costo marginal; ese margen financia la patente (sin él nadie inventaría). No depende de j.

### Error típico
Escribir p = r/α de memoria. La PEP pide «demuestre»: sin la CPO y la elasticidad α − 1 se pierden 3 de 7 puntos.

## MA02 · Nivel frente a tasa · grafico · 6 pts

### Pregunta
Economía de Solow con tecnología, en su senda de crecimiento balanceado: α = 1/3, n = 0,01, g = 0,02, δ = 0,05. La tasa de ahorro sube para siempre de 0,20 a 0,30.
a) ¿Cambia la tasa de crecimiento de largo plazo de y? b) ¿En qué porcentaje cambia el nivel de y? c) Dibuja log y contra el tiempo.

### Pauta
- (1) a) No: en la senda balanceada y crece a g = 2 % antes y después.
- (1) Durante la transición sí crece más rápido que g, a una tasa cada vez menor.
- (2) b) ỹ* = (s/(n+g+δ))^(α/(1−α)); razón = (0,30/0,20)^(1/2) = 1,2247 ⇒ el nivel sube 22,5 %.
- (2) c) Ejes con nombre, dos rectas paralelas de pendiente g y una curva que pasa de la baja a la alta, con el momento del cambio marcado.

### Error típico
Mezclar nivel y tasa (error 4 de la PEP 1). Frase para cerrar: «s cambia el nivel; la tasa de largo plazo es g».

## MA03 · Muestre Y = (hL)^(1−α)K^α · demostracion · 6 pts

### Pregunta
Parte de Y = L^(1−α)·∫₀ʰ x_j^α dj. Muestra, paso a paso, que en equilibrio Y = (hL)^(1−α)·K^α. Di en una línea qué papel cumple h.

### Pauta
- (1) Simetría: mismo precio y mismo costo ⇒ x_j = x para todo j.
- (2) x^α sale de la integral: Y = L^(1−α)·x^α·∫₀ʰ dj = L^(1−α)·h·x^α.
- (1) Capital: K = h·x ⇒ x = K/h.
- (1) Reemplazar: Y = L^(1−α)·h·(K/h)^α = (hL)^(1−α)·K^α.
- (1) h aumenta la productividad del trabajo, igual que A en Solow.

### Error típico
Quedarse en blanco ante el «muestre» (error 8). La receta es siempre la misma: simetría → integral → K → reemplazar.

## MA04 · Arbitraje y valor de la patente · demostracion · 7 pts

### Pregunta
a) Escribe la ecuación de arbitraje de la patente y di qué es cada término. b) ¿Qué pasa si el lado izquierdo es menor que el derecho? c) Demuestra que en la senda balanceada P_A = π/(r − n), justificando la tasa a la que crece P_A.

### Pauta
- (2) a) r·P_A = π + Ṗ_A: interés que rendiría ese dinero = ganancia monopólica del período + ganancia de capital.
- (1) b) Todos compran patentes ⇒ P_A sube hasta que los retornos se igualan.
- (1) c) Dividir por P_A: r = π/P_A + Ṗ_A/P_A.
- (2) Justificar: r constante ⇒ π/P_A constante ⇒ P_A crece como π. Y π = α(1−α)Y/A crece a (g + n) − g = n.
- (1) r = π/P_A + n ⇒ P_A = π/(r − n).

### Error típico
Poner Ṗ_A/P_A = n sin justificar (error 9). Son 2 de 7 puntos.

## MA05 · Fracción de investigadores en Romer · demostracion · 8 pts

### Pregunta
Con P_A = π/(r − n) y π = α(1−α)Y/A: a) iguala los salarios de los dos sectores y llega a s_R. b) Calcula s_R con α = 1/3, r = 0,06, n = 0,01, g = 0,02. c) ¿Qué pasa con s_R si sube r? ¿Por qué?

### Pauta
- (2) a) w en bienes finales = (1−α)Y/L_Y; w en investigación = P_A·Ȧ/L_A; se igualan porque la gente se mueve al sector que paga más.
- (2) Reemplazar P_A, cancelar (1−α)Y y usar Ȧ/A = g: L_Y/L_A = (r − n)/(αg).
- (1) s_R = 1/(1 + (r − n)/(αg)).
- (1) b) (0,05)/(0,00667) = 7,5 ⇒ s_R = 1/8,5 = 0,118.
- (2) c) Baja: con r más alta las ganancias futuras valen menos hoy ⇒ P_A cae ⇒ investigar paga menos.

### Error típico
Saltarse «Ȧ/A = g» y quedar con A sin cancelar (error 10).

## MA06 · Camino explícito de y(t) · cuenta · 6 pts

### Pregunta
α = 1/2, s = 0,24, n = 0,01, g = 0,02, δ = 0,05, A(0) = 1. a) Escribe y(t) en la senda balanceada, con números. b) Calcula y(10). c) ¿A qué tasa crecen k, y, K, Y?

### Pauta
- (2) a) ỹ* = (0,24/0,08)^(α/(1−α)) = 3^1 = 3.
- (1) y(t) = A(t)·ỹ* = 3·e^(0,02t): A(t) reemplazada, no solo escrita como «A».
- (1) b) y(10) = 3·e^0,2 = 3,664.
- (2) c) k e y al 2 % (= g); K e Y al 3 % (= n + g).

### Error típico
Dejar «y* = A·(…)» sin poner A(0)·e^(gt) ni los números (error 11).

## MA07 · ¿Puede un país atrasado crecer más? · comente · 7 pts

### Pregunta
ḣ = μ·e^(ψu)·A^γ·h^(1−γ), con A en la frontera mundial creciendo a g. a) Obtén h/A en la senda balanceada. b) «Si Chile sube la escolaridad, crecerá para siempre más rápido». Comente. c) Con ψ = 0,1 y γ = 0,5, u sube de 10 a 12 años: ¿cuánto cambia el nivel de y?

### Pauta
- (1) a) ḣ/h = μe^(ψu)(A/h)^γ; para que sea constante, A/h es constante ⇒ ḣ/h = g.
- (2) h/A = (μe^(ψu)/g)^(1/γ).
- (2) b) Falso: la tasa de largo plazo es g, la de la frontera, que el país no controla. Sube el **nivel** (h/A más alto).
- (1) En la transición sí crece más que g, hasta llegar a la senda nueva.
- (1) c) Factor = e^(ψΔu/γ) = e^(0,4) = 1,492 ⇒ y sube 49 %.

### Error típico
Olvidar el exponente 1/γ. Y contestar «Falso» sin nombrar qué sí cambia: el nivel.

## MA08 · Schumpeter: por qué γ no está en g · comente · 6 pts

### Pregunta
«En el modelo schumpeteriano, si cada innovación es el doble de grande (γ se duplica), la economía crece más rápido en el largo plazo». Comente con la ecuación. Después calcula g con λ = 0,75, φ = 0,5 y n = 0,01.

### Pauta
- (1) Falso en la tasa de largo plazo.
- (2) E[Ȧ/A] = γθ·L_A^λ/A^(1−φ); constante en la senda balanceada ⇒ 0 = λn − (1−φ)g ⇒ g = λn/(1−φ). γ no aparece.
- (2) Mecanismo: saltos más grandes elevan A, y con A más alta la próxima innovación es más difícil; los dos efectos se cancelan en la tasa. Sí cambia el **nivel** de A.
- (1) g = 0,75·0,01/0,5 = 1,5 %, igual que en Romer.

### Error típico
Decir «no aparece en la fórmula» y nada más. El punto está en el mecanismo.

## MA09 · Schumpeter: patente con riesgo de reemplazo · cuenta · 8 pts

### Pregunta
α = 1/3, r = 0,06, n = 0,01, γ = 0,2 y probabilidad agregada de innovar μ = 0,1. a) Escribe el arbitraje y explica el término que no está en Romer. b) Obtén P_A en función de π. c) Calcula s_R. d) Romer con los mismos r, n, α y g daría 0,118: ¿por qué aquí es mayor?

### Pauta
- (2) a) rP_A = π + Ṗ_A − μP_A: con probabilidad μ llega otro innovador y la patente pasa a valer cero.
- (2) b) Ṗ_A/P_A = g + n = γμ + n ⇒ P_A = π/(r − n + μ(1−γ)) = π/0,13.
- (2) c) s_R = 1/(1 + (r − n + μ(1−γ))/(αμ)) = 1/(1 + 0,13/0,0333) = 1/4,9 = 0,204.
- (2) d) g = γμ = 0,02 < r − n = 0,05: se descuenta mucho el futuro, así que pesa más conseguir la patente ahora que ser reemplazado después.

### Error típico
Usar Ṗ_A/P_A = n, como en Romer. Aquí una sola empresa se lleva toda la ganancia α(1−α)Y, que crece a g + n.

## MA10 · Efecto de reemplazo de Arrow · breve · 4 pts

### Pregunta
En 4 líneas: ¿por qué, en el modelo schumpeteriano, la innovación la hacen siempre empresas nuevas y no el monopolista que ya está? Da un ejemplo.

### Pauta
- (2) El monopolista actual ya gana π; al innovar reemplaza su propia ganancia, así que solo suma la diferencia. El entrante suma toda la ganancia nueva.
- (1) Por eso el entrante está dispuesto a pagar más por la patente ⇒ siempre nacen empresas (destrucción creativa).
- (1) Ejemplo con el mecanismo dicho (p. ej. Kodak y la fotografía digital: le quitaba ventas a su propia película).

### Error típico
Responder «porque las grandes son lentas». Eso no es el argumento: es el incentivo.
