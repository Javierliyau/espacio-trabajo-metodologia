from lib import *
U=units([("Counting and probability basics",1,2),("Conditional probability, independence, Bayes theorem",3,3),("Discrete random variables, expectation, variance",4,5),("Continuous random variables, transformations, LLN and CLT",5,6),("Joint distributions, covariance, correlation",7,7),("Likelihood, MLE, discrete Bayesian updating",10,12),("Continuous priors, conjugacy, probability intervals",13,16),("Significance testing (NHST)",17,20),("Confidence intervals and bootstrap",22,24),("Linear and multiple regression",26,26)])
def eq(s): return Q(";".join(f"{i} 1 n {m}" for i,m in enumerate(s.split(),1)))
e1=Q("1a 4 c U4;1b 6 c U1:.5,U2:.5;2 15 m U1;3 25 m U2:.6,U5:.4;4 10 m U2;5 25 m U5:.8,U4:.2;6 10 m U4")
e2=Q("I1 10 c U6:.5,U8:.5;I2 6 a U8;I3 3 c U8;I4 3 a U7;I5 4 c U7;II1 12 m U6;II2 15 m U7;II3 12 m U6;II4 15 n U8;II5 15 n U8")
ef=Q("C1 4 a U3;C2 4 a U1;C3 6 v U2;C4 4 a U6;C5 3 a U6;C6 4 c U6;C7 2 a U8;C8 6 a U8;C9 5 a U8;C10 8 v U8:.5,U9:.5;C11 2 a U4;C12 4 c U8;C13 8 a U4;C14 2 a U7 practica;C15 2 v U9;C16 2 a U8 practica;C17 2 a U5;C18 2 v U10;P1 15 m U1:.5,U3:.5;P2 16 m U4;P3 25 m U3:.4,U5:.6;P4 20 m U3;P5 10 m U6;P6 15 m U6 practica;P7 30 m U6;P8 20 n U8;P9 20 n U8:.75,U9:.25;P10 20 m U4:.5,U9:.5;P11 10 m U8;P12 20 n U10 practica;P13 15 n U9 practica")
def avg(*ds): return {k:round(sum(d.get(k,0) for d in ds)/len(ds),3) for k in set().union(*ds)}
p1a=dist(eq("U1 U1 U2 U2 U2 U4 U3 U4 U3 U4 U5 U4 U4 U1 U2 U3 U4 U3"))
p1b=dist(eq("U1 U1 U2 U2 U3 U4 U4 U4 U5 U5 U4 U1 U1 U2 U3"))
p2a=dist(eq("U8 U8 U8 U6 U6 U6 U6 U6 U6 U6 U6 U6 U7 U7 U7 U7 U8 U8 U6:.5,U8:.5"))
p2b=dist(eq("U8:.5,U6:.25,U7:.25 U6 U6 U7 U8 U8 U8"))
pf=dist(eq("U3 U6 U7 U8 U9 U1 U2 U3 U4 U5 U6 U7 U6 U7 U8 U9 U1 U2 U3 U4 U4 U4 U2:.5,U6:.5 U5 U4:.5,U9:.5 U6 U10 U9 U9 U8 U7"))
T=tasks([("PS1",3,"U1"),("PS2",5,"U2:.73,U1:.27"),("PS3",6,"U2:.18,U3:.39,U4:.43"),("PS4",8,"U4"),("PS5",9,"U5"),("PS6",12,"U6:.75,U10:.25"),("PS7",16,"U6:.83,U7:.17"),("PS8",18,"U8"),("PS9",20,"U8"),("PS10",24,"U8"),("PS11",26,"U9")])
save("18.05-spring2022.json",{"curso":"18.05","semestre":"Spring 2022","profesor":"Jeremy Orloff, Jonathan Bloom","url":"https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/","area":"proba","sesiones_total":27,"unidades":U,"tareas":T,
"pruebas":[P("Exam 1","parcial",8,["U1","U2","U3","U4","U5"],e1,avg(p1a,p1b)),P("Exam 2","parcial",21,["U6","U7","U8"],e2,avg(p2a,p2b)),P("Final","final",27,None,ef,pf)],
"notas":"sesion = numero de clase del calendario (C1-C27). practica: reparto por pregunta con peso igual (practice 1a+1b, 2a+2b, practice final). Puntaje por cheat sheet (5 pts) excluido. Tareas: fraccion por puntos de cada problema; sesion de entrega aproximada desde la semana. origen='practica' solo en 5 preguntas del final con ejercicio casi identico en practice final; no se compararon las demas contra psets/lecturas (desconocido). Alcance de Exam 2 declarado por las unidades 2 y 3 del curso."})
