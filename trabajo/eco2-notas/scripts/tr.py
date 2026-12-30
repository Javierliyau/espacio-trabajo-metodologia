import sys,os
from faster_whisper import WhisperModel
w=sys.argv[1]
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cpu",compute_type="int8",cpu_threads=3)
for n in sys.argv[2]:
    s,_=m.transcribe(f"{w}/videos/v{n}.wav",language="es",vad_filter=True,initial_prompt="Econometría II, trabajo PAES: logit, WoE, Information Value, correlación de Spearman, VIF, curva ROC, AUC, efectos marginales, odds ratio, matriz de confusión, primeras tres preferencias, NEM, DEMRE, Mineduc.")
    with open(f"{w}/videos/v{n}.txt","w",encoding="utf-8") as f:
        for x in s: f.write(f"[{int(x.start)//60:02d}:{int(x.start)%60:02d}] {x.text.strip()}\n"); f.flush()
    print("ok",n,flush=True)
