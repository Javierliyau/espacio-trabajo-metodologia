# Auditoria de contexto: 2026-11-29

Proyecto `C:\Espacio de trabajo Metodologia de estudio`, ultimas 10 sesiones. Contexto y salida: tokens reales (API). Tamano de cada pieza: estimado. **Arrastre** = tokens de la pieza × llamadas que la releyeron hasta el fin de la sesion o la siguiente compactacion: es lo que realmente consume cuota.

## Sesiones

| inicio | titulo | llamadas | sobrecarga fija | pico | procesado total | salida | compact. | subagentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-11-26 21:31 | Resolución primer ejercicio taller | 8 | 61.9k | 93.9k (47%) | 624.1k | 14.0k | 0 | 0 |
| 2026-11-17 13:12 | Método de estudio para historia económic | 58 | 58.5k | 166.6k (83%) | 6489.3k | 51.2k | 1 | 0 |
| 2026-11-17 12:42 | Calendario tentativo 23 de lunes | 98 | 57.9k | 167.3k (84%) | 10504.8k | 79.5k | 1 | 0 |
| 2026-11-13 21:44 | Plan historia económica PEP | 38 | 59.9k | 134.7k (67%) | 3778.2k | 39.0k | 0 | 0 |
| 2026-11-07 11:48 | Responder comentarios V/F de Droller | 45 | 58.6k | 149.8k (75%) | 4885.5k | 54.4k | 0 | 0 |
| 2026-11-07 18:31 | Como es este | 8 | 59.9k | 72.1k (36%) | 529.1k | 9.0k | 0 | 0 |
| 2026-11-13 20:34 | Plan de paro vie 13: bloque de Macro y t | 25 | 60.7k | 101.7k (51%) | 2058.0k | 17.8k | 0 | 0 |
| 2026-11-06 13:00 | Primera sesión de macro | 51 | 59.1k | 133.6k (67%) | 4810.1k | 45.9k | 0 | 0 |
| 2026-11-09 22:51 | Horas de estudio hoy | 97 | 59.1k | 166.8k (83%) | 10772.3k | 114.9k | 2 | 5635.5k |
| 2026-11-09 17:57 | Resumen PEP microeconomía PDF LaTeX | 53 | 59.1k | 155.6k (78%) | 5980.6k | 56.4k | 1 | 0 |

**Procesado total:** 50432.1k tokens. **56%** es sobrecarga fija (system prompt, herramientas, MCP, skills, CLAUDE.md, memoria) repetida en cada llamada; **25%** es arrastre de lo que entro durante la conversacion; el resto (19%) no se atribuye pieza a pieza (razonamiento interno, recordatorios del sistema, resumenes de compactacion, error de estimacion).

## Arrastre por tipo de pieza

| tipo | arrastre | % |
|---|---:|---:|
| Bash | 2872.2k | 23% |
| Read (completo) | 1570.3k | 12% |
| escrito:Write | 1147.9k | 9% |
| Read | 975.9k | 8% |
| escrito:Bash | 938.3k | 7% |
| adjunto:file | 727.2k | 6% |
| respuesta Claude | 715.5k | 6% |
| adjunto:hook_success | 612.7k | 5% |
| adjunto:skill_listing | 508.3k | 4% |
| prompt usuario | 483.4k | 4% |
| adjunto:deferred_tools_delta | 339.0k | 3% |
| Grep | 220.9k | 2% |
| adjunto:instructions | 192.8k | 2% |
| adjunto:agent_listing_delta | 167.8k | 1% |
| adjunto:remote_session_change | 159.3k | 1% |

## Las 20 piezas mas caras

| arrastre | ~tk | releida | tipo | objetivo | sesion |
|---:|---:|---:|---|---|---|
| 220.9k | 9.2k | ×24 | escrito:Write | `C:/Proyecto Metodologia de estudio/datos/material/microecono` | Resumen PEP microeconomía |
| 167.1k | 3.9k | ×43 | adjunto:skill_listing | `` | Horas de estudio hoy |
| 166.1k | 6.6k | ×25 | escrito:Write | `C:/Proyecto Metodologia de estudio/datos/material/macroecono` | Responder comentarios V/F |
| 159.4k | 3.9k | ×41 | adjunto:skill_listing | `` | Calendario tentativo 23 d |
| 138.5k | 3.7k | ×37 | Read | `C:\Proyecto Metodologia de estudio\datos\material\microecono` | Resumen PEP microeconomía |
| 129.7k | 2.4k | ×53 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Calendario tentativo 23 d |
| 127.8k | 3.5k | ×37 | Read | `C:\Proyecto Metodologia de estudio\datos\programas\microecon` | Resumen PEP microeconomía |
| 124.2k | 3.0k | ×41 | Read | `C:\Proyecto Metodologia de estudio\datos\material\macroecono` | Responder comentarios V/F |
| 119.4k | 2.8k | ×43 | adjunto:hook_success | `` | Horas de estudio hoy |
| 108.0k | 2.9k | ×37 | Read | `C:\Proyecto Metodologia de estudio\datos\material\microecono` | Resumen PEP microeconomía |
| 108.0k | 3.1k | ×35 | Grep | `(?i)reserva` | Método de estudio para hi |
| 107.1k | 2.5k | ×43 | adjunto:file | `C:\Proyecto Metodologia de estudio\datos\agenda\plan-paro.md` | Horas de estudio hoy |
| 105.6k | 2.9k | ×37 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Horas de estudio hoy |
| 105.4k | 2.9k | ×36 | Grep | `(?i)predicci[oó]n/reserva` | Método de estudio para hi |
| 102.0k | 2.5k | ×41 | adjunto:file | `de estudio\.claude\ctx\pdf\2-garantias-retorno-a-clases-univ` | Calendario tentativo 23 d |
| 101.0k | 2.3k | ×43 | adjunto:file | `C:\Proyecto Metodologia de estudio\datos\agenda\tablero-repa` | Horas de estudio hoy |
| 96.3k | 3.9k | ×25 | Read | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | Método de estudio para hi |
| 95.8k | 3.1k | ×31 | Read | `C:\Proyecto Metodologia de estudio\datos\material\historia-e` | Método de estudio para hi |
| 95.4k | 2.2k | ×43 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\agenda\tablero-repa` | Horas de estudio hoy |
| 93.6k | 2.5k | ×38 | escrito:Bash | `cd "C:/Proyecto Metodologia de estudio/datos/agenda" && PYTH` | Horas de estudio hoy |

## Archivos leidos mas de una vez en la misma sesion

- `trabajo/macro/prev-1.png` ×2 en *Primera sesión de macro*
- `trabajo/macro/prev-3.png` ×2 en *Primera sesión de macro*
- `trabajo/macro/prev-2.png` ×3 en *Primera sesión de macro*
- `trabajo/build-micro-pep1/resumen/pg-6.png` ×2 en *Resumen PEP microeconomía PDF LaTeX*

## Recomendaciones

1. Sobrecarga fija promedio 58.9k por llamada. Ejecuta `/context` y desactiva los MCP y skills que no uses (cada 10k fijos cuestan 10k × cada llamada).
2. 5 sesiones superaron el 70% de la ventana. Corta con `/handoff` al primer aviso: una sesion nueva arranca en la sobrecarga fija, no en 100k+.
3. 4 relecturas del mismo archivo en una sesion: cita la primera lectura o lee solo el rango que cambio.
4. 10 imagenes adjuntas (~1.5k tk c/u, arrastre 118.5k). Recorta la captura a la zona relevante.
