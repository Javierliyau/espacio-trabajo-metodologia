---
tema: remote-control-para-econometria
fecha: 2026-12-10 10:14
resumen: (auto, fin de sesion) ultimo pedido: Y la f
---
Handoff automatico de la sesion `b86918aa-ef08-4565-ae4c-d0848c1f3138` («Remote control para econometría»), 29 llamadas, contexto final 116.5k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- Mas corto
- Ahora con el b
- Ahora con el c
- En el d
- La e
- Y la f

## Archivos creados o editados (leer primero los relevantes, por rango)
- `C:\Proyecto Metodologia de estudio\datos\material\econometria-ii\2026-12-10-correccion-pep-definitiva-p1.md`

## Ultima respuesta de Claude (recortada)

La f) está 1/6: el McFadden está bien calculado y lo que falta es la interpretación y las dos pruebas de razón de verosimilitud.

**Borra:**
> ~~es mal~~ (junto al 0,080)
> ~~ln L_R = −1.488 = 1 − … = 1,924 / 5,99, los β no son significativos en conjunto~~

**Pon:**
> **McFadden** = 1 − (−1.480 / −1.610) = **0,081**: el modelo mejora un 8,1 % la log-verosimilitud respecto al de solo constante (en corte transversal es normal que sea bajo).
>
> **Global:** H₀: β_EDUC = β_MUJER = β_RURAL = 0
> RV = 2(−1.480 + 1.610) = **260 > 7,81** (χ²₃): se rechaza H₀, el modelo es significativo.
>
> **Sin MUJER ni RURAL:** H₀: β_MUJER = β_RURAL = 0
> RV = 2(−1.480 + 1.488) = **16 > 5,99** (χ²₂): se rechaza H₀, son **conjuntamente significativas** (aunque RURAL sola no lo sea).

Con esto la P1 queda completa.
