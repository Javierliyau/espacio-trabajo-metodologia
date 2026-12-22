from rep import *
U={"U1":"Oferta y demanda","U2":"Teoria del consumidor","U3":"Teoria del productor","U4":"Competencia, excedente, bienestar y comercio","U5":"Monopolio, oligopolio y juegos","U6":"Factores, intertemporal, incertidumbre e informacion","U7":"Equidad, eficiencia, externalidades e impuestos sociales"}
W,G='William Wheaton y Chia-Hui Chen','Jon Gruber'
ps=[
P(2007,'Fall 2007','Exam 1',W,Q("""1a 5 U6 decision-bajo-riesgo v;1b 5 U2 bienes-inferiores-giffen v;1c 5 U2 tms-en-el-optimo v;1d 5 U2 complementos-perfectos v;
2a 4 U1 elasticidad c;2b 6 U1 demanda-de-mercado c;3a 2 U6 actitud-ante-riesgo c;3b 6 U6 utilidad-esperada m;3c 2 U6 actitud-ante-riesgo c;3d 5 U6 decision-bajo-riesgo m;
4a 3 U1 equilibrio-de-mercado m;4b 6 U1 shock-oferta-demanda m;4c 4 U4 cambio-de-excedente c;4d 8 U1 equilibrio-con-politica m;4e 4 U4 comparar-politicas n;
5a 5 U2 optimo-consumidor m;5b 6 U2 optimo-tras-cambio-de-precio m;5c 4 U2 compensacion-de-ingreso m;5d 2 U2 compensacion-de-ingreso m;5e 2 U2 optimo-tras-cambio-de-precio m;5f 6 U2 efecto-sustitucion-ingreso c;5g 4 U2 efecto-sustitucion-ingreso n""")),
dict(P(2010,'SC (publicado Fall 2011; aplicacion estimada 2009-2010)','Exam 1',G,Q("""1a 4 U2 sustitutos-perfectos v;1b 4 U1 elasticidad v;1c 4 U2 bienestar-ante-cambio-de-precio v;1d 4 U1 shock-oferta-demanda v;
2a 5 U1 demanda-de-mercado m;2b 5 U1 equilibrio-de-mercado m;3a 2 U2 curvas-de-indiferencia c;3b 5 U2 optimo-consumidor m;3c 4 U2 optimo-tras-cambio-de-precio m;3d 4 U2 compensacion-de-ingreso m;3e 5 U2 optimo-consumidor m;3f 3 U2 comparar-bienestar-consumidor c;
4a 5 U1 equilibrio-de-mercado m;4b 5 U1 shock-oferta-demanda m;4c 5 U1 shock-oferta-demanda n;4d 5 U1 control-de-precios m;4e 5 U1 control-de-precios m;
5a 4 U2 tms c;5b 4 U2 tms c;5c 5 U2 optimo-consumidor m;5d 5 U2 optimo-tras-cambio-de-precio m;5e 4 U2 derivar-demanda m;5f 4 U2 optimo-tras-cambio-de-precio m;5g 4 U2 efecto-sustitucion-ingreso n;5h - U2 costo-de-politica c""")),anio_estimado=True),
P(2007,'Fall 2007','Exam 2',W,Q("""1a 5 U3 curvas-de-costo v;1b 5 U4 incidencia-de-impuesto v;1c 5 U3 firma-competitiva v;1d 5 U4 equilibrio-general v;
2a 4 U3 rendimientos-a-escala c;2b 4 U3 costo-fijo-hundido c;2c 4 U3 demanda-de-factores m;2d 3 U3 funcion-de-costos m;3a 4 U3 oferta-de-firma m;3b 6 U3 excedente-y-beneficio-productor c;
4a 4 U4 equilibrio-de-mercado m;4b 3 U4 control-de-precios m;4c 3 U4 cambio-de-excedente n;4d 3 U4 cambio-de-excedente n;4e 3 U4 costo-de-politica m;4f 8 U4 comparar-politicas n;
5a 4 U3 demanda-de-factores m;5b 2 U3 funcion-de-costos m;5c 6 U3 equilibrio-largo-plazo m;5d 3 U3 equilibrio-largo-plazo m;6a 2 U4 tms m;6b 5 U4 curva-de-contrato m;6c 8 U4 equilibrio-general m""")),
dict(P(2010,'SC (publicado Fall 2011; aplicacion estimada 2009-2010)','Exam 2',G,Q("""1a 4 U3 curvas-de-costo v;1b 4 U3 decision-de-cierre v;1c 4 U5 bienestar-monopolio v;1d 4 U5 colusion v;
2a 4 U3 funcion-de-costos m;2b 6 U3 oferta-de-firma m;2c 5 U3 equilibrio-de-mercado m;2d 7 U5 monopolio-optimo n;
3a 3 U5 monopolio-optimo m;3b 6 U5 monopolio-con-control-de-precio m;3c 6 U5 monopolio-con-control-de-precio n;3d 6 U5 monopolio-elasticidad n;3e 6 U5 cournot m;
4a 5 U3 oferta-de-firma m;4b 5 U3 excedente-y-beneficio-productor m;4c 2 U3 equilibrio-largo-plazo c;4d 3 U4 equilibrio-con-politica m;4e 6 U4 excedente-y-beneficio-productor m;4f 6 U3 equilibrio-largo-plazo m;4g 8 U4 comparar-politicas n""")),anio_estimado=True),
P(2023,'Fall 2023','Midterm',G,Q("""TF1 5 U2 complementos-perfectos v;TF2 5 U4 equilibrio-largo-plazo v;
C1 3 U2 restriccion-presupuestaria c;C2 5 U2 derivar-demanda m;C3 5 U2 curva-de-engel n;C4 10 U2 efecto-sustitucion-ingreso m;C5 5 U2 compensacion-de-ingreso m;C6 2 U2 optimo-consumidor c;C7 5 U2 comparar-bienestar-consumidor m;
S1 3 U3 funcion-de-costos m;S2 5 U3 oferta-de-firma m;S3 7 U3 funcion-de-costos m;L1 3 U3 oferta-de-firma m;L2 2 U4 oferta-agregada c;L3 5 U4 equilibrio-largo-plazo m;L4 5 U5 monopolio-optimo m;L5 5 U5 excedente-y-peso-muerto n;L6 7 U5 comparar-politicas n;L7 3 U5 control-de-precios c""")),
P(2007,'Fall 2007','Final',W,Q("""1a 5 U6 incentivos v;1b 5 U6 valor-presente v;1c 5 U4 control-de-precios v;1d 5 U6 mercado-de-trabajo-monopsonio v;1e 5 U7 externalidades v;
2 5 U5 equilibrio-de-nash c;3a 2 U5 funcion-de-costos m;3b 6 U5 monopolio-optimo m;3c 4 U5 optimo-social m;3d 4 U5 regulacion-de-monopolio n;3e 6 U5 subsidio-a-monopolio m;3f 3 U5 comparar-politicas c;
4a 5 U5 funciones-de-reaccion m;4b 5 U5 cournot m;4c 5 U5 stackelberg m;4d 5 U5 colusion m;4e 5 U5 colusion n;5a 7 U6 mercado-de-trabajo m;5b 8 U6 mercado-de-trabajo-sindicato m;5c 4 U6 mercado-de-trabajo-sindicato n""")),
dict(P(2010,'SC (publicado Fall 2011; aplicacion estimada 2009-2010)','Final',G,Q("""1a 4 U5 monopolio-con-control-de-precio v;1b 4 U6 valor-presente v;1c 4 U5 cournot v;1d 4 U6 mercado-de-capital v;1e 8 U7 eleccion-social v;1f 8 U2 preferencia-revelada n;1g 4 U2 elasticidad v;1h 4 U2 tms v;1i 4 U6 informacion-asimetrica v;1j 4 U7 impuestos-y-equidad c;
2a 5 U6 decision-bajo-riesgo m;2b 5 U6 decision-bajo-riesgo n;2c 10 U6 utilidad-esperada m;
3a 5 U3 isocuantas m;3b 5 U3 demanda-de-factores m;3c 6 U3 funcion-de-costos m;3d 8 U5 cournot m;3e 6 U6 valor-presente m;3f 8 U5 valor-de-fusion m;3g 7 U5 bertrand n;
4a 6 U6 oferta-de-trabajo-intertemporal m;4b 6 U6 efecto-sustitucion-ingreso c;4c 7 U6 valor-presente m;4d 7 U6 inversion-en-capital-humano m;4e 7 U6 inversion-en-capital-humano n;4f 7 U6 oferta-de-trabajo-impuestos n;
5a 6 U5 discriminacion-de-precios m;5b 6 U5 discriminacion-de-precios m;5c 8 U5 discriminacion-de-precios n""")),anio_estimado=True),
P(2023,'Fall 2023','Final',G,Q("""J1 2 U2 funcion-de-utilidad c;J2a 4 U2 curvas-de-indiferencia m;J2bcd 7 U2 supuestos-de-preferencias n;J3 8 U2 optimo-consumidor m;J4 14 U4 equilibrio-de-mercado m;J5 20 U7 bienestar-y-redistribucion n;
F1 3 U3 funcion-de-costos c;F2 8 U3 oferta-de-firma m;F3a 4 U3 oferta-de-firma m;F3b 4 U4 equilibrio-de-mercado m;F4a 6 U5 monopolio-optimo m;F4b 4 U5 impuesto-de-suma-fija m;F4c 5 U5 comparar-politicas n;F5a 7 U5 cournot m;F5b 4 U5 impuesto-de-suma-fija m;F5c 5 U5 comparar-politicas n;
P1 3 U6 valor-presente m;P2 6 U6 consumo-intertemporal m;P3 8 U6 consumo-intertemporal n;P4 4 U6 consumo-intertemporal m;P5 6 U6 decision-bajo-riesgo m;P6 2 U6 decision-bajo-riesgo c;P7 6 U6 utilidad-esperada n;
TF1 5 U3 firma-competitiva v;TF2 5 U5 monopolio-con-control-de-precio v;TF3 5 U4 ventaja-comparativa v;TF4 5 U4 equilibrio-largo-plazo v;TF5 5 U6 informacion-asimetrica v;SH 12 U7 impuesto-correctivo c""")),
]
save('rep-14.01.json','14.01','micro','https://ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2007/',U,ps,
"Fuentes OCW 14.01 Fall 2007, 14.01SC y 14.01 Fall 2023. Los examenes SC no traen fecha: anio=2010 es estimado (anio_estimado). Autor de los examenes SC no indicado (se anota el profesor del curso). Fall 2023 tiene un solo parcial (numero 'Midterm'), no homologo a Exam 1 ni 2, por eso solo entra en la cadena de Final. El examen Fall 2007 se publico como practica de SC. Puntos segun el enunciado; en Fall 2023 las etiquetas de sub-partes agrupan items. Etiquetas de un solo codificador. SC Exam 1: las subpartes de la pregunta 5 suman 30 y el encabezado dice 26; 3a=2 pts se dedujo del total.")
