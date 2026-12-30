suppressMessages({library(forecast);library(parallel)})
d<-read.csv("todas.csv"); d<-d[grepl("[|]0$",d$id),];L<-split(d,d$id);L<-L[order(-sapply(L,function(z)z$s[1]))]
f<-function(z){suppressMessages(library(forecast)); s<-z$s[1];h<-if(s==12)12 else 8;y<-ts(log(z$y),frequency=s);n<-length(y);tr<-ts(y[1:(n-h)],frequency=s);te<-exp(y[(n-h+1):n])
 mp<-function(p) mean(abs(exp(as.numeric(p))/te-1))*100
 g<-function(...){m<-tryCatch(auto.arima(tr,...),error=function(e)NULL); if(is.null(m))return(rep(NA,6)); a<-arimaorder(m);lb<-Box.test(residuals(m)[-(1:(s+1))],lag=2*s,type="Ljung",fitdf=sum(a[c(1,3)],if(length(a)>3)a[c(4,6)]else 0))$p.value; c(d=unname(a[2]),D=if(length(a)>3)unname(a[5])else 0,lb=lb,mp=mp(forecast(m,h=h)$mean),k=length(coef(m)),aicc=m$aicc)}
 a<-g(); b<-g(D=1); x<-g(seasonal=FALSE); ac<-acf(diff(tr[1:(n-2*h)]),lag.max=s,plot=FALSE)$acf[s+1]
 data.frame(id=z$id[1],s=s,acs=ac,t(setNames(a,paste0("a_",names(b)))),t(setNames(b,paste0("b_",names(b)))),t(setNames(x,paste0("x_",names(b)))),ing=mp(rep(tr[(n-h-s+1):(n-h)],length.out=h)))}
cl<-makeCluster(6);invisible(parLapplyLB(cl,L,function(z,g0){r<-g0(z);write.table(r,paste0("autop/",gsub("[^A-Za-z0-9]","_",z$id[1]),".csv"),sep=",",row.names=FALSE)},g0=f,chunk.size=1));stopCluster(cl);cat("FIN",length(L),"\n")
