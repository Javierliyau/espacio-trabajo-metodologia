s=open('nb2.py',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("(0,1,3)(1,0,1)₁₂ tiene 0,609, un 7 % más, y mejor AIC","(0,1,3)(1,0,1)₁₂ tiene 0,614, un 8 % más, y mejor AIC")
r("debería darte 8,9 % en diciembre y 9,7 % en julio","debería darte 8,8 % en diciembre y 9,6 % en julio")
r("porque su Ljung-Box da 0,000: dejan autocorrelación sin modelar.''')","porque su Ljung-Box da 0,000: dejan autocorrelación sin modelar.\n- *Trampa de Python:* si sale `ConvergenceWarning`, el modelo no terminó de ajustarse. Se arregla con `fit(method_kwargs={\"maxiter\": 500})`. Sin eso, (1,1,2)(1,0,1)₁₂ muestra otro AIC y otro RMSE.''')")
open('nb2.py','w',encoding='utf8').write(s)
