P="C:/Users/javie/AppData/Local/Python/pythoncore-3.14-64/python.exe"; S="C:/Espacio de trabajo Metodologia de estudio/trabajo/pep1-micro/pistas2.py"; export PYTHONIOENCODING=utf-8
K='\b(prueba|pruebas|pep|controles|el control|un control|examen|voy a preguntar|les puedo preguntar|preguntarles|comentes?|verdadero|falso|énfasis|acuérdense|recuerden|recordar|súper importante|muy importante|lo más importante|fundamental|no olviden|no se olviden|anoten|ojo)\b'
"$P" "$S" $1 $2 "$K" | tail -c +$3
