# Databiomics — Análises

Códigos das análises mostradas nos vídeos da **Databiomics**: bioinformática e IA na prática, com dados públicos e resultados reproduzíveis. Cada pasta é um episódio — o mesmo código que rodou na tela, pra você baixar, rodar e chegar nos mesmos números.

Criado por **Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas**.

## Episódios

| Pasta | Análise | Vídeo |
|---|---|---|
| [`ep04-gse19804-cancer-pulmao/`](ep04-gse19804-cancer-pulmao/) | Expressão diferencial do GSE19804 (GEO) no R: GEOquery + limma pareado, 60 tumores × 60 normais — 1.960 conjuntos de sondas diferencialmente expressos (FDR < 0,05 e \|logFC\| ≥ 1); EGFR entre os sinais (logFC 1,09; FDR 4,3×10⁻⁸) | YouTube @Databiomics |
| [`ep03-cabecas-de-atencao/`](ep03-cabecas-de-atencao/) | Arquiteturas da IA — Ep. 3 (cabeças de atenção): a conta da atenção do zero (Q, K, V → QKᵀ/√dₖ → softmax) + ESM2 de 35M rodando em 20 proteínas reais (método de Vig et al., ICLR 2021) — a melhor cabeça (camada 12, cabeça 14) concentra 85,1% da atenção forte em resíduos que se tocam no 3D (217/255), contra 3,7% de fundo entre 86.150 pares; método = adaptação declarada de Vig et al. (contato Cβ–Cβ ≤ 8 Å, |i−j| ≥ 6, α > 0,3, ≥ 100 arcos; leitor de PDB com MODELO 1, altLoc por ocupação e códigos de inserção); a Parte 1 inclui a saída da cabeça (A·V); resultados em `resultados_ep3.json` | YouTube @Databiomics |
| [`ep02-ia-dois-lados-proteinas/`](ep02-ia-dois-lados-proteinas/) | IA: Os Dois Lados — Ep. 2 (a IA que desenha proteínas): embeddings do ESM2 (35M) de 160 proteínas reais revisadas do UniProt (globinas, citocromos P450, quinases, lisozimas) + classificadores simples — regressão logística acerta a família de **97,9% (47/48)** das proteínas de teste nunca vistas (acaso = 25%), com prova recontada do CSV; e a cadeia da artemisinina no KEGG pelo composto: ácido artemisínico (C20309) → EC 1.14.14.114, cujo nome oficial é **CYP71AV1**, a P450 de Ro et al. (Nature, 2006); resultados em `resultados_ep2.json` | YouTube @Databiomics |
| [`ep01-ia-dois-lados-guerra-agro/`](ep01-ia-dois-lados-guerra-agro/) | IA: Os Dois Lados — Ep. 1 (guerra × agro): detector YOLO11n real — varredura em blocos de uma foto de estacionamento acha **111 veículos** (107 carros, 3 caminhões, 1 ônibus); e NDVI de imagem Sentinel-2 real de Apuí/AM (20/07/2025): 75,3% de floresta densa e 11.977 ha abertos em 48.400 ha (NDVI médio 0,476); resultados nos JSONs da pasta | YouTube @Databiomics |

## Como usar

Cada pasta traz o script completo e as instruções no topo do próprio arquivo. Os dados são públicos (NCBI GEO) e baixados pelo próprio código.

## Canais

- Instagram: [@databiomicsai](https://instagram.com/databiomicsai) · [@mattoslmp](https://instagram.com/mattoslmp)
- TikTok: [@databiomics](https://tiktok.com/@databiomics)
- YouTube: [@Databiomics](https://youtube.com/@Databiomics)
- Site: [databiomics.com](https://databiomics.com)

## Direitos

© Databiomics — Leandro de Mattos Pereira. Reuso com autorização e citação do vídeo e do canal de origem: @databiomicsai.
