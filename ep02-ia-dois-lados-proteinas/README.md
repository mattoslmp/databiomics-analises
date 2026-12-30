# IA: Os Dois Lados — Ep. 2: A IA que desenha proteínas

Código completo do Episódio 2 da série **IA: Os Dois Lados** (Databiomics):
a mesma engenharia de proteínas e de vias biossintéticas que fabrica
remédio — e o debate sobre o outro lado. O episódio mostra anticorpos
desenhados de novo por IA (Bennett et al., *Nature* 2026), enzimas sob
medida (PETase — Yoshida et al., *Science* 2016; FAST-PETase — Lu et al.,
*Nature* 2022) e leveduras-fábrica (insulina 1979; artemisinina — Ro et
al., *Nature* 2006; Paddon et al., *Nature* 2013). Este programa é a
**demonstração que roda na tela**: os números do vídeo saem daqui.

## O que o programa faz

**Parte 1 — A rede que lê proteínas.** Baixa do UniProt (só entradas
revisadas) 160 proteínas reais de 4 famílias — globinas, citocromos P450,
quinases e lisozimas (40 de cada) —, gera os embeddings de cada uma com o
**ESM2** (`facebook/esm2_t12_35M_UR50D`, vetor de 480 números por
proteína) e treina dois classificadores simples (regressão logística e
centróide mais próximo) para adivinhar a família num teste estratificado
70/30 que eles nunca viram (semente 42).

**Parte 2 — A fábrica no banco de vias.** Consulta a API pública do KEGG
pela cadeia da artemisinina: acha os compostos amorfa-4,11-dieno (C16028)
e ácido artemisínico (C20309), segue os links oficiais para as enzimas e
reações de cada um e lê o nome oficial de cada enzima.

## Resultados esperados (execução de referência de 2026-12-28 — `resultados_ep2.json`)

> **Verificação de reprodução (2026-12-29):** o retreino a partir de
> `embeddings.npz` + `proteinas.csv`, seguindo o método do script
> (StandardScaler ajustado no treino, divisão pela coluna "conjunto",
> semente 42), reproduziu exatamente os números abaixo: logreg 97,9%,
> centróide 97,9%, baseline 54,2% e PCA 26,8% + 23,3% = 50,2%.

- Regressão logística no teste: **97,9% de acurácia (47 de 48 proteínas)**
  — o acaso com 4 famílias seria 25%. Centróide mais próximo: 97,9%.
  Único erro: 1 lisozima classificada como globina.
- Prova independente: a acurácia é recontada do `predicoes.csv` em Python
  puro e confere com o scikit-learn (0,9792).
- Mapa PCA dos embeddings (`mapa_embeddings_pca.png`): PC1 + PC2 =
  50,2% da variância — as famílias se agrupam sozinhas, sem a rede nunca
  ter recebido o nome de nenhuma delas.
- KEGG: o ácido artemisínico (C20309) está ligado à enzima **EC
  1.14.14.114**, cujo nome oficial no KEGG é *"amorpha-4,11-diene
  12-monooxygenase; CYP71AV1"* — a mesma P450 do artigo de Ro et al.
  (2006). O amorfa-4,11-dieno (C16028) está ligado a ela e à **EC
  4.2.3.24** (*"amorpha-4,11-diene synthase"* — a ADS do mesmo artigo).

**Revisão 2 (28/12/2026 — pós-revisão externa adjudicada):** o código foi
corrigido (deduplicação GLOBAL entre famílias, descarte de sequência
vazia, aborto explícito se uma família tiver < 40 sequências, busca no
KEGG por correspondência exata de nome, preservação dos resultados em
caso de falha) e RE-EXECUTADO (`execucao-revisao2.log`; o
`resultados_ep2.json` atual é desta corrida). A dedup global removeu 0
duplicatas (as consultas não colidem) e o resultado se manteve: 97,9%
(47/48). Nova **baseline honesta**: um classificador que enxerga UM
número só — o comprimento da sequência — acerta **54,2%** no mesmo
teste. As proteínas do teste nunca foram vistas pelo CLASSIFICADOR; o
pré-treino do ESM2 pode tê-las visto, e não afirmamos o contrário.

## Arquivos

| Arquivo | O que é |
|---|---|
| `esm2_familias_vias.py` | O programa completo (Partes 1 e 2) |
| `resultados_ep2.json` | Todos os números da execução |
| `execucao.log` / `execucao-parte2.log` | Logs reais das corridas |
| `proteinas.csv` | As 160 proteínas (acessão UniProt, família, treino/teste) |
| `predicoes.csv` | Família real × predita no teste (os 2 métodos) |
| `embeddings.npz` | Os vetores ESM2 brutos (160 × 480) |
| `pca_coordenadas.csv` + `mapa_embeddings_pca.png` | O mapa 2D dos embeddings |
| `render_rfdiffusion.py` | O código PyMOL do clipe da proteína desenhada pela IA girando (**PDB 8SK7**, RFdiffusion — Watson et al., *Nature* 2023) |
| `render_pdb_ep2.py` / `render_hb.py` | Os códigos PyMOL dos renders das demais estruturas do episódio (Top7, anticorpo, insulina, hemoglobina) |
| `pdb/` | As estruturas oficiais usadas nos renders (1A3N, 1IGT, 1QYS, 4INS, 8SK7) |
| `fontes-ia-dois-lados-ep2-proteinas.md` | O dossiê/fontes completo do episódio (Urbina et al. 2022, RFdiffusion, ESM2) |
| `requirements.txt` | Versões do ambiente |

## Como rodar

```bash
pip install torch transformers scikit-learn matplotlib numpy
python esm2_familias_vias.py            # tudo (Parte 1 leva ~20 min em CPU)
python esm2_familias_vias.py --so-parte2  # só o KEGG, fundido no JSON
```

Requer internet (UniProt, KEGG e o download do ESM2 na 1ª vez).

## Fontes

- Lin, Z. et al. (2023) *Science* 379:1123–1130. DOI 10.1126/science.ade2574 (ESM2)
- Ro, D.-K. et al. (2006) *Nature* 440:940–943. DOI 10.1038/nature04640
- Paddon, C. J. et al. (2013) *Nature* 496:528–532. DOI 10.1038/nature12051
- Kanehisa, M. & Goto, S. (2000) *Nucleic Acids Research* 28:27–30 (KEGG)

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
