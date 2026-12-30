# PBMC 3k — Single-cell RNA-seq célula por célula (Scanpy)

Análise completa e reproduzível do dataset público **PBMC 3k** da
10x Genomics, mostrada no vídeo técnico (passo a passo) da Databiomics:
sangue de um doador saudável lido **célula por célula**.

## O dataset

- **2.700 células** mononucleares do sangue periférico (PBMC) de um doador
  saudável × **32.738 genes**; Chromium 3′, referência hg19, Cell
  Ranger 1.1.0 (10x Genomics, dataset público oficial).
- Artigo da plataforma: Zheng et al., *Nature Communications* 2017;8:14049.
  DOI 10.1038/ncomms14049.

## O que o programa faz

`analise_pbmc3k.py` roda o pipeline clássico de scRNA-seq com **Scanpy**
(Wolf et al., *Genome Biology* 2018 — DOI 10.1186/s13059-017-1382-0),
nas boas práticas de Luecken & Theis (*Mol Syst Biol* 2019 —
DOI 10.15252/msb.20188746):

QC (200 ≤ genes/célula < 2.500, limite inferior inclusivo; % mitocondrial < 5%) → normalização
(10.000 contagens/célula + log) → 2.000 genes altamente variáveis → PCA →
grafo de 15 vizinhos → **Leiden 0,9** (Traag et al., *Sci Rep* 2019 —
DOI 10.1038/s41598-019-41695-z) → **UMAP** (McInnes et al., 2018 —
arXiv:1802.03426) → marcadores de Wilcoxon → anotação por marcadores
canônicos. Semente fixa (0): os números se repetem.

## Resultados esperados

- Do QC sobraram **2.638 células** (62 removidas).
- **7 clusters**; anotados: T CD4 **1.164 (44,1%)**, monócitos CD14 457,
  grupo citotóxico T CD8 443 (NKG7/PRF1; as células NK não formaram
  cluster próprio nesta resolução — nenhum grupo recebeu anotação
  exclusiva de NK), B 343, monócitos CD16 181, dendríticas 34 e
  plaquetas **16 (0,6%)**.
- Arquivos: `resultados_ep5.json`, `marcadores_por_cluster.csv`,
  `anotacao_clusters.csv`, `umap_clusters.png`, `umap_tipos_celulares.png`,
  `qc_violin_antes.png`, `qc_violin_depois.png`, `hvg_dispersion.png`,
  `pca_variance_ratio.png`.

## Como rodar

```bash
pip install -r requirements.txt
python analise_pbmc3k.py
```

Os dados são públicos e baixados pelo próprio código, direto da 10x.
O dossiê/fontes do episódio está em
`fontes-passo-a-passo-ep5-singlecell.md`.

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
