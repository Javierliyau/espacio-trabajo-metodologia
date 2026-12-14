import re
B='C:/Proyecto Metodologia de estudio/datos/'
def sub(f,start,new):
    p=B+f; raw=open(p,'rb').read(); nl='\r\n' if b'\r\n' in raw else '\n'
    L=raw.decode('utf8').split(nl); k=[i for i,l in enumerate(L) if start in l]; assert len(k)==1,(f,k)
    L[k[0]]=new; open(p,'wb').write(nl.join(L).encode('utf8')); print(f,k[0]+1)
M='material/historia-economica-mundial/'
sub('agenda/calendario.md','**Presentación propia de revista: J7,',"| Sin fecha (antes vie 6-11) | — | Historia Económica Mundial | **Presentación propia de revista: J9, *Business History*** (con Danilo Jofré; coincide con el calendario del profesor. El 14-12 se anotó J7 por error y el estudiante lo corrigió el mismo día). Aplazada, sin fecha nueva. Se presenta con el sitio web proyectado, sin láminas. Artículo elegido: Lluch y Salvaj, mujeres en directorios de Argentina y Chile. Guion en preparación | por confirmar (solo la fecha) | calendario de presentaciones · estudiante 4-11, 9-11 y 14-12 |")
sub(M+'lista-revistas.md','**Actualización 14-12-2026:**',"**Actualización 14-12-2026:** la revista es la **J9**, *Business History*. El estudiante había indicado la J7 por error y lo corrigió el mismo día. El material de la J7 (`2026-12-14-revista-7-rhe-guion-con-sitio.pdf`, `2026-12-14-presentacion-revista-7-rhe-guion.pdf` y `…-laminas.pdf`) queda solo como respaldo: no es la presentación propia.")
sub(M+'calendario-presentaciones.md','**Dato del estudiante 14-12-2026:**',"- **Dato del estudiante 14-12-2026:** presenta la **J9**, como dice la tabla (la J7 anotada antes ese día fue un error). Falta solo la fecha nueva.")
