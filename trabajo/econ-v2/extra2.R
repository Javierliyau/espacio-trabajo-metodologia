suppressMessages(invisible(capture.output(source("etapa3_modelo_logit.R", encoding = "UTF-8"))))
options(width = 200, digits = 7)
for (n in names(modelos)) { cat("==", n, "\n"); print(round(coef(summary(modelos[[n]]))[, c(1, 4)], 5)) }
cat("== val\n"); print(as.data.frame(comp_val), digits = 5)
cat("== bins etapa 2 (base completa) vs train\n")
for (v in x_finales) cat(v, "| E2:", bins_adj[[v]]$bin, "IV", round(bins_adj[[v]]$total_iv[1], 4), "\n", v, "| tr:", bins_train[[v]]$bin, "IV", round(bins_train[[v]]$total_iv[1], 4), "\n")
cat("TP bins E2\n"); print(as.data.frame(bins_adj$TP_DUMMY))
