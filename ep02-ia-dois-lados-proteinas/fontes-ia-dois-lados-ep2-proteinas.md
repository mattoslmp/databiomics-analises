# Fontes — "IA: Os Dois Lados" Ep. 2: A IA que desenha proteínas (etapa 1, 2026-12-28)

Regra da casa: cada fato abaixo foi lido na fonte indicada (resumo/texto do
artigo ou documento oficial); todo número que entra no roteiro tem fonte na
tela no mesmo beat. Bloco de risco: SOMENTE risco/governança/política —
nenhum detalhe técnico que facilite dano.

**Enquadramento (decisão do Leandro, 28/12 ~15:25 e ~15:34):** o bloco de
biologia que estava dentro do Ep. 1 (anticorpos de novo × Urbina × BWC ×
triagem de DNA) foi SEPARADO e vira o NÚCLEO deste Ep. 2 — o episódio é
enquadrado explicitamente como "questão de guerra, questão de arma
biológica — e o outro lado": a engenharia de proteínas e de vias
biossintéticas como arma potencial × como remédio e fábrica do bem.
TerpenoScanner NÃO entra (embargo até o artigo sair).

## BLOCO A — A FERRAMENTA: IA QUE DESENHA PROTEÍNAS

1. **RFdiffusion (Watson et al., Nature 2023)** — Joseph L. Watson, David
   Juergens, Nathaniel R. Bennett et al. (grupo de David Baker, Univ. de
   Washington), "De novo design of protein structure and function with
   RFdiffusion", *Nature* 620(7976):1089–1100 (ago/2023).
   DOI 10.1038/s41586-023-06415-8 · PMID 37433327.
   O que fizeram: ajustaram (fine-tuning) a rede de predição de estrutura
   RoseTTAFold numa tarefa de "desfazer ruído" (denoising) e obtiveram um
   modelo generativo de esqueletos de proteínas — desenha monômeros,
   ligantes (binders), oligômeros simétricos e arcabouços de sítios ativos
   de enzimas a partir de especificações simples. Centenas de desenhos
   caracterizados experimentalmente; a estrutura por crio-EM de um ligante
   desenhado ligado à hemaglutinina da influenza saiu quase idêntica ao
   modelo desenhado.
   Fonte: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/37433327/

2. **Anticorpos desenhados de novo (Bennett et al., Nature 2026)** —
   Nathaniel R. Bennett, Joseph L. Watson, Robert J. Ragotte et al. (grupo
   de David Baker), "Atomically accurate de novo design of antibodies with
   RFdiffusion", *Nature* 649(8095):183–193 (jan/2026; epub 5 nov. 2025).
   DOI 10.1038/s41586-025-09721-5 · PMID 41193805.
   (= fato 22 do dossiê do Ep. 1, REVERIFICADO aqui no resumo do PubMed.)
   RFdiffusion ajustado p/ anticorpos + triagem por yeast display geraram
   do zero VHHs, scFvs e anticorpos completos que se ligam a epítopos
   escolhidos pelo usuário com precisão atômica; VHHs caracterizados p/ 4
   epítopos relevantes a doenças; crio-EM confirmou a pose de ligação
   (hemaglutinina da influenza e toxina B de *C. difficile*, TcdB) e a
   precisão atômica dos CDRs; afinidade inicial modesta (dezenas a centenas
   de nM) e maturação por OrthoRep levou a ligantes de um dígito nanomolar.
   Segundo os autores, são os primeiros anticorpos de novo validados
   estruturalmente.
   Fonte: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/41193805/

## BLOCO B — ENZIMAS SOB MEDIDA (o bem)

3. **A bactéria que come plástico (Yoshida et al., Science 2016)** —
   Shosuke Yoshida et al. (Keio/Kyoto Institute of Technology), "A bacterium
   that degrades and assimilates poly(ethylene terephthalate)", *Science*
   351(6278):1196–1199 (2016). DOI 10.1126/science.aad6359 · PMID 26965627.
   De 250 amostras ambientais coletadas numa usina de reciclagem de
   garrafas PET em Sakai (Japão), isolaram a *Ideonella sakaiensis* 201-F6,
   que usa PET como fonte principal de carbono e energia com DUAS enzimas:
   a PETase quebra o PET em MHET e a MHETase quebra o MHET em ácido
   tereftálico e etilenoglicol. Um filme fino de PET de baixa
   cristalinidade foi quase todo degradado em ~6 semanas a 30 °C.
   Fontes: PubMed https://pubmed.ncbi.nlm.nih.gov/26965627/ · AAAS/Science
   (notícia oficial da revista) https://www.aaas.org/news/science-newly-identified-bacteria-break-down-tough-plastic

4. **A enzima turbinada por IA (Lu et al., Nature 2022)** — Hongyuan Lu,
   Daniel J. Diaz et al. (UT Austin, grupo de Hal Alper/Andrew Ellington),
   "Machine learning-aided engineering of hydrolases for PET
   depolymerization", *Nature* 604(7907):662–667 (2022).
   DOI 10.1038/s41586-022-04599-z · PMID 35478237.
   Um algoritmo de machine learning baseado em estrutura (MutCompute, rede
   convolucional 3D) propôs mutações na PETase: a variante FAST-PETase tem
   5 mutações sobre a enzima selvagem e despolimerizou quase por completo,
   em 1 semana, PET pós-consumo sem tratamento de 51 produtos diferentes;
   os autores demonstraram ainda a reciclagem em ciclo fechado (quebrar o
   PET e ressintetizar PET dos monômeros recuperados).
   Fonte: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/35478237/

## BLOCO C — VIAS BIOSINTÉTICAS VIRAM FÁBRICAS (o bem)

5. **O começo de tudo: insulina de bactéria (Goeddel et al., PNAS 1979)** —
   David V. Goeddel et al. (Genentech/City of Hope), "Expression in
   Escherichia coli of chemically synthesized genes for human insulin",
   *PNAS* 76(1):106–110 (1979). DOI 10.1073/pnas.76.1.106 · PMID 85300.
   Genes sintéticos das cadeias A e B da insulina humana, desenhados e
   fabricados quimicamente, foram expressos em *E. coli* — a bactéria virou
   fábrica de um remédio humano. Desdobramento: a insulina humana
   recombinante (Humulin) foi aprovada em 1982 e virou o primeiro remédio
   de DNA recombinante do mundo (revisão histórica de Arthur D. Riggs, um
   dos autores: "Making, Cloning, and the Expression of Human Insulin
   Genes in Bacteria: The Path to Humulin", PMC8152450).
   Fontes: PubMed https://pubmed.ncbi.nlm.nih.gov/85300/ · texto completo
   (PMC382885) — PRINT da 1ª página obtido (ver seção de prints).

6. **Levedura fabricando remédio de malária (Ro et al., Nature 2006)** —
   Dae-Kyun Ro, Eric M. Paradise et al. (grupo de Jay Keasling, Berkeley),
   "Production of the antimalarial drug precursor artemisinic acid in
   engineered yeast", *Nature* 440(7086):940–943 (2006).
   DOI 10.1038/nature04640 · PMID 16612385.
   Engenharia da via do mevalonato + a enzima ADS da planta *Artemisia
   annua* + uma nova citocromo P450 (CYP71AV1, que oxida o
   amorfa-4,11-dieno em três passos) fizeram a levedura *S. cerevisiae*
   produzir até 100 mg/L de ácido artemisínico — o precursor imediato da
   artemisinina, remédio essencial contra malária multirresistente, caro e
   em falta na época.
   Fonte: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/16612385/

7. **Da bancada à indústria (Paddon et al., Nature 2013)** — Chris J.
   Paddon et al. (Amyris/Keasling), "High-level semi-synthetic production
   of the potent antimalarial artemisinin", *Nature* 496(7446):528–532
   (2013). DOI 10.1038/nature12051 · PMID 23575629.
   A via completa na levedura chegou a 25 g/L de ácido artemisínico (contra
   1,6 g/L das tentativas anteriores) e os autores desenvolveram o processo
   químico escalável até a artemisinina; toda a propriedade intelectual foi
   cedida gratuitamente (royalty-free) p/ produção industrial pela Sanofi,
   como fonte estável do remédio.
   Fonte: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/23575629/

## BLOCO D — O OUTRO LADO (risco e governança — NADA de detalhe técnico)

8. **A IA de remédios virada do avesso (Urbina et al., 2022)** — Fabio
   Urbina, Filippa Lentzos, Cédric Invernizzi & Sean Ekins (Collaborations
   Pharmaceuticals), "Dual use of artificial-intelligence-powered drug
   discovery", *Nature Machine Intelligence* (mar/2022).
   DOI 10.1038/s42256-022-00465-9. (= fato 19 do dossiê do Ep. 1.)
   Os autores inverteram o próprio software de descoberta de fármacos,
   premiando toxicidade em vez de segurança: em menos de 6 horas, gerou
   ~40.000 moléculas acima do limiar de toxicidade definido, incluindo
   análogos do agente nervoso VX. Experimento de ALERTA, apresentado na
   conferência Spiez CONVERGENCE; os autores NÃO sintetizaram nada.
   Fonte: o próprio artigo (DOI acima).

9. **A mesma levedura, a molécula controlada (Galanie et al., Science
   2015)** — Stephanie Galanie, Kate Thodey, Isis J. Trenchard, Maria
   Filsinger Interrante & Christina D. Smolke (Stanford), "Complete
   biosynthesis of opioids in yeast", *Science* 349(6252):1095–1100
   (2015). DOI 10.1126/science.aac9373 · PMID 26272907.
   A MESMA engenharia de vias do bloco C, levada ao limite: levedura
   produzindo, a partir de açúcar, tebaína (21 atividades enzimáticas de
   plantas, mamíferos, bactérias e da própria levedura) e hidrocodona
   (23). Prova de princípio — os próprios autores: "grandes obstáculos
   restam antes de otimização e escala". PONTO DE GOVERNANÇA (do resumo do
   artigo): todo o trabalho foi feito num laboratório licenciado e seguro
   p/ substâncias controladas. Na época, a publicação abriu debate público
   entre especialistas sobre o risco de versões "caseiras" da tecnologia —
   os cientistas levantaram a questão junto com o resultado (cobertura:
   Phys.org/Stanford e The Scientist, ago/2015).
   Uso no roteiro: SÓ o enquadramento — a mesma fábrica de moléculas pode
   mirar remédio essencial ou substância controlada; por isso existe
   licença, laboratório seguro e debate de governança. NENHUM detalhe de
   via, gene ou condição de cultivo.
   Fontes: resumo no PubMed (lido) https://pubmed.ncbi.nlm.nih.gov/26272907/
   · texto completo (PMC4924617) — PRINT da 1ª página obtido.

10. **A proibição sem fiscal (BWC, 1975)** — (= fato 20 do dossiê do
    Ep. 1.) A Convenção de Armas Biológicas está em vigor desde 26 mar.
    1975 e proíbe desenvolver, produzir, estocar ou adquirir agentes
    biológicos e toxinas p/ fins hostis — MAS não tem mecanismo de
    verificação nem organização fiscalizadora (diferente da Convenção de
    Armas Químicas, que tem a OPAQ).
    Fonte: UNODA/BWC ISU (2023), via dossiê do Ep. 1.

11. **A trava na porta da fábrica de DNA (triagem de síntese)** —
    (= fato 21 do dossiê do Ep. 1 + IGSC verificado nesta etapa.)
    (a) EUA: o "US Framework for Nucleic Acid Synthesis Screening"
    (OSTP/Casa Branca, 29 abr. 2024) exige que pesquisa com dinheiro
    federal compre DNA sintético só de fornecedores que triam pedidos
    contra "sequências de preocupação" e verificam o cliente. Nuance de
    vigência registrada no Ep. 1: EO 14110 revogada em jan/2025 e revisão
    pedida em mai/2025 — no roteiro, não afirmar status jurídico além do
    documentado.
    **ATUALIZAÇÃO (adjudicação pós-revisão, 28/12/2026):** o quadro
    mudou — a Casa Branca lançou em 5/11/2026 a nova Política Nacional
    de Triagem de Síntese de Ácidos Nucleicos (NSTM-6, sob a EO 14292)
    e o NIH publicou o aviso NOT-OD-27-007 em 13/11/2026: quem recebe
    dinheiro federal comprará ácidos nucleicos só de "Adherent
    Suppliers" (verificação de cliente + triagem por verificador
    validado pelo NIST) até 13/7/2027 (equipamento de bancada até
    11/10/2027); na implementação plena a política SUBSTITUI o
    Framework de 2024; até lá seguem NOT-OD-25-012 e a orientação HHS
    de 2023. A F31 do roteiro revisado usa esta versão. Fontes: NIH
    https://grants.nih.gov/grants/guide/notice-files/not-od-27-007.html
    · digest WashU Research News (23/11/2026).
    (b) Indústria: o consórcio IGSC (International Gene Synthesis
    Consortium) mantém o Harmonized Screening Protocol — as empresas
    membros triam CADA pedido de gene contra o Regulated Pathogen Database
    (listas de agentes/toxinas regulados: EUA, Australia Group, UE) e
    fazem verificação de cliente, com guarda de registros por 8 anos.
    Fontes: Johns Hopkins Center for Health Security, Gene Synthesis
    Screening Information Hub · documento OPCW/Hart sobre o protocolo IGSC
    https://www.opcw.org/documents/john-hart-sipri · Council on Strategic
    Risks (2024) https://councilonstrategicrisks.org/2024/05/07/supporting-follow-up-screening-for-flagged-nucleic-acid-synthesis-orders/

## BLOCO E — NOSSA DEMO (código executado nesta etapa)

12. **ESM2 + classificador de famílias + via no KEGG** — código próprio
    executado em 2026-12-28: `esm2_familias_vias.py`
    (hidden_files/ia-dois-lados-ep2/; log: execucao.log; resultados:
    resultados_ep2.json).
    Método: embeddings do ESM2 t12 (35M) de proteínas reais revisadas do
    UniProt de 4 famílias (globinas, citocromos P450, quinases, lisozimas),
    regressão logística e centróide mais próximo em teste estratificado
    70/30 que o classificador nunca viu; mapa PCA dos embeddings; consulta
    real à API do KEGG (via map00909 da artemisinina).
    Fonte do modelo: Lin, Z. et al. (2023), "Evolutionary-scale prediction
    of atomic-level protein structure with a language model", *Science*
    379(6637):1123–1130. DOI 10.1126/science.ade2574.
    RESULTADOS REAIS (execução de 2026-12-28, log execucao.log):
    - Dataset: 160 proteínas (40 por família; baixadas 80/família do
      UniProt, só revisadas; treino 112 / teste 48, estratificado, seed 42).
    - Regressão logística no teste: **97,9% (47 de 48)** — acaso = 25%.
      Acurácia balanceada 97,9%. Centróide mais próximo: também 97,9%.
      Único erro: 1 lisozima classificada como globina (matriz de confusão
      no JSON). Por classe: P450 e quinases 100%/100% (precisão/recall);
      globinas 92%/100%; lisozimas 100%/92%.
    - PROVA: acurácia recontada do predicoes.csv em Python puro =
      0,9792 = sklearn. ✔
    - Mapa PCA: PC1 26,8% + PC2 23,3% = 50,2% da variância
      (mapa_embeddings_pca.png).
    - KEGG (Parte 2, recorrida após correção de endpoint — a 1ª versão
      falhou: find/enzyme com vírgula crua = HTTP 400 e a entrada-resumo
      da via não lista compostos; desenho refeito PELO COMPOSTO, log
      execucao-parte2.log):
      · via de referência map00909 "Sesquiterpenoid and triterpenoid
        biosynthesis";
      · ácido artemisínico = C20309 ("Artemisinate; Artemisinic acid") →
        enzima EC 1.14.14.114; reações R10025, R10026;
      · amorfa-4,11-dieno = C16028 → enzimas EC 1.14.14.114 e EC
        4.2.3.24; reações R07630, R10023, R10026;
      · nome oficial EC 1.14.14.114 no KEGG: "amorpha-4,11-diene
        12-monooxygenase; CYP71AV1" — a MESMA P450 do artigo de Ro 2006;
      · nome oficial EC 4.2.3.24: "amorpha-4,11-diene synthase" — a ADS
        do mesmo artigo. As duas enzimas da levedura de 2006 são
        exatamente os dois ECs que o KEGG devolve p/ a cadeia.

## PRINTS DOS ARTIGOS (p/ as cenas da Etapa 2)

Obtidos nesta etapa (PDF real do artigo → 1ª página renderizada), em
hidden_files/ia-dois-lados-ep2/prints/:
- print-artigo-galanie2015-01.png — Galanie et al., Science 2015 (PMC4924617)
- print-artigo-goeddel1979-1.png — Goeddel et al., PNAS 1979 (PMC382885)

PENDENTES de captura via navegador (o ambiente desta etapa não renderiza
páginas web; as editoras/PMC bloqueiam download direto por robô). Capturar
a página do PubMed de cada um (padrão print-pubmed-* da casa):
- Bennett 2026 → https://pubmed.ncbi.nlm.nih.gov/41193805/
- Watson 2023 → https://pubmed.ncbi.nlm.nih.gov/37433327/
- Lu 2022 → https://pubmed.ncbi.nlm.nih.gov/35478237/
- Yoshida 2016 → https://pubmed.ncbi.nlm.nih.gov/26965627/
- Ro 2006 → https://pubmed.ncbi.nlm.nih.gov/16612385/
- Paddon 2013 → https://pubmed.ncbi.nlm.nih.gov/23575629/
- Urbina 2022 → página do artigo via DOI 10.1038/s42256-022-00465-9

— Fim. Total: 12 fatos verificados (2 ferramenta + 2 enzimas + 3 vias +
4 risco/governança + 1 demo própria).
