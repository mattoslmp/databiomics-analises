# GSE19804 — Expressão diferencial em câncer de pulmão (GEO)

Análise completa e reproduzível do dataset público **GSE19804** (NCBI
GEO), mostrada no vídeo técnico da Databiomics: expressão gênica de
tumores de pulmão × tecido normal da **mesma paciente**.

## O dataset

- Série GSE19804, plataforma GPL570 (Affymetrix HG-U133 Plus 2.0):
  54.675 conjuntos de sondas × 120 amostras.
- **60 tumores × 60 normais adjacentes pareados**, de mulheres taiwanesas
  não fumantes com câncer de pulmão de não pequenas células (NSCLC).
- Artigo da série: Lu et al., *PLoS ONE* 2011;6(9):e24829.
  DOI 10.1371/journal.pone.0024829.

## O que o programa faz

`analise_gse19804.R` baixa a série com GEOquery e roda o pipeline
completo: PCA → heatmap → **limma com modelo pareado** (tumor − normal da
mesma paciente). Corte declarado de antemão: FDR (Benjamini-Hochberg)
< 0,05 **e** |logFC| ≥ 1.

## Resultados esperados

- **1.960 conjuntos de sondas** diferencialmente expressos no corte —
  **591 sobem** (up) e **1.369 descem** (down), de 54.675 sondas.
- O **EGFR** aparece entre os sinais: melhor sonda **201984_s_at**,
  logFC **1,09**, FDR **4,3×10⁻⁸** — o gene cuja frequência de mutações
  nesses tumores é tema do episódio.
- A PCA separa tumor de normal já nos dois primeiros componentes
  (20% + 16,4% da variância).

> **Verificação (2026-12-29):** a contagem foi refeita direto em
> `toptable-limma-pareado.csv` (a tabela completa de saída, incluída
> nesta pasta junto com `analise-log.txt`): 1.960 no corte, 591 up /
> 1.369 down, e a sonda do EGFR confere (logFC 1,091; FDR 4,3×10⁻⁸).
> Versões do ambiente em `requirements-r.txt`; o dossiê da revisão está
> em `checagem-chatgpt-ep4-gse19804.md`.

## Como rodar

```r
# requer: GEOquery, limma, ggplot2, pheatmap (Bioconductor)
Rscript analise_gse19804.R
```

Os dados são públicos e baixados pelo próprio código, direto do GEO.

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
