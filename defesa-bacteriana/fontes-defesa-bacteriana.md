# Dossiê — "A bactéria tem sistema imune — e a senha é um carimbo" (sistemas de defesa bacterianos)

**Vídeo avulso temático** (sem série/selo por enquanto) · **Slot sugerido:** 15:30 (visual de molécula) — a confirmar na grade · **Formato:** vertical 1080×1920 · **Duração alvo:** ~2:00 (teto do molde de história) · **Palavra-chave:** **DEFESA** (conferida: não colide com nenhuma ativa no DM — PLATAFORMA, SITE, ENZIMA, VACINA, MAPA, PROJETO, CAIXA, GUIA, NEVE, TARTARUGA, TAY, FILHA, SENHA, MUTAÇÃO, CÓDIGO, CAMPO, PROTEÍNA, TURBINA, TRAVA, USINA, ALVO, SALTO, DUAS, PERGAMINHO) · **Roteiro:** `files/roteiro-defesa-bacteriana.md` · **Revisão:** `files/revisao-chatgpt-defesa-bacteriana-prompt.md`

**Os três fios que o Leandro mandou conectar:** (1) os sistemas de defesa das bactérias contra os fagos; (2) a **metilação como a "senha"** do sistema restrição-modificação (eu × invasor); (3) a **bioinformática como caçadora** desses sistemas (ilhas de defesa → Doron 2018 → DefenseFinder/PADLOC).

**Regra da casa aplicada:** cada afirmação abaixo está amarrada a fonte primária ou referência canônica aberta e conferida nesta sessão (29/12/2026). DOI só entra onde foi verificado — os marcados ⚠️ ficam fora da legenda até a conferência final.

---

## 1. A guerra: a escala (o segundo gancho do vídeo)

- Os vírus de bactéria (bacteriófagos, ou **fagos**) são as entidades biológicas mais abundantes do planeta. Só nos oceanos existem ~10³⁰ vírus, e acontecem **~10²³ infecções virais por segundo** — a maioria em micróbios, sobretudo bactérias. [Suttle, *Nat Rev Microbiol* 2007]
- Essas infecções **matam ~20% da biomassa microbiana do oceano por dia** (outras revisões citam 20–40% do estoque de micróbios marinhos/dia — a narração usa só o número de infecções/segundo; os 20% ficam neste dossiê e na legenda, atribuídos). [Suttle 2007]
- Sem defesa, a infecção lítica é uma sentença: o fago injeta o DNA, sequestra a célula, produz dezenas a centenas de cópias e **lisa** (explode) a bactéria. É esse o destino que os sistemas de defesa tentam impedir.

## 2. O CARIMBO: restrição-modificação (o fio da metilação)

- O sistema **restrição-modificação (RM)** tem duas enzimas parceiras que reconhecem a **mesma sequência curta** de DNA:
  - a **metiltransferase** (a "modificação") cola grupos **metil** (–CH₃) em letras específicas dessa sequência, **no DNA da própria bactéria** — é o carimbo de "isto é meu";
  - a **enzima de restrição** (a "tesoura") patrulha: encontra a sequência **sem** o carimbo → **corta**. Encontra **com** o carimbo → não toca.
- O DNA do fago invasor foi montado dentro de outra célula e chega **sem o carimbo daquela bactéria** → é cortado em pedaços antes de se instalar. É assim que a bactéria distingue **"eu" de "invasor" sem nunca ter visto o invasor antes** — imunidade inata, baseada em química, não em memória.
- ⚠️ Ressalva (dossiê, fora da narração — apontada na revisão do ChatGPT e correta): a proteção é condicional, não absoluta — vale pra sequência de reconhecimento com a marca apropriada; e um fago que se replicou num hospedeiro anterior pode chegar **já metilado** no padrão daquele hospedeiro e escapar. A narração apresenta o caso clássico ilustrado, sem cravar infalibilidade ("a tesoura corta" = o evento mostrado, não uma lei sem exceção).
- Exemplo clássico de bancada: a enzima **EcoRI** (de *E. coli*) reconhece a sequência **GAATTC** e corta entre o G e o A; o DNA da própria *E. coli* está protegido porque a metiltransferase parceira metila essas sequências no genoma dela. [estrutura 1ERI — seção 6]
- A lógica foi **postulada por Werner Arber nos anos 1960** a partir do fenômeno da "modificação controlada pelo hospedeiro" (fagos que cresciam numa cepa perdiam a capacidade de crescer noutra): a bactéria marca o próprio DNA por metilação e degrada o DNA estranho. [Nobel 1978 — seção 2.1]
- **É a arma mais comum de todas:** os sistemas RM são os mais abundantes nos dois censos genômicos — **83% dos 21.738 genomas** no censo do DefenseFinder [Tesson et al., *Nat Commun* 2022] e **84% dos 3.895 genomas completos** no levantamento ampliado [Millman et al., *Cell Host & Microbe* 2022]. ⚠️ **Atribuição corrigida na adjudicação (2026-12-29):** a v1 deste dossiê creditava os "~84%" a "Tesson via Millman" — errado: 83% é o número do próprio Tesson; 84% é o do Millman. Verificado nos textos integrais dos dois artigos.
- A metilação como senha **se repete** em outros sistemas: o **BREX** também distingue o próprio do invasor **pela metilação de um sítio específico do DNA** — Gordeeva et al., *Nucleic Acids Res* 2019 ("BREX system of *Escherichia coli* distinguishes self from non-self by methylation of a specific DNA site"). Ou seja: "carimbar o próprio DNA" é uma estratégia que a evolução reinventou — reforça o fio condutor do vídeo sem inflar (a narração atribui a senha ao RM; o BREX entra no dossiê/legenda).

### 2.1 O Nobel do carimbo

- **Nobel de Medicina 1978** — Werner **Arber**, Daniel **Nathans** e Hamilton **Smith**: "pela descoberta das enzimas de restrição e sua aplicação aos problemas da genética molecular" (nobelprize.org). A tesoura nascida como defesa virou a ferramenta que fundou a engenharia genética — primeiro paralelo do vídeo com "a defesa que virou ferramenta nossa" (o segundo é o CRISPR, seção 4).

## 3. O contra-ataque: o fago modifica as próprias letras

- A corrida armamentista não parou no carimbo: fagos evoluíram **modificações químicas no próprio DNA** (ele não imita o carimbo da bactéria — muda as próprias bases; por isso a narração trocou "falsifica o disfarce" por "modifica as próprias letras"). O caso clássico é o **fago T4**: ele **troca todas as citosinas** do genoma por uma versão modificada (hidroximetilcitosina glicosilada). ⚠️ **Redação corrigida na adjudicação:** o número medido é de **ensaio in vitro com DNA isolado** — o DNA do T4 resistiu a **94,3% (214 de 227)** das enzimas de restrição **comerciais do tipo II** testadas [Flodman et al., *Front Microbiol* 2020, DOI 10.3389/fmicb.2020.604618; Wang et al., *J Virol* 2023, DOI 10.1128/jvi.00599-23]. Não escrever "resiste a quase todos os sistemas RM" (o painel não mede cobertura dos sistemas da natureza nem sucesso de infecção).
- A bactéria respondeu de novo: existem sistemas (tipo IV, como McrBC e GmrSD) especializados em atacar justamente **DNA modificado** — cortar o disfarce. [J Virol 2023] (Fica no dossiê: na narração, o contra-ataque entra numa frase só, como a razão de existir a segunda arma.)

## 4. A MEMÓRIA: CRISPR

- Quem sobrevive a um ataque pode ficar **imune de verdade**: a bactéria guarda um **pedaço do DNA do invasor** (um "espaçador") dentro de um arquivo no próprio genoma — o locus **CRISPR**. Se o mesmo invasor voltar, guias feitos desse arquivo levam as enzimas Cas até o DNA dele, que é cortado. É imunidade **adquirida e herdável** — a "ficha de procurado" do roteiro.
- A prova experimental é de **2007**, numa bactéria de iogurte: Barrangou et al. (*Science* 315:1709–1712; DOI **10.1126/science.1138140** ✔) mostraram que *Streptococcus thermophilus* (da fabricante Danisco) integrava pedaços do DNA dos fagos que a atacavam e que adicionar/remover esses pedaços ligava/desligava a resistência. PMID 17379808.
- Em 2012–2020 essa memória programável virou a ferramenta de edição genética **CRISPR-Cas9** — **Nobel de Química 2020** (Charpentier & Doudna). É o segundo "a defesa virou nossa tesoura" do vídeo.
- ⚠️ Precisão: CRISPR **não** está em toda bactéria — está numa minoria delas (~40%, valor canônico das revisões de Makarova et al.) e na maioria das arqueias. A narração não afirma universalidade.

## 5. O ARSENAL: a família nova de sistemas

- Até ~2010, o arsenal conhecido era curto (RM, CRISPR, infecção abortiva, toxina-antitoxina…). A mineração de genomas mudou o jogo (seção 6): hoje o catálogo do **DefenseFinder reúne 152 sistemas** de defesa antiviral (recurso do laboratório MDM, atualizado ~2024/25) — a narração usa **"mais de 150 sistemas"**.
- **Em média, cada genoma carrega ~5 sistemas ao mesmo tempo** (média de 5,2 no censo de 21.738 genomas de Tesson et al. 2022; 5,8 nos 3.895 genomas completos de Millman et al. 2022) — defesa em camadas, não uma arma só. ⚠️ A faixa por genoma é larga (**0 a 57** em Tesson) e presença de genes **não** prova atividade simultânea — por isso a narração diz "a média fica entre cinco e seis sistemas por genoma", e não "cada bactéria carrega uns cinco".
- Os nomes que a narração cita (todos verificados, um fato cada):
  - **BREX** — Goldfarb et al., *EMBO J* 2015;34:169–183 (DOI **10.15252/embj.201489455** ✔). Sistema de resistência ampla; usa metilação pra distinguir eu × invasor (seção 2).
  - **DISARM** — Ofir et al., *Nat Microbiol* 2018;3:90–98 (DOI **10.1038/s41564-017-0051-0** ✔). O nome já entrega a origem: "**d**efense **i**sland **s**ystem **a**ssociated with **r**estriction-**m**odification" — foi achado morando numa ilha de defesa.
  - **Zorya** — um dos sistemas de Doron et al. 2018; monta peças parecidas com o **motor do flagelo** bacteriano (domínios MotA/MotB) e atua na membrana. Os sistemas de 2018 foram batizados com nomes de **divindades protetoras** das mitologias do mundo (Zorya, eslava; Kiwa, maori; Druantia, gaulesa; Wadjet, egípcia…) — cor pra legenda.
  - **CBASS** — Cohen et al., *Nature* 2019;574:691–695 (DOI **10.1038/s41586-019-1605-5** ✔). Sistema de sinalização por oligonucleotídeos cíclicos: a enzima dele é **parente da cGAS**, o alarme antiviral das **nossas** células (Whiteley et al., *Nature* 2019 — enzimas bacterianas tipo-cGAS produzem os sinais). Ou seja: parte do nosso sistema imune inato é **parente evolutivo** dessa guerra bacteriana. ⚠️ **Redação corrigida na adjudicação:** homologia entre os componentes está demonstrada; ancestralidade **direta** do sistema contemporâneo inteiro, não — a narração e a legenda usam "parente", nunca "ancestral". Doron et al. já apontavam o mesmo padrão pros domínios TIR (ancestralidade comum da imunidade inata entre bactérias, plantas e animais).

## 6. A CAÇADORA: a bioinformática acha os sistemas

- **A ideia das ilhas (2011):** Makarova, Wolf, Snir & Koonin (*J Bacteriol* 193:6039–6056; DOI **10.1128/jb.05535-11** ✔) formalizaram que os sistemas de defesa **se agrupam em "ilhas de defesa"** no genoma — e que genes desconhecidos morando nessas ilhas são candidatos a sistemas novos ("culpa por associação").
- **O artigo-mãe (2018):** Doron, Melamed, Ofir, Leavitt, Lopatina, Keren, Amitai & **Sorek**, *Science* 359(6379):eaar4120 (DOI **10.1126/science.aar4120** ✔; PMID 29371424). O grupo varreu **>45.000 genomas** de bactérias e arqueias (>120 milhões de genes), listou as famílias de genes enriquecidas **vizinhas** aos sistemas conhecidos, montou 26 candidatos em bactérias-modelo e testou um a um contra fagos: **9 sistemas antifago novos + 1 sistema antiplasmídeo (Wadjet) = DEZ sistemas de uma vez**, todos validados experimentalmente. A narração diz "dez sistemas de uma vez" — a decomposição 9+1 fica aqui e na legenda.
- **A segunda onda (2022):** Millman et al., *Cell Host & Microbe* 30:1556–1569 — mais **21 sistemas novos** achados pelo mesmo princípio das ilhas.
- **As ferramentas de varredura (o que o público pode rodar):**
  - **DefenseFinder** — Tesson et al., *Nat Commun* 2022;13:2561 (DOI **10.1038/s41467-022-30269-9** ✔). Programa que detecta automaticamente os sistemas conhecidos num genoma (modelos de famílias de proteínas); o censo dele em 21.738 genomas achou **113.955 sistemas**. Versão web: defensefinder.mdmlab.fr (conferido no recurso oficial).
  - **PADLOC** — Payne et al., *Nucleic Acids Res* 2021;49:10868–10878 (DOI **10.1093/nar/gkab883** ✔; PMID 34606606). Localiza sistemas por modelos de Markov (HMMs) + regras de vizinhança/completude; o servidor web (padloc.otago.ac.nz) traz resultados **pré-computados de >230.000 genomas** e >180 definições de sistemas.
  - É isso que a sequência animada do Beat 6 mostra, simplificado: **varrer a fita → acender os conhecidos → os vizinhos acendem juntos (a ilha) → o desconhecido da ilha é marcado como suspeito → validado, vira sistema novo.** A simplificação é honesta: os programas reais trabalham com modelos estatísticos das proteínas (não com "luzes"), e a descoberta exige o teste experimental depois — os dois cuidados estão neste dossiê e na legenda (fato × ilustração).

## 7. OS NÚMEROS TRAVADOS (tela e narração usam só estes, com estes referentes)

| Número | Referente exato | Fonte |
|---|---|---|
| **10²³** | Infecções virais **por segundo** nos oceanos (a maioria em micróbios/bactérias). Na tela: número gigante com o referente no mesmo quadro | Suttle, *Nat Rev Microbiol* 2007 |
| **~20% por dia** | Fração da **biomassa microbiana do oceano** morta por vírus a cada dia (só dossiê/legenda) | Suttle 2007 |
| **83% / 84%** | Genomas com sistemas **RM** — o sistema mais comum: **83%** dos 21.738 genomas (censo DefenseFinder) e **84%** dos 3.895 genomas completos (levantamento ampliado). A legenda usa o de Tesson (83%, 21.738) | Tesson et al. 2022 · Millman et al. 2022 (atribuições separadas — corrigido na adjudicação) |
| **>150** | Sistemas de defesa no catálogo atual do DefenseFinder (**152**) — narração: "mais de 150 sistemas" | Recurso DefenseFinder (MDM Lab), ~2024/25 |
| **~5–6** | Sistemas de defesa **por genoma, em média** (5,2 em Tesson; 5,8 em Millman; faixa por genoma: 0–57) — narração: "a média fica entre cinco e seis sistemas por genoma" | Tesson et al. 2022; Millman et al. 2022 |
| **45 mil** | Genomas minerados por Doron et al. 2018 | Doron et al., *Science* 2018 |
| **10 de uma vez** | Sistemas novos validados num estudo só: **9 antifago + 1 antiplasmídeo** | Doron et al., *Science* 2018 |
| **94,3%** | Das enzimas de restrição comerciais (214/227) às quais o DNA modificado do fago T4 **resiste** (só dossiê) | *Front Microbiol* 2020 |

## 8. As estruturas reais (o que a produção renderiza)

- **PDB 1ERI — EcoRI abraçada no DNA**: complexo da endonuclease EcoRI com o DNA no sítio de reconhecimento (raios X, 2,5 Å; Kim et al., *Science* 1990; RCSB ✔ verificado nesta sessão). É o render da "tesoura" no Beat 3: a enzima real, na sequência real (GAATTC).
- ❌ **Metiltransferase (o carimbo sendo aplicado) — NÃO usar a candidata da v1:** a entrada **PDB 1HMY** é a M.HhaI **só com o cofator SAM, sem DNA** (Cheng et al., *Cell* 1993 — conferido no RCSB na adjudicação), e a M.HhaI é de **outro sistema** (*H. haemolyticus*, reconhece GCGC) — a parceira da EcoRI é a **M.EcoRI**. O complexo com DNA e a base virada pra fora (*base flipping*) é outra entrada, **1MHT** (Klimasauskas et al., *Cell* 1994 — conferido no RCSB), mas continua sendo M.HhaI, de outro sistema. **Decisão:** o carimbo do Beat 3 é **esquemático** (animação nossa sobre a fita); o único render real do beat é a EcoRI (1ERI).
- ✅ **Cas9 (Beat 4, opcional) — entrada CONFIRMADA:** **PDB 4UN3** = Cas9 de *Streptococcus pyogenes* com RNA-guia e DNA-alvo contendo PAM (Anders et al., *Nature* 2014 — conferido no RCSB). Pode renderizar como **exemplo** de Cas9 reconhecendo o alvo (identificar como exemplo: a Cas9 do ensaio de 2007 era de *S. thermophilus*). O beat funciona sem ele (arquivo de fichas + RNA-guia).

## 9. O que NÃO afirmar neste vídeo

- ❌ Não dizer que o DNA invasor é cortado "em segundos" como medida: *in vivo* a restrição age rápido (escala de minutos) — a narração evita cravar tempo ("picotado antes de se instalar") e o disclaimer cobre a compressão dramatúrgica.
- ❌ Não atribuir a "senha de metilação" a todos os sistemas: ela é do **RM** (e, por reinvenção, do BREX). O CRISPR usa **memória de sequência**, não carimbo — o roteiro separa as duas lógicas.
- ❌ Não dizer que toda bactéria tem CRISPR (minoria das bactérias) nem que toda bactéria tem os 150 sistemas (o catálogo é da biosfera; cada genoma carrega ~5).
- ❌ Não chamar DefenseFinder/PADLOC de "IA" no sentido de rede neural: são bioinformática clássica (modelos de famílias de proteínas/HMMs e regras genômicas). A camada "computador caça sistema" é verdadeira sem inflar o método.
- ❌ Nada de promessa médica/antibiótico: terapia com fagos é contexto real da área, mas **não** entra neste vídeo (fica pra episódio próprio, com guardrail de saúde).
