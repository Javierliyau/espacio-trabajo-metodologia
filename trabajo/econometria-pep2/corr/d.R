suppressMessages({library(forecast);library(lmtest);library(tseries)})
L<-list(jj=JohnsonJohnson,wool=woolyrnq,air=AirPassengers,acc=USAccDeaths,wine=wineind)
for(nm in names(L)){y<-L[[nm]];s<-frequency(y);tr<-head(log(y),-s);te<-tail(y,s)
 cat("==",nm,length(y),"s",s,"adf p",round(suppressWarnings(adf.test(tr)$p.value),2),"kpss",round(suppressWarnings(kpss.test(tr,"Trend")$p.value),3),"d1:",round(suppressWarnings(adf.test(diff(tr))$p.value),2),round(suppressWarnings(kpss.test(diff(tr))$p.value),2),"\n")
 for(D in 0:1){r<-NULL;for(p in 0:2)for(q in 0:2)for(P in 0:D)for(Q in 0:D){m<-tryCatch(Arima(tr,order=c(p,1,q),seasonal=list(order=c(P,D,Q),period=s)),error=function(e)NULL);if(is.null(m))next;k<-p+q+P+Q;f<-exp(forecast(m,h=s)$mean)
  r<-rbind(r,data.frame(m=sprintf("%d1%d %d%d%d",p,q,P,D,Q),AIC=round(AIC(m),1),BIC=round(BIC(m),1),LB=round(Box.test(residuals(m),2*s,"L",fitdf=k)$p.value,3),pmax=if(k)round(max(coeftest(m)[,4]),3) else NA,MAPE=round(100*mean(abs((te-f)/te)),2)))}
 print(head(r[order(r$AIC),],5),row.names=F)}}
