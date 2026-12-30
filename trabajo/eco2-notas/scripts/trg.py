import sys,os,glob,site
for b in site.getsitepackages()+[site.getusersitepackages()]:
    for d in glob.glob(os.path.join(b,"nvidia","*","bin")):
        os.add_dll_directory(d); os.environ["PATH"]=d+os.pathsep+os.environ["PATH"]
from faster_whisper import WhisperModel
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cuda",compute_type="int8_float16")
w=sys.argv[1]
for n in "23":
    s,_=m.transcribe(f"{w}/v{n}.wav",language="es",vad_filter=True,initial_prompt="Econometría II, trabajo PAES: logit, WoE, Information Value, monotonía, VIF, KS, Gini, curva ROC, AUC, efectos marginales, odds ratio, matriz de confusión, NEM, DEMRE.")
    with open(f"{w}/g{n}.txt","w",encoding="utf-8") as f:
        for x in s: f.write(f"[{int(x.start)//60:02d}:{int(x.start)%60:02d}] {x.text.strip()}\n")
    print("ok",n,flush=True)
