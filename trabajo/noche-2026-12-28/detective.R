set.seed(as.integer(commandArgs(TRUE)[1]))
n <- 200
casos <- list(list(ar=0.7), list(ar=c(0.5,0.3)), list(ma=0.7), list(ma=c(0.6,0.4)), list(ar=0.6,ma=0.4))
nom <- c("AR(1) phi=0.7","AR(2) phi=0.5,0.3","MA(1) theta=0.7","MA(2) theta=0.6,0.4","ARMA(1,1) phi=0.6 theta=0.4")
k <- sample(5,1); y <- arima.sim(casos[[k]], n)
print(round(acf(y,8,plot=FALSE)$acf[-1],2)); print(round(pacf(y,8,plot=FALSE)$acf,2))
print(sapply(list(c(1,0,0),c(2,0,0),c(0,0,1),c(0,0,2),c(1,0,1)), function(o) round(BIC(arima(y,o)),1)))
cat(nom[k],"\n")
