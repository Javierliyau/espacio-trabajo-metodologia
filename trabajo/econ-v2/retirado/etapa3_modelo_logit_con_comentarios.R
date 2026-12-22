# Econometría II - Etapa 3: modelo logit
# Se corre desde la carpeta del proyecto (econometria.Rproj), con los archivos
# del DEMRE en la carpeta datos. No necesita correr antes ningún otro script.

library(tidyverse)
library(scorecard)
library(marginaleffects)
options(scipen = 999, digits = 4)


# 1. Datos ---------------------------------------------------------------------
# La base se arma con los mismos filtros y variables de la Etapa 2
df1 <- read_csv2("datos/ArchivoB_Adm2026REG.csv")
df2 <- read_csv2("datos/ArchivoC_Adm2026REG.csv")
df4 <- read_csv2("datos/ArchivoMatr_Adm2026.csv")

# Cruce por colegio de la Etapa 2: deja las filas en el mismo orden (por RBD)
colegio <- df1 %>%
  filter(!is.na(RBD)) %>%
  group_by(RBD) %>%
  summarise(N_ALUMNOS = n())

df1 <- df1 %>%
  select(ID_aux, FECHA_NACIMIENTO, RBD, RAMA_EDUCACIONAL, GRUPO_DEPENDENCIA, BEA)

otras <- df2 %>% select(CLEC_INV_ACTUAL:MODULO_INV_ANTERIOR)
df2$SOLO_REGULAR <- apply(otras, 1, function(x) sum(!is.na(x) & x != "") == 0)

df2 <- df2 %>%
  filter(SITUACION_EGRESO == 1) %>%
  filter(SOLO_REGULAR) %>%
  filter(CLEC_REG_ACTUAL >= 100, MATE1_REG_ACTUAL >= 100) %>%
  filter(CIEN_REG_ACTUAL >= 100 | HCSOC_REG_ACTUAL >= 100) %>%
  filter(PROMEDIO_NOTAS != 0) %>%
  select(ID_aux, PROMEDIO_NOTAS, CLEC_REG_ACTUAL, MATE1_REG_ACTUAL, MATE2_REG_ACTUAL)

df4 <- df4 %>%
  filter(VIA == 1 & TIPO_MATRICULA == 1) %>%
  select(ID_aux, PREFERENCIA)

df_final <- merge(df2, df1, by = "ID_aux", all.x = TRUE)
df_final <- merge(df_final, df4, by = "ID_aux", all.x = TRUE)
df_final <- merge(df_final, colegio, by = "RBD", all.x = TRUE)

df_final <- df_final %>%
  mutate(PREF_TOP3_DUMMY = ifelse(PREFERENCIA %in% c(1, 2, 3), 1, 0),
         TP_DUMMY = ifelse(RAMA_EDUCACIONAL %in% c("T1", "T2", "T3", "T4", "T5"), 1, 0),
         BEA = ifelse(is.na(BEA) | BEA == "", 0, 1),
         RINDE_M2 = ifelse(MATE2_REG_ACTUAL >= 100, 1, 0),
         EDAD_MESES = (2025 - as.numeric(FECHA_NACIMIENTO) %% 10000) * 12 +
           (12 - as.numeric(FECHA_NACIMIENTO) %/% 10000),
         DEPENDENCIA_3 = case_when(GRUPO_DEPENDENCIA == 1 ~ "pagado",
                                   GRUPO_DEPENDENCIA == 2 ~ "subvencionado",
                                   GRUPO_DEPENDENCIA %in% c(3, 4) ~ "publico"))

stopifnot(nrow(df_final) == 168714,
          sum(df_final$PREF_TOP3_DUMMY) == 60234)

# Las 8 variables que quedaron al final de la Etapa 2 (IV y VIF)
x_finales <- c("CLEC_REG_ACTUAL", "MATE1_REG_ACTUAL", "PROMEDIO_NOTAS", "TP_DUMMY",
               "EDAD_MESES", "BEA", "RINDE_M2", "DEPENDENCIA_3")

dt_mod <- df_final %>% select(all_of(x_finales), PREF_TOP3_DUMMY)

nrow(dt_mod)
table(dt_mod$PREF_TOP3_DUMMY)
summary(dt_mod)


# 2. Train / test y WOE --------------------------------------------------------
# Primero se separa la muestra y los tramos WOE se estiman solo con train, para
# que test no participe en la transformación de las variables
muestras <- split_df(dt_mod, y = "PREF_TOP3_DUMMY", ratios = c(0.7, 0.3), seed = 2026)
train <- as.data.frame(muestras$train)
test  <- as.data.frame(muestras$test)

c(n_train = nrow(train), n_test = nrow(test))
c(tasa_train = mean(train$PREF_TOP3_DUMMY), tasa_test = mean(test$PREF_TOP3_DUMMY))

# Se mantiene el corte de edad en 228 meses decidido en la Etapa 2
bins_train <- woebin(train, y = "PREF_TOP3_DUMMY",
                     breaks_list = list(EDAD_MESES = c(228)))

bins_train %>%
  bind_rows() %>%
  select(variable, bin, count, pos, posprob, woe, total_iv)

train_woe <- as.data.frame(woebin_ply(train, bins_train))
test_woe  <- as.data.frame(woebin_ply(test,  bins_train))


# 3. Modelos -------------------------------------------------------------------
m1 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
            PROMEDIO_NOTAS_woe + TP_DUMMY_woe + DEPENDENCIA_3_woe +
            EDAD_MESES_woe + BEA_woe + RINDE_M2_woe,
          family = binomial(), data = train_woe)

m2 <- step(m1, direction = "both", trace = 0)

m_top6 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
                PROMEDIO_NOTAS_woe + TP_DUMMY_woe + DEPENDENCIA_3_woe +
                EDAD_MESES_woe,
              family = binomial(), data = train_woe)

# M3 deja fuera DEPENDENCIA_3, BEA y RINDE_M2 (ver el control de signos).
# DEPENDENCIA_3 se quedó en la Etapa 2 por juicio experto; aquí, con los puntajes
# en el modelo, queda con signo contrario y no significativa
m3 <- glm(PREF_TOP3_DUMMY ~ CLEC_REG_ACTUAL_woe + MATE1_REG_ACTUAL_woe +
            PROMEDIO_NOTAS_woe + TP_DUMMY_woe + EDAD_MESES_woe,
          family = binomial(), data = train_woe)

summary(m1)
summary(m2)
summary(m_top6)
summary(m3)

vif(m1, merge_coef = TRUE)

# Control de signos: coeficiente de cada X dudosa al ir agregando controles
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


# 4. Comparación ---------------------------------------------------------------
modelos <- list(M1 = m1, M2 = m2, Top6 = m_top6, M3 = m3)

p_train <- modelos %>% map(predict, newdata = train_woe, type = "response")
p_test  <- modelos %>% map(predict, newdata = test_woe,  type = "response")

eva_train <- perf_eva(pred = p_train,
                      label = modelos %>% map(~ train_woe$PREF_TOP3_DUMMY),
                      binomial_metric = c("ks", "auc", "gini"),
                      show_plot = c("ks", "roc"), title = "Entrenamiento")
eva_test <- perf_eva(pred = p_test,
                     label = modelos %>% map(~ test_woe$PREF_TOP3_DUMMY),
                     binomial_metric = c("ks", "auc", "gini"),
                     show_plot = c("ks", "roc"), title = "Test")

met_train <- eva_train$binomial_metric %>% bind_rows(.id = "modelo")
met_test  <- eva_test$binomial_metric %>% bind_rows(.id = "modelo")

# Pseudo R2 de McFadden: 1 - logL del modelo / logL sin variables
m0 <- glm(PREF_TOP3_DUMMY ~ 1, family = binomial(), data = train_woe)

comp <- data.frame(modelo   = names(modelos),
                   n_var    = map_dbl(modelos, ~ length(coef(.x)) - 1),
                   AIC      = map_dbl(modelos, AIC),
                   BIC      = map_dbl(modelos, BIC),
                   McFadden = map_dbl(modelos, ~ 1 - as.numeric(logLik(.x)) / as.numeric(logLik(m0))))
comp

comp_val <- met_train %>%
  inner_join(met_test, by = "modelo", suffix = c("_train", "_test")) %>%
  mutate(caida_gini = Gini_train - Gini_test)
comp_val


# 5. Matriz de confusión -------------------------------------------------------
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

# Corte = tasa de Y = 1 en train (criterio visto en clase)
corte <- mean(train$PREF_TOP3_DUMMY)
corte

res_train <- map(p_train, indicadores, real = train_woe$PREF_TOP3_DUMMY, corte = corte)
res_test  <- map(p_test,  indicadores, real = test_woe$PREF_TOP3_DUMMY,  corte = corte)

res_train$M3$matriz
res_test$M3$matriz
res_train %>% map("metricas") %>% bind_rows(.id = "modelo")
res_test  %>% map("metricas") %>% bind_rows(.id = "modelo")

# Sensibilidad del corte: cerca del óptimo de la curva KS
c("corte_tasa" = corte, "corte_032" = 0.32)
rbind(indicadores(p_test$M3, test_woe$PREF_TOP3_DUMMY, corte)$metricas,
      indicadores(p_test$M3, test_woe$PREF_TOP3_DUMMY, 0.32)$metricas)

# Exactitud de predecir siempre 0
1 - mean(test$PREF_TOP3_DUMMY)

# Calibración en test: probabilidad predicha y tasa observada por quintil
data.frame(prob = p_test$M3, y = test_woe$PREF_TOP3_DUMMY) %>%
  mutate(quintil = ntile(prob, 5)) %>%
  group_by(quintil) %>%
  summarise(n = n(), prob_media = mean(prob), tasa_observada = mean(y))


# 6. Interpretación ------------------------------------------------------------
# 6.1 Probabilidad media por tramo (EPP): se pone a todos en el mismo tramo, el
# resto queda como está y se promedian las probabilidades
epp <- data.frame()

for (v in c("CLEC_REG_ACTUAL", "MATE1_REG_ACTUAL", "PROMEDIO_NOTAS", "TP_DUMMY", "EDAD_MESES")) {
  tramos <- bins_train[[v]] %>% filter(bin != "missing")
  prob <- c()
  for (j in 1:nrow(tramos)) {
    d <- train_woe
    d[[paste0(v, "_woe")]] <- tramos$woe[j]
    prob[j] <- mean(predict(m3, d, type = "response"))
  }
  epp <- bind_rows(epp, data.frame(variable   = v,
                                   tramo      = tramos$bin,
                                   prob_media = 100 * prob,
                                   epp_pp     = 100 * (prob - prob[1])))
}

epp %>% mutate(across(where(is.numeric), ~ round(.x, 1)))

grafico_epp <- epp %>%
  mutate(variable = fct_inorder(variable),
         barra = fct_inorder(paste(variable, tramo, sep = "|"))) %>%
  ggplot(aes(x = barra, y = prob_media)) +
  geom_col(fill = "steelblue") +
  geom_text(aes(label = round(prob_media)), vjust = -0.3, size = 3) +
  geom_hline(yintercept = 100 * mean(train$PREF_TOP3_DUMMY),
             color = "red", linetype = "dashed") +
  facet_wrap(~ variable, scales = "free_x") +
  scale_x_discrete(labels = function(x) sub(".*\\|", "", x)) +
  ylim(0, 60) +
  labs(x = "Tramo", y = "Prob. media predicha (%)") +
  theme_bw() +
  theme(axis.text.x = element_text(angle = 45, hjust = 1))

grafico_epp
ggsave("prob_por_tramo_m3.png", grafico_epp, width = 10, height = 6, dpi = 250)

# 6.2 Modelo auxiliar en unidades originales, solo para leer OR y efectos
train <- train %>%
  mutate(CLEC_100 = CLEC_REG_ACTUAL / 100,
         M1_100 = MATE1_REG_ACTUAL / 100,
         EDAD_ANIOS = EDAD_MESES / 12)
test <- test %>%
  mutate(CLEC_100 = CLEC_REG_ACTUAL / 100,
         M1_100 = MATE1_REG_ACTUAL / 100,
         EDAD_ANIOS = EDAD_MESES / 12)

m_orig <- glm(PREF_TOP3_DUMMY ~ CLEC_100 + M1_100 + PROMEDIO_NOTAS + TP_DUMMY + EDAD_ANIOS,
              family = binomial(), data = train)
summary(m_orig)

round(cbind(OR = exp(coef(m_orig)), exp(confint.default(m_orig))), 3)

avg_slopes(m_orig)

# Discriminación del modelo auxiliar frente a M3, en test
eva_orig <- perf_eva(pred = list(M3 = p_test$M3,
                                 Original = predict(m_orig, test, type = "response")),
                     label = list(M3 = test$PREF_TOP3_DUMMY, Original = test$PREF_TOP3_DUMMY),
                     binomial_metric = c("ks", "auc", "gini"),
                     show_plot = FALSE)
eva_orig$binomial_metric %>% bind_rows(.id = "modelo")
