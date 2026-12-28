# -*- coding: utf-8 -*-
"""
Arquiteturas da IA — Ep. 3: As cabeças de atenção
=================================================
Programa completo e executável de ponta a ponta. Ele faz duas coisas:

PARTE 1 — A CONTA, DO ZERO (NumPy):
    Implementa uma cabeça de atenção (atenção por produto escalar escalonado,
    Vaswani et al., 2017) a partir de uma sequência curta de proteína:
    monta Q, K e V, calcula os escores QK^T, divide por sqrt(d_k), aplica o
    softmax, mostra a matriz de atenção resultante (quem olha pra quem) E a
    SAÍDA da cabeça: A @ V — cada posição recebe a combinação dos valores V
    ponderada pela atenção (é essa saída que segue adiante na rede).
    Os pesos desta parte são fixos (semente 42) e NÃO treinados: é a mecânica
    da conta, isolada, para enxergar cada passo.

PARTE 2 — O MODELO DE VERDADE (ESM2, pesos reais treinados):
    Roda o ESM2 de 35 milhões de parâmetros (facebook/esm2_t12_35M_UR50D)
    sobre um conjunto de 20 estruturas reais com estrutura resolvida (PDB;
    19 sequências distintas — 1LYZ e 1AKI são a mesma lisozima), extrai as
    matrizes de atenção REAIS das 12 camadas x 20 cabeças e mede, para cada
    cabeça com pelo menos 100 arcos de alta confiança, que fração da atenção
    forte (alpha > 0,3) cai em pares de resíduos que se TOCAM na estrutura
    3D real, comparando com a frequência de fundo dos contatos.

    MÉTODO — ADAPTAÇÃO EXPRESSA de Vig et al. (2021): este programa NÃO
    reproduz o pipeline integral de Vig et al.; ele ADAPTA o método deles
    a um conjunto pequeno de estruturas, com estas regras explícitas:
      - contato = distância C-beta--C-beta <= 8 Å (na glicina, que não tem
        C-beta, usa-se o C-alfa) — a convenção de C-beta é a de Rao et al.
        (2021); Vig et al. descrevem o contato pela distância entre
        resíduos no 3D com o mesmo limiar de 8 Å;
      - só contam pares com |i - j| >= 6 posições na sequência;
      - a diagonal (i == j) é excluída de todos os arcos;
      - atenção "forte" (arco de alta confiança) = alpha > 0,3;
      - só entram no ranking cabeças com >= 100 arcos fortes;
      - resíduo não-glicina SEM C-beta no arquivo é marcado INVÁLIDO e
        todos os pares que o envolvem são excluídos da análise de
        contatos (numerador, denominador e arcos), de forma consistente;
      - em arquivos NMR com vários modelos, usa-se SÓ o MODELO 1;
      - em átomos com localização alternativa (altLoc), usa-se a
        conformação de MAIOR OCUPAÇÃO, por resíduo e por átomo;
      - resíduos com código de inserção (ex.: 42, 42A, 42B) são tratados
        como resíduos distintos.

PROVAS (segunda implementação, independente):
    - Parte 1: a linha 0 da matriz de atenção é recalculada com laços
      explícitos, multiplicação por multiplicação, e comparada com o
      resultado vetorizado; e a soma de cada linha do softmax é
      conferida (= 1).
    - Parte 2: o número da melhor cabeça é recontado com uma segunda
      implementação com laços explícitos sobre os pares, e comparado.

Fontes:
    - Vaswani et al. (2017) "Attention Is All You Need", arXiv:1706.03762
      (modelo base: d_model = 512, h = 8 cabeças, d_k = d_v = 64).
    - Vig et al. (2021) "BERTology Meets Biology: Interpreting Attention
      in Protein Language Models", ICLR 2021 (arXiv:2006.15222): nas
      cabeças mais alinhadas, até 63,2% (ProtBert-BFD) da atenção de alta
      confiança cai em contatos, contra 1,3% de frequência de fundo.
    - Rao et al. (2021) "Transformer protein language models are
      unsupervised structure learners", ICLR 2021 (bioRxiv
      10.1101/2020.12.15.422761): contatos extraídos da atenção do ESM-1b;
      convenção de contato por C-beta.
    - Lin et al. (2023) ESM2, Science 379:1123-1130,
      DOI 10.1126/science.ade2574.
    - Estruturas: Protein Data Bank (os 20 códigos listados em PDBS).

Uso:  python atencao_cabeca.py
Saída: imprime todos os números usados no episódio e salva
       resultados_ep3.json + matrizes_ep3.npz nesta pasta.
       Os arquivos PDB e os pesos do modelo são baixados na 1ª execução
       e reutilizados do cache nas seguintes.
"""

import json
import math
import os
import urllib.request

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------------
# PARTE 1 — A CONTA, DO ZERO
# ----------------------------------------------------------------------------

AMINOACIDOS = "ACDEFGHIKLMNPQRSTVWY"

# Os 8 primeiros resíduos da lisozima (a proteína-ponte do episódio):
# K V F G R C E L
SEQ_CURTA = "KVFGRCEL"
D_K = 8          # dimensão das consultas e das chaves nesta demonstração
SEMENTE = 42     # pesos fixos e reproduzíveis (NÃO treinados — só a mecânica)


def softmax_por_linha(M):
    """Softmax linha a linha, com o truque de estabilidade (subtrai o máximo)."""
    M = M - M.max(axis=1, keepdims=True)
    E = np.exp(M)
    return E / E.sum(axis=1, keepdims=True)


def parte1():
    print("=" * 72)
    print("PARTE 1 — A CONTA, DO ZERO (pesos fixos, sem treino: só a mecânica)")
    print("=" * 72)
    rng = np.random.default_rng(SEMENTE)

    # X: cada aminoácido vira um vetor one-hot de 20 posições (a "identidade"
    # de cada resíduo; num modelo de verdade, esta entrada é o embedding
    # aprendido — aqui ela é deliberadamente simples para a conta caber na tela).
    X = np.zeros((len(SEQ_CURTA), 20))
    for i, aa in enumerate(SEQ_CURTA):
        X[i, AMINOACIDOS.index(aa)] = 1.0

    # As três projeções que criam consultas, chaves e valores:
    Wq = rng.normal(0, 0.5, size=(20, D_K))
    Wk = rng.normal(0, 0.5, size=(20, D_K))
    Wv = rng.normal(0, 0.5, size=(20, D_K))

    Q = X @ Wq          # (8, d_k) — "o que cada resíduo procura"
    K = X @ Wk          # (8, d_k) — "o que cada resíduo anuncia"
    V = X @ Wv          # (8, d_k) — "o que cada resíduo entrega"

    escores = Q @ K.T                       # (8, 8) — QK^T
    escalonados = escores / math.sqrt(D_K)  # divide por sqrt(d_k)
    A = softmax_por_linha(escalonados)      # a matriz de atenção

    # A SAÍDA DA CABEÇA: cada posição recebe a combinação dos valores V
    # ponderada pela atenção que ela deu a cada posição (A @ V).
    SAIDA = A @ V                           # (8, d_k)

    print(f"Sequência curta: {SEQ_CURTA}  ({len(SEQ_CURTA)} resíduos)")
    print(f"d_k = {D_K}   sqrt(d_k) = {math.sqrt(D_K):.3f}")
    print("\nEscores QK^T (antes de dividir):")
    print(np.array2string(escores, precision=2, suppress_small=True))
    print("\nEscores escalonados (depois de dividir por sqrt(d_k)):")
    print(np.array2string(escalonados, precision=2, suppress_small=True))
    print("\nMATRIZ DE ATENÇÃO (softmax por linha) — quem olha pra quem:")
    print("       " + "  ".join(f"{aa:>5}" for aa in SEQ_CURTA))
    for i, aa in enumerate(SEQ_CURTA):
        linha = "  ".join(f"{v:5.2f}" for v in A[i])
        print(f"  {aa}  [ {linha} ]")

    print("\nSAÍDA DA CABEÇA (A @ V) — o que cada posição RECEBE no fim:")
    print("cada linha = a mistura dos valores V, ponderada pela atenção "
          "daquela posição")
    for i, aa in enumerate(SEQ_CURTA):
        linha = "  ".join(f"{v:6.2f}" for v in SAIDA[i])
        print(f"  {aa}  [ {linha} ]")
    print("Ex.: a posição 1 (K) não entrega mais só o próprio valor: ela "
          "recebe uma mistura dos valores de todos, com os pesos da "
          "linha 1 da matriz de atenção.")

    # PROVA 1a — soma das linhas do softmax = 1
    somas = A.sum(axis=1)
    print("\n[PROVA 1a] Soma de cada linha da matriz de atenção:")
    print("  " + ", ".join(f"{s:.4f}" for s in somas))
    assert np.allclose(somas, 1.0), "softmax não somou 1!"

    # PROVA 1b — segunda implementação: recalcula a linha 0 com laços
    # explícitos, multiplicação por multiplicação.
    escore_manual = []
    for j in range(len(SEQ_CURTA)):
        s = 0.0
        for d in range(D_K):
            s += Q[0, d] * K[j, d]
        escore_manual.append(s / math.sqrt(D_K))
    m = max(escore_manual)
    exps = [math.exp(s - m) for s in escore_manual]
    total = sum(exps)
    linha0_manual = np.array([e / total for e in exps])
    print("[PROVA 1b] Linha 0 recalculada com laços explícitos:")
    print("  " + ", ".join(f"{v:.4f}" for v in linha0_manual))
    assert np.allclose(linha0_manual, A[0]), "linha 0 manual != linha 0 da matriz!"
    print("  -> confere com a linha 0 da matriz vetorizada. OK")

    # PROVA 1c — a saída da cabeça, posição 0, recalculada com laços:
    saida0_manual = np.zeros(D_K)
    for d in range(D_K):
        s = 0.0
        for j in range(len(SEQ_CURTA)):
            s += A[0, j] * V[j, d]
        saida0_manual[d] = s
    assert np.allclose(saida0_manual, SAIDA[0]), "saída posição 0 diverge!"
    print("[PROVA 1c] Saída da posição 0 recalculada com laços: confere.")

    # Quem recebe mais atenção de quem (o maior peso fora da diagonal)
    A_sem_diag = A.copy()
    np.fill_diagonal(A_sem_diag, 0)
    i, j = np.unravel_index(np.argmax(A_sem_diag), A_sem_diag.shape)
    print(f"\nMaior atenção fora da diagonal (pesos sem treino): "
          f"{SEQ_CURTA[i]} (posição {i + 1}) olha para {SEQ_CURTA[j]} "
          f"(posição {j + 1}) com peso {A[i, j]:.2f} — a matriz sai "
          f"relativamente espalhada: sem treino, ainda não há padrão "
          f"aprendido.")

    return {
        "sequencia_curta": SEQ_CURTA,
        "d_k": D_K,
        "sqrt_d_k": round(math.sqrt(D_K), 3),
        "matriz_atencao": [[round(float(v), 4) for v in linha] for linha in A],
        "soma_linhas": [round(float(s), 4) for s in somas],
        "saida_cabeca_A_vezes_V": [[round(float(v), 4) for v in linha]
                                   for linha in SAIDA],
        "maior_fora_diagonal": {"de": SEQ_CURTA[i], "pos_de": int(i + 1),
                                "para": SEQ_CURTA[j], "pos_para": int(j + 1),
                                "peso": round(float(A[i, j]), 4)},
    }


# ----------------------------------------------------------------------------
# PARTE 2 — O MODELO DE VERDADE: ESM2 SOBRE 20 ESTRUTURAS REAIS
# (método = ADAPTAÇÃO de Vig et al. 2021 — ver a declaração no docstring)
# ----------------------------------------------------------------------------

MODELO_ESM2 = "facebook/esm2_t12_35M_UR50D"   # ESM2, 35M de parâmetros
LIMIAR_CONFIANCA = 0.3     # alpha > 0,3 = atenção forte (arco de alta confiança)
MIN_ARCOS = 100            # critério de inclusão no ranking: >= 100 arcos
DIST_MIN_SEQ = 6           # contato exige >= 6 posições de distância na sequência
DIST_MAX_3D = 8.0          # ... e <= 8 Å no espaço (C-beta; C-alfa na glicina)

# 20 estruturas pequenas e clássicas, cadeia A (19 sequências distintas:
# 1LYZ e 1AKI são a mesma lisozima, em estruturas diferentes).
PDBS = ["1LYZ", "1UBQ", "1CRN", "1BPI", "2GB1", "1SHG", "1TEN", "1A6N",
        "1CIS", "1HOE", "1MJC", "1R69", "1AKI", "1LZ1", "1YRF", "1L2Y",
        "1APS", "1FKB", "1HRC", "1MBN"]

TRES_PARA_UM = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}


def baixar_pdb(pdb_id):
    caminho = os.path.join(AQUI, "pdbs", f"{pdb_id}.pdb")
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    if not os.path.exists(caminho):
        urllib.request.urlretrieve(
            f"https://files.rcsb.org/download/{pdb_id}.pdb", caminho)
    return caminho


def ler_estrutura(caminho):
    """Sequência + coordenadas C-beta (C-alfa p/ glicina) da cadeia A.

    Regras do leitor (explícitas):
      - só o MODELO 1 de arquivos NMR multi-modelo;
      - altLoc: fica a conformação de MAIOR OCUPAÇÃO por (resíduo, átomo);
      - a chave do resíduo inclui o código de inserção (42 != 42A != 42B);
      - resíduo não-glicina sem C-beta é marcado INVÁLIDO (valido=False):
        os pares que o envolvem saem da análise de contatos.
    Retorna (seq, coords, valido): coords[i] é o C-beta (ou o C-alfa na
    glicina); em resíduo inválido, coords[i] é o C-alfa, só como marcador
    de posição — ele nunca entra em contato válido (ver mapa_de_contatos).
    """
    # atomos[(resseq, icode, nome_atomo)] = (ocupacao, altloc, xyz)
    atomos = {}
    res_nome = {}
    modelo = 0
    with open(caminho) as f:
        for linha in f:
            if linha.startswith("MODEL"):
                modelo += 1
                continue
            if linha.startswith("ENDMDL"):
                if modelo >= 1:
                    break          # só o primeiro modelo
                continue
            if not linha.startswith("ATOM") or linha[21] != "A":
                continue
            nome = linha[12:16].strip()
            altloc = linha[16]
            resseq = int(linha[22:26])
            icode = linha[26]
            chave = (resseq, icode, nome)
            try:
                ocup = float(linha[54:60])
            except ValueError:
                ocup = 1.0
            xyz = np.array([float(linha[30:38]), float(linha[38:46]),
                            float(linha[46:54])])
            res_nome[(resseq, icode)] = linha[17:20].strip()
            atual = atomos.get(chave)
            # maior ocupação vence; em empate, altLoc em branco/'A' vence
            if atual is None or ocup > atual[0] or (
                    ocup == atual[0] and atual[1] not in (" ", "A")
                    and altloc in (" ", "A")):
                atomos[chave] = (ocup, altloc, xyz)

    chaves_res = sorted({(r, i) for (r, i, _n) in atomos},
                        key=lambda t: (t[0], t[1]))
    # só entram resíduos com C-alfa (a espinha dorsal precisa existir)
    chaves_res = [c for c in chaves_res
                  if (c[0], c[1], "CA") in atomos]
    seq_lista, coords_lista, valido_lista = [], [], []
    for c in chaves_res:
        nome3 = res_nome[c]
        seq_lista.append(TRES_PARA_UM[nome3])
        ca = atomos[(c[0], c[1], "CA")][2]
        cb = atomos.get((c[0], c[1], "CB"))
        if cb is not None:
            coords_lista.append(cb[2])
            valido_lista.append(True)
        elif nome3 == "GLY":
            coords_lista.append(ca)      # glicina: C-alfa faz o papel
            valido_lista.append(True)
        else:
            coords_lista.append(ca)      # marcador — resíduo INVÁLIDO
            valido_lista.append(False)
    return ("".join(seq_lista), np.array(coords_lista),
            np.array(valido_lista, dtype=bool))


def mapa_de_contatos(coords, valido):
    """contato[i,j] = True se C-beta a <= 8 Å, |i-j| >= 6 e AMBOS válidos."""
    dif = coords[:, None, :] - coords[None, :, :]
    dist = np.sqrt((dif ** 2).sum(axis=-1))
    idx = np.arange(len(coords))
    longe = np.abs(idx[:, None] - idx[None, :]) >= DIST_MIN_SEQ
    ambos_validos = valido[:, None] & valido[None, :]
    return (dist <= DIST_MAX_3D) & longe & ambos_validos, dist


def parte2():
    import torch
    from transformers import AutoTokenizer, EsmModel

    print()
    print("=" * 72)
    print("PARTE 2 — O MODELO DE VERDADE: ESM2 em 20 estruturas reais")
    print("(método = ADAPTAÇÃO de Vig et al. 2021 — regras no docstring)")
    print("=" * 72)

    proteinas = []
    for pdb_id in PDBS:
        seq, coords, valido = ler_estrutura(baixar_pdb(pdb_id))
        cont, dist = mapa_de_contatos(coords, valido)
        proteinas.append({"pdb": pdb_id, "seq": seq, "contatos": cont,
                          "dist": dist, "valido": valido})
        n_inv = int((~valido).sum())
        print(f"  {pdb_id}: {len(seq)} aa, {int(cont.sum() // 2)} contatos"
              + (f", {n_inv} resíduo(s) inválido(s) sem C-beta" if n_inv
                 else ""))

    seqs_distintas = len({p["seq"] for p in proteinas})
    print(f"\n{len(proteinas)} estruturas, {seqs_distintas} sequências "
          f"distintas (1LYZ e 1AKI são a mesma lisozima).")

    # Fundo: pares NÃO ordenados (i < j) com os dois resíduos válidos.
    pares_tot, cont_tot = 0, 0
    for p in proteinas:
        v = p["valido"]
        L = len(v)
        for i in range(L):
            for j in range(i + 1, L):
                if v[i] and v[j]:
                    pares_tot += 1
                    if p["contatos"][i, j]:
                        cont_tot += 1
    fundo = cont_tot / pares_tot
    print(f"Pares válidos: {pares_tot}; contatos reais = {cont_tot} "
          f"({fundo * 100:.1f}% de todos os pares válidos — o FUNDO, a "
          f"frequência com que contatos aparecem nesta amostra).")

    tok = AutoTokenizer.from_pretrained(MODELO_ESM2)
    modelo = EsmModel.from_pretrained(
        MODELO_ESM2, attn_implementation="eager").eval()

    acum = None            # (camadas, cabeças, 2) = [em_contato, total]
    atencoes = {}          # atenções por proteína p/ a prova e os arcos
    for p in proteinas:
        enc = tok(p["seq"], return_tensors="pt")
        with torch.no_grad():
            saida = modelo(**enc, output_attentions=True)
        att = torch.stack(saida.attentions)[:, 0].numpy()
        L = len(p["seq"])
        att = att[:, :, 1:1 + L, 1:1 + L]      # resíduos x resíduos
        atencoes[p["pdb"]] = att
        if acum is None:
            acum = np.zeros((att.shape[0], att.shape[1], 2), dtype=np.int64)
        masc = att > LIMIAR_CONFIANCA
        ambos = p["valido"][:, None] & p["valido"][None, :]
        for c in range(att.shape[0]):
            for h in range(att.shape[1]):
                m = masc[c, h] & ambos
                np.fill_diagonal(m, False)
                acum[c, h, 0] += int((m & p["contatos"]).sum())
                acum[c, h, 1] += int(m.sum())

    n_cam, n_cab = acum.shape[0], acum.shape[1]
    print(f"ESM2 ({MODELO_ESM2}): {n_cam} camadas x {n_cab} cabeças = "
          f"{n_cam * n_cab} cabeças varridas nas {len(proteinas)} estruturas.")

    cand = []
    for c in range(n_cam):
        for h in range(n_cab):
            em, tot = int(acum[c, h, 0]), int(acum[c, h, 1])
            if tot >= MIN_ARCOS:
                cand.append((em / tot, c + 1, h + 1, em, tot))
    cand.sort(reverse=True)
    if not cand:
        raise RuntimeError(
            f"Nenhuma cabeça atingiu o mínimo de {MIN_ARCOS} arcos fortes "
            f"(alpha > {LIMIAR_CONFIANCA}); nada para ranquear — verifique "
            f"o modelo, o limiar e os dados antes de prosseguir.")
    print(f"\nAs 5 cabeças que mais olham para contatos reais "
          f"(atenção > {LIMIAR_CONFIANCA}, >= {MIN_ARCOS} arcos):")
    for f, c, h, em, tot in cand[:5]:
        print(f"  camada {c:2d}, cabeça {h:2d}: {f * 100:5.1f}%  ({em}/{tot})")

    melhor_frac, melhor_cam, melhor_cab, melhor_em, melhor_tot = cand[0]
    print(f"\nMELHOR CABEÇA: camada {melhor_cam}, cabeça {melhor_cab} — "
          f"{melhor_frac * 100:.1f}% da atenção forte dela cai em resíduos "
          f"que se tocam de verdade no 3D ({melhor_em} de {melhor_tot} "
          f"olhares fortes), contra {fundo * 100:.1f}% de fundo: "
          f"{melhor_frac / fundo:.0f}x a frequência de fundo.")

    # PROVA — segunda implementação: recontagem com laços explícitos sobre
    # os pares (conjuntos construídos par a par, sem vetorização).
    em2, tot2 = 0, 0
    for p in proteinas:
        A = atencoes[p["pdb"]][melhor_cam - 1, melhor_cab - 1]
        pares_contato = set()
        L = A.shape[0]
        for i in range(L):
            for j in range(L):
                if p["contatos"][i, j]:
                    pares_contato.add((i, j))
        for i in range(L):
            for j in range(L):
                if (i != j and p["valido"][i] and p["valido"][j]
                        and A[i, j] > LIMIAR_CONFIANCA):
                    tot2 += 1
                    if (i, j) in pares_contato:
                        em2 += 1
    frac2 = em2 / tot2
    print(f"[PROVA] Recontagem par a par (laços explícitos): {em2}/{tot2} = "
          f"{frac2 * 100:.1f}% — "
          f"{'CONFERE' if (em2, tot2) == (melhor_em, melhor_tot) else 'DIVERGE'}")
    assert (em2, tot2) == (melhor_em, melhor_tot)

    # O ARCO DE CONTATO MAIS FORTE do conjunto inteiro (qualquer cabeça):
    # maior peso de atenção (> limiar) sobre um par que é contato real.
    arco_forte = None
    for p in proteinas:
        att = atencoes[p["pdb"]]
        A_masc = np.where(p["contatos"], att, 0.0)
        c, h, i, j = np.unravel_index(np.argmax(A_masc), A_masc.shape)
        peso = float(att[c, h, i, j])
        if peso > LIMIAR_CONFIANCA and (arco_forte is None
                                        or peso > arco_forte["peso"]):
            arco_forte = {
                "pdb": p["pdb"], "camada": int(c + 1), "cabeca": int(h + 1),
                "de": int(i + 1), "aa_de": p["seq"][i],
                "para": int(j + 1), "aa_para": p["seq"][j],
                "peso": round(peso, 4),
                "dist_seq": int(abs(i - j)),
                "dist_3d_A": round(float(p["dist"][i, j]), 2)}
    print(f"\nARCO DE CONTATO MAIS FORTE do conjunto: {arco_forte['pdb']}, "
          f"camada {arco_forte['camada']}, cabeça {arco_forte['cabeca']}: "
          f"resíduo {arco_forte['de']} ({arco_forte['aa_de']}) -> "
          f"{arco_forte['para']} ({arco_forte['aa_para']}), peso "
          f"{arco_forte['peso']:.3f}, {arco_forte['dist_seq']} posições na "
          f"sequência, {arco_forte['dist_3d_A']} Å no 3D.")

    # O arco de contato mais forte DENTRO da melhor cabeça (todas as
    # proteínas) — registro complementar.
    arco_melhor = None
    for p in proteinas:
        A = atencoes[p["pdb"]][melhor_cam - 1, melhor_cab - 1]
        A_cont = np.where(p["contatos"], A, 0.0)
        i, j = np.unravel_index(np.argmax(A_cont), A_cont.shape)
        peso = float(A[i, j])
        if peso > 0 and (arco_melhor is None or peso > arco_melhor["peso"]):
            arco_melhor = {
                "pdb": p["pdb"],
                "de": int(i + 1), "aa_de": p["seq"][i],
                "para": int(j + 1), "aa_para": p["seq"][j],
                "peso": round(peso, 4),
                "dist_seq": int(abs(i - j)),
                "dist_3d_A": round(float(p["dist"][i, j]), 2),
                "acima_do_limiar": bool(peso > LIMIAR_CONFIANCA)}
    print(f"Arco de contato mais forte na melhor cabeça: "
          f"{arco_melhor['pdb']}, resíduo {arco_melhor['de']} "
          f"({arco_melhor['aa_de']}) -> {arco_melhor['para']} "
          f"({arco_melhor['aa_para']}), peso {arco_melhor['peso']:.3f} "
          f"({'acima' if arco_melhor['acima_do_limiar'] else 'ABAIXO'} do "
          f"limiar de {LIMIAR_CONFIANCA}).")

    # Lisozima (1LYZ) na melhor cabeça — registro histórico do episódio:
    lyz = next(p for p in proteinas if p["pdb"] == "1LYZ")
    A_lyz = atencoes["1LYZ"][melhor_cam - 1, melhor_cab - 1]
    A_lyz_cont = np.where(lyz["contatos"], A_lyz, 0.0)
    i, j = np.unravel_index(np.argmax(A_lyz_cont), A_lyz_cont.shape)
    par_lyz = {"de": int(i + 1), "aa_de": lyz["seq"][i],
               "para": int(j + 1), "aa_para": lyz["seq"][j],
               "peso": round(float(A_lyz[i, j]), 4),
               "dist_seq": int(abs(i - j)),
               "dist_3d_A": round(float(lyz["dist"][i, j]), 2),
               "acima_do_limiar": bool(A_lyz[i, j] > LIMIAR_CONFIANCA)}
    print(f"Na lisozima (1LYZ), o olhar de contato mais forte da melhor "
          f"cabeça: resíduo {par_lyz['de']} ({par_lyz['aa_de']}) -> "
          f"{par_lyz['para']} ({par_lyz['aa_para']}), peso "
          f"{par_lyz['peso']:.3f} — "
          f"{'acima' if par_lyz['acima_do_limiar'] else 'ABAIXO'} do limiar "
          f"de {LIMIAR_CONFIANCA} (não conta como arco forte).")

    # NPZ: matrizes rotuladas — ORIGINAL (com diagonal; linhas somam 1) e
    # VISUALIZAÇÃO (diagonal zerada) salvas separadas, sem ambiguidade.
    A_forte = atencoes[arco_forte["pdb"]][arco_forte["camada"] - 1,
                                          arco_forte["cabeca"] - 1]
    A_forte_viz = A_forte.copy()
    np.fill_diagonal(A_forte_viz, 0)
    A_lyz_viz = A_lyz.copy()
    np.fill_diagonal(A_lyz_viz, 0)
    np.savez_compressed(
        os.path.join(AQUI, "matrizes_ep3.npz"),
        atencao_lisozima_melhor_cabeca_original=A_lyz,
        atencao_lisozima_melhor_cabeca_visualizacao=A_lyz_viz,
        contatos_lisozima=lyz["contatos"],
        atencao_arco_forte_original=A_forte,
        atencao_arco_forte_visualizacao=A_forte_viz,
        camada_melhor=np.array([melhor_cam]),
        cabeca_melhor=np.array([melhor_cab]),
        arco_forte_pdb=np.array([arco_forte["pdb"]]),
        arco_forte_camada=np.array([arco_forte["camada"]]),
        arco_forte_cabeca=np.array([arco_forte["cabeca"]]),
        arco_forte_de=np.array([arco_forte["de"]]),
        arco_forte_para=np.array([arco_forte["para"]]))

    return {
        "modelo": MODELO_ESM2,
        "n_estruturas": len(proteinas),
        "n_sequencias_distintas": seqs_distintas,
        "proteinas": [p["pdb"] for p in proteinas],
        "residuos_invalidos": {p["pdb"]: int((~p["valido"]).sum())
                               for p in proteinas if (~p["valido"]).any()},
        "pares_totais": pares_tot,
        "n_contatos": cont_tot,
        "fundo_pct": round(fundo * 100, 2),
        "n_cabecas": int(n_cam * n_cab),
        "melhor_cabeca": {"camada": melhor_cam, "cabeca": melhor_cab,
                          "pct": round(melhor_frac * 100, 2),
                          "em_contato": melhor_em, "arcos": melhor_tot,
                          "razao_sobre_fundo": round(melhor_frac / fundo, 1)},
        "top5": [{"camada": c, "cabeca": h, "pct": round(f * 100, 2),
                  "em_contato": em, "arcos": t} for f, c, h, em, t in cand[:5]],
        "arco_contato_mais_forte": arco_forte,
        "arco_mais_forte_na_melhor_cabeca": arco_melhor,
        "lisozima_par_destaque": par_lyz,
    }


if __name__ == "__main__":
    r1 = parte1()
    r2 = parte2()
    saida = {"parte1_conta_do_zero": r1, "parte2_esm2_dataset": r2}
    with open(os.path.join(AQUI, "resultados_ep3.json"), "w") as f:
        json.dump(saida, f, indent=2, ensure_ascii=False)
    print("\nResultados salvos em resultados_ep3.json + matrizes_ep3.npz")
