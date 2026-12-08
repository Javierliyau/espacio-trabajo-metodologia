---
tema: simulacro-de-jorge-riquelme
fecha: 2026-12-08 20:20
resumen: (auto, fin de sesion) ultimo pedido: como explicar la b
---
Handoff automatico de la sesion `c7c9af30-2f26-49b3-9165-158ca79419c9` («Simulacro de Jorge Riquelme»), 14 llamadas, contexto final 82.9k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- [Request interrupted by user]
- de la prediccion que teniamos
- [Request interrupted by user]
- cual de los 2 crees tu q se parecera mas a la pep
- que es mpl
- como explicar la b

## Archivos creados o editados (leer primero los relevantes, por rango)
- (ninguno)

## Ultima respuesta de Claude (recortada)

Asumo que hablas de la **2b de Riquelme**, la del test de razón de verosimilitud. Es uno de tus 3 errores: escribiste **q** donde va un **2**, y redactaste mal la H₀. Así se responde paso a paso:

---

**1. Qué se compara (una línea).**
> Se comparan dos modelos: el **no restringido** (con todas las variables, ln L_nr = −120) y el **restringido** (sin X₁ ni X₂, ln L_r = −125).

**2. Hipótesis: escribe la H₀ con los β.**
> H₀: β₁ = β₂ = 0 (las dos variables no aportan, en conjunto)
> H₁: al menos una es distinta de 0

En la H₀ van los β, nunca las palabras «las variables son significativas». Ese fue el error.

**3. Fórmula primero, después los números.**
$$RV = 2(\ln L_{nr} - \ln L_r) \sim \chi^2_q$$
$$RV = 2(-120 - (-125)) = 2 \cdot 5 = 10$$

- El **2 es siempre 2**: es parte de la fórmula.
- La **q** es otra cosa: los **grados de libertad** del χ², o sea, cuántas restricciones impones (aquí 2, porque sacaste 2 variables). A ti te dio 10 por casualidad, porque q = 2.
- Orden: **no restringido menos restringido**. El no restringido siempre tiene el ln L más alto (menos negativo), así que el RV sale positivo. Si te da negativo, lo invertiste.

**4. Compara con el valor crítico.**
> χ²(2; 0,05) = 5,99. Como RV = 10 > 5,99, **se rechaza H₀**.

**5. Interpreta (esta frase da los puntos finales).**
> X₁ y X₂ son **conjuntamente significativas** al 5 %: sacarlas empeora el ajuste del modelo de forma significativa.

---

**La intuición, por si te piden explicarla:** el ln L mide qué
