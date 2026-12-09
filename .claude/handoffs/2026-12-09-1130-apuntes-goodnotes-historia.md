---
tema: apuntes-goodnotes-historia
fecha: 2026-12-09 11:30
resumen: Pasar todos los apuntes de Historia a hojas verticales cuadriculadas tipo GoodNotes, escritas con la letra del estudiante, usando el motor de fichas
---
## Objetivo
Pedido del estudiante (9-12): «deja en pdf, ahora en formato goodnotes con mi misma letra con todos los apuntes de historia, cuadriculado en hojas verticales». Va a mandar una foto de muestra de su página GoodNotes.

## Hecho en esta sesión
- Se construyó el motor de letra en `trabajo/motor-fichas/` (`motor.py` + `glifos/banco_final.json`). Usa glifos reales del estudiante, colores de tinta azul y roja, subrayado ondulado, anotaciones y ajuste automático de líneas.
- Se generaron las 14 tarjetas de la PEP 1, en formato tarjeta Halley de 20x12,5 cm. Estan en `trabajo/motor-fichas/salida/`:
  - `mazo-completo-pep-1.pdf`
  - `mazo-estudiante-pep-1.pdf`
  - `mazo-benjamin-pep-1.pdf`
  - un `pXX.pdf` y sus PNG por cada tarjeta.
- Las fuentes de cada tarjeta son `trabajo/motor-fichas/pXX.txt`. Todo quedó anotado en la bitácora de Historia.

## Decisiones tomadas (no re-litigar)
- Las tarjetas se quedan como PDF, tal como están; el estudiante dijo «deja en pdf».
- Se reutiliza el motor existente: no se construye uno nuevo.
- La redacción imita el estilo del estudiante: sin tildes, minúsculas, «porque -> Entonces», títulos en rojo y texto en azul.

## Próximo paso exacto
1. Esperar la foto de muestra de la página GoodNotes.
2. Analizar en la foto la cuadrícula (paso y color), los márgenes, los títulos, los colores y el uso del resaltador.
3. Agregar a `motor.py` un modo de hoja vertical cuadriculada:
   - tamaño A4 o carta según la foto;
   - cuadrícula en vez de renglones, con la línea base alineada a ella;
   - paginado automático de varias páginas;
   - todo en un solo PDF.
4. Convertir todos los apuntes de Historia a ese formato:
   - clases: `C:/Proyecto Metodologia de estudio/datos/clases/*historia*`;
   - material: `datos/material/historia-economica-mundial/`.
   - Antes de convertir, confirmar con el estudiante qué entra en «todos los apuntes». Probablemente sean las clases registradas y no las diapositivas.

## Pendientes
- La tilde de la «É» mayúscula no se ve. En `motor.py`, `Banco.glifo` → `encima` (~l.245) ya la dibuja, así que algo la borra después.
- En P12, una flecha sale como ↳; en P5 y P14, el texto toca el borde derecho.
- Confirmar el tamaño real de la tarjeta Halley; se asumió 20x12,5 cm.
- Decidir si el motor se mueve al PROYECTO.

## Leer primero (máx. 5 rutas, con rango de líneas o encabezado)
- `trabajo/motor-fichas/p11.txt` (completo, ~40 l.): formato de marcas.
- `trabajo/motor-fichas/motor.py`: constantes al inicio (W, H, PITCH, colores) y las funciones `papel`, `componer` y `main`.
- `C:/Proyecto Metodologia de estudio/datos/programas/historia-economica-mundial-protocolo-chat.md`.
- `C:/Proyecto Metodologia de estudio/.claude/ctx/INDICE.md`: costo en tokens de los apuntes antes de leerlos.
