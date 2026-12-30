source(textConnection(readLines("auto2.R")[1:(length(readLines("auto2.R"))-1)]))
z<-L[[length(L)]]; print(z$id[1]); print(system.time(r<-f(z))); print(r)
