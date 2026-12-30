#!/usr/bin/env python3
"""Renders REAIS do PDB p/ Transposons Ep. 1 (LINE-1):
- 2YKO: trimero parcial da ORF1p humana (res. 104-330) — branco-perolado.
- 9HDR: complexo ORF2p-DNA-RNA do TPRT — SOMENTE a porcao humana da cadeia A
  (UniProt O00370, res. 1-1275; tags His/Strep/MBP sao os res. negativos e sao
  removidos), cadeia G nao atribuida e ligante D3T ocultos. ORF2p violeta,
  DNA #77C8FF, RNA verde-menta.
Executar: xvfb-run -a env PYTHONPATH=~/workspace/.pylibs-pymol \
  ~/workspace/.pylibs-pymol/bin/pymol -cq render_pdb_transposons.py
Saida: clip-orf1p-2yko.mp4 e clip-orf2p-9hdr.mp4 (1080x1920, 6s, loop 360).
"""
import os, subprocess
HIDF = os.path.dirname(os.path.abspath(__file__))
FPS_SRC = 8
NFRAMES = 48
RW, RH = 720, 1280

from pymol import cmd

def base_settings():
    cmd.set("bg_rgb", [0.012, 0.063, 0.102])  # navy profundo
    cmd.set("antialias", 1)
    cmd.set("cartoon_fancy_helices", 1)
    cmd.set("cartoon_smooth_loops", 1)
    cmd.set("specular", 0.4)
    cmd.set("depth_cue", 1)
    cmd.set_color("pearlx", [0.851, 0.969, 0.980])   # #D9F7FA
    cmd.set_color("violetx", [0.60, 0.42, 0.95])
    cmd.set_color("dnax", [0.467, 0.784, 1.0])       # #77C8FF
    cmd.set_color("rnax", [0.45, 0.95, 0.72])

def render(name, label, setup):
    setup(name)
    cmd.orient(name)
    cmd.zoom(name, 6)
    fdir = f"{HIDF}/frames-{label}"
    os.makedirs(fdir, exist_ok=True)
    step = 360.0 / NFRAMES
    for i in range(NFRAMES):
        cmd.png(f"{fdir}/f{i:03d}.png", width=RW, height=RH, ray=0)
        cmd.rotate("y", step)
    out_mp4 = f"{HIDF}/clip-{label}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS_SRC),
                    "-i", f"{fdir}/f%03d.png", "-vf", "scale=1080:1920,fps=24,format=yuv420p",
                    "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", out_mp4], check=True)
    print("CLIP_OK", out_mp4, flush=True)

# ---------- 2YKO ----------
cmd.reinitialize(); base_settings()
cmd.load(f"{HIDF}/assets/pdb/2YKO.cif", "orf1p")
cmd.remove("solvent")
cmd.remove("orf1p and resn CL")
cmd.hide("everything")
def setup_2yko(n):
    cmd.show_as("cartoon", n)
    cmd.color("pearlx", n)
render("orf1p", "orf1p-2yko", setup_2yko)

# ---------- 9HDR ----------
cmd.reinitialize(); base_settings()
cmd.load(f"{HIDF}/assets/pdb/9HDR.cif", "orf2p")
# conferencia: resi 1 da cadeia A deve ser o inicio da ORF2p humana (MTGSNSHI...)
fa = cmd.get_fastastr("orf2p and chain A and resi 1-60")
print("9HDR chainA 1-60:", "".join(fa.split("\n")[1:])[:60], flush=True)
cmd.remove("orf2p and chain G")                 # acido nucleico nao atribuido
cmd.remove("orf2p and resn D3T")                # ligante fora da narracao
cmd.remove("solvent")
cmd.remove("orf2p and chain A and resi -999-0") # tags de expressao (His/Strep/MBP)
cmd.remove("orf2p and metals")
cmd.hide("everything")
def setup_9hdr(n):
    cmd.show_as("cartoon", f"{n} and chain A")
    cmd.color("violetx", f"{n} and chain A")
    cmd.show("sticks", f"{n} and chain B+C+E+F")
    cmd.color("dnax", f"{n} and chain B+C+E+F")
    cmd.show("sticks", f"{n} and chain D")
    cmd.color("rnax", f"{n} and chain D")
    cmd.set("stick_radius", 0.28)
render("orf2p", "orf2p-9hdr", setup_9hdr)
print("PDB_RENDER_DONE", flush=True)
