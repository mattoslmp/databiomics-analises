# Checagem da análise do Ep. 4 — GSE19804 (pedido do Leandro, 2026-12-27 22:36)

Pergunta do Leandro: a análise em R do Ep. 4 (GSE19804) foi feita de verdade ou os dados foram inventados? E o ChatGPT Pro confirma que está certa?

## 1. A análise foi REAL — evidência material (verificada em 2026-12-27)

Arquivos da execução, todos em `hidden_files/autoridade-gse19804/`:

- `analise_gse19804.R` — o script executado (idêntico ao entregue via palavra-chave CÓDIGO: `files/codigo-autoridade-ep4-gse19804.R`).
- `analise-run.log` / `analise-log.txt` — log da corrida, com a linha final: `RESUMO_FINAL|DE=1960|UP=591|DOWN=1369|CORTE=FDR<0.05,|logFC|>=1|EGFR_PASSA=TRUE|EGFR_NSONDAS=9|EGFR_BEST_LOGFC=1.091|EGFR_BEST_FDR=4.3e-08`.
- `toptable-limma-pareado.csv` — a tabela completa de resultados do limma (54.675 linhas).
- `plot-volcano.png`, `plot-pca.png`, `plot-heatmap.png` — gráficos gerados pela corrida (são os que aparecem nas cenas do vídeo).

## 2. Recontagem independente a partir do CSV (adjudicação local, 2026-12-27)

Recomputei os números direto da tabela de resultados, sem usar o log:

- Total de linhas do CSV: **54.675** ✔ (bate com a GPL570 e com o roteiro).
- Com o corte declarado (FDR < 0,05 E |logFC| ≥ 1): **DE = 1.960, UP = 591, DOWN = 1.369** ✔ — idêntico ao log, ao número falado no vídeo e ao número na tela.
- Sonda EGFR **201984_s_at**: logFC **1,091**, FDR **4,300×10⁻⁸**, e ela ESTÁ dentro do conjunto DE ✔ — idêntico ao log.
- As outras 8 sondas EGFR conferem uma a uma com o log (201983_s_at 0,963/4,0×10⁻⁷; 224999_at 0,770/5,8×10⁻⁶; etc.) ✔.

**Veredito local: os números do vídeo são exatamente os números da execução. Nada foi inventado nem arredondado pra cima** (o logFC 1,091 e o FDR 4,3e-08 foram reproduzidos da tabela, não estimados).

## 3. Revisão do desenho (leitura do script)

- Download via GEOquery (`getGEO`, GSEMatrix) da série GSE19804, plataforma GPL570 ✔.
- Tipagem das amostras pelos títulos, com trava automática: exatamente 60 tumores e 60 normais, senão o script para (`stopifnot`) ✔.
- Pareamento extraído dos títulos e travado: 60 pacientes únicas, cada uma com exatamente 1 tumor + 1 normal ✔.
- Modelo do limma: `~ paciente + tipo` — bloqueia pela paciente; o coeficiente é tumor − normal da mesma paciente. É o desenho pareado padrão pra este dataset ✔.
- eBayes + topTable completa; FDR = Benjamini-Hochberg (adj.P.Val) ✔.
- Afirmações dos roteiros (vertical e longo) sobre ESTA análise — 54.675 sondas, 120 amostras, pareamento, 1.960 DE com o corte declarado, EGFR entre os sinais de expressão — todas conferem com log + CSV ✔. O roteiro separa explicitamente expressão de mutação ("Expressão não é mutação, são medidas diferentes") ✔.
- Observações menores (não afetam os números): (i) o script não imprime uma checagem explícita de que a matriz da série já está em log2 — na prática, a matriz de série do GSE19804 depositada no GEO já vem em log2 (valores RMA), que é o pressuposto padrão do limma pra series matrix; (ii) no volcano, a linha tracejada horizontal é desenhada no p nominal 0,05 enquanto o corte de DE usa o FDR — detalhe cosmético do gráfico, sem efeito na contagem.

## 4. Revisão do ChatGPT Pro — ✅ CONCLUÍDA (2026-12-27 ~22:37–22:50)

Conversa: https://chatgpt.com/c/6b31bd91-184c-83b0-95df-68221e776918

**Veredito do ChatGPT: APROVADO.** Ele foi além da plausibilidade: baixou a matriz pública original do GEO, recuperou a anotação da GPL570 e **reexecutou a análise independentemente** (R 4.5.0, limma 3.62.2), **reproduzindo exatamente todos os números** do nosso log:

| Parâmetro | Nossa execução | Execução do ChatGPT |
|---|---|---|
| Conjuntos de sondas | 54.675 | 54.675 ✔ |
| Amostras / pacientes | 120 / 60 | 120 / 60 ✔ |
| PC1 / PC2 | 20,0% / 16,4% | 20,0466% / 16,4347% ✔ |
| DE (FDR<0,05 & \|logFC\|≥1) | 1.960 | 1.960 ✔ |
| UP / DOWN | 591 / 1.369 | 591 / 1.369 ✔ |
| Sondas EGFR | 9 | 9 ✔ |
| EGFR melhor sonda (201984_s_at) | logFC 1,091 · FDR 4,3×10⁻⁸ | logFC 1,091054 · FDR 4,300296×10⁻⁸ ✔ |

Desenho pareado (~ paciente + tipo) confirmado como o recomendado pelo manual do limma (§9.4.1); matriz já em log2 (RMA) confirmada numericamente — uso direto no limma correto; "1.960 conjuntos de sondas" (não "genes") confirmado como a formulação certa (61 dos 1.960 sem símbolo gênico).

**Imprecisões menores apontadas (adjudicação):**
1. **Frase do PCA (a única que virou correção):** a reconstrução do PCA mostrou separação clara, mas COM sobreposição (13 tumores dentro do contorno dos normais; 8 normais dentro do contorno dos tumores). A frase original ("o PCA separa: tumor de um lado, normal do outro" / "A biologia separou") superestimava. → **CORRIGIDA** (ver seção 5).
2. Descrição dos títulos das amostras no pacote ("case N"): os títulos reais são "Lung Cancer 2T"/"Lung Normal 2N" — a extração do pareamento pelo número + sufixo T/N é válida e a execução está certa; era só a descrição enviada que estava simplificada. Sem ação.
3. Nuance de FDR: descrever os 1.960 como "conjuntos que atenderam simultaneamente aos dois critérios" — é exatamente o que o vídeo diz ("com FDR < 0,05 e |logFC| ≥ 1"). O método TREAT responderia outra pergunta (705 conjuntos); não invalida os 1.960. Sem ação.

## 5. Conclusão

- **Nenhum erro real** na análise nem nos números — confirmados por TRÊS vias independentes: log da execução, recontagem do CSV (seção 2) e reexecução completa do ChatGPT Pro (seção 4).
- **Única correção aplicada** (aprovada pelo Leandro em 2026-12-27 22:53): a frase do PCA nos dois vídeos do Ep. 4.
  - Saiu (vertical): "Olha a tela: tumor de um lado, normal do outro. O sinal separa sozinho — antes de qualquer teste gene a gene."
  - Saiu (longo): "os tumores se agrupam de um lado, os normais do outro. A biologia separou antes de qualquer teste gene a gene."
  - Entrou (nos dois, condensada no parágrafo original): **"Antes de qualquer teste gene a gene, o PCA já mostra os tumores se separando dos tecidos normais — com alguma sobreposição, mas a tendência é clara."**
  - Regravada só essa frase na Voz 1 do HeyGen (cache das demais sentenças reaproveitado); masters remontados nos mesmos nomes — vertical `files/reel-autoridade-ep4-gse19804-heygen.mp4` (**147,3s**) e longo `files/video-autoridade-ep4-gse19804-longo.mp4` (**339,8s**) — com SRT EN regenerados e o pós-overlay de contexto (83%/1.960/60×60) reaplicado nas janelas novas. QA: ASR dos masters finais confirma a frase nova falada nos dois; varredura pela frase antiga = **zero** em roteiros, ASS, SRTs e áudio. Backup pré-correção em `hidden_files/autoridade-gse19804/backup-pre-correcao-pca/`; log da run em `hidden_files/autoridade-gse19804/run-correcao-pca.log`.
  - Textos de tela dos beats PCA/HEATMAP do vertical atualizados no mesmo sentido ("os tumores se separando dos tecidos normais" / "com alguma sobreposição — a tendência é clara").
