import io
p = r'C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/entrega-v2-jorge/econometria_etapa3_codigo.R'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace('\r\n', '\n')

def tramo(ini, fin, nuevo):
    global s
    assert s.count(ini) == 1, ini
    i = s.index(ini)
    j = s.index(fin, i) + len(fin)
    s = s[:i] + nuevo.strip('\n') + s[j:]

tramo('bins_train %>%\n  bind_rows()', 'woe, total_iv)', '''
do.call(rbind, bins_train) %>%
  select(variable, bin, count, pos, posprob, woe, total_iv)
''')

tramo('p_train <- modelos %>%', 'type = "response")\n\neva_train', '''
p_train <- lapply(modelos, predict, newdata = train_woe, type = "response")
p_test  <- lapply(modelos, predict, newdata = test_woe,  type = "response")

lab_train <- list(M1 = train_woe$PREF_TOP3_DUMMY, M2 = train_woe$PREF_TOP3_DUMMY,
                  Top6 = train_woe$PREF_TOP3_DUMMY, M3 = train_woe$PREF_TOP3_DUMMY)
lab_test <- list(M1 = test_woe$PREF_TOP3_DUMMY, M2 = test_woe$PREF_TOP3_DUMMY,
                 Top6 = test_woe$PREF_TOP3_DUMMY, M3 = test_woe$PREF_TOP3_DUMMY)

eva_train
''')

tramo('                      label = modelos %>%', 'PREF_TOP3_DUMMY),',
      '                      label = lab_train,')
tramo('                     label = modelos %>%', 'PREF_TOP3_DUMMY),',
      '                     label = lab_test,')

tramo('met_train <- eva_train', 'bind_rows(.id = "modelo")\nmet_test  <- eva_test$binomial_metric %>% bind_rows(.id = "modelo")', '''
met_train <- do.call(rbind, eva_train$binomial_metric)
met_test  <- do.call(rbind, eva_test$binomial_metric)
''')

tramo('comp <- data.frame(modelo   =', 'comp_val\n', '''
comp <- data.frame(modelo   = names(modelos),
                   n_var    = sapply(modelos, function(x) length(coef(x)) - 1),
                   AIC      = sapply(modelos, AIC),
                   BIC      = sapply(modelos, BIC),
                   McFadden = sapply(modelos, function(x) 1 - as.numeric(logLik(x)) / as.numeric(logLik(m0))))
comp

comp_val <- data.frame(modelo     = names(modelos),
                       KS_train   = met_train$KS,   KS_test   = met_test$KS,
                       AUC_train  = met_train$AUC,  AUC_test  = met_test$AUC,
                       Gini_train = met_train$Gini, Gini_test = met_test$Gini)
comp_val$caida_gini <- comp_val$Gini_train - comp_val$Gini_test
comp_val
''' + '\n')

tramo('res_train <- map(', 'corte = corte)\nres_test  <- map(p_test,  indicadores, real = test_woe$PREF_TOP3_DUMMY,  corte = corte)', '''
res_train <- lapply(p_train, indicadores, real = train_woe$PREF_TOP3_DUMMY, corte = corte)
res_test  <- lapply(p_test,  indicadores, real = test_woe$PREF_TOP3_DUMMY,  corte = corte)
''')

tramo('res_train %>% map("metricas")', 'res_test  %>% map("metricas") %>% bind_rows(.id = "modelo")', '''
round(sapply(res_train, function(r) r$metricas), 4)
round(sapply(res_test,  function(r) r$metricas), 4)
''')

tramo('data.frame(prob = p_test$M3', 'tasa_observada = mean(y))', '''
calib <- data.frame(prob = p_test$M3, y = test_woe$PREF_TOP3_DUMMY) %>%
  arrange(prob)
calib$quintil <- sort(rep(1:5, length.out = nrow(calib)))

calib %>%
  group_by(quintil) %>%
  summarise(n = n(), prob_media = mean(prob), tasa_observada = mean(y))
''')

tramo('epp <- data.frame()\n\nfor (v in c(', ')) {\n', '''
vars_epp <- c("CLEC_REG_ACTUAL", "MATE1_REG_ACTUAL", "PROMEDIO_NOTAS", "TP_DUMMY", "EDAD_MESES")
epp <- data.frame()

for (v in vars_epp) {
''' + '\n')

tramo('epp <- bind_rows(epp,', 'epp', 'epp <- rbind(epp')  if False else None
s = s.replace('  epp <- bind_rows(epp, data.frame(', '  epp <- rbind(epp, data.frame(')

tramo('epp %>% mutate(across(', 'width = 10, height = 6, dpi = 250)', '''
epp %>% mutate(prob_media = round(prob_media, 1), epp_pp = round(epp_pp, 1))

par(mfrow = c(2, 3), mar = c(8, 4, 3, 1))
for (v in vars_epp) {
  d <- epp %>% filter(variable == v)
  barplot(d$prob_media, names.arg = d$tramo, main = v, las = 2,
          ylim = c(0, 60), col = "steelblue", ylab = "Prob. media (%)")
  abline(h = 100 * mean(train$PREF_TOP3_DUMMY), col = "red", lty = 2)
}
par(mfrow = c(1, 1))
''')

tramo('eva_orig$binomial_metric %>%', 'bind_rows(.id = "modelo")', 'do.call(rbind, eva_orig$binomial_metric)')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
