suppressWarnings(suppressMessages({library(forecast);library(tseries);library(urca);library(jsonlite)}))
s<-fromJSON("tasa_desempleo.json"); f<-as.Date(s[,1]); v<-as.numeric(s[,2]); cat("huecos:",sum(diff(as.numeric(format(f,"%Y"))*12+as.numeric(format(f,"%m")))!=1),"\n")
y<-ts(v[f>="2010-01-01"&f<="2019-12-01"],start=2010,frequency=12); print(round(y,1)); 
cat("nsdiffs",nsdiffs(y),"ndiffs",ndiffs(y),"\n")
tr<-window(y,end=c(2018,12)); te<-window(y,start=2019)
r<-function(x) sprintf("%.2f",acf(x,plot=F,lag.max=24)$acf[-1]); p<-function(x) sprintf("%.2f",pacf(x,plot=F,lag.max=24)$acf)
for(n in c("tr","d1","D12","d1D12")){x<-switch(n,tr=tr,d1=diff(tr),D12=diff(tr,12),d1D12=diff(diff(tr,12)));cat(n,length(x),"adf",adf.test(x)$p.value,"kpss",kpss.test(x)$p.value,"banda",round(1.96/sqrt(length(x)),2),"\nACF ",r(x),"\nPACF",p(x),"\n")}
print(summary(ur.df(as.numeric(tr),type="drift",lags=12,selectlags="AIC"))@teststat);print(summary(ur.df(as.numeric(diff(tr)),type="drift",lags=12,selectlags="AIC"))@teststat)
g<-expand.grid(p=0:3,q=0:3,P=0:2,Q=0:1); o<-do.call(rbind,lapply(seq_len(nrow(g)),function(i){a<-as.integer(g[i,]);do.call(rbind,lapply(0:1,function(D){m<-tryCatch(suppressWarnings(Arima(tr,order=c(a[1],1,a[2]),seasonal=c(a[3],D,a[4]))),error=function(e)NULL);if(is.null(m))return(NULL);k<-sum(a);data.frame(mod=sprintf("(%d,1,%d)(%d,%d,%d)",a[1],a[2],a[3],D,a[4]),D=D,k=k,aicc=m$aicc,bic=m$bic,lb=Box.test(residuals(m),24,"Ljung",fitdf=k)$p.value,rmse=accuracy(forecast(m,h=12),te)[2,"RMSE"])}))}))
for(D in 0:1){z<-o[o$D==D,];print(head(z[order(z$aicc),],9),digits=4)}
print(accuracy(snaive(tr,12),te)[,"RMSE"]);print(accuracy(naive(tr,12),te)[,"RMSE"])
