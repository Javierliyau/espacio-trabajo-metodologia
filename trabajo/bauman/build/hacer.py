import sys,copy,subprocess
from pptx import Presentation
from pptx.util import Pt,Emu
from pptx.dml.color import RGBColor
from pptx.shapes.autoshape import Shape
skill,orig,out=sys.argv[1:4]
tmp='build/t.pptx'
# 5 láminas nuevas a partir de la 2; el orden se fija después
src=orig
for i in range(5):
    subprocess.run([sys.executable,skill+'/scripts/add_slide.py',src,'slide2.xml','-o',tmp],check=True,capture_output=True); src=tmp
p=Presentation(tmp)
L=p.slides._sldIdLst; ids=list(L)
name=lambda e:str(p.part.related_part(e.rId).partname)
old={int(name(e).split('slide')[-1][:-4]):e for e in ids}
# python-pptx renumera las partes según el orden de sldIdLst: se identifican por texto
first=lambda e:[h for h in p.part.related_part(e.rId).slide.shapes][0].text_frame.text
orig_ids=[e for e in ids if int(e.get('id'))<=262]
new_ids=[e for e in ids if int(e.get('id'))>262]
assert len(orig_ids)==7 and len(new_ids)==5
for e in ids: L.remove(e)
for e in [orig_ids[0],new_ids[0]]+orig_ids[1:]+new_ids[1:]: L.append(e)
sl=list(p.slides)
def by(s): return {h.shape_id:h for h in s.shapes}
def put(h,t):
    r=h.text_frame.paragraphs[0].runs; r[0].text=t
    for x in r[1:]: x._r.getparent().remove(x._r)
def fill(s,title,rows,call):
    b=by(s); put(b[2],title)
    for (a,c),(i,j) in zip(rows,((4,5),(7,8),(10,11))): put(b[i],a); put(b[j],c)
    if call: put(b[13],call)
# Portada: que el título no corte «trabajo»
for q in sl[0].shapes[0].text_frame.paragraphs:
    for r in q.runs: r.font.size=Pt(30)
fill(sl[1],'Bauman y su pregunta',[
 ('Autor','Zygmunt Bauman (1925-2017), sociólogo polaco, conocido por la idea de «modernidad líquida».'),
 ('Pregunta','¿Qué pasa con el trabajo, la identidad y la pobreza cuando la sociedad gira en torno al consumo?'),
 ('Tesis','El consumo reemplaza al trabajo como eje de la integración, la identidad y el lugar social.')],
 'Cambia la norma con que se mide a cada persona: del deber de trabajar al de consumir.')
b=by(sl[6]); put(b[5],'La ética del trabajo igualaba moralmente todos los empleos: cualquier trabajo honesto dignificaba.')
put(b[8],'Los trabajos se dividen en «interesantes» y «aburridos», según las experiencias que ofrecen.')
b=by(sl[7]); put(b[5],'La pobreza es carencia material y también quedar fuera de la «vida normal».')
put(b[13],'Antes, pobre era quien no tenía trabajo; hoy, quien no puede consumir.')
fill(sl[8],'Un ejemplo: las compras de Navidad',[
 ('Culpa','Compras «ilógicas y culposas»: el regalo compensa a personas con quienes no fuimos cariñosos (clase del 16-12).'),
 ('Seducción','La fecha vuelve obligatorio regalar, pero cada compra se vive como una elección libre.'),
 ('Exclusión','Quien no puede comprar siente vergüenza y queda fuera de la celebración «normal».')],
 'El mercado ofrece un objeto para saldar una deuda que es afectiva.')
fill(sl[9],'Bauman en diálogo con el curso',[
 ('Durkheim','«Mal del infinito»: sin un límite externo, el deseo no se sacia. En Bauman, el mercado vive de ese deseo.'),
 ('Veblen','Se consume para mostrar posición. En Bauman, consumir es además la condición para pertenecer.'),
 ('Rosa','La aceleración acorta la relación con las cosas y las identidades, que en Bauman son provisorias.')],
 'Buscar sentido «colgándose cosas encima»: la compra pierde la gracia al cruzar la puerta (clase del 21-10).')
# Síntesis: tabla comparativa con las mismas piezas
s=sl[10]; b=by(s); put(b[2],'Síntesis: dos formas de integrar')
put(b[13],'Conclusión: el consumismo integra mediante la seducción, pero excluye a quien no puede consumir.')
tree=s.shapes._spTree; card,lab,txt,navy=[b[i]._element for i in (3,4,5,12)]
anchor=b[12]._element; nid=[40]
def clone(el,x,y,w,h,t=None,sz=None):
    e=copy.deepcopy(el); anchor.addprevious(e); o=Shape(e,s.shapes)
    e.nvSpPr.cNvPr.set('id',str(nid[0])); e.nvSpPr.cNvPr.set('name',f'Tabla {nid[0]}'); nid[0]+=1
    o.left,o.top,o.width,o.height=map(Emu,(x,y,w,h))
    if t is not None:
        put(o,t); o.text_frame.paragraphs[0].runs[0].font.size=Pt(sz)
    return o
X0,W=548640,8046720; c0,c1,c2=731520,2286000,5486400; w0,w1,w2=1463040,3108960,3017520
y=1188720; clone(navy,X0,y,W,365760)
for x,w,t in((c1,w1,'Sociedad de productores'),(c2,w2,'Sociedad de consumidores')):
    o=clone(lab,x,y,w,365760,t,15); o.text_frame.paragraphs[0].runs[0].font.color.rgb=RGBColor(255,255,255)
y+=365760+54864
for a,m,n in [('Norma','Ética del trabajo: cumplir el deber','Estética del consumo: vivir experiencias'),
 ('Identidad','Estable, ligada al oficio','Provisoria, se arma y se cambia'),
 ('Tiempo','Ahorro y espera','Crédito y «hoy y ahora»'),
 ('Pobre','Quien no tiene trabajo','Quien no puede consumir')]:
    clone(card,X0,y,W,475488); clone(lab,c0,y,w0,475488,a,15); clone(txt,c1,y,w1,475488,m,14); clone(txt,c2,y,w2,475488,n,14)
    y+=475488+54864
for i in range(3,12): tree.remove(b[i]._element)
s=sl[11]
fill(s,'Referencias',[
 ('Texto base','Bauman, Z. (2000). Trabajo, consumismo y nuevos pobres. Barcelona: Gedisa. Capítulo 2.'),
 ('Cita interna','Taylor y Saarinen («el deseo desea el deseo»), citados por Bauman en el mismo capítulo.'),
 ('Clases','Hernández, R. Sociología Económica Contemporánea, clases del 21 de octubre, 9 y 16 de diciembre de 2026.')],None)
b=by(s)
for i in (12,13): s.shapes._spTree.remove(b[i]._element)
# título del libro en cursiva
r=b[5].text_frame.paragraphs[0].runs[0]; t='Trabajo, consumismo y nuevos pobres'; a,z=r.text.split(t)
r2=copy.deepcopy(r._r); r3=copy.deepcopy(r._r); r._r.addnext(r2); r2.addnext(r3)
R=b[5].text_frame.paragraphs[0].runs; R[0].text,R[1].text,R[2].text=a,t,z; R[1].font.italic=True
for k,s in enumerate(sl,1):
    for e in s._element.iter():
        if not isinstance(e.tag,str): continue
        if e.tag.endswith(('}rPr','}endParaRPr')) and e.get('lang'): e.set('lang','es-CL')
        if e.tag.endswith('}fld'):
            for u in e:
                if u.tag.endswith('}t'): u.text=str(k)
c=p.core_properties; c.author='Ana Nacif y Javier Li-Yau'; c.last_modified_by='Javier Li-Yau'
c.title='Consumismo: de la ética del trabajo a la estética del consumo'; c.subject='Sociología Económica Contemporánea'
p.save(out)
