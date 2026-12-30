# Arquiteturas da IA — Ep. 3 v6 — ROTEIRO FINAL (adjudicado)

**Status: APROVADO PRA PRODUÇÃO.** v5 + revisão do ChatGPT Pro adjudicada contra o código (`esm2_anotacao_ep3.py` + CSVs do repo). Registro completo: `files/adjudicacao-arquiteturas-ep3-v5-chatgpt.md`.
**Fluxo (ordem do Leandro):** treinamento primeiro (duas escolas) → mecanismo (atenção) → proteína desconhecida só no final → bancos como complemento.
**Régua técnica:** ESM2 representa · atenção PARTICIPA da construção das representações · classificador (LogisticRegression, ESM2 congelado) prevê a FAMÍLIA · bancos complementam a anotação DEPOIS da predição.
**Números travados:** 97,9% (47/48) · baseline 54,2% · acaso 25% (1 em 4 classes) · 72,3% concordância GO · 37/48 com EC · 24/48 com via KEGG · erro único P00720 (EC 3.2.1.17 no UniProt).
**ESM2:** grafia de síntese "E S M 2" em TODAS as ocorrências (soletração em inglês letra por letra); tela/legendas mantêm "ESM2".

---

# PARTE 1 — COMPLETO (~11–12 min · YouTube + Instagram)

## BLOCO 0 — GANCHO
**C-01.** Quarenta e oito proteínas que o classificador nunca tinha visto no treino — e ele acertou a família de quarenta e sete.
**C-02.** Noventa e sete vírgula nove por cento de acerto. Isso foi o episódio 2 de IA: Os Dois Lados — e ficou uma pergunta no ar.
**C-03.** Como o classificador aprende a reconhecer uma proteína que ele nunca viu no treino?
**C-04.** Não é consulta a banco de dados — se fosse só consultar, não precisava aprender nada. A resposta está no TREINO: hoje a gente abre as duas escolas dessa máquina, depois a peça que o treino ensina a usar — a atenção — e só no fim entra a proteína desconhecida.

## BLOCO 1 — O TREINAMENTO (as duas escolas)
**C-05.** Primeira escola: a do ESM2. Ele leu sequências de aminoácidos de milhões de proteínas — sequência atrás de sequência — sem ninguém dizer a classe de nenhuma delas. `síntese: E S M 2`
**C-06.** O exercício era sempre o mesmo: escondiam alguns aminoácidos da sequência, e ele tinha que adivinhar quais eram. Errando e corrigindo milhões de vezes, ele aprendeu a "língua" das proteínas: que aminoácido aparece perto de qual, em que contexto — e quem combina com quem, mesmo longe na sequência.
**C-07.** Repara no que essa escola NÃO ensinou: ninguém falou de família, de via, de função. O ESM2 saiu dela com um superpoder só: transformar qualquer sequência de aminoácidos de uma proteína num retrato numérico — o embedding: a média dos vetores de cada aminoácido na última camada do modelo. `síntese: E S M 2`
**C-08.** Segunda escola: a do classificador. Aqui entram proteínas cuja classe a gente já conhecia: cento e sessenta proteínas reais, revisadas, do Swiss-Prot — o banco curado do UniProt — separadas nas quatro classes definidas pro experimento: globinas, citocromos P450, quinases e lisozimas, quarenta de cada; o grupo das lisozimas inclui até a alfa-lactalbumina.
**C-09.** Cento e doze delas treinaram o classificador: pra cada uma, ele recebia o embedding — a sequência de aminoácidos da proteína já transformada em números pelo ESM2 — junto com a classe certa. Ele comparava a previsão com a classe certa e ajustava os próprios pesos pra reduzir o erro. E repara: nessa etapa, os pesos do ESM2 ficavam congelados — quem aprendia era só o classificador. `síntese: E S M 2`
**C-10.** É assim que o classificador aprende: foi treinado com sequências de aminoácidos de proteínas cuja classe a gente já conhecia — por isso, quando entra uma sequência nova, ele devolve a classe dela.
**C-11.** E as outras quarenta e oito? Ficaram guardadas, sem treinar nada — o classificador nunca viu nenhuma delas. Guarda essas quarenta e oito: elas são a prova, e voltam no fim do episódio.

## BLOCO 2 — A ESTRUTURA INTEIRA
**C-12.** Antes de abrir a peça de hoje, olha a estrutura INTEIRA do Transformer — peça por peça.
**C-13.** Embaixo, a entrada: a sequência de aminoácidos — cada um vira um vetor inicial; a posição de cada um entra na conta da atenção, girando as consultas e as chaves.
**C-14.** No meio, o bloco que se repete: a atenção, o feed-forward, e os abraços de residual com normalização segurando tudo.
**C-15.** Em cima, a saída do ESM2: cada aminoácido sai como um vetor contextualizado — e a média deles forma o embedding da proteína. Depois, o classificador lê esse embedding e prevê a família; a via, o número EC e a localização celular vêm depois, dos bancos. `síntese: E S M 2`
**C-16.** E o treino dessa máquina foi o da primeira escola: o erro nascia nos aminoácidos escondidos, e os gradientes voltavam, bloco a bloco, ajustando cada peso — é o backpropagation do episódio 2.
**C-17.** Hoje a gente entra na primeira peça desse bloco: a atenção.
_TELA (diagrama): a caixa de saída NÃO diz mais "ANOTAÇÃO" — diz "SAÍDA DO ESM2: vetores contextualizados → EMBEDDING" e, ao lado, "o classificador prevê a FAMÍLIA · os bancos completam a anotação"._

## BLOCO 3 — O MAPA DA SÉRIE
**C-18.** Antes de abrir a peça de hoje, olha o mapa da nossa arquitetura — ele vai crescer com a série, episódio a episódio.
**C-19.** Isto aqui você já viu: no episódio 1, o Transformer inteiro, por fora; no episódio 2, o erro voltando e ensinando a rede — é a faixa do treino, aqui do lado.
**C-20.** Embaixo fica a entrada: a sequência de aminoácidos; no meio do caminho, os vetores contextualizados viram o embedding da proteína; e quem prevê a família é o classificador — a anotação completa, com via, número EC e localização celular, se completa depois, consultando os bancos: foi a tarefa do episódio 2 de IA: Os Dois Lados.
**C-21.** No meio ficam as peças do bloco do Transformer — e hoje acende uma só, com destaque: a ATENÇÃO, a peça deste episódio.
**C-22.** As outras peças estão apagadas de propósito: embeddings e posição, feed-forward, residual e normalização — elas acendem no episódio 4.
**C-23.** E o mapa ainda reserva os próximos: difusão no episódio 5, redes convolucionais no 6 e recorrentes no 7 — a peça de hoje é onde cada posição escolhe em quem prestar atenção.
_TELA (mapa): caixa de saída = "SAÍDA: o EMBEDDING da proteína" + nota "o classificador prevê a família · os bancos completam a anotação"._

## BLOCO 4 — O MECANISMO: a atenção por dentro
**C-24.** Por que ele precisa escolher?
**C-25.** Porque, no ESM2, o Transformer processa todas as posições da sequência em paralelo — diferente das redes recorrentes antigas, que liam uma posição de cada vez. `síntese: E S M 2`
**C-26.** Lendo tudo ao mesmo tempo, cada aminoácido precisa decidir: com tanta gente em volta, quem é importante pra mim?
**C-27.** A resposta cabe em três papéis.
**C-28.** De cada vetor que entra, a rede monta três versões: a consulta — o que eu estou procurando; a chave — o que eu anuncio que eu tenho; e o valor — o que eu entrego pra quem me escolher.
**C-29.** Nos artigos, você lê em inglês: query, key e value.
**C-30.** Q, K e V.
**C-31.** Olha na minha tela: os oito primeiros aminoácidos da lisozima — a mesma proteína do quadro final do episódio 2.
**C-32.** O código monta o Q, o K e o V de cada um, multiplicando a entrada por três matrizes.
**C-33.** Por enquanto, sem treino nenhum: primeiro a gente entende a conta.
**C-34.** Esta é uma cabeça didática, com pesos aleatórios. No fim, a gente vê o que acontece num modelo que já passou por um treinamento de verdade.
**C-35.** Agora, cada consulta mede a afinidade com cada chave: multiplica uma pela outra e soma — o produto escalar.
**C-36.** Número alto, em relação aos outros da mesma linha: o par combina mais.
**C-37.** Número baixo: combina menos.
**C-38.** Oito resíduos contra oito resíduos: sessenta e quatro escores de uma vez, numa matriz só.
**C-39.** E aqui está a fórmula da cabeça de atenção — a única deste episódio: multiplica Q por K transposto, divide pela raiz quadrada de d_k, aplica o softmax — e multiplica o resultado por V.
**C-40.** Por que esse freio?
**C-41.** Com vetores maiores, os escores ficam muito mais espalhados — e o softmax pode concentrar quase todo o peso num par só, com gradientes minúsculos.
**C-42.** Dividindo por raiz de d_k, os escores voltam pra faixa em que o softmax enxerga diferença.
**C-43.** Essa conta é do artigo "Attention Is All You Need", de Ashish Vaswani e colegas, de 2017: na versão base, cada consulta e cada chave têm 64 números — é o d_k — e cada módulo de atenção tem oito cabeças.
**C-44.** O softmax transforma cada linha de escores em porcentagem.
**C-45.** E aqui está ela: a matriz de atenção.
**C-46.** Cada linha é um resíduo olhando; cada coluna, um resíduo sendo olhado; o número é a força do olhar.
**C-47.** Confere a prova comigo: antes do arredondamento que você tá vendo na tela, cada linha soma exatamente um — cem por cento.
**C-48.** E eu recalculei a primeira linha por um segundo caminho, multiplicação por multiplicação, com laços explícitos: bateu.
**C-49.** E multiplicando essa matriz pelos valores, sai a SAÍDA da cabeça: cada posição recebe a mistura dos valores de todo mundo — é isso que segue adiante na rede.
**C-50.** Guarda isso: empilhando essas cabeças, camada sobre camada — com o feed-forward, os residuais e a normalização trabalhando junto — o que sai no fim é o vetor contextualizado de cada posição. A atenção participa da construção de cada um deles. E a média de todos forma o vetor da proteína: é esse vetor que o classificador lê pra prever a família.
**C-51.** Só que repara bem: nesta inicialização aleatória, a matriz saiu relativamente espalhada — o olhar mais forte chega a trinta e um por cento, duas vezes e meia o uniforme.
**C-52.** Ainda não há padrão aprendido nenhum.
**C-53.** Quem cria esse padrão é o treino: o backpropagation calcula os gradientes, o otimizador ajusta os pesos — centenas de milhares de atualizações, como no ESM2. `síntese: E S M 2`
**C-54.** E por que não uma cabeça só?
**C-55.** Uma cabeça já aprende relações.
**C-56.** Mas com várias ao mesmo tempo, cada uma com as próprias matrizes, o Transformer explora padrões diferentes em paralelo: uma pode vigiar quem está perto na sequência; outra, quem combina quimicamente; outra, os motivos que denunciam a família da proteína.
**C-57.** No fim, ele junta todas e mistura o que cada uma viu: no mapa, é esta seta aqui.
**C-58.** Agora olha a arquitetura DELE, do ESM2 — a versão de 35 milhões de parâmetros que a gente usa — no mapa grande: é o mesmo bloco repetido doze vezes — doze camadas empilhadas, uma em cima da outra. `síntese: E S M 2`
**C-59.** Dentro de cada camada, vinte cabeças de atenção olhando ao mesmo tempo: doze camadas vezes vinte cabeças — duzentas e quarenta cabeças no modelo inteiro.
**C-60.** Cada aminoácido viaja pelo modelo como um vetor de 480 números; cada cabeça projeta esse vetor inteiro e dele tira consultas, chaves e valores de 24 números — é o d_k deste modelo.
**C-61.** E é de dentro dessas camadas — com a atenção de cada uma das duzentas e quarenta cabeças participando da construção — que sai o embedding de cada proteína: o vetor que o classificador lê pra prever a família.

## BLOCO 5 — A PROTEÍNA DESCONHECIDA (o teste — SÓ AGORA)
**C-62.** Agora sim: as quarenta e oito guardadas. É o mesmo teste do episódio 2 de IA: Os Dois Lados — refeito do zero pra este episódio, com os embeddings recalculados.
**C-63.** De cada uma, o ESM2 extraiu o embedding: a média dos vetores de cada aminoácido na última camada — um vetor de quatrocentos e oitenta números, construído camada sobre camada, com a atenção participando de cada camada. `síntese: E S M 2`
**C-64.** E o classificador — aquele, treinado com as cento e doze — leu cada retrato e devolveu a classe. Repara: pra tomar essa decisão, ele usou só o embedding — não consultou banco nenhum. As proteínas vieram do Swiss-Prot lá atrás, na montagem do experimento; a decisão, não.

## BLOCO 6 — O RESULTADO: a família
**C-65.** E a anotação de família saiu igual à do episódio 2 — porque a conta foi refeita, não copiada: o classificador acertou a família de quarenta e sete das quarenta e oito proteínas do teste.
**C-66.** Noventa e sete vírgula nove por cento de acerto — contra vinte e cinco por cento, o acerto esperado de quem escolhe ao acaso entre as quatro classes.
**C-67.** E o teste honesto: só pelo tamanho da proteína, sem embedding nenhum, o acerto cai pra cinquenta e quatro vírgula dois por cento.
**C-68.** O erro foi um só: a lisozima P00720, que o classificador leu como globina.
**C-69.** No mapa, cada ponto é uma proteína de verdade: os embeddings do ESM2 já formam agrupamentos por família, antes mesmo de o classificador aprender os rótulos — as cores mostram as classes que a gente já conhecia. `síntese: E S M 2`

## BLOCO 7 — O COMPLEMENTO: via e EC, consultando os bancos
**C-70.** A classe prevista pelo modelo é a família da proteína. Mas a anotação vai muito além da família.
_(C-71 da v5 ELIMINADA por redundância com a nova C-70.)_
**C-72.** Pras mesmas quarenta e oito proteínas do teste, eu abri a entrada revisada de cada uma no UniProt e segui as referências pro KEGG, o banco que reúne mapas de vias e processos biológicos.
**C-73.** Resultado: trinta e sete das quarenta e oito têm anotação EC na própria entrada — algumas com o código parcial, nem todas com o número completo — e vinte e quatro estão ligadas a pelo menos uma via do KEGG.
**C-74.** E um exemplo do episódio 2 de IA: Os Dois Lados, consultado separadamente no KEGG, continua de pé: é a enzima CYP71AV1 — o EC 1.14.14.114 — quem produz o ácido artemisínico, o C20309.
**C-75.** E ela parte do amorpha-4,11-dieno, o C16028 — o produto da outra enzima da cadeia: a amorpha-4,11-diene synthase, de EC 4.2.3.24.
**C-76.** São as enzimas da cadeia da artemisinina, o remédio da malária.
**C-76B (NOVO — beat da P00720).** E lembra da P00720, o erro único do teste? O classificador leu essa lisozima como globina — mas a entrada dela no UniProt já mostrava a atividade de lisozima, com o número EC 3.2.1.17. A máquina errou a classe; o banco já tinha a informação. São duas etapas diferentes.

## BLOCO 8 — O COMPLEMENTO: localização celular / termos GO
**C-77.** E onde cada proteína trabalha?
**C-78.** Isso é a localização celular — os termos de componente celular do Gene Ontology, anotados na entrada do UniProt.
**C-79.** Quarenta e sete das quarenta e oito proteínas do teste têm pelo menos um termo de localização anotado.
**C-80.** A conferência: dentro de cada família que o classificador previu, as proteínas concordam no endereço?
**C-81.** Nas lisozimas, dez de onze são "extracellular region" — região extracelular; nos citocromos P450, dez de doze são "endoplasmic reticulum membrane" — a membrana do retículo endoplasmático.
**C-82.** No conjunto, setenta e dois vírgula três por cento das proteínas com termo anotado carregam o termo de localização mais frequente da sua família predita — uma concordância descritiva, com empates, não a nota de um preditor: a localização anda junto com a família.

## BLOCO 9 — O LIMITE HONESTO
**C-83.** O limite honesto: atenção alta não explica tudo.
**C-84.** A atenção é um mapa de pra onde o modelo olha — quem prevê a família é o classificador, lendo o embedding inteiro. O resto da anotação vem dos bancos.
**C-85.** Por isso este episódio não pede pra você acreditar no mapa bonito: ele mostra o teste — quarenta e oito proteínas que o classificador nunca tinha visto, embeddings recalculados, a conta refeita do zero.
**C-86.** E um limite do próprio desenho: a separação entre treino e teste foi sorteada — nada impede que uma proteína do teste seja parente próxima de uma do treino, e parente a gente reconhece mais fácil.
**C-87.** Mapa bonito não é prova.
**C-88.** Número testado é.

## BLOCO 10 — FECHO + APOIO
**C-89.** Isso foi o episódio 3 — e olha o mapa de novo: a atenção agora fica ACESA, do lado das peças que você já viu.
**C-90.** No episódio 4, acendem as peças que faltam do bloco: embeddings e posição, a rede feed-forward, as conexões residuais e a normalização.
**C-91.** Com elas, o bloco do Transformer fica completo — e o mapa segue crescendo nos episódios 5, 6 e 7.
**C-92.** Se você acredita que o Brasil pode fazer ciência de ponta, apoia a gente: segue a Databiomics e a WBPereira, deixa o joinha e compartilha — é assim que essa comunidade cresce.

**TELA FINAL (completo):** referências (Vaswani et al. 2017 · Lin et al., Science 2023 — ESM2 · UniProt 2025 · Kanehisa & Goto 2000 — KEGG · Gene Ontology Consortium 2023) + rodapé "ESM2 35M · UniProt Swiss-Prot · KEGG · Gene Ontology" + código (github.com/mattoslmp/databiomics-analises) + **bloco SIGA A TRIBO: @databiomicsai · @mattoslmp · @wbpereirabr** — sem QR.

---

# PARTE 2 — CURTO (~2 min · Instagram/TikTok)

**K-01.** Quarenta e oito proteínas que o classificador nunca tinha visto no treino — quarenta e sete acertos de família. Como ele aprendeu a reconhecer uma proteína que nunca viu?
**K-02.** Primeiro, o treino — em duas escolas. Na primeira, o ESM2 leu sequências de aminoácidos de milhões de proteínas, adivinhando os aminoácidos escondidos, sem ninguém dizer a classe de nenhuma: aprendeu a língua das proteínas. `síntese: E S M 2`
**K-03.** Na segunda escola, um classificador treinou com proteínas de classe conhecida: recebia o embedding de cada uma — a média dos vetores de cada aminoácido na última camada — junto com a classe certa, comparava a previsão e ajustava os próprios pesos pra reduzir o erro. Nessa etapa, o ESM2 ficava congelado — quem aprendia era só o classificador. `síntese: E S M 2`
**K-04.** Foram cento e sessenta proteínas reais, revisadas, do Swiss-Prot, nas quatro classes definidas pro experimento: cento e doze treinaram o classificador — e quarenta e oito ficaram guardadas pro teste.
**K-05.** A peça que participa da construção do embedding é a atenção: ela lê a sequência de aminoácidos inteira de uma vez — cada posição monta consultas, chaves e valores, e escolhe em quem prestar atenção.
**K-06.** No ESM2 — a versão de 35 milhões de parâmetros que a gente usa — são doze camadas com vinte cabeças de atenção em cada uma: duzentas e quarenta cabeças, cada uma projetando o vetor inteiro de cada aminoácido. `síntese: E S M 2`
**K-07.** Só agora entra a proteína desconhecida: o ESM2 extrai o embedding dela, e o classificador treinado devolve a família — pra decidir, ele usa só o embedding, sem consultar banco nenhum. `síntese: E S M 2`
**K-08.** Resultado nas quarenta e oito do teste: quarenta e sete acertos — noventa e sete vírgula nove por cento, contra cinquenta e quatro vírgula dois por cento do atalho que usa só o tamanho da proteína.
**K-08B (NOVO — C-86 resumida).** Detalhe honesto: o sorteio que separou treino e teste não impede que uma proteína do teste seja parente próxima de uma do treino — e parente a gente reconhece mais fácil.
**K-09.** E o resto da anotação — a via, o número EC, onde ela trabalha na célula — esse se completa depois da predição, consultando os bancos: UniProt e KEGG.
**K-10.** Mapa bonito não é prova.
**K-11.** Número testado é.
**K-12.** O nome disso é ATENÇÃO: a peça do Transformer que lê a sequência de aminoácidos inteira de uma vez — e participa da construção da representação que o classificador transforma em família.
**K-13.** Se você acredita que o Brasil pode fazer ciência de ponta, apoia a gente: segue a Databiomics e a WBPereira, deixa o joinha e compartilha — é assim que essa comunidade cresce.

**TELA FINAL (curto):** **bloco SIGA A TRIBO: @databiomicsai · @mattoslmp · @wbpereirabr** — sem QR. (Versão técnica completa no YouTube, indicada na legenda.)
