# Auditoria de contexto: 2026-12-13

Proyecto `C:\Espacio de trabajo Metodologia de estudio`, ultimas 10 sesiones. Contexto y salida: tokens reales (API). Tamano de cada pieza: estimado. **Arrastre** = tokens de la pieza × llamadas que la releyeron hasta el fin de la sesion o la siguiente compactacion: es lo que realmente consume cuota.

## Sesiones

| inicio | titulo | llamadas | sobrecarga fija | pico | procesado total | salida | compact. | subagentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-12 14:16 | Comentarios macro predicción PEP 1 | 35 | 0 | 166.5k (83%) | 3812.9k | 33.2k | 2 | 0 |
| 2026-12-12 20:50 | Primera sesión de micro para la PEP | 31 | 0 | 164.7k (82%) | 3602.3k | 35.1k | 2 | 0 |
| 2026-12-12 11:44 | Ejercicios de Wooldridge en libros | 51 | 63.2k | 165.8k (83%) | 5657.0k | 63.6k | 2 | 0 |
| 2026-12-12 20:56 | Micro II · PEP 1, sesión 1: tercer grado | 9 | 65.2k | 77.7k (39%) | 647.5k | 9.7k | 0 | 0 |
| 2026-12-11 13:08 | Temas teóricos de econometría | 47 | 64.0k | 137.7k (69%) | 4910.4k | 42.7k | 0 | 0 |
| 2026-12-12 12:14 | Método para aprender ingles Music Ficha  | 143 | 63.1k | 167.0k (83%) | 16968.9k | 283.4k | 8 | 7728.1k |
| 2026-12-12 20:09 | Control 2 microeconomía: Cournot y Bertr | 16 | 63.8k | 124.7k (62%) | 1618.7k | 21.5k | 0 | 0 |
| 2026-12-12 10:31 | Última predicción para macro | 20 | 63.1k | 128.2k (64%) | 2020.4k | 20.7k | 0 | 0 |
| 2026-12-12 15:00 | /retomar macro-pep-1-recta-final | 26 | 63.7k | 120.8k (60%) | 2482.6k | 18.2k | 0 | 0 |
| 2026-12-12 21:31 | Horas de estudio de hoy | 15 | 63.6k | 114.8k (57%) | 1401.8k | 13.5k | 0 | 0 |

**Procesado total:** 43122.5k tokens. **48%** es sobrecarga fija (system prompt, herramientas, MCP, skills, CLAUDE.md, memoria) repetida en cada llamada; **29%** es arrastre de lo que entro durante la conversacion; el resto (23%) no se atribuye pieza a pieza (razonamiento interno, recordatorios del sistema, resumenes de compactacion, error de estimacion).

## Arrastre por tipo de pieza

| tipo | arrastre | % |
|---|---:|---:|
| Bash | 3864.8k | 31% |
| escrito:Bash | 931.5k | 8% |
| prompt usuario | 892.5k | 7% |
| adjunto:skill_listing | 817.8k | 7% |
| Read | 604.6k | 5% |
| adjunto:mcp_instructions_delta | 583.4k | 5% |
| Read (completo) | 571.5k | 5% |
| adjunto:deferred_tools_delta | 516.2k | 4% |
| adjunto:hook_success | 470.3k | 4% |
| escrito:Write | 442.2k | 4% |
| respuesta Claude | 360.1k | 3% |
| adjunto:agent_listing_delta | 297.0k | 2% |
| adjunto:instructions | 257.2k | 2% |
| mcp:browser_batch | 247.9k | 2% |
| adjunto:invoked_skills | 184.3k | 1% |

## Las 20 piezas mas caras

| arrastre | ~tk | releida | tipo | objetivo | sesion |
|---:|---:|---:|---|---|---|
| 154.0k | 14.0k | ×11 | mcp__visualize__read_me | `{"modules": ["interactive"], "platform": "desktop"}` | Última predicción para ma |
| 149.6k | 5.5k | ×27 | adjunto:invoked_skills | `` | Primera sesión de micro p |
| 147.8k | 3.4k | ×43 | Read | `C:\Users\javie\.claude\projects\C--Espacio-de-trabajo-Metodo` | Temas teóricos de econome |
| 114.2k | 3.7k | ×31 | adjunto:skill_listing | `` | Comentarios macro predicc |
| 112.0k | 4.9k | ×23 | prompt usuario | `This session is being continued from a previous conversation` | Método para aprender ingl |
| 110.2k | 5.8k | ×19 | prompt usuario | `This session is being continued from a previous conversation` | Método para aprender ingl |
| 104.1k | 4.5k | ×23 | escrito:Write | `C:\Proyecto Metodologia de estudio\metodologia-perry-mazur\2` | Método para aprender ingl |
| 99.5k | 3.7k | ×27 | adjunto:skill_listing | `` | Primera sesión de micro p |
| 92.6k | 4.9k | ×19 | prompt usuario | `This session is being continued from a previous conversation` | Método para aprender ingl |
| 92.1k | 6.6k | ×14 | escrito:Write | `C:\Proyecto Metodologia de estudio\metodologia-perry-mazur\2` | Método para aprender ingl |
| 88.5k | 8.0k | ×11 | escrito:Bash | `mkdir -p "C:/Espacio de trabajo Metodologia de estudio/traba` | Método para aprender ingl |
| 84.7k | 3.7k | ×23 | adjunto:skill_listing | `` | Método para aprender ingl |
| 78.4k | 4.9k | ×16 | prompt usuario | `This session is being continued from a previous conversation` | Método para aprender ingl |
| 77.2k | 4.8k | ×16 | prompt usuario | `Another Claude session sent a message: <agent-message from="` | Método para aprender ingl |
| 73.0k | 4.3k | ×17 | Read | `C:\Proyecto Metodologia de estudio\datos\material\macroecono` | Última predicción para ma |
| 72.3k | 5.2k | ×14 | mcp__Claude_Browser__bro | `{"actions": [{"name": "navigate", "input": {"url": "https://` | Método para aprender ingl |
| 70.0k | 3.7k | ×19 | adjunto:skill_listing | `` | Método para aprender ingl |
| 70.0k | 3.7k | ×19 | adjunto:skill_listing | `` | Método para aprender ingl |
| 70.0k | 3.7k | ×19 | adjunto:skill_listing | `` | Método para aprender ingl |
| 67.9k | 3.6k | ×19 | mcp__Claude_Browser__bro | `{"actions": [{"name": "navigate", "input": {"url": "https://` | Método para aprender ingl |

## Archivos leidos mas de una vez en la misma sesion

- `trabajo/macro/grafico-p4c-sube-sr.png` ×2 en *Comentarios macro predicción PEP 1*
- `trabajo/2026-12-11-econometria-ej-mv-ajuste-mora-paso-a-paso.pdf` ×4 en *Temas teóricos de econometría*

## Recomendaciones

1. Sobrecarga fija promedio 52.7k por llamada. Ejecuta `/context` y desactiva los MCP y skills que no uses (cada 10k fijos cuestan 10k × cada llamada).
2. 4 sesiones superaron el 70% de la ventana. Corta con `/handoff` al primer aviso: una sesion nueva arranca en la sobrecarga fija, no en 100k+.
3. 2 relecturas del mismo archivo en una sesion: cita la primera lectura o lee solo el rango que cambio.
