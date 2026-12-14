s=open('v2/pred.tex',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
def bloque(ini,fin,nuevo):
    global s
    i=s.index(ini); j=s.index(fin,i); s=s[:i]+nuevo+s[j:]
r(r'\section*{6. Ocho formas de perder puntos}',r'\section*{6. Nueve formas de perder puntos}')
r(r'\item No citar ninguna ppt',r'''\item Escribir «el dólar se deprecia» cuando el dólar sube. Di siempre \emph{el peso se deprecia}.
\item No citar ninguna ppt''')
bloque(r'\item El precio del cobre cae 25',r"\item «Si el Banco",r'''\item El precio del cobre cae 20\,\% en un mes, el petróleo sigue alto y el dólar llega a un máximo histórico. Explique los efectos sobre el crecimiento, la inflación y el tipo de cambio en Chile. ¿Qué pueden hacer las políticas monetaria y fiscal? ¿Debe intervenir el Banco Central en el mercado cambiario?
''')
bloque(r'\item EE.UU. impone un arancel',r'\item Compare el IFE',r'''\item Chile bajó su arancel promedio de 94\,\% a 6\,\% y firmó 29 acuerdos; hoy su segundo mayor comprador amenaza con aranceles. Analice cómo influye la apertura en el crecimiento de largo plazo y en la volatilidad del tipo de cambio y la actividad, y señale qué políticas comerciales debería seguir el país.
''')
r('y usa cobre','y usa cobre',0)
r('porque usa cobre de mediano plazo. El tipo de cambio amortigua.',r'porque usa cobre de mediano plazo. El tipo de cambio amortigua. Intervenir: no por el nivel, sí por mal funcionamiento; contrasta 2019 (bajó la volatilidad) con 2022 (resultado dudoso).')
bloque(r'\item Baja la demanda de EE.UU.',r'\item Focalizado: más',r'''\item \emph{Largo plazo:} escala, competencia, insumos baratos y menores costos de transacción; ganancias moderadas. \emph{Volatilidad:} 57\,\% de las exportaciones es minería; el arancel ajeno baja la demanda externa, el peso se deprecia y amortigua en parte. \emph{Políticas:} TLC con rebajas unilaterales, diversificar, negociar. Sin represalias, porque Chile es un país pequeño. Punto extra: quien pone el arancel se daña a sí mismo.
''')
bloque(r'Lun 14, tarde &',r'\bottomrule',r'''Lun 14, tarde & Lee §3 una vez. Cierra el PDF y escribe de memoria el mecanismo de 3.1 a 3.4 y de 3.6: solo la cadena, sin prosa. Compara y marca los eslabones que faltaron & 75\\[2pt]
Mar 15, tarde & Ensayo: preguntas 1, 2 y 3 de §7, a mano y con reloj. Corrige con la pauta. De la 4, solo el esqueleto D-M-E-P-C & 75\\[2pt]
Mar 15, al final & Pregunta 5 en 15 líneas. Lee §4 y anota una idea por tema. Revisa la decisión de la TPM & 50\\[2pt]
Mié 16, antes & Las seis líneas naranjas de la portada y las cifras de §5. Nada nuevo & 15\\
''')
bloque(r'\textbf{Si solo tienes una hora en total:}','\\section*{9.',r'''\textbf{Si solo tienes una hora en total:} 3.1, 3.3 y 3.5. La respuesta de 3.6 se apoya en la primera, porque el tipo de cambio es uno de sus tres efectos.

''')
r('ninguna probabilidad pasa de 61','ninguna probabilidad pasa de 62')
bloque(r'\item \textbf{No tengo ppt}',r'\item \textbf{Faltan en PDF}',r'''\item \textbf{Siguen faltando ppt} de políticas sociales y financiera. Si llega la social antes del miércoles, hay que subir 3.4 y completarla.
\item \textbf{Que una ppt llegue tarde no asegura que entre.} Subo los dos temas porque Salas dijo que se trabajaron en la clase anterior, pero la prueba podría estar escrita desde antes.
\item \textbf{Las ppt nuevas llegan hasta 2022 (cambiaria) y 2024 (comercial).} Lo de 2025-26 sale de prensa. El \$1.050 es un máximo durante el día; no encontré el cierre exacto. La amenaza de un arancel general de 12,5\,\% no la pude confirmar y quedó fuera.
''')
r('vienen de una búsqueda del 14-12 (INE, Banco Central y prensa)','vienen de una búsqueda del 14-12 (INE, Banco Central, Emol, DF Sud y Redimin)')
open('v2/pred.tex','w',encoding='utf8',newline='\n').write(s)
