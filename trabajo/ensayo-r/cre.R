suppressWarnings(suppressMessages({library(wooldridge);library(pROC)}))
d<-na.omit(loanapp[,c("approve","white","obrat","loanprc","chist","pubrec","married")])
f<-approve~white+obrat+loanprc+chist+pubrec+married
cat(nrow(d),"\n"); m<-lm(f,d);print(round(coef(m),4));cat("MPL fuera de [0,1]:",sum(fitted(m)<0|fitted(m)>1),"\n")
l<-glm(f,binomial,d);p<-glm(f,binomial("probit"),d);print(cbind(logit=coef(l),probit=coef(p),raz=coef(l)/coef(p)))
cat("EMP logit",mean(dlogis(predict(l)))*coef(l),"\n"); a<-d;a$white<-1;b<-d;b$white<-0;cat("dif prom white",mean(predict(l,a,"response")-predict(l,b,"response")),"\n")
r<-t(sapply(1:200,function(s){set.seed(s*100003);i<-sample(nrow(d),round(.7*nrow(d)));m<-glm(f,binomial,d[i,]);q<-predict(m,d[-i,],"response");y<-d$approve[-i];c(auc=as.numeric(auc(roc(y,q,quiet=TRUE))),ex5=mean((q>.5)==y),sen5=mean(q[y==1]>.5),esp5=mean(q[y==0]<=.5),ex88=mean((q>.88)==y),sen88=mean(q[y==1]>.88),esp88=mean(q[y==0]<=.88),base=mean(y),mcf=1-m$deviance/m$null.deviance,bw=unname(coef(m)["white"]),pw=coef(summary(m))["white",4])}))
print(round(apply(r,2,quantile,c(.025,.5,.975)),3))
