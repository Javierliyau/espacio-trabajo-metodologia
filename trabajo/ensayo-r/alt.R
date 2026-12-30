suppressWarnings(suppressMessages({library(wooldridge);library(lmtest);library(sandwich);library(pROC);library(plm)}))
options(digits=4)
k<-kielmc;print(with(k,tapply(rprice,list(nearinc,y81),mean)));print(table(k$nearinc,k$y81))
for(f in c("lrprice~y81*nearinc","lrprice~y81*nearinc+age+agesq+lintst+lland+larea+rooms+baths")){m<-lm(as.formula(f),k);print(coeftest(m,vcovHC(m,"HC1"))["y81:nearinc",])}
h<-k401ksubs;print(names(h));print(mean(h$e401k))
for(nm in c("grogger","bwght","fringe","alcohol","happiness","jtrain2","pntsprd","beauty","card"))cat(nm,dim(get(nm)),names(get(nm))[1:min(28,ncol(get(nm)))],"\n")
g<-grogger;g$arr<-as.integer(g$narr86>0);l<-glm(arr~pcnv+avgsen+tottime+ptime86+qemp86+black+hispan,binomial,g);print(coef(summary(l)));print(c(mean(g$arr),auc(roc(g$arr,fitted(l),quiet=TRUE))))
l<-glm(e401k~inc+incsq+age+agesq+male+marr+fsize,binomial,h);print(coef(summary(l)));print(c(auc(roc(h$e401k,fitted(l),quiet=TRUE)),1-l$deviance/l$null.deviance))
