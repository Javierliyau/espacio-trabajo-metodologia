# Fase 9 · Motor v2.0 (22-12-2026)

Pedido: investigar a fondo y dejar el motor lo más exacto y completo posible. Trabajo hecho en una copia del banco; el código entró a la skill solo después de medir.

## En corto

- **La v2.0 predice mejor que la v1.1 y pasó una compuerta más estricta que la anterior.** Error de «¿entra o no entra?» (Brier): 0,215 → 0,188. Error del reparto de puntos (cuad): 0,157 → 0,147. Más bajo es mejor en ambos.
- **La cifra más honesta es la de dejar un ramo afuera** (los parámetros se eligen sin ver el ramo donde se miden): 0,215 → 0,192 y 0,157 → 0,153.
- Son 25 mediciones de Brier y 21 de cuad, casi todas de Mate 2 y Microeconomía II. **Alcanza para preferir la v2.0, no para prometer exactitud.**
- No encontré ningún estudio publicado que pronostique temas de una prueba y lo compare contra una línea base. No hay un «mejor motor del mundo» contra el cual medirse.

## Qué cambió en el modelo

| Pieza | Qué hace | Efecto sola (ΔBrier · Δcuad) |
|---|---|---|
| **Prueba homóloga** | Cada pregunta puede copiar la unidad de su par en la misma prueba de otro semestre (50 % mismo profesor, 29 % otro) | −0,006 · −0,004 |
| **Posición en el programa** | Si no se conoce el alcance, usa qué parte de la materia suele estar pasada al llegar a esa prueba | −0,026 · 0 |
| **Materia ya evaluada** | Pesa 0,6 frente a la nueva | +0,005 · −0,005 |
| **Prueba de práctica** (`--practica`) | Mezcla mitad y mitad con el reparto de una práctica oficial | Sin datos locales; sale de cursos extranjeros |

- La pieza «ya evaluada» es la más débil: ayuda al reparto de puntos y perjudica un poco el Brier. Entró porque el conjunto completo mejora las dos cifras.
- La posición solo sirve cuando falta el alcance. **Confirmar el alcance con el profesor sigue siendo la mejora más barata.**

## Mediciones

| Modelo | Brier (n = 25) | Cuad (n = 21) | ΔBrier, IC 96 % |
|---|---|---|---|
| v1.1 (anterior) | 0,2153 | 0,1565 | |
| v2.0, primera configuración | 0,2277 | 0,1504 | no pasó |
| **v2.0, configuración final** | **0,1875** | **0,1470** | [−0,052; −0,003] |
| v2.0, dejando un ramo afuera | 0,1916 | 0,1529 | [−0,042; −0,004] |

- **La primera configuración, fijada antes de medir, no pasó.** Le daba a la materia ya evaluada un peso de 0,05, sacado de cursos de MIT; acá las pruebas son acumulativas. La final se eligió mirando estos mismos datos: por eso importa la fila «dejando un ramo afuera».
- **Estabilidad:** pasa con 4 semillas distintas. De 25 pruebas, 18 mejoran y 4 empeoran. Sin las 3 que más ayudan, la mejora media sigue siendo 0,015.
- **Calibración:** cuando la v1.1 decía ~90 %, la unidad entraba 50 % de las veces (6 casos); la v2.0 dice 89 % y entra 90 % (10 casos).
- **Dónde empeora:** Política Económica (0,346 → 0,479), con una sola prueba. En Macro no cambia nada.
- **Puntos cubiertos** por las 2 unidades mejor puestas: 65 % → 70 %. Con una sola unidad, igual (43 %).

## Compuerta nueva

Antes se decidía en cada prueba nueva con un IC de 90 %: mirar tantas veces inventa ganadores (21,6 % en simulación). Ahora se decide solo con n = 12, 18, 25 y después cada 6, con IC de 96 %, y cada retador gasta una mirada por tamaño (6,8 %).

## Datos corregidos

- La PEP 1 de Micro duplicada quedó como parcial: no cuenta dos veces.
- El ítem 3 del Control 1 2024-2 de Mate 2 quedó asignado a su unidad correcta.
@@INGRESO@@

## Qué dice la evidencia externa

- **Profesores prediciendo temas:** aciertan 40-50 % (Ofqual, Reino Unido).
- **10 cursos públicos, 26 pruebas:** usar solo el tiempo de clase casi no mejora sobre repartir parejo (Brier 0,192 contra 0,195). Sumar qué materia es nueva desde la última prueba baja a 0,114. Es la señal más fuerte de todas, pero depende de que las pruebas no sean acumulativas.
- **Tareas:** sin aporte claro. **Práctica oficial:** mejora el reparto de puntos, no el Brier.
- **Repetición local:** Mundaca repitió literal 3 de 7 ítems del Control 2 entre 2026-1 y 2026-2. La PEP 2 de Mate 2 tuvo la misma estructura en 2023 y 2024.

## Pendiente

- Conseguir los originales de las PEP 1 (Micro, Macro, Econometría, Mate 2): son las mediciones que faltan. Cada una vale más que cualquier ajuste nuevo.
- La próxima mirada de la compuerta es con n = 31.
- Medir `--practica` con la primera práctica oficial que aparezca.

Archivos: `motor.py`, `banco.py`, `SKILL.md`, `versiones/v2.0.json`. Respaldo previo, informes y scripts de medición: `trabajo/motor-2026-12-22/` del espacio de trabajo.
