from pathlib import Path
T = Path("C:/Proyecto Metodologia de estudio/datos/agenda/tarjetas")
f = T / "historia-economica-mundial.md"
viejo = f.read_text(encoding="utf-8")
assert "## HI01" in viejo and "## HI05" not in viejo
cuerpo = viejo[viejo.index("## HI01"):]
(T / "reserva").mkdir(exist_ok=True)
(T / "reserva" / "historia-pep1.md").write_text("""# Reserva · Historia, materia de la PEP 1

ramo: Historia Económica Mundial
prueba: PEP 1

**Estas tarjetas no se programan**: `repaso.py` solo lee los archivos de `tarjetas/`, no los de esta carpeta. La Gran Depresión entró en la PEP 1.
Si el profesor dice que la PEP 2 es acumulativa, se copian desde «## HI01» al final de `../historia-economica-mundial.md`.

Fuentes: láminas 8 (La Gran Depresión) y 9B (La crisis de 1929 y América Latina) de C. Robles. Las cifras son las de esas láminas.

""" + cuerpo, encoding="utf-8", newline="\n")

nuevo = """# Tarjetas · Historia Económica Mundial

ramo: Historia Económica Mundial
prueba: PEP 2

Fuentes: las lecturas obligatorias de los temas 6 y 7 del programa, con la página del libro. L11 Kenwood y Lougheed · L12 y L14 Eichengreen · L13 Brandt y Rawski (`datos/material/historia-economica-mundial/`).
**Alcance de la PEP 2 sin confirmar, y no salen de láminas:** no hay ninguna posterior a la 9B. Cuando lleguen, se ajustan al énfasis del profesor.
Las de la Gran Depresión (HI01 a HI04) están en `reserva/historia-pep1.md`: eran materia de la PEP 1.

## HI05 · Bretton Woods, qué cambió · desarrollo · 6 pts

### Pregunta
¿En qué se diferenció el sistema de Bretton Woods del patrón oro, y qué problema quería resolver cada cambio? ¿Funcionó como estaba diseñado?

### Pauta
- (1) Tesis: buscó conservar la estabilidad cambiaria sin obligar a cada país a sacrificar su economía, que era el costo del patrón oro.
- (3) Tres cambios, cada uno con su problema: tipo fijo **pero ajustable** (evitar la deflación como única salida) · **controles de capital** (frenar los flujos volátiles de entreguerras) · **FMI** (vigilar y prestar a países con déficit). Un punto por par (L14, pp. 91-92).
- (2) En la práctica: casi no se ajustaron las paridades, el FMI tuvo poca fuerza y solo los controles funcionaron más o menos.

### Error típico
Enumerar las tres instituciones sin decir qué problema de los años 20 y 30 resolvía cada una.

## HI06 · Por qué cayó Bretton Woods · desarrollo · 6 pts

### Pregunta
¿Por qué se derrumbó el sistema de Bretton Woods entre 1971 y 1973? Distingue la causa de fondo del detonante.

### Pauta
- (2) Causa de fondo, el dilema de Triffin: el mundo necesitaba dólares, pero más dólares afuera hacían menos creíble su conversión en oro. Los pasivos externos de EE.UU. superan su oro en 1960 (L14, p. 114).
- (1) La lógica es la de una corrida bancaria: si dudas, conviene cambiar tus dólares antes que los demás.
- (2) Detonante y final: agosto de 1971, Nixon cierra la ventanilla del oro (US$35 la onza) y pone un recargo de 10 % a las importaciones; acuerdo Smithsonian (dólar −8 %, bandas de 2¼ %); en 1973, segunda devaluación y flotación (pp. 131-133).
- (1) Cierre: con capitales móviles es muy difícil sostener paridades fijas; duró gracias a la cooperación entre países.

### Error típico
Responder «porque Nixon lo decidió». Eso es el detonante, no la causa.

## HI07 · Comercio y desarrollo, 1945-2000 · desarrollo · 6 pts

### Pregunta
¿Por qué a muchos países en desarrollo les rindió poco exportar productos primarios después de 1945, y qué hicieron distinto los de Asia Oriental?

### Pauta
- (3) Tres razones, una por punto: demanda que crece poco cuando sube el ingreso · proteccionismo agrícola de los países ricos · sustitutos sintéticos e industria que usa menos materias primas (L11, p. 322).
- (1) Un dato: los términos de intercambio caen 11 % entre 1972 y 1980; o la crisis de la deuda de México en 1982 (p. 321).
- (2) Asia Oriental: apoyo a exportar manufacturas en vez de quedarse en sustituir importaciones (p. 324); fue la región más exitosa (p. 317) y en 1997 el FMI ya clasifica como avanzados a Corea, Taiwán, Hong Kong y Singapur (p. 318).

### Error típico
Decir que Asia creció «por el libre mercado». Kenwood habla de apoyo a la exportación, es decir, de política.

## HI08 · Por qué colapsó la planificación central · desarrollo · 6 pts

### Pregunta
¿Por qué fracasó la planificación central en Europa del Este y la URSS, si en los años 50 y 60 había crecido rápido?

### Pauta
- (2) Creció de forma **extensiva**: más trabajo y más capital. Eso tiene rendimientos decrecientes; hacía falta innovar (L12, pp. 294-295).
- (2) No podía innovar: el planificador no maneja toda la información y nadie gana por mejorar. Dato: 300 mil computadores en la URSS, cuando por su tamaño se esperaban más de 20 millones (p. 295).
- (1) Agravantes: deuda externa de unas 2,5 veces las exportaciones en divisas (p. 297), energía más cara, gasto militar.
- (1) Por qué justo entonces: Gorbachov y el fin de la intimidación (pp. 301-302).

### Error típico
Explicarlo solo con Gorbachov o la política. El problema económico es anterior.

## HI09 · China desde 1978 · desarrollo · 6 pts

### Pregunta
¿Qué cambió en China desde 1978 y por qué se dice que su reforma fue gradual? Usa al menos dos datos.

### Pauta
- (2) Cuatro reformas, medio punto cada una: cultivo familiar en el campo (une esfuerzo y premio) · precios duales (plan y mercado a la vez) · zonas económicas especiales · experimentos locales antes de extender (L13, pp. 9-11 y 16-17).
- (2) Gradual: el mercado crece **al lado** del plan antes de reemplazarlo; no se desmonta todo de una vez.
- (2) Dos datos: el PIB pasa de crecer cerca de 4 % a 9,5 % anual (1978-2005) y la productividad explica el 40 % (p. 1) · el empleo agrícola baja de 69 a 32 % (p. 3).

### Error típico
Atribuirlo todo a la inversión extranjera. Las reformas partieron por el campo.

## HI10 · China creció, Europa del Este se contrajo · desarrollo · 6 pts

### Pregunta
Las dos dejaron la planificación central. ¿Por qué una creció desde el comienzo y la otra cayó varios años?

### Pauta
- (1) Tesis que compara en la primera línea, con un criterio: cómo se hizo la transición y desde qué punto se partió.
- (2) Europa del Este: el plan desaparece de golpe, se rompen el comercio y la política, y mover recursos de la industria pesada al consumo toma tiempo (L12, pp. 306-307). Dato: Polonia −12 % en 1990 y −7 % en 1991.
- (2) China: reformó sin esos quiebres (L13, p. 9); partió por el agro y mantuvo el plan mientras crecía el mercado.
- (1) Matiz: gradual no siempre fue mejor. Dentro de Europa los reformadores rápidos cayeron más al comienzo pero se recuperaron antes; Bulgaria, lenta, acumuló −33 % (L12, pp. 310-311).

### Error típico
Contar primero un país y después el otro. Se compara criterio por criterio.
"""
f.write_text(nuevo, encoding="utf-8", newline="\n")
print("listo")
