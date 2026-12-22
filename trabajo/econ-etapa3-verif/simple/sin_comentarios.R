a <- commandArgs(TRUE)
x <- readLines(a[1], encoding = "UTF-8", warn = FALSE)
pd <- getParseData(parse(text = x, keep.source = TRUE, encoding = "UTF-8"))
cm <- pd[pd$token == "COMMENT", ]
borrar <- c()
for (i in seq_len(nrow(cm))) {
  l <- cm$line1[i]
  stopifnot(endsWith(x[l], cm$text[i]))
  x[l] <- trimws(substr(x[l], 1, nchar(x[l]) - nchar(cm$text[i])), "right")
  if (x[l] == "") borrar <- c(borrar, l)
}
y <- if (length(borrar)) x[-borrar] else x
y <- y[!(y == "" & c(TRUE, head(y, -1) == ""))]
antes <- sapply(parse(text = readLines(a[1], encoding = "UTF-8", warn = FALSE), keep.source = FALSE), function(e) paste(deparse(e), collapse = ""))
despues <- sapply(parse(text = y, keep.source = FALSE), function(e) paste(deparse(e), collapse = ""))
stopifnot(identical(antes, despues))
writeLines(enc2utf8(y), a[2], useBytes = TRUE)
cat("comentarios:", nrow(cm), "| lineas:", length(x), "->", length(y), "| codigo identico\n")
