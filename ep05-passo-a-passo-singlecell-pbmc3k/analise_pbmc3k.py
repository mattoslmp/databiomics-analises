#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Passo a passo Ep. 5 — Single-cell RNA-seq do PBMC 3k (10x Genomics) com Scanpy
==============================================================================

Análise completa e reproduzível do dataset público PBMC 3k da 10x Genomics:
2.700 células mononucleares do sangue periférico (PBMC) de um doador saudável,
sequenciadas célula a célula (scRNA-seq, Chromium, referência hg19, Cell
Ranger 1.1.0). É o dataset clássico dos tutoriais oficiais de Scanpy e Seurat.

Pipeline (o mesmo mostrado na tela do vídeo):
  1. Leitura da matriz filtrada gene × célula (10x)
  2. QC: genes por célula, contagens totais e % mitocondrial;
     filtro declarado de antemão: 200 ≤ genes/célula < 2.500 e %MT < 5%
     (limite inferior INCLUSIVO: o filtro mantém quem tem pelo menos
     200 genes detectados; cortes clássicos do tutorial PBMC 3k —
     Luecken & Theis, 2019)
  3. Normalização: contagens por 10.000 por célula + log1p
  4. Genes altamente variáveis (HVG): 2.000, sabor 'seurat' (dispersão)
  5. PCA: 50 componentes sobre os HVGs (escala com teto 10)
  6. Grafo de vizinhos: 15 vizinhos, 40 PCs
  7. Clusters: Leiden, resolução 0,9 (Traag et al., 2019)
  8. UMAP: o mapa 2D das células (McInnes et al., 2018)
  9. Marcadores: teste de Wilcoxon por cluster (grupo × resto)
 10. Anotação por marcadores canônicos de PBMC (regras declaradas no código)

Semente fixa (0) em tudo: quem rodar chega nos mesmos números.

Saídas (nesta pasta):
  resultados_ep5.json          — todos os números citados no vídeo
  marcadores_por_cluster.csv   — top 10 genes marcadores de cada cluster
  anotacao_clusters.csv        — cluster → tipo celular anotado + nº de células
  umap_clusters.png            — UMAP colorido por cluster
  umap_tipos_celulares.png     — UMAP colorido pela anotação
  qc_violin_antes.png          — violin plots das métricas de QC antes do filtro
  qc_violin_depois.png         — violin plots das métricas de QC depois do filtro
  hvg_dispersion.png           — dispersão dos genes altamente variáveis
  pca_variance_ratio.png       — scree plot (variância explicada por componente)

Requer: scanpy, leidenalg, python-igraph (pip install scanpy leidenalg)
Dados: baixados pelo próprio código (sc.datasets.pbmc3k), direto da 10x.

Referências:
  Zheng et al., Nat Commun 2017;8:14049. DOI 10.1038/ncomms14049
  Wolf et al., Genome Biol 2018;19:15. DOI 10.1186/s13059-017-1382-0
  Luecken & Theis, Mol Syst Biol 2019;15:e8746. DOI 10.15252/msb.20188746
  Traag et al., Sci Rep 2019;9:5233. DOI 10.1038/s41598-019-41695-z
  McInnes et al., arXiv:1802.03426 (2018). DOI 10.48550/arXiv.1802.03426

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import scanpy as sc

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ------------------------------------------------------------------ config
SEED = 0
np.random.seed(SEED)
sc.settings.verbosity = 1
sc.settings.figdir = Path(__file__).parent

MIN_GENES, MAX_GENES, MAX_MT = 200, 2500, 5.0     # cortes de QC declarados
N_HVG = 2000                                       # genes altamente variáveis
N_PCS_TOTAIS, N_PCS_VIZINHOS = 50, 40
N_VIZINHOS = 15
RESOLUCAO_LEIDEN = 0.9

OUT = Path(__file__).parent
resultados = {"dataset": "PBMC 3k (10x Genomics), doador saudável, hg19, Cell Ranger 1.1.0",
              "seed": SEED}

# ------------------------------------------------------------------ 1. leitura
adata = sc.datasets.pbmc3k()          # matriz filtrada oficial da 10x
adata.var_names_make_unique()
resultados["celulas_antes_qc"] = int(adata.n_obs)
resultados["genes_na_matriz"] = int(adata.n_vars)
print(f"Matriz original: {adata.n_obs} células × {adata.n_vars} genes")

# ------------------------------------------------------------------ 2. QC
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], percent_top=None,
                           log1p=False, inplace=True)
print("Genes/célula — mediana:", float(np.median(adata.obs["n_genes_by_counts"])))
print("%MT — mediana:", float(np.median(adata.obs["pct_counts_mt"])))

# figura do episódio: violin plots das 3 métricas de QC ANTES do filtro
sc.pl.violin(adata, ["n_genes_by_counts", "total_counts", "pct_counts_mt"],
             jitter=False, multi_panel=True, show=False)
plt.savefig(OUT / "qc_violin_antes.png", dpi=200, bbox_inches="tight")
plt.close("all")

sc.pp.filter_cells(adata, min_genes=MIN_GENES)
adata = adata[adata.obs["n_genes_by_counts"] < MAX_GENES].copy()
adata = adata[adata.obs["pct_counts_mt"] < MAX_MT].copy()
resultados["celulas_depois_qc"] = int(adata.n_obs)
resultados["celulas_removidas_qc"] = resultados["celulas_antes_qc"] - int(adata.n_obs)
resultados["cortes_qc"] = {"min_genes": MIN_GENES, "max_genes": MAX_GENES,
                           "max_pct_mt": MAX_MT}
print(f"Depois do QC: {adata.n_obs} células "
      f"({resultados['celulas_removidas_qc']} removidas)")

# figura do episódio: as mesmas métricas DEPOIS do filtro
sc.pl.violin(adata, ["n_genes_by_counts", "total_counts", "pct_counts_mt"],
             jitter=False, multi_panel=True, show=False)
plt.savefig(OUT / "qc_violin_depois.png", dpi=200, bbox_inches="tight")
plt.close("all")

adata.raw = adata.copy()              # guarda contagens normalizadas p/ marcadores

# ------------------------------------------------------------------ 3-4. normalização + HVG
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata.copy()
sc.pp.highly_variable_genes(adata, n_top_genes=N_HVG, flavor="seurat")
resultados["n_hvg"] = int(adata.var["highly_variable"].sum())
print(f"Genes altamente variáveis: {resultados['n_hvg']}")

# figura do episódio: dispersão dos genes (quem é altamente variável x não)
sc.pl.highly_variable_genes(adata, show=False)
plt.savefig(OUT / "hvg_dispersion.png", dpi=200, bbox_inches="tight")
plt.close("all")

# ------------------------------------------------------------------ 5. PCA
adata_hvg = adata[:, adata.var["highly_variable"]].copy()
sc.pp.scale(adata_hvg, max_value=10)
sc.tl.pca(adata_hvg, n_comps=N_PCS_TOTAIS, svd_solver="arpack", random_state=SEED)
var_ratio = adata_hvg.uns["pca"]["variance_ratio"]
resultados["variancia_pc1_pc2_pct"] = round(float((var_ratio[0] + var_ratio[1]) * 100), 1)
adata.obsm["X_pca"] = adata_hvg.obsm["X_pca"]
adata.uns["pca"] = adata_hvg.uns["pca"]
print(f"PC1+PC2 explicam {resultados['variancia_pc1_pc2_pct']}% da variância (HVGs)")

# figura do episódio: scree plot — variância explicada por componente
sc.pl.pca_variance_ratio(adata_hvg, n_pcs=N_PCS_TOTAIS, log=True, show=False)
plt.savefig(OUT / "pca_variance_ratio.png", dpi=200, bbox_inches="tight")
plt.close("all")

# ------------------------------------------------------------------ 6-8. vizinhos, Leiden, UMAP
sc.pp.neighbors(adata, n_neighbors=N_VIZINHOS, n_pcs=N_PCS_VIZINHOS,
                random_state=SEED)
sc.tl.leiden(adata, resolution=RESOLUCAO_LEIDEN, random_state=SEED,
             flavor="igraph", n_iterations=2, directed=False)
sc.tl.umap(adata, random_state=SEED)
n_clusters = int(adata.obs["leiden"].nunique())
resultados["n_clusters"] = n_clusters
tamanhos = adata.obs["leiden"].value_counts().sort_index()
resultados["celulas_por_cluster"] = {str(k): int(v) for k, v in tamanhos.items()}
print(f"Clusters (Leiden, resolução {RESOLUCAO_LEIDEN}): {n_clusters}")

# ------------------------------------------------------------------ 9. marcadores
sc.tl.rank_genes_groups(adata, groupby="leiden", method="wilcoxon")
linhas = []
for cl in sorted(adata.obs["leiden"].unique(), key=lambda x: int(x)):
    nomes = adata.uns["rank_genes_groups"]["names"][cl][:10]
    scores = adata.uns["rank_genes_groups"]["scores"][cl][:10]
    padj = adata.uns["rank_genes_groups"]["pvals_adj"][cl][:10]
    for rank, (g, s, p) in enumerate(zip(nomes, scores, padj), start=1):
        linhas.append({"cluster": cl, "rank": rank, "gene": g,
                       "score_wilcoxon": round(float(s), 2),
                       "p_ajustado": float(p)})
marcadores = pd.DataFrame(linhas)
marcadores.to_csv(OUT / "marcadores_por_cluster.csv", index=False)
top3 = {cl: list(marcadores[marcadores["cluster"] == cl]["gene"][:3])
        for cl in marcadores["cluster"].unique()}
resultados["top3_marcadores_por_cluster"] = {str(k): v for k, v in top3.items()}

# ------------------------------------------------------------------ 10. anotação
# Regras declaradas (heurística de anotação): para cada cluster, calcula-se
# o escore médio de expressão (log-normalizada) de cada assinatura canônica
# abaixo; o rótulo inicial é a assinatura de MAIOR escore médio. Duas regras
# explícitas ajustam esse resultado:
#   (i) precedência das plaquetas — se a média de PPBP do cluster passa de
#       1,0, o rótulo é plaqueta (PPBP/PF4 são quase exclusivos delas);
#   (ii) desempate NK × T CD8 — usa o nível médio de CD3D do cluster
#        (limiar 0,5) combinado aos escores médios das duas assinaturas.
CANONICOS = {
    "Células T CD4":            ["IL7R", "CCR7", "CD3D", "LTB"],
    "Células T CD8":            ["CD8A", "CD8B", "CD3D", "GZMK"],
    "Células NK":               ["GNLY", "NKG7", "KLRD1"],
    "Células B":                ["MS4A1", "CD79A", "CD79B"],
    "Monócitos CD14":           ["CD14", "LYZ", "S100A8", "S100A9"],
    "Monócitos FCGR3A (CD16)":  ["FCGR3A", "MS4A7", "LST1"],
    "Células dendríticas":      ["FCER1A", "CST3", "CLEC10A"],
    "Plaquetas (megacariócitos)": ["PPBP", "PF4"],
}
expr = pd.DataFrame(
    adata.raw.X.toarray() if hasattr(adata.raw.X, "toarray") else np.asarray(adata.raw.X),
    columns=adata.raw.var_names, index=adata.obs_names)
expr["cluster"] = adata.obs["leiden"].values

anotacao = {}
for cl, grupo in expr.groupby("cluster"):
    medias = grupo.drop(columns=["cluster"]).mean()
    escores = {}
    for tipo, genes in CANONICOS.items():
        genes_ok = [g for g in genes if g in medias.index]
        escores[tipo] = float(medias[genes_ok].mean()) if genes_ok else -1.0
    # precedência das plaquetas: média de PPBP > 1,0 decide sozinha
    if medias.get("PPBP", 0) > 1.0:
        rotulo = "Plaquetas (megacariócitos)"
    else:
        rotulo = max(escores, key=escores.get)
        # desempate NK × T CD8 (só quando o vencedor é um dos dois):
        # compara a média de CD3D do cluster com o limiar 0,5 e os escores
        # médios das assinaturas — a assinatura NK (GNLY/NKG7/KLRD1) não
        # inclui CD3D; a de T CD8 inclui CD3D + CD8A/CD8B
        if rotulo == "Células T CD8" and medias.get("CD3D", 99) < 0.5 \
                and escores["Células NK"] > 0.8 * escores["Células T CD8"]:
            rotulo = "Células NK"
        elif rotulo == "Células NK" and medias.get("CD3D", 0) >= 0.5:
            rotulo = "Células T CD8"
    anotacao[str(cl)] = rotulo

adata.obs["tipo_celular"] = adata.obs["leiden"].astype(str).map(anotacao).values
resumo = (adata.obs.groupby(["leiden", "tipo_celular"]).size()
          .reset_index(name="n_celulas"))
resumo.to_csv(OUT / "anotacao_clusters.csv", index=False)
resultados["anotacao_clusters"] = anotacao
resultados["celulas_por_tipo"] = {
    str(k): int(v) for k, v in
    adata.obs["tipo_celular"].value_counts().items()}
print(resumo.to_string(index=False))

# ------------------------------------------------------------------ figuras
sc.pl.umap(adata, color="leiden", show=False,
           title=f"PBMC 3k — clusters (Leiden "
                 f"{str(RESOLUCAO_LEIDEN).replace('.', ',')})")
plt.savefig(OUT / "umap_clusters.png", dpi=200, bbox_inches="tight")
plt.close("all")
sc.pl.umap(adata, color="tipo_celular", show=False,
           title="PBMC 3k — anotação por marcadores canônicos")
plt.savefig(OUT / "umap_tipos_celulares.png", dpi=200, bbox_inches="tight")
plt.close("all")

# ------------------------------------------------------------------ resultados
resultados["versoes"] = {"scanpy": sc.__version__}
with open(OUT / "resultados_ep5.json", "w", encoding="utf-8") as fh:
    json.dump(resultados, fh, ensure_ascii=False, indent=2)

print("\n=== RESUMO EP. 5 ===")
print(json.dumps(resultados, ensure_ascii=False, indent=2))
