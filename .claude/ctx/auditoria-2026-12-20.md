# Auditoria de contexto: 2026-12-20

Proyecto `C:\Espacio de trabajo Metodologia de estudio`, ultimas 10 sesiones. Contexto y salida: tokens reales (API). Tamano de cada pieza: estimado. **Arrastre** = tokens de la pieza × llamadas que la releyeron hasta el fin de la sesion o la siguiente compactacion: es lo que realmente consume cuota.

## Sesiones

| inicio | titulo | llamadas | sobrecarga fija | pico | procesado total | salida | compact. | subagentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-19 13:38 | Racha de estudio desde el paro | 49 | 65.7k | 166.5k (83%) | 5735.2k | 50.2k | 1 | 0 |
| 2026-12-19 13:47 | Autores revisados en sociología | 6 | 65.4k | 73.9k (37%) | 420.0k | 4.4k | 0 | 0 |
| 2026-12-18 11:10 | Organización de descargas de sociología | 117 | 65.3k | 163.2k (82%) | 13738.7k | 85.3k | 1 | 2524.7k |
| 2026-12-18 00:56 | C2 de micro, feedback detallado | 70 | 65.0k | 166.8k (83%) | 8255.8k | 56.8k | 1 | 0 |
| 2026-12-18 01:30 | Sociología Económica: revisión exhaustiv | 62 | 63.2k | 165.8k (83%) | 7243.6k | 54.1k | 2 | 0 |
| 2026-12-19 12:54 | PEP 2 Econometría II información | 39 | 66.2k | 118.5k (59%) | 3628.9k | 17.5k | 0 | 0 |
| 2026-12-19 12:57 | Correo formal a un profesor en sábado | 5 | 65.7k | 70.2k (35%) | 342.7k | 2.5k | 0 | 0 |
| 2026-12-18 01:29 | e25e2be8 | 19 | 84.2k | 118.1k (59%) | 1983.4k | 12.1k | 0 | 0 |
| 2026-12-17 11:39 | 6e33e41a | 49 | 82.1k | 147.7k (74%) | 5822.2k | 29.2k | 0 | 12043.6k |
| 2026-12-17 10:00 | 3ef0aced | 25 | 82.2k | 112.6k (56%) | 2484.3k | 14.4k | 0 | 0 |

**Procesado total:** 49654.8k tokens. **61%** es sobrecarga fija (system prompt, herramientas, MCP, skills, CLAUDE.md, memoria) repetida en cada llamada; **24%** es arrastre de lo que entro durante la conversacion; el resto (15%) no se atribuye pieza a pieza (razonamiento interno, recordatorios del sistema, resumenes de compactacion, error de estimacion).

## Arrastre por tipo de pieza

| tipo | arrastre | % |
|---|---:|---:|
| Bash | 3715.4k | 32% |
| Read | 1420.6k | 12% |
| escrito:Bash | 1099.3k | 9% |
| Read (completo) | 799.9k | 7% |
| prompt usuario | 599.1k | 5% |
| adjunto:skill_listing | 539.6k | 5% |
| adjunto:deferred_tools_delta | 400.9k | 3% |
| respuesta Claude | 390.7k | 3% |
| adjunto:mcp_instructions_delta | 386.9k | 3% |
| escrito:Write | 385.3k | 3% |
| adjunto:hook_success | 254.6k | 2% |
| adjunto:instructions | 212.0k | 2% |
| adjunto:invoked_skills | 200.8k | 2% |
| imagen | 180.0k | 2% |
| adjunto:agent_listing_delta | 173.9k | 1% |

## Las 20 piezas mas caras

| arrastre | ~tk | releida | tipo | objetivo | sesion |
|---:|---:|---:|---|---|---|
| 215.9k | 4.2k | ×52 | adjunto:skill_listing | `` | Organización de descargas |
| 200.8k | 5.6k | ×36 | adjunto:invoked_skills | `` | C2 de micro, feedback det |
| 185.1k | 5.1k | ×36 | prompt usuario | `This session is being continued from a previous conversation` | C2 de micro, feedback det |
| 161.6k | 5.4k | ×30 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\material\microecono` | C2 de micro, feedback det |
| 157.6k | 2.6k | ×60 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Organización de descargas |
| 153.6k | 3.0k | ×52 | adjunto:mcp_instructions | `` | Organización de descargas |
| 149.4k | 4.2k | ×36 | adjunto:skill_listing | `` | C2 de micro, feedback det |
| 148.9k | 3.6k | ×41 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Racha de estudio desde el |
| 145.3k | 4.2k | ×35 | adjunto:skill_listing | `` | Sociología Económica: rev |
| 145.2k | 11.2k | ×13 | Read | `C:\Proyecto Metodologia de estudio\datos\clases\2026-12-16-s` | Sociología Económica: rev |
| 143.0k | 4.1k | ×35 | prompt usuario | `This session is being continued from a previous conversation` | Sociología Económica: rev |
| 141.4k | 2.7k | ×52 | adjunto:deferred_tools_d | `` | Organización de descargas |
| 119.6k | 2.3k | ×52 | prompt usuario | `This session is being continued from a previous conversation` | Organización de descargas |
| 111.4k | 15.9k | ×7 | escrito:Write | `C:\Proyecto Metodologia de estudio\datos\material\sociologia` | Sociología Económica: rev |
| 106.3k | 3.0k | ×36 | adjunto:mcp_instructions | `` | C2 de micro, feedback det |
| 104.0k | 2.0k | ×52 | adjunto:hook_success | `` | Organización de descargas |
| 103.4k | 3.0k | ×35 | adjunto:mcp_instructions | `` | Sociología Económica: rev |
| 102.2k | 7.3k | ×14 | Read | `C:\Proyecto Metodologia de estudio\datos\clases\2026-12-16-s` | Sociología Económica: rev |
| 99.7k | 5.2k | ×19 | Read | `C:\Users\javie\OneDrive\NotasDeVoz\Electivo x Sociologia\Tra` | Sociología Económica: rev |
| 94.3k | 2.6k | ×36 | adjunto:deferred_tools_d | `` | C2 de micro, feedback det |

## Archivos leidos mas de una vez en la misma sesion

- `C:\Proyecto Metodologia de estudio\datos\clases\2026-09-23-sociologia-economica-clase-1.md` ×2 en *Sociología Económica: revisión exhaustiv*
- `trabajo/l8-p21.png` ×3 en *6e33e41a*

## Recomendaciones

1. Sobrecarga fija promedio 68.7k por llamada. Ejecuta `/context` y desactiva los MCP y skills que no uses (cada 10k fijos cuestan 10k × cada llamada).
2. 1 lecturas completas de archivos > 4.0k tk (arrastre 62.4k). `hook-read` las frena desde ahora.
3. 5 sesiones superaron el 70% de la ventana. Corta con `/handoff` al primer aviso: una sesion nueva arranca en la sobrecarga fija, no en 100k+.
4. 2 relecturas del mismo archivo en una sesion: cita la primera lectura o lee solo el rango que cambio.
5. 6 imagenes adjuntas (~1.5k tk c/u, arrastre 180.0k). Recorta la captura a la zona relevante.
