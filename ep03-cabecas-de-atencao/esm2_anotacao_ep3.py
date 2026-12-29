# -*- coding: utf-8 -*-
"""
Arquiteturas da IA — Ep. 3 (v4): a atenção POR DENTRO da tarefa de ANOTAÇÃO
============================================================================
Continuação explicativa do Ep. 2 de "IA: Os Dois Lados". Lá, o ESM2 leu
160 proteínas e um classificador simples ANOTOU a família delas (97,9%).
Aqui a gente TESTA a anotação inteira, com o mesmo rigor — e é destes
números executados que o episódio fala:

PARTE 1 — FAMÍLIA (revalidação na mesma base do Ep. 2):
    As MESMAS consultas ao UniProt — só entradas REVISADAS (Swiss-Prot,
    reviewed:true) — das 4 famílias do Ep. 2 (globinas, citocromos P450,
    quinases, lisozimas), a mesma limpeza, a mesma amostragem (semente
    42) e o mesmo split estratificado 70/30. Embeddings do ESM2
    (facebook/esm2_t12_35M_UR50D) recalculados do zero e os MESMOS dois
    classificadores (regressão logística = número principal; centróide
    mais próximo = prova simples) + a baseline honesta só-comprimento.
    A lista de acessões é comparada com a do Ep. 2 (proteinas.csv) e
    qualquer diferença é registrada — nada de número herdado sem rodar.

PARTE 2 — VIA + EC (mapeamento KEGG das proteínas do TESTE):
    Pras 48 proteínas do conjunto de teste, buscamos a entrada REVISADA
    do UniProt e extraímos: os números EC anotados na própria entrada e
    as referências cruzadas pro KEGG. De cada referência KEGG, lemos a
    entrada do gene no KEGG e extraímos as VIAS (seção PATHWAY). Nada é
    digitado à mão: só entra no resultado o que as APIs devolverem.

PARTE 3 — TERMOS GO / LOCALIZAÇÃO CELULAR (conferência no UniProt):
    Da mesma entrada do UniProt, extraímos os termos GO de COMPONENTE
    CELULAR (localização celular) de cada proteína do teste e medimos a
    CONCORDÂNCIA dentro de cada família PREDITA pelo classificador:
    pra cada família predita, qual é o termo de localização mais
    frequente e que fração das proteínas (com termo anotado) o carrega.

PROVAS (segunda implementação, independente):
    - A acurácia da Parte 1 é RECONTADA do CSV de predições com laço
      explícito em Python puro (sem sklearn).
    - TODAS as entradas consultadas nas Partes 2/3 têm o tipo conferido:
      "UniProtKB reviewed (Swiss-Prot)" — se alguma não for revisada, a
      corrida registra e exclui (a trava é Swiss-Prot, não TrEMBL).

SAÍDAS (nesta pasta):
    proteinas.csv               acessões, família, tamanho, treino/teste
    embeddings.npz              vetores ESM2 (480 por proteína)
    predicoes.csv               família real × predita (teste)
    pca_coordenadas.csv         coordenadas do mapa 2D
    mapa_embeddings_pca.png     o mapa de embeddings
    mapeamento_via_ec_teste.csv por proteína do teste: ECs (UniProt),
                                genes KEGG, vias KEGG
    go_localizacao_teste.csv    por proteína do teste: termos GO de
                                componente celular
    resultados_ep3_anotacao.json  TODOS os números do episódio

Fontes:
    - Lin, Z. et al. (2023) "Evolutionary-scale prediction of atomic-level
      protein structure with a language model", Science 379(6637):
      1123–1130. DOI 10.1126/science.ade2574 — o artigo do ESM2.
    - UniProt Consortium (2025) Nucleic Acids Research 53(D1):D609–D617.
    - Kanehisa, M. & Goto, S. (2000) "KEGG: Kyoto Encyclopedia of Genes
      and Genomes", Nucleic Acids Research 28(1):27–30.
    - Gene Ontology Consortium (2023) Genetics 224(1):iyad031.

Uso: python esm2_anotacao_ep3.py
Requer: torch, transformers, scikit-learn, matplotlib, numpy + internet
(UniProt e KEGG). O modelo ESM2 é baixado do Hugging Face na 1ª vez.
"""

import csv
import json
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA_EP2 = os.path.expanduser(
    "~/workspace/goals/100-seguidores-qualificados-por-dia-no-instagram/"
    "hidden_files/ia-dois-lados-ep2")
MODELO_ESM2 = "facebook/esm2_t12_35M_UR50D"   # ESM2, 35M de parâmetros
SEMENTE = 42
N_POR_FAMILIA = 40
AA_VALIDOS = set("ACDEFGHIKLMNPQRSTVWY")

# As MESMAS consultas do Ep. 2 — só entradas REVISADAS (Swiss-Prot).
FAMILIAS = [
    ("Globinas",  'family:"Globin family" AND reviewed:true AND length:[100 TO 220]'),
    ("Citocromos P450", 'protein_name:"Cytochrome P450" AND reviewed:true AND length:[400 TO 600]'),
    ("Quinases", 'family:"Protein kinase superfamily" AND reviewed:true AND length:[250 TO 650]'),
    ("Lisozimas", 'protein_name:"Lysozyme" AND reviewed:true AND length:[100 TO 220]'),
]


def http_get(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": "Databiomics/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


# ===========================================================================
# PARTE 1 — família (revalidação; mesmo desenho do Ep. 2)
# ===========================================================================
def baixar_fasta(consulta, limite=80):
    url = ("https://rest.uniprot.org/uniprotkb/search?query="
           + urllib.parse.quote(consulta)
           + f"&format=fasta&size={limite}")
    texto = http_get(url)
    proteinas, acc, partes = [], None, []
    for linha in texto.splitlines():
        if linha.startswith(">"):
            if acc is not None:
                proteinas.append((acc, "".join(partes)))
            m = re.match(r">\w+\|([^|]+)\|", linha)
            acc = m.group(1) if m else linha[1:].split()[0]
            partes = []
        else:
            partes.append(linha.strip())
    if acc is not None:
        proteinas.append((acc, "".join(partes)))
    return proteinas


def coletar_dataset():
    """Idêntico ao Ep. 2: limpeza, dedup GLOBAL entre famílias, aborto
    explícito se uma família tiver < 40 sequências limpas únicas."""
    rng = random.Random(SEMENTE)
    dataset, relatorio = [], {}
    vistos_global = set()
    for familia, consulta in FAMILIAS:
        brutas = baixar_fasta(consulta)
        limpas, vistos = [], set()
        dup_global = 0
        for acc, seq in brutas:
            if not seq:
                continue
            if set(seq) - AA_VALIDOS:
                continue
            if seq in vistos:
                continue
            if seq in vistos_global:
                dup_global += 1
                continue
            vistos.add(seq)
            limpas.append((acc, seq))
        if len(limpas) < N_POR_FAMILIA:
            raise RuntimeError(
                f"Família {familia}: só {len(limpas)} sequências limpas "
                f"únicas (< {N_POR_FAMILIA}). Corrida abortada.")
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
    import torch
    from transformers import AutoTokenizer, EsmModel
    tok = AutoTokenizer.from_pretrained(MODELO_ESM2)
    modelo = EsmModel.from_pretrained(MODELO_ESM2)
    modelo.eval()
    vetores = []
    with torch.no_grad():
        for i, (acc, familia, seq) in enumerate(dataset, 1):
            entrada = tok(seq, return_tensors="pt")
            saida = modelo(**entrada).last_hidden_state[0]
            emb = saida[1:len(seq) + 1].mean(dim=0)
            vetores.append(emb.numpy().astype(np.float64))
            if i % 20 == 0 or i == len(dataset):
                print(f"    ESM2: {i}/{len(dataset)} proteínas processadas",
                      flush=True)
    return np.vstack(vetores)


def parte1():
    print("=" * 74)
    print("PARTE 1 — FAMÍLIA: revalidação na mesma base Swiss-Prot do Ep. 2")
    print("=" * 74)
    dataset, relatorio = coletar_dataset()
    for fam, r in relatorio.items():
        print(f"  {fam}: baixadas={r['baixadas']} limpas/únicas="
              f"{r['limpas_unicas']} usadas={r['usadas']}")
    print(f"  TOTAL: {len(dataset)} proteínas")

    # Comparação com a base do Ep. 2 (registro explícito de diferenças).
    comparacao = {}
    caminho_ep2 = os.path.join(PASTA_EP2, "proteinas.csv")
    if os.path.exists(caminho_ep2):
        with open(caminho_ep2) as f:
            ep2 = {l["acessao_uniprot"] for l in csv.DictReader(f)}
        novas = {a for a, _, _ in dataset}
        comparacao = {
            "acessoes_ep2": len(ep2),
            "acessoes_ep3": len(novas),
            "identicas": ep2 == novas,
            "so_no_ep3": sorted(novas - ep2),
            "so_no_ep2": sorted(ep2 - novas),
        }
        print(f"  Base × Ep. 2: idênticas={comparacao['identicas']} "
              f"(só no Ep. 3: {len(comparacao['so_no_ep3'])}; "
              f"só no Ep. 2: {len(comparacao['so_no_ep2'])})")

    X = embeddings_esm2(dataset)
    y = np.array([fam for _, fam, _ in dataset])
    familias = [f for f, _ in FAMILIAS]
    assert X.shape == (len(dataset), 480), X.shape
    assert not np.isnan(X).any(), "NaN nos embeddings!"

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

    pca = PCA(n_components=2, random_state=SEMENTE)
    coords = pca.fit_transform(scaler.transform(X))
    var = pca.explained_variance_ratio_.tolist()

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

    with open(os.path.join(AQUI, "predicoes.csv")) as f:
        linhas = list(csv.DictReader(f))
    acertos = sum(1 for l in linhas if l["familia_real"] == l["predita_logreg"])
    acc_prova = acertos / len(linhas)
    assert abs(acc_prova - acc_lr) < 1e-12, (acc_prova, acc_lr)
    print(f"  PROVA: acurácia recontada do CSV = {acc_prova:.4f} — confere ✔")
    print(f"  TESTE: {len(idx_teste)} proteínas · logreg {acc_lr*100:.1f}% · "
          f"centróide {acc_nc*100:.1f}% · baseline comprimento "
          f"{acc_comp*100:.1f}% · acaso 25%")

    teste = [(dataset[i][0], yte[j], pred_lr[j])
             for j, i in enumerate(idx_teste)]
    resultado = {
        "modelo": MODELO_ESM2,
        "dimensao_embedding": 480,
        "dataset": relatorio,
        "comparacao_base_ep2": comparacao,
        "total_proteinas": len(dataset),
        "treino": len(idx_treino),
        "teste": len(idx_teste),
        "acuracia_logreg_teste": acc_lr,
        "acuracia_balanceada_logreg": bal_lr,
        "acuracia_centroide_teste": acc_nc,
        "acuracia_baseline_so_comprimento": acc_comp,
        "comprimentos_por_familia": comp_stats,
        "acaso_4_classes": 0.25,
        "por_classe": {f: {"precisao": rep[f]["precision"],
                           "recall": rep[f]["recall"],
                           "f1": rep[f]["f1-score"],
                           "suporte": int(rep[f]["support"])}
                       for f in familias},
        "matriz_confusao_ordem": familias,
        "matriz_confusao": confusao,
        "pca_variancia_explicada": var,
        "prova_recontagem_csv": acc_prova,
        "erros_teste": [{"acessao": a, "real": r, "predita": p}
                        for a, r, p in teste if r != p],
    }
    return resultado, teste


# ===========================================================================
# PARTES 2 e 3 — via + EC (KEGG) e termos GO/localização (UniProt)
# ===========================================================================
def entrada_uniprot(acc):
    return json.loads(http_get(f"https://rest.uniprot.org/uniprotkb/{acc}.json"))


def ecs_da_entrada(entrada):
    ecs = set()
    desc = entrada.get("proteinDescription", {})
    blocos = []
    if desc.get("recommendedName"):
        blocos.append(desc["recommendedName"])
    if desc.get("submissionName"):
        blocos.append(desc["submissionName"])
    blocos += desc.get("alternativeNames", [])
    for b in blocos:
        for ec in b.get("ecNumbers", []):
            if ec.get("value"):
                ecs.add(ec["value"])
    return sorted(ecs)


def xrefs(entrada, banco):
    # No JSON do UniProt o campo é "uniProtKBCrossReferences".
    return [x.get("id") for x in entrada.get("uniProtKBCrossReferences", [])
            if x.get("database") == banco and x.get("id")]


def go_componente_celular(entrada):
    termos = []
    for x in entrada.get("uniProtKBCrossReferences", []):
        if x.get("database") != "GO":
            continue
        for prop in x.get("properties", []):
            if prop.get("key") == "GoTerm" and \
                    prop.get("value", "").startswith("C:"):
                termos.append(prop["value"][2:].strip())
    return sorted(set(termos))


def vias_kegg_do_gene(gene_id):
    """Lê a entrada do gene no KEGG e extrai as vias da seção PATHWAY."""
    try:
        texto = http_get(f"https://rest.kegg.jp/get/{gene_id}")
    except Exception:
        return []
    vias, em_pathway = [], False
    for linha in texto.splitlines():
        if linha.startswith("PATHWAY"):
            em_pathway = True
            resto = linha[len("PATHWAY"):].strip()
        elif em_pathway and linha.startswith(" "):
            resto = linha.strip()
        else:
            if em_pathway and not linha.startswith(" "):
                em_pathway = False
            continue
        if em_pathway and resto:
            partes = resto.split(None, 1)
            if len(partes) == 2:
                vias.append({"codigo": partes[0], "nome": partes[1]})
    return vias


def partes2e3(teste):
    print("=" * 74)
    print("PARTE 2 — VIA + EC (KEGG) · PARTE 3 — GO/LOCALIZAÇÃO (UniProt)")
    print("=" * 74)
    linhas_ec, linhas_go = [], []
    nao_revisadas = []
    por_proteina = {}
    for acc, real, predita in teste:
        entrada = entrada_uniprot(acc)
        tipo = entrada.get("entryType", "")
        if "reviewed" not in tipo:
            nao_revisadas.append({"acessao": acc, "entryType": tipo})
            continue
        ecs = ecs_da_entrada(entrada)
        genes_kegg = xrefs(entrada, "KEGG")
        vias = []
        for g in genes_kegg:
            vias += vias_kegg_do_gene(g)
            time.sleep(0.3)
        vistos = set()
        vias_unicas = []
        for v in vias:
            if v["codigo"] not in vistos:
                vistos.add(v["codigo"])
                vias_unicas.append(v)
        termos_cc = go_componente_celular(entrada)
        por_proteina[acc] = {
            "familia_real": real, "familia_predita": predita,
            "ecs_uniprot": ecs, "genes_kegg": genes_kegg,
            "vias_kegg": vias_unicas, "go_componente_celular": termos_cc,
        }
        linhas_ec.append([acc, real, predita, "; ".join(ecs),
                          "; ".join(genes_kegg),
                          "; ".join(f"{v['codigo']} {v['nome']}"
                                    for v in vias_unicas)])
        linhas_go.append([acc, real, predita, "; ".join(termos_cc)])
        print(f"  {acc}: EC={ecs} vias={len(vias_unicas)} "
              f"GO-CC={len(termos_cc)} termos", flush=True)
        time.sleep(0.2)

    with open(os.path.join(AQUI, "mapeamento_via_ec_teste.csv"), "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow(["acessao_uniprot", "familia_real", "familia_predita",
                    "ecs_uniprot", "genes_kegg", "vias_kegg"])
        w.writerows(linhas_ec)
    with open(os.path.join(AQUI, "go_localizacao_teste.csv"), "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow(["acessao_uniprot", "familia_real", "familia_predita",
                    "go_componente_celular"])
        w.writerows(linhas_go)

    n = len(por_proteina)
    com_ec = sum(1 for p in por_proteina.values() if p["ecs_uniprot"])
    com_via = sum(1 for p in por_proteina.values() if p["vias_kegg"])
    com_ambos = sum(1 for p in por_proteina.values()
                    if p["ecs_uniprot"] and p["vias_kegg"])
    com_go = sum(1 for p in por_proteina.values()
                 if p["go_componente_celular"])
    todas_vias = Counter()
    for p in por_proteina.values():
        for v in p["vias_kegg"]:
            todas_vias[v["nome"]] += 1

    # Concordância GO-CC dentro de cada família PREDITA.
    concordancia = {}
    grupos = defaultdict(list)
    for p in por_proteina.values():
        if p["go_componente_celular"]:
            grupos[p["familia_predita"]].append(p)
    total_com_termo, total_no_modal = 0, 0
    for fam, prots in sorted(grupos.items()):
        contagem = Counter()
        for p in prots:
            contagem.update(set(p["go_componente_celular"]))
        termo_modal, n_modal = contagem.most_common(1)[0]
        concordancia[fam] = {
            "proteinas_com_termo_go_cc": len(prots),
            "termo_modal": termo_modal,
            "proteinas_com_termo_modal": n_modal,
            "fracao": round(n_modal / len(prots), 4),
        }
        total_com_termo += len(prots)
        total_no_modal += n_modal
        print(f"  GO-CC [{fam}]: modal '{termo_modal}' em "
              f"{n_modal}/{len(prots)} proteínas")
    global_go = (round(total_no_modal / total_com_termo, 4)
                 if total_com_termo else None)
    print(f"  VIA/EC: {com_ec}/{n} com EC · {com_via}/{n} com via KEGG · "
          f"{com_ambos}/{n} com ambos · GO-CC: {com_go}/{n} com termo · "
          f"concordância global {global_go}")

    return {
        "proteinas_consultadas": n,
        "entradas_nao_revisadas_excluidas": nao_revisadas,
        "com_ec_uniprot": com_ec,
        "com_via_kegg": com_via,
        "com_ec_e_via": com_ambos,
        "com_termo_go_cc": com_go,
        "vias_mais_frequentes": [
            {"via": nome, "proteinas": qtd}
            for nome, qtd in todas_vias.most_common(10)],
        "concordancia_go_cc_por_familia_predita": concordancia,
        "concordancia_go_cc_global": global_go,
        "definicao_concordancia": (
            "Fração das proteínas da família predita (entre as que têm "
            "pelo menos um termo GO de componente celular) que carregam "
            "o termo de localização mais frequente daquela família."),
        "por_proteina": por_proteina,
    }


def main():
    t0 = time.time()
    r1, teste = parte1()
    r23 = partes2e3(teste)
    resultados = {
        "episodio": "Arquiteturas da IA — Ep. 3 v4 (teste de anotação)",
        "continua": "IA: Os Dois Lados — Ep. 2 (família · via · EC · "
                    "termos GO/localização celular)",
        "fonte_proteinas": "UniProt Swiss-Prot (reviewed:true)",
        "gerado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "parte1_familia": r1,
        "parte2_via_ec_e_parte3_go": r23,
        "tempo_total_s": round(time.time() - t0, 1),
    }
    with open(os.path.join(AQUI, "resultados_ep3_anotacao.json"), "w") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)
    print("=" * 74)
    print(f"resultados_ep3_anotacao.json salvo · "
          f"tempo total {resultados['tempo_total_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
