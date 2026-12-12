import io
p="24-fuente.md";t=io.open(p,encoding="utf8").read()
R=[("(23 leídos completos por transcripción y 10 en parte)","(26 leídos completos por transcripción y 7 en parte)"),
("V5, V8, V12, V18, V27, V31, V32 y V33 tienen","V5, V8, V12, V18, V27, V32 y V33 tienen"),
("**Si un día no entiendes nada:** juega","**Si partes desde cero:** usa contenido infantil o algo que te sabes de memoria, y dedícate a cazar palabras sueltas {V13:120}.\n\n**Si un día no entiendes nada:** juega"),
("| 70 % sin subtítulos, tras ~250 h (2026) |","| Al comprender casi todo (2024) {V20:180}; 70 % sin subtítulos, tras ~250 h (2026) |"),
("«Obligatorio» (abril 2023) y","«Obligatorio» (abril 2023) {V11:120} y"),
("Una hora diaria le parece poco; sugiere 1,5 a 2 {V10:660}.","Una hora diaria le parece poco {V10:660}; recomienda entre 1,5 y 2 {V2:0}."),
("De su video de 2022 {V15}. En 2026","De su video de 2022 {V15}; las dos últimas columnas las completé yo en parte [I]. En 2026"),
("**Cómo saber si el material es de tu nivel**\n","**Cómo saber si el material es de tu nivel** (los porcentajes son suyos; el «qué hacer», en parte mío [I])\n"),
("**No esta semana.** Tienes","**No en la semana del 14 al 17 de diciembre.** Tienes"),
("**El método solo entrena reconocer.**","**El método, al inicio, casi solo entrena reconocer.**"),
("| Efecto grande (d ≈","| Efecto de mediano a grande (d ≈"),
("| **Dejar la gramática de lado** |","| **Gramática como algo opcional** |"),
("**Cuándo:** al entender 70 % o más sin subtítulos {V19:120}.","**Cuándo:** al entender 70 % o más sin subtítulos {V19:120}. Para saber si ya puede, él se prueba una vez al mes {V21}.")]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
io.open(p,"w",encoding="utf8",newline="\n").write(t)
