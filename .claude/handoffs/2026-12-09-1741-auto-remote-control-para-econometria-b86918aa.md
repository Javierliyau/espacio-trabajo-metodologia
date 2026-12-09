---
tema: remote-control-para-econometria
fecha: 2026-12-09 17:41
resumen: (auto, fin de sesion) ultimo pedido: Explícame no un caso todas estas preguntas teóricas
---
Handoff automatico de la sesion `b86918aa-ef08-4565-ae4c-d0848c1f3138` («Remote control para econometría»), 11 llamadas, contexto final 86.2k. Es mecanico: no interpreta decisiones. Si existe un handoff manual del mismo tema, manda ese.

## Ultimos pedidos del usuario
- ACTIVA EL REMOTE CONTROL PARA TRBAJAR EN ECONOMETRIA
- Ayúdame con las dos
- Explícame no un caso todas estas preguntas teóricas

## Archivos creados o editados (leer primero los relevantes, por rango)
- (ninguno)

## Ultima respuesta de Claude (recortada)

Te explico las cinco preguntas usando los datos de la P4 (el DiD del transporte escolar en la comuna A, con la comuna B de control).

---

## P4 f) Controles W y errores agrupados (2 pts)

**Idea clave:** cada herramienta resuelve un problema distinto. Los controles W mejoran el **estimador**; el agrupamiento corrige el **error estándar**.

**Controles W (edad, sexo, nivel socioeconómico):**
- El DiD no los necesita para identificar el efecto, porque lo que elimina el sesgo es el supuesto de tendencias paralelas.
- Sirven para dos cosas:
  1. **Más precisión:** explican parte de la varianza de la asistencia, así que el residuo se achica y baja el error estándar de β̂₃.
  2. **Controlar cambios de composición:** si después de 2024 llegaron a A más alumnos de bajo nivel socioeconómico (que faltan más), sin W eso se mezclaría con el efecto del programa.

**Errores agrupados por colegio:**
- Los alumnos de un mismo colegio comparten shocks (un profesor, un brote de gripe, un paro), así que sus errores **están correlacionados**.
- MCO trata a cada alumno como información independiente y **subestima los errores estándar**: los z quedan inflados y se rechaza H₀ demasiado seguido.
- Agrupar por colegio **no cambia β̂₃**, solo corrige la inferencia.

**Respuesta modelo:** «W sirve para ganar precisión y controlar cambios en la composición de los alumnos. El agrupamiento corrige los errores estándar, porque los alumnos de un mismo colegio comparten shocks y sin él la significancia qued
