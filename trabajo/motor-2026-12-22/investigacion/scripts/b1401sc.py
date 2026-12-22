from lib import *
U=units([("Supply and demand",1,3),("Consumer theory",4,7),("Producer theory",8,11),("Welfare economics",12,13),("Monopoly and oligopoly",14,17),("Topics in intermediate micro (factors, trade, uncertainty, capital)",18,22),("Equity and efficiency",23,26)])
e1=Q("1a 4 v U2;1b 4 v U1;1c 4 v U2;1d 4 v U1;2 10 m U1:.5,U2:.5;3 23 m U2;4 25 m U1;5 26 m U2")
e2=Q("1a 4 v U3;1b 4 v U3;1c 4 v U5:.6,U3:.4;1d 4 v U5;2 22 m U3:.68,U5:.32;3 27 n U5;4 35 m U3:.75,U4:.25")
fi=Q("1a 4 v U5;1b 4 v U6:.6,U2:.4;1c 4 v U5;1d 4 v U6;1e 8 v U7;1f 8 n U2;1g 4 v U2;1h 4 v U2;1i 4 v U6;1j 4 c U7;2 20 m U6;3 45 m U3:.36,U5:.64;4 40 m U2:.55,U6:.45;5 20 m U5")
p1=Q("1a 5 v U6;1b 5 v U2;1c 5 v U2;1d 5 v U2;2a 4 c U1;2b 6 c U1:.5,U2:.5;3 15 m U6;4 25 m U1:.8,U4:.2;5 29 m U2")
p2=Q("1a 5 v U3;1b 5 v U4:.5,U3:.5;1c 5 v U3;1d 5 v U4;2 15 m U3;3 10 m U3;4 24 m U4;5 15 m U3;6 15 m U4")
pf=Q("1a 5 v U6;1b 5 v U6;1c 5 v U6:.5,U4:.5;1d 5 v U6;1e 5 v U4;2 5 c U5;3 25 m U5;4 25 m U5;5 19 m U6")
T=tasks([("PS1",3,"U1"),("PS2",5,"U2"),("PS3",7,"U1:.07,U2:.93"),("PS4",10,"U3"),("PS5",12,"U3"),("PS6",14,"U4"),("PS7",16,"U5:.91,U6:.09"),("PS8",20,"U5:.48,U6:.52"),("PS9",24,"U4:.15,U6:.56,U7:.29")])
save("14.01SC-fall2011.json",{"curso":"14.01SC","semestre":"Fall 2011","profesor":"Jon Gruber","url":"https://ocw.mit.edu/courses/14-01sc-principles-of-microeconomics-fall-2011/","area":"micro","sesiones_total":26,"unidades":U,"tareas":T,
"pruebas":[P("Exam 1","parcial",7,["U1","U2"],e1,dist(p1)),P("Exam 2","parcial",17,["U3","U4","U5"],e2,dist(p2)),P("Final","final",26,["U1","U2","U3","U4","U5","U6","U7"],fi,dist(pf))],
"notas":"Unidades y orden de clases: estructura oficial del curso (no publica fechas); sesiones = orden de las 26 clases. Sesion de cada PS = posicion en esa estructura. Los PS son de Fall 2010 (reutilizados en SC) y los examenes parecen de 2009/2010, no de 2011. practica = reparto por puntos del examen Fall 2007 publicado como material del mismo examen (es la prueba de un ano anterior; profesor distinto: Wheaton); incluye temas fuera de alcance. Alcance declarado inferido de la posicion de cada examen en la estructura. Aranceles/comercio de politica clasificados en U4. Pregunta 'Problem removed' de PS4/6/7/8 excluida de las fracciones. Puntos verificados en el texto. origen: no se hallo ningun ejercicio casi identico."})
