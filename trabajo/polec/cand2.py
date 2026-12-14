import json
d=json.load(open('candidatos.json',encoding='utf8'))
new={'N3':.78,'N4':.65,'N6':.40,'N7':.35,'N8':.25,'N10':.45}
for c in d['candidatos']:
    if c['id'] in new: c['p']=new[c['id']]
    if c['id']=='N8': c['texto']='Metas de inflacion y banda de metas (solo metas; el tipo de cambio pasa a N17)'
i=[c['id'] for c in d['candidatos']].index('F1')
d['candidatos'].insert(i,{'id':'N17','bloque':'nuevo','texto':'Tipo de cambio: regimen cambiario (banda a flotacion), traspaso a inflacion o intervencion del Banco Central como centro de una pregunta','p':.60})
d['fecha_declarada']='2026-12-14'
d['fuente']='v2: suma ppt Politica Cambiaria (40 lam.) y Comercial (55 lam.) enviadas por Salas el 14-12 a las 12:37; nota PEC 28 (ago-2026) y prensa sobre el dolar record de nov-2026'
d['nota']='Reemplaza a 2026-2-pep-1 (v1, 16 temas). '+d.get('nota','')
json.dump(d,open('candidatos-v2.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
