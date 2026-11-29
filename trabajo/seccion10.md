
## 10. De dónde sale este calendario (la evidencia) y por qué es el óptimo

**Fuentes propias, no improvisación.** Las reglas de abajo salen de `metodologia-perry-mazur/16-evidencia-olvido-y-paro.md` (investigación del 10-11-2026, 44 fuentes revisadas por búsqueda web, con DOI y columna de verificación), de las fichas E09-E16 y E22-E26 de `metodologia-perry-mazur/02-evidencia.md` y del modelo de `metodologia-perry-mazur/04-optimizacion.md` (§1 memoria, §3 reparto del tiempo). Nada de esto se inventó para este plan; el plan se armó encima.

### 10.1 Cada decisión del plan y el papel que la respalda

| Decisión de este plan | Regla y evidencia | ¿Se cumple? |
|---|---|---|
| El trozo es **hacer sin mirar** y recién después corregir con la pauta | Regla 2: solo recuperación, nunca relectura (E09 Dunlosky 2013; E10 Roediger y Karpicke 2006: a 5 min gana releer, **a 1 semana gana el test**; E13 Rowland 2014) | sí |
| Los ✗ vuelven **tapados** a los +2, +5 y +10 días | Regla 1: calendario creciente 2-5-10-18-30. E14 Cepeda 2008 (>1.350 personas): el gap óptimo es **20-40 % del plazo** cuando el plazo es una semana. A 11 días (Econometría) eso da 2-4 días; a 19 (Micro) da 4-8 | sí, desde el 29-11 |
| **Cada trozo se repite entero una segunda vez** antes de la PEP de su ramo | Regla 3: un acierto por ítem **en 3 sesiones distintas** gana a 3 aciertos en una sola. Rawson et al. 2018: **68 % vs 26 %** a una semana. Rawson, Dunlosky y Sciartelli 2013: en un curso real, cerca de **una letra de nota** | corregido el 29-11 (antes solo volvían los ✗) |
| El trozo A y el B son **de ramos distintos**, y los problemas van mezclados dentro del ramo | Regla 6 e intercalado: Rohrer et al. 2020, ensayo aleatorizado en 54 cursos, **61 % vs 38 %, d = 0,83**; Brunmair y Richter 2019, g = 0,42 (matemáticas 0,34) | sí |
| Se anota la **seguridad (%)** antes de corregir, y los errores con alta confianza son los primeros que vuelven | Regla 5: Butterfield y Metcalfe 2001 (los errores con alta confianza se corrigen mejor); Pashler et al. 2005 (solo sirve el feedback **con la respuesta correcta**) | sí |
| Econometría, Micro y Macro (ejercicios) van antes que lo conceptual | Regla 7: lo procedimental decae primero. Cooper et al. 1996: la pérdida de verano es peor en cálculo y en lo procedimental | sí |
| **Una sola base al día** y se para a los 70 min | Regla 6: **60 min diarios bastan para mantener**, 2 ramos por día de 25 min más el bloque de errores | sí |
| 10 min sin pantalla después, dormir temprano en vísperas, nada nuevo el día antes | Regla 8: E22 Okano 2019 (regularidad del sueño y notas); Rasch y Born 2013 (el sueño consolida); Dewar et al. 2012 (10 min de reposo); E23 Biwer 2023 (pausas sistemáticas); Roig et al. 2013 (ejercicio agudo, SMD = 0,52) | sí |
| Cada tarea del plan tiene **día y hora fijos** en los archivos de semana | Regla 9: E24 Gollwitzer y Sheeran 2006 (intenciones de implementación), E25 Lally 2010 (hora y lugar fijos), E26 Steel 2007 | sí |
| Las fechas de PEP que faltan no se esperan: se van a preguntar el lun 30 y el mar 1 | Regla 9: un plan concreto apaga la rumiación y evita el atracón de la víspera | sí |
| Política Económica **recortada** (los dos Ffrench-Davis por introducción, conclusiones y cuadros) | E09: subrayar y releer son de **utilidad baja**; practicar recuperación y espaciar, de utilidad alta. Leer 360 páginas una vez es la peor técnica aplicada al mayor número de minutos | sí |

### 10.2 Lo que estaba a medias y se corrigió hoy

El plan cumplía 8 de las 10 reglas, pero dos solo a medias, y eran las dos que más pesan:

1. **Volvían solo los ✗, no el trozo.** Un trozo hecho una vez es «un acierto en una sesión»: por Rawson 2018 ese es el escenario del 26 %, no del 68 %. Corregido: cada trozo tiene una segunda pasada cerrada antes de la PEP de su ramo.
2. **El calendario de olvido se cortaba en +5.** La regla 1 pide 2-5-10-18. Para Macro y Micro, con PEP alrededor del 14 al 17-12, el +10 cabe perfectamente. Corregido.

Y el bloque de recuperación tapada sube de 10 a 15 min, porque con 24 trozos la lista de errores no cabía en 10.

### 10.3 El óptimo, con la aritmética a la vista

El problema formal está en `04-optimizacion.md` §3: maximizar la suma de w_j · R_j(t_j) sujeto a que la suma de los t_j no pase del tiempo disponible, repartiendo por **ganancia marginal** w_j · ΔR_j en bloques de ~24 min. Aplicado a este diciembre:

- **Los pesos (w_j).** Las PEP de Econometría, Historia, Macro y Micro valen **35 %** cada una; la PEP única de Política Económica, **20 %**, y el informe de ese ramo, **80 %**. Por minuto, un punto en los cuatro ramos vale **1,75 veces** uno en la PEP de PE, y el informe es el w_j más alto de todo el semestre. De ahí el recorte de PE y las dos tardes de informe.
- **El tiempo.** Del dom 29-11 al vie 18-12 hay **20 días**. A dos trozos por base, los 24 trozos pendientes caben en **12 días**: el ritmo exigido es **1,2 trozos al día**, contra los 4 que pedía el plan de noviembre.
- **Y aquí está el hallazgo.** Sobran ~8 días, o sea **~16 huecos de trozo**. La tentación es dejarlos de colchón o rellenarlos con materia nueva. Las dos cosas son peores que gastarlos en **segundas y terceras recuperaciones** de lo ya visto: 24 trozos vistos una vez rinden del orden de 24 × 0,26 ≈ **6 trozos recordados** el día de la prueba; los mismos 24 con tres pasadas, 24 × 0,68 ≈ **16**. *Orden de magnitud, no predicción: las cifras son de experimentos de laboratorio, no de PEP de economía.* El óptimo **no es estudiar más horas, es gastar los huecos que ya sobran en repetir en vez de en avanzar**.
- **El costo en horas.** Base de 70 min los 20 días (23 h) + las 10 sesiones de PE hasta el mié 9 (10,5 h) + dos tardes de informe (4 h) + Bauman (50 min) ≈ **38 h en 20 días, 1,9 h al día**, y bajando a ~70 min diarios desde el mié 10, cuando PE desaparece. Es la mitad de lo que pedía el plan de noviembre.
- **El techo.** Más horas no compran más nota: R_j es cóncava (cada minuto extra rinde menos), E08 Deslauriers 2019 muestra que la sensación de aprender no sigue al aprendizaje, y la regla 6 fija el piso útil en 60 min. Pasar de ~2 h diarias es gastar en la parte plana de la curva y arriesgar la regla 8, que es la única que sostiene las otras nueve.

### 10.4 Lo que la evidencia dice del paro (y de los ocho días perdidos)

Jacquemin, Junker y Cubberley 2020 siguieron un paro universitario de ~3 semanas (Wright State) y **no encontraron diferencias en las notas** de 6 cursos. Lo que sí está medido es la pérdida por interrupción larga: Cooper et al. 1996, ~0,1 DE en verano, **concentrada en lo procedimental**. Traducido: los 8 días sin estudio del 21 al 28-11 no cuestan nota de examen, pero sí costaron los ejercicios de Micro, Macro y Econometría — exactamente los trozos que este plan pone primero. *La cifra de Cooper está extrapolada de escolares.*

### 10.5 Advertencias honestas

- Las cifras de retención vienen de experimentos controlados con listas de palabras y conceptos, no de PEP de economía; sirven para ordenar decisiones, no para predecir la nota.
- En `16-evidencia-olvido-y-paro.md` varias cifras están marcadas **parcial** (cita confirmada, cifra no) o **sec.** (solo fuente secundaria). El 80 % vs 36 % de Karpicke y Roediger 2008 es una de ellas.
- La maquinaria completa de `04-optimizacion.md` (vida media estimada, FSRS, bandido de Thompson) **no está corriendo**: necesita ~1.000 repasos registrados y hay un puñado. El reparto de este plan se hizo a mano con la regla voraz, que es la aproximación que ese mismo archivo propone mientras no haya datos.
