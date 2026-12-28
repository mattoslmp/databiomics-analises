#!/usr/bin/env Rscript
# Autoridade Ep. 4 — Analise REAL do GSE19804 (GEO)
# Lu et al., PLoS ONE 2011;6(9):e24829 (DOI 10.1371/journal.pone.0024829)
# Serie depositada com Lu et al., Cancer Epidemiol Biomarkers Prev 2010;19(10):2590-2597
# GPL570 (Affymetrix HG-U133 Plus 2.0): 54.675 conjuntos de sondas x 120 amostras
# 60 tumores x 60 normais adjacentes PAREADOS (mulheres taiwanesas nao fumantes, NSCLC)
# Pipeline: GEOquery -> PCA -> heatmap -> limma PAREADO (tumor - normal da mesma paciente)
# Corte declarado: FDR (BH) < 0,05 E |logFC| >= 1
suppressMessages({
  library(GEOquery); library(limma); library(ggplot2); library(pheatmap)
})
set.seed(42)
OUT <- path.expand("~/workspace/goals/100-seguidores-qualificados-por-dia-no-instagram/hidden_files/autoridade-gse19804")
dir.create(OUT, showWarnings = FALSE, recursive = TRUE)
sink(file.path(OUT, "analise-log.txt"), split = TRUE)

cat("== Download GSE19804 via GEOquery ==\n")
gse <- getGEO("GSE19804", GSEMatrix = TRUE, getGPL = TRUE)
eset <- gse[[1]]
cat("Plataforma:", annotation(eset), "\n")
expr <- exprs(eset)
cat("Dimensoes da matriz:", nrow(expr), "conjuntos de sondas x", ncol(expr), "amostras\n")

pd <- pData(eset)
# tipo de amostra: campos de caracteristicas / titulo
tit <- tolower(as.character(pd$title))
tipo <- ifelse(grepl("tumor|tumour|cancer", tit), "Tumor",
        ifelse(grepl("normal|non-tumor|nontumor|adjacent", tit), "Normal", NA))
if (any(is.na(tipo))) {
  ch <- apply(pd, 2, function(col) any(grepl("tumor|normal", tolower(as.character(col)), fixed = FALSE)))
  print(table(tipo, useNA = "ifany")); print(head(tit, 10))
}
cat("Amostras por tipo:\n"); print(table(tipo))
stopifnot(sum(tipo == "Tumor") == 60, sum(tipo == "Normal") == 60)

# pareamento: extrai o id da paciente do titulo (padrao GSE19804: "..., case N, tumor/normal tissue")
extrai_id <- function(x) {
  m <- regmatches(x, regexpr("case [0-9]+", x))
  if (length(m) == 0 || m == "") m <- regmatches(x, regexpr("[0-9]+", x))
  m
}
pid <- sapply(as.character(pd$title), extrai_id)
cat("IDs de paciente unicos:", length(unique(pid)), "\n")
print(head(data.frame(amostra = colnames(expr), titulo = pd$title, tipo = tipo, paciente = pid), 8))
# cada paciente deve ter exatamente 1 tumor + 1 normal
tab <- table(pid, tipo)
stopifnot(all(tab[, "Tumor"] == 1), all(tab[, "Normal"] == 1))
paciente <- factor(pid)

# ---- PCA ----
pca <- prcomp(t(expr), scale. = FALSE)
var_exp <- round(100 * pca$sdev^2 / sum(pca$sdev^2), 1)
dfp <- data.frame(PC1 = pca$x[, 1], PC2 = pca$x[, 2], Tipo = tipo)
p_pca <- ggplot(dfp, aes(PC1, PC2, color = Tipo)) +
  geom_point(size = 3, alpha = 0.85) +
  scale_color_manual(values = c(Normal = "#2c7fb8", Tumor = "#d7301f")) +
  labs(title = "GSE19804 — PCA (54.675 conjuntos de sondas, 120 amostras)",
       subtitle = "60 tumores x 60 normais pareados — mulheres taiwanesas nao fumantes",
       x = paste0("PC1 (", var_exp[1], "%)"), y = paste0("PC2 (", var_exp[2], "%)")) +
  theme_bw(base_size = 14)
ggsave(file.path(OUT, "plot-pca.png"), p_pca, width = 10, height = 7.5, dpi = 150)
cat("PCA variancia PC1/PC2:", var_exp[1], "/", var_exp[2], "%\n")

# ---- limma PAREADO ----
tipo_f <- factor(tipo, levels = c("Normal", "Tumor"))
design <- model.matrix(~ paciente + tipo_f)  # bloqueia pela paciente; coef. tipo = tumor - normal
fit <- lmFit(expr, design)
fit <- eBayes(fit)
coef_name <- grep("tipo", colnames(design), value = TRUE)
tt <- topTable(fit, coef = coef_name, number = Inf, sort.by = "P")
FDR_CUT <- 0.05; LFC_CUT <- 1
de <- tt$adj.P.Val < FDR_CUT & abs(tt$logFC) >= LFC_CUT
n_de <- sum(de); n_up <- sum(de & tt$logFC > 0); n_down <- sum(de & tt$logFC < 0)
cat(sprintf("CORTE: FDR < %.2f e |logFC| >= %g\n", FDR_CUT, LFC_CUT))
cat(sprintf("DIFERENCIALMENTE EXPRESSOS: %d conjuntos de sondas (up: %d, down: %d) de %d\n",
            n_de, n_up, n_down, nrow(tt)))
write.csv(tt, file.path(OUT, "toptable-limma-pareado.csv"))

# ---- EGFR no volcano ----
# sondas EGFR na GPL570 (anotacao da plataforma)
fdat <- fData(eset)
sym_col <- grep("Gene Symbol", colnames(fdat), value = TRUE)[1]
egfr_rows <- which(grepl("(^|///\\s*)EGFR(\\s*///|\\s*$)", as.character(fdat[[sym_col]])))
cat("Conjuntos de sondas anotados como EGFR:", length(egfr_rows), "\n")
egfr_ids <- rownames(expr)[egfr_rows]
egfr_tt <- tt[rownames(tt) %in% egfr_ids, , drop = FALSE]
print(egfr_tt[, c("logFC", "P.Value", "adj.P.Val")])
egfr_pass <- any(rownames(egfr_tt) %in% rownames(tt)[de])
egfr_best <- egfr_tt[which.min(egfr_tt$adj.P.Val), , drop = FALSE]
cat("EGFR passa no corte (alguma sonda)?:", egfr_pass, "\n")
cat(sprintf("EGFR melhor sonda: %s logFC=%.3f FDR=%.3g\n",
            rownames(egfr_best), egfr_best$logFC, egfr_best$adj.P.Val))

# ---- Volcano ----
tt$grupo <- ifelse(de, ifelse(tt$logFC > 0, "Sobe no tumor", "Desce no tumor"), "Nao significativo")
tt$neglog <- -log10(tt$P.Value)
p_vol <- ggplot(tt, aes(logFC, neglog, color = grupo)) +
  geom_point(size = 0.7, alpha = 0.55) +
  scale_color_manual(values = c("Sobe no tumor" = "#d7301f", "Desce no tumor" = "#2c7fb8",
                                "Nao significativo" = "grey75")) +
  geom_vline(xintercept = c(-LFC_CUT, LFC_CUT), linetype = "dashed", color = "grey40") +
  geom_hline(yintercept = -log10(0.05), linetype = "dashed", color = "grey40") +
  labs(title = "GSE19804 — Volcano plot (limma pareado, tumor - normal)",
       subtitle = sprintf("Corte: FDR < 0,05 e |logFC| >= 1  ->  %d conjuntos de sondas DE", n_de),
       x = "log2 fold-change (tumor - normal)", y = "-log10(p)", color = "") +
  theme_bw(base_size = 14)
if (nrow(egfr_tt) > 0) {
  eg <- data.frame(logFC = egfr_tt$logFC, neglog = -log10(egfr_tt$P.Value))
  p_vol <- p_vol + geom_point(data = eg, aes(logFC, neglog), inherit.aes = FALSE,
                              color = "black", fill = "#fbbf24", shape = 21, size = 4.5, stroke = 1.2) +
    annotate("text", x = eg$logFC[1], y = eg$neglog[1] + max(tt$neglog) * 0.05,
             label = "EGFR", size = 6, fontface = "bold")
}
ggsave(file.path(OUT, "plot-volcano.png"), p_vol, width = 10, height = 7.5, dpi = 150)

# ---- Heatmap (top 50 DE por |logFC| entre FDR<0,05) ----
top_ids <- rownames(tt)[order(-abs(tt$logFC) * (tt$adj.P.Val < FDR_CUT))][1:50]
ord <- order(paciente, tipo_f)
ann <- data.frame(Tipo = tipo[ord]); rownames(ann) <- colnames(expr)[ord]
png(file.path(OUT, "plot-heatmap.png"), width = 1500, height = 1150, res = 150)
pheatmap(expr[top_ids, ord], annotation_col = ann, show_colnames = FALSE,
         cluster_cols = FALSE, scale = "row",
         main = "GSE19804 — Heatmap: top 50 conjuntos de sondas DE (linhas z-score)",
         color = colorRampPalette(c("#2c7fb8", "white", "#d7301f"))(100))
dev.off()

cat(sprintf("RESUMO_FINAL|DE=%d|UP=%d|DOWN=%d|CORTE=FDR<0.05,|logFC|>=1|EGFR_PASSA=%s|EGFR_NSONDAS=%d|EGFR_BEST_LOGFC=%.3f|EGFR_BEST_FDR=%.3g\n",
            n_de, n_up, n_down, egfr_pass, length(egfr_rows),
            ifelse(nrow(egfr_best) > 0, egfr_best$logFC, NA),
            ifelse(nrow(egfr_best) > 0, egfr_best$adj.P.Val, NA)))
sink()
cat("ANALISE_DONE\n")
