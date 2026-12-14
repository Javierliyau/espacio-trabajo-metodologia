s=open('laminas.tex',encoding='utf8').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('Política editorial: evaluación ciega y datos abiertos a revisión','Política editorial: doble ciego y datos verificables')
r('minimum height=2.05cm','minimum height=2.45cm')
r('Fuentes y métodos disponibles si los evaluadores los piden','Fuentes y métodos a la vista si el evaluador los pide')
r('manuscritos recibidos en 2025',r'manuscritos recibidos\\ en 2025')
r('trata sobre América Latina',r'trata sobre\\ América Latina')
r(r'\cifra{1882}{primera planta moderna en el Río de la Plata, con capital británico}',r'\cifra{1882}{primera planta moderna de Sudamérica: Argentina, con capital británico}')
r(r'\cifra{35 \% a 60 \%}{parte del Río de la Plata en la exportación mundial de carne, 1890–94 a 1926–30}\\[4mm]',r'\cifra{35,4 a 60,5 \%}{del volumen mundial exportado sale del Río de la Plata (1890–94 a 1926–30)}\\[3mm]')
r(r'con capital británico}\\[4mm]',r'con capital británico}\\[3mm]')
r(r'{lo compraba el Reino Unido}',r'{de la producción la compraba el Reino Unido}')
r(r'{\color{gris}Cuotas de exportación tras la tercera (\%)}\\[-1mm]',r'{\color{gris}Cuotas de exportación tras la tercera (\%)}\\[1mm]')
r('height=4.75cm,xbar','height=4.6cm,xbar')
r('\\fontsize{8.6}{11.2}','\\fontsize{8.4}{11.2}')
open('laminas.tex','w',encoding='utf8').write(s)
