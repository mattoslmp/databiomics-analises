# Fontes verificadas — Passo a passo Ep. 5: single-cell do sangue, célula por célula (PBMC 3k com Scanpy)

**Status:** literatura verificada em 2026-12-29; roteiro revisado após a adjudicação definitiva do ChatGPT Pro (ver `files/revisao-chatgpt-passo-a-passo-ep5-adjudicacao.md` — checklist dos 10 itens aplicado em 2026-12-29). **Todos os números do roteiro vêm da execução real** de `ep05-passo-a-passo-singlecell-pbmc3k/analise_pbmc3k.py` (ver `resultados_ep5.json` na pasta do episódio no repositório local) — nenhum número é copiado de tutorial.

## O dataset (fonte primária)

- **PBMC 3k — 10x Genomics (dataset público oficial).** 2.700 células mononucleares do sangue periférico (PBMC) de **um doador saudável**, plataforma Chromium (química 3′), sequenciador Illumina NextSeq 500, transcriptoma de referência **hg19**, processado com **Cell Ranger 1.1.0**.
  - Página oficial do dataset: https://support.10xgenomics.com/single-cell-gene-expression/datasets/1.1.0/pbmc3k
  - Resumo oficial (web summary): 2.700 células · média de 68.881 leituras por célula · **mediana de 817 genes por célula** · mediana de 2.197 UMIs por célula · 185.980.783 leituras no total. (https://cf.10xgenomics.com/samples/cell-exp/1.1.0/pbmc3k/pbmc3k_web_summary.html)
  - Matriz filtrada oficial (a que o código baixa via `sc.datasets.pbmc3k()`): **2.700 células × 32.738 genes**.
  - ⚠️ **"3k" é o nome comercial do kit/amostra (~3 mil células miradas); a matriz filtrada tem 2.700.** A narração usa 2.700 como número de partida — nunca "3 mil células" como fato medido.
- **O artigo da plataforma:** Zheng GXY, Terry JM, Belgrader P, et al. "Massively parallel digital transcriptional profiling of single cells." *Nature Communications* 2017;8:14049. **DOI 10.1038/ncomms14049** (PMID 28091601; PMC5241818).
  - Fatos do artigo: sistema de gotículas (GEMs) que conta mRNA de dezenas de milhares de células por amostra; captura em ~6 min com ~50% de eficiência; o pipeline Cell Ranger processa e agrupa as células; no artigo, o perfil de **68 mil PBMCs** separou as grandes populações imunes (>80% células T, ~6% NK, ~6% B, ~7% mieloides, mais megacariócitos ~0,3%).
  - Uso no episódio: é a referência de **origem do método/dataset** (a tecnologia que gerou o PBMC 3k), citada na tela e na legenda como "desenvolvido pelos autores Zheng e colaboradores, publicado na Nature Communications, 2017".

## O método (fontes primárias de cada etapa)

- **Scanpy (a ferramenta do episódio):** Wolf FA, Angerer P, Theis FJ. "SCANPY: large-scale single-cell gene expression data analysis." *Genome Biology* 2018;19:15. **DOI 10.1186/s13059-017-1382-0** (PMID 29409532). Toolkit escalável em Python sobre o formato AnnData; cobre QC, normalização, redução de dimensionalidade, clustering e marcadores — exatamente as etapas executadas.
- **Boas práticas do pipeline (ordem e cortes):** Luecken MD, Theis FJ. "Current best practices in single-cell RNA-seq analysis: a tutorial." *Molecular Systems Biology* 2019;15(6):e8746. **DOI 10.15252/msb.20188746** (PMID 31217225).
  - Fatos usados: a sequência canônica é QC → normalização → seleção de features (genes altamente variáveis) → redução de dimensionalidade → clustering → marcadores; as métricas de QC são contagens por célula, genes detectados por célula e **fração de leituras mitocondriais** (célula morrendo/rompida vaza o citoplasma e sobra proporcionalmente mais RNA mitocondrial); os cortes **não são universais** — dependem do tecido/experimento (o artigo enfatiza isso; a narração registra que 200/2.500/5% são os cortes clássicos **deste** tutorial de PBMC, não uma lei).
  - Os cortes 200 ≤ genes/célula < 2.500 e %MT < 5% (limite inferior INCLUSIVO — o filtro mantém quem tem pelo menos 200 genes detectados) são os do tutorial oficial PBMC 3k (Seurat/Scanpy), declarados no código **antes** de rodar.
- **Clustering Leiden:** Traag VA, Waltman L, van Eck NJ. "From Louvain to Leiden: guaranteeing well-connected communities." *Scientific Reports* 2019;9:5233. **DOI 10.1038/s41598-019-41695-z** (PMID 30914743). O algoritmo Leiden garante comunidades **conectadas** (o Louvain podia devolver comunidades desconectadas) — é o motivo de o episódio usar Leiden, e a resolução 0,9 é o parâmetro declarado do código (muda o nº de clusters; o roteiro diz o valor usado).
- **UMAP (o mapa):** McInnes L, Healy J, Melville J. "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction." arXiv:1802.03426 (2018). **DOI 10.48550/arXiv.1802.03426** (preprint — dizer que é o artigo do método, 2018). Fato usado com o limite honesto: o UMAP é uma **projeção 2D para visualização** — distância no mapa não é distância biológica exata; quem separa os grupos é o grafo de vizinhos + Leiden, não o desenho.

## Biologia esperada no PBMC (anotação por marcadores)

- PBMC = linfócitos (T, B, NK) + monócitos; plaquetas aparecem como contaminação comum da preparação e células dendríticas são minoria — composição coerente com o perfil de 68k PBMCs de Zheng et al. 2017 (acima).
- **Marcadores canônicos usados na anotação (declarados no código):** T CD4: IL7R, CCR7, CD3D · T CD8: CD8A, CD8B, CD3D · NK: GNLY, NKG7, KLRD1 (sem CD3D) · B: MS4A1 (CD20), CD79A · Monócitos CD14: CD14, LYZ, S100A8/A9 · Monócitos CD16: FCGR3A, MS4A7 · Dendríticas: FCER1A, CST3 · Plaquetas: PPBP, PF4.
- ⚠️ **Limite honesto (vai ao roteiro):** anotação por marcador canônico é **leitura guiada**, não verdade absoluta — cluster ≠ tipo celular certificado; fronteiras T CD8 × NK e subtipos de T são graduais. O episódio diz "a gente lê os marcadores e reconhece os tipos esperados", nunca "provamos que cada cluster é X".

## Números da NOSSA execução (única fonte dos números do roteiro)

Execução real em 2026-12-29, Scanpy 1.12.6, semente 0, cortes declarados no código (200 ≤ genes/célula < 2.500, limite inferior inclusivo; %MT < 5%; 2.000 HVGs 'seurat'; PCA 50 → 40 PCs no grafo; 15 vizinhos; Leiden resolução 0,9). Arquivo-fonte: `resultados_ep5.json`.

| Etapa | Número real |
|---|---|
| Matriz de entrada | **2.700 células × 32.738 genes** |
| Após o QC | **2.638 células** (62 removidas = 2,3%) |
| Genes altamente variáveis | **2.000** |
| Clusters (Leiden 0,9) | **7** |
| Maior grupo | **1.164 células = 44,1% das 2.638** (assinatura T CD4) |
| Menor grupo | **16 células = 0,6%** (plaquetas, PPBP/PF4) |

Anotação por cluster (marcadores canônicos; top marcadores de Wilcoxon entre parênteses):

| Cluster | Células | % | Anotação | Marcadores em destaque |
|---|---|---|---|---|
| 2 | 1.164 | 44,1% | Células T CD4 | CD3D, IL7R (anotação) |
| 4 | 457 | 17,3% | Monócitos CD14 | LYZ, S100A9, S100A8 |
| 0 | 443 | 16,8% | Grupo citotóxico (T CD8) | NKG7, GZMA, PRF1, CCL5 |
| 1 | 343 | 13,0% | Células B | CD79A, CD79B, MS4A1 |
| 3 | 181 | 6,9% | Monócitos FCGR3A (CD16) | FCGR3A, LST1 |
| 5 | 34 | 1,3% | Células dendríticas | FCER1A, HLA-DPA1/DPB1 |
| 6 | 16 | 0,6% | Plaquetas | PPBP, PF4 |

⚠️ **Limite registrado:** nesta resolução, as células NK **não se separaram** num cluster próprio — nenhum grupo recebeu a anotação exclusiva de células NK. O grupo citotóxico (cluster 0) foi anotado como T CD8 (CD3D presente no grupo) e compartilha marcadores com as NK (NKG7/PRF1); a posição no mapa, sozinha, não prova quem é quem — o código não demonstra localização de NK. O roteiro diz isso com todas as letras: é a demonstração viva de que cluster é agrupamento estatístico, e a anotação é leitura de marcadores — não carimbo.

## Guardrails do episódio

- Um único doador, sem réplica biológica: diferenças entre clusters descrevem **esta** amostra; nada de conclusão clínica.
- Sem promessa médica: é análise de dados públicos com fins didáticos.
- A palavra **"autoridade" nunca aparece** (rótulo interno da série).
- "Rede" sozinho proibido na narração; o episódio usa "grafo de vizinhos" (termo correto e já claro).
