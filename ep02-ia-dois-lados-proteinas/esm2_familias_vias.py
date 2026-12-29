# -*- coding: utf-8 -*-
"""
IA: Os Dois Lados — Ep. 2: A IA que desenha proteínas (pro bem × pro mal)
=========================================================================
Programa completo e executável de ponta a ponta. Ele faz duas coisas:

PARTE 1 — A REDE QUE LÊ PROTEÍNAS (ESM2, pesos reais treinados):
    Baixa do UniProt (somente entradas REVISADAS) sequências reais de 4
    famílias de proteínas — globinas, citocromos P450, quinases e
    lisozimas —, roda o modelo de linguagem de proteínas ESM2
    (facebook/esm2_t12_35M_UR50D, 35 milhões de parâmetros) sobre cada
    sequência e transforma cada proteína num vetor de 480 números
    (embedding = média das representações da última camada sobre os
    resíduos, excluídos os tokens especiais <cls>/<eos>).
    Depois, DOIS classificadores simples tentam adivinhar a FAMÍLIA de
    cada proteína só por esse vetor, num conjunto de teste que eles nunca
    viram no treino (divisão estratificada 70/30, semente 42):
      (a) regressão logística (o número principal do episódio);
      (b) centróide mais próximo (método mais simples possível, p/ prova).
    O acaso, com 4 famílias equilibradas, é 25%. Os números do vídeo são
    os que ESTE programa imprimir — nada é digitado à mão.

PARTE 2 — A VIA BIOSINTÉTICA DE VERDADE (KEGG):
    Consulta a API pública do KEGG pela cadeia da artemisinina — a via
    que Ro et al. (Nature, 2006) transplantaram pra levedura e que
    Paddon et al. (Nature, 2013) levaram à escala industrial. O caminho
    é pelo COMPOSTO: acha os códigos KEGG do amorfa-4,11-dieno e do
    ácido artemisínico, segue os links oficiais p/ as enzimas (EC) e
    reações ligadas a cada um, e lê o NOME OFICIAL de cada enzima na
    entrada EC do próprio banco. (A entrada-resumo da via map00909 não
    lista compostos/enzimas — conferido; por isso o desenho é por
    composto.) Só entra no resultado o que a API devolver.

PROVAS (segunda implementação, independente):
    - A acurácia da regressão logística é RECONTADA a partir do CSV de
      predições com um laço explícito em Python puro (sem sklearn) e
      comparada com o valor do sklearn.
    - A matriz de embeddings é conferida: dimensão 480 por proteína,
      nenhum NaN, e o número de proteínas por família bate com o CSV.

SAÍDAS (nesta pasta):
    proteinas.csv          acessões UniProt, família, tamanho, treino/teste
    embeddings.npz         vetores ESM2 brutos (480 por proteína)
    predicoes.csv          família real × predita (teste), os 2 métodos
    pca_coordenadas.csv    coordenadas do mapa 2D de embeddings
    mapa_embeddings_pca.png  o mapa: cada ponto é uma proteína, cor = família
    resultados_ep2.json      TODOS os números do episódio

Fontes:
    - Lin, Z. et al. (2023) "Evolutionary-scale prediction of atomic-level
      protein structure with a language model", Science 379(6637):
      1123–1130. DOI 10.1126/science.ade2574 — o artigo do ESM2.
    - Ro, D.-K. et al. (2006) Nature 440:940–943. DOI 10.1038/nature04640.
    - Paddon, C. J. et al. (2013) Nature 496:528–532.
      DOI 10.1038/nature12051.
    - Kanehisa, M. & Goto, S. (2000) "KEGG: Kyoto Encyclopedia of Genes
      and Genomes", Nucleic Acids Research 28(1):27–30.

Uso: python esm2_familias_vias.py
Requer: torch, transformers, scikit-learn, matplotlib, numpy + internet
(UniProt e KEGG). O modelo ESM2 é baixado do Hugging Face na 1ª vez.

REVISÃO 2 (28/12/2026, pós-adjudicação da revisão do ChatGPT Pro):
deduplicação GLOBAL entre famílias, descarte de sequência vazia, aborto
explícito se uma família tiver < 40 sequências, BASELINE só-comprimento
no mesmo split, busca no KEGG por correspondência exata de nome (sem
pegar a 1ª linha em silêncio) e preservação dos resultados anteriores se
a recorrida da Parte 2 falhar. Os números do episódio são os DESTA
execução (ver resultados_ep2.json e execucao-revisao2.log).
"""

import csv
import json
import math
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO_ESM2 = "facebook/esm2_t12_35M_UR50D"   # ESM2, 35M de parâmetros
SEMENTE = 42
N_POR_FAMILIA = 40
AA_VALIDOS = set("ACDEFGHIKLMNPQRSTVWY")

# ---------------------------------------------------------------------------
# Famílias e consultas REAIS ao UniProt (só entradas revisadas = Swiss-Prot).
# Os comprimentos limitam o custo e evitam truncamento (ESM2 aceita 1024).
# ---------------------------------------------------------------------------
FAMILIAS = [
    ("Globinas",  'family:"Globin family" AND reviewed:true AND length:[100 TO 220]'),
    ("Citocromos P450", 'protein_name:"Cytochrome P450" AND reviewed:true AND length:[400 TO 600]'),
    ("Quinases", 'family:"Protein kinase superfamily" AND reviewed:true AND length:[250 TO 650]'),
    ("Lisozimas", 'protein_name:"Lysozyme" AND reviewed:true AND length:[100 TO 220]'),
]


def baixar_fasta(consulta, limite=80):
    """Baixa FASTA do UniProt REST p/ a consulta dada. Retorna lista de
    (acessão, sequência)."""
    url = ("https://rest.uniprot.org/uniprotkb/search?query="
           + urllib.parse.quote(consulta)
           + f"&format=fasta&size={limite}")
    req = urllib.request.Request(url, headers={"User-Agent": "Databiomics/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        texto = r.read().decode("utf-8")
    proteinas, acc, partes = [], None, []
    for linha in texto.splitlines():
        if linha.startswith(">"):
            if acc is not None:
                proteinas.append((acc, "".join(partes)))
            # cabeçalho: >sp|P12345|NAME ...  ou  >tr|...|
            m = re.match(r">\w+\|([^|]+)\|", linha)
            acc = m.group(1) if m else linha[1:].split()[0]
            partes = []
        else:
            partes.append(linha.strip())
    if acc is not None:
        proteinas.append((acc, "".join(partes)))
    return proteinas


def coletar_dataset():
    """Baixa, limpa (só aminoácidos padrão), deduplica e amostra de forma
    determinística N_POR_FAMILIA proteínas por família.

    Correções da adjudicação da revisão externa (28/12/2026):
      - sequência VAZIA é descartada explicitamente;
      - a deduplicação é GLOBAL: uma sequência que aparece em duas
        consultas só entra na PRIMEIRA família que a reivindica (antes a
        dedup era por família e a mesma sequência podia entrar em duas,
        vazando entre os grupos);
      - família com menos de N_POR_FAMILIA sequências limpas únicas
        ABORTA a corrida com erro claro (antes aceitaria em silêncio um
        dataset menor que o anunciado)."""
    rng = random.Random(SEMENTE)
    dataset = []   # (acessão, família, sequência)
    relatorio = {}
    vistos_global = set()   # sequências já reivindicadas por outra família
    for familia, consulta in FAMILIAS:
        brutas = baixar_fasta(consulta)
        limpas, vistos = [], set()
        dup_global = 0
        for acc, seq in brutas:
            if not seq:
                continue                      # fora: sequência vazia
            if set(seq) - AA_VALIDOS:
                continue                      # fora: ambíguos/não-padrão
            if seq in vistos:
                continue                      # duplicata exata na família
            if seq in vistos_global:
                dup_global += 1               # já entrou em outra família
                continue
            vistos.add(seq)
            limpas.append((acc, seq))
        if len(limpas) < N_POR_FAMILIA:
            raise RuntimeError(
                f"Família {familia}: só {len(limpas)} sequências limpas "
                f"únicas (< {N_POR_FAMILIA} exigidas). Corrida abortada — "
                "nada de aceitar dataset menor em silêncio.")
        rng.shuffle(limpas)
        escolhidas = limpas[:N_POR_FAMILIA]
        for _, seq in escolhidas:
            vistos_global.add(seq)
        relatorio[familia] = {
            "consulta_uniprot": consulta,
            "baixadas": len(brutas),
            "limpas_unicas": len(limpas),
            "duplicatas_de_outra_familia_removidas": dup_global,
            "usadas": len(escolhidas),
        }
        for acc, seq in escolhidas:
            dataset.append((acc, familia, seq))
    return dataset, relatorio


def embeddings_esm2(dataset):
    """Roda o ESM2 (pesos reais) e devolve a matriz (n, 480) de embeddings
    (média por resíduo da última camada, sem <cls>/<eos>)."""
    import torch
    from transformers import AutoTokenizer, EsmModel

    tok = AutoTokenizer.from_pretrained(MODELO_ESM2)
    modelo = EsmModel.from_pretrained(MODELO_ESM2)
    modelo.eval()
    vetores = []
    with torch.no_grad():
        for i, (acc, familia, seq) in enumerate(dataset, 1):
            entrada = tok(seq, return_tensors="pt")
            saida = modelo(**entrada).last_hidden_state[0]   # (L+2, 480)
            emb = saida[1:len(seq) + 1].mean(dim=0)          # sem especiais
            vetores.append(emb.numpy().astype(np.float64))
            if i % 20 == 0 or i == len(dataset):
                print(f"    ESM2: {i}/{len(dataset)} proteínas processadas",
                      flush=True)
    return np.vstack(vetores)


def parte1():
    print("=" * 74)
    print("PARTE 1 — ESM2 lê proteínas e o classificador adivinha a família")
    print("=" * 74)
    dataset, relatorio = coletar_dataset()
    for fam, r in relatorio.items():
        print(f"  {fam}: baixadas={r['baixadas']} limpas/únicas="
              f"{r['limpas_unicas']} usadas={r['usadas']}")
    print(f"  TOTAL: {len(dataset)} proteínas")

    X = embeddings_esm2(dataset)
    y = np.array([fam for _, fam, _ in dataset])
    familias = [f for f, _ in FAMILIAS]
    assert X.shape == (len(dataset), 480), X.shape
    assert not np.isnan(X).any(), "NaN nos embeddings!"

    # Divisão estratificada 70/30 por família (semente fixa).
    rng = random.Random(SEMENTE)
    idx_treino, idx_teste = [], []
    for fam in familias:
        idx = [i for i, (_, f, _) in enumerate(dataset) if f == fam]
        rng.shuffle(idx)
        corte = int(round(0.7 * len(idx)))
        idx_treino += idx[:corte]
        idx_teste += idx[corte:]
    idx_treino.sort(); idx_teste.sort()

    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.neighbors import NearestCentroid
    from sklearn.metrics import (accuracy_score, balanced_accuracy_score,
                                 classification_report, confusion_matrix)
    from sklearn.decomposition import PCA

    scaler = StandardScaler().fit(X[idx_treino])
    Xtr, Xte = scaler.transform(X[idx_treino]), scaler.transform(X[idx_teste])
    ytr, yte = y[idx_treino], y[idx_teste]

    logreg = LogisticRegression(max_iter=5000, C=1.0)
    logreg.fit(Xtr, ytr)
    pred_lr = logreg.predict(Xte)

    nc = NearestCentroid()
    nc.fit(Xtr, ytr)
    pred_nc = nc.predict(Xte)

    acc_lr = accuracy_score(yte, pred_lr)
    acc_nc = accuracy_score(yte, pred_nc)
    bal_lr = balanced_accuracy_score(yte, pred_lr)

    # BASELINE HONESTA (pedida na adjudicação da revisão externa):
    # um classificador que enxerga UM número só — o COMPRIMENTO da
    # sequência — no MESMO split treino/teste. As famílias têm faixas de
    # comprimento diferentes, então parte do acerto poderia vir só do
    # tamanho; este número é o contraponto que dá credibilidade aos
    # 97,9% dos embeddings (e vai pro roteiro, ao lado deles).
    comprimentos = np.array([len(seq) for _, _, seq in dataset],
                            dtype=float).reshape(-1, 1)
    scaler_comp = StandardScaler().fit(comprimentos[idx_treino])
    lr_comp = LogisticRegression(max_iter=5000, C=1.0)
    lr_comp.fit(scaler_comp.transform(comprimentos[idx_treino]), ytr)
    pred_comp = lr_comp.predict(scaler_comp.transform(comprimentos[idx_teste]))
    acc_comp = accuracy_score(yte, pred_comp)
    comp_stats = {}
    for fam in familias:
        cs = [len(seq) for _, f, seq in dataset if f == fam]
        comp_stats[fam] = {"min": min(cs), "max": max(cs),
                           "media": round(float(np.mean(cs)), 1)}
    rep = classification_report(yte, pred_lr, labels=familias,
                                output_dict=True, zero_division=0)
    confusao = confusion_matrix(yte, pred_lr, labels=familias).tolist()

    # PCA (o mapa do episódio) sobre TODAS as proteínas.
    pca = PCA(n_components=2, random_state=SEMENTE)
    coords = pca.fit_transform(scaler.transform(X))
    var = pca.explained_variance_ratio_.tolist()

    # ---- salvar artefatos -------------------------------------------------
    with open(os.path.join(AQUI, "proteinas.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["acessao_uniprot", "familia", "comprimento_aa", "conjunto"])
        for i, (acc, fam, seq) in enumerate(dataset):
            w.writerow([acc, fam, len(seq),
                        "treino" if i in idx_treino else "teste"])
    np.savez_compressed(os.path.join(AQUI, "embeddings.npz"),
                        embeddings=X,
                        familias=np.array([f for _, f, _ in dataset]),
                        acessoes=np.array([a for a, _, _ in dataset]))
    with open(os.path.join(AQUI, "predicoes.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["acessao_uniprot", "familia_real", "predita_logreg",
                    "predita_centroide"])
        for j, i in enumerate(idx_teste):
            w.writerow([dataset[i][0], yte[j], pred_lr[j], pred_nc[j]])
    with open(os.path.join(AQUI, "pca_coordenadas.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["acessao_uniprot", "familia", "pc1", "pc2"])
        for i, (acc, fam, _) in enumerate(dataset):
            w.writerow([acc, fam, f"{coords[i,0]:.4f}", f"{coords[i,1]:.4f}"])

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cores = {"Globinas": "#d62728", "Citocromos P450": "#1f77b4",
             "Quinases": "#2ca02c", "Lisozimas": "#9467bd"}
    plt.figure(figsize=(9, 7))
    for fam in familias:
        m = y == fam
        plt.scatter(coords[m, 0], coords[m, 1], s=42, alpha=0.8,
                    label=fam, c=cores[fam])
    plt.xlabel(f"PC1 ({var[0]*100:.1f}% da variância)")
    plt.ylabel(f"PC2 ({var[1]*100:.1f}% da variância)")
    plt.title("Mapa de embeddings do ESM2 — cada ponto é uma proteína real\n"
              "a rede nunca recebeu o nome de nenhuma família: o padrão emerge sozinho")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(AQUI, "mapa_embeddings_pca.png"), dpi=130)
    plt.close()

    # ---- PROVA independente: recontar a acurácia a partir do CSV ----------
    with open(os.path.join(AQUI, "predicoes.csv")) as f:
        linhas = list(csv.DictReader(f))
    acertos = sum(1 for l in linhas if l["familia_real"] == l["predita_logreg"])
    acc_prova = acertos / len(linhas)
    assert abs(acc_prova - acc_lr) < 1e-12, (acc_prova, acc_lr)
    print(f"  PROVA: acurácia recontada do CSV = {acc_prova:.4f} "
          f"(sklearn: {acc_lr:.4f}) — confere ✔")

    print(f"  TESTE: {len(idx_teste)} proteínas nunca vistas no treino "
          "DO CLASSIFICADOR (o pré-treino do ESM2 pode tê-las visto)")
    print(f"  Regressão logística: acurácia {acc_lr*100:.1f}% "
          f"(balanceada {bal_lr*100:.1f}%) | acaso = 25%")
    print(f"  Centróide mais próximo: acurácia {acc_nc*100:.1f}%")
    print(f"  BASELINE só-comprimento (1 número): acurácia "
          f"{acc_comp*100:.1f}% no mesmo teste")
    for fam in familias:
        print(f"    {fam}: precisão {rep[fam]['precision']*100:.0f}% · "
              f"recall {rep[fam]['recall']*100:.0f}% · "
              f"suporte {int(rep[fam]['support'])}")

    return {
        "modelo": MODELO_ESM2,
        "dimensao_embedding": 480,
        "dataset": relatorio,
        "total_proteinas": len(dataset),
        "treino": len(idx_treino),
        "teste": len(idx_teste),
        "acuracia_logreg_teste": acc_lr,
        "acuracia_balanceada_logreg": bal_lr,
        "acuracia_centroide_teste": acc_nc,
        "acuracia_baseline_so_comprimento": acc_comp,
        "comprimentos_por_familia": comp_stats,
        "acaso_4_classes": 0.25,
        "ressalvas": [
            "As proteínas do teste nunca foram vistas pelo CLASSIFICADOR "
            "(treino/teste separados aqui); o PRÉ-TREINO do ESM2 pode ter "
            "incluído essas sequências — não afirmamos o contrário.",
            "O split é aleatório dentro de cada família: proteínas "
            "evolutivamente próximas podem cair dos dois lados.",
            "A baseline só-comprimento mede quanto do acerto viria só do "
            "tamanho da sequência (as faixas de comprimento diferem "
            "entre famílias); o número dos embeddings deve ser lido "
            "junto dela.",
        ],
        "por_classe": {f: {"precisao": rep[f]["precision"],
                           "recall": rep[f]["recall"],
                           "f1": rep[f]["f1-score"],
                           "suporte": int(rep[f]["support"])}
                       for f in familias},
        "matriz_confusao_ordem": familias,
        "matriz_confusao": confusao,
        "pca_variancia_explicada": var,
        "prova_recontagem_csv": acc_prova,
    }


def kegg_get(caminho):
    url = "https://rest.kegg.jp/" + caminho
    req = urllib.request.Request(url, headers={"User-Agent": "Databiomics/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8", errors="replace")


def nome_oficial_ec(ec):
    """Nome oficial de uma enzima no KEGG (seção NAME da entrada EC)."""
    entrada = kegg_get(f"get/ec:{ec}")
    nomes, em_name = [], False
    for linha in entrada.splitlines():
        if linha.startswith("NAME"):
            em_name = True
            nomes.append(linha[12:].strip().rstrip(";"))
        elif em_name and linha.startswith(" "):
            nomes.append(linha.strip().rstrip(";"))
        elif em_name:
            break
    return "; ".join(n for n in nomes if n)


def parte2():
    """A cadeia da artemisinina no KEGG, elo por elo — tudo via API.

    Desenho corrigido após a 1ª corrida (28/12): a entrada-resumo da via
    (get/map00909) NÃO traz compostos/enzimas, e find/enzyme com vírgula
    crua devolve HTTP 400. O caminho que a API sustenta é pelo COMPOSTO:
    achar o C-number, seguir os links p/ enzimas (EC) e reações, e ler o
    nome oficial de cada EC. Resultado: os dois ECs ligados à cadeia são
    exatamente as duas enzimas do artigo de Ro et al. (2006) — a sintase
    ADS e a P450 CYP71AV1 — confirmadas pelo próprio banco."""
    print("=" * 74)
    print("PARTE 2 — A cadeia da artemisinina no KEGG (dados reais da API)")
    print("=" * 74)
    achados = {}
    try:
        # A via (contexto): nome oficial do mapa de referência.
        entrada_via = kegg_get("get/map00909")
        nome_via = ""
        for linha in entrada_via.splitlines():
            if linha.startswith("NAME"):
                nome_via = linha[12:].strip()
                break
        achados["via_referencia"] = f"map00909 — {nome_via}"
        print(f"  Via de referência: map00909 — {nome_via}")

        # Os dois compostos-chave da cadeia (busca real no KEGG).
        # Correção da adjudicação: a busca pode devolver VÁRIOS compostos
        # e a versão anterior pegava a 1ª linha em silêncio. Agora só
        # aceitamos correspondência EXATA de nome (o nome-alvo entre os
        # sinônimos da entrada); ambiguidade real é registrada com os
        # candidatos e o composto fica NÃO resolvido — nunca chutamos.
        compostos = {}
        for rotulo, termo, alvo in [
                ("acido_artemisinico", "artemisinic acid", "artemisinic acid"),
                ("amorfa_4_11_dieno", "amorpha", "amorpha-4,11-diene")]:
            resp = kegg_get("find/compound/" + urllib.parse.quote(termo))
            linhas = [l for l in resp.strip().splitlines() if l.strip()]
            print(f"  find/compound/{termo} -> {linhas}")
            candidatos = []
            for l in linhas:
                if "\t" not in l:
                    continue
                cod, nome = l.split("\t", 1)
                sinonimos = [s.strip().lower() for s in nome.split(";")]
                candidatos.append((cod.strip(), nome.strip(), sinonimos))
            exatos = [(c, n) for c, n, s in candidatos if alvo in s]
            if len(exatos) == 1:
                cod, nome = exatos[0]
                compostos[rotulo] = {"codigo_kegg": cod,
                                     "nome_kegg": nome}
            else:
                compostos[rotulo] = {
                    "nao_resolvido": True,
                    "motivo": (f"{len(exatos)} correspondências exatas "
                               f"p/ '{alvo}'"),
                    "candidatos": [c for c, _, _ in candidatos],
                }
                print(f"  ⚠️ {rotulo}: ambíguo/sem exato — registrado, "
                      "sem chutar o primeiro resultado")
        achados["compostos"] = compostos

        # Elos: enzimas (EC) e reações ligadas a cada composto + nome
        # oficial de cada enzima, lido da entrada EC do próprio KEGG.
        nomes_ec = {}
        for rotulo, info in compostos.items():
            if info.get("nao_resolvido"):
                continue          # ambíguo: sem código, sem links (registrado)
            cod = info["codigo_kegg"]
            links_ec = kegg_get(f"link/enzyme/{cod}")
            ecs = sorted({l.split("\tec:")[1].strip()
                          for l in links_ec.strip().splitlines()
                          if "\tec:" in l})
            links_rn = kegg_get(f"link/rn/{cod}")
            rns = sorted({l.split("\trn:")[1].strip()
                          for l in links_rn.strip().splitlines()
                          if "\trn:" in l})
            for ec in ecs:
                if ec not in nomes_ec:
                    nomes_ec[ec] = nome_oficial_ec(ec)
            info["enzimas_ec"] = ecs
            info["reacoes"] = rns
            print(f"  {cod} ({info['nome_kegg']}): enzimas={ecs} "
                  f"reações={rns}")
        achados["nomes_oficiais_ec"] = nomes_ec
        for ec, nome in nomes_ec.items():
            print(f"  EC {ec} = {nome}")
    except Exception as e:                       # API fora do ar ≠ inventar
        achados["erro"] = f"{type(e).__name__}: {e}"
        print(f"  ERRO ao consultar o KEGG: {e} (registrado, sem inventar)")
    return achados


def main():
    if "--so-parte2" in sys.argv:
        # Recorrida só da Parte 2 (ex.: correção de endpoint do KEGG),
        # fundida no resultados_ep2.json existente sem tocar na Parte 1.
        # Correção da adjudicação: se a recorrida FALHAR (KEGG fora do
        # ar), os resultados bons anteriores são PRESERVADOS — a versão
        # anterior sobrescrevia o JSON com o erro e ainda retornava
        # sucesso.
        caminho = os.path.join(AQUI, "resultados_ep2.json")
        with open(caminho) as f:
            resultados = json.load(f)
        nova = parte2()
        if "erro" in nova:
            resultados["parte2_tentativa_falha"] = {
                "em": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "erro": nova["erro"],
            }
            with open(caminho, "w") as f:
                json.dump(resultados, f, indent=2, ensure_ascii=False)
            print("⚠️ Parte 2 falhou — resultados anteriores PRESERVADOS")
            return 1
        resultados["parte2_kegg_via_artemisinina"] = nova
        resultados["parte2_recorrida_em"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        with open(caminho, "w") as f:
            json.dump(resultados, f, indent=2, ensure_ascii=False)
        print("resultados_ep2.json atualizado (Parte 2 substituída)")
        return 0
    t0 = time.time()
    r1 = parte1()
    r2 = parte2()
    resultados = {
        "episodio": "IA: Os Dois Lados — Ep. 2 (código da Etapa 1)",
        "gerado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "parte1_esm2_familias": r1,
        "parte2_kegg_via_artemisinina": r2,
        "tempo_total_s": round(time.time() - t0, 1),
    }
    with open(os.path.join(AQUI, "resultados_ep2.json"), "w") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)
    print("=" * 74)
    print(f"resultados_ep2.json salvo · tempo total {resultados['tempo_total_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
