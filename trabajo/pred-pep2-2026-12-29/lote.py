import sys, json, re, time, threading, pathlib, random
R = r"C:/Users/javie/OneDrive/Documentos/Proyecto-ClaudeCode/orquestador-multillm"
sys.path.insert(0, R)
import router_mcp as rm, gratis
T = pathlib.Path(__file__).parent; OUT = T/"resp"; OUT.mkdir(exist_ok=True)
rd = lambda f: (T/f).read_text(encoding="utf-8")
P1 = {"mpl":"interpretar o criticar un MPL","logit":"probabilidad logit o probit calculada a mano","efpar":"efectos parciales","mv":"verosimilitud: razón de verosimilitudes, McFadden o función de verosimilitud","matriz":"matriz de confusión o medidas de clasificación","roc":"curva ROC o AUC","woe":"WOE o IV a mano","score":"scorecard, PDO, KS o Gini","eca":"experimentos o amenazas a la validez","did":"diferencias en diferencias","vf":"bloque de verdadero o falso","c_kielmc":"caso incinerador KIELMC","c_mroz":"caso MROZ","c_spector":"caso Spector y Mazzeo","c_card":"caso Card y Krueger","c_german":"caso German Credit","c_slep":"caso SLEP y SIMCE"}
P2 = {"correlo":"identificar el proceso desde correlogramas ACF y PACF","adf":"Dickey-Fuller o ADF: hipótesis, estadístico, valor crítico y conclusión","amano":"serie corta a mano: diferenciar, ACF de rezago 1 y banda","pronos":"pronóstico a mano con AR o ARIMA","tabla":"elegir modelo desde tabla con AIC, BIC o errores","ljung":"Ljung-Box o diagnóstico de residuos","sarima":"notación SARIMA o desarrollar el polinomio multiplicativo","raices":"condición de estacionariedad, raíces o invertibilidad","momentos":"media, varianza o autocovarianza de un AR(1), MA(q) o caminata aleatoria","panel":"panel: efectos fijos, aleatorios o Hausman","did":"diferencias en diferencias","logit":"probabilidad logit o probit a mano, o salida de logit","efpar":"efectos parciales","mv":"razón de verosimilitudes, McFadden o verosimilitud","roc":"matriz de confusión, ROC o AUC","woe":"WOE o IV","score":"scorecard, PDO, KS o Gini","eca":"experimentos o amenazas a la validez","vf":"bloque de verdadero o falso","c_intqrt":"caso tasa de letras del Tesoro, Wooldridge 18.2","c_desemp":"caso tasa de desocupación de Chile","c_imacec":"caso IMACEC","c_kielmc":"caso incinerador","c_mroz":"caso MROZ","c_fatal":"caso muertes de tránsito e impuesto a la cerveza","c_card":"caso Card y Krueger","c_spector":"caso Spector y Mazzeo","c_slep":"caso SLEP y SIMCE","c_german":"caso German Credit","c_injury":"caso indemnizaciones laborales, Wooldridge 13.4"}
TA = {"mensual":"la serie es mensual","trimestral":"la serie es trimestral","anual_diaria":"la serie es anual, semanal o diaria","chilena":"la serie es chilena","c_desemp":"tasa de desocupación","c_ipc":"IPC o inflación","c_pib":"PIB o componente trimestral","c_ventas":"ventas, comercio o consumo","c_expo":"exportaciones, importaciones o cobre","c_tc":"tipo de cambio, tasa de interés o bolsa","c_turismo":"turismo, pasajeros o transporte","c_energia":"energía o producción industrial","c_libro":"base de un libro o paquete","log":"conviene logaritmo","d1":"d = 1 es lo correcto","D1":"D = 1 es lo correcto","sar":"el mejor modelo final es SARIMA","datos_dados":"el profesor entrega el archivo de datos","formal":"se pide prueba formal ADF o KPSS","pronos":"se pide pronosticar fuera de muestra","interp":"se pide interpretar o justificar por escrito","quiebre":"la serie incluye la pandemia y hay que tratarla"}
def armar(tipo):
    if tipo.startswith("p1"):
        ctx = rd("ficha_pep1.md") + (rd("senal_ayudante.md") if tipo=="p1b" else ""); it = P1; q="esa primera prueba (80 minutos)"
    elif tipo=="p2": ctx = rd("ficha_pep2.md"); it = P2; q="la PEP 2"
    else: ctx = rd("ficha_pep2.md"); it = TA; q="el taller del jueves 31 de diciembre (unas 3 horas, en horario de clase)"
    extra = '"puntos": {"series":n,"did_panel":n,"binaria_roc_mv":n,"scoring":n,"experimentos":n,"vf_teoria":n} que suman 100, "ejercicios": [4 a 6 enunciados probables de una línea, del más al menos probable], ' if tipo=="p2" else ('"consignas": [6 a 8 preguntas probables del taller, en orden], "trampas": [hasta 5], ' if tipo=="ta" else "")
    return ctx + f"\n# Tarea\nPronostica {q}. Para cada clave da la probabilidad (0 a 1) de que aparezca con puntaje propio o como parte explícita de un ejercicio. Sé calibrado: caben 4 o 5 ejercicios, así que no todo puede ser probable; usa la tasa base y cruza señales. Una prueba concreta sobre un caso exacto rara vez pasa de 0,4.\nClaves:\n" + "\n".join(f"- {k}: {v}" for k,v in it.items()) + '\n\nResponde SOLO un JSON válido: {"prob": {clave: número, ...todas}, ' + extra + '"razon": "máximo 60 palabras"}'
def parse(t):
    m = re.search(r"\{.*\}", t, re.S)
    if not m: return None
    s = m.group(0)
    for c in (s, re.sub(r",\s*([}\]])", r"\1", s)):
        try:
            j = json.loads(c); return j if isinstance(j.get("prob"), dict) else None
        except Exception: pass
def llama(prov, prompt):
    if prov=="codex": return rm.preguntar_codex(prompt, nivel="normal")
    r, pie, f = gratis.cascada(prompt, "razonar", None, False, 6000, rm._log_cost, prov)
    return (r or "") + "\n" + str(pie if r else f)
def hilo(prov, trabajos):
    for tipo, k in trabajos:
        f = OUT/f"{tipo}-{prov}-{k}.json"
        if f.exists(): continue
        for intento in range(3):
            t0=time.time()
            try: txt = llama(prov, armar(tipo))
            except Exception as e: txt = "ERR "+repr(e)[:300]
            j = parse(txt)
            print(time.strftime("%H:%M:%S"), prov, tipo, k, "ok" if j else "FALLA "+txt[-160:].replace("\n"," "), f"{time.time()-t0:.0f}s", flush=True)
            if j:
                j["_pie"]=txt[-160:]; f.write_text(json.dumps(j,ensure_ascii=False,indent=1),encoding="utf-8"); break
            time.sleep(45*(intento+1))
if __name__=="__main__":
    n = {"codex":3,"openrouter":4,"gemini":1,"nvidia":3}
    hs=[]
    for p,c in n.items():
        tr=[(t,k) for k in range(c) for t in ("p1a","p1b","p2","ta")]
        partes=[tr[0::2],tr[1::2]] if p=="codex" else [tr]
        for x in partes:
            h=threading.Thread(target=hilo,args=(p,x)); h.start(); hs.append(h)
    [h.join() for h in hs]; print("FIN")
