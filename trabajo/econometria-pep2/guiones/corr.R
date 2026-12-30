suppressMessages({library(forecast);library(wooldridge);library(urca);library(tseries)})
f<-function(x,n,L=16){a<-acf(x,lag.max=L,plot=F)$acf[-1];p<-pacf(x,lag.max=L,plot=F)$acf
 b<-1.96/sqrt(length(x));for(k in 1:2){v<-list(a,p)[[k]];plot(1:L,v,type="h",ylim=c(-1,1),lwd=2.5,xlab="rezago",ylab="",main=paste(c("ACF","PACF")[k],n));abline(h=c(0,-b,b),lty=c(1,2,2),col=c(1,4,4))}
 cat(n,"T=",length(x),"b=",round(b,3),"\n ACF",round(a[1:6],2),"| 12:",round(a[min(12,L)],2),"\n PACF",round(p[1:6],2),"| 12:",round(p[min(12,L)],2),"\n")}
buscar<-function(m,s0,crit){for(s in s0:(s0+3000)){set.seed(s);x<-arima.sim(m,200);a<-acf(x,plot=F,lag.max=8)$acf[-1];p<-pacf(x,plot=F,lag.max=8)$acf;if(crit(a,p)){cat("semilla",s,"\n");return(x)}}}
b<-1.96/sqrt(200)
A<-buscar(list(ar=.7),100,function(a,p)abs(a[1]-.7)<.03&all(abs(p[2:8])<b)&all(diff(a[1:4])<0)&a[3]>.25)
B<-buscar(list(ma=-.5),100,function(a,p)abs(a[1]+.4)<.03&all(abs(a[2:8])<b)&p[2]< -b&p[3]< -.05)
C<-buscar(list(ar=c(.5,.3)),100,function(a,p)abs(p[2]-.3)<.03&all(abs(p[3:8])<b)&a[4]>.35&all(diff(a[1:5])<0))
D<-buscar(list(ma=c(.6,.4)),100,function(a,p)abs(a[1]-.55)<.04&abs(a[2]-.26)<.04&all(abs(a[3:8])<b)&p[2]<.1)
E<-buscar(list(ar=.8,ma=.5),100,function(a,p)a[1]>.8&p[2]< -b&p[3]>.1&all(diff(a[1:5])<0)&a[4]>.35)
G<-buscar(list(ar=-.6),100,function(a,p)abs(a[1]+.6)<.03&all(abs(p[2:8])<b)&a[2]>.3&a[3]< -.15)
for(s in 1:500){set.seed(s);H<-cumsum(rnorm(200,.05));if(acf(H,plot=F)$acf[2]>.97&&all(abs(pacf(H,plot=F)$acf[2:8])<b))break}
S<-arima.sim(list(ma=c(rep(0,11),.0)),12);set.seed(7);e<-rnorm(260);S<-(filter(e,c(1,-.4,rep(0,10),-.6,.24),sides=1))[15:260]
pdf("../fig/banco.pdf",width=8.2,height=10.2);par(mfrow=c(5,2),mar=c(3.2,2.5,2,.6),mgp=c(1.8,.6,0))
f(A,"A");f(B,"B");f(C,"C");f(H,"D");f(S,"E",26);dev.off()
pdf("../fig/simul.pdf",width=8.2,height=6.2);par(mfrow=c(3,2),mar=c(3.2,2.5,2,.6),mgp=c(1.8,.6,0))
f(D,"X");f(G,"Y");f(E,"Z");dev.off()
data(intqrt);r<-ts(intqrt$r3);d<-diff(r)
pdf("../fig/r3.pdf",width=8.2,height=6.2);par(mfrow=c(3,2),mar=c(3.2,2.5,2,.6),mgp=c(1.8,.6,0))
plot(r,main="r3, tasa a 3 meses (%)",ylab="");plot(d,main="primera diferencia de r3",ylab="");f(r,"r3");f(d,"dif. de r3");dev.off()
for(o in list(c(1,1,0),c(0,1,1),c(2,1,0),c(1,1,1),c(0,1,2),c(2,1,2),c(0,1,0),c(1,0,0))){m<-Arima(r,order=o);cat("ARIMA",o,"AIC",round(AIC(m),1),"BIC",round(BIC(m),1),"LB12 p",round(Box.test(residuals(m),12,"Ljung",fitdf=o[1]+o[3])$p.value,3)," coef",round(coef(m),3),"\n")}
print(auto.arima(r,stepwise=F,approximation=F))
