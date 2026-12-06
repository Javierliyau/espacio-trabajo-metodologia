# Auditoria de contexto: 2026-12-06

Proyecto `C:\Espacio de trabajo Metodologia de estudio`, ultimas 10 sesiones. Contexto y salida: tokens reales (API). Tamano de cada pieza: estimado. **Arrastre** = tokens de la pieza × llamadas que la releyeron hasta el fin de la sesion o la siguiente compactacion: es lo que realmente consume cuota.

## Sesiones

| inicio | titulo | llamadas | sobrecarga fija | pico | procesado total | salida | compact. | subagentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-05 20:53 | PDF de historia en LaTeX para Benjamin | 40 | 63.8k | 165.9k (83%) | 4663.4k | 47.6k | 1 | 0 |
| 2026-12-05 20:54 | Predicción exacta de la PEP de historia  | 27 | 63.8k | 119.1k (60%) | 2563.2k | 24.5k | 0 | 0 |
| 2026-12-05 20:47 | Apuntes para historia | 10 | 63.8k | 90.1k (45%) | 801.7k | 7.2k | 0 | 0 |
| 2026-12-05 20:04 | Ejercicio d del P2 de econometría | 16 | 0 | 121.6k (61%) | 1450.6k | 11.7k | 1 | 0 |
| 2026-12-05 11:52 | Ejercicio d del P2 de econometría | 99 | 64.1k | 166.5k (83%) | 11343.7k | 67.9k | 1 | 0 |
| 2026-12-05 12:34 | Predicción control 2 Mundaca | 27 | 64.1k | 107.6k (54%) | 2452.9k | 23.1k | 0 | 0 |
| 2026-12-05 12:02 | Guía de ejercicios de econometría | 35 | 64.1k | 127.1k (64%) | 3424.6k | 21.7k | 0 | 0 |
| 2026-12-03 14:24 | Qué opción conviene más | 23 | 62.0k | 104.8k (52%) | 1950.3k | 18.4k | 0 | 0 |
| 2026-12-04 18:58 | Diseño PEP historia económica | 88 | 63.0k | 163.7k (82%) | 10007.0k | 108.6k | 2 | 15365.7k |
| 2026-12-04 18:55 | Análisis de controles de macro | 67 | 63.1k | 167.0k (83%) | 7860.0k | 69.8k | 1 | 6997.0k |

**Procesado total:** 46517.4k tokens. **57%** es sobrecarga fija (system prompt, herramientas, MCP, skills, CLAUDE.md, memoria) repetida en cada llamada; **22%** es arrastre de lo que entro durante la conversacion; el resto (21%) no se atribuye pieza a pieza (razonamiento interno, recordatorios del sistema, resumenes de compactacion, error de estimacion).

## Arrastre por tipo de pieza

| tipo | arrastre | % |
|---|---:|---:|
| Bash | 2621.6k | 25% |
| escrito:Write | 1241.6k | 12% |
| Read | 873.5k | 8% |
| Read (completo) | 738.2k | 7% |
| escrito:Bash | 681.2k | 7% |
| respuesta Claude | 534.9k | 5% |
| prompt usuario | 455.4k | 4% |
| adjunto:file | 453.0k | 4% |
| adjunto:skill_listing | 361.0k | 3% |
| imagen | 277.5k | 3% |
| adjunto:mcp_instructions_delta | 269.5k | 3% |
| adjunto:deferred_tools_delta | 257.2k | 2% |
| adjunto:hook_success | 256.3k | 2% |
| escrito:Agent | 152.2k | 1% |
| Grep | 143.5k | 1% |

## Las 20 piezas mas caras

| arrastre | ~tk | releida | tipo | objetivo | sesion |
|---:|---:|---:|---|---|---|
| 268.9k | 9.6k | ×28 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | PDF de historia en LaTeX  |
| 168.9k | 5.4k | ×31 | Read | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | PDF de historia en LaTeX  |
| 168.5k | 5.6k | ×30 | Read | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | PDF de historia en LaTeX  |
| 157.7k | 4.4k | ×36 | prompt usuario | `Base directory for this skill: C:\Users\javie\.claude\skills` | Análisis de controles de  |
| 153.1k | 4.1k | ×37 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Diseño PEP historia econó |
| 129.8k | 1.5k | ×88 | escrito:Write | `C:\Espacio de trabajo Metodologia de estudio\trabajo\econome` | Ejercicio d del P2 de eco |
| 125.3k | 3.7k | ×34 | adjunto:skill_listing | `` | Diseño PEP historia econó |
| 124.4k | 4.6k | ×27 | adjunto:invoked_skills | `` | Análisis de controles de  |
| 122.0k | 1.3k | ×94 | Bash | `cd "C:/Proyecto Metodologia de estudio/datos"; grep -n -i "e` | Ejercicio d del P2 de eco |
| 121.6k | 1.3k | ×93 | Bash | `cd "C:/Proyecto Metodologia de estudio/datos"; grep -n "E7\/` | Ejercicio d del P2 de eco |
| 117.3k | 4.3k | ×27 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | Diseño PEP historia econó |
| 115.4k | 3.6k | ×32 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | PDF de historia en LaTeX  |
| 106.4k | 3.1k | ×34 | adjunto:file | `de trabajo Metodologia de estudio\trabajo\hist\spec-mazo-def` | Diseño PEP historia econó |
| 106.2k | 3.1k | ×34 | prompt usuario | `This session is being continued from a previous conversation` | Diseño PEP historia econó |
| 102.3k | 3.0k | ×34 | escrito:Write | `C:\Espacio de trabajo Metodologia de estudio\trabajo\hist\sp` | Diseño PEP historia econó |
| 99.5k | 3.7k | ×27 | adjunto:skill_listing | `` | Análisis de controles de  |
| 93.5k | 2.8k | ×34 | adjunto:mcp_instructions | `` | Diseño PEP historia econó |
| 88.2k | 959 | ×92 | Bash | `cd "C:/Espacio de trabajo Metodologia de estudio/trabajo/eco` | Ejercicio d del P2 de eco |
| 81.6k | 4.5k | ×18 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | Diseño PEP historia econó |
| 80.4k | 3.5k | ×23 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Predicción exacta de la P |

## Archivos leidos mas de una vez en la misma sesion

- `C:\Proyecto Metodologia de estudio\datos\material\historia-economica-mundial\2026-12-04-mazo-definitivo-bloque-1.md` ×2 en *PDF de historia en LaTeX para Benjamin*

## Recomendaciones

1. Sobrecarga fija promedio 61.2k por llamada. Ejecuta `/context` y desactiva los MCP y skills que no uses (cada 10k fijos cuestan 10k × cada llamada).
2. 1 lecturas completas de archivos > 4.0k tk (arrastre 58.0k). `hook-read` las frena desde ahora.
3. 4 sesiones superaron el 70% de la ventana. Corta con `/handoff` al primer aviso: una sesion nueva arranca en la sobrecarga fija, no en 100k+.
4. Lo escrito con Write/Edit arrastra 1272.8k (12%): el contenido de cada archivo escrito queda en el chat. Documentos largos: redactarlos en un subagente o cerrar con /handoff justo despues de escribirlos.
5. 1 relecturas del mismo archivo en una sesion: cita la primera lectura o lee solo el rango que cambio.
6. 6 imagenes adjuntas (~1.5k tk c/u, arrastre 277.5k). Recorta la captura a la zona relevante.
