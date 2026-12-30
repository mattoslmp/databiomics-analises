# Arquiteturas da IA — Ep. 3: Cabeças de atenção

Código completo do Episódio 3 da série **Arquiteturas da IA**
(Databiomics): como uma cabeça de atenção funciona — e como a atenção do
Transformer constrói as representações que viram **anotação funcional**
de proteínas: **família · via · EC · termos GO (localização celular)**.
É a continuação explicativa do Ep. 2 de **IA: Os Dois Lados** — a mesma
tarefa de anotação daquele episódio, agora aberta por dentro.

## Os programas

**`atencao_cabeca.py` — Parte 1: a conta do zero.** Implementa a atenção
escalada (QKᵀ/√dₖ → softmax → A·V) na mão, sem biblioteca de IA, sobre o
fragmento real `KVFGRCEL` (da lisozima), com dₖ = 8 — cada número da
matriz pode ser conferido com lápis e papel.

**`esm2_anotacao_ep3.py` — o teste de anotação (executado).** Estende o
código do Ep. 2 de IA: Os Dois Lados (`ep02-esm2-familias/`) e testa a
anotação inteira, em três partes:

1. **Família** — revalidação na mesma base do Ep. 2: 160 proteínas do
   **UniProt Swiss-Prot** (`reviewed:true`), 4 famílias × 40 (globinas,
   citocromos P450, quinases, lisozimas), embeddings do **ESM2**
   (`facebook/esm2_t12_35M_UR50D`) recalculados do zero, split
   estratificado 70/30 (semente 42) e regressão logística.
2. **Via + EC** — pras 48 proteínas do teste: números EC anotados na
   entrada revisada do UniProt e vias do **KEGG** via referências
   cruzadas da própria entrada.
3. **Termos GO / localização celular** — concordância dos termos GO de
   componente celular do UniProt dentro de cada família predita.

## Resultados esperados (execução de referência — `resultados_ep3_anotacao.json`)

> **Verificação de reprodução (2026-12-29):** `atencao_cabeca.py` foi
> executado de novo e gerou um `resultados_ep3.json` **idêntico** ao desta
> pasta (matriz da conta à mão e a varredura das 240 cabeças, L12H14 =
> 85,1%). Os CSVs foram recontados: família 47/48 (97,9%), EC 37/48,
> KEGG 24/48, ambos 20/48 e concordância GO-CC 72,3% (34/47) — tudo
> confere com os JSONs.

- **Família:** **97,9% (47/48)** no teste — igual ao Ep. 2, com a conta
  refeita (a base de acessões saiu idêntica à do Ep. 2). Baseline só
  pelo comprimento: 54,2%. Acaso: 25%. Erro único: P00720 (lisozima
  lida como globina). Acurácia recontada do CSV de predições por uma
  segunda implementação — confere.
- **Via + EC:** 37/48 proteínas do teste com número EC anotado; 24/48
  ligadas a pelo menos uma via do KEGG; 20/48 com ambos.
- **GO/localização celular:** 47/48 com termo anotado; concordância do
  termo modal dentro da família predita: lisozimas "extracellular
  region" 10/11 · citocromos P450 "endoplasmic reticulum membrane"
  10/12 · quinases "cytosol" 7/11 · globinas "hemoglobin complex" 7/13
  → **concordância global de 72,3%**.

## Arquivos

| Arquivo | O que é |
|---|---|
| `atencao_cabeca.py` | A conta da atenção, do zero (Parte 1 do episódio) |
| `esm2_anotacao_ep3.py` | O teste de anotação completo (Partes 1–3 acima) |
| `resultados_ep3_anotacao.json` | Todos os números da execução |
| `proteinas.csv` | As 160 proteínas (acessão, família, treino/teste) |
| `predicoes.csv` | Família real × predita das 48 do teste |
| `mapeamento_via_ec_teste.csv` | ECs e vias KEGG por proteína do teste |
| `go_localizacao_teste.csv` | Termos GO de componente celular por proteína |
| `pca_coordenadas.csv` | Coordenadas do mapa de embeddings (PCA) |
| `prep_assets_ep3.py` | Prepara os assets visuais do episódio: prints e o render 3D (matplotlib) da ubiquitina 1UBQ |
| `roteiro-arquiteturas-ep3-v6-FINAL.md` | O roteiro final do episódio publicado (v6) |
| `requirements.txt` | Versões do ambiente |

## Como rodar

```bash
pip install torch transformers scikit-learn matplotlib numpy
python esm2_anotacao_ep3.py
```

## Fontes

- Vaswani, A. et al. (2017) "Attention Is All You Need", arXiv:1706.03762.
- Lin, Z. et al. (2023) *Science* 379:1123–1130. DOI 10.1126/science.ade2574 (ESM2)
- UniProt Consortium (2025) *Nucleic Acids Research* 53(D1):D609–D617.
- Kanehisa, M. & Goto, S. (2000) *Nucleic Acids Research* 28:27–30 (KEGG).
- Gene Ontology Consortium (2023) *Genetics* 224:iyad031.

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
