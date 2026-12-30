import sys
sys.path.insert(0, r"C:\Users\javie\OneDrive\Documentos\Proyecto-ClaudeCode\transcribir")
from pathlib import Path
import transcribir as t
b = Path(r"C:\Espacio de trabajo Metodologia de estudio\trabajo\econometria-pep2")
t.vocabulario.pistas = lambda _: "Econometría II, serie de tiempo, IMACEC, ARIMA, SARIMA, ACF, PACF, Dickey-Fuller, ADF, KPSS, Ljung-Box, AIC, BIC, MAPE, RMSE, rezago, diferenciación, estacionalidad, estacionariedad, Python, statsmodels, notebook"
m, o = t.cargar_modelo()
print(t.transcribir(m, o, t.buscar_ffmpeg(), b / "video/audio.wav", b / "texto/video.txt"))
