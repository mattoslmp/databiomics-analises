#!/usr/bin/env python3
"""Assets do Ep. 3: prints em alta + render animado da ubiquitina (1UBQ)."""
import os, subprocess
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa

HIDC = os.path.dirname(os.path.abspath(__file__))
STK = f"{HIDC}/stock"

# prints em alta resolução
subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", "1", "-l", "1",
                f"{STK}/vaswani2017.pdf", f"{STK}/print-vaswani-p1"], check=True)
subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", "2", "-l", "2",
                f"{STK}/vig2021.pdf", f"{STK}/print-vig-p2"], check=True)
print("prints ok", flush=True)

# ---- ubiquitina 1UBQ: coordenadas CA/CB (cadeia A, modelo 1) ----
def ler(pdb):
    ca, cb, ordem = {}, {}, []
    modelo = 0
    for linha in open(pdb):
        if linha.startswith("MODEL"):
            modelo += 1
            continue
        if linha.startswith("ENDMDL") and modelo >= 1:
            break
        if not linha.startswith("ATOM") or linha[21] != "A":
            continue
        nome = linha[12:16].strip()
        res = int(linha[22:26])
        xyz = np.array([float(linha[30:38]), float(linha[38:46]),
                        float(linha[46:54])])
        if nome == "CA":
            ca[res] = xyz
            ordem.append(res)
        elif nome == "CB":
            cb[res] = xyz
    ordem = sorted(set(ordem))
    CA = np.array([ca[r] for r in ordem])
    CB = np.array([cb.get(r, ca[r]) for r in ordem])
    return ordem, CA, CB

ordem, CA, CB = ler(f"{HIDC}/pdbs/1UBQ.pdb")
i26 = ordem.index(26)
i43 = ordem.index(43)
print("1UBQ residuos:", len(ordem), "V26 idx", i26, "L43 idx", i43, flush=True)

BG = (4/255, 12/255, 22/255)
outdir = f"{STK}/ubq-rot"
os.makedirs(outdir, exist_ok=True)
N = 144
centro = CA.mean(axis=0)
for k in range(N):
    az = -60 + 300 * k / N
    fig = plt.figure(figsize=(10.8, 8.4), dpi=100)
    fig.patch.set_facecolor(BG)
    ax = fig.add_subplot(111, projection="3d")
    ax.set_facecolor(BG)
    p = CA - centro
    ax.plot(p[:, 0], p[:, 1], p[:, 2], color="#67e8f9", lw=4.2, alpha=0.95)
    q = CB - centro
    ax.scatter(q[:, 0], q[:, 1], q[:, 2], s=44, c="#22d3ee", alpha=0.75,
               depthshade=False)
    a, b = q[i26], q[i43]
    ax.plot([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], color="#fbbf24",
            lw=2.6, ls=(0, (4, 2)))
    ax.scatter([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], s=420,
               c="#fbbf24", depthshade=False, edgecolors="#fff7ed",
               linewidths=1.6)
    m = (a + b) / 2
    ax.text(m[0], m[1], m[2] + 5.0, "7,0 Å", color="#fbbf24", fontsize=27,
            ha="center", weight="bold")
    lim = 20
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_zlim(-lim, lim)
    ax.view_init(elev=16, azim=az)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1))
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    fig.savefig(f"{outdir}/ubq-{k:03d}.png", facecolor=BG)
    plt.close(fig)
    if k % 36 == 0:
        print("frame", k, flush=True)
print("UBQ_ROT_DONE", flush=True)
