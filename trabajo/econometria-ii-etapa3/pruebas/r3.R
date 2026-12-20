source("pre.R")
m<-split_df(dt[,c(x,"y")],y="y",ratios=c(.7,.3),seed=2026); tr<-as.data.frame(m$train);te<-as.data.frame(m$test)
br<-lapply(bins[x],function(t) t$breaks[t$breaks!="missing"]); 
b2<-suppressMessages(woebin(tr,y="y",x=x,breaks_list=br)); cat("IV con WOE calculado solo en train\n"); print(sapply(b2,function(t)t$total_iv[1])); print(sapply(bins[x],function(t)t$total_iv[1]))
T1<-suppressMessages(as.data.frame(woebin_ply(tr,b2)));T2<-suppressMessages(as.data.frame(woebin_ply(te,b2)))
g<-fit(x,T1);print(round(coef(summary(g)),4));g5<-fit(x5,T1);print(round(coef(summary(g5)),4));p<-predict(g5,T2,type="response");cat("KS/Gini test",ks(p,te$y),2*auc(p,te$y)-1,"\n")
