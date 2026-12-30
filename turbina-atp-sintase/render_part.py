#!/usr/bin/env python3
"""Renderiza um trecho dos clipes 8H9S. Args apos --: clip start_frame nframes start_angle
Settings otimizados (antialias 0, sampling 3, sem fancy/specular/depth_cue):
a estrutura e grande (~33k atomos) e os settings 'cheios' custavam ~400s/frame
em GL por software; estes custam ~40-60s com perda visual desprezivel em video."""
import os, subprocess, sys, time
argv = sys.argv[-4:]
CLIP, STARTF, NF, STARTA = argv[0], int(argv[1]), int(argv[2]), float(argv[3])
HIDF = os.path.dirname(os.path.abspath(__file__))
CIF = f"{HIDF}/pdb/8H9S_aligned.cif"
RW, RH = 720, 1280
ROTOR_SEL = "(chain 1+2+3+4+5+6+7+8 or chain G or chain I)"
from pymol import cmd
cmd.set("bg_rgb", [0.008, 0.047, 0.086])
cmd.set("antialias", 0)
cmd.set("cartoon_fancy_helices", 0)
cmd.set("cartoon_smooth_loops", 0)
cmd.set("cartoon_sampling", 3)
cmd.set("specular", 0.2)
cmd.set("depth_cue", 0)
for n, c in [("tealx",[0.15,0.78,0.72]),("cyanx",[0.35,0.75,0.95]),("lightx",[0.75,0.88,0.98]),("amberx",[1.0,0.72,0.10])]:
    cmd.set_color(n, c)
cmd.load(CIF, "atp")
cmd.remove("solvent"); cmd.remove("atp and chain J"); cmd.remove("atp and hetatm")
axis_pt = None
if CLIP == "rotor":
    f1 = cmd.get_coords("atp and chain A+B+C+D+E+F", 1).mean(axis=0)
    cr = cmd.get_coords("atp and chain 1+2+3+4+5+6+7+8", 1).mean(axis=0)
    axis_pt = [float((f1[0]+cr[0])/2), float((f1[1]+cr[1])/2), float((f1[2]+cr[2])/2)]
    cmd.create("rotor", f"atp and {ROTOR_SEL}")
    cmd.remove(f"atp and {ROTOR_SEL}")
    for obj in ("atp", "rotor"):
        cmd.hide("everything", obj); cmd.show_as("cartoon", obj)
    cmd.color("amberx", "rotor")
    cmd.zoom("atp or rotor", 8)
    if STARTA: cmd.rotate("y", STARTA, "rotor", camera=0, origin=axis_pt)
else:
    cmd.hide("everything"); cmd.show_as("cartoon", "atp")
    cmd.color("amberx", f"atp and {ROTOR_SEL}")
    cmd.zoom("atp", 8)
    if STARTA: cmd.rotate("y", STARTA)
cmd.color("tealx", "atp and chain A+B+C"); cmd.color("cyanx", "atp and chain D+E+F")
cmd.color("lightx", "atp and chain H+K+L+M+N+O+P+Q+R+S+T")
fdir = f"{HIDF}/frames-pdb/{CLIP}"
os.makedirs(fdir, exist_ok=True)
step = 360.0 / 48
for k in range(NF):
    i = STARTF + k
    t = time.time()
    cmd.png(f"{fdir}/f{i:03d}.png", width=RW, height=RH, ray=0)
    print(f"{CLIP} frame {i} {time.time()-t:.1f}s", flush=True)
    if CLIP == "rotor":
        cmd.rotate("y", step, "rotor", camera=0, origin=axis_pt)
    else:
        cmd.rotate("y", step)
print(f"PART_DONE {CLIP} {STARTF}", flush=True)
