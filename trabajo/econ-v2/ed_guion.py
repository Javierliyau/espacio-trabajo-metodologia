import io
p = 'guiones.py'
s = io.open(p, encoding='utf-8', newline='').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
rep('En naranjo están los problemas: signos al revés o variables no significativas.',
    'En naranjo están los problemas: signos al revés o variables no significativas. M3 es el único que no tiene ninguno.')
rep('Para elegir miramos ajuste, capacidad de ordenar y signos.',
    'El criterio fue mayor KS y Gini. Si el Gini difiere en menos de 2 puntos, gana el que tiene menos variables, con signos correctos y significativas.')
rep('es la proporción de unos en entrenamiento, 0,358.',
    'es la proporción de unos en entrenamiento, 0,358, en vez de 0,5.')
rep('El técnico profesional y la edad la bajan bastante menos.',
    'El técnico profesional y la edad la bajan bastante menos. O sea, lo que más mueve la probabilidad son Lectora y Matemática 1.')
rep('Venir de un técnico profesional la baja 5,7, y un año más de edad, 1,3.',
    'Venir de un técnico profesional la baja 5,7, y un año más de edad, 1,3.\nEn odds ratio, 100 puntos más en Lectora multiplican las chances por 1,45. En resumen, puntajes y notas las suben; técnico profesional y edad las bajan.')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
