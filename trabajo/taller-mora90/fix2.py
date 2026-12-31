s=open('nb2.py',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("Cerca: 10,946 → 11,076 (+0,131)","Cerca: 10,946 → 11,076 (+0,130)")
r("DiD = 0,131 − 0,193","DiD = 0,130 − 0,193")
r("suele subir a comienzos de año y bajar hacia noviembre","suele subir a comienzos de año y bajar hacia fin de año")
r("la antigüedad promedio de las casas cercanas vendidas cayó mucho entre 1978 y 1981.","la antigüedad promedio de las casas cercanas vendidas cayó de 40 a 28 años entre 1978 y 1981 (en las lejanas, de 13 a 9).")
r("'@@A7@@'","""'''**Pauta**
- (1) Reestimar con los 197 datos y volver a la unidad original con `exp`.
- (1) Con (0,1,3)(1,0,0)₁₂: **9,4 % en diciembre de 2026 y 9,8 % en julio de 2027**, IC 95 % de 7,0 % a 13,7 % al final. El intervalo se abre con el horizonte porque *d* = 1.
- (1) Ventana 2022+, donde gana (0,1,1)(1,0,0)₁₂: 9,2 % y 10,0 %, IC de 8,5 % a 11,7 %. El mensaje es parecido y el intervalo más angosto, porque no incluye el salto de 2020. Dos cuidados: se estima con pocos datos y, al reestimar, el MA(1) deja de ser significativo (p = 0,25).
- Si elegiste (0,1,3)(1,0,1)₁₂, debería darte 8,9 % en diciembre y 9,7 % en julio.'''""")
r("'@@A8@@'","""'''**Pauta** (ejemplo de respuesta completa)

La desocupación fue de 9,5 % en julio de 2026. Se espera que siga en torno a ese nivel durante los próximos 12 meses y llegue a cerca de 9,8 % en julio de 2027. No hay señales de que vuelva pronto al 7 % de antes de la pandemia. La incertidumbre es alta: el valor podría estar entre 7,0 % y 13,7 %. Limitaciones: el modelo solo usa la historia de la tasa, sin crecimiento ni salarios; y en los 12 meses de prueba, repetir el valor del año anterior acertó más.

- (1) Qué se espera, con cifra y fecha. (1) Qué tan incierto es, con el intervalo. (1) Dos limitaciones concretas de **este** ejercicio, no genéricas.'''""")
open('nb2.py','w',encoding='utf8').write(s)
