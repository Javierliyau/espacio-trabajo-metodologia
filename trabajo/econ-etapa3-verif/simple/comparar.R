aux <- new.env(); aux$cap <- list()
aux$print <- function(x, ...) { if (is.data.frame(x) && "epp_pp" %in% names(x)) cap[[length(cap) + 1]] <<- x; base::print(x, ...) }
environment(aux$print) <- aux
attach(aux, name = "aux")
setwd("corrida")
source("econometria_etapa3_codigo.R", echo = TRUE, max.deparse.length = Inf, encoding = "UTF-8")
dev.off()
ref <- Sys.getenv("REF"); cap <- get("cap", "aux"); detach("aux")
hoja <- function(s) as.data.frame(readxl::read_excel(ref, sheet = s))
dif <- function(nom, a, b) cat(sprintf("%-18s dif max = %g  (n=%d/%d)\n", nom, max(abs(a - b), na.rm = TRUE), length(a), length(b)))
cat("\n======== COMPARACION CON LA VERSION ANTERIOR ========\n")
co <- hoja("coeficientes"); mods <- list(M1 = m1, M2 = m2, M3_top6 = m_top6, M3 = m3)
for (k in names(mods)) {
  s <- coef(summary(mods[[k]])); i <- match(co$variable, rownames(s))
  stopifnot(identical(is.na(i), is.na(co[[paste0("beta_", k)]])), nrow(s) == sum(!is.na(i)))
  dif(paste("beta", k), round(s[i, 1], 4), co[[paste0("beta_", k)]]); dif(paste("p", k), round(s[i, 4], 4), co[[paste0("p_", k)]])
}
cp <- hoja("comparacion")
dif("AIC", round(c(AIC(m1), AIC(m2), AIC(m_top6), AIC(m3)), 4), cp$AIC)
dif("BIC", round(c(BIC(m1), BIC(m2), BIC(m_top6), BIC(m3)), 4), cp$BIC)
for (v in c("KS_train","KS_test","AUC_train","AUC_test","Gini_train","Gini_test","caida_gini")) dif(v, round(comp[[v]], 4), cp[[v]])
sg <- hoja("signos")
ctl <- sapply(controles, function(k) sapply(sg$variable, function(v) round(coef(glm(as.formula(paste("PREF_TOP3_DUMMY ~", paste0(v, "_woe"), k)), family = binomial(), data = train_woe))[paste0(v, "_woe")], 3)))
dif("signos", as.vector(ctl), as.vector(as.matrix(sg[, -1])))
for (m in c("train", "test")) { r <- hoja(paste0("confusion_", m)); a <- round(sapply(get(paste0("res_", m)), function(z) z$metricas), 3); dif(paste("confusion", m), as.vector(a), as.vector(as.matrix(r[, -1]))) }
pt <- hoja("por_tramo"); q <- do.call(rbind, cap)
stopifnot(nrow(q) == nrow(pt), identical(as.character(q$tramo), pt$tramo))
dif("prob por tramo", q$prob_media, round(100 * pt$prob_media, 1)); dif("EPP", q$epp_pp, round(pt$epp_pp, 1))
og <- hoja("originales"); s <- coef(summary(m_orig))[-1, ]
dif("beta orig", round(unname(s[, 1]), 3), og$beta); dif("OR", round(unname(exp(coef(m_orig))[-1]), 3), og$OR)
ic <- exp(confint.default(m_orig))[-1, ]; dif("IC", round(as.vector(ic), 3), c(og$OR_inf, og$OR_sup))
em <- avg_slopes(m_orig); dif("efecto marginal", round(100 * em$estimate[match(rownames(s), em$term)], 3), og$efecto_marginal_pp)
save.image("estado.RData"); cat("FIN OK\n")
