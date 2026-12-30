# Práctica para el taller del 31-12 (Econometría II, Pfeng): elegir un ARIMA o SARIMA.
# Sigue los pasos del cuaderno y del video del profesor (IMACEC), pero en R.
# Es para practicar ANTES del taller. En el taller, preguntar primero si se puede llevar código propio.
# Para otra serie: cambie solo el bloque 0.
library(forecast); library(tseries); library(urca); library(lmtest)

# 0. Datos -------------------------------------------------------------------
serie <- "imacec"                       # "imacec" (resuelto en el video) o "jj" (práctica)
if (serie == "imacec") {
  d <- read.csv("2026-12-17-imacec.csv")          # abrir la sesión de R en esta carpeta
  y <- ts(d[[2]], start = c(1996, 1), frequency = 12)
  y <- window(y, end = c(2019, 9))                 # el profesor corta antes del estallido
} else y <- JohnsonJohnson                         # ganancia por acción, trimestral, 1960-1980
s <- frequency(y)                                  # 12 mensual, 4 trimestral
h <- s                                             # se guarda un año para probar

# 1. Mirar -------------------------------------------------------------------
plot(y)                                            # ¿tendencia?, ¿picos cada año?, ¿crecen con el nivel?
plot(decompose(y, type = "multiplicative"))
ly <- log(y)                                       # solo si las oscilaciones crecen con el nivel
n <- length(y)
tr <- head(ly, n - h); te <- tail(y, h)            # entrenamiento y prueba, en orden de tiempo
Acf(tr, 3 * s); Pacf(tr, 3 * s)

# 2. ¿Es estacionaria? -------------------------------------------------------
adf.test(tr)                                       # H0: raíz unitaria. p > 0,05: no se rechaza
kpss.test(tr, null = "Trend")                      # H0: estacionaria (al revés). p < 0,05: se rechaza
summary(ur.df(tr, type = "trend", lags = 2 * s, selectlags = "AIC"))  # estadístico y valores críticos
# Ojo: con 1 solo rezago (lo que trae por defecto) el IMACEC da -8,28 y «rechaza» por error,
# porque la estacionalidad queda en el residuo. Use al menos s rezagos.

# 3. Diferenciar -------------------------------------------------------------
d1 <- diff(tr)                                     # d = 1
adf.test(d1); kpss.test(d1)
Acf(d1, 3 * s)                                     # ¿picos en s, 2s, 3s? falta la parte estacional
d1s <- diff(d1, lag = s)                           # d = 1 y D = 1
adf.test(d1s); kpss.test(d1s)
Acf(d1s, 3 * s); Pacf(d1s, 3 * s)                  # de aquí salen p, q, P y Q

# 4. Candidatos --------------------------------------------------------------
# El modelo recibe la serie SIN diferenciar: el orden ya incluye d y D.
probar <- function(p, q, P, Q, d = 1, D = 1) {
  m <- tryCatch(Arima(tr, order = c(p, d, q), seasonal = list(order = c(P, D, Q), period = s)),
                error = function(e) NULL)
  if (is.null(m)) return(NULL)
  k <- p + q + P + Q
  f <- exp(forecast(m, h = h)$mean)                # se deshace el logaritmo
  z <- if (k > 0) max(coeftest(m)[, 4]) else NA
  data.frame(modelo = sprintf("(%d,%d,%d)(%d,%d,%d)%d", p, d, q, P, D, Q, s),
             AIC = AIC(m), BIC = BIC(m),
             LB = Box.test(residuals(m), 2 * s, "Ljung-Box", fitdf = k)$p.value,
             p_max = z,                            # mayor valor p de los coeficientes
             RMSE = sqrt(mean((te - f)^2)), MAPE = 100 * mean(abs((te - f) / te)))
}
g1 <- expand.grid(p = 0:2, q = 0:2)
arima_simple <- do.call(rbind, Map(function(p, q) probar(p, q, 0, 0, D = 0), g1$p, g1$q))
g2 <- expand.grid(p = 0:2, q = 0:2, P = 0:1, Q = 0:1)
sarima <- do.call(rbind, Map(probar, g2$p, g2$q, g2$P, g2$Q))
print(arima_simple[order(arima_simple$AIC), ], digits = 4, row.names = FALSE)
print(head(sarima[order(sarima$AIC), ], 10), digits = 4, row.names = FALSE)
# El AIC solo se compara dentro de cada tabla: entre tablas cambia la diferenciación.

# 5. Elegido y diagnóstico ---------------------------------------------------
ord <- if (serie == "imacec") c(2, 1, 0) else c(0, 1, 1)   # cambie según su tabla
est <- if (serie == "imacec") c(0, 1, 1) else c(1, 1, 0)
m <- Arima(tr, order = ord, seasonal = list(order = est, period = s))
print(coeftest(m))
checkresiduals(m)                                  # residuos sin barras fuera y Ljung-Box con p > 0,05
pr <- forecast(m, h = h)
plot(exp(pr$mean), ylim = range(te, exp(pr$lower), exp(pr$upper)), col = "blue", ylab = "prueba")
lines(te); lines(exp(pr$lower[, 2]), lty = 2); lines(exp(pr$upper[, 2]), lty = 2)

# 6. Pronóstico final: se reestima con TODA la serie --------------------------
mf <- Arima(ly, order = ord, seasonal = list(order = est, period = s))
fin <- forecast(mf, h = h)
print(round(cbind(pronostico = exp(fin$mean), bajo95 = exp(fin$lower[, 2]), alto95 = exp(fin$upper[, 2])), 1))
