import re
f='C:/Proyecto Metodologia de estudio/datos/material/microeconomia-ii/2026-12-12-prediccion-final-pep-1-mundaca-v3.tex'
t=open(f,encoding='utf-8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
r(r"Desarrollos y matemático le ganan a la referencia en los dos controles. \textbf{Los comentes pierden en los dos}: tenías razón en que ahí está lo que hay que mejorar.",
  r"Desarrollos y matemático le ganan a la referencia en los dos controles. \textbf{Los comentes son el bloque débil en los dos}: en el Control 1 por mucho, y en el Control 2 por poco y con dos preguntas sin dato. Tenías razón en que ahí está lo que hay que mejorar.")
r(r"Nadie quiere desviarse solo, pero existe otro resultado que mejora a ambos. Dos aerolíneas terminan con tarifas medias $(4,4)$ aunque con tarifas altas ganarían $(6,6)$.",
  r"Nadie quiere desviarse solo, pero existe otro resultado que mejora a ambos. Si en la matriz de §6.1 solo se pudiera elegir tarifa alta o media, Media sería dominante para las dos aerolíneas y terminarían en $(4,4)$, aunque con tarifas altas ganarían $(6,6)$.")
r("Empieza por lo que más puntos da: desordenar eso ya te costó caro antes.","Empieza por lo que más puntos da.")
r(r"cerca del 52\,\%} de los puntos",r"cerca del 51\,\%} de los puntos")
# caja de exactitud pasa a ser la seccion 8, antes de la PEP armada
i=t.index(r"\begin{clave}"+"\n"+r"\textbf{Qué tan exacta es"); j=t.index(r"\end{clave}",i)+len(r"\end{clave}")
caja=t[i:j]; t=t[:i].rstrip()+"\n\n"+t[j:].lstrip()
caja=caja.replace(r"\textbf{Qué tan exacta es esta predicción}"+"\n","").replace("La PEP armada de §8","La PEP armada de §9")
r(r"\section*{8. La PEP armada: mi mejor apuesta}", r"\section*{8. Qué tan exacta es esta predicción}"+"\n"+caja+"\n\n"+r"\newpage"+"\n"+r"\section*{9. La PEP armada: mi mejor apuesta}")
r(r"\section*{9. Plan de uso hasta el jueves}",r"\section*{10. Plan de uso hasta el jueves}")
r(r"\section*{10. Pauta de la PEP armada",r"\section*{11. Pauta de la PEP armada")
a=t.index(r"Lun 14, tarde &"); b=t.index(r"\bottomrule",a)
t=t[:a]+r"""Dom 13 (μ4) & H1 a H4 de §7 tapados, por escrito. Comodín: L1 a L4 & 3 de 4\\
Lun 14 (μ5, μ6) & §5 tapando la solución: (a), (b) y elasticidades con Rapa Nui; después, el matemático de la PEP de 2026-1. Luego la matriz de §6.1 & 16 de 20\\
Mar 15 (ensayo) & La PEP armada de §9 con reloj, y corregir con §11. Después, §6.2 y §6.3 tapados & 42 de 60\\
Mié 16 (repaso) & Solo lo que falló el martes, más L1 a L7. Nada nuevo & 6 de 7\\
Jue 17 & 10 minutos: recuadro de la página 1, fórmulas de §5.2 y las seis trampas de §3 & ---\\
""".replace("μ",r"$\mu$")+t[b:]
r("Las sesiones siguen el formato que te gustó: intento tapado, guía con preguntas donde falle, explicarlo con tus palabras y cerrar con Rapa Nui.","La meta del martes es 42 porque con 42 de 60 sacaste el 5,2 del Control 1. Las sesiones siguen el formato que te gustó: intento tapado, preguntas guía donde falle, explicarlo con tus palabras y cerrar con Rapa Nui.")
open(f,'w',encoding='utf-8',newline='\n').write(t)
