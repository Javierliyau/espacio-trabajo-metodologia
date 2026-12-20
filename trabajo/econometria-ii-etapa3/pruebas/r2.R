source("pre.R"); res<-NULL
for(s in c(2026,1:9)){set.seed(s); i<-sample(nrow(W),round(.7*nrow(W))); tr<-W[i,];te<-W[-i,]
g<-fit(x,tr); st<-step(g,direction="both",trace=0); g5<-fit(x5,tr); p<-predict(g5,te,type="response")
res<-rbind(res,data.frame(s,dep=coef(g)[6],bea=coef(g)["BEA_woe"],m2=coef(g)["RINDE_M2_woe"],p_dep=coef(summary(g))[6,4],p_bea=coef(summary(g))["BEA_woe",4],p_m2=coef(summary(g))["RINDE_M2_woe",4],n_step=length(coef(st))-1,step_extra=paste(setdiff(sub("_woe","",names(coef(st))[-1]),x5),collapse="+"),KS5=ks(p,te$y),Gini5=2*auc(p,te$y)-1,dGini_M1=2*(auc(predict(g,te),te$y)-auc(p,te$y))))}
print(res,row.names=FALSE)
