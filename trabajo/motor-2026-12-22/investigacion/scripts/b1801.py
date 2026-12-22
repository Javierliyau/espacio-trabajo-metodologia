from lib import *
U=units([("Derivatives: definition, limits, rules",1,4),("Implicit differentiation, inverses, exp and log",5,7),("Approximation, sketching, max-min, related rates",9,12),("Newton, mean value theorem, antiderivatives, differential equations",13,16),("Definite integrals, fundamental theorems, log/geometry applications",18,21),("Volumes, work, average, numerical integration",22,24),("Techniques of integration",26,30),("Parametric, arclength, surface, polar",31,32),("Indeterminate forms, improper integrals, series",34,37)])
e1=Q("1 10 m U1;2 25 m U1:.6,U2:.4;3 15 m U2;4 15 c U1;5 15 m U1 practica;6 10 m U1 practica;7 10 n U2")
e2=Q("1 15 m U3;2 20 m U3;3 20 m U3;4 15 m U3;5 20 m U4;6 10 n U4")
e3=Q("1 20 m U5;2 20 m U6 practica;3 20 m U6;4 20 m U6;5 20 n U5 practica")
p1=Q("a1 1 m U1:.5,U2:.5;a2 1 m U1;a3 1 m U1;a4 1 m U2;a5 1 m U1;a6 1 m U2;a7 1 m U1;a8 1 m U3;a9 1 m U1;a10 1 m U2;b1 1 m U1:.5,U2:.5;b2 1 m U1;b3 1 m U1;b4 1 m U2;b5 1 m U1;b6 1 m U1;b7 1 m U2")
p2=Q("a1 1 m U3;a2 1 m U3;a3 1 m U3;a4 1 m U3;a5 1 m U3;a6 1 m U3;a7 1 m U3;a8 1 m U4;a9 1 m U4;a10 1 m U4;a11 1 m U4")
p2b=Q("1 20 m U3;2 20 m U3;3 15 m U4;4 15 m U3;5 15 m U3:.33,U4:.67;6 15 m U4")
pa,pb=dist(p2),dist(p2b); p2m={k:round((pa.get(k,0)+pb.get(k,0))/2,3) for k in set(pa)|set(pb)}
p3=Q("1 1 m U5:.5,U7:.5;2 1 m U5;3 1 m U5;4 1 m U5;5 1 m U5;6 1 m U6;7 1 m U6;8 1 m U6;9 1 m U6")
T=tasks([("PS1",5,"U1"),("PS2",11,"U2:.37,U3:.63"),("PS3",14,"U3:.8,U4:.2"),("PS4",19,"U4:.73,U5:.27"),("PS5",22,"U5"),("PS6",26,"U6:.9,U7:.1"),("PS7",30,"U7"),("PS8",37,"U8:.55,U9:.45")])
save("18.01-fall2006.json",{"curso":"18.01","semestre":"Fall 2006","profesor":"David Jerison","url":"https://ocw.mit.edu/courses/18-01-single-variable-calculus-fall-2006/","area":"calculo","sesiones_total":37,"unidades":U,"tareas":T,
"pruebas":[P("Exam 1","parcial",7,["U1","U2"],e1,dist(p1)),P("Exam 2","parcial",16,["U3","U4"],e2,p2m),P("Exam 3","parcial",26,["U5","U6"],e3,dist(p3))],
"notas":"Calendario oficial OCW (alcance declarado por sesiones). Exam 3 leido desde la pauta manuscrita. Exam 4 y final real no publicados (solo practice final, no incluido). practica = promedio de las hojas de practica de cada examen; hojas sin puntaje se ponderan igual por pregunta. Fracciones de tareas estimadas con los puntos Part I/II y la etiqueta de clase de cada problema (aproximadas, +-0.1). Sesion de tarea = fecha de entrega. origen='practica' cuando hay un ejercicio de practica de la misma estructura (funcion distinta): criterio menos estricto que identico. Los PS remiten a ejercicios del course reader no leidos."})
