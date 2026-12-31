s=open('nb1.py',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("- **Atípicos y quiebres:** las mayores caídas son de 2020. No es un error de datos: es un cambio de nivel que dura más de un año.","- **Atípicos:** las caídas grandes de abril de 2018 y 2019 son parte del patrón estacional. Las de abril y octubre de 2020 no: la mora no se recupera en los meses siguientes.\n- **Quiebre:** 2020 no es un error de datos, es un cambio de nivel que dura más de un año.")
r("Con varios cortes, los dos SARIMA quedan casi iguales y le ganan al último valor. Conclusión: **importa modelar la estación; el orden exacto importa menos**, y una sola prueba de 12 meses decide en parte por azar.","Con 11 cortes, los dos SARIMA quedan iguales (0,293), le ganan al último valor (0,350) y **empatan con repetir el año anterior** (0,293). Conclusión: lo que ayuda es la estación, no el orden exacto, y una sola prueba de 12 meses decide en parte por azar.")
r("3. En los 12 meses de prueba apenas superó a repetir el último dato.","3. En los 12 meses de prueba apenas superó a repetir el último dato, y en 11 cortes distintos empató con repetir el año anterior.")
open('nb1.py','w',encoding='utf8').write(s)
