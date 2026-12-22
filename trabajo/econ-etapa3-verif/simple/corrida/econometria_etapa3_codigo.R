library(pROC)
library(marginaleffects)
options(scipen = 999, digits = 4)

dt_mod <- dt[, c(x_finales, "PREF_TOP3_DUMMY")]
muestras <- split_df(dt_mod, y = "PREF_TOP3_DUMMY", ratios = c(0.7, 0.3), seed = 2026)
train <- as.data.frame(muestras$train)
test  <- as.data.frame(muestras$test)

c(n_train = nrow(train), n_test = nrow(test))
c(tasa_train = mean(train$PREF_TOP3_DUMMY), tasa_test = mean(test$PREF_TOP3_DUMMY))

train_woe <- as.data.frame(woebin_ply(train, bins_adj[x_finales]))
test_woe  <- as.data.frame(woebin_ply(test,  bins_adj[x_finales]))


m1 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
            PROMEDIO_NOTAS_woe + TP_DUMMY_woe + DEPENDENCIA_3_woe +
            EDAD_MESES_woe + BEA_woe + RINDE_M2_woe,
          family = binomial(), data = train_woe)

m2 <- step(m1, direction = "both", trace = 0)

m_top6 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
                PROMEDIO_NOTAS_woe + TP_DUMMY_woe + DEPENDENCIA_3_woe +
                EDAD_MESES_woe,
              family = binomial(), data = train_woe)

m3 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
            PROMEDIO_NOTAS_woe + TP_DUMMY_woe + EDAD_MESES_woe,
          family = binomial(), data = train_woe)

summary(m1)
summary(m2)
summary(m_top6)
summary(m3)


controles <- c("",
               "+ CLEC_REG_ACTUAL_woe",
               "+ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe",
               "+ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe + PROMEDIO_NOTAS_woe + TP_DUMMY_woe + EDAD_MESES_woe")

for (v in c("DEPENDENCIA_3_woe", "BEA_woe", "RINDE_M2_woe")) {
  for (k in controles) {
    f <- as.formula(paste("PREF_TOP3_DUMMY ~", v, k))
    m <- glm(f, family = binomial(), data = train_woe)
    cat(v, k, ":", round(coef(m)[v], 3), "\n")
  }
}


data.frame(modelo = c("M1", "M2", "Top6", "M3"),
           n_var  = c(length(coef(m1)), length(coef(m2)), length(coef(m_top6)), length(coef(m3))) - 1,
           AIC    = c(AIC(m1), AIC(m2), AIC(m_top6), AIC(m3)),
           BIC    = c(BIC(m1), BIC(m2), BIC(m_top6), BIC(m3)))


p_train <- list(M1   = predict(m1, train_woe, type = "response"),
                M2   = predict(m2, train_woe, type = "response"),
                Top6 = predict(m_top6, train_woe, type = "response"),
                M3   = predict(m3, train_woe, type = "response"))

p_test <- list(M1   = predict(m1, test_woe, type = "response"),
               M2   = predict(m2, test_woe, type = "response"),
               Top6 = predict(m_top6, test_woe, type = "response"),
               M3   = predict(m3, test_woe, type = "response"))

lab_train <- list(M1 = train_woe$PREF_TOP3_DUMMY, M2 = train_woe$PREF_TOP3_DUMMY,
                  Top6 = train_woe$PREF_TOP3_DUMMY, M3 = train_woe$PREF_TOP3_DUMMY)
lab_test <- list(M1 = test_woe$PREF_TOP3_DUMMY, M2 = test_woe$PREF_TOP3_DUMMY,
                 Top6 = test_woe$PREF_TOP3_DUMMY, M3 = test_woe$PREF_TOP3_DUMMY)

eva_train <- perf_eva(pred = p_train, label = lab_train,
                      binomial_metric = c("ks", "auc", "gini"),
                      show_plot = c("ks", "roc"), title = "Entrenamiento")
eva_test <- perf_eva(pred = p_test, label = lab_test,
                     binomial_metric = c("ks", "auc", "gini"),
                     show_plot = c("ks", "roc"), title = "Test")

met_train <- do.call(rbind, eva_train$binomial_metric)
met_test  <- do.call(rbind, eva_test$binomial_metric)
comp <- data.frame(modelo     = names(eva_train$binomial_metric),
                   KS_train   = met_train$KS,   KS_test   = met_test$KS,
                   AUC_train  = met_train$AUC,  AUC_test  = met_test$AUC,
                   Gini_train = met_train$Gini, Gini_test = met_test$Gini)
comp$caida_gini <- comp$Gini_train - comp$Gini_test
comp

auc_proc <- c(auc(roc(train_woe$PREF_TOP3_DUMMY, p_train$M1)),
              auc(roc(train_woe$PREF_TOP3_DUMMY, p_train$M2)),
              auc(roc(train_woe$PREF_TOP3_DUMMY, p_train$Top6)),
              auc(roc(train_woe$PREF_TOP3_DUMMY, p_train$M3)))
auc_proc
round(comp$AUC_train - auc_proc, 4)


indicadores <- function(prob, real, corte) {
  pred <- ifelse(prob >= corte, 1, 0)
  mc   <- table(Real = factor(real, levels = c(0, 1)),
                Predicho = factor(pred, levels = c(0, 1)))
  VP <- mc["1", "1"]; VN <- mc["0", "0"]; FP <- mc["0", "1"]; FN <- mc["1", "0"]
  sens <- VP / (VP + FN)
  prec <- VP / (VP + FP)
  list(matriz = mc,
       metricas = c(Exactitud     = (VP + VN) / sum(mc),
                    Sensibilidad  = sens,
                    Especificidad = VN / (VN + FP),
                    Precision     = prec,
                    F1            = 2 * prec * sens / (prec + sens)))
}
corte <- mean(train$PREF_TOP3_DUMMY)
corte

res_train <- lapply(p_train, indicadores, real = train_woe$PREF_TOP3_DUMMY, corte = corte)
res_test  <- lapply(p_test,  indicadores, real = test_woe$PREF_TOP3_DUMMY,  corte = corte)

res_train$M3$matriz
res_test$M3$matriz
round(sapply(res_train, function(r) r$metricas), 3)
round(sapply(res_test,  function(r) r$metricas), 3)

1 - mean(test$PREF_TOP3_DUMMY)


par(mfrow = c(2, 3))
for (v in c("CLEC_REG_ACTUAL", "MATE1_REG_ACTUAL", "PROMEDIO_NOTAS", "TP_DUMMY", "EDAD_MESES")) {
  tramos <- bins_adj[[v]]
  tramos <- tramos[tramos$bin != "missing", ]
  prob <- c()
  for (j in 1:nrow(tramos)) {
    d <- train_woe
    d[[paste0(v, "_woe")]] <- tramos$woe[j]
    prob[j] <- mean(predict(m3, d, type = "response"))
  }
  cat("\n---", v, "---\n")
  print(data.frame(tramo      = tramos$bin,
                   prob_media = round(100 * prob, 1),
                   epp_pp     = round(100 * (prob - prob[1]), 1)))
  plot(100 * prob, type = "b", main = v, xlab = "Tramo",
       ylab = "Prob. media (%)", ylim = c(0, 60))
  abline(h = 100 * mean(train$PREF_TOP3_DUMMY), col = "red", lty = 2)
}
par(mfrow = c(1, 1))


train$CLEC_100   <- train$CLEC_REG_ACTUAL / 100
train$M1_100     <- train$MATE1_REG_ACTUAL / 100
train$EDAD_ANIOS <- train$EDAD_MESES / 12

m_orig <- glm(PREF_TOP3_DUMMY ~ CLEC_100 + M1_100 + PROMEDIO_NOTAS + TP_DUMMY + EDAD_ANIOS,
              family = binomial(), data = train)
summary(m_orig)

round(cbind(OR = exp(coef(m_orig)), exp(confint.default(m_orig))), 3)

avg_slopes(m_orig)

p_orig <- predict(m_orig, type = "response")
coef(m_orig) * mean(p_orig * (1 - p_orig))
