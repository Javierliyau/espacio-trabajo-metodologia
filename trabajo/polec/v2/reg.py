def ed(p,rs):
    b=open(p,'rb').read().decode('utf8'); crlf='\r\n' in b; s=b.replace('\r\n','\n')
    for a,c in rs:
        assert s.count(a)==1,(p,a[:50],s.count(a)); s=s.replace(a,c)
    open(p,'wb').write((s.replace('\n','\r\n') if crlf else s).encode('utf8'))
ed('agenda/semanas/2026-12-14.md',[
('- [ ] **Política Económica** (60, tarde): leer §3 una vez; después, de memoria, la cadena de 3.1 a 3.4',
 '- [ ] **Política Económica** (75, tarde): predicción v2, leer §3 una vez; después, de memoria, la cadena de 3.1 a 3.4 y de 3.6 (tipo de cambio)'),
('(70, tarde): `material/politica-economica/2026-12-14-simulacro-pep-unica-salas.pdf`, preguntas 1, 2 y 4, a mano y con reloj; corregir con las claves (p. 4)',
 '(75, tarde): `material/politica-economica/2026-12-14-simulacro-pep-unica-salas.pdf` (v2), preguntas 1, 2 y 3, a mano y con reloj; corregir con las claves (p. 4). De la 4, solo el esqueleto'),
('las cinco líneas de la portada','las seis líneas de la portada')])
ed('agenda/calendario.md',[('`2026-12-14-simulacro-pep-unica-salas.pdf` | confirmado','`2026-12-14-simulacro-pep-unica-salas.pdf` (ambos en versión 2, con las ppt de tipo de cambio y política comercial enviadas el 14-12) | confirmado')])
p='material/politica-economica/INDICE.md'
L=open(p,'rb').read().decode('utf8'); nl='\r\n' if '\r\n' in L else '\n'; L=L.split(nl)
i=next(k for k,x in enumerate(L) if '2026-12-14-prediccion-final' in x)
L[i]='| `2026-12-14-prediccion-final-pep-unica-salas.pdf` (+ `.tex`) | **Versión 2** (11 p.). Predicción final de la PEP única: ranking de 17 temas, seis respuestas modelo (la 3.6, tipo de cambio e intervención, es nueva), sorpresas, cifras y ensayo con pauta. Parte de la PEP del 1.er semestre de 2026 (está en el banco de evaluaciones, Política Económica) | — (14-12) |'
assert '2026-12-14-simulacro' in L[i+1]
L[i+1]='| `2026-12-14-simulacro-pep-unica-salas.pdf` (+ `.tex`) | **Versión 2** (6 p.). Simulacro de la PEP única para imprimir: cinco preguntas, 27 de reserva con su probabilidad y claves para corregir. Las cinco son las del ensayo §7 de la predicción | — (14-12) |'
L[i:i]=['| `Parte V Políticas Coyunturales Política Cambiaria..ppt` | Ppt de Salas, 40 láminas: regímenes cambiarios, banda y flotación en Chile, intervenciones del Banco Central | — (enviada, 14-12) |',
'| `Parte VI Problemas de P. Económica. Apertura  y la Política Comercial.pptx` | Ppt de Salas, 55 láminas: instrumentos comerciales, apertura chilena y aranceles, acuerdos comerciales | — (enviada, 14-12) |']
open(p,'wb').write(nl.join(L).encode('utf8'))
