#!/usr/bin/env python3
"""Clipes da estrutura REAL da ATP sintase humana (PDB 8H9S, Lai et al.,
Mol Cell 2023, crio-EM 2,53 A) p/ o video 'A turbina que gira dentro de voce'.
Usa o arquivo pre-alinhado 8H9S_aligned.cif (eixo longo F1->anel-c rotacionado
p/ o eixo Y por Rodrigues, ver make_aligned no historico da tarefa): cabeca F1
em cima, anel c embaixo, eixo gamma vertical.
Executar via: xvfb-run env PYTHONPATH=~/workspace/.pylibs-pymol \
  ~/workspace/.pylibs-pymol/bin/pymol -cq render_pdb_atp.py
Saida: assets/clip-pdb-turbina-full.mp4 e assets/clip-pdb-turbina-rotor.mp4
(1080x1920, 6s, 48 frames a 8fps de origem -> 24fps).

Mapeamento de cadeias (auth_asym_id do CIF = chain ID no PyMOL):
  alfa A,B,C | beta D,E,F | gamma G | delta H | epsilon I | IF1 J (REMOVIDO)
  subunidade b K | F6 L | d M | a N | OSCP O | 6.8PL P | proteina 8 Q |
  f R | g S | e T | anel c: cadeias 1,2,3,4,5,6,7,8 (8 copias)
Removidos: solvente, cadeia J (IF1, regulador) e todos os HETATM
  (ATP x3, ADP x2, Mg x5, cardiolipina CDL x2, fosfato 3PH x1).
Rotor (clip 2) = anel c (1-8) + gamma (G) + epsilon (I), em ambar.
Estator = todo o resto; cabeca alfa teal / beta ciano, demais light.
"""
import os, subprocess, time
HIDF = os.path.dirname(os.path.abspath(__file__))
CIF = f"{HIDF}/pdb/8H9S_aligned.cif"
FPS_SRC = 8
NFRAMES = 48
RW, RH = 720, 1280
ROTOR_SEL = "(chain 1+2+3+4+5+6+7+8 or chain G or chain I)"

from pymol import cmd

def base_settings():
    cmd.set("bg_rgb", [0.008, 0.047, 0.086])
    cmd.set("antialias", 1)
    cmd.set("cartoon_fancy_helices", 1)
    cmd.set("cartoon_smooth_loops", 1)
    cmd.set("specular", 0.4)
    cmd.set("depth_cue", 1)
    cmd.set_color("tealx", [0.15, 0.78, 0.72])
    cmd.set_color("cyanx", [0.35, 0.75, 0.95])
    cmd.set_color("lightx", [0.75, 0.88, 0.98])
    cmd.set_color("amberx", [1.0, 0.72, 0.10])

def load_clean():
    cmd.load(CIF, "atp")
    cmd.remove("solvent")
    cmd.remove("atp and chain J")   # IF1
    cmd.remove("atp and hetatm")    # ligantes/ions/lipidios

def colorize(sel_prefix="atp"):
    cmd.color("tealx", f"{sel_prefix} and chain A+B+C")
    cmd.color("cyanx", f"{sel_prefix} and chain D+E+F")
    cmd.color("lightx", f"{sel_prefix} and chain H+K+L+M+N+O+P+Q+R+S+T")

def encode(fdir, out_mp4):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS_SRC),
                    "-i", f"{fdir}/f%03d.png", "-vf", "scale=1080:1920,fps=24,format=yuv420p",
                    "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", out_mp4], check=True)
    print("CLIP_OK", out_mp4, flush=True)

def clip_full():
    cmd.reinitialize()
    base_settings()
    load_clean()
    cmd.hide("everything")
    cmd.show_as("cartoon", "atp")
    colorize("atp")
    cmd.color("amberx", f"atp and {ROTOR_SEL}")
    cmd.zoom("atp", 8)
    fdir = f"{HIDF}/frames-pdb/full"
    os.makedirs(fdir, exist_ok=True)
    step = 360.0 / NFRAMES
    for i in range(NFRAMES):
        t = time.time()
        cmd.png(f"{fdir}/f{i:03d}.png", width=RW, height=RH, ray=0)
        print(f"full frame {i} {time.time()-t:.1f}s", flush=True)
        cmd.rotate("y", step)
    encode(fdir, f"{HIDF}/assets/clip-pdb-turbina-full.mp4")

def clip_rotor():
    cmd.reinitialize()
    base_settings()
    load_clean()
    # ponto do eixo longo (media dos centroides F1 e anel c, coords alinhadas)
    f1 = cmd.get_coords("atp and chain A+B+C+D+E+F", 1).mean(axis=0)
    cr = cmd.get_coords("atp and chain 1+2+3+4+5+6+7+8", 1).mean(axis=0)
    axis_pt = [float((f1[0] + cr[0]) / 2), float((f1[1] + cr[1]) / 2), float((f1[2] + cr[2]) / 2)]
    print("AXIS_PT", axis_pt, flush=True)
    cmd.create("rotor", f"atp and {ROTOR_SEL}")
    cmd.remove(f"atp and {ROTOR_SEL}")
    for obj in ("atp", "rotor"):
        cmd.hide("everything", obj)
        cmd.show_as("cartoon", obj)
    colorize("atp")
    cmd.color("amberx", "rotor")
    cmd.zoom("atp or rotor", 8)  # camera fixa a partir daqui
    fdir = f"{HIDF}/frames-pdb/rotor"
    os.makedirs(fdir, exist_ok=True)
    step = 360.0 / NFRAMES
    for i in range(NFRAMES):
        t = time.time()
        cmd.png(f"{fdir}/f{i:03d}.png", width=RW, height=RH, ray=0)
        print(f"rotor frame {i} {time.time()-t:.1f}s", flush=True)
        cmd.rotate("y", step, "rotor", camera=0, origin=axis_pt)
    encode(fdir, f"{HIDF}/assets/clip-pdb-turbina-rotor.mp4")

clip_full()
clip_rotor()
print("ATP_PDB_DONE", flush=True)
