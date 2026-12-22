P <- "C:/Proyecto Metodologia de estudio/datos"
llamadas <- function(f) {
  d <- getParseData(parse(f, keep.source = TRUE, encoding = "UTF-8"))
  d[d$token == "SYMBOL_FUNCTION_CALL", c("text", "line1")]
}
mat <- list.files(file.path(P, "material/econometria-ii"), "\\.R$", full.names = TRUE, ignore.case = TRUE)
clase <- list()
for (f in mat) clase[[basename(f)]] <- tryCatch(llamadas(f), error = function(e) { cat("NO PARSEA:", basename(f), "\n"); NULL })
s <- llamadas(file.path(P, "trabajos/econometria-ii/etapa-3/entrega/econometria_etapa3_codigo.R"))
for (fn in sort(unique(s$text))) {
  hit <- character(0)
  for (k in names(clase)) { l <- clase[[k]]$line1[clase[[k]]$text == fn]; if (length(l)) hit <- c(hit, paste0(sub("^2026-", "", sub("\\.R$", "", k)), ":", l[1])) }
  cat(sprintf("%-16s %s\n", fn, if (length(hit)) paste(head(hit, 2), collapse = " | ") else "*** NO APARECE ***"))
}
