import io
p = r'C:/Proyecto Metodologia de estudio/datos/trabajos/econometria-ii/etapa-3/entrega-v2-jorge/econometria_etapa3_codigo.R'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace('\r\n', '\n')
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep('calib$quintil <- sort(rep(1:5, length.out = nrow(calib)))', 'calib$quintil <- cut(1:nrow(calib), breaks = 5, labels = FALSE)')
rep('for (v in vars_epp) {  tramos', 'for (v in vars_epp) {\n  tramos')
i = s.index('  epp <- rbind(epp, data.frame('); j = s.index('\n}\n', i)
s = s[:i] + '''  epp <- rbind(epp, data.frame(variable   = v,
                               tramo      = tramos$bin,
                               prob_media = 100 * prob,
                               epp_pp     = 100 * (prob - prob[1])))''' + s[j:]
i = s.index('par(mfrow = c(2, 3)'); j = s.index('par(mfrow = c(1, 1))', i)
s = s[:i] + '''par(mfrow = c(2, 3))
for (v in vars_epp) {
  d <- epp %>% filter(variable == v)
  plot(d$prob_media, type = "b", main = v, ylim = c(0, 60),
       xlab = "Tramo", ylab = "Prob. media (%)")
  abline(h = 100 * mean(train$PREF_TOP3_DUMMY), col = "red", lty = 2)
}
''' + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
