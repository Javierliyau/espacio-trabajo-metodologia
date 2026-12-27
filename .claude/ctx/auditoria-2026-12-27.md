# Auditoria de contexto: 2026-12-27

Proyecto `C:\Espacio de trabajo Metodologia de estudio`, ultimas 10 sesiones. Contexto y salida: tokens reales (API). Tamano de cada pieza: estimado. **Arrastre** = tokens de la pieza × llamadas que la releyeron hasta el fin de la sesion o la siguiente compactacion: es lo que realmente consume cuota.

## Sesiones

| inicio | titulo | llamadas | sobrecarga fija | pico | procesado total | salida | compact. | subagentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-25 05:35 | Mejora de metodología de estudio | 156 | 45.3k | 168.8k (84%) | 16838.0k | 287.6k | 8 | 0 |
| 2026-12-26 04:21 | Rendimiento en evaluaciones y estudio | 38 | 45.0k | 161.8k (81%) | 3656.4k | 69.8k | 2 | 0 |
| 2026-09-24 23:22 | Esqueleto informe política monetaria | 90 | 57.7k | 116.4k (58%) | 8043.9k | 128.0k | 3 | 4107.9k |
| 2026-12-25 22:27 | Preocupación por la universidad | 10 | 43.7k | 60.2k (30%) | 533.7k | 5.5k | 0 | 0 |
| 2026-12-22 00:08 | Plan y pendientes de hoy | 25 | 56.5k | 135.1k (68%) | 2584.5k | 21.4k | 0 | 0 |
| 2026-12-25 14:37 | 8416317b | 7 | 42.5k | 63.7k (32%) | 377.8k | 5.6k | 0 | 0 |
| 2026-12-25 14:15 | 49d003f7 | 7 | 42.2k | 50.1k (25%) | 327.4k | 3.3k | 0 | 0 |
| 2026-12-23 17:54 | 0265e940 | 7 | 41.6k | 73.2k (37%) | 385.2k | 4.7k | 0 | 0 |
| 2026-12-25 05:35 | Actualización de pep1_Nov2026.pdf | 66 | 47.1k | 166.5k (83%) | 7545.7k | 111.9k | 2 | 0 |
| 2026-12-23 01:16 | Predicción PEP de sociología | 21 | 44.8k | 93.1k (47%) | 1526.0k | 13.6k | 0 | 0 |

**Procesado total:** 41818.6k tokens. **50%** es sobrecarga fija (system prompt, herramientas, MCP, skills, CLAUDE.md, memoria) repetida en cada llamada; **35%** es arrastre de lo que entro durante la conversacion; el resto (16%) no se atribuye pieza a pieza (razonamiento interno, recordatorios del sistema, resumenes de compactacion, error de estimacion).

## Arrastre por tipo de pieza

| tipo | arrastre | % |
|---|---:|---:|
| Bash | 5733.0k | 40% |
| escrito:Bash | 1563.2k | 11% |
| prompt usuario | 1190.4k | 8% |
| adjunto:mcp_instructions_delta | 686.7k | 5% |
| adjunto:skill_listing | 624.4k | 4% |
| Read (completo) | 546.5k | 4% |
| adjunto:instructions | 530.2k | 4% |
| adjunto:deferred_tools_delta | 439.7k | 3% |
| adjunto:hook_success | 390.9k | 3% |
| respuesta Claude | 385.4k | 3% |
| adjunto:agent_listing_delta | 358.3k | 2% |
| Read | 299.3k | 2% |
| adjunto:file | 244.4k | 2% |
| adjunto:invoked_skills | 237.9k | 2% |
| escrito:Write | 223.0k | 2% |

## Las 20 piezas mas caras

| arrastre | ~tk | releida | tipo | objetivo | sesion |
|---:|---:|---:|---|---|---|
| 154.7k | 7.0k | ×22 | escrito:Bash | `cd "C:/Proyecto Metodologia de estudio/datos/material/macroe` | Mejora de metodología de  |
| 150.9k | 5.8k | ×26 | prompt usuario | `Base directory for this skill: C:\Users\javie\.claude\skills` | Actualización de pep1_Nov |
| 131.2k | 6.0k | ×22 | adjunto:invoked_skills | `` | Actualización de pep1_Nov |
| 123.6k | 5.9k | ×21 | prompt usuario | `(Reload of /banco-evaluaciones: nothing was run. Below is th` | Actualización de pep1_Nov |
| 105.0k | 5.0k | ×21 | adjunto:skill_listing | `` | Esqueleto informe polític |
| 103.2k | 4.7k | ×22 | Read | `C:\Proyecto Metodologia de estudio\datos\informe-pe\00-ESPAC` | Esqueleto informe polític |
| 101.4k | 6.0k | ×17 | adjunto:invoked_skills | `` | Actualización de pep1_Nov |
| 89.6k | 3.1k | ×29 | prompt usuario | `This session is being continued from a previous conversation` | Mejora de metodología de  |
| 83.8k | 2.9k | ×29 | adjunto:mcp_instructions | `` | Mejora de metodología de  |
| 83.2k | 3.8k | ×22 | prompt usuario | `This session is being continued from a previous conversation` | Esqueleto informe polític |
| 80.1k | 3.3k | ×24 | prompt usuario | `This session is being continued from a previous conversation` | Esqueleto informe polític |
| 73.7k | 3.4k | ×22 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Plan y pendientes de hoy |
| 73.2k | 4.1k | ×18 | escrito:Bash | `cd "C:/Proyecto Metodologia de estudio/datos/material/econom` | Mejora de metodología de  |
| 73.0k | 4.1k | ×18 | prompt usuario | `This session is being continued from a previous conversation` | Esqueleto informe polític |
| 70.5k | 2.4k | ×29 | adjunto:skill_listing | `` | Mejora de metodología de  |
| 66.4k | 2.9k | ×23 | adjunto:mcp_instructions | `` | Mejora de metodología de  |
| 65.9k | 2.9k | ×23 | prompt usuario | `This session is being continued from a previous conversation` | Mejora de metodología de  |
| 65.8k | 3.9k | ×17 | mcp__ccd_session_mgmt__l | `{}` | Actualización de pep1_Nov |
| 65.3k | 5.0k | ×13 | escrito:Bash | `mkdir -p "C:/Espacio de trabajo Metodologia de estudio/traba` | Mejora de metodología de  |
| 63.6k | 2.9k | ×22 | adjunto:mcp_instructions | `` | Mejora de metodología de  |

## Archivos leidos mas de una vez en la misma sesion

- `C:\Proyecto Metodologia de estudio\datos\informe-pe\00-ESPACIO-TEMA-43.md` ×2 en *Esqueleto informe política monetaria*
- `C:\Proyecto Metodologia de estudio\datos\informe-pe\00-ESPACIO-TEMA-43.md [L112+2]` ×2 en *Esqueleto informe política monetaria*
- `C:\Proyecto Metodologia de estudio\datos\informe-pe\diseno-informe-tendencial.md` ×2 en *Esqueleto informe política monetaria*

## Recomendaciones

1. Sobrecarga fija promedio 48.6k por llamada. Ejecuta `/context` y desactiva los MCP y skills que no uses (cada 10k fijos cuestan 10k × cada llamada).
2. 2 lecturas completas de archivos > 4.0k tk (arrastre 126.2k). `hook-read` las frena desde ahora.
3. 2 salidas de terminal > 2.5k tk (arrastre 93.3k). Filtra con `| head`, `grep`, `--stat`, o pide solo conteos.
4. 3 sesiones superaron el 70% de la ventana. Corta con `/handoff` al primer aviso: una sesion nueva arranca en la sobrecarga fija, no en 100k+.
5. 3 relecturas del mismo archivo en una sesion: cita la primera lectura o lee solo el rango que cambio.
6. 3 imagenes adjuntas (~1.5k tk c/u, arrastre 34.5k). Recorta la captura a la zona relevante.
