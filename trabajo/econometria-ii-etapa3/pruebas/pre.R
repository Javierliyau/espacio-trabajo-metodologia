suppressMessages(library(scorecard)); options(width=170,digits=4,scipen=999)
b <- readRDS("../base-etapa-3.rds"); dt <- as.data.frame(b$dt); bins <- b$bins_adj
x <- b$iv_tab$variable[b$iv_tab$variable %in% b$x_finales]; x5 <- setdiff(x, c("DEPENDENCIA_3","BEA","RINDE_M2"))
dt$y <- dt$PREF_TOP3_DUMMY
W <- suppressMessages(as.data.frame(woebin_ply(dt[,c(x,"y")], bins[x]))); W$post <- b$flag_postula
fit <- function(v,d){TT<<-d; eval(bquote(glm(.(reformulate(paste0(v,"_woe"),"y")), binomial(), TT)))}
auc <- function(p,y){r<-rank(p);n1<-sum(y);n0<-length(y)-n1;(sum(r[y==1])-n1*(n1+1)/2)/(n1*n0)}
ks <- function(p,y){u<-sort(unique(p));max(abs(ecdf(p[y==0])(u)-ecdf(p[y==1])(u)))}
