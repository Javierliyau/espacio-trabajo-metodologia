library(wooldridge);suppressMessages({library(lmtest);library(sandwich)})
a<-lm(lprice~y81*nearinc,kielmc);b<-lm(lprice~y81*nearinc+age+agesq+lintst+lland+larea+rooms+baths,kielmc)
for(m in list(a,b)){print(round(coeftest(m)["y81:nearinc",],4));print(round(coeftest(m,vcovHC(m,"HC1"))["y81:nearinc",],4))}
