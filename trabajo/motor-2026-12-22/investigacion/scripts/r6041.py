from ex6041 import *
import rep
def lab(qs,s):
    t=s.split(); assert len(t)==len(qs),(len(t),len(qs),t[:3])
    return [{"n":q["n"],"puntos":None if q["puntos"] is None else (int(q["puntos"]) if q["puntos"]==int(q["puntos"]) else q["puntos"]),
             "unidad":max(q["unidades"],key=q["unidades"].get),"tipo_ejercicio":x,"formato":q["formato"]} for q,x in zip(qs,t)]
L={
'q1s09':"propiedades-de-eventos prob-urnas independencia-condicional-verificar binomial-condicional conteo-reparto independencia-verificar geometrica-sin-memoria pmf-conjunta-independencia esperanza-por-indicadores suma-de-bernoulli prob-condicional verificar-independencia conteo conteo valor-esperado pmf-derivar pmf-marginal pmf-marginal independencia-verificar prob-total esperanza-geometrica binomial-negativa-esperanza pmf-condicional pmf-tiempo-de-parada",
'q1f09':"prob-conjunta binomial-pmf bayes prob-total conteo geometrica-pmf geometrica-esperanza-varianza suma-de-geometricas pmf-conjunta independencia-verificar",
'q1f10':"pmf-media-varianza-binomial esperanza-condicional varianza-condicional conteo-condicional uniforme-discreta-pmf bayes comparar-dos-va prob-condicional probar-o-contraejemplo-independencia independencia-condicional-verificar varianza-de-suma",
'q2s08':"estadisticos-de-orden-comparar propiedades-de-esperanza convolucion maximo-de-uniformes esperanza-por-indicadores suma-de-poisson transformada tcl-aproximar varianza-de-producto densidad-primera-ocurrencia sin-memoria-condicional verificar-independencia convolucion aproximar-probabilidad-pequena tcl-aproximar prob-total-mixta varianza-total densidad-posterior valor-esperado densidad-derivada",
'q2f09':"densidad-conjunta-constante densidad-marginal densidad-condicional esperanza-condicional densidad-condicional-dado-evento densidad-derivada esperanza-condicional-como-va esperanza-iterada media-varianza-iterada media-varianza-iterada covarianza densidad-posterior normal-derivada-probabilidad max-min-cdf estadisticos-de-orden-densidad",
'q2f10':"media-varianza-combinacion-lineal prob-comparacion-va densidad-condicional convolucion densidad-condicional-grafico esperanza-iterada densidad-conjunta bayes-mixto normal-intervalo varianza-total no-correlacion-verificar independencia-verificar",
'fs09':"vf-convergencia vf-estimadores vf-estimadores poisson-llegadas-condicional ctmc-estado-estacionario markov-estado-estacionario varianza-condicional intervalo-confianza-t razon-de-verosimilitud carreras-poisson-tiempo carreras-poisson-quien-primero carreras-poisson-tiempo ley-grandes-numeros-limite chebyshev-tamano-muestra tcl-aproximar intervalo-confianza maxima-verosimilitud markov-clasificar-estados markov-n-pasos markov-convergencia markov-absorcion markov-tiempo-esperado estimador-limite estimador-limite",
'ff09':"densidad-conjunta-constante densidad-marginal esperanza-varianza-condicional covarianza markov-clasificar-estados markov-n-pasos markov-existencia-estacionario markov-absorcion markov-absorcion poisson-fusion suma-aleatoria tcl-aproximar carreras-poisson-quien-primero incidencia-aleatoria incidencia-aleatoria esperanza-iterada varianza-total llse map prueba-de-hipotesis",
'ff10':"markov-n-pasos markov-estado-estacionario markov-nueva-cadena markov-propiedad-verificar bayes-en-transicion markov-primer-paso markov-convergencia markov-convergencia poisson-conteo poisson-esperanza-condicional densidad-tiempo-llegada densidad-conjunta poisson-esperanza-condicional poisson-esperanza-condicional poisson-fusion poisson-tiempo-total poisson-al-menos-uno poisson-dado-total chebyshev-markov-cota maxima-verosimilitud tcl-enunciar intervalo-confianza esperanza-valor llse",
}
src={'q1s09':q1s09,'q1f09':q1f09,'q1f10':q1f10,'q2s08':q2s08,'q2f09':q2f09,'q2f10':q2f10,'fs09':fs09,'ff09':ff09,'ff10':ff10}
meta={'q1s09':(2009,'Spring 2009','Exam 1'),'q1f09':(2009,'Fall 2009','Exam 1'),'q1f10':(2010,'Fall 2010','Exam 1'),
'q2s08':(2008,'Spring 2008','Exam 2'),'q2f09':(2009,'Fall 2009','Exam 2'),'q2f10':(2010,'Fall 2010','Exam 2'),
'fs09':(2009,'Spring 2009','Final'),'ff09':(2009,'Fall 2009','Final'),'ff10':(2010,'Fall 2010','Final')}
ps=[rep.P(*meta[k],None,lab(src[k],L[k])) for k in meta]
names={u["id"]:u["nombre"] for u in U}
rep.save('rep-6.041.json','6.041','proba','https://ocw.mit.edu/courses/6-041-probabilistic-systems-analysis-and-applied-probability-fall-2010/',names,ps,
"profesor=null: los enunciados no dicen quien dicto ni redacto cada semestre, asi que no separa mismo/distinto profesor. Semestres anteriores son los publicados como practica en Fall 2010. unidad = la de mayor fraccion (empates: la primera). Falta la pregunta 1 del final Fall 2009; puntos null en Exam 1 Spring 2009 Q2/Q3. Etiquetas de un solo codificador.")
