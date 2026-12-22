# Optional aggregate expression only. No wiring or synapse data are read.
args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 2)
x <- readRDS(args[[1]])
stopifnot(is.data.frame(x), all(c("gene","cell_type","avg_expr") %in% names(x)))
x <- as.data.frame(x)
genes <- c("syg-1","syg-2","nrx-1","nlg-1")
stopifnot(length(unique(x$cell_type)) == 180, length(unique(x$gene)) == 18570)
types <- sort(unique(as.character(x$cell_type)), method="radix")
y <- data.frame(cell_type=types, stringsAsFactors=FALSE)
for (g in genes) {
    a <- x[which(x$gene == g), c("cell_type","avg_expr")]
    stopifnot(nrow(a) == length(types), !anyDuplicated(a$cell_type), setequal(a$cell_type, types))
    v <- a$avg_expr[match(types,a$cell_type)]
    stopifnot(is.numeric(v), all(is.finite(v)), all(v >= 0), any(v > 0))
    y[[g]] <- v
}
options(digits=17)
write.csv(y,args[[2]],row.names=FALSE,fileEncoding="UTF-8")
