############## ECONOMETRÍA II — USACH #######################
############## TRABAJO: ETAPA 3 #######################
# Nombres: David Cuevas, Javier Li-Yau, Benjamín Lizana y Ana Nacif
# Regresión logística: tres modelos candidatos con las 8 X en WOE de la
# Etapa 2, elección del mejor, validación en test e interpretación.
# Variable objetivo: PREF_TOP3_DUMMY
# (1 = quedó matriculado en una de sus 3 primeras preferencias)
#
# Para correrlo: dejar este script en la misma carpeta que el código final de
# la Etapa 2. Si no lo encuentra, R abre una ventana para elegirlo. La Etapa 2
# deja listos `dt`, `bins_adj`, `iv_tab` y `x_finales`, que son el punto de
# partida de esta etapa. Las tablas y figuras quedan en la carpeta "salidas".

archivo_etapa2 <- "econometria_etapa2_codigo_final_final.R"
if (!file.exists(archivo_etapa2)) {
  cat("Elija el código final de la Etapa 2 (econometria_etapa2_codigo_final_final.R)\n")
  archivo_etapa2 <- file.choose()
}
source(archivo_etapa2, encoding = "UTF-8")

# writexl, tidyverse y scorecard ya quedan cargados por la Etapa 2
library(pROC)             # AUC, como comprobación (ayudantía 2)
library(marginaleffects)  # efectos marginales promedio (ayudantía 2)
options(scipen = 999, digits = 4)
dir.create("salidas", showWarnings = FALSE)

# =============================================================================
# 1. MUESTRAS DE ENTRENAMIENTO (70 %) Y TEST (30 %)
# =============================================================================
# Las 8 X ordenadas de mayor a menor IV (el orden sirve para el M3 del profesor)
x_iv <- iv_tab$variable[iv_tab$variable %in% x_finales]
x_iv

dt_mod <- dt[, c(x_iv, "PREF_TOP3_DUMMY")]
names(dt_mod)[names(dt_mod) == "PREF_TOP3_DUMMY"] <- "y"

# misma semilla y misma función que el script de German Credit
muestras <- split_df(dt_mod, y = "y", ratios = c(0.7, 0.3), seed = 2026)
train <- as.data.frame(muestras$train)
test  <- as.data.frame(muestras$test)

n_muestras <- c(n_train = nrow(train), n_test = nrow(test))
n_muestras
tasas_y <- c(tasa_train = mean(train$y), tasa_test = mean(test$y))
tasas_y
stopifnot(sum(n_muestras) == nrow(dt))

# =============================================================================
# 2. VARIABLES EN WOE CON LOS TRAMOS DEFINITIVOS DE LA ETAPA 2
# =============================================================================
# Los tramos se armaron en la Etapa 2; aquí solo se aplican a cada muestra.
train_woe <- as.data.frame(woebin_ply(train, bins_adj[x_iv]))
test_woe  <- as.data.frame(woebin_ply(test,  bins_adj[x_iv]))
x_woe <- paste0(x_iv, "_woe")

# =============================================================================
# 3. TRES MODELOS CANDIDATOS CON VARIABLES WOE
# =============================================================================
# Con el WOE de scorecard, ln(%Y=1 / %Y=0), todos los betas deberían salir
# positivos: el WOE ya trae la dirección de cada tramo. Un beta negativo es un
# signo contrario al esperado.

# M1: las 8 X definitivas de la Etapa 2
f1 <- as.formula(paste("y ~", paste(x_woe, collapse = " + ")))
m1 <- glm(f1, family = binomial(), data = train_woe)
summary(m1)

# M2: stepwise por AIC partiendo de M1
m2 <- step(m1, direction = "both", trace = 0)
summary(m2)
formula(m2)

# Receta del profesor para el M3: las 6 de mayor IV
top6 <- x_iv[1:6]
f3_top6 <- as.formula(paste("y ~", paste(paste0(top6, "_woe"), collapse = " + ")))
m3_top6 <- glm(f3_top6, family = binomial(), data = train_woe)
summary(m3_top6)

# Signos contrarios: ¿son de la variable o aparecen al controlar por puntajes?
# Se estima cada variable sola y se van agregando los puntajes
x_dudosas <- c("DEPENDENCIA_3", "BEA", "RINDE_M2")
x_buenas <- setdiff(x_iv, x_dudosas)
controles <- list(sola        = character(0),
                  con_CLEC    = "CLEC_REG_ACTUAL",
                  con_CLEC_M1 = c("CLEC_REG_ACTUAL", "MATE1_REG_ACTUAL"),
                  con_5X      = x_buenas)
beta_controles <- matrix(0, nrow = length(x_dudosas), ncol = length(controles))
rownames(beta_controles) <- x_dudosas
colnames(beta_controles) <- names(controles)
for (v in x_dudosas) {
  for (k in names(controles)) {
    vars_k <- paste0(c(v, controles[[k]]), "_woe")
    f_k <- as.formula(paste("y ~", paste(vars_k, collapse = " + ")))
    m_k <- glm(f_k, family = binomial(), data = train_woe)
    beta_controles[v, k] <- coef(m_k)[paste0(v, "_woe")]
  }
}
beta_controles_redondeado <- round(beta_controles, 3)
beta_controles_redondeado
# Solas, las tres tienen beta cercano a 1, como debe ser en WOE. Al entrar los
# puntajes de CLEC y M1 el beta se va a cero o se da vuelta: lo que predicen
# ya está en los puntajes. La clase de métodos de scoring (diap. 55) advierte
# que un signo contrario es señal de multicolinealidad o de mala tramificación:
# aquí es lo primero (se pisan con los puntajes), aunque el VIF máximo sea 1,73.

# M3 (juicio experto, que el profesor mencionó en clase 5 como otro camino para
# armar candidatos): las 5 X que
# siguen con el signo esperado y son significativas con los puntajes (BEA
# queda positiva, pero no significativa)
x_m3 <- x_buenas
f3 <- as.formula(paste("y ~", paste(paste0(x_m3, "_woe"), collapse = " + ")))
m3 <- glm(f3, family = binomial(), data = train_woe)
summary(m3)

modelos <- list(M1 = m1, M2 = m2, M3_top6 = m3_top6, M3 = m3)

# Tabla de coeficientes de los cuatro modelos (NA = la variable no entra)
coef_tabla <- data.frame(variable = c("(Intercept)", x_woe))
for (k in names(modelos)) {
  s <- coef(summary(modelos[[k]]))
  coef_tabla[[paste0("beta_", k)]] <- s[match(coef_tabla$variable, rownames(s)), "Estimate"]
  coef_tabla[[paste0("p_", k)]]    <- s[match(coef_tabla$variable, rownames(s)), "Pr(>|z|)"]
}
coef_tabla_redondeado <- coef_tabla
coef_tabla_redondeado[, -1] <- round(coef_tabla[, -1], 4)
coef_tabla_redondeado

# =============================================================================
# 4. COMPARACIÓN EN ENTRENAMIENTO: AIC, BIC, KS, AUC Y GINI
# =============================================================================
# Criterio: el del script de German Credit (mayor KS y Gini con menos variables
# y signos correctos; si el Gini difiere en menos de 2 puntos, gana el más
# parsimonioso), más una exigencia nuestra: que las variables sean significativas.

p_train <- list()
p_test  <- list()
for (k in names(modelos)) {
  p_train[[k]] <- predict(modelos[[k]], train_woe, type = "response")
  p_test[[k]]  <- predict(modelos[[k]], test_woe,  type = "response")
}

# KS, AUC y Gini con perf_eva (clase 5), en train y en test
etiquetas_train <- list()
etiquetas_test  <- list()
for (k in names(modelos)) {
  etiquetas_train[[k]] <- train_woe$y
  etiquetas_test[[k]]  <- test_woe$y
}
eva_train <- perf_eva(pred = p_train, label = etiquetas_train,
                      binomial_metric = c("ks", "auc", "gini"), show_plot = FALSE)
eva_test  <- perf_eva(pred = p_test, label = etiquetas_test,
                      binomial_metric = c("ks", "auc", "gini"), show_plot = FALSE)

comp <- data.frame(modelo = names(modelos))
for (i in 1:nrow(comp)) {
  k <- comp$modelo[i]
  g <- modelos[[k]]
  met_tr <- eva_train$binomial_metric[[k]]
  met_te <- eva_test$binomial_metric[[k]]
  comp$n_var[i]       <- length(coef(g)) - 1
  comp$AIC[i]         <- AIC(g)
  comp$BIC[i]         <- BIC(g)
  comp$KS_train[i]    <- met_tr$KS
  comp$KS_test[i]     <- met_te$KS
  comp$AUC_train[i]   <- met_tr$AUC
  comp$AUC_test[i]    <- met_te$AUC
  comp$Gini_train[i]  <- met_tr$Gini
  comp$Gini_test[i]   <- met_te$Gini
  comp$signos_contrarios[i] <- sum(coef(g)[-1] < 0)
  comp$no_signif_5[i] <- sum(coef(summary(g))[-1, "Pr(>|z|)"] > 0.05)
}
comp$caida_gini <- comp$Gini_train - comp$Gini_test

# Comprobación del AUC con roc() y auc() de pROC (ayudantía 2): la diferencia
# con perf_eva debería dar cero
dif_auc <- rep(0, nrow(comp))
for (i in 1:nrow(comp)) {
  k <- comp$modelo[i]
  roc_k <- roc(train_woe$y, p_train[[k]], quiet = TRUE)
  dif_auc[i] <- comp$AUC_train[i] - as.numeric(auc(roc_k))
}
round(dif_auc, 6)

comp_redondeado <- comp
comp_redondeado[, -1] <- round(comp[, -1], 4)
comp_redondeado[, c("modelo", "n_var", "AIC", "BIC", "KS_train", "AUC_train",
                    "Gini_train", "signos_contrarios", "no_signif_5")]

dif_aic_m2_m3_redondeado <- round(comp$AIC[comp$modelo == "M3"] - comp$AIC[comp$modelo == "M2"], 1)
dif_gini_max_redondeado  <- round(100 * (max(comp$Gini_train) - min(comp$Gini_train)), 2)
dif_aic_m2_m3_redondeado
dif_gini_max_redondeado
# Los cuatro quedan prácticamente empatados en discriminación: entre el mejor
# y el peor Gini hay 0,02 puntos (dif_gini_max). M2 tiene el menor AIC, pero
# solo por 1,4 puntos (dif_aic_m2_m3) y conserva RINDE_M2 con signo contrario. M3 tiene el
# menor BIC, ninguna variable con signo contrario ni no significativa, y es
# el que usa menos X. Por el criterio de arriba se elige M3.
mejor <- m3

# =============================================================================
# 5. VALIDACIÓN EN TEST: SOBREAJUSTE, ROC Y MATRIZ DE CONFUSIÓN
# =============================================================================
comp_redondeado[, c("modelo", "KS_train", "KS_test", "Gini_train", "Gini_test", "caida_gini")]

ks_test_m3_redondeado    <- round(100 * comp$KS_test[comp$modelo == "M3"], 1)
gini_test_m3_redondeado  <- round(comp$Gini_test[comp$modelo == "M3"], 3)
caida_gini_m3_redondeado <- round(100 * comp$caida_gini[comp$modelo == "M3"], 2)
ks_test_m3_redondeado
gini_test_m3_redondeado
caida_gini_m3_redondeado
# El KS en test (35,6 %) pasa la referencia de 35 % de la clase, pero por
# poco: cumple, no es holgado. El Gini cae 0,05 puntos de train a test (0,479
# en test), muy lejos de los 10 puntos que indicarían sobreajuste: con más de 117 mil casos en train el
# modelo no alcanza a memorizar la muestra.

# Curvas KS y ROC de los modelos en entrenamiento y en test, con perf_eva como en
# el script de German Credit. Se ven casi encimadas: discriminan igual.
nombres_graf <- c("M1", "M2", "Top6", "M3")

png("salidas/ks_roc_train.png", width = 2400, height = 1200, res = 220)
g_train <- perf_eva(pred = setNames(p_train, nombres_graf),
                    label = setNames(etiquetas_train, nombres_graf),
                    binomial_metric = c("ks", "auc", "gini"),
                    show_plot = c("ks", "roc"), title = "Entrenamiento")
dev.off()

png("salidas/ks_roc_test.png", width = 2400, height = 1200, res = 220)
g_test <- perf_eva(pred = setNames(p_test, nombres_graf),
                   label = setNames(etiquetas_test, nombres_graf),
                   binomial_metric = c("ks", "auc", "gini"),
                   show_plot = c("ks", "roc"), title = "Test")
dev.off()

# Matriz de confusión en train y en test. Punto de corte = tasa de Y = 1 en
# train en vez de 0,5 (respuesta binaria, diap. 52; script de German Credit)
indicadores <- function(prob, real, corte) {
  pred <- ifelse(prob >= corte, 1, 0)
  mc   <- table(Real = factor(real, levels = c(0, 1)),
                Predicho = factor(pred, levels = c(0, 1)))
  VP <- mc["1", "1"]
  VN <- mc["0", "0"]
  FP <- mc["0", "1"]
  FN <- mc["1", "0"]
  sens <- VP / (VP + FN)
  prec <- VP / (VP + FP)
  list(matriz = mc,
       metricas = c(Exactitud     = (VP + VN) / sum(mc),
                    Sensibilidad  = sens,               # matriculados que el modelo detecta
                    Especificidad = VN / (VN + FP),     # no matriculados bien clasificados
                    Precision     = prec,
                    F1            = 2 * prec * sens / (prec + sens)))
}
corte <- mean(train$y)
corte

res_train <- list()
res_test <- list()
for (k in names(modelos)) {
  res_train[[k]] <- indicadores(p_train[[k]], train_woe$y, corte)
  res_test[[k]]  <- indicadores(p_test[[k]],  test_woe$y,  corte)
}
res_train$M3$matriz
confusion_train <- sapply(res_train, function(r) r$metricas)
confusion_train_redondeado <- round(confusion_train, 3)
confusion_train_redondeado
res_test$M3$matriz
confusion_test <- sapply(res_test, function(r) r$metricas)
confusion_test_redondeado <- round(confusion_test, 3)
confusion_test_redondeado

# Comparación con no usar modelo: decir siempre "no se matricula"
exactitud_siempre_0 <- 1 - mean(test$y)
exactitud_siempre_0_redondeado <- round(100 * exactitud_siempre_0, 1)
exactitud_m3_redondeado <- round(100 * confusion_test["Exactitud", "M3"], 1)
sensibilidad_m3_redondeado <- round(100 * confusion_test["Sensibilidad", "M3"], 1)
exactitud_siempre_0_redondeado
exactitud_m3_redondeado
sensibilidad_m3_redondeado
# La exactitud del M3 (66,3 %) le gana por poco a decir siempre 0 (64,4 %);
# lo que aporta el
# modelo es la sensibilidad (71,7 %): detecta a la mayoría de los que sí se matriculan
# en sus 3 primeras preferencias, que el "siempre 0" no detecta nunca.

# =============================================================================
# 6. INTERPRETACIÓN
# =============================================================================
# 6.1 Modelo elegido en WOE: efecto parcial promedio (EPP) entre tramos
# El beta de una X en WOE no se lee como "un punto más de PAES". Se usa el EPP
# para un cambio discreto (respuesta binaria, diap. 45): se pone a todos en un
# tramo, se deja lo demás como está y se promedia la probabilidad predicha. La
# diferencia con el primer tramo es el efecto de pasar de ese tramo a otro.
por_tramo <- data.frame()
for (v in x_m3) {
  tb <- bins_adj[[v]]
  tb <- tb[tb$bin != "missing", ]
  for (j in 1:nrow(tb)) {
    d <- train_woe
    d[[paste0(v, "_woe")]] <- tb$woe[j]
    prob_j <- mean(predict(mejor, d, type = "response"))
    por_tramo <- rbind(por_tramo,
                       data.frame(variable = v, tramo = tb$bin[j], woe = tb$woe[j],
                                  tasa_observada = tb$posprob[j], prob_media = prob_j))
  }
}
# EPP en puntos porcentuales respecto del primer tramo de cada variable
por_tramo$epp_pp <- 100 * (por_tramo$prob_media -
                             ave(por_tramo$prob_media, por_tramo$variable,
                                 FUN = function(z) z[1]))
por_tramo_redondeado <- por_tramo
por_tramo_redondeado[, c("woe", "tasa_observada", "prob_media", "epp_pp")] <-
  round(por_tramo[, c("woe", "tasa_observada", "prob_media", "epp_pp")], 3)
por_tramo_redondeado
# La tasa observada mezcla el efecto de todas las X; la probabilidad media
# deja fijo lo demás. Por eso en CLEC la probabilidad media va de 11,6 % a
# 46,7 %, un rango más corto que el de la tasa observada (3,3 % a 59,1 %).

# 5 paneles, uno por variable; el sexto queda vacío
png("salidas/prob_por_tramo_m3.png", width = 2400, height = 1500, res = 250)
par(mfrow = c(2, 3), mar = c(7, 4, 3, 1))
for (v in x_m3) {
  datos_v <- por_tramo[por_tramo$variable == v, ]
  barplot(100 * datos_v$prob_media, names.arg = datos_v$tramo, las = 2,
          cex.names = 0.7, col = "steelblue", ylim = c(0, 60),
          main = v, ylab = "Prob. media predicha (%)")
  abline(h = 100 * mean(train$y), col = "red", lty = 2)
}
dev.off()

# 6.2 Logit con las variables originales: odds ratios y efectos marginales
# Como la sección 7 del script de German Credit: sirve para interpretar en las
# unidades de cada variable. Puntajes en cientos de puntos y edad en años para
# que el odds ratio no salga pegado a 1.
train_orig <- train
train_orig$CLEC_100   <- train_orig$CLEC_REG_ACTUAL / 100
train_orig$M1_100     <- train_orig$MATE1_REG_ACTUAL / 100
train_orig$EDAD_ANIOS <- train_orig$EDAD_MESES / 12

m_orig <- glm(y ~ CLEC_100 + M1_100 + PROMEDIO_NOTAS + TP_DUMMY + EDAD_ANIOS,
              family = binomial(), data = train_orig)
summary(m_orig)
nobs(m_orig)

# Odds ratios con intervalo de confianza al 95 %
odds_ratio <- exp(coef(m_orig))
ic_or <- exp(confint.default(m_orig))

# Efecto marginal promedio con avg_slopes, como en la ayudantía 2
em <- avg_slopes(m_orig)
em
efecto_marginal <- em$estimate[match(names(coef(m_orig))[-1], em$term)]
names(efecto_marginal) <- names(coef(m_orig))[-1]

# Comprobación a mano: en el logit el efecto marginal es beta por p(1 - p);
# promediado sobre la muestra, beta por el promedio de p(1 - p).
# Da 0 en las continuas; en TP_DUMMY difiere en 0,047 pp porque avg_slopes la
# reconoce como 0/1 y calcula la diferencia "1 - 0", no la derivada
p_orig <- fitted(m_orig)
densidad_media <- mean(p_orig * (1 - p_orig))
efecto_mano <- coef(m_orig)[-1] * densidad_media
round(100 * (efecto_marginal - efecto_mano), 3)

# La diferencia "1 - 0" de TP_DUMMY a mano: probabilidad con TP = 1 y con
# TP = 0 para todos, promediada (-5,7 pp, igual que avg_slopes)
con_tp <- train_orig
con_tp$TP_DUMMY <- 1
sin_tp <- train_orig
sin_tp$TP_DUMMY <- 0
efecto_tp <- mean(predict(m_orig, con_tp, type = "response") -
                  predict(m_orig, sin_tp, type = "response"))
efecto_tp_redondeado <- round(100 * efecto_tp, 1)
efecto_tp_redondeado

tabla_orig <- data.frame(variable = names(coef(m_orig))[-1],
                         beta = coef(m_orig)[-1],
                         p_valor = coef(summary(m_orig))[-1, "Pr(>|z|)"],
                         OR = odds_ratio[-1],
                         OR_inf = ic_or[-1, 1],
                         OR_sup = ic_or[-1, 2],
                         efecto_marginal_pp = 100 * efecto_marginal,
                         row.names = NULL)
tabla_orig_redondeado <- tabla_orig
tabla_orig_redondeado[, -1] <- round(tabla_orig[, -1], 3)
tabla_orig_redondeado

or_redondeado <- round(odds_ratio[-1], 3)
em_redondeado <- round(100 * efecto_marginal, 1)
or_redondeado
em_redondeado
# Todas significativas al 0,1 %. Ceteris paribus:
#   variable          OR     efecto marginal promedio
#   +100 pts CLEC    1,452      +7,2 pp
#   +100 pts M1      1,203      +3,6 pp
#   +1 pto de notas  1,761     +10,9 pp
#   TP (sí vs no)    0,741      -5,7 pp
#   +1 año de edad   0,936      -1,3 pp
# Son asociaciones, no efectos causales: el modelo predice, no explica por qué.

# =============================================================================
# 7. TABLAS PARA EL INFORME
# =============================================================================
write_xlsx(list(coeficientes   = coef_tabla_redondeado,
                comparacion    = comp_redondeado,
                signos         = data.frame(variable = rownames(beta_controles_redondeado),
                                            beta_controles_redondeado),
                confusion_train = data.frame(indicador = rownames(confusion_train_redondeado),
                                             confusion_train_redondeado),
                confusion_test = data.frame(indicador = rownames(confusion_test_redondeado),
                                            confusion_test_redondeado),
                por_tramo      = por_tramo_redondeado,
                originales     = tabla_orig_redondeado),
           "salidas/tablas-etapa-3.xlsx")
