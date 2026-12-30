suppressWarnings(suppressMessages({library(wooldridge);library(lmtest);library(sandwich);library(pROC)}));options(digits=5)
write.csv(kielmc[,c("year","y81","nearinc","rprice","lrprice","age","agesq","lintst","lland","larea","rooms","baths")],"datos/viviendas.csv",row.names=FALSE)
write.csv(k401ksubs[,c("e401k","inc","age","male","marr","fsize","pira")],"datos/ahorro.csv",row.names=FALSE);file.remove("datos/accidentes.csv","datos/creditos.csv")
k<-read.csv("datos/viviendas.csv");M<-tapply(k$lrprice,list(k$nearinc,k$y81),mean);print(M);print(tapply(k$rprice,list(k$nearinc,k$y81),mean))
r1<-lm(lrprice~y81*nearinc,k);r2<-lm(lrprice~y81*nearinc+age+agesq+lintst+lland+larea+rooms+baths,k)
for(r in list(r1,r2)){v<-vcovHC(r,"HC1");print(coeftest(r,v));print(coefci(r,vcov.=v)["y81:nearinc",]);cat("R2",summary(r)$r.squared,"p MCO",coef(summary(r))["y81:nearinc",4],"exp",exp(coef(r)["y81:nearinc"])-1,"\n")}
print(aggregate(cbind(age,rooms,larea,lintst)~nearinc+y81,k,mean))
h<-read.csv("datos/ahorro.csv");cat("base",mean(h$e401k),nrow(h),"\n");f<-e401k~inc+I(inc^2)+age+I(age^2)+male
m<-lm(f,h);print(coeftest(m,vcovHC(m,"HC1")));cat("fuera",range(fitted(m)),sum(fitted(m)<0|fitted(m)>1),"\n")
l<-glm(f,binomial,h);p<-glm(f,binomial("probit"),h);print(coef(summary(l)));print(coef(l)/coef(p));print(exp(coef(l)["male"]))
ef<-function(m,v){a<-h;a[[v]]<-a[[v]]+1;mean(predict(m,a,type="response")-predict(m,h,type="response"))};a<-h;a$male<-1;b<-h;b$male<-0
cat("inc +1",ef(l,"inc"),"deriv",mean(dlogis(predict(l))*(coef(l)["inc"]+2*coef(l)["I(inc^2)"]*h$inc)),"age+1",ef(l,"age"),"male",mean(predict(l,a,type="response")-predict(l,b,type="response")),"max inc",-coef(l)[2]/2/coef(l)[3],"max age",-coef(l)[4]/2/coef(l)[5],"\n")
print(lrtest(update(l,.~.-age-I(age^2)),l));cat("McF",1-l$deviance/l$null.deviance,"\n")
s1<-function(s,u,pr=FALSE){set.seed(s);i<-sample(nrow(h),round(.7*nrow(h)));m<-glm(f,binomial,h[i,]);q<-predict(m,h[-i,],type="response");y<-h$e401k[-i];if(pr)print(table(real=y,pred=as.integer(q>u)));c(ex=mean((q>u)==y),sen=mean(q[y==1]>u),esp=mean(q[y==0]<=u),auc=as.numeric(auc(roc(y,q,quiet=TRUE))),base=mean(y==0))}
print(rbind(s1(12345678,.5,TRUE),s1(12345678,.39,TRUE)))
for(u in c(.5,.39)){z<-t(sapply(1:150,function(s)s1(s*133337,u)));print(round(apply(z,2,range),3))}
h$t<-cut(h$inc,quantile(h$inc,0:4/4),include.lowest=TRUE);w<-table(h$t,h$e401k);g<-w[,2]/sum(w[,2]);b<-w[,1]/sum(w[,1]);print(cbind(w,g,b,woe=log(g/b),iv=(g-b)*log(g/b)));cat("IV",sum((g-b)*log(g/b)),"\n")
j<-read.csv("datos/capacitacion.csv");z<-j[complete.cases(j[,c("hrsemp","employ","grant","grant_1")]),];print(length(unique(z$fcode)));o<-lm(hrsemp~d88+d89+grant+grant_1+log(employ),z);print(coef(summary(o)))
