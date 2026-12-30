suppressMessages({library(wooldridge);library(AER);library(lmtest);library(sandwich);library(plm);library(tseries);library(urca);library(pROC)})
p<-function(...) cat(sprintf(...),"\n")
q<-function(m,v,V=NULL) coeftest(m,vcov.=if(is.null(V)) vcov(m) else V)[v,c(1,2,4)]
data(kielmc); m<-lm(lrprice~y81*nearinc,kielmc); m2<-lm(lrprice~y81*nearinc+age+agesq+lintst+lland+larea+rooms+baths,kielmc)
a<-q(m,"y81:nearinc");b<-q(m,"y81:nearinc",vcovHC(m,"HC1"));c2<-q(m2,"y81:nearinc",vcovHC(m2,"HC1")); p("KIELMC log: DiD %.3f p=%.3f | HC1 p=%.3f | con controles %.3f p=%.3f",a[1],a[3],b[3],c2[1],c2[3])
data(injury); d<-subset(injury,ky==1); m<-lm(ldurat~afchnge*highearn,d); a<-q(m,"afchnge:highearn");b<-q(m,"afchnge:highearn",vcovHC(m,"HC1")); p("INJURY KY: %.3f p=%.4f | HC1 p=%.4f",a[1],a[3],b[3])
d<-subset(injury,mi==1); m<-lm(ldurat~afchnge*highearn,d); a<-q(m,"afchnge:highearn"); p("INJURY MI: %.3f p=%.3f",a[1],a[3])
data(Fatalities); F<-transform(Fatalities,r=10000*fatal/pop); P<-pdata.frame(F,index=c("state","year"))
m<-lm(r~beertax,subset(F,year==1982));a<-q(m,"beertax");m1<-lm(r~beertax,F);a1<-q(m1,"beertax"); f<-plm(r~beertax,P,model="within");ft<-plm(r~beertax,P,model="within",effect="twoways");re<-plm(r~beertax,P,model="random")
cl<-function(m) coeftest(m,vcov.=vcovHC(m,type="HC1",cluster="group"))["beertax",c(1,4)]
p("FATALITIES: 1982 %.3f p=%.2f | agrupado %.3f p=%.4f | EF %.3f p=%.4f, agrupada por estado p=%.3f | EF doble %.3f p=%.3f, agrupada p=%.3f | EA %.3f | Hausman p=%.4f",a[1],a[3],a1[1],a1[3],coef(f),summary(f)$coef[1,4],cl(f)[2],coef(ft),summary(ft)$coef[1,4],cl(ft)[2],coef(re)["beertax"],phtest(f,re)$p.value)
data(mroz); fo<-inlf~nwifeinc+educ+exper+expersq+age+kidslt6+kidsge6; l<-lm(fo,mroz); g<-glm(fo,binomial,mroz); pr<-glm(fo,binomial("probit"),mroz); am<-function(g,f) mean(f(predict(g)))*coef(g)
ph<-fitted(g); cm<-table(ph>.5,mroz$inlf); p("MROZ: kidslt6 MPL %.3f | logit EPP %.3f | probit EPP %.3f | MPL fuera [0,1] %d | McFadden %.3f | acierto %.3f | AUC %.3f",coef(l)["kidslt6"],am(g,dlogis)["kidslt6"],am(pr,dnorm)["kidslt6"],sum(fitted(l)<0|fitted(l)>1),1-g$deviance/g$null.deviance,sum(diag(cm))/sum(cm),as.numeric(auc(roc(mroz$inlf,ph,quiet=TRUE))))
u<-function(n,x,k){x<-na.omit(as.numeric(x)); a<-suppressWarnings(adf.test(x)); s<-suppressWarnings(kpss.test(x)); z<-ur.df(x,"drift",lags=k); zt<-ur.df(x,"trend",lags=k); p("%-22s n=%d | adf.test (con tendencia, k=%d) p=%.2f | KPSS p=%.2f | ur.df deriva t=%.2f (5%%: %.2f) tendencia t=%.2f (%.2f)",n,length(x),a$parameter,a$p.value,s$p.value,z@teststat[1],z@cval[1,2],zt@teststat[1],zt@cval[1,2])}
data(intqrt);u("INTQRT r3",intqrt$r3,0); u("INTQRT diff r3",diff(intqrt$r3),0); data(phillips);u("PHILLIPS inf",phillips$inf,1);u("PHILLIPS unem",phillips$unem,1)
W<-commandArgs(TRUE)[1]; i<-read.csv(file.path(W,"2026-12-17-imacec.csv")); u("IMACEC log",log(i[[ncol(i)]]),12); u("IMACEC diff log",diff(log(i[[ncol(i)]])),12)
e<-read.csv(file.path(W,"2026-12-30-ensayo-pep2-practico-r/desempleo.csv")); u("Desocupacion",e[[ncol(e)]],12); u("diff desocupacion",diff(e[[ncol(e)]]),12)
