# 5 erros de quem usa IA em biologia 🧬

Um guia prático da **Databiomics** — Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas.

A IA acerta muito. Mas quando ela erra em biologia, quase sempre erra por um destes 5 motivos — e todos eles dá pra evitar antes de publicar qualquer resultado.

---

## Erro 1 — Correlação espúria: o modelo aprende o fundo, não o sinal

**O caso:** pesquisadores treinaram um classificador para separar fotos de **lobos** e **huskies**. O modelo acertava quase tudo... até alguém perguntar *por quê*. Usando a ferramenta LIME, descobriram que o modelo não olhava pro animal: ele olhava pra **neve**. Todas as fotos de lobo tinham neve ao fundo — então "neve = lobo" virou a regra.

**A lição:** se no seu dado de treino o sinal verdadeiro anda sempre junto de um atalho (fundo da foto, lote do experimento, hospital que coletou a amostra, dia da análise), o modelo aprende o atalho. Ele acerta no treino e desaba no mundo real.

**Como evitar:**
- Pergunte sempre "o que mais diferencia os dois grupos além do que eu quero medir?"
- Use ferramentas de explicação (LIME, SHAP, mapas de atenção) e **olhe** onde o modelo está olhando.
- Teste o modelo em dados coletados em outro contexto (outro lote, outro laboratório, outra estação).

📖 Ribeiro, Singh & Guestrin, *"Why Should I Trust You?"* (KDD 2016) — o estudo original do caso lobo × husky.

---

## Erro 2 — Vazamento de dados (data leakage): o futuro vaza pro passado

**O que é:** alguma informação do conjunto de **teste** (ou do futuro) escapa pro **treino** — e o modelo "acerta" porque, no fundo, já viu a resposta.

**Exemplos clássicos em biologia:**
- Normalizar/padronizar os dados usando **todas** as amostras antes de separar treino e teste.
- Sequências quase idênticas (homólogas) da mesma proteína caindo uma no treino e outra no teste.
- Amostras do **mesmo paciente** nos dois lados da divisão.
- Selecionar genes marcadores usando o dataset inteiro e só depois validar.

**A lição:** vazamento infla qualquer métrica. Um modelo com 99% de acurácia e vazamento vale menos que um com 85% limpo.

**Como evitar:**
- Separe treino/teste **antes** de qualquer pré-processamento que aprenda dos dados.
- Agrupe por paciente, por família de proteínas, por lote — nunca deixe "parentes" dos dois lados.
- Desconfie de resultado bom demais: é o primeiro sintoma de vazamento.

---

## Erro 3 — Avaliar no mesmo dado do treino (sem validação externa)

**O que é:** medir o desempenho do modelo nos mesmos dados que ele usou pra aprender — ou ajustar o modelo dezenas de vezes olhando pro mesmo teste até ele "passar".

**A lição:** isso mede **memorização**, não generalização. Em biologia, onde cada laboratório, população e plataforma gera dados um pouco diferentes, um modelo que só funciona "em casa" não funciona.

**Como evitar:**
- Guarde um conjunto de teste **intocado** até o fim — e use uma vez só.
- Valide em dados de **outra fonte**: outro estudo, outro hospital, outro banco público (GEO, SRA, UniProt).
- Reporte o desempenho na validação externa com o mesmo destaque do resultado principal.

---

## Erro 4 — Viés e desbalanceamento: o modelo só aprende quem aparece mais

**O caso:** num teste famoso, uma IA militar treinada pra detectar soldados camuflados "enxergava", na prática, a **caixa de papelão** que aparecia nas fotos de treino — o objeto mais constante das imagens, não o soldado. A IA aprende o que se repete, não o que importa.

**A lição em biologia:** se 95% das suas amostras são de um grupo (uma população, um tecido, casos negativos), o modelo aprende a chutar sempre a classe majoritária — e pode ignorar justamente os casos raros, que costumam ser os mais importantes (a doença rara, a enzima diferente, a variante nova).

**Como evitar:**
- Confira a distribuição das classes **antes** de treinar — e mostre ela no seu trabalho.
- Use métricas que punem o chute na maioria: precisão, recall, F1, curva PR — não só acurácia.
- Balanceie com amostragem consciente (sem duplicar dado a ponto de vazar — ver Erro 2) e colete mais exemplos das classes raras.

---

## Erro 5 — Métrica bonita no problema errado: não inspecionar os erros

**O que é:** comemorar "95% de acurácia" sem nunca abrir as previsões erradas pra ver **o que** o modelo confundiu — e sem perguntar se a métrica mede o que realmente importa pro problema.

**A lição:** em biologia, os erros raramente são aleatórios: eles se concentram num subgrupo (um tecido, uma faixa etária, uma família de proteínas). Quem não inspeciona os erros publica a média e esconde o problema. E uma métrica pode ser ótima no problema errado — prever "morte" quando o útil era prever "quem responde ao tratamento", por exemplo.

**Como evitar:**
- Abra a matriz de confusão e **leia casos errados um a um**.
- Quebre o desempenho por subgrupo: onde o modelo falha?
- Antes de treinar, escreva em uma frase qual decisão o modelo vai apoiar — e escolha a métrica dessa decisão.

---

## Resumo de bolso ✅

1. **Correlação espúria** — confira se o modelo olha pro sinal, não pro fundo.
2. **Vazamento de dados** — separe treino/teste antes de tudo; nada de parentes dos dois lados.
3. **Sem validação externa** — teste intocado + dados de outra fonte, sempre.
4. **Viés/desbalanceamento** — acurácia sozinha engana; olhe as classes raras.
5. **Métrica no problema errado** — inspecione os erros caso a caso, por subgrupo.

Se você acredita que o Brasil pode fazer ciência de ponta, apoia a gente: segue a Databiomics e a WBPereira, deixa o joinha e compartilha — é assim que essa comunidade cresce. 🧬

**Databiomics** — @databiomicsai · @mattoslmp · databiomics.com
Quer aprender bioinformática e IA na prática? Fica de olho nos cursos e novidades da Databiomics.

📢 Você pode utilizar este conteúdo pedindo autorização antes — e, ao reutilizar ou transformar (repost, cortes, dublagem ou remix), cite o vídeo e o canal de origem: @databiomicsai — Leandro de Mattos Pereira, Databiomics.
