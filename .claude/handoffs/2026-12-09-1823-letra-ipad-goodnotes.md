---
tema: letra-ipad-goodnotes
fecha: 2026-12-09 18:23
resumen: Hacer la letra del motor "lo más real posible" con un banco de glifos sacado de los trazos vectoriales de GoodNotes del estudiante
---
## Objetivo
Pedido literal (9-12): «DEJALOS MAS PERFECTO AUN, QUE QUEDE LO MAS REAL POSIBLE ANALIZA DETALLADAMENTE MI LETRA EN GOODNOTES». Adjuntó dos muestras de su letra en el iPad:
- `C:/Users/javie/Downloads/Sociología PEP 1.pdf` (2,9 MB)
- `C:/Users/javie/Downloads/1. Introducción A La Econometria.pdf` (13,7 MB)

«Dejalos» se refiere a los apuntes de Historia en hojas de GoodNotes. Están en `C:/Proyecto Metodologia de estudio/datos/material/historia-economica-mundial/2026-12-09-apuntes-historia-goodnotes.pdf`: 19 páginas, versión 2.

## Hecho en esta sesión
- Se agregó a `trabajo/motor-fichas/motor.py` el **modo hoja**, con la opción `--hoja` (y `--png` para guardar las imágenes de cada página).
  - Las constantes y `modo_hoja()` están en las líneas ~50-90. `hoja()` está en la ~687. `componer(..., paginar=True)` acepta `@pagina` y la marca `!` para no dejar un título al final de una página.
- Hay un conversor de Markdown al formato del motor: `trabajo/motor-fichas/md_a_hoja.py`.
  - Saca las tildes y salta las secciones «notas de calidad» y «dudas de transcripción».
  - Pone los títulos en rojo y en azul, y los rótulos en negrita en azul.
  - Usa • para las viñetas y → para las sub-viñetas.
- Se midió la letra real con `trabajo/motor-fichas/medir_goodnotes.py`, que usa PyMuPDF `get_drawings`. En GoodNotes cada trazo es un relleno vectorial.
  - Página de 455×588 pt, con cuadros de 16 pt de gris (0,82; 0,83; 0,83).
  - Tintas: negro (0,0,0), azul (0;0,48;1), rojo (0,82;0;0) y naranjo (1;0,5;0).
  - El borde inferior del trazo cae a +0,03 cuadros de la línea: la letra se apoya **sobre** la línea.
  - La x mide unos 2,4 pt, que es 0,16 del cuadro.
- Hoy el motor usa el banco de las tarjetas Halley (escrito con lápiz pasta), achicado con `F_HOJA=0.5` y algo engrosado (`GROSOR`).

## Decisiones tomadas (no re-litigar)
- La salida es PDF, con hojas cuadriculadas de GoodNotes y sin la barra azul de la app.
- Entran solo las 5 clases registradas de Historia. No entran las diapositivas ni las lecturas, porque el estudiante no lo pidió.
- Se reutiliza el motor existente: no se construye uno nuevo.

## Próximo paso exacto
1. Analizar los 2 PDF adjuntos con `medir_goodnotes.py` y con render y recortes. Hay que revisar:
   - las formas de cada letra y las mayúsculas;
   - el ancho y el aire entre letras y entre palabras;
   - el interlineado (¿escribe en todos los renglones o se salta?);
   - la inclinación, las viñetas, las flechas y los números encerrados;
   - el uso de cada color.
   La skill `goodnotes` (`~/.claude/skills/goodnotes/`, `datos/perfil.json`) ya tiene un perfil.
2. **Construir un banco de glifos del iPad** a partir de los trazos vectoriales.
   - Se usa la capa OCR invisible que tienen esos PDF (`get_text('words')`) para obtener cada palabra con su recuadro.
   - Como el estudiante escribe con las letras separadas, se agrupan los trazos de la palabra por solape en x. Si el número de grupos es igual al de letras, se asigna una letra a cada grupo.
   - Cada glifo se renderiza a PT=4,5 px/pt y se guarda como `glifos_ipad/` + `banco_ipad.json`, en el formato de `glifos/banco_final.json`: `f`, `base` = la línea de la cuadrícula.
3. Hacer que `Banco` cargue `banco_ipad.json` en el modo hoja, con `F_HOJA=1` y `GROSOR=0`, para que el trazo sea el real. Calibrar los espacios con las medidas tomadas.
4. Regenerar los apuntes de Historia:
   `python md_a_hoja.py salida/hoja/apuntes-historia.txt <5 clases>`
   `python motor.py salida/hoja/apuntes-historia.txt salida/hoja/apuntes-historia --hoja --png`
   Después, compararlos lado a lado con un recorte real y reemplazar el PDF en el PROYECTO.
5. Anotarlo con `AG anotar "Historia Economica Mundial" ...` y avisar en una línea.

## Pendientes
- El punto final ya es sintético con `SINT_PRIMERO`. Revisar cómo queda la coma.
- Los subrayados se escalan con `SUB` (0,55 en el modo hoja). Revisar si el estudiante subraya en GoodNotes.
- Los pendientes del motor de tarjetas siguen abiertos; están en el handoff `apuntes-goodnotes-historia`.

## Leer primero (máx. 5 rutas, con rango de líneas o encabezado)
- `trabajo/motor-fichas/motor.py` l. 50-95 (modo hoja), `class Banco` (~l. 245-330) y `transformar` (~l. 420)
- `trabajo/motor-fichas/medir_goodnotes.py` (completo, ~50 l.)
- `~/.claude/skills/goodnotes/datos/perfil.json` (completo)
- `trabajo/motor-fichas/md_a_hoja.py`, función `convertir`
