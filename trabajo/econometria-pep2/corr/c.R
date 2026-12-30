suppressMessages(library(urca));d<-read.csv("2026-12-17-imacec.csv");y<-log(ts(d[[2]],start=c(1996,1),frequency=12));tr<-head(window(y,end=c(2019,9)),-12);u<-log(UKgas);u<-head(u,-4);a<-log(AirPassengers)
for(L in c(1,4,12,13,24))for(k in 1:3){x<-list(tr,u,a)[[k]];cat(c("imacec","ukgas","airp")[k],"lags",L,"trend",round(ur.df(x,"trend",lags=L)@teststat[1],2)," dif drift",round(ur.df(diff(x),"drift",lags=L)@teststat[1],2),"\n")}
for(k in 1:3){x<-list(tr,u,a)[[k]];z<-ur.df(x,"trend",lags=c(24,8,24)[k],selectlags="AIC");cat("selAIC",z@lags,round(z@teststat[1],2),"\n")}
