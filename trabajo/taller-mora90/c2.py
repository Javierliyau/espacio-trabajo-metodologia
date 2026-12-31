from lib import IMP,COMP,FC
exec(IMP+'\n'+COMP+'\n'+FC)
pd.set_option('display.width',250)
d=pd.read_csv('empleo.csv',index_col=0,parse_dates=True).asfreq('MS');u=100*d.desocupados/d.fuerza_trabajo
print(competir(u,[((0,1,3),(1,0,0)),((0,1,3),(1,0,1)),((1,1,2),(1,0,1)),((0,1,2),(1,0,1)),((0,1,2),(1,0,0))]).to_string())
for o in((0,1,3),(1,1,2)):
    m,f=pronosticar(u,o,(1,0,1));print(o,m.pvalues.round(3).tolist(),f.iloc[[4,11]].round(2).values.tolist())
