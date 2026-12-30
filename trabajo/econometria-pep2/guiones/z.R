suppressMessages({library(forecast);library(wooldridge)})
b<-1.96/sqrt(200);for(s in 100:3100){set.seed(s);x<-arima.sim(list(ar=.8,ma=.5),200);a<-acf(x,plot=F,lag.max=8)$acf[-1];p<-pacf(x,plot=F,lag.max=8)$acf;if(a[1]>.8&p[2]< -b&p[3]>.1&all(diff(a[1:5])<0)&a[4]>.35)break}
cat(s,round(a[1:4],2),round(p[1:4],2),"\n")
for(o in list(c(1,0,0),c(2,0,0),c(3,0,0),c(1,0,1),c(0,0,2),c(2,0,1))){m<-Arima(x,order=o);cat(o,"AIC",round(AIC(m),1),"BIC",round(BIC(m),1),"LB10",round(Box.test(residuals(m),10,"Ljung",fitdf=o[1]+o[3])$p.value,3),round(coef(m),2),"\n")}
data(intqrt);print(round(acf(diff(intqrt$r3),plot=F,lag.max=12)$acf[-1],2))
