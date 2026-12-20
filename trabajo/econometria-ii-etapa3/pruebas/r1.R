source("pre.R")
idx <- split_df(cbind(dt[,c(x,"y")],id=seq_len(nrow(dt))), y="y", ratios=c(.7,.3), seed=2026); tr<-W[idx$train$id,]; te<-W[idx$test$id,]
cat("KS/Gini independientes (train, test)\n")
L <- list(M1=x,M2=setdiff(x,c("DEPENDENCIA_3","BEA")),M3=x[1:6],M3b=x5,cuatro=x5[1:4],tres=x5[1:3],dos=x5[1:2])
for(k in names(L)){g<-fit(L[[k]],tr);p1<-fitted(g);p2<-predict(g,te,type="response");cat(k,length(L[[k]]),"AIC",AIC(g),"KS",ks(p1,tr$y),ks(p2,te$y),"Gini",2*auc(p1,tr$y)-1,2*auc(p2,te$y)-1,"\n")}
cat("\nVIF de M1 en WOE\n"); print(vif(fit(x,tr)))
cat("\nBeta univariado de las 3 dudosas y al ir agregando\n")
for(v in c("DEPENDENCIA_3","BEA","RINDE_M2")) cat(v,"sola",coef(fit(v,tr))[2],"| +CLEC",coef(fit(c(v,x5[1]),tr))[2],"| +CLEC+M1",coef(fit(c(v,x5[1:2]),tr))[2],"| +5",coef(fit(c(v,x5),tr))[2],"\n")
cat("\nPSI train/test M3b\n"); g<-fit(x5,tr); p1<-fitted(g);p2<-predict(g,te,type="response")
q<-unique(c(-Inf,quantile(p1,1:9/10),Inf)); a<-prop.table(table(cut(p1,q)));bb<-prop.table(table(cut(p2,q))); print(sum((a-bb)*log(a/bb)))
cat("\nCalibración por decil en test\n"); d<-cut(p2,q); print(round(cbind(n=table(d),pred=tapply(p2,d,mean),obs=tapply(te$y,d,mean)),3))
cat("\nSolo quienes postularon\n"); s<-W[W$post==1,]; cat(nrow(s),mean(s$y),"\n"); print(round(coef(summary(fit(x,s))),4)); g<-fit(x5,s); cat("Gini 5 vars",2*auc(fitted(g),s$y)-1,"KS",ks(fitted(g),s$y),"\n")
cat("Gini del M3b (train completo) evaluado solo en postulantes de test\n"); z<-te$post==1; cat(2*auc(p2[z],te$y[z])-1,"\n")
