import json,re,warnings,matplotlib;matplotlib.use("Agg");warnings.filterwarnings("ignore")
nb=json.load(open("C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-17-cuaderno-sarima-imacec-pfeng.ipynb",encoding="utf8"))
C={i:"".join(c["source"]) for i,c in enumerate(nb["cells"]) if c["cell_type"]=="code"}
R={3:[('"imacec.csv"','"jj.csv"'),('["imacec"]','["jj"]'),('"MS"','"QS"')],4:[('plt.axvspan','#')],6:[('imacec[:"2019-09"]','imacec'),('-12','-4')],
8:[('36','12')],11:[('serie[:"2018-09"]','serie[:-4]'),('=12)','=4)')],12:[('[:12]','[:4]'),('["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"]','["T1","T2","T3","T4"]')],
21:[('36','12')],23:[('forecast(12)','forecast(4)')],25:[('forecast(12)','forecast(4)'),('"2014"','"1975"')],27:[('[13:]','[5:]'),('36','12'),('[12, 24]','[4, 8]')],
29:[('autocorr(12)','autocorr(4)'),('diff(12)','diff(4)')],31:[('36','12')],33:[('12)','4)')],35:[('(2,1,0)','(0,1,1)'),('(0,1,1,12)','(1,1,0,4)')],37:[('[13:]','[5:]'),('36','12'),('[12, 24]','[4, 8]'),('model_df=3','model_df=2')],
39:[('forecast(12)','forecast(4)'),('"2014"','"1975"')],41:[('(0,1,1,12)','(0,1,1,4)'),('forecast(12)','forecast(4)')],46:[('(2,1,0)','(0,1,1)'),('(0,1,1,12)','(1,1,0,4)'),('forecast(12)','forecast(4)'),('"2018"','"1975"')],47:[('-12','-4')]}
def display(x):print(x)
g={"display":display}
for i,s in C.items():
    for a,b in R.get(i,[]):
        assert a in s,(i,a); s=s.replace(a,b)
    L=s.rstrip().split("\n")
    try:
        exec(s,g)
        if i in(12,16,18,23,27,29,33,35,37,43,47):
            last=s.rstrip()
            try:print(f"[{i}]",eval(re.split(r"\n(?=\S)",last)[-1],g))
            except SyntaxError:pass
    except Exception as e:print("FALLA",i,type(e).__name__,str(e)[:200])
print("celdas sin tocar con 12/36:",[i for i,s in C.items() if i not in R and re.search(r"\b(12|36|24)\b",s)])
from statsmodels.tsa.arima.model import ARIMA as A
from statsmodels.stats.diagnostic import acorr_ljungbox as lb
import numpy as np
for o,so in [((1,1,0),(0,1,1,4)),((0,1,1),(0,1,1,4)),((2,1,1),(0,1,1,4))]:
    m=A(g["train"],order=o,seasonal_order=so).fit();print("X",o,so,m.pvalues.round(3).tolist(),lb(m.resid[5:],[4,8],model_df=sum(o)-1+so[0]+so[2])["lb_pvalue"].round(3).tolist())
print("X factor ultimos",g["pred"].round(1).tolist())
nv=np.exp(g["train"][-4:]).values;print("X ingenuo MAPE",round((abs(g["real"].values-nv)/g["real"].values).mean()*100,2))
