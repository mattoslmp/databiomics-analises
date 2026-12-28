# Databiomics — Análises

Códigos das análises mostradas nos vídeos da **Databiomics**: bioinformática e IA na prática, com dados públicos e resultados reproduzíveis. Cada pasta é um episódio — o mesmo código que rodou na tela, pra você baixar, rodar e chegar nos mesmos números.

Criado por **Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas**.

## Episódios

| Pasta | Análise | Vídeo |
|---|---|---|
| [`ep04-gse19804-cancer-pulmao/`](ep04-gse19804-cancer-pulmao/) | Expressão diferencial do GSE19804 (GEO) no R: GEOquery + limma pareado, 60 tumores × 60 normais — 1.960 conjuntos de sondas diferencialmente expressos (FDR < 0,05 e \|logFC\| ≥ 1); EGFR entre os sinais (logFC 1,09; FDR 4,3×10⁻⁸) | YouTube @Databiomics |
| [`ep03-cabecas-de-atencao/`](ep03-cabecas-de-atencao/) | Arquiteturas da IA — Ep. 3 (cabeças de atenção): a conta da atenção do zero (Q, K, V → QKᵀ/√dₖ → softmax) + ESM2 de 35M rodando em 20 proteínas reais (método de Vig et al., ICLR 2021) — a melhor cabeça (camada 12, cabeça 14) concentra 85,5% da atenção forte em resíduos que se tocam no 3D (218/255), contra 3,7% de fundo entre 86.150 pares; resultados em `resultados_ep3.json` | YouTube @Databiomics |
| [`ep01-ia-dois-lados-guerra-agro/`](ep01-ia-dois-lados-guerra-agro/) | IA: Os Dois Lados — Ep. 1: detector YOLO11n sobre foto aérea real (111 veículos marcados em 5,91 s) + NDVI de cena real do Sentinel-2 sobre Apuí/AM (11.977 ha já abertos numa janela de 48.400 ha) — a mesma visão computacional, dois lados | YouTube @Databiomics |

## Como usar

Cada pasta traz o script completo e as instruções no topo do próprio arquivo. Os dados são públicos (NCBI GEO) e baixados pelo próprio código.

## Canais

- Instagram: [@databiomicsai](https://instagram.com/databiomicsai) · [@mattoslmp](https://instagram.com/mattoslmp)
- TikTok: [@databiomics](https://tiktok.com/@databiomics)
- YouTube: [@Databiomics](https://youtube.com/@Databiomics)
- Site: [databiomics.com](https://databiomics.com)

## Direitos

© Databiomics — Leandro de Mattos Pereira. Reuso com autorização e citação do vídeo e do canal de origem: @databiomicsai.
