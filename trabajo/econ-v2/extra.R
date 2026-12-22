options(width = 200, warn = 1)
source("etapa3_modelo_logit.R", encoding = "UTF-8")
options(digits = 8)
cat("=== AIC BIC McFadden\n"); print(comp)
cat("=== KS optimo (TPR-FPR)\n")
for (nm in c("train", "test")) {
  p <- if (nm == "train") p_train$M3 else p_test$M3
  y <- if (nm == "train") train_woe$PREF_TOP3_DUMMY else test_woe$PREF_TOP3_DUMMY
  o <- order(p, decreasing = TRUE)
  d <- cumsum(y[o]) / sum(y) - cumsum(1 - y[o]) / sum(1 - y)
  last <- !duplicated(p[o], fromLast = TRUE)
  i <- which(last)[which.max(d[last])]
  cat(nm, "corte", p[o][i], "KS", d[i], "\n")
}
png("salidas/ks_roc_train.png", width = 2000, height = 1000, res = 200)
invisible(perf_eva(pred = p_train, label = modelos %>% map(~ train_woe$PREF_TOP3_DUMMY),
                   binomial_metric = c("ks", "auc", "gini"), show_plot = c("ks", "roc"), title = "Entrenamiento"))
dev.off()
png("salidas/ks_roc_test.png", width = 2000, height = 1000, res = 200)
invisible(perf_eva(pred = p_test, label = modelos %>% map(~ test_woe$PREF_TOP3_DUMMY),
                   binomial_metric = c("ks", "auc", "gini"), show_plot = c("ks", "roc"), title = "Test"))
dev.off()
save(comp, comp_val, epp, res_train, res_test, bins_train, file = "datos/etapa3_res.RData")
