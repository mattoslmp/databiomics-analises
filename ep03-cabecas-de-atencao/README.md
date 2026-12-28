# Arquiteturas da IA — Ep. 3: Cabeças de atenção

Código completo do Episódio 3 da série **Arquiteturas da IA**
(Databiomics): como uma cabeça de atenção funciona — a conta do zero e o
que as 240 cabeças do ESM2 realmente "olham" numa proteína.

## O que o programa faz

**Parte 1 — A conta do zero.** Implementa a atenção escalada
(QKᵀ/√dₖ → softmax → A·V) na mão, sem biblioteca de IA, sobre o fragmento
real `KVFGRCEL` (da lisozima), com dₖ = 8 — cada número da matriz pode ser
conferido com lápis e papel.

**Parte 2 — Atenção de verdade no ESM2.** Roda o modelo de linguagem de
proteínas **ESM2 t12** (12 camadas × 20 cabeças = 240 cabeças) em 20
estruturas reais do PDB e mede, cabeça por cabeça, quanto da atenção
forte cai em pares de resíduos que **se tocam no espaço 3D** (contato
Cβ–Cβ ≤ 8 Å, |i−j| ≥ 6, limiar α > 0,3) — adaptação declarada do método
de Vig et al. (ICLR 2021).

## Resultados (execução — `resultados_ep3.json`)

- Universo: 86.150 pares de resíduos; 3.195 contatos reais → fundo de
  apenas **3,71%**.
- Melhor cabeça: **camada 12, cabeça 14 — 85,1%** dos seus arcos fortes
  (217 de 255) caem em contatos 3D: **22,9× o fundo**.
- Arco de contato mais forte: ubiquitina (1UBQ) V26→L43, camada 5 cabeça
  7, peso 1,00 a 7,01 Å.

## Arquivos

| Arquivo | O que é |
|---|---|
| `atencao_cabeca.py` | O programa completo (Partes 1 e 2) |
| `resultados_ep3.json` | Todos os números da execução |

## Como rodar

```bash
pip install torch transformers numpy
python atencao_cabeca.py
```

## Fontes

- Vaswani, A. et al. (2017) "Attention Is All You Need", NeurIPS 2017.
- Lin, Z. et al. (2023) *Science* 379:1123–1130. DOI 10.1126/science.ade2574 (ESM2)
- Vig, J. et al. (2021) "BERTology Meets Biology", ICLR 2021 (método adaptado)

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
