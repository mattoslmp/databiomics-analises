# Dossiê de fontes — "A proteína de duas caras que o AlphaFold não consegue desenhar" (XCL1/linfotactina)

**Tema:** XCL1 (linfotactina), a proteína metamórfica — uma sequência, duas dobras, duas funções — e o ponto cego dos preditores de estrutura única.
**Linha:** "mistérios que a IA ainda não resolveu" (continuação do vídeo "O que o AlphaFold NÃO resolveu" — 699 views, 10 saves; aquele vídeo tratou de binding/especificidade; este trata de outro desafio, sem repetir conteúdo).
**Status:** dossiê verificado em fontes primárias em 2026-12-29. Estruturas reais baixadas (seção 4). Roteiro em `files/roteiro-proteina-duas-caras-xcl1.md`.

---

## 1. A protagonista: XCL1 / linfotactina

- **O que é:** uma quimiocina (mensageira do sistema imune) da classe C — a única classe com um único membro clássico, XCL1 (há o parálogo XCL2). Nome sistemático: XCL1; nome clássico: linfotactina (Ltn).
- **Tamanho:** 93 aminoácidos (forma madura; o precursor tem 114 aa). É pequena.
- **Quem produz:** células T ativadas (principalmente CD8+) e células NK (natural killer). Fontes: Guzzo et al. 2013 (PLoS Pathogens) — "produced primarily by activated CD8+ T cells"; Böttcher et al. 2018 (Cell) — células NK produzem XCL1 e recrutam cDC1 em tumores.
- **Por que ela é especial:** falta nela uma das pontes dissulfeto conservadas em todas as outras quimiocinas — é parte do que permite a troca de dobra (Syed et al. 2025, Protein Science).

## 2. As duas formas × os dois trabalhos (fonte-mãe: Tuinstra et al. 2008, PNAS)

| | Forma 1 — dobra de quimiocina (Ltn10) | Forma 2 — dobra alternativa (Ltn40) |
|---|---|---|
| **Arquitetura** | Monômero: folha-beta de 3 fitas + hélice alfa no final (a dobra canônica das quimiocinas) | Dímero: só folhas-beta (4 fitas), sanduíche de duas subunidades — **sem semelhança com nenhuma outra proteína conhecida** à época |
| **Estrutura experimental** | **PDB 1J9O** (RMN, 2001) | **PDB 2JP1** (RMN, 2008) |
| **O que faz** | Liga e ativa o receptor **XCR1** das células dendríticas cDC1 (as especialistas em **apresentação cruzada**: mostram o invasor pras células T CD8) | Liga com alta afinidade em **glicosaminoglicanos (GAGs)** — os açúcares da superfície das células e da matriz — ajudando a formar o gradiente que guia as células |
| **O que NÃO faz** | Não liga em heparina/GAGs **com alta afinidade** (liga fraco — ver nota abaixo) | Não ativa o XCR1 |
| **Extras documentados** | Mata o fungo *Candida albicans* (mecanismo diferente do da forma 2) | **Atividade antimicrobiana** por ruptura de membrana; **inibe o HIV-1** in vitro (liga na gp120 e bloqueia a entrada do vírus — Guzzo et al. 2013) |

- ⚠️ **Correção da adjudicação (2026-12-29):** a atividade antimicrobiana **NÃO é exclusiva da forma 2**. Dishman, He, Volkman & Huppler 2021 (*Pathogens* 10:762, DOI 10.3390/pathogens10060762) usaram variantes travadas nas duas dobras (CC3 = forma de quimiocina; CC5 = forma alternativa) e mostraram que **as duas matam *Candida albicans*, por mecanismos diferentes** — a forma alternativa por ruptura de membrana; a forma de quimiocina, não. (A morte de *E. coli* por ruptura de membrana era atribuída à forma alternativa.) Por isso a narração final NÃO atribui "ataca micróbios" à forma 2 — a história antimicrobiana fica arquivada como episódio próprio.
- ⚠️ **Heparina — nuance:** o resumo de Tuinstra 2008 diz que a forma de quimiocina "fails to bind heparin" (no ensaio deles), mas Volkman, Liu & Peterson 2009 (*Methods in Enzymology* 461:51–70) registram que a espécie Ltn10 "binds heparin with **low but detectable affinity**", enquanto o dímero Ltn40 liga forte. A afirmação "~15× mais forte" citada na revisão do ChatGPT **não foi confirmada em fonte primária** — NÃO usar o número.

- Cada forma tem **só uma** das duas propriedades essenciais pra atividade in vivo — o equilíbrio entre elas provavelmente é essencial pra função biológica (Tuinstra et al. 2008, resumo).
- Contexto humano: o eixo XCL1→XCR1 recruta as células dendríticas cDC1 pros tecidos/tumores, e assinaturas de NK + cDC1 se associam a maior sobrevida de pacientes com câncer (Böttcher et al. 2018, Cell).

## 3. A mudança de forma em si — e o que inclina a balança

**O que significa "trocar de dobra" (linguagem do roteiro, fiel à fonte):** a mesma cadeia de 93 aminoácidos se desmonta de uma arquitetura e se remonta em outra completamente diferente. A interconversão **substitui todas as interações de longa distância** que estabilizam a dobra de quimiocina por um **conjunto inteiramente novo de contatos** terciários e quaternários (Tuinstra et al. 2008, resumo). Não é um ajuste: é outra construção com as mesmas peças.

**Detalhes estruturais verificados no texto integral de Tuinstra et al. 2008 (adjudicação 2026-12-29):**
- A forma de quimiocina tem **UMA hélice alfa** (C-terminal, resíduos 54–68) e uma **folha-beta de 3 fitas**. Na troca: a hélice se desfaz; forma-se uma **nova fita β0 (resíduos 11–14)** e a folha se reorganiza em **4 fitas** no dímero. (A v1 do roteiro dizia "as hélices se desfazem" e "uma folha-beta nasce do zero" — os dois errados.)
- **Val15 e Ala49:** "pack together in the Ltn10 hydrophobic core but are **separated by 18 Å in Ltn40**" (texto e legenda da **Fig. 3A** de Tuinstra 2008) — viraram os marcadores coloridos do morphing no roteiro final.
- **A exceção que fica:** "except for the **disulfide connecting Cys11 and Cys48**, virtually all Ltn10 tertiary interactions are replaced with different tertiary and quaternary contacts in Ltn40" (Tuinstra 2008, verbatim). Conferido nos arquivos locais: **SSBOND Cys11–Cys48 consta nos DOIS PDBs** (1J9O e 2JP1). A narração final diz "quase todos os contatos mudam; um só grampo não solta".
- **Intermediário real (2026):** Nandi & Sekhar, *PNAS* 2026;123(43):e2620010123 (DOI 10.1073/pnas.2620010123 · PMID 42905563) — por CEST/dispersão de relaxação de RMN, resolveram a estrutura de um **intermediário quimérico** esparsamente povoado da troca da linfotactina (estrutura secundária/terciária de uma dobra + montagem quaternária da outra); travar a proteína numa conformação só aboliu o acesso a esse estado. **Confirmado nesta adjudicação** — arquivado como possível episódio próprio; fora da narração desta versão.

**O equilíbrio (só o que a literatura sustenta):**
- Em **condições fisiológicas (37 °C, 150 mM de NaCl)**, as duas formas estão **igualmente povoadas (~50/50)** e se interconvertem (Tuinstra et al. 2008).
- **Temperatura e sal inclinam a balança:** a forma alternativa é estabilizada **acima de 40 °C em 0 mM de NaCl**; a dobra de quimiocina domina a **10 °C e 200 mM de NaCl** (Tuinstra et al. 2008, via Syed et al. 2025).
- **Parceiros de ligação também deslocam o equilíbrio** (Syed et al. 2025).
- **Velocidade:** a troca leva **< 1 segundo** (Syed et al. 2025, citando Dishman & Volkman 2018). Nuance registrada: no artigo de 2008, a troca é descrita como lenta na escala de tempo do RMN (milissegundos) — as duas descrições são compatíveis; a narração usa "< 1 segundo" com lastro na revisão de 2025.
- **Origem evolutiva (cor, opcional):** a capacidade de trocar de dobra surgiu há ~150 milhões de anos; o ancestral reconstruído era quase só dobra de quimiocina (92/8), e a XCL1 moderna equilibrou em ~50/50 (Dishman et al. 2021, via Protein Journal 2023).

## 4. As estruturas reais — PDB conferido no registro oficial e arquivos BAIXADOS ✅

Pedido do Leandro ("você consegue as estruturas reais dela?") — **sim, e já estão em mãos**:

| PDB | O que é | Método | Artigo | Arquivo local |
|---|---|---|---|---|
| **1J9O** | Forma canônica de quimiocina da linfotactina humana (monômero, 93 resíduos) | **RMN em solução** (sem "resolução" — RMN se reporta por ensemble/RMSD: backbone 0,46 ± 0,11 Å) | Kuloglu, McCaslin, Kitabwalla, Pauza, Markley & **Volkman**, *Biochemistry* 2001;40:12486–12496. DOI 10.1021/bi011106p · PMID 11601972 | `hidden_files/xcl1/pdb/1J9O.pdb` (133.164 bytes · MD5 07434d858fed26e057a5ff7aa6d1f04c) |
| **2JP1** | Forma alternativa da XCL1/linfotactina (dímero de folhas-beta, cadeias A+B) | **RMN em solução** (ensemble de 20 modelos) | **Tuinstra**, Peterson, Kutlesa, Elgin, Kron & **Volkman**, *PNAS* 2008;105:5057–5062. DOI 10.1073/pnas.0709518105 · PMID 18364395 | `hidden_files/xcl1/pdb/2JP1.pdb` (3.143.610 bytes · MD5 6cdba8b7babc87d51eb512d7801823eb) |

- Conferência feita nas páginas oficiais do RCSB PDB em 2026-12-29: títulos, autores, organismos (Homo sapiens) e métodos batem com as duas formas da linfotactina humana. **Nenhuma correção de código foi necessária.**
- Nota preventiva: um artigo de 2023 (Protein Journal) cita "1J8I" pra dobra de quimiocina; o registro oficial da estrutura-solução da linfotactina humana do grupo Volkman é o **1J9O** (Kuloglu et al. 2001) — é ele que a produção deve usar.
- **Uso no vídeo:** o beat da transformação faz **morphing entre os renders reais do 1J9O e do 2JP1**. O morphing é uma interpolação visual entre os dois estados reais — **não** é a trajetória física filmada da troca (ver seção 8, item de precisão).

## 5. O limite do AlphaFold (o ponto cego, documentado)

- O AlphaFold devolve **uma** estrutura por sequência. Proteínas metamórficas/de troca de dobra são um ponto cego documentado:
  - **Chakravarty & Porter 2022** (*Protein Science* 31:e4353, "AlphaFold2 fails to predict protein fold switching"): **94% das predições do AF2 capturaram uma das conformações experimentais, mas não a outra** — e mesmo assim com confiança moderada-alta em 74% dos resíduos de troca. Os autores concluem que o AF2 busca **um confôrmero mais provável** por reconhecimento de padrões, em vez de modelar o conjunto de estados. **Detalhamento verificado na adjudicação (2026-12-29):** o benchmark testou **98 proteínas** de duas dobras; **93** tinham as duas estruturas resolvidas (pares analisados em profundidade); **5 modelos** gerados por caso; em **75 das 93** sequências, os 5 modelos ficaram mais parecidos com a MESMA dobra (Fold1). O referente correto dos 94% é **das previsões**, não "das proteínas" — a tela do roteiro final foi corrigida pra isso.
  - **Chakravarty et al. 2024** (*Nature Communications* 15:7296, "AlphaFold predictions of fold-switched conformations are driven by structure memorization", DOI 10.1038/s41467-024-51801-z) — **NOVO, confirmado na adjudicação:** com >280 mil modelos de várias implementações de AF2/AF3, o acerto em amostrar as duas conformações foi de só **35%** (e 1 de 7 fora do treino). Pra XCL1 (Fig. 5): **AF2 e AF2-Multimer recuperaram a estrutura dimérica a partir da sequência (Fig. 5c)** — mas o teste com 0 reciclagens indica **memorização** da estrutura de treino, não inferência por coevolução; o **AF3 errou o dímero**, prevendo uma estrutura com troca de domínios nunca observada experimentalmente (>16 Å da real). Consequência pro roteiro: o título absoluto "o AlphaFold não consegue desenhar" caiu; a previsão **padrão** (AFDB) segue mostrando uma forma só, e a segunda só aparece forçando o modelo — porque ele a decorou.
  - **Schafer & Porter 2023** (*Nature Communications* 14:5478): o AF2 prediz uma conformação só pra **92% das proteínas de dobra dupla conhecidas**; a coevolução das duas dobras aparece em **56/56** proteínas de troca de dobra de famílias distintas (as duas formas são selecionadas pela evolução, não são acidente).
  - **Chakravarty, Lee & Porter 2025** (*Current Opinion in Structural Biology* 90:102973): revisão dos três pontos cegos que as conformações alternativas revelam.
- **Pra XCL1 especificamente:** o AF2 prediz a XCL1 na **dobra de quimiocina** (α+β conservada da família) — a forma alternativa não aparece (Protein Journal 2023, estudo termodinâmico da linfotactina). A entrada oficial existe: **AlphaFold DB P47992** (alphafold.ebi.ac.uk/entry/P47992).
- **Termo:** "proteínas metamórficas" foi cunhado por **Murzin (2008)** a partir da XCL1 — ela foi a primeira a quebrar o paradigma "uma sequência, uma dobra" e criar a categoria (Syed et al. 2025).

## 6. A galeria das cinco (nome + FUNÇÃO — fichas verificadas)

### 6.1 XCL1 / linfotactina — a mensageira do sistema imune (protagonista)
Ver seções 1–5. Função em uma linha: **mensageira do sistema imune — chama as células dendríticas e se ancora nos açúcares das células; cada forma faz um dos dois trabalhos.**

### 6.2 RfaH — controla a leitura de genes na bactéria (e troca de profissão)
- **Organismo/contexto:** bactéria *Escherichia coli*; fator de transcrição da família NusG que atua em operons específicos (genes de componentes de superfície/virulência).
- **A troca:** quem troca é o **domínio C-terminal (a "cauda")**, não a proteína inteira. Na forma de **hélices (hairpin alfa)**, a cauda fica colada no domínio N-terminal e **esconde** o sítio de ligação à RNA polimerase (proteína "em silêncio"). Quando a RfaH encontra seu alvo no DNA (a sequência *ops*), a cauda se solta e **se redobra inteira num barril beta** — idêntico ao da proteína-irmã NusG.
- **O que cada forma faz:** forma alfa = trava/autoinibição (a proteína espera desligada). Forma barril-beta = liga na **proteína S10 do ribossomo** e recruta o ribossomo pro RNA mensageiro — a mesma proteína **vira de fator de transcrição em fator de tradução**, acoplando a leitura do gene à fabricação da proteína.
- **Fonte:** Burmann, Knauer, Sevostyanova, Schweimer, Mooney, Landick, Artsimovitch & Rösch, *Cell* 2012;150:291–303. DOI 10.1016/j.cell.2012.05.042 · PMID 22817892. Estruturas: PDB 2OUG (forma alfa, proteína completa) e 2LCL (cauda em barril beta).

### 6.3 KaiB — marca o ritmo do relógio biológico
- **Organismo/contexto:** cianobactérias (ex.: *Synechococcus elongatus*); uma das três proteínas (KaiA, KaiB, KaiC) do relógio circadiano mais simples conhecido — funciona até num tubo de ensaio.
- **A troca:** a KaiB alterna entre a **forma de repouso (ground state)** e uma **forma rara trocada** (com parentesco de dobra com a tiorredoxina). A transição é **rara e lenta de propósito**: esse atraso é o que casa o período do oscilador com a rotação da Terra (~24 h).
- **O que cada forma faz:** forma de repouso = inativa, esperando. Forma trocada = liga na **KaiC fosforilada**, **captura a KaiA** e dispara a fase noturna do ciclo (desfosforilação da KaiC), além de regular as proteínas de saída do relógio (SasA/CikA).
- **Fonte:** Chang, Cohen, Phong, Myers, Kim, Tseng et al. (Golden & LiWang), *Science* 2015;349:324–328. DOI 10.1126/science.1260031 · PMID 26113641. É, segundo os autores, a única proteína metamórfica conhecida funcionando num relógio biológico.

### 6.4 Mad2 — o freio de segurança da divisão celular
- **Organismo/contexto:** eucariotos (incl. humanos); proteína do **checkpoint do fuso** — o sistema que impede a célula de separar os cromossomos antes de todos estarem corretamente ligados ao fuso.
- **A troca:** duas conformações nativas com topologias distintas: **Mad2 aberta (O-Mad2, inativa)** e **Mad2 fechada (C-Mad2, ativa)** — uma fita-beta C-terminal muda de lugar e "abraça" o alvo. A conversão espontânea é **lenta (escala de horas)**; na célula, ela é **catalisada** pelo complexo Mad1–Mad2 parado no cinetocoro ainda não ligado (um molde que converte as outras).
- **O que cada forma faz:** forma aberta = patrulha inativa no citoplasma. Forma fechada = liga e inibe a **Cdc20**, travando a máquina que separaria os cromossomos (APC/C) — é o freio que impede a divisão errada (que geraria células com cromossomos a mais ou a menos).
- **Fontes:** Luo et al., *Nature Structural & Molecular Biology* 2004;11:338–345 ("The Mad2 spindle checkpoint protein has two distinct natively folded states"). Estruturas: PDB 1DUJ (aberta, Luo et al. 2000) e 1S2H (fechada, Luo et al. 2004). Revisão: Luo & Yu 2008.

### 6.5 CLIC1 — o canal de cloro que muda com a oxidação
- **Organismo/contexto:** humanos; canal de cloro **intracelular** da família CLIC — uma família incomum que existe em forma **solúvel** e em forma **de membrana**.
- **A troca:** na forma reduzida, é um **monômero solúvel** com dobra típica das enzimas glutationa-S-transferase (GST). Quando **oxida** (ex.: H₂O₂), forma uma ponte dissulfeto interna (Cys24–Cys59) e sofre um **rearranjo maior**: expõe uma grande superfície hidrofóbica e vira um **dímero** — o estado associado à inserção na membrana. O processo é **reversível** com a redução.
- **O que cada forma faz:** forma solúvel = proteína dissolvida na célula, sem atividade de canal. Forma oxidada = forma **canais de cloro** em membranas (demonstrado em bicamadas artificiais e vesículas); em ambiente redutor, o canal não se forma. As duas cisteínas são necessárias pra atividade.
- **Fonte:** Littler, Harrop, Fairlie, Brown, Pankhurst et al. (Curmi), *Journal of Biological Chemistry* 2004;279:9298–9305. DOI 10.1074/jbc.M308444200 · PMID 14613939. Estrutura: PDB 1RK4 (dímero oxidado).

## 7. Números utilizáveis (gigante sempre com referente + fonte)

- **94%** — "94% das PREVISÕES do AlphaFold2 favoreceram uma das duas dobras" (Chakravarty & Porter 2022; 98 testadas, 93 pares, 5 modelos/caso, 75/93 com os 5 modelos na mesma dobra). ← número gigante do vídeo, com o referente corrigido na adjudicação.
- **50/50** — "em SOLUÇÃO, a 37 °C e 150 mM de NaCl, as duas formas ficam igualmente povoadas" (Tuinstra et al. 2008). ⚠️ NÃO dizer "no seu corpo/metade do tempo" — o dado é in vitro, em solução.
- **93** — aminoácidos da XCL1 madura (Kuloglu et al. 2001 / RCSB 1J9O).
- **56/56** — proteínas de troca de dobra com coevolução das duas formas demonstrada (Schafer & Porter 2023) — uso no dossiê/comentário, não na narração.
- **~150 milhões de anos** — idade estimada da troca de dobra da XCL1 (Dishman et al. 2021) — opcional, só com "estimativa" na tela.

## 8. O que NÃO afirmar (precisão obrigatória)

1. **Não dizer que o AlphaFold "errou feio" a XCL1 sem nuance:** ele devolve a dobra de quimiocina — uma das duas formas reais. O ponto cego é a **outra** forma, que não existe pra ele.
2. **Não apresentar o morphing como filme da troca real:** os dois estados são reais (PDB); a transição entre eles na tela é **ilustração interpolada**. Disclaimer obrigatório.
3. **CLIC1:** a estrutura da forma **inserida na membrana nunca foi resolvida**. O caracterizado é o dímero oxidado solúvel + atividade de canal em bicamadas artificiais. Não dizer "a estrutura dela na membrana é essa".
4. **Mad2:** a conversão espontânea é **lenta (horas)** e, na célula, **catalisada** — não dizer que ela "fica trocando rapidinho" como a XCL1.
5. **KaiB:** a forma ativa é **rara** e a transição é lenta — a lentidão É o mecanismo do relógio. Não inverter ("troca rápido").
6. **RfaH:** quem troca é **só o domínio C-terminal**. Não dizer que "a proteína inteira vira outra" — a frase certa é "a cauda dela se redobra".
7. **Anti-HIV da XCL1:** demonstrado **in vitro** (Guzzo et al. 2013). Não sugerir remédio nem aplicação clínica.
8. **Número total de proteínas metamórficas:** não existe consenso fechado. O que há: 56 com as duas estruturas resolvidas e coevolução dupla demonstrada (2023). Não inventar "existem X proteínas assim" sem essa ressalva.
9. **Produção da XCL1:** células T ativadas e NK — não generalizar pra "o corpo produz em todo lugar".
10. **"Primeira proteína metamórfica":** pode dizer que o termo foi criado em 2008 (Murzin) a partir dela — não dizer que foi "a primeira proteína a trocar de forma descoberta na história" sem essa moldura.
11. **"O AlphaFold não consegue desenhar" (absoluto):** NÃO usar mais. Com amostragem forçada, AF2/AF2-Multimer recuperaram o dímero da XCL1 (Chakravarty et al. 2024, Fig. 5c) — por memorização. O correto: a previsão padrão mostra uma forma só; a outra não vem da compreensão da troca. (E o AF3 errou o dímero.)
12. **"~15×" de afinidade por heparina:** NÃO usar — número citado na revisão do ChatGPT sem confirmação em fonte primária nesta adjudicação. O sustentado é qualitativo: monômero liga fraco/detectável; dímero liga forte.
13. **Antimicrobiana como função exclusiva da forma 2:** NÃO afirmar — as duas dobras matam *Candida* (Dishman et al. 2021); ruptura de membrana é o mecanismo da forma alternativa.
14. **"Nenhum contato sobrevive":** NÃO afirmar — a dissulfeto Cys11–Cys48 permanece nas duas dobras (Tuinstra 2008 + SSBOND nos dois PDBs).
15. **2JP1 na animação:** as coordenadas cobrem só os resíduos **1–60** por cadeia (61–93 = cauda desordenada, fora do modelo; conferido no arquivo local). Não renderizar como se os aminoácidos tivessem sumido.
16. **AFDB P47992:** é o **precursor de 114 aa** (peptídeo-sinal 1–21 + madura 22–114). Comparação justa com os PDBs usa a região madura.

## 9. Prints reais (pra produção)

1. **RCSB PDB 1J9O** — página + render da forma de quimiocina (Kuloglu & Volkman 2001).
2. **RCSB PDB 2JP1** — página + render da forma alternativa (Tuinstra & Volkman 2008). ← os dois renders alimentam o morphing do beat central; arquivos .pdb já baixados em `hidden_files/xcl1/pdb/`.
3. **AlphaFold DB — entrada P47992** (alphafold.ebi.ac.uk/entry/P47992): print da predição da XCL1 (a forma única que o AF devolve).
4. **Artigo Tuinstra et al. 2008 (PMC2278211)** — figura das duas estruturas lado a lado.
5. **Artigo Chakravarty & Porter 2022** (Protein Science, DOI 10.1002/pro.4353) — página/figura do benchmark dos 94%.
6. Galeria (prints de apoio, um por proteína): RCSB 2OUG/2LCL (RfaH) · artigo Chang et al. 2015, Science (KaiB) · RCSB 1DUJ/1S2H (Mad2) · RCSB 1RK4 (CLIC1).

## 10. Referências completas (autores · revista/ano · DOI)

- Tuinstra, Peterson, Kutlesa, Elgin, Kron & Volkman — "Interconversion between two unrelated protein folds in the lymphotactin native state", *PNAS* 2008. DOI 10.1073/pnas.0709518105
- Kuloglu, McCaslin, Kitabwalla, Pauza, Markley & Volkman — "Monomeric solution structure of the prototypical 'C' chemokine lymphotactin", *Biochemistry* 2001. DOI 10.1021/bi011106p
- Syed et al. (Volkman) — "The multifaceted role of XCL1 in health and disease", *Protein Science* 2025. DOI 10.1002/pro.70032
- Guzzo et al. (Lusso & Volkman) — "The CD8-derived chemokine XCL1/lymphotactin is a conformation-dependent, broad-spectrum inhibitor of HIV-1", *PLoS Pathogens* 2013. DOI 10.1371/journal.ppat.1003852
- Böttcher et al. (Reis e Sousa) — "NK cells stimulate recruitment of cDC1 into the tumor microenvironment promoting cancer immune control", *Cell* 2018. DOI 10.1016/j.cell.2018.01.004
- Burmann, Knauer, Sevostyanova, Schweimer, Mooney, Landick, Artsimovitch & Rösch — "An α helix to β barrel domain switch transforms the transcription factor RfaH into a translation factor", *Cell* 2012. DOI 10.1016/j.cell.2012.05.042
- Chang et al. (Golden & LiWang) — "A protein fold switch joins the circadian oscillator to clock output in cyanobacteria", *Science* 2015. DOI 10.1126/science.1260031
- Luo et al. (Yu) — "The Mad2 spindle checkpoint protein has two distinct natively folded states", *Nature Structural & Molecular Biology* 2004. DOI 10.1038/nsmb748
- Littler et al. (Curmi) — "The intracellular chloride ion channel protein CLIC1 undergoes a redox-controlled structural transition", *Journal of Biological Chemistry* 2004. DOI 10.1074/jbc.M308444200
- Chakravarty & Porter — "AlphaFold2 fails to predict protein fold switching", *Protein Science* 2022. DOI 10.1002/pro.4353
- Schafer & Porter — "Evolutionary selection of proteins with two folds", *Nature Communications* 2023. DOI 10.1038/s41467-023-41237-2
- Chakravarty, Lee & Porter — "Proteins with alternative folds reveal blind spots in AlphaFold-based protein structure prediction", *Current Opinion in Structural Biology* 2025. DOI 10.1016/j.sbi.2024.102973
- **Dishman, He, Volkman & Huppler** — "Metamorphic Protein Folding Encodes Multiple Anti-Candida Mechanisms in XCL1", *Pathogens* 2021;10:762. DOI 10.3390/pathogens10060762 · PMID 34204234 — **NOVO (adjudicação 2026-12-29):** as duas dobras matam *Candida albicans*, por mecanismos diferentes.
- **Chakravarty, Schafer, Chen, Thole, Ronish, Lee & Porter** — "AlphaFold predictions of fold-switched conformations are driven by structure memorization", *Nature Communications* 2024;15:7296. DOI 10.1038/s41467-024-51801-z · PMID 39181864 — **NOVO (adjudicação):** Fig. 5c, AF2/AF2-Multimer recuperam o dímero da XCL1 por memorização; AF3 erra o dímero.
- **Nandi & Sekhar** — "Structure of a sparsely populated chimeric intermediate that facilitates fold-switching of a metamorphic protein", *PNAS* 2026;123(43):e2620010123. DOI 10.1073/pnas.2620010123 · PMID 42905563 — **NOVO (adjudicação):** intermediário quimérico da troca resolvido por RMN (CEST/dispersão de relaxação).
- **Volkman, Liu & Peterson** — "Lymphotactin structural dynamics", *Methods in Enzymology* 2009;461:51–70. DOI 10.1016/S0076-6879(09)05403-2 — fonte da nuance da heparina (Ltn10 liga fraco, mas detectável; Ltn40 liga forte) e da taxa de troca ~1/s.
