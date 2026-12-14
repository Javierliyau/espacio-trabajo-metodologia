p='v2/sim.tex'; s=open(p,encoding='utf8').read()
i=s.index('{reserva}{C.'); k=s.index('{reserva}{D.'); e=s.index(r'\section*{Claves para')
t=s[i:e]; n=t.index('\\newpage'); assert n<k-i
t=t.replace('\\newpage\n','',1).replace('itemsep=5pt','itemsep=2.5pt')
t=t.replace('¿debería Chile reactivar o consolidar?','¿conviene reactivar o consolidar?')
s=s[:i]+t+s[e:]; open(p,'w',encoding='utf8',newline='\n').write(s)
p='v2/pred.tex'; s=open(p,encoding='utf8').read()
a='3.1, 3.3 y 3.5. La respuesta de 3.6 se apoya en la primera, porque el tipo de cambio es uno de sus tres efectos.'
assert a in s; s=s.replace(a,'3.1, 3.3 y 3.5, y la «P» de 3.6.'); open(p,'w',encoding='utf8',newline='\n').write(s)
