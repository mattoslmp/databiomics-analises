# Databiomics — Análises

Códigos das análises mostradas nos vídeos da **Databiomics**: bioinformática e IA na prática, com dados públicos e resultados reproduzíveis. Cada pasta é um episódio — o mesmo código que rodou na tela, pra você baixar, rodar e chegar nos mesmos números.

Criado por **Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas**.

## Episódios

| Pasta | Análise | Vídeo |
|---|---|---|
| [`ep05-passo-a-passo-singlecell-pbmc3k/`](ep05-passo-a-passo-singlecell-pbmc3k/) | Passo a passo Ep. 5 — single-cell do PBMC 3k (10x Genomics) com Scanpy: QC (2.700 → **2.638 células**) → 2.000 HVGs → PCA → grafo de vizinhos → Leiden 0,9 → UMAP → marcadores — **7 clusters** anotados (T CD4 1.164 = 44,1%; monócitos CD14 457; citotóxicas T CD8 443; B 343; monócitos CD16 181; dendríticas 34; plaquetas 16); resultados em `resultados_ep5.json` | YouTube @Databiomics |
| [`ep04-gse19804-cancer-pulmao/`](ep04-gse19804-cancer-pulmao/) | Expressão diferencial do GSE19804 (GEO) no R: GEOquery + limma pareado, 60 tumores × 60 normais — 1.960 conjuntos de sondas diferencialmente expressos (FDR < 0,05 e \|logFC\| ≥ 1); EGFR entre os sinais (logFC 1,09; FDR 4,3×10⁻⁸) | YouTube @Databiomics |
| [`ep03-cabecas-de-atencao/`](ep03-cabecas-de-atencao/) | Arquiteturas da IA — Ep. 3 (cabeças de atenção): a conta da atenção do zero (Q, K, V → QKᵀ/√dₖ → softmax) + ESM2 de 35M rodando em 20 proteínas reais (método de Vig et al., ICLR 2021) — a melhor cabeça (camada 12, cabeça 14) concentra 85,1% da atenção forte em resíduos que se tocam no 3D (217/255), contra 3,7% de fundo entre 86.150 pares; método = adaptação declarada de Vig et al. (contato Cβ–Cβ ≤ 8 Å, |i−j| ≥ 6, α > 0,3, ≥ 100 arcos; leitor de PDB com MODELO 1, altLoc por ocupação e códigos de inserção); a Parte 1 inclui a saída da cabeça (A·V); resultados em `resultados_ep3.json` | YouTube @Databiomics |
| [`ep02-ia-dois-lados-proteinas/`](ep02-ia-dois-lados-proteinas/) | IA: Os Dois Lados — Ep. 2 (a IA que desenha proteínas): embeddings do ESM2 (35M) de 160 proteínas reais revisadas do UniProt (globinas, citocromos P450, quinases, lisozimas) + classificadores simples — regressão logística acerta a família de **97,9% (47/48)** das proteínas de teste nunca vistas (acaso = 25%), com prova recontada do CSV; e a cadeia da artemisinina no KEGG pelo composto: ácido artemisínico (C20309) → EC 1.14.14.114, cujo nome oficial é **CYP71AV1**, a P450 de Ro et al. (Nature, 2006); resultados em `resultados_ep2.json` | YouTube @Databiomics |
| [`ep01-ia-dois-lados-guerra-agro/`](ep01-ia-dois-lados-guerra-agro/) | IA: Os Dois Lados — Ep. 1 (guerra × agro): detector YOLO11n real — varredura em blocos de uma foto de estacionamento acha **111 veículos** (107 carros, 3 caminhões, 1 ônibus); e NDVI de imagem Sentinel-2 real de Apuí/AM: 75,3% de vegetação densa (11.977,4 ha de uma janela de 15.902,6 ha; NDVI médio 0,653 — calculado sobre DN bruto, sem correção radiométrica, como declarado na pasta); resultados nos JSONs da pasta | YouTube @Databiomics |

## Pacotes dos episódios com palavra-chave (material prometido no direct)

Quem comenta a palavra-chave no vídeo e completa o cadastro no direct
recebe o pacote completo do episódio — código, figuras, renders e o
dossiê/fontes:

| Pasta | Episódio / material | Palavra-chave |
|---|---|---|
| [`ep02-ia-dois-lados-proteinas/`](ep02-ia-dois-lados-proteinas/) | IA: Os Dois Lados — Ep. 2 (proteínas): análise ESM2 completa + renders PyMOL (incl. PDB 8SK7) + dossiê | PROTEÍNA |
| [`ep04-gse19804-cancer-pulmao/`](ep04-gse19804-cancer-pulmao/) + [`ep05-passo-a-passo-singlecell-pbmc3k/`](ep05-passo-a-passo-singlecell-pbmc3k/) | Passo a passo: câncer de pulmão (R) e single-cell PBMC 3k (Scanpy), código completo + resultados | CÓDIGO |
| [`turbina-atp-sintase/`](turbina-atp-sintase/) | A turbina que gira dentro de você (ATP sintase): dossiê + renders PyMOL da estrutura real (PDB 8H9S) | TURBINA |
| [`transposons-line1/`](transposons-line1/) | Transposons Ep. 1 (LINE-1): dossiê + renders PyMOL (PDB 2YKO e 9HDR) | SALTO |
| [`xcl1-duas-caras/`](xcl1-duas-caras/) | A proteína de duas caras (XCL1): dossiê + estruturas PDB 1J9O e 2JP1 (episódio em produção) | DUAS |
| [`defesa-bacteriana/`](defesa-bacteriana/) | O sistema imune das bactérias: dossiê + roteiro revisado (episódio em produção) | DEFESA |
| [`pergaminho-herculano/`](pergaminho-herculano/) | O Pergaminho de Herculano: dossiê + código dos quadros do escaneamento | PERGAMINHO |
| [`mitos-senha-caso-arup/`](mitos-senha-caso-arup/) | Mitos da IA Ep. 4 — o caso Arup: dossiê + checklist anti-golpe | SENHA |
| [`mitos-filha-caso-eim1/`](mitos-filha-caso-eim1/) | Mitos da IA Ep. 1 — o caso EIM-1: dossiê completo | FILHA |
| [`mitos-bebe-icsi/`](mitos-bebe-icsi/) | Mitos da IA Ep. 2 — ICSI automatizado: dossiê + fontes | BEBÊ |
| [`guia-5-erros-ia-biologia/`](guia-5-erros-ia-biologia/) | Guia gratuito "5 erros de quem usa IA em biologia" | CAIXA · GUIA · NEVE · TARTARUGA · TAY |
| [`mapa-ias-de-proteinas/`](mapa-ias-de-proteinas/) | Mapa das IAs de proteínas (arte editorial; entrega em PDF) | MAPA |
| [`mutacao-mapa-remedio/`](mutacao-mapa-remedio/) | Carrossel "da mutação ao remédio certo": código dos slides + os 6 casos | MUTAÇÃO |

## Como usar

Cada pasta traz o script completo e as instruções no topo do próprio arquivo. Os dados são públicos (NCBI GEO) e baixados pelo próprio código.

## Canais

- Instagram: [@databiomicsai](https://instagram.com/databiomicsai) · [@mattoslmp](https://instagram.com/mattoslmp)
- TikTok: [@databiomics](https://tiktok.com/@databiomics)
- YouTube: [@Databiomics](https://youtube.com/@Databiomics)
- Site: [databiomics.com](https://databiomics.com)

## Direitos

© Databiomics — Leandro de Mattos Pereira. Reuso com autorização e citação do vídeo e do canal de origem: @databiomicsai.
