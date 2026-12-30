suppressMessages({library(wooldridge);library(pROC);library(plm)})
s<-function(m)print(round(coef(summary(m)),4))
cat("MROZ\n");fo<-inlf~nwifeinc+educ+exper+I(exper^2)+age+kidslt6+kidsge6
M<-lm(fo,mroz);L<-glm(fo,binomial,mroz);P<-glm(fo,binomial(probit),mroz)
print(round(cbind(coef(M),coef(L),coef(P)),4));p<-fitted(L);cat("FAPE logit",mean(p*(1-p)),"probit",mean(dnorm(P$linear.predictors)),"lnL0",logLik(glm(inlf~1,binomial,mroz)),logLik(L),logLik(P),"\n")
x<-data.frame(nwifeinc=20,educ=12,exper=10,age=42,kidslt6=0:1,kidsge6=1);cat("z",predict(L,x),"p",predict(L,x,type="r"),"MPL",predict(M,x)," probit z",predict(P,x),"p",predict(P,x,type="r"),"\n")
R<-roc(mroz$inlf,p,quiet=T);cat("AUC",auc(R),"\n");for(c in c(.3,.5,.7)){t<-table(p>=c,mroz$inlf);cat(c,"VP",t[2,2],"FP",t[2,1],"FN",t[1,2],"VN",t[1,1],"\n")}
cat("LOANAPP\n");data(loanapp);s(glm(approve~white,binomial(probit),loanapp));s(glm(approve~white,binomial,loanapp));s(lm(approve~white,loanapp));print(table(loanapp$white,loanapp$approve));cat(logLik(glm(approve~white,binomial,loanapp)),logLik(glm(approve~1,binomial,loanapp)),"\n")
cat("CRIME2\n");data(crime2);s(lm(crmrte~d87+unem,crime2));print(summary(lm(crmrte~unem,subset(crime2,d87==1)))$coef);d<-crime2;i<-d$d87==1;dc<-d$crmrte[i]-d$crmrte[!i];du<-d$unem[i]-d$unem[!i];m<-lm(dc~du);s(m);cat(length(dc),summary(m)$r.sq,mean(du),mean(dc),"\n")
cat("INJURY MI\n");data(injury);u<-subset(injury,mi==1);m<-lm(ldurat~afchnge*highearn,u);s(m);cat(nobs(m),summary(m)$r.sq,"\n");print(aggregate(ldurat~afchnge+highearn,u,function(z)c(mean(z),length(z))));k<-subset(injury,ky==1);print(aggregate(ldurat~afchnge+highearn,k,mean))
cat("PHILLIPS\n");data(phillips);z<-subset(phillips,year<=1996);n<-nrow(z);y<-z$unem;m<-lm(diff(y)~y[-n]);s(m);cat(nobs(m),"media",mean(y),"\n");print(tail(z[,1:3],3));a<-acf(residuals(m),plot=F)$acf[2:3];print(a)
sh<-function(y,q=1){d<-diff(y);mu<-mean(d);e<-d-mu;S<-sum(e^2);cat("y",y,"\n d",round(d,2),"\n media",mu,"S",S,"r1",sum(e[-1]*e[-length(e)])/S,"r2",sum(e[-(1:2)]*e[1:(length(e)-2)])/S,"b",1.96/sqrt(length(d)),"\n")}
sh(c(12.0,12.5,12.3,13.1,13.0,13.7,13.6,14.4,14.2));sh(c(20,21,20.6,21.8,21.5,22.7,22.3,23.6))
