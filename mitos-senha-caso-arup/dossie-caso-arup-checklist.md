# Dossiê — O caso Arup (deepfake de HK$ 200 milhões) + Checklist anti-golpe

**Material do episódio "Mitos da IA — Ep. 4: a IA que 'quebra qualquer senha'"** (palavra-chave SENHA)
Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas

---

## 1. Linha do tempo do caso

- **Janeiro de 2024** — Um funcionário do financeiro da Arup, em Hong Kong, recebe uma mensagem atribuída ao diretor financeiro (CFO) da empresa, falando de uma **transação secreta e urgente**.
- O funcionário **desconfia** — acha que pode ser phishing. Para tirar a dúvida, participa de uma **videochamada** com o suposto CFO e outros "colegas".
- Na chamada, ele vê e ouve as pessoas que conhecia — e relaxa. Seguindo as instruções, faz **15 transferências** para **5 contas bancárias** diferentes.
- **Total transferido: HK$ 200 milhões** (cerca de US$ 25,6 milhões na época).
- **Dias depois**, ao confirmar um detalhe com a matriz, descobre que **ninguém tinha pedido dinheiro nenhum**: na videochamada, **ele era a única pessoa de verdade** — todos os outros participantes eram **deepfakes** (imagem e voz recriadas por IA a partir de vídeos públicos dos executivos reais).
- **2 de fevereiro de 2024** — A Polícia de Hong Kong apresenta o caso em coletiva de imprensa (superintendente Baron Chan) — ainda sem nomear a empresa.
- **16 de maio de 2024** — A **Arup confirma publicamente** (via CNN) que foi a empresa vítima do golpe.

## 2. O que a polícia disse (Hong Kong, 02/02/2024)

- Foram **15 transferências**, somando **HK$ 200 milhões**, para **5 contas** diferentes.
- Os golpistas recriaram **imagem e voz** dos executivos a partir de **material público** (vídeos e áudios disponíveis).
- O funcionário **suspeitou de phishing no início** — a videochamada foi o que o convenceu de que era verdade.
- A investigação seguia em andamento; o caso foi apresentado como alerta público sobre deepfakes em golpes financeiros.

## 3. O que a empresa confirmou (Arup, via CNN, 16/05/2024)

- A Arup confirmou que foi vítima de fraude com **vozes e imagens falsas** geradas por IA.
- **Nenhum sistema interno da empresa foi comprometido** — não houve invasão de computadores, servidores ou contas da empresa.
- A empresa notificou as autoridades e cooperou com a investigação.

## 4. O que NÃO aconteceu (desfazendo a manchete)

- ❌ **A IA NÃO invadiu nenhum sistema** da empresa. Não houve "hack" técnico.
- ❌ **Nenhuma senha foi quebrada** e nenhuma criptografia foi vencida — nem neste caso, nem por força bruta: uma chave **AES-256** tem 2²⁵⁶ ≈ **1,2×10⁷⁷ combinações** possíveis (cálculo matemático direto); testar uma por uma é inviável.
- ❌ **O funcionário não foi descuidado**: ele desconfiou, questionou — e foi vencido por uma encenação completa, com rosto e voz de pessoas reais.
- ✅ O que aconteceu tem nome antigo, de antes da IA: **engenharia social** — convencer uma pessoa a abrir a porta, em vez de arrombar a fechadura. A IA só tornou a encenação muito mais convincente.

## 5. O alerta oficial (FBI/IC3, 03/12/2024)

O FBI publicou o alerta **PSA I-120324-PSA — "Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud"** (fbi.gov), listando o que criminosos já fazem com IA generativa:

- **Textos de golpe sem erros de gramática**, em vários idiomas, em grande escala (o "português errado" deixou de ser sinal de golpe).
- **Clonagem de voz** de parentes a partir de amostras curtas de áudio público — o "parente em crise" pedindo dinheiro.
- **Vídeos e videochamadas em tempo real** com supostos executivos da empresa.
- **Perfis e documentos falsos** convincentes para investimentos, empregos e relacionamentos.

E o outro lado: a IA também defende. Em 2024, o agente **Big Sleep** (Google Project Zero + Google DeepMind) encontrou uma **vulnerabilidade real e desconhecida no SQLite**; ela foi reportada aos desenvolvedores e **corrigida no mesmo dia**, antes de chegar a qualquer versão pública (Google Project Zero, 01/11/2024).

---

## 6. Checklist de proteção (baseado nas dicas do FBI)

1. **Verificação em duas etapas (2FA) ligada em tudo** — e-mail, banco, redes sociais. Prefira aplicativo autenticador ou chave física (passkey) em vez de SMS.
2. **Pedido urgente de dinheiro = desligue e ligue de volta** no número que você já tinha salvo — nunca no número que veio na mensagem/chamada suspeita. Urgência é a ferramenta do golpista.
3. **Palavra-código secreta da família**: combine uma palavra ou frase que só vocês sabem. Se um "parente" pedir dinheiro por voz ou vídeo, peça a palavra-código. *(Dica literal do alerta do FBI.)*
4. **Desconfie de segredo + pressa**: "transação sigilosa, não conte a ninguém, é pra agora" é o roteiro clássico — na empresa e na família.
5. **Limite sua exposição pública de voz e imagem**: cada vídeo público seu é matéria-prima potencial para clonagem. Não é paranoia — é o insumo que o golpe usa.
6. **Confirme por um segundo canal**: mensagem estranha no WhatsApp? Ligue. E-mail do chefe? Confirme pessoalmente ou por outro aplicativo.
7. **No trabalho**: transferência fora do fluxo normal exige confirmação independente — por escrito, em sistema, com segunda pessoa. Nenhuma videochamada substitui o processo.

---

## Fontes (todas lidas na íntegra)

- Polícia de Hong Kong — coletiva de imprensa de 02/02/2024 (superintendente Baron Chan). Cobertura: South China Morning Post e The Guardian (fev/2024).
- CNN — "British engineering giant Arup revealed as $25 million deepfake scam victim", 16/05/2024. https://www.cnn.com/2024/05/16/tech/arup-deepfake-scam-loss-hong-kong-intl-hnk
- FBI/IC3 — Public Service Announcement I-120324-PSA, "Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud", 03/12/2024. https://www.fbi.gov/investigate/cyber/alerts/2024/criminals-use-generative-artificial-intelligence-to-facilitate-financial-fraud
- Google Project Zero / Google DeepMind — "From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code", 01/11/2024. https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html
- Chave AES-256: 2²⁵⁶ ≈ 1,2×10⁷⁷ combinações — cálculo matemático direto.

*FATO × ILUSTRAÇÃO: os fatos acima vêm das fontes citadas. Não existe registro público da videochamada real do caso Arup — as cenas da chamada no vídeo do canal são ilustrações criadas pela Databiomics. Conteúdo de divulgação científica.*
