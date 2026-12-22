import io, re
W = r"C:/Espacio de trabajo Metodologia de estudio/trabajo/econ-v2"

E2 = [
("Ana", "Portada", """Hola, somos Ana, David, Javier y Benjamín, y esta es la segunda etapa de nuestro trabajo de Econometría 2.
Queremos saber de qué depende quedar matriculado en una de las tres primeras preferencias, en la admisión 2026."""),
("Ana", "Base y variable dependiente", """Primero corregimos la base: ahora incluye a todos los que rindieron la PAES, aunque no hayan postulado. Por eso subimos a 168.714 estudiantes.
La variable dependiente vale 1 si la persona se matriculó en su preferencia 1, 2 o 3, y 0 en cualquier otro caso.
Los unos son un 35,7 por ciento."""),
("Ana", "Embudo de filtrado", """Este es el embudo de filtros. Nos quedamos con la promoción 2025 que rinde por primera vez, con Lectora, Matemática 1, una electiva y promedio de notas."""),
("Ana", "Análisis univariado", """Armamos 19 variables candidatas.
Si a una variable le falta más del 5 por ciento de los datos, no se usa. Por eso sale el ingreso per cápita.
No hay duplicados ni notas fuera de rango. Las edades altas son casos reales, así que no eliminamos a nadie."""),
("Ana", "WOE e Information Value", """Para medir cuánto predice cada variable usamos el WOE y el Information Value.
Las que tienen un valor menor que 0,02 se descartan: son las seis en gris.
Lectora y Matemática 1 tienen valores sospechosamente altos, pero se conocen antes de postular, así que se quedan.
Ahora sigue David."""),
("David", "Monotonía", """Gracias, Ana. Después revisamos la monotonía, o sea, que la proporción de unos suba o baje ordenadamente entre tramos.
En Matemática 1, por ejemplo, va de 5,5 a 71,4 por ciento.
Todas son monótonas, menos la edad, que primero sube y después baja."""),
("David", "Retramificación", """Por eso dejamos la edad con un solo corte, en 19 años. Bajo esa edad hay un 37,2 por ciento de unos, y sobre ella, un 20,6.
En la dependencia usamos juicio experto, con tres grupos: público, subvencionado y particular pagado. La proporción va subiendo, de 28,6 a 53,1 por ciento."""),
("David", "Multicolinealidad", """Luego revisamos la multicolinealidad con el VIF. Mientras alguna pasara de 2, sacábamos la más colineal en relación con lo que aportaba.
Salieron el puntaje NEM, el ranking y el porcentaje superior, que repiten la información de las notas.
En el tercer paso, la regla sacaba la dependencia, casi empatada con el ingreso del colegio. Por juicio experto dejamos la dependencia, que es un dato observado, y sacamos el ingreso."""),
("David", "Variables definitivas", """Así pasamos de 19 a 8 variables, con un VIF máximo de 1,73.
Esperamos signo positivo en los puntajes, las notas, el particular pagado, la beca BEA y rendir Matemática 2; y negativo en el técnico profesional y la edad."""),
("David", "Gracias", """Con esto cerramos la Etapa 2. Ahora Javier y Benjamín siguen con el modelo."""),
]

E3 = [
("Javier", "Portada", """Hola, soy Javier, y con Benjamín vamos a presentar la Etapa 3. Estimamos un modelo logit, que entrega la probabilidad de quedar en una de las tres primeras preferencias."""),
("Javier", "Partición y WOE", """Separamos la base en 70 por ciento para entrenar y 30 para probar.
Usamos las 8 variables en WOE, con los tramos calculados solo en entrenamiento, para que test no influya.
Así, todos los coeficientes deberían salir positivos."""),
("Javier", "Tres modelos", """Comparamos tres modelos.
M1 tiene las 8 variables. M2 sale de un stepwise, que solo saca la beca BEA. Y M3 lo armamos con juicio experto, con cinco: Lectora, Matemática 1, notas, técnico profesional y edad.
El de las seis con mayor Information Value es solo una referencia.
En naranjo están los problemas: signos al revés o variables no significativas."""),
("Javier", "Por qué salen tres variables", """¿Por qué dejamos fuera la dependencia, la beca BEA y Matemática 2?
Solas funcionan bien, pero al agregar los puntajes caen casi a cero o quedan negativas. O sea, lo que aportaban ya está en los puntajes.
El stepwise mantiene Matemática 2 porque decide por AIC y no por el valor p."""),
("Javier", "Selección del modelo", """En KS y en Gini los modelos prácticamente empatan.
Pero M3 tiene el menor BIC y es el único sin signos contrarios y con todas sus variables significativas. Por eso lo elegimos.
Ahora Benjamín muestra cómo funciona en test."""),
("Benjamín", "Validación en test", """Gracias, Javier. En test, el KS de M3 es 35,1 por ciento. La referencia es 35, así que la pasa, pero por poco.
El Gini cae solo 0,25 puntos respecto del entrenamiento, así que no hay sobreajuste.
Y por quintiles, lo predicho y lo observado difieren como máximo 3,6 puntos."""),
("Benjamín", "Curvas KS y ROC", """En las curvas, los modelos quedan uno encima del otro.
El KS es la mayor distancia entre las acumuladas de los unos y de los ceros. Y en la curva ROC, el área es 0,739, bastante mejor que elegir al azar."""),
("Benjamín", "Matriz de confusión", """En la matriz de confusión, el corte es la proporción de unos en entrenamiento, 0,358.
Acertamos el 66,1 por ciento de los casos y detectamos al 71,9 por ciento de quienes sí quedan, con una precisión de 51,7.
Bajar el corte a 0,32 detectaría más, pero con menos precisión."""),
("Benjamín", "Efecto parcial promedio", """¿Cuánto pesa cada variable? Ponemos a todos en un mismo tramo y promediamos la probabilidad.
En Lectora, pasar del primer al último tramo la sube 38,2 puntos; en Matemática 1, 32,3; y en notas, 17,2.
El técnico profesional y la edad la bajan bastante menos."""),
("Benjamín", "Odds ratios y efectos marginales", """En unidades normales, con un modelo auxiliar, 100 puntos más en Lectora suben la probabilidad en 7,2 puntos, y en Matemática 1, en 3,6. Un punto más de notas la sube 10,9.
Venir de un técnico profesional la baja 5,7, y un año más de edad, 1,3."""),
("Benjamín", "Conclusión y límites", """Para cerrar, elegimos M3, con un KS de 35,1 por ciento y un Gini de 0,477.
Sus límites: el KS pasa por poco, la precisión es moderada y entre los ceros hay personas que ni postularon. Además, son asociaciones, no causas.
Muchas gracias."""),
]
