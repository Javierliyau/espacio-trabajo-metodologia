import io, re
src = r"C:/Users/javie/Downloads/FINAL DEFINITIVO econometria_etapa2_codigo_final_final.R"
s = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep("library(writexl)\n", "")
s, k = re.subn(r'"/Users/david/Desktop/[^"]*/(Archivo[^"/]*\.csv)"', r'"datos/\1"', s)
assert k == 4, k
s, k = re.subn(r'\nwrite_xlsx\(df_final, "[^"]*"\)\n', "\n", s)
assert k == 1
rep("# Análisis univariado y bivariado (IV, WOE, monotonía, retramificación, VIF)\n",
    "# Análisis univariado y bivariado (IV, WOE, monotonía, retramificación, VIF)\n"
    "# Los 4 archivos del DEMRE van en la carpeta datos/ del proyecto (rutas relativas).\n"
    "# Al final guarda datos/etapa2.RData, que carga el script de la Etapa 3.\n")
rep("# la tasa sube y baja -> un solo corte en 228 meses (19 años)\n",
    "# Con los tramos automáticos la tasa sube y baja (35,5 %, 38,1 % y 20,6 %).\n"
    "# Un solo corte en 228 meses (19 años) deja dos tramos monótonos y el IV casi\n"
    "# no cambia (0,051 a 0,049).\n")
rep('x_finales <- c(setdiff(vars_sel, "INGRESO_COLEGIO"), "DEPENDENCIA_3")\n',
    "# Excepción a la regla en el paso 3: dependencia e ingreso del colegio quedan\n"
    "# casi empatados (VIF 2,38 y 2,33; IV 0,104 y 0,106) y basta una. La regla\n"
    "# saca DEPENDENCIA_3, pero se mantiene porque es un dato observado del colegio\n"
    "# (el ingreso es un promedio de respuestas con muchos faltantes).\n"
    'x_finales <- c(setdiff(vars_sel, "INGRESO_COLEGIO"), "DEPENDENCIA_3")\n')
s = s.rstrip() + "\n\n\n# Se guarda lo que usa la Etapa 3\nsave(dt, x_finales, bins_adj, file = \"datos/etapa2.RData\")\n"
io.open("etapa2_analisis.R", "w", encoding="utf-8", newline="\n").write(s)
