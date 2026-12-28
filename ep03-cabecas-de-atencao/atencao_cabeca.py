# -*- coding: utf-8 -*-
"""
Arquiteturas da IA — Ep. 3: As cabeças de atenção
=================================================
Programa completo e executável de ponta a ponta. Ele faz duas coisas:

PARTE 1 — A CONTA, DO ZERO (NumPy):
    Implementa uma cabeça de atenção (atenção por produto escalar escalonado,
    Vaswani et al., 2017) a partir de uma sequência curta de proteína:
    monta Q, K e V, calcula os escores QK^T, divide por sqrt(d_k), aplica o
    softmax e mostra a matriz de atenção resultante (quem olha pra quem).
    Os pesos desta parte são fixos (semente 42) e NÃO treinados: é a mecânica
    da conta, isolada, para enxergar cada passo.

PARTE 2 — O MODELO DE VERDADE (ESM2, pesos reais treinados):
    Roda o ESM2 de 35 milhões de parâmetros (facebook/esm2_t12_35M_UR50D)
    sobre um conjunto de 20 proteínas reais com estrutura resolvida (PDB),
    extrai as matrizes de atenção REAIS das 12 camadas x 20 cabeças e
    repete, em miniatura, a análise de Vig et al. (2020): agregando todas
    as proteínas, mede — para cada cabeça com pelo menos 100 arcos de alta
    confiança (o critério de inclusão do estudo) — que fração da atenção
    forte (alpha > 0,3) cai em pares de resíduos que se TOCAM na estrutura
    3D real (contato = C-beta a <= 8 Å e distância >= 6 posições na
    sequência, a definição de Vig et al./Rao et al., 2019), e compara com
    a frequência de fundo dos contatos entre todos os pares. No fim, volta
    à lisozima (PDB 1LYZ) e mostra o par mais forte da melhor cabeça.

PROVAS (segundo caminho, independentes):
    - Parte 1: a linha 0 da matriz de atenção é recalculada à mão, com
      loops explícitos, e comparada com o resultado vetorizado; e a soma
      de cada linha do softmax é conferida (= 1).
    - Parte 2: o número da melhor cabeça é recontado com loops explícitos
      sobre conjuntos de pares (sem vetorização), e comparado.

Fontes:
    - Vaswani et al. (2017) "Attention Is All You Need", arXiv:1706.03762
      (modelo base: d_model = 512, h = 8 cabeças, d_k = d_v = 64).
    - Vig et al. (2021) "BERTology Meets Biology: Interpreting Attention
      in Protein Language Models", ICLR 2021 (arXiv:2006.15222): nas
      cabeças mais alinhadas, até 63,2% (ProtBert-BFD) da atenção de alta
      confiança cai em contatos, contra 1,3% de frequência de fundo.
    - Rao et al. (2021) "Transformer protein language models are
      unsupervised structure learners", ICLR 2021 (bioRxiv
      10.1101/2020.12.15.422761): contatos extraídos da atenção do ESM-1b.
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

    # PROVA 1a — soma das linhas do softmax = 1
    somas = A.sum(axis=1)
    print("\n[PROVA 1a] Soma de cada linha da matriz de atenção:")
    print("  " + ", ".join(f"{s:.4f}" for s in somas))
    assert np.allclose(somas, 1.0), "softmax não somou 1!"

    # PROVA 1b — segundo caminho: recalcula a linha 0 à mão, com loops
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
    print("[PROVA 1b] Linha 0 recalculada à mão (loops explícitos):")
    print("  " + ", ".join(f"{v:.4f}" for v in linha0_manual))
    assert np.allclose(linha0_manual, A[0]), "linha 0 manual != linha 0 da matriz!"
    print("  -> confere com a linha 0 da matriz vetorizada. OK")

    # Quem recebe mais atenção de quem (o maior peso fora da diagonal)
    A_sem_diag = A.copy()
    np.fill_diagonal(A_sem_diag, 0)
    i, j = np.unravel_index(np.argmax(A_sem_diag), A_sem_diag.shape)
    print(f"\nMaior atenção fora da diagonal (pesos sem treino): "
          f"{SEQ_CURTA[i]} (posição {i + 1}) olha para {SEQ_CURTA[j]} "
          f"(posição {j + 1}) com peso {A[i, j]:.2f} — a matriz sai quase "
          f"uniforme: sem treino, ninguém tem opinião.")

    return {
        "sequencia_curta": SEQ_CURTA,
        "d_k": D_K,
        "sqrt_d_k": round(math.sqrt(D_K), 3),
        "matriz_atencao": [[round(float(v), 4) for v in linha] for linha in A],
        "soma_linhas": [round(float(s), 4) for s in somas],
        "maior_fora_diagonal": {"de": SEQ_CURTA[i], "pos_de": int(i + 1),
                                "para": SEQ_CURTA[j], "pos_para": int(j + 1),
                                "peso": round(float(A[i, j]), 4)},
    }


# ----------------------------------------------------------------------------
# PARTE 2 — O MODELO DE VERDADE: ESM2 SOBRE 20 PROTEÍNAS REAIS (método Vig)
# ----------------------------------------------------------------------------

MODELO_ESM2 = "facebook/esm2_t12_35M_UR50D"   # ESM2, 35M de parâmetros
LIMIAR_CONFIANCA = 0.3     # alpha > 0,3 = atenção de alta confiança (Vig et al.)
MIN_ARCOS = 100            # critério de inclusão de Vig et al.: >= 100 arcos
DIST_MIN_SEQ = 6           # contato exige >= 6 posições de distância na sequência
DIST_MAX_3D = 8.0          # ... e <= 8 Å no espaço (Vig et al./Rao et al., 2019)

# 20 proteínas pequenas e clássicas, estrutura resolvida, cadeia A.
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
    """Sequência + coordenadas C-beta (C-alfa p/ glicina) da cadeia A."""
    res_nome, cb, ca, ordem = {}, {}, {}, []
    with open(caminho) as f:
        for linha in f:
            if not linha.startswith("ATOM") or linha[21] != "A":
                continue
            nome = linha[12:16].strip()
            res = int(linha[22:26])
            res_nome[res] = linha[17:20].strip()
            xyz = np.array([float(linha[30:38]), float(linha[38:46]),
                            float(linha[46:54])])
            if nome == "CB":
                cb[res] = xyz
            elif nome == "CA":
                ca[res] = xyz
                ordem.append(res)
    ordem = sorted(set(ordem))
    seq = "".join(TRES_PARA_UM[res_nome[r]] for r in ordem)
    coords = np.array([cb.get(r, ca.get(r)) for r in ordem])
    return seq, coords


def mapa_de_contatos(coords):
    """contato[i,j] = True se C-beta a <= 8 Å e |i-j| >= 6 (definição de Vig)."""
    dif = coords[:, None, :] - coords[None, :, :]
    dist = np.sqrt((dif ** 2).sum(axis=-1))
    idx = np.arange(len(coords))
    longe = np.abs(idx[:, None] - idx[None, :]) >= DIST_MIN_SEQ
    return (dist <= DIST_MAX_3D) & longe, dist


def parte2():
    import torch
    from transformers import AutoTokenizer, EsmModel

    print()
    print("=" * 72)
    print("PARTE 2 — O MODELO DE VERDADE: ESM2 em 20 proteínas reais (método")
    print("de Vig et al.: a atenção cai em quem se toca no 3D?)")
    print("=" * 72)

    proteinas = []
    for pdb_id in PDBS:
        seq, coords = ler_estrutura(baixar_pdb(pdb_id))
        cont, dist = mapa_de_contatos(coords)
        proteinas.append({"pdb": pdb_id, "seq": seq, "contatos": cont,
                          "dist": dist})
        print(f"  {pdb_id}: {len(seq)} aa, {int(cont.sum() // 2)} contatos")

    pares_tot = sum(len(p["seq"]) * (len(p["seq"]) - 1) // 2
                    for p in proteinas)
    cont_tot = sum(int(p["contatos"].sum() // 2) for p in proteinas)
    fundo = cont_tot / pares_tot
    print(f"\nConjunto: {len(proteinas)} proteínas, {pares_tot} pares de "
          f"resíduos; contatos reais = {cont_tot} ({fundo * 100:.1f}% de "
          f"todos os pares — o FUNDO, a taxa do acaso).")

    tok = AutoTokenizer.from_pretrained(MODELO_ESM2)
    modelo = EsmModel.from_pretrained(
        MODELO_ESM2, attn_implementation="eager").eval()

    acum = None            # (camadas, cabeças, 2) = [em_contato, total]
    atencoes = {}          # guarda as atenções por proteína p/ a prova e o par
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
        for c in range(att.shape[0]):
            for h in range(att.shape[1]):
                m = masc[c, h].copy()
                np.fill_diagonal(m, False)
                acum[c, h, 0] += int((m & p["contatos"]).sum())
                acum[c, h, 1] += int(m.sum())

    n_cam, n_cab = acum.shape[0], acum.shape[1]
    print(f"ESM2 ({MODELO_ESM2}): {n_cam} camadas x {n_cab} cabeças = "
          f"{n_cam * n_cab} cabeças varridas nas {len(proteinas)} proteínas.")

    cand = []
    for c in range(n_cam):
        for h in range(n_cab):
            em, tot = int(acum[c, h, 0]), int(acum[c, h, 1])
            if tot >= MIN_ARCOS:
                cand.append((em / tot, c + 1, h + 1, em, tot))
    cand.sort(reverse=True)
    print(f"\nAs 5 cabeças que mais olham para contatos reais "
          f"(atenção > {LIMIAR_CONFIANCA}, >= {MIN_ARCOS} arcos):")
    for f, c, h, em, tot in cand[:5]:
        print(f"  camada {c:2d}, cabeça {h:2d}: {f * 100:5.1f}%  ({em}/{tot})")

    melhor_frac, melhor_cam, melhor_cab, melhor_em, melhor_tot = cand[0]
    print(f"\nMELHOR CABEÇA: camada {melhor_cam}, cabeça {melhor_cab} — "
          f"{melhor_frac * 100:.1f}% da atenção forte dela cai em resíduos "
          f"que se tocam de verdade no 3D ({melhor_em} de {melhor_tot} "
          f"olhares fortes), contra {fundo * 100:.1f}% de fundo: "
          f"{melhor_frac / fundo:.0f}x mais que o acaso.")

    # PROVA — segundo caminho: recontagem com loops e conjuntos de pares,
    # sem nenhuma operação vetorizada sobre as matrizes.
    em2, tot2 = 0, 0
    for p in proteinas:
        A = atencoes[p["pdb"]][melhor_cam - 1, melhor_cab - 1]
        pares_contato = set(map(tuple, np.argwhere(p["contatos"])))
        L = A.shape[0]
        for i in range(L):
            for j in range(L):
                if i != j and A[i, j] > LIMIAR_CONFIANCA:
                    tot2 += 1
                    if (i, j) in pares_contato:
                        em2 += 1
    frac2 = em2 / tot2
    print(f"[PROVA] Recontagem par a par (loops explícitos): {em2}/{tot2} = "
          f"{frac2 * 100:.1f}% — "
          f"{'CONFERE' if (em2, tot2) == (melhor_em, melhor_tot) else 'DIVERGE'}")
    assert (em2, tot2) == (melhor_em, melhor_tot)

    # Lisozima em destaque: o par mais forte DE CONTATO da melhor cabeça
    lyz = next(p for p in proteinas if p["pdb"] == "1LYZ")
    A = atencoes["1LYZ"][melhor_cam - 1, melhor_cab - 1].copy()
    np.fill_diagonal(A, 0)
    A_cont = np.where(lyz["contatos"], A, 0)
    i, j = np.unravel_index(np.argmax(A_cont), A_cont.shape)
    print(f"\nNa lisozima (1LYZ), o olhar de contato mais forte dessa cabeça: "
          f"o resíduo {i + 1} ({lyz['seq'][i]}) olha para o resíduo "
          f"{j + 1} ({lyz['seq'][j]}) com peso {A[i, j]:.2f} — estão a "
          f"{abs(i - j)} posições de distância na sequência, mas a só "
          f"{lyz['dist'][i, j]:.1f} Å no espaço: eles se tocam no 3D.")

    np.savez_compressed(
        os.path.join(AQUI, "matrizes_ep3.npz"),
        atencao_lisozima_melhor_cabeca=A,
        contatos_lisozima=lyz["contatos"],
        camada=np.array([melhor_cam]), cabeca=np.array([melhor_cab]))

    return {
        "modelo": MODELO_ESM2,
        "n_proteinas": len(proteinas),
        "proteinas": [p["pdb"] for p in proteinas],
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
        "lisozima_par_destaque": {
            "de": int(i + 1), "aa_de": lyz["seq"][i],
            "para": int(j + 1), "aa_para": lyz["seq"][j],
            "peso": round(float(A[i, j]), 4),
            "dist_seq": int(abs(i - j)),
            "dist_3d_A": round(float(lyz["dist"][i, j]), 2)},
    }


if __name__ == "__main__":
    r1 = parte1()
    r2 = parte2()
    saida = {"parte1_conta_do_zero": r1, "parte2_esm2_dataset": r2}
    with open(os.path.join(AQUI, "resultados_ep3.json"), "w") as f:
        json.dump(saida, f, indent=2, ensure_ascii=False)
    print("\nResultados salvos em resultados_ep3.json + matrizes_ep3.npz")
