import sys,os,glob,site
for b in site.getsitepackages()+[site.getusersitepackages()]:
    for d in glob.glob(os.path.join(b,"nvidia","*","bin")):
        os.add_dll_directory(d); os.environ["PATH"]=d+os.pathsep+os.environ["PATH"]
from faster_whisper import WhisperModel,decode_audio
m=WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo",device="cuda",compute_type="int8_float16")
for n,a,b in [(2,121,134),(2,232,244),(3,52,70),(3,216,232),(3,338,358),(3,328,342)]:
    x=decode_audio(f"{sys.argv[1]}/v{n}.wav")[a*16000:b*16000]
    s,_=m.transcribe(x,language="es",beam_size=10); print(n,a," ".join(y.text.strip() for y in s))
