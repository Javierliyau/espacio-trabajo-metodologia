---
tema: plan-del-dia
fecha: 2026-12-06 12:10
resumen: (auto, fin de sesion) ultimo pedido: pero mas ordenado y paso a paso y mostrando el enunciado
---
Handoff automatico de la sesion `ee904eac-6aeb-4576-8c21-2caaf21b0064` («Plan del día»), 36 llamadas, contexto final 123.1k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- ya haber vamos ordenado que hay que hacer en la c
- haber hace el paso 4
- graficalo
- hay que seguir con la d
- tienes que mostrarmelo tu
- pero mas ordenado y paso a paso y mostrando el enunciado

## Archivos creados o editados (leer primero los relevantes, por rango)
- `trabajo/econometria/2026-12-04-E7.tex`

## Ultima respuesta de Claude (recortada)

# P2 d) · Costo de cada corte

## 📄 Enunciado
> Modelo de riesgo de no pago. Muestra de validación: **2.000 deudores**, de los cuales **500 están en mora** y **1.500 al día**. Positivo = en mora.
>
> | Corte | Sensibilidad | Especificidad |
> |---|---|---|
> | 0,2 | 0,88 | 0,60 |
> | 0,3 | 0,76 | 0,78 |
> | 0,4 | 0,60 | 0,88 |
>
> Cada persona **marcada como riesgosa** recibe un plan de cobranza preventiva que cuesta **$20 mil**. Cada deudor en mora que **no** se marca genera una pérdida de **$200 mil**.
>
> **Calcule el costo total de cada corte. ¿Cuál conviene? ¿Por qué no coincide con Youden?** (3 pts)

---

## Paso 1 · Identificar los datos

| Dato | Valor |
|---|---|
| Morosos (positivos reales) | P = 500 |
| Al día (negativos reales) | N = 1.500 |
| Costo de cada marcado | $20 mil |
| Costo de cada moroso no marcado (FN) | $200 mil |

---

## Paso 2 · Escribir la fórmula del costo
¿A quién se le paga cada cosa?
- **Cobranza:** a **todos** los marcados como riesgosos, o sea VP + FP.
- **Pérdida:** solo a los morosos que **no** se marcaron, o sea FN.

$$
\text{Costo total} = 20\cdot(VP + FP) + 200\cdot FN
$$

---

## Paso 3 · Escribir cómo se pasa de tasas a personas
$$
VP = \text{sens}\cdot 500 \qquad FN = (1-\text{sens})\cdot 500 \qquad FP = (1-\text{esp})\cdot 1.500
$$
> La sensibilidad se aplica a los **500 morosos**. La especificidad, a los **1.500 al día**.

---

## Paso 4 · Calcular el corte 0,2
*(sens = 0,88 · esp = 0,60)*

**4a.** VP = 0,88 · 500 = **440**
**4b.*
