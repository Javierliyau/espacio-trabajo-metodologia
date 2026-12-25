# Tarjetas · Microeconomía II

ramo: Microeconomía II
prueba: PEP 2

Fuentes: láminas 06 (oligopolio, cártel y colusión), estilo de Mundaca (comentes de 5 puntos con V/F y mecanismo; matemático con incisos), lista de errores de la PEP 1. Los números son propios y están recalculados por código (25-12).
Alcance confirmado: oligopolio hasta lo visto el jue 7-01. MI09 (información asimétrica) queda al final: entra solo si se alcanza a ver.

## MI01 · Cuatro mercados, una demanda · cuenta · 10 pts

### Pregunta
P = 120 − Q; dos empresas con CMg = 30 y sin costos fijos. Calcula precio, cantidad total y ganancia por empresa en: a) cártel, b) Cournot, c) Stackelberg (1 lidera), d) Bertrand. e) Ordena las cantidades y explica el orden en una línea.

### Pauta
- (2) a) IMg = 120 − 2Q = 30 ⇒ Q = 45, P = 75; q = 22,5 y π = 1.012,5 cada una.
- (3) b) Reacción q₁ = (90 − q₂)/2 ⇒ q = 30 cada una, Q = 60, P = 60, π = 900 cada una.
- (3) c) La líder maximiza con la reacción de la otra adentro: q₁ = 45, q₂ = 22,5, Q = 67,5, P = 52,5; π₁ = 1.012,5 y π₂ = 506,25.
- (1) d) P = CMg = 30, Q = 90, π = 0.
- (1) e) Cártel 45 < Cournot 60 < Stackelberg 67,5 < Bertrand 90: mientras más se compite, más cantidad y menos precio.

### Error típico
En Stackelberg, derivar la ganancia de la líder **antes** de meter la reacción de la seguidora: eso devuelve Cournot.

## MI02 · ¿Se sostiene el cártel? · cuenta · 10 pts

### Pregunta
Mismo mercado: P = 120 − Q, CMg = 30, dos empresas. Se repite sin fin y el castigo es volver a Cournot para siempre. a) Ganancia de cumplir (πᵐ), de la desviación (πᵈ) y del castigo (πᶜ). b) ¿Para qué tasas de interés r se sostiene? c) ¿Qué harías si r = 10 %?

### Pauta
- (2) a) πᵐ = 1.012,5 y πᶜ = 900.
- (3) Desvío: la otra produce 22,5 ⇒ q = (90 − 22,5)/2 = 33,75; P = 63,75; πᵈ = 33,75² = 1.139,06.
- (3) b) Ganancia de hoy ≤ pérdida futura: πᵈ − πᵐ ≤ (πᵐ − πᶜ)/r ⇒ r ≤ 112,5/126,56 = 0,889.
- (1) c) 10 % < 88,9 % ⇒ se sostiene.
- (1) Frase: el castigo **reduce** el incentivo a desviarse, porque la pérdida de todos los períodos siguientes pesa más que el premio de una vez.

### Error típico
Calcular el desvío con la otra empresa en Cournot (30). Quien se desvía enfrenta a la otra **cumpliendo** (22,5).

## MI03 · Cártel con costos distintos · cuenta · 8 pts

### Pregunta
P = 100 − Q; C₁ = q₁² y C₂ = 2q₂². Forman un cártel. a) Condición de reparto. b) q₁, q₂, P. c) Ganancia de cada una. d) ¿Por qué el cártel puede romperse aunque el total sea máximo?

### Pauta
- (2) a) CMg₁ = CMg₂ = IMg ⇒ 2q₁ = 4q₂ = 100 − 2Q.
- (2) b) q₁ = 2q₂ y Q = 3q₂ ⇒ 4q₂ = 100 − 6q₂ ⇒ q₂ = 10, q₁ = 20, Q = 30, P = 70.
- (2) c) π₁ = 1.400 − 400 = 1.000; π₂ = 700 − 200 = 500.
- (2) d) Con P = 70 y CMg = 40, cada una gana si produce un poco más: hay incentivo a desviarse, y la 2 además recibe la mitad que la 1.

### Error típico
Repartir por mitades. Se reparte igualando costos marginales, no cantidades.

## MI04 · Bertrand no siempre da cero · comente · 5 pts

### Pregunta
Comente: «Dos empresas bastan para que el precio sea igual al costo marginal; por eso un duopolio nunca es un problema para la autoridad de competencia».

### Pauta
- (1) Falso (o incierto, bien fundado): vale solo en Bertrand con supuestos fuertes.
- (2) Los supuestos: producto homogéneo, costos iguales, capacidad ilimitada y una sola vez. Ahí bajar un peso se lleva todo el mercado, hasta P = CMg.
- (1) Si se rompe uno (diferenciación, capacidad o repetición) queda P > CMg. En Cournot con dos también.
- (1) Número o caso: con P = 120 − Q y CMg = 30, Cournot deja P = 60, el doble del costo.

### Error típico
Responder «Verdadero» por reconocer Bertrand en la primera mitad. Primero se busca el caso que lo hace falso.

## MI05 · Colusión con final conocido · comente · 5 pts

### Pregunta
Comente: «Dos empresas que se van a enfrentar exactamente 10 veces pueden sostener el cártel, porque el que se desvía será castigado en las rondas siguientes».

### Pauta
- (1) Falso.
- (2) Inducción hacia atrás: en la ronda 10 no hay futuro que perder ⇒ las dos se desvían. En la 9 ya se sabe que en la 10 no se coopera ⇒ también se desvían, y así hasta la 1.
- (1) El castigo no es creíble como amenaza **adicional**: se iba a competir igual.
- (1) Se necesita horizonte infinito o final incierto, y r baja: r ≤ (πᵐ − πᶜ)/(πᵈ − πᵐ).

### Error típico
Llamar «cooperar» a desviarse. En el cártel, cooperar es cumplir la cuota.

## MI06 · Margen y participación en Cournot · comente · 6 pts

### Pregunta
a) Muestra que en Cournot (P − CMg_i)/P = s_i/|ε|. b) Compruébalo con P = 120 − Q y CMg = 30 para dos empresas. c) ¿Qué pasa con el margen si entran más empresas iguales?

### Pauta
- (2) a) CPO: P + P'(Q)·q_i = CMg_i ⇒ (P − CMg_i)/P = −P'·q_i/P = (q_i/Q)·(1/|ε|).
- (1) b) P = 60, Q = 60: |ε| = P/Q = 1 y s = 0,5.
- (1) Lerner = (60 − 30)/60 = 0,5 = 0,5/1. Se cumple.
- (2) c) s = 1/n baja ⇒ el margen baja; con n muy grande P → CMg.

### Error típico
Dar el precio sin cerrar con Lerner y la elasticidad (error 9 de la PEP 1): son puntos regalados.

## MI07 · Cournot con costos distintos · cuenta · 7 pts

### Pregunta
P = 100 − Q; CMg₁ = 20 y CMg₂ = 30. a) Funciones de reacción. b) Equilibrio: cantidades, precio y ganancias. c) Dibuja las reacciones y muestra qué pasa si CMg₁ baja a 10.

### Pauta
- (2) a) q₁ = (80 − q₂)/2 y q₂ = (70 − q₁)/2.
- (2) b) q₁ = 30, q₂ = 20, Q = 50, P = 50.
- (1) π₁ = 30·30 = 900 y π₂ = 20·20 = 400.
- (2) c) Ejes q₁ y q₂, curvas con nombre, equilibrio marcado; la reacción de la 1 se desplaza hacia afuera ⇒ q₁ sube y q₂ baja.

### Error típico
Copiar «q₁ = q₂» del caso simétrico. Con costos distintos hay que resolver el sistema.

## MI08 · Ventaja del que mueve primero · comente · 5 pts

### Pregunta
Comente: «En Stackelberg la líder gana más que en Cournot porque tiene menores costos; si ambas tienen el mismo costo, el orden no importa».

### Pauta
- (1) Falso.
- (2) La ventaja viene del **compromiso**: produce mucho antes de que la otra decida, y a la otra, al ver esa cantidad, le conviene producir menos.
- (1) Número, con costos iguales (P = 120 − Q, CMg = 30): líder 1.012,5 > Cournot 900 > seguidora 506,25.
- (1) Condición: la cantidad debe ser visible e irreversible; si se pudiera cambiar después, se vuelve a Cournot.

### Error típico
Decir «porque elige primero» y parar ahí. Falta por qué elegir primero sirve: la otra reacciona.

## MI09 · Selección adversa · cuenta · 8 pts

### Pregunta
Autos usados: el dueño de uno bueno lo vende desde 100; el de uno malo, desde 40. El comprador valora 120 el bueno y 50 el malo, y no los distingue. La mitad son buenos. a) ¿Cuánto paga como máximo un comprador neutral al riesgo? b) ¿Qué se transa? c) ¿Por qué es ineficiente? d) ¿Desde qué proporción de buenos se transan todos?

### Pauta
- (2) a) 0,5·120 + 0,5·50 = 85.
- (2) b) 85 < 100 ⇒ los buenos se retiran; el comprador lo sabe y paga a lo más 50 ⇒ solo se transan los malos, entre 40 y 50.
- (2) c) Los buenos valen 120 para el comprador y 100 para el dueño: se pierden 20 por auto bueno no vendido. La causa es la información, no el costo.
- (2) d) 120p + 50(1 − p) ≥ 100 ⇒ p ≥ 5/7 = 71,4 %.

### Error típico
Confundirla con riesgo moral. Selección adversa: tipo oculto **antes** del contrato. Riesgo moral: acción oculta **después**.
