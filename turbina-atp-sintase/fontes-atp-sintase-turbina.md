# Dossiê — "A turbina que gira dentro de você" (ATP sintase)

**Vídeo-mãe da cadeia ATP sintase/mitocôndria** (mapa em `files/mapa-conexoes-leads-atp-sintase.md`): Molde B corporal, slot 11:30, REGRA DO ZOOM (corpo → célula → mitocôndria → rotor). Palavra-chave: **TURBINA**. Este dossiê é também o material entregue no DM-TURBINA (após cadastro no WhatsApp) — e termina com o **slide dos livros** (decisão do Leandro, 29/12: dossiê empurra o próximo degrau da escada; insumo do slide — capas/títulos/onde compra — é pendência registrada no mapa).

**Regra da casa aplicada:** cada afirmação abaixo está amarrada a fonte primária ou referência canônica aberta e conferida nesta sessão (29/12/2026). DOI só entra onde foi verificado — os marcados ⚠️ ficam fora da legenda até a conferência final.

---

## 1. A máquina: o que é a ATP sintase

- A ATP sintase (F₀F₁-ATP sintase, também chamada de **Complexo V**) é a enzima que fabrica quase todo o ATP das células que respiram. Fica **embutida na membrana interna da mitocôndria**, com a cabeça catalítica (F₁) voltada pra matriz. [Watt et al. 2010; Lai et al. 2023]
- **Rotor** (a parte que gira): o **anel c** dentro da membrana + o **eixo central** (subunidade γ, com δ e ε) que sobe pelo meio da cabeça. **Estator** (a parte que fica parada): o hexâmero **α₃β₃** da cabeça + a **haste periférica** que segura a cabeça pra ela não girar junto. [Watt et al. 2010, Fig. 1]
- Tamanho: a cabeça tem ~10 nm de diâmetro; o eixo γ tem raio de ~1 nm. É a máquina que o artigo que a filmou descreveu, **em 1997**, como **o menor motor rotativo conhecido** — no abstract do Noji, o superlativo é da molécula de F1 ("the smallest known"), naquele ano; a narração usa a forma atribuída no passado, não o recorde no presente (adjudicação B4). [Noji et al. 1997]

## 2. O mecanismo: próton vira giro, giro vira ATP

- A respiração bombeia **prótons** pra fora da matriz, pro espaço entre as membranas — eles ficam **represados** de um lado da membrana interna, como água atrás de uma represa (é a força próton-motriz de Mitchell, quimiosmose). O caminho de volta produtivo pra matriz é **por dentro da ATP sintase**. ⚠️ Não dizer "único": há vazamento de prótons e vias como a **UCP1** (tecido adiposo marrom, dissipa como calor) — fora do vídeo, mas a narração/tela não usam "único" nem "só" (adjudicação D2). [Watt et al. 2010]
- Cada próton que atravessa se liga por um instante a uma subunidade c do anel (no glutamato exposto no meio da membrana) e a empurra um passo. O anel gira → o eixo γ gira junto → o eixo, que é **torto/assimétrico**, vai **torcendo** as três subunidades β da cabeça, uma de cada vez. [Watt et al. 2010]
- **Mecanismo de Boyer (binding change):** as três β estão sempre em estados diferentes — uma **recebe** ADP + fosfato, outra **prensa** os dois até virarem ATP, outra **solta** o ATP pronto. A cada **120° de giro**, cada β troca de estado; a cada **volta completa (360°), saem 3 ATP**. Detalhe fino que o dossiê registra: no mecanismo de Boyer, a energia do giro é gasta principalmente pra **soltar** o ATP já formado e grudado na enzima — não pra fazer a ligação química em si. A narração final usa a forma de três sítios ("um recebe ADP e fosfato, outro forma o ATP, outro solta o ATP pronto"), que carrega esse detalhe sem a imagem da "prensa" da v1 (adjudicação D3). [Nobel Prize 1997 — discurso de apresentação e material avançado; Watt et al. 2010]
- A máquina é **reversível**: se a força próton-motriz cair o suficiente e houver ATP disponível, ela pode girar ao contrário, **queimar** ATP e bombear prótons de volta (é nesse sentido reverso que ela foi filmada — ver seção 4). Na mitocôndria, a proteína **IF1** freia essa hidrólise (adjudicação D12).

## 3. OS NÚMEROS TRAVADOS (tela e narração usam só estes, com estes referentes)

| Número | Referente exato | Fonte |
|---|---|---|
| **~100 voltas por segundo** | Velocidade de rotação do eixo central + anel c da ATP sintase **na mitocôndria** ("about 100 times per second"). É ordem de grandeza que varia com a demanda. A estimativa máxima em síntese (Matsuno-Yagi & Hatefi 1988: ~420 ATP/s por complexo, extrapolação de 440, em partículas submitocondriais de coração bovino) equivale a ~150 voltas/s — **equivalência inferida da taxa de ATP, não rotação medida**, e fica fora da narração (adjudicação D11). Na tela: **"umas 100 voltas por segundo"** — nunca um valor exato cravado | Watt et al. 2010 (grupo de John Walker) |
| **3 ATP por volta** | Cada rotação completa de 360° produz exatamente 3 ATP (um por subunidade β) | Watt et al. 2010 |
| **8 prótons por volta** | No **humano e nos vertebrados**, o anel c tem **8 subunidades** — cada uma carrega 1 próton por volta → 8 prótons/volta (2,7 prótons por ATP, dentro da matriz). ⚠️ NÃO é universal: levedura tem 10, cloroplasto de espinafre tem 14 — a narração fala do corpo humano, então 8 está certo **aqui** | Watt et al. 2010 (estrutura do complexo F₁–anel c bovino, PDB 2XND); estrutura humana 8H9S traz as 8 subunidades c |
| **~300 ATP por segundo** | Derivado direto: ~100 voltas/s × 3 ATP/volta, **numa turbina só** ("several hundred ATP per second" por enzima, na literatura) | Derivação dos dois itens acima |
| **50–75 kg de ATP por dia** | Quanto um adulto **fabrica e gasta** por dia, **reciclando** as mesmas moléculas (100–150 mol/dia). É a faixa canônica de ensino; o BioNumbers (Harvard) resume como **≈ o próprio peso corporal por dia**. Ver ressalva na seção 5 | StatPearls — Physiology, Adenosine Triphosphate; BioNumbers (Törnroth-Horsefield & Neutze 2008) |
| **Dezenas de gramas** | O **estoque** de ATP no corpo a qualquer instante. **Âncora da narração: ~50 g** (StatPearls; revisão em *Frontiers* 2021) — a tela mostra "estoque: só ~50 g". As fontes variam (~50–250 g; o teto de 250 g é a estimativa mais fraca do intervalo e **não** manda na redação) → cada molécula é **refeita centenas de vezes por dia** (piso seguro entre as estimativas de renovação, ~200–1.500×/dia; adjudicação O5/D6) | StatPearls; BioNumbers |

## 4. A PROVA FILMADA: Noji 1997 (a história real do vídeo)

- **Noji, Yasuda, Yoshida & Kinosita, Nature 1997** — "Direct observation of the rotation of F1-ATPase" (*Nature* 386:299–302; DOI **10.1038/386299a0** ✔ verificado): colaram um **filamento de actina fluorescente** no eixo γ de uma única enzima, prenderam a cabeça numa lâmina de vidro e **viram o filamento girar no microscópio — mais de 100 voltas seguidas**, sempre no mesmo sentido. Torque medido: mais de 40 pN·nm. Foi a **primeira observação direta da rotação do eixo de uma molécula de F1** (não inflar: o motor flagelar bacteriano já tinha antecedentes experimentais de rotação desde 1974; adjudicação D13). [PubMed 9069291]
- **Yasuda et al., Cell 1998**: com pouco ATP, o giro acontece em **passos discretos de 120°** — um passo por ATP — confirmando o desenho de Boyer. [*Cell* **93**(7):1117–1124; DOI 10.1016/S0092-8674(00)**81456-7** ✔ CrossRef — ⚠️ a v1 deste dossiê trazia "Cell 92:111–117, DOI …81142-3" marcado como verificado: estava **errado** (esse DOI é de Kinosita et al., *Cell* 93(1):21–24, 1998); corrigido na adjudicação D14]
- **Diez et al., Nat Struct Mol Biol 2004**: a prova complementar — rotação da F₀F₁ **movida pelo fluxo de prótons, no sentido da síntese**, medida em enzima reconstituída em lipossomos (fluorescência de molécula única). É a resposta pronta pra quem cobrar a prova em síntese. [DOI 10.1038/nsmb718 ✔ CrossRef — adjudicação D16]
- ⚠️ **Ressalva que o dossiê carrega (e a revisão do ChatGPT deve julgar):** Noji filmou a enzima **no sentido da hidrólise** (queimando ATP, a máquina ao contrário), porque era o sentido observável naquele arranjo. A narração diz "filmaram a turbina girando" — verdade literal; o sentido do giro filmado **não** é afirmado em nenhum ponto do roteiro.

## 5. O número do peso — redação travada

- A frase popular "você produz o seu próprio peso em ATP por dia" é **ordem de grandeza correta e canônica** (BioNumbers: ~1 peso corporal/dia; StatPearls: 100–150 mol ≈ 51–76 kg/dia).
- Ressalva honesta registrada: em repouso estrito, descontando vazamento de prótons e ineficiências, estimativas conservadoras dão menos (35–47 kg num dia de 2.000 kcal). Por isso a redação travada é: **"todo dia, seu corpo fabrica e gasta o seu próprio peso em ATP — entre 50 e 75 quilos"**, sempre com a palavra **recicla/refaz** por perto: não é ATP novo do nada, é a **mesma molécula** refeita de ADP + fosfato, centenas de vezes por dia.
- ❌ Nunca dizer "você produz 70 kg de ATP" como valor único, nem somar isso a peso de comida ou gordura.

## 6. A estrutura real (o que a produção renderiza)

- **PDB 8H9S — "Human ATP synthase state 1 (combined)"**: a ATP sintase **humana inteira**, por crio-microscopia eletrônica, resolução **2,53 Å** (Lai et al., *Molecular Cell* 2023; EMDB EMD-34580). É a mesma estrutura usada no filme da Animiotics. O artigo traz os **três estados rotacionais** principais da enzima — a produção pode usar as entradas-irmãs de estados diferentes pra montar os passos de 120° com estruturas reais. [RCSB/PDBe — verificado nesta sessão]
- Apoio clássico: **PDB 2XND** — complexo F₁–anel c8 bovino (Watt et al. 2010), a estrutura que provou o anel de 8.
- Regra visual: o render gira o **rotor** (anel c + eixo γ/δ/ε) contra o **estator** parado (α₃β₃ + haste periférica). A rotação contínua é **ilustração construída a partir da estrutura real**; o movimento em si é fato medido (seções 3–4). Disclaimer fato × ilustração vai na legenda.
- 📌 Ponte pro vídeo 2 da cadeia (NÃO entra neste vídeo): já existe estrutura da ATP sintase humana **com a bedaquilina ligada** (PDB 8KI3) — guarda pro dossiê do TRAVA.

## 7. As pontes (roteiro usa as duas, curtas)

- **Cinesina (ponte de 3s no fecho):** a cinesina do vídeo já publicado ("Você já viu uma proteína caminhar?") **anda gastando ATP — 1 ATP por passo** de 8 nm. A frase-ponte: *"a cinesina anda gastando o ATP que esta turbina fabrica"*. Uma fabrica, a outra gasta. [Schnitzer & Block, *Nature* 1997 — ⚠️ DOI a conferir na produção; o fato "1 ATP por passo" é também o que o próprio reel da turbina da Animiotics mostra no corte final]
- **Metade de Você (ponte de 3s no zoom):** a mitocôndria é uma **ex-bactéria** (endossimbiose) que vive dentro das nossas células há ~1,5–2 bilhões de anos. 🔹 **Atualizado na v2 (29/12):** a narração agora EXPLICA o como (englobou, não digeriu, ficou, virou — seção 10 deste dossiê) e diz "há cerca de dois bilhões de anos", sem cravar data exata (v3, adjudicação B2: "cerca de" cobre a faixa; "quase" puxava a data pra baixo dela).

## 8. O que NÃO afirmar neste vídeo

- ❌ Nada de **suplemento, energia, cansaço, disposição** ou promessa de saúde — este vídeo é a máquina; longevidade é o vídeo 3 da cadeia, com dossiê próprio e guardrail fato × promessa.
- ❌ Não dizer que Noji filmou a **síntese** (filmou a hidrólise; máquina reversível).
- ❌ Não cravar "100 voltas por segundo" como constante — é **~100**, varia com a demanda da célula.
- ❌ Não usar o custo total de **3,7 prótons por ATP** (que soma o transporte pra fora da mitocôndria) — na tela é **8 prótons por volta / 3 ATP por volta**, que é o que a estrutura mostra.
- ❌ Não narrar **sentido do giro** (horário/anti-horário) — depende do ponto de vista e do sentido (síntese × hidrólise); fora da narração.
- ❌ Não dizer que o corpo "guarda" quilos de ATP — o estoque é de **dezenas de gramas**; os 50–75 kg são **giro** (fabricado e gasto), não estoque.

## 9. 🔹 "QUASE TODOS OS TIPOS DE CÉLULA" — a redação travada da v3 (correção do Leandro, 29/12 + adjudicação B1 da revisão do ChatGPT)

- A v1 dizia "dentro de você, uma turbina está girando" e a v0 chegou a dizer "dentro de cada célula sua". **"Cada célula" está ERRADO**: as **hemácias maduras** (glóbulos vermelhos) **não têm mitocôndria** — na maturação, a célula vermelha perde o núcleo e as organelas, incluindo as mitocôndrias (removidas por mitofagia, via proteína NIX/BNIP3L). Sem mitocôndria, sem ATP sintase: a hemácia vive de glicólise anaeróbica e não consome o oxigênio que carrega. [OpenStax, *Anatomy and Physiology* 2e, §18.3; Sandoval et al. 2008]
- 🔴 **A distinção que decide a redação: CONTAGEM × TIPOS** (apontada pelo ChatGPT na revisão da v2 e CONFIRMADA na fonte primária — adjudicação B1, `files/adjudicacao-turbina-v2-chatgpt.md`):
  - **Em CONTAGEM, "quase todas as células" é FALSO.** Sender, Fuchs & Milo 2016 (*Cell*) contam ≈ **3,0 × 10¹³** células humanas no corpo de referência, das quais ≈ **2,5 × 10¹³ são hemácias — 84% do total** (o texto suplementar do artigo registra: *"RBCs account for 84% of the total host cells"*). Ou seja: contando célula por célula, a imensa maioria das nossas células **não tem** mitocôndria nem turbina. A forma "em quase todas as suas células", travada na v2, estava errada — corrigida na v3.
  - **Em TIPOS, a frase é verdadeira:** quase todos os **tipos** de célula do corpo têm mitocôndrias. As exceções são poucas e específicas: a **hemácia madura** e as **fibras do cristalino** do olho (que também perdem as organelas na maturação). Plaquetas, ao contrário, **têm** mitocôndrias — não usar plaqueta como exceção.
- ✅ **Forma travada na narração (v3, Beats 1 e 7): "em quase todos os tipos de célula"** — verdadeira nos dois sentidos que importam (tipos) e imune à objeção da contagem.
- ❌ Nunca usar neste tema: "todas as células", "cada célula" **nem "quase todas as (suas) células"** (esta última é falsa em contagem — 84% são hemácias).

## 10. 🔹 COMO a bactéria virou mitocôndria — endossimbiose (correção do Leandro, 29/12)

- A v1 dizia só "a ancestral dela era uma bactéria". A v2 **explica o como** em 2 frases no Beat 2; a v3 mantém o como e ajusta a data (B2): *"Há cerca de dois bilhões de anos, uma célula ancestral englobou uma bactéria — e não digeriu: ela ficou, e virou a mitocôndria."*
- **O fato (teoria endossimbiótica, consenso):** a mitocôndria descende de uma **alfa-proteobactéria** de vida livre que foi **englobada por uma célula hospedeira** (uma arquea, parente das Asgard) e **não foi digerida** — ficou vivendo dentro dela. Com o tempo, os dois lados ficaram dependentes um do outro: a bactéria perdeu quase todos os genes (a maioria transferida pro núcleo da hospedeira — transferência endossimbiótica de genes) e virou organela. [Margulis 1967; Roger, Muñoz-Gómez & Kamikawa 2017]
- **Quando:** ~**1,5–2 bilhões de anos** atrás, na origem dos eucariotos. A narração usa **"há cerca de dois bilhões de anos"** — cobre a faixa, sem cravar valor único. ❌ Não cravar "1,5 bilhão" nem "2 bilhões" como data exata; ❌ não voltar a "quase dois bilhões" (puxa a data pra baixo da faixa).
- **As provas que sustentam (registro do dossiê; o Ep. 3 do arco — mitogenomas — vai usá-las):** a mitocôndria tem **DNA próprio, circular** como o de bactéria (no humano: 37 genes — é o **mitogenoma**); tem **dupla membrana** (a interna é a antiga membrana da bactéria); **divide-se por fissão**, como bactéria; e seus ribossomos são do tipo bacteriano (70S).
- **Ponte pro arco:** é esse DNA próprio que faz da mitocôndria uma **testemunha da evolução** (Ep. 3): o mitogenoma é herdado quase só da mãe e muda num ritmo que permite reconstruir linhagens — a "questão dos mitogenomas" que o Leandro anunciou no fecho do Ep. 1.

## FONTES (verificadas nesta sessão)

1. Watt IN, Montgomery MG, Runswick MJ, Leslie AGW, Walker JE. Bioenergetic cost of making an adenosine triphosphate molecule in animal mitochondria. *PNAS* 107:16823–16827 (2010). DOI 10.1073/pnas.1011099107 ✔ (rotação ~100×/s; 3 ATP/volta; anel c8; 2,7 H⁺/ATP)
2. Noji H, Yasuda R, Yoshida M, Kinosita K Jr. Direct observation of the rotation of F1-ATPase. *Nature* 386:299–302 (1997). DOI 10.1038/386299a0 ✔ (a rotação filmada; >100 voltas; "menor motor rotativo conhecido")
3. Yasuda R, Noji H, Kinosita K Jr, Yoshida M. F1-ATPase is a highly efficient molecular motor that rotates with discrete 120° steps. *Cell* **93**(7):1117–1124 (1998). DOI 10.1016/S0092-8674(00)81456-7 ✔ CrossRef (corrigido na adjudicação D14 — a citação anterior, "Cell 92:111–117 / DOI …81142-3", estava errada; esse DOI é de Kinosita et al., *Cell* 93(1):21–24, 1998)
4. Lai Y et al. Structure of the human ATP synthase. *Molecular Cell* 83:2137–2147 (2023). DOI 10.1016/j.molcel.2023.04.029 ✔ CrossRef. Estrutura: PDB **8H9S** (crio-EM, 2,53 Å; EMDB EMD-34580) ✔ via RCSB/PDBe
5. Nobel Prize in Chemistry 1997 — Paul D. Boyer e John E. Walker, "pela elucidação do mecanismo enzimático por trás da síntese de ATP" (a outra metade, Jens C. Skou, foi pela bomba de sódio e potássio — **não** misturar: o Nobel "da turbina" é Boyer + Walker). O discurso oficial usa a analogia da roda d'água: o fluxo de prótons é a cachoeira, e cada volta da roda "cunha três moedas" de ATP. [nobelprize.org ✔]
6. Dunn J, Grider MH. Physiology, Adenosine Triphosphate. *StatPearls* (atualizado) — turnover de 100–150 mol/dia ≈ 51–76 kg/dia; estoque de dezenas de gramas.
7. Törnroth-Horsefield S, Neutze R. *PNAS* 105:19565–19566 (2008). DOI 10.1073/pnas.0810654106 ✔ CrossRef — via BioNumbers (Harvard): turnover diário de ATP ≈ um peso corporal por dia.
8. Schnitzer MJ, Block SM. Kinesin hydrolyses one ATP per 8-nm step. *Nature* 388:386–390 (1997). DOI 10.1038/41111 ✔ CrossRef (ponte da cinesina).
9. Diez M et al. Proton-powered subunit rotation in single membrane-bound F0F1-ATP synthase. *Nature Structural & Molecular Biology* 11:135–141 (2004). DOI 10.1038/nsmb718 ✔ CrossRef (rotação medida no sentido da síntese — referência complementar da seção 4).
10. 🔹 OpenStax. *Anatomy and Physiology* 2e, seção 18.3 (Erythrocytes) — hemácias maduras de mamíferos **sem núcleo e sem mitocôndrias**; ATP só por glicólise anaeróbica. Livro-texto aberto (fato conferido em busca nesta sessão, 29/12). Base da seção 9.
11. 🔹 Sandoval H et al. Essential role for Nix in autophagic maturation of erythroid cells. *Nature* 454:232–235 (2008) — a remoção das mitocôndrias na maturação da hemácia depende de NIX (mitofagia). ⚠️ DOI a conferir na produção antes de entrar em legenda (o fato está confirmado; o DOI não foi verificado nesta sessão).
12. 🔹 Margulis L (como Lynn Sagan). On the origin of mitosing cells. *Journal of Theoretical Biology* 14:225–274 (1967) — a formulação clássica da teoria endossimbiótica. Base da seção 10.
13. 🔹 Roger AJ, Muñoz-Gómez SA, Kamikawa R. The Origin and Diversification of Mitochondria. *Current Biology* 27(21):R1177–R1192 (2017) — revisão de consenso: ancestral alfa-proteobacteriano, hospedeira arquea, evento há ~1,5–2 bilhões de anos, transferência de genes pro núcleo. ⚠️ DOI a conferir na produção antes de entrar em legenda (o fato está confirmado; o DOI não foi verificado nesta sessão).
14. 🔹 Sender R, Fuchs S, Milo R. Revised Estimates for the Number of Human and Bacterial Cells in the Body. *Cell* 164(3):337–340 (2016). DOI 10.1016/j.cell.2016.01.013 ✔ verificado nesta sessão (29/12, na adjudicação B1) — células humanas ≈ 3,0 × 10¹³; hemácias ≈ 2,5 × 10¹³ = **84% do total em número** ("RBCs account for 84% of the total host cells", texto suplementar do artigo). Base da distinção contagem × tipos da seção 9.

---

## DM-TURBINA (registrar no job antes de publicar)

**DM-TURBINA** → entrega este dossiê (versão pública, sem as seções internas de produção) + **slide dos livros** no fim + convite pra seguir e pro próximo vídeo da cadeia (o remédio que TRAVA a turbina). Cadastro prévio no WhatsApp, padrão da casa.
