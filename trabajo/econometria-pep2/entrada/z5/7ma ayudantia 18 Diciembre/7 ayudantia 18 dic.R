# ===== Guía a mano: serie de 8 meses (calculadora y gráficos) =====
graphics.off()          # limpia gráficos viejos
options(digits = 4)

y <- c(8.0, 8.4, 8.2, 8.9, 9.1, 8.8, 9.3, 9.6)
t <- 1:8

# ---------- PASO 1: ¿se comporta igual en todo el tiempo? ----------
mean(y[1:4])    # 8.375
mean(y[5:8])    # 9.2
plot(t, y, type = "b", pch = 19, lwd = 2, col = "steelblue",
     xlab = "Mes", ylab = "Desempleo (%)", main = "Paso 1: la serie")
segments(1, mean(y[1:4]), 4, mean(y[1:4]), col = "gray40", lty = 2, lwd = 2)
segments(5, mean(y[5:8]), 8, mean(y[5:8]), col = "tomato", lty = 2, lwd = 2)
legend("topleft", legend = c("Media meses 1-4", "Media meses 5-8"),
       col = c("gray40", "tomato"), lty = 2, lwd = 2, bty = "n")

# ---------- PASO 2: diferenciar ----------
d <- diff(y)               # 0.4 -0.2 0.7 0.2 -0.3 0.5 0.3
length(d)                  # 7 datos
plot(2:8, d, type = "b", pch = 19, lwd = 2, col = "darkgreen",
     xlab = "Mes", ylab = "Cambio (puntos)", main = "Paso 2: los cambios")
abline(h = mean(d), lty = 2, col = "tomato")

# ---------- PASO 3: centro y dispersión ----------
mu  <- mean(d)             # 0.2286
dev <- d - mu              # desviaciones
sum(d)                     # 1.6  (control: debe ser y[8] - y[1])
y[8] - y[1]
sc  <- sum(dev^2)          # 0.7943

# ---------- PASO 4: ACF en el rezago 1 ----------
prod1 <- dev[-1] * dev[-length(dev)]   # productos consecutivos
sum(prod1)                 # -0.398
r1 <- sum(prod1) / sc      # -0.501
r1
banda <- 1.96 / sqrt(length(d))        # 0.7408
banda
abs(r1) < banda            # TRUE: dentro de la banda
acf(d, plot = FALSE)$acf[2]            # confirma r1
acf(d, lag.max = 4, main = "Paso 4: ACF de los cambios")

# Tabla de trabajo (para verificar la fila 6)
tabla <- data.frame(
  t       = 2:8,
  Yt      = y[2:8],
  dY      = d,
  dev     = round(dev, 3),
  dev2    = round(dev^2, 3),
  producto = c(NA, round(prod1, 3))
)
tabla

# ---------- PASO 5: ajustar el AR(1) ----------
phi <- r1                  # en un AR(1), rho1 = phi
z   <- 1 / phi             # raíz del polinomio 1 - phi*z = 0
abs(z)                     # 2 > 1, estacionario

# ---------- PASO 6: predecir ----------
d9  <- mu + phi * (d[7] - mu)      # 0.19
y9  <- y[8] + d9                   # 9.79
d10 <- mu + phi * (d9 - mu)        # 0.25
y10 <- y9 + d10                    # 10.04
c(d9 = d9, y9 = y9, d10 = d10, y10 = y10)

# ---------- PASO 7: ¿predijo bien? ----------
real <- c(9.9, 10.1)
pred <- c(y9, y10)
err  <- real - pred
MAE  <- mean(abs(err))     # 0.084
MSE  <- mean(err^2)        # 0.0076
c(MAE = MAE, MSE = MSE)

ingenuo <- rep(y[8], 2)    # "el próximo mes es igual al último"
mean(abs(real - ingenuo))  # 0.40

plot(1:10, c(y, real), type = "b", pch = 19, lwd = 2, col = "steelblue",
     xlab = "Mes", ylab = "Desempleo (%)",
     main = "Paso 7: predicción AR(1) vs dato real")
lines(c(8, 9, 10), c(y[8], pred), type = "b", pch = 17, lwd = 2, col = "tomato")
lines(c(8, 9, 10), c(y[8], ingenuo), type = "b", pch = 4, lwd = 2, col = "gray40", lty = 2)
legend("topleft", legend = c("Real", "AR(1)", "Ingenuo"),
       col = c("steelblue", "tomato", "gray40"), pch = c(19, 17, 4),
       lty = c(1, 1, 2), bty = "n")

