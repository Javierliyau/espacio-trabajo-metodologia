"""Control del turno nocturno (noche 27 al 28-12-2026, metodos de estudio).
Uso: python turno.py entrar | salir | estado | horas
entrar -> FUERA (fuera del horario), TERMINO (acabo la noche), NADA (cola sin items pendientes), OCUPADO (otro turno vivo),
          REANUDA (el turno anterior se corto: retoma su item) o LIBRE (sigue tu).
salir  -> cierra el turno y anota la hora real de salida.
horas  -> minutos reales trabajados por turno, desde turno.log.
"""
import datetime as dt, glob, json, os, re, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
COLA = os.path.join(AQUI, 'cola.md')
NOCHES = [(dt.datetime(2026, 12, 27, 22, 0), dt.datetime(2026, 12, 28, 8, 30), 45)]
CANDADO = os.path.join(AQUI, 'turno-activo.json')
LOG = os.path.join(AQUI, 'turno.log')
PROYS = os.path.expanduser('~/.claude/projects/*')
MAX_MIN = 15  # minutos sin escribir para dar por caida una sesion
YO = os.environ.get('CLAUDE_CODE_SESSION_ID', '')
FMT = '%Y-%m-%d %H:%M'

def anota(evento, sid, cuando=None):
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(f'{cuando or dt.datetime.now():{FMT}} {evento} {sid[:8]}\n')

def ultima(sid):
    """hora de la ultima escritura de una sesion (para fechar un corte)"""
    archivos = glob.glob(os.path.join(PROYS, sid + '.jsonl')) + glob.glob(os.path.join(PROYS, sid, '**', '*.jsonl'), recursive=True)
    return dt.datetime.fromtimestamp(max(map(os.path.getmtime, archivos))) if archivos else None

def pendientes(solo_hoy=False):
    txt = open(COLA, encoding='utf-8').read()
    return len(re.findall(r'^\d+\. \[( |~[^\]]*)\]', txt, re.M))

def situacion(sid):
    """viva | cuota | caida"""
    ps = glob.glob(os.path.join(PROYS, sid + '.jsonl'))
    if not ps:
        return 'caida'
    p = ps[0]
    ultimo = None
    with open(p, encoding='utf-8', errors='replace') as f:
        for l in f:
            if '"assistant"' in l:
                try:
                    d = json.loads(l)
                except ValueError:
                    continue
                if d.get('type') == 'assistant':
                    ultimo = d
    if ultimo and ultimo['message'].get('model') == '<synthetic>' and 'limit' in json.dumps(ultimo['message'].get('content')):
        return 'cuota'
    archivos = [p] + glob.glob(os.path.join(PROYS, sid, '**', '*.jsonl'), recursive=True)
    quieta = (time.time() - max(map(os.path.getmtime, archivos))) / 60
    return 'viva' if quieta < MAX_MIN else 'caida'

def noche():
    """texto con la noche actual, o None fuera de horario"""
    ya = dt.datetime.now()
    for n, (a, b, tope) in enumerate(NOCHES, 1):
        if a <= ya <= b:
            return f'noche {n}, hasta las {b:%H:%M}, tope semanal {tope} %'

def lee():
    try:
        return json.load(open(CANDADO, encoding='utf-8'))['sesion']
    except (OSError, ValueError, KeyError):
        return None

def horas():
    abiertos, total, filas = {}, 0, []
    for l in open(LOG, encoding='utf-8') if os.path.exists(LOG) else []:
        f, h, ev, sid = l.split()
        t = dt.datetime.strptime(f'{f} {h}', FMT)
        if ev == 'entra':
            abiertos[sid] = t
        elif ev in ('sale', 'cortado') and sid in abiertos:
            ini = abiertos.pop(sid)
            m = round((t - ini).total_seconds() / 60)
            total += m
            filas.append(f'{ini:%d-%m %H:%M}-{t:%H:%M}  {m:>3} min  {sid}' + ('  (cortado)' if ev == 'cortado' else ''))
    filas += [f'{t:%d-%m %H:%M}-?      abierto  {s}' for s, t in abiertos.items()]
    print('\n'.join(filas) + f'\nTotal: {total} min ({total // 60} h {total % 60:02d} min)')

def main(orden):
    otro = lee()
    if orden == 'estado':
        print('sin turno activo' if not otro else f'{otro}: {situacion(otro)}', f'| pendientes: {pendientes()} | {noche() or "FUERA de horario"}')
    elif orden == 'horas':
        horas()
    elif orden == 'salir':
        if otro == YO:
            os.remove(CANDADO)
            anota('sale', YO)
            print('turno cerrado')
        else:
            print('el turno no es de esta sesion; no hago nada')
    elif orden == 'entrar':
        if not YO:
            sys.exit('sin CLAUDE_CODE_SESSION_ID')
        if not noche():
            print('TERMINO' if dt.datetime.now() > NOCHES[-1][1] else 'FUERA')
            return
        s = situacion(otro) if otro and otro != YO else None
        if s == 'viva':
            print('OCUPADO')
            return
        if otro == YO:
            print('LIBRE (ya era tuyo)')
            return
        if s:  # el turno anterior se corto: se reanuda aunque la cola parezca completa
            anota('cortado', otro, ultima(otro))
        elif pendientes() == 0:
            print('NADA')
            return
        elif pendientes(True) == 0:
            print('FUERA (lo que queda es del turno de las 23:00)')
            return
        json.dump({'sesion': YO, 'desde': time.strftime('%d-%m %H:%M')}, open(CANDADO, 'w', encoding='utf-8'))
        anota('entra', YO)
        print('REANUDA' if s else 'LIBRE', '|', noche())
    else:
        sys.exit(__doc__)

main(sys.argv[1] if len(sys.argv) > 1 else '')
