from rep import *
U={"U1":"Eliminacion, LU, inversas y sistemas cuadrados","U2":"Nucleo, columna, rango y solucion de Ax=b","U3":"Independencia, base, dimension, cuatro subespacios y espacios vectoriales","U4":"Ortogonalidad, proyecciones y minimos cuadrados","U5":"Determinantes","U6":"Autovalores y autovectores"}
S,E='Gilbert Strang','Alan Edelman'
ps=[
P(2013,'Spring 2013','Exam 1',S,Q("""1a - U1 reconstruir-A-desde-eliminacion c;1b - U2 base-nucleo c;1c - U2 base-columna c;
2a - U2 reconstruir-R-desde-soluciones n;2b - U2 base-columna c;2c - U2 solucion-completa c;2d - U2 combinacion-de-columnas c;
3a - U3 base-espacio-de-matrices n;3b - U2 ecuacion-matricial m;3c - U2 solucion-completa m""",{"1":30,"2":40,"3":30})),
P(2014,'Spring 2014','Exam 1',S,Q("""1a 11 U2 base-nucleo c;1b 11 U3 base-nucleo-izquierdo c;1c 11 U3 dimensiones-subespacios n;
2a 11 U2 rango-con-parametro c;2b 11 U2 condicion-solubilidad-b m;2c 11 U2 solucion-completa m;
3a 11 U2 reconstruir-R-desde-soluciones n;3b 11 U3 dimensiones-subespacios n;3c 1 U3 base-espacio-de-matrices c;3d 11 U3 argumento-columna-rango n""")),
P(2014,'Fall 2014','Exam 1',E,Q("""1a - U1 factorizar-LU m;1b - U1 resolver-sistema m;1c - U1 singularidad-con-parametro c;1d - U2 numero-soluciones-con-parametro n;1e - U2 numero-soluciones-con-parametro n;
2a - U3 subespacio-si-no n;2b - U3 subespacio-si-no n;2c - U3 subespacio-si-no n;2d - U3 subespacio-si-no n;2e - U3 subespacio-si-no n;
3a - U2 base-nucleo c;3b - U2 solucion-completa m;3c - U2 condicion-solubilidad-b m;3d - U3 dimensiones-subespacios c;3e - U3 base-cuatro-subespacios c;
4a - U3 vf-subespacios v;4b - U3 vf-subespacios v;4c - U3 vf-subespacios v;4d - U3 vf-subespacios v;4e - U3 vf-subespacios v""")),
P(2015,'Spring 2015','Exam 1',S,Q("""1a - U2 base-columna c;1b - U2 base-nucleo c;1c - U3 base-fila c;1d - U2 solucion-completa m;
2a - U3 ejemplo-o-imposible n;2b - U3 ejemplo-o-imposible n;2c - U3 vf-subespacios v;2d - U3 argumento-independencia c;
3a - U2 construir-matriz-con-subespacio n;3b - U3 argumento-columna-rango n;3c - U3 ejemplo-o-imposible n;3d - U3 subespacio-si-no n""",{"1":36,"2":32,"3":32})),
P(2013,'Spring 2013','Exam 2',S,Q("""1a - U4 rango-de-proyeccion n;1b - U4 nucleo-de-proyeccion n;1c - U4 gram-schmidt m;1d - U4 mostrar-propiedad-ortogonal n;
2a - U5 det-numerico m;2b - U5 det-volumen c;2c - U5 inversa-por-cofactores m;
3a - U4 matriz-proyeccion m;3b - U4 matriz-proyeccion m;3c - U4 minimos-cuadrados m""",{"1":30,"2":30,"3":30})),
P(2014,'Spring 2014','Exam 2',S,Q("""1a 6 U4 matriz-proyeccion m;1b 6 U4 nucleo-de-proyeccion c;1c 6 U4 espacio-fila-de-proyeccion c;1d 6 U5 det-de-proyeccion c;
2a 11 U4 propiedad-minimos-cuadrados n;2b 7 U4 mc-con-Q-ortonormal m;2c 7 U4 mc-con-Q-ortonormal m;
3a 17 U5 det-con-parametro-por-cofactores m;3b 5 U5 det-con-parametro-por-cofactores m;3c 3 U5 det-derivada m;
4a 6 U4 proyectar-vector m;4b 7 U4 gram-schmidt m;4c 6 U4 proyectar-vector m;4d 7 U4 vf-minimos-cuadrados v""")),
P(2014,'Fall 2014','Exam 2',E,Q("""1a - U4 gram-schmidt m;1b - U4 factorizar-QR m;1c - U4 proyectar-vector m;1d - U4 proyectar-vector c;1e - U4 minimos-cuadrados m;
2a - U5 det-numerico m;2b - U5 inversa-por-cofactores m;2c - U6 autovector-por-estructura n;2d - U6 calcular-autovalores m;2e - U4 matriz-proyeccion c;
3a - U5 det-area c;3b - U6 autovalor-con-parametro c;3c - U6 diagonalizar m;3d - U6 potencia-de-matriz m;3e - U6 potencia-de-matriz n;
4a - U6 calcular-autovalores c;4b - U5 det-desde-autovalores c;4c - U6 calcular-autovectores m;4d - U6 calcular-autovectores m;4e - U6 limite-markov m""")),
P(2015,'Spring 2015','Exam 2',S,Q("""1a - U4 ajuste-recta-mc c;1b - U4 minimos-cuadrados m;1c - U4 proyectar-vector m;
2a - U4 matriz-proyeccion m;2b - U6 autovectores-de-proyeccion n;2c - U4 gram-schmidt n;
3a - U5 det-con-columnas-ortonormales n;3b - U5 inversa-por-cofactores n;3c - U6 calcular-autovectores m""",{"1":33,"2":34,"3":34})),
]
save('rep-18.06.json','18.06','otro','https://web.mit.edu/18.06/www/old.shtml',U,ps,
"Algebra lineal. Solo Exam 1 y 2 (Exam 3 y final no leidos). Profesor tomado del encabezado o del indice del curso (Spring 2013 y Fall 2014 no traen nombre en el PDF). puntos=null donde el PDF solo da el total del problema (puntos_problema). Texto leido desde las pautas. Etiquetas de un solo codificador, asignadas viendo los 8 examenes a la vez.")
