from _mk import *
un=U("Introducción y conceptos de cuentas nacionales:1-2;Mercado de bienes:3-3;Mercados financieros:4-4;IS-LM y IS-LM extendido:5-7;Mercado laboral y curva de Phillips:8-9;Modelo IS-LM-PC:11-12;Crecimiento:13-16;Economía abierta:17-21;Expectativas y precios de activos:22-24")
ta=T(("PS1",3,"1:.65,2:.35"),("PS2",6,"2:.4,3:.45,4:.15"),("PS3",8,"9:.3,4:.7"),("PS4",12,"5:.5,6:.5"),("PS5",15,"6:.3,1:.2,7:.5"),("PS6",19,"8:1"),("PS7",21,"8:1"),("PS8",24,"9:.6,7:.4"))
q1=Q("1A1 3 1 v|1A2 3 1 v|1A3 3 5 v|1A4 3 5 v|1A5 3 3 v|1A6 3 3 v|1A7 3 1 v|1A8 3 4 v|1A9 3 2 v|1A10 3 2 v|1B 3 1 m|2A1 4 3 c|2A2 4 3 m|2B1 4 4 m|2B2 8 4 m|2B3 8 4 n|2B4 4 4 m|2C1 8 4 m|2C2 5 4 n|2D1 4 4 m|2D2 6 4 m|2D3 8 4 n|2D4 4 4 n")
q2=Q("1.1 2.5 5 v|1.2 2.5 5 v|1.3 2.5 5 v|1.4 2.5 4 v|1.5 2.5 7 v|1.6 2.5 7 v|1.7 2.5 7 v|1.8 2.5 7 v|2.1 5 6 m|2.2 5 6 m|2.3 5 6 n|2.4 5 6 n|2.5 10 6 n|2.6 10 6 n|3.1 5 7 m|3.2 5 7 m|3.3 5 7 m|3.4 10 7 n|3.5 5 7 m|3.6 10 7 n")
q3=Q("1.1 3 9 v|1.2 3 9 v|1.3 3 9 v|1.4 3 8 v|2.1 4 9 n|2.2 4 9 n|3.1 3 9 m tarea|3.2 3 9 m tarea|3.3 4 9 n tarea|4.1 4 8 c|4.2 8 8 m|4.3 10 8 n|4.4 8 8 n|4.5 8 8 n|4.6 10 8 n|4.7 8 8 n|4.8 7 8 n|4.9 7 8 n")
save("14.02-spring2023","14.02","Spring 2023","No verificado","https://ocw.mit.edu/courses/14-02-principles-of-macroeconomics-spring-2023/","macro",25,un,ta,
 [P("Quiz 1","quiz",10,q1),P("Quiz 2","quiz",18,q2),P("Quiz 3","quiz",25,q3)],
 "Unidades armadas desde la lista de 25 clases en video (no hay página de calendario); las clases 10, 18 y 25 son repasos de quiz. Momento de quizzes: el syllabus dice tras clase 10, tras 18 y al final. Sesión de entrega de las PS estimada por contenido. Unidades definidas después de ver el encabezado de las pruebas en la misma sesión, pero tomadas de los títulos de clase. No se publican pruebas de práctica ni alcance formal (null). Suma Quiz 2 = 100, Quiz 1 = 100, Quiz 3 = 100. Origen 'tarea' solo en Q3 p3 (mismo ejercicio de inversión de PS3/PS8 con otros parámetros); el resto no se cotejó a fondo.")

un=U("Probabilidad: conjuntos, conteo, condicional y Bayes:1-3;Variables aleatorias y distribuciones (incl. conjuntas):4-7;Transformaciones y estadísticos de orden:9-11;Esperanza, varianza, covarianza y esperanza condicional:12-13;Distribuciones especiales:14-14;Ley de grandes números y TCL:15-17;Métodos de estimación y propiedades:17-18;Intervalos de confianza:19-20;Pruebas de hipótesis:21-23")
ta=T(("PS1",4,"1:1"),("PS2",6,"2:.8,1:.2"),("PS3",8,"2:1"),("PS4",10,"3:1"),("PS5",14,"3:.8,4:.2"),("PS6",16,"4:1"),("PS7",18,"5:.6,6:.4"),("PS8",20,"6:.4,7:.6"),("PS9",23,"8:.4,9:.6"))
a1=Q("1 30 1:.4,2:.4,5:.2 c|2 20 2 m|3 30 1 m|4 20 2 n")
a2=Q("1 24 5:.25,4:.25,6:.5 v|2 20 4 m|3 10 6:.5,4:.5 m|4 21 5:.5,4:.5 m|5 15 3 m|6 10 4 m")
a3=Q("1 25 4:.8,5:.2 m|2 25 7 m|3 15 8:.67,9:.33 m|4 20 9 m|5 15 9:.8,4:.2 m")
e1=Q("1 20 2 v|2 15 1 n|3 15 2 m|4 30 1 m|5 10 1 v")
e2=Q("1 15 4:.34,3:.33,5:.33 c|2 20 4:.8,1:.2 m|3 10 4 m|4 30 4:.4,3:.2,5:.2,6:.2 m|5 15 3:.7,6:.3 m")
e3=Q("1 15 9:.67,7:.33 v|2 25 7:.4,3:.2,8:.4 m|3 35 7:.45,9:.55 m|4 15 9 m")
save("14.30-spring2009","14.30","Spring 2009","Konrad Menzel","https://ocw.mit.edu/courses/14-30-introduction-to-statistical-methods-in-economics-spring-2009/","econometria",24,un,ta,
 [P("Exam 1","parcial",8,e1,reparto(a1),["U1","U2"]),P("Exam 2","parcial",16,e2,reparto(a2),["U3","U4","U5","U6"]),P("Exam 3","final",24,e3,reparto(a3),["U7","U8","U9"])],
 "Calendario oficial OCW. 'practica' = reparto por puntos del examen de Spring 2008 publicado junto a cada prueba (también sirve como señal de prueba de año anterior). Alcance declarado inferido: el syllabus dice que las pruebas no son acumulativas y el calendario las ubica. PS1 es imagen ilegible: se asigna a U1 por fecha. Fracciones de PS estimadas por conteo de preguntas (texto OCR ruidoso). Exam 1-3 2009 suman 90 puntos según enunciado. PS incluyen preguntas de libro (Bain & Engelhardt); origen desconocido.")
