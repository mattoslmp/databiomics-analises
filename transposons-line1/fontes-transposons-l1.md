# Dossiê — Série TRANSPOSONS (genes saltadores)

**Série nova (decisão do Leandro, 29/12/2026):** 3 episódios numerados e encadeados. Este dossiê cobre o **Ep. 1 (o humano — LINE-1)** em profundidade e traz os **dossiês-resumo dos Eps. 2 (plantas/McClintock)** e **3 (marcador/relógio molecular)**. Mapa da série registrado em `files/organizacao-series.md` (seção 10).

**Regra da casa aplicada:** cada afirmação abaixo está amarrada a uma fonte primária ou revisão de referência aberta e conferida nesta sessão (29/12/2026). DOI só entra na legenda se verificado — os marcados ⚠️ ficam fora da legenda até a conferência final.

---

## EP. 1 — O HUMANO: LINE-1, o gene que ainda pula dentro de você

### 1. O protagonista: LINE-1 (L1)

- O L1 é o **único retrotransposon autônomo ainda ativo no genoma humano** — ele carrega as próprias ferramentas de se copiar; Alu e SVA são não-autônomos e pegam carona na maquinaria dele. [Hancks & Kazazian 2016; Beck et al./revisões L1]
- **~500 mil cópias** de sequências L1 no genoma humano, somando **~17% de todo o nosso DNA**. A imensa maioria está morta: truncada na ponta 5′, invertida ou cheia de mutações. [Hancks & Kazazian 2016; Genetics in Medicine 2015]
- **Cópias ativas por pessoa: ~80–100** — estimativa primária de **Brouha et al. 2003** (*PNAS* 100:5280–5285; DOI **10.1073/pnas.0831042100** ✔ verificado na adjudicação): de 90 L1s com ORFs intactas no genoma-rascunho, ~metade ativa em ensaio; predição de **80–100 L1s competentes por pessoa média**; uma minoria "quente" (*hot L1s*) responde pela maior parte dos saltos. ⚠️ A faixa "100–150" circula em revisões; o número que vai pra tela é **"cerca de 100"**, com o referente "capazes de pular em cada pessoa". [Brouha et al. 2003; Hancks & Kazazian 2016]
- Um L1 completo tem **~6 kb**: região promotora própria (5′UTR), **ORF1** e **ORF2**, e cauda poli(A). [Kazazian et al. 1988; revisões L1]
- **ORF1p** (~40 kDa): proteína que se liga ao RNA do próprio L1 e o protege/organiza (atividade chaperona de ácidos nucleicos) — forma o condensado RNP. **ORF2p** (~150 kDa): **a MESMA proteína faz as duas coisas** — **endonuclease** (corta o DNA-alvo, tipicamente em sítios ricos em T/A, consenso tipo TTTT/AA) + **transcriptase reversa** (escreve DNA novo usando o RNA do L1 como molde). ⚠️ **Nunca narrar "uma corta, a outra escreve"** — erro que a v1 do roteiro cometeu e a revisão corrigiu. [revisões L1 — Mita & Boeke; Kazazian & Moran 2017 NEJM]
- **Estrutura real da ORF2p no ato (referência visual da produção):** Ghanim et al., *Science* 2025 (388:eads8412; DOI 10.1126/science.ads8412 ✔ verificado) — 4 estruturas crio-EM do complexo de TPRT; **PDB 9HDR** = complexo com o domínio EN resolvido (3,1 Å; série 9HDO–9HDR). Mostra o corte inicial numa fita só e o corte da segunda fita acontecendo **durante** a transcrição reversa da primeira (sem ordem rígida). As proteínas do L1 agem preferencialmente sobre o RNA que as codificou (*cis preference*).
- **Como o complexo entra no núcleo (a peça que faltava — resolve a mitose):** o condensado RNP tem centenas de nm — **grande demais pro poro nuclear**. Zernia et al., *Science Advances* 2025 (11(18):eadt9318; DOI **10.1126/sciadv.adt9318** ✔ verificado): quando o envelope nuclear se desmonta **na mitose**, os condensados de L1 se ligam aos cromossomos, pegam carona e ficam retidos nos núcleos-filhos ao fim da divisão. É a rota de acesso ao genoma — e a justificativa biológica real pro clipe de mitose entrar no vídeo.
- O mecanismo é **"copia e cola" via RNA** (retrotransposição): o L1 é transcrito em RNA → o RNA sai do núcleo → é **traduzido nos ribossomos** do citoplasma (ORF1p/ORF2p nascem ali) → o complexo (RNP) ganha o núcleo **pela rota da mitose** (item próprio abaixo) → a ORF2p corta **uma fita só** do DNA-alvo (a cauda poli(A) do RNA pareia com o trecho rico em T do corte) e a transcriptase reversa sintetiza a cópia nova **direto no ponto do corte** (TPRT — *target-primed reverse transcription*); a segunda fita é cortada/resolvida sem ordem rígida (Ghanim 2025). O original **fica no lugar**; nasce uma cópia nova em outro ponto. A inserção deixa uma assinatura: **duplicações do sítio-alvo** (TSDs) flanqueando a cópia. [Kazazian et al. 1988; Hancks & Kazazian 2016; Ghanim et al. 2025]
- ⚠️ **A cópia nova costuma nascer TRUNCADA na ponta 5′** — a transcrição reversa frequentemente para no meio (os dois casos de 1988: 3,8 e 2,3 kb de um elemento de ~6 kb). Cópia completa é um resultado possível, não o típico. Registrar no disclaimer da animação.
- 📝 Nota de ciclo celular (só dossiê, fora da narração): em sistemas experimentais, eventos de retrotransposição aparecem associados ao ciclo (detecção ao redor da fase S e a rota de acesso na mitose de Zernia 2025) — o vídeo ancora na mitose, que é o que a fonte de 2025 demonstra.
- ⚠️ **Erro clássico a NÃO cometer no vídeo:** L1 **não** é "corta e cola" (isso é transposon de DNA, tipo Ac/Ds do Ep. 2). L1 é **copia e cola** — por isso ele se multiplicou até virar 17% do genoma.
- **Alu:** >1 milhão de cópias, **~11% do genoma**, ~300 pb, específico de primatas, derivado do RNA 7SL; não tem máquina própria — usa a do L1. Pico de amplificação há ~40 milhões de anos. [Batzer & Deininger 2002; Deininger 2011]

### 2. O caso-história (gancho): o salto que causou hemofilia

- **Kazazian et al., Nature 1988** — "Haemophilia A resulting from de novo insertion of L1 sequences represents a novel mechanism for mutation in man" (*Nature* 332:164–166; DOI **10.1038/332164a0** ✔ verificado).
- O achado: em **2 de 240 pacientes não aparentados com hemofilia A**, havia uma **inserção nova de L1 dentro do éxon 14 do gene do fator VIII** (gene *F8*, cromossomo X) — inserções de **3,8 kb e 2,3 kb**, com as duplicações do sítio-alvo (≥12 e ≥13 nucleotídeos) que são a impressão digital da retrotransposição.
- Em linguagem de vídeo: o salto **caiu no meio do gene do fator VIII** (fator oito — a proteína que falta pra coagular) — quebrou o gene. Foi a **primeira demonstração de que uma inserção nova de LINE-1 podia causar doença em humanos** (redação travada na adjudicação — não ampliar pra "elemento móvel" em geral).
- **Geografia do caso (não errar na animação):** o L1-fonte de um dos casos estava no **cromossomo 22** e a inserção caiu no **cromossomo X** (gene *F8*) — cromossomos DIFERENTES. Seguimento: Dombroski et al., *Science* 1991 (254:1805–1808; DOI 10.1126/science.1662412 ✔ verificado) isolou o precursor íntegro no cromossomo 22. Mostrar dois segmentos no mesmo filamento é ilustração geral do mecanismo — **não** é a reconstrução deste caso.
- ⚠️ **Ressalva de "o gene quebra":** nem toda inserção quebra — Woods-Samuels et al., *Genomics* 1989 (4:290–296; DOI 10.1016/0888-7543(89)90332-7 ✔ verificado) caracterizaram uma inserção de L1 **num íntron** do *F8* (IVS-10) **sem efeito** (o avô materno portador não tinha hemofilia). Inserção em éxon = quebra; em íntron, pode passar ilesa. A narração fala do caso do éxon 14 — correto.
- Contexto de escala: até 2016, **124 inserções causadoras de doenças** movidas pela **maquinaria do L1** — contagem que inclui as caronas **Alu e SVA**, não só o próprio L1. [Hancks & Kazazian 2016, *Mobile DNA* 7:9; DOI **10.1186/s13100-016-0065-9** ✔ verificado]

### 3. O cadeado: como o corpo mantém o L1 quieto

- A regra é silêncio: **metilação do DNA** sobre os promotores de L1 (tecidos somáticos) e, na **linhagem germinativa**, a via dos **piRNAs** (pequenos RNAs que guiam o silenciamento) — além de proteínas repressoras (família KRAB-ZFP, complexo HUSH). [revisões de defesa do hospedeiro — Hancks & Kazazian 2016; Goodier 2016]
- Prova do cadeado pelo avesso: em tumores, a atividade de L1 **correlaciona com a perda de metilação** do promotor. [Tubio et al. 2014]

### 4. L1 e câncer (contexto — entra no dossiê do comentário, não no roteiro curto)

- **Tubio et al., Science 2014** — "Extensive transduction of nonrepetitive DNA mediated by L1 retrotransposition in cancer genomes" (*Science* 345:1251343; DOI **10.1126/science.1251343** ✔ verificado): em genomas de câncer de **244 pacientes**, tumores de **53%** tinham retrotransposições somáticas novas; um punhado de L1s-fonte gerava dezenas a centenas de eventos.
- ⚠️ Ressalva obrigatória se o tema aparecer: a leitura dominante é que o L1 **acorda durante** a tumorigênese (quando o cadeado epigenético falha) e pode acelerar a bagunça genômica — não afirmar que "L1 causa câncer" como regra. Existe caso de inserção-driver documentada (APC em câncer colorretal, Scott et al. 2016) — exceção citada como exceção.

### 5. L1 no cérebro (a virada bonita — COM ressalva)

- **Muotri et al., Nature 2005** — "Somatic mosaicism in neuronal precursor cells mediated by L1 retrotransposition" (*Nature* 435:903–910; DOI **10.1038/nature03663** ✔ verificado): um L1 humano engenheirado **retrotranspõe em precursores neuronais** (células-tronco neurais de rato in vitro) e, em camundongos transgênicos, gera **mosaicismo somático neuronal** — ou seja, neurônios vizinhos podem carregar genomas ligeiramente diferentes. O Sox2 aparece **implicado como freio naquele modelo** (redação travada: "implicado no modelo", não lei geral): quando ele cai no início da diferenciação neuronal, a transcrição e os saltos de L1 sobem.
- **Evrony et al., Neuron 2015** — "Cell lineage analysis in human brain using endogenous retroelements" (*Neuron* 85:49–59; DOI **10.1016/j.neuron.2014.12.028** ✔ verificado na adjudicação): sequenciamento de neurônios únicos de cérebro **humano** — eventos de retrotransposição de L1 funcionam como **marcas de linhagem**: clones de milhares a milhões de células carregam a mesma inserção, ausente em outras linhagens. É a fonte que sustenta a frase humana do roteiro ("uma inserção pode estar em alguns neurônios e faltar nos vizinhos"). Nuance obrigatória: os eventos são **raros e em geral do desenvolvimento** — o artigo-irmão (Evrony et al., *Cell* 2012) estimou **<0,6 inserções somáticas únicas por neurônio** no córtex. Nada de "o cérebro é um mosaico gigante de saltos".
- **Alysson R. Muotri é brasileiro** (Unicamp/USP, hoje UC San Diego/Salk) — gancho de orgulho nacional legítimo pro público do canal, com crédito correto: Muotri, Chu, Marchetto, Deng, Moran & Gage.
- ⚠️ **Ressalva que o dossiê carrega (e a legenda declara):** que L1 salta em precursores neuronais está demonstrado; **quanto** ele salta no cérebro humano adulto e o tamanho do efeito são **debatidos** (estudos de célula única posteriores estimaram taxas menores que as primeiras). O roteiro fala "no cérebro em formação" e "pode nascer com um genoma um pouquinho diferente" — sem cravar número de saltos por neurônio.

### 6. A virada final (conceito)

- Somando tudo o que pulou um dia: **~45% do genoma humano** é derivado de elementos transponíveis (sequência inicial do genoma humano, IHGSC 2001, *Nature* 409). **Decomposição CORRIGIDA na adjudicação** (tabela 11 do IHGSC 2001 — a v1 deste dossiê somava 41% porque usava os 17% do L1 no lugar dos 20,42% da classe LINE inteira): **LINEs 20,42% · SINEs 13,14% · LTR (retrovírus endógenos) 8,29% · transposons de DNA 2,84% · não classificados 0,14% = 44,83% ≈ 45%** ✔ (valores arredondados corroborados na tabela pública do PMC: 20,4/13,1/8,3/2,8). Dentro das LINEs, o L1 sozinho = **516 mil cópias, 16,89%** (tabela 11) — é daí que saem os "500 mil / 17%" do Beat 2. Estimativas contando cópias muito degradadas sobem pra ~2/3 (de Koning et al. 2011) — ⚠️ o número da tela é **45%**, referente: "do seu genoma, veio de elementos que pulam ou já pularam".
- **Conceito nomeado no fim (revelação): TRANSPOSONS — os genes saltadores.**

---

## EP. 2 — PLANTAS (dossiê-resumo): Barbara McClintock e o milho que mudava de cor

**Imagem-mãe:** a espiga de milho multicolorida/manchada — cada mancha é um salto acontecendo, visível a olho nu.

- Trabalhando em Cold Spring Harbor com **milho**, McClintock estudava por que certos grãos saíam **mosaico** — manchas coloridas sobre fundo sem cor — em vez de uma cor só.
- A explicação que ela montou (verão de 1944 em diante): um elemento que ela chamou de **Ds** (*Dissociator*) podia **se inserir num gene de pigmento** e desligá-lo (grão sem cor); quando o Ds **pulava fora** durante o desenvolvimento do grão, o gene voltava a funcionar **naquele clone de células** → **mancha colorida**. O Ds só se movia na presença de um segundo elemento, **Ac** (*Activator*) — e os dois podiam **mudar de posição no cromossomo**.
- Linha do tempo verificada: descoberta da transposição de Ac/Ds descrita no **anuário Carnegie de 1947–48**; artigo-marco **"The origin and behavior of mutable loci in maize", PNAS 1950**; apresentação no simpósio de Cold Spring Harbor de **1951** recebida com incompreensão/ceticismo — ela praticamente parou de publicar o tema nos anos 1950.
- **Nobel de Fisiologia ou Medicina de 1983, sozinha** ("pela descoberta dos elementos genéticos móveis") — **35 anos depois** do primeiro relato, aos 81 anos; primeira mulher a receber esse Nobel sem dividir. [Ravindran 2012, PNAS 109:20198–20199; DOI **10.1073/pnas.1219372109** ✔ verificado; Nobel Prize Outreach]
- Diferença mecânica pro Ep. 1 (a série ensina certo): Ac/Ds é **transposon de DNA — "corta e cola"** (a transposase do Ac corta o elemento e o reinsere); L1 é **"copia e cola" via RNA**.
- Virada do episódio: o milho dela é ainda mais extremo que nós — **~85% do genoma do milho** é feito de elementos transponíveis. [revisão PNAS 2012; Schnable et al. 2009]
- ⚠️ Não afirmar: que ela foi "ridicularizada" no sentido de chacota formal — o registro é de **incompreensão e ceticismo** da comunidade, e de ela ter recuado de publicar; a narração usa "ninguém acreditou / não entenderam", não "zombaram dela".

## EP. 3 — MARCADOR/RELÓGIO MOLECULAR (dossiê-resumo): fósseis que não se apagam

**A ideia:** uma inserção de retrotransposon é um evento **praticamente irreversível** — o elemento não sai limpo do lugar — e é **praticamente impossível** acontecer duas vezes, por acaso, **exatamente no mesmo ponto** em duas linhagens independentes. Logo: **se duas espécies compartilham a mesma inserção no mesmo endereço, elas herdaram do mesmo ancestral.** É um fóssil escrito no genoma — e as camadas de inserções viram relógio/árvore da evolução.

- **O caso clássico — baleia e hipopótamo:** Nikaido, Rooney & Okada, **PNAS 1999** — "Phylogenetic relationships among cetartiodactyls based on insertions of short and long interspersed elements: Hippopotamuses are the closest extant relatives of whales" (*PNAS* 96:10261–10266; DOI **10.1073/pnas.96.18.10261** ✔ verificado). Em vários loci (ex.: KM14, HIP4, HIP24, AF), o mesmo SINE (CHR-1) aparece inserido no mesmo endereço em **cetáceos e hipopótamos** — e falta nos ruminantes. Conclusão: baleias e hipopótamos formam um grupo exclusivo (são os parentes vivos mais próximos um do outro) e os cetáceos estão **aninhados dentro** dos artiodáctilos. Nos 20 eventos de inserção analisados, **nenhuma homoplasia** (nenhum falso positivo de convergência).
- **Alu como estratigrafia dos primatas:** as subfamílias de Alu têm idades diferentes (AluJ, as mais antigas; AluS, intermediárias; AluY, as jovens e ainda ativas). Uma inserção Alu presente em todos os primatas de um ramo data de antes da separação daquele ramo → as inserções funcionam como **camadas geológicas** que ordenam a árvore dos primatas, inclusive a história humana recente. [Batzer & Deininger 2002, *Nat Rev Genet* 3:370–379; DOI **10.1038/nrg798** ✔ verificado]
- ⚠️ Ressalvas honestas (comentário do próprio PNAS, "SINEs of the perfect character", 1999): uma inserção pode **desaparecer** se uma deleção maior apagar o trecho inteiro, e inserções convergentes independentes, embora raríssimas, já foram relatadas. O roteiro diz "**quase** irreversível" e "fóssil quase perfeito" — nunca "prova absoluta".

---

## VARREDURA ANIMIOTICS + FONTES VISUAIS (pedido do Leandro: achar animação existente ou instruir a construção)

**Autorização vigente (Daniel/Animiotics):** clipes de **até 8,5s gratuitos** de qualquer filme do catálogo, com **"3D animation by Animiotics" na tela durante todo o trecho** + **@animiotics na legenda**. Acima de 8,5s, só com pedido específico.

### O que EXISTE na Animiotics (catálogo varrido na casa em 28/12/2026 + site conferido em 29/12/2026)

| Filme | Serve pro Ep. 1? | Uso |
|---|---|---|
| **Transposon / gene saltador / LINE-1** | ❌ **NÃO EXISTE** no catálogo | O beat do salto é 100% construção nossa (instruções abaixo) |
| **Zoom corpo → célula → núcleo** (contínuo) | ❌ **NÃO EXISTE** como filme | O zoom é montagem nossa em camadas (instruções abaixo) |
| **Mitosis** (270 curtidas no IG deles) | 🟡 Parcial | Cromossomos condensados reais se movendo — textura de apoio no estágio "cromossomo" do zoom; ≤8,5s com crédito |
| **DNA Hybridization** | 🟡 Marginal | Fita de DNA + sonda pareando — não mostra salto nem inserção; não usar como ilustração do mecanismo (ensinaria errado) |
| **Bisulfite Conversion** | ❌ | É sobre ler metilação; tema é outro (fica pro relógio epigenético da Longevidade) |
| **Bacteriophage** (curta social) | ❌ | Injeção de DNA viral em bactéria — outro mecanismo; não confundir |

### O que existe FORA da Animiotics (só referência — NÃO licenciável)

- Animações educacionais de terceiros sobre transposons circulam nas redes (ex.: vídeo da 5to3animated repostado no Instagram; animações genéricas de "jumping genes" no Facebook/YouTube). **Sem licença nossa** → servem apenas como prova de que o visual funciona e referência de linguagem. **Não baixar nem usar** (regra da casa: copiar mecânica, nunca a peça).

### CONCLUSÃO DA VARREDURA

O coração do episódio — **o zoom contínuo até o cromossomo e o L1 se copiando e colando** — **não existe pronto em fonte licenciável**. Constrói-se na nossa pipeline, com o clipe de **Mitosis (≤8,5s)** como única peça licenciada de apoio. Instruções executáveis no roteiro (`roteiro-transposons-l1.md`, seção CENÁRIO).

---

## FONTES (verificadas nesta sessão, com DOI conferido)

1. Kazazian HH Jr et al. Haemophilia A resulting from de novo insertion of L1 sequences represents a novel mechanism for mutation in man. *Nature* 332:164–166 (1988). DOI 10.1038/332164a0
2. Hancks DC, Kazazian HH Jr. Roles for retrotransposon insertions in human disease. *Mobile DNA* 7:9 (2016). DOI 10.1186/s13100-016-0065-9
3. Kazazian HH Jr, **Moran JV**. Mobile DNA in Health and Disease. *N Engl J Med* 377:361–370 (2017). DOI 10.1056/NEJMra1510092 ✔ (dois autores — corrigido na adjudicação; PMID 28745987)
4. Muotri AR, Chu VT, Marchetto MCN, Deng W, Moran JV, Gage FH. Somatic mosaicism in neuronal precursor cells mediated by L1 retrotransposition. *Nature* 435:903–910 (2005). DOI 10.1038/nature03663
5. Tubio JMC et al. Extensive transduction of nonrepetitive DNA mediated by L1 retrotransposition in cancer genomes. *Science* 345:1251343 (2014). DOI 10.1126/science.1251343
6. Batzer MA, Deininger PL. Alu repeats and human genomic diversity. *Nat Rev Genet* 3:370–379 (2002). DOI 10.1038/nrg798
7. Nikaido M, Rooney AP, Okada N. Phylogenetic relationships among cetartiodactyls based on insertions of short and long interspersed elements: Hippopotamuses are the closest extant relatives of whales. *PNAS* 96:10261–10266 (1999). DOI 10.1073/pnas.96.18.10261
8. Ravindran S. Barbara McClintock and the discovery of jumping genes. *PNAS* 109:20198–20199 (2012). DOI 10.1073/pnas.1219372109
9. McClintock B. The origin and behavior of mutable loci in maize. *PNAS* 36:344–355 (1950). DOI **10.1073/pnas.36.6.344** ✔ conferido na adjudicação (liberado pra legenda)
10. International Human Genome Sequencing Consortium. Initial sequencing and analysis of the human genome. *Nature* 409:860–921 (2001). DOI **10.1038/35057062** ✔ conferido na adjudicação (base do "~45%" e da tabela 11)
11. Brouha B et al. Hot L1s account for the bulk of retrotransposition in the human population. *PNAS* 100:5280–5285 (2003). DOI 10.1073/pnas.0831042100 ✔ (fonte primária dos 80–100 ativos)
12. Evrony GD et al. Cell lineage analysis in human brain using endogenous retroelements. *Neuron* 85:49–59 (2015). DOI 10.1016/j.neuron.2014.12.028 ✔ (cérebro humano — NOVO na adjudicação)
13. Zernia S et al. LINE-1 ribonucleoprotein condensates bind DNA to enable nuclear entry during mitosis. *Science Advances* 11(18):eadt9318 (2025). DOI 10.1126/sciadv.adt9318 ✔ (a rota da mitose — NOVO na adjudicação)
14. Ghanim GE et al. Structural mechanism of LINE-1 target-primed reverse transcription. *Science* 388:eads8412 (2025). DOI 10.1126/science.ads8412 · PDB 9HDO–9HDR ✔ (estrutura da ORF2p — referência visual; NOVO na adjudicação)
15. Dombroski BA et al. Isolation of an active human transposable element. *Science* 254:1805–1808 (1991). DOI 10.1126/science.1662412 ✔ (o precursor no cromossomo 22)
16. Woods-Samuels P et al. Characterization of a nondeleterious L1 insertion in an intron of the human factor VIII gene. *Genomics* 4:290–296 (1989). DOI 10.1016/0888-7543(89)90332-7 ✔ (a ressalva do íntron)
