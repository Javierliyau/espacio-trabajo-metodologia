# Busca semillas cuyo correlograma muestral sea legible y guarda las figuras
T <- 240; b <- 1.96/sqrt(T)
ok <- function(x, tipo){ a <- acf(x,plot=FALSE,lag.max=24)$acf[-1]; p <- pacf(x,plot=FALSE,lag.max=24)$acf[,1,1]
  if(tipo=="ar2") all(abs(p[1:2])>.25) && sum(abs(p[3:24])>b)==0 && all(abs(a[1:4])>b)
  else all(abs(a[1:2])>.25) && sum(abs(a[3:24])>b)==0 && sum(abs(p[1:4])>b)>=3 }
busca <- function(mod,tipo){ for(s in 1:4000){ set.seed(s); x <- as.numeric(arima.sim(mod,n=T,n.start=200)); if(ok(x,tipo)) return(list(s=s,x=x)) } ; stop("nada") }
A <- busca(list(ar=c(0.5,0.35)),"ar2"); B <- busca(list(ma=c(0.6,0.45)),"ma2")
set.seed(7); est <- 3*sin(2*pi*(1:T)/12)+1.5*cos(2*pi*(1:T)/6); C <- list(s=7,x=cumsum(rnorm(T,.05,.6))+est)
cat("semillas",A$s,B$s,"banda",round(b,3),"\n")
for(n in c("A","B","C")){ x <- get(n)$x; cat(n,"ACF",round(acf(x,plot=F,lag.max=24)$acf[2:9],2),"| r12",round(acf(x,plot=F)$acf[13],2),"PACF",round(pacf(x,plot=F)$acf[1:8],2),"\n") }
f <- "C:/Proyecto Metodologia de estudio/datos/material/econometria-ii/2026-12-25-simulacro-pep-2-correlogramas.pdf"
pdf(f,width=8.2,height=6.6); par(mfrow=c(3,2),mar=c(3.2,3.6,2,.6),mgp=c(2,.6,0),las=1)
g <- function(v,t,y){ plot(1:24,v,type="h",lwd=3,ylim=c(min(-.35,min(v)),1),xlab="Rezago",ylab=y,main=t,xaxt="n",cex.main=1); axis(1,c(1,2,3,4,6,8,10,12,14,16,18,20,22,24),cex.axis=.8); abline(h=0); abline(h=c(-b,b),lty=2,col="blue") }
for(n in c("A","B","C")){ x <- get(n)$x; g(acf(x,plot=F,lag.max=24)$acf[-1],paste("Serie",n,"- ACF"),"ACF"); g(pacf(x,plot=F,lag.max=24)$acf[,1,1],paste("Serie",n,"- PACF"),"PACF") }
invisible(dev.off())
fa <- arima(A$x,order=c(2,0,0)); fb <- arima(B$x,order=c(0,0,2)); print(round(coef(fa),2)); print(round(coef(fb),2))
for(o in list(c(1,0,0),c(2,0,0),c(0,0,2),c(3,0,0))){ m <- arima(A$x,order=o); cat("A",o,"AIC",round(AIC(m),1),"BIC",round(BIC(m),1),"LB p",round(Box.test(residuals(m),lag=12,type="Ljung",fitdf=sum(o))$p.value,3),"\n") }
