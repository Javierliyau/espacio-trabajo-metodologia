suppressWarnings(suppressMessages({library(forecast);library(tseries);library(lmtest);library(sandwich);library(pROC);library(plm)}))
options(digits=5); d<-read.csv("datos/desempleo.csv"); y<-ts(d$tasa,start=c(2010,1),frequency=12);tr<-window(y,end=c(2018,12));te<-window(y,start=c(2019,1))
print(round(tapply(tr,cycle(tr),mean),2))
for(x in list(tr,diff(tr),diff(diff(tr,12)))) {a<-suppressWarnings(adf.test(x));k<-suppressWarnings(kpss.test(x));cat("ADF",a$statistic,a$p.value,"KPSS",k$statistic,k$p.value,"\n")}
L<-list(m1=Arima(tr,order=c(0,1,3),seasonal=c(0,1,1)),m2=Arima(tr,order=c(1,1,2),seasonal=c(0,1,1)),m3=Arima(tr,order=c(0,1,3),seasonal=c(1,0,1)),m4=Arima(tr,order=c(0,1,1),seasonal=c(0,1,1)))
for(n in names(L)){m<-L[[n]];cat(n,"AICc",m$aicc,"BIC",m$bic,"LB24",Box.test(residuals(m),24,"Ljung-Box",fitdf=length(coef(m)))$p.value,"RMSE",accuracy(forecast(m,h=12),te)[2,"RMSE"],"\n")}
print(coeftest(L$m1));checkresiduals(L$m1,plot=FALSE);f<-forecast(L$m1,h=12);print(round(cbind(real=te,f$mean,f$lower[,2],f$upper[,2]),2))
cat("snaive",accuracy(snaive(tr,12),te)[2,"RMSE"],"naive",accuracy(naive(tr,12),te)[2,"RMSE"],"\n");cat("auto:");print(auto.arima(tr)$arma)
b<-read.csv("datos/accidentes.csv");k<-subset(b,ky==1);M<-with(k,tapply(ldurat,list(highearn,afchnge),mean));print(M);cat("DiD",(M[2,2]-M[2,1])-(M[1,2]-M[1,1]),"\n")
r1<-lm(ldurat~afchnge*highearn,k);print(summary(r1)$r.squared);cat("IC rob",coefci(r1,vcov.=vcovHC(r1,"HC1"))[4,],"exp",exp(coef(r1)[4])-1,"\n");print(c(ky=nrow(k),mi=sum(b$mi==1)))
c0<-read.csv("datos/creditos.csv");p<-glm(approve~white,binomial("probit"),c0);print(coef(summary(p)));print(predict(p,data.frame(white=0:1),type="response"));print(coef(summary(lm(approve~white,c0))));print(table(c0$approve))
cc<-na.omit(c0);f<-approve~white+obrat+loanprc+chist+pubrec+married;l<-glm(f,binomial,cc);print(exp(coef(l)));l0<-update(l,.~.-obrat-loanprc);print(lrtest(l0,l));cat("McF",1-l$deviance/l$null.deviance,"\n")
print(mean(dlogis(predict(l)))*coef(l)["white"]);
set.seed(12345678);i<-sample(nrow(cc),round(.7*nrow(cc)));m<-glm(f,binomial,cc[i,]);q<-predict(m,cc[-i,],type="response");for(u in c(.5,.88)){t<-table(real=cc$approve[-i],pred=factor(as.integer(q>u),0:1));print(t);cat(u,"ex",sum(diag(t))/sum(t),"sen",t[2,2]/sum(t[2,]),"esp",t[1,1]/sum(t[1,]),"\n")};print(auc(roc(cc$approve[-i],q,quiet=TRUE)))
j<-read.csv("datos/capacitacion.csv");e<-plm(hrsemp~d88+d89+grant+grant_1+log(employ),j,index=c("fcode","year"),model="within");print(summary(e))
cc$t<-cut(cc$obrat,quantile(cc$obrat,0:4/4),include.lowest=TRUE);w<-table(cc$t,cc$approve);g<-w[,2]/sum(w[,2]);h<-w[,1]/sum(w[,1]);print(cbind(w,g,h,woe=log(g/h),iv=(g-h)*log(g/h)));cat("IV",sum((g-h)*log(g/h)),"\n")
