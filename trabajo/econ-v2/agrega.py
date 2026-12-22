import io
W = r"C:/Espacio de trabajo Metodologia de estudio/trabajo/econ-v2"
p = W + "/guiones.py"
s = io.open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)

# Etapa 2
rep("en la admisión 2026.\"\"\"", "en la admisión 2026.\nEn esta parte, David y yo mostramos cómo elegimos las variables.\"\"\"")
rep("y 0 en cualquier otro caso.\nLos unos son un 35,7 por ciento.", "y 0 en cualquier otro caso: si quedó más abajo, si no se matriculó o si no postuló.\nLos unos son 60.234, un 35,7 por ciento, y los ceros son el 64,3 restante.")
rep("con Lectora, Matemática 1, una electiva y promedio de notas.", "con Lectora, Matemática 1, una electiva y promedio de notas.\nAsí pasamos de 317.700 registros a 168.714 personas, y cada estudiante aparece una sola vez.")
rep("Por eso sale el ingreso per cápita.", "Por eso sale el ingreso per cápita, que tiene un 27,66 por ciento de faltantes.\nTambién sacamos el número de matriculados, porque se conoce después del resultado.")
rep("usamos el WOE y el Information Value.", "usamos el WOE y el Information Value.\nEl WOE compara, en cada tramo, cuántos unos y cuántos ceros hay, y el Information Value lo resume en un solo número.")
rep("En Matemática 1, por ejemplo, va de 5,5 a 71,4 por ciento.", "En Matemática 1, por ejemplo, parte en 5,5 por ciento en el tramo más bajo y llega a 71,4 en el más alto. Con las notas va de 13 a 50,6.")
rep("sobre ella, un 20,6.", "sobre ella, un 20,6. Con ese corte, la variable casi no pierde poder.")
rep("Luego revisamos la multicolinealidad con el VIF.", "Luego revisamos la multicolinealidad con el VIF, sobre las 12 variables que quedaban.")
rep("que es un dato observado, y sacamos el ingreso.", "que es un dato observado, y sacamos el ingreso, que sale de lo que declaran los inscritos.")
rep("y negativo en el técnico profesional y la edad.", "y negativo en el técnico profesional y la edad.\nCon estas ocho variables estimamos los modelos de la Etapa 3.")

# Etapa 3
rep("Separamos la base en 70 por ciento para entrenar y 30 para probar.", "Primero separamos la base: 70 por ciento para entrenar el modelo y 30 para probarlo, con la semilla 2026.\nQuedan 117.838 personas en entrenamiento y 50.876 en test, con casi la misma proporción de unos.")
rep("para que test no influya.\nAsí,", "para que test no influya. Por eso algunos cortes cambian un poco respecto de la Etapa 2.\nComo usamos WOE,")
rep("que solo saca la beca BEA.", "por AIC, que saca solamente la beca BEA y deja siete.")
rep("O sea, lo que aportaban ya está en los puntajes.\n", "O sea, lo que aportaban ya está en los puntajes.\nLa dependencia la defendimos en la Etapa 2, pero con los puntajes dentro del modelo ya no suma.\n")
rep("por el valor p.\"\"\"", "por el valor p. Una posible explicación de su signo es que quienes la rinden postulan a carreras más selectivas, pero es una hipótesis.\"\"\"")
rep("En KS y en Gini los modelos prácticamente empatan.", "Para elegir miramos ajuste, capacidad de ordenar y signos.\nEn KS y en Gini los cuatro modelos empatan, y el pseudo R cuadrado de McFadden también es casi igual, cerca de 0,14.")
rep("bastante mejor que elegir al azar.", "bastante mejor que elegir al azar. Eso equivale a un Gini de 0,477.")
rep("Bajar el corte a 0,32", "Predecir siempre un cero acertaría un 64,4, pero no encontraría a nadie.\nBajar el corte a 0,32")
rep("y en Matemática 1, en 3,6. Un punto más de notas la sube 10,9.", "y en Matemática 1, en 3,6. Un punto más de promedio de notas la sube 10,9.")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
