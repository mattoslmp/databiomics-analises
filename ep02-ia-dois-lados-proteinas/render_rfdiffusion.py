#!/usr/bin/env python3
"""Clipe rotativo da estrutura REAL 8SK7: ligante HA_20 desenhado pelo
RFdiffusion (cadeias X,Y,Z, ambar) ligado a hemaglutinina da influenza
(cadeias A,B,C,G,H,I, teal/ciano) — crio-EM, Watson et al., Nature 2023.
Mesmo estilo de render_pdb_ep2.py. Saida: clip-rfdiffusion.mp4 (1080x1920)
+ stills p/ o gfx lado a lado (gfx-rfdiffusion-lado.jpg).
Executar: xvfb-run env PYTHONPATH=~/workspace/.pylibs-pymol \
  ~/workspace/.pylibs-pymol/bin/pymol -cq render_rfdiffusion.py
"""
import os, subprocess
HIDF = os.path.dirname(os.path.abspath(__file__))
FPS_SRC = 8
NFRAMES = 48
RW, RH = 720, 1280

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

base_settings()
cmd.load(f"{HIDF}/pdb/8SK7.pdb", "ha20")
cmd.remove("solvent")
cmd.remove("resn NAG")
cmd.hide("everything")
cmd.show_as("cartoon", "ha20")
# hemaglutinina: HA1 (A,B,C) teal, HA2 (G,H,I) ciano
cmd.color("tealx", "ha20 and chain A+B+C")
cmd.color("cyanx", "ha20 and chain G+H+I")
# ligante desenhado HA_20 (X,Y,Z): ambar
cmd.color("amberx", "ha20 and chain X+Y+Z")
cmd.orient("ha20")
cmd.zoom("ha20", 8)

fdir = f"{HIDF}/frames-rfdiffusion"
os.makedirs(fdir, exist_ok=True)
step = 360.0 / NFRAMES
for i in range(NFRAMES):
    cmd.png(f"{fdir}/f{i:03d}.png", width=RW, height=RH, ray=0)
    cmd.rotate("y", step)
out_mp4 = f"{HIDF}/clip-rfdiffusion.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS_SRC),
                "-i", f"{fdir}/f%03d.png", "-vf", "scale=1080:1920,fps=24,format=yuv420p",
                "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", out_mp4], check=True)
print("CLIP_OK", out_mp4, flush=True)

# stills p/ o lado a lado: (1) so o ligante; (2) o complexo
cmd.png(f"{HIDF}/still-complexo.png", width=900, height=900, ray=1)
cmd.hide("cartoon", "ha20 and chain A+B+C+G+H+I")
cmd.orient("ha20 and chain X+Y+Z")
cmd.zoom("ha20 and chain X+Y+Z", 6)
cmd.png(f"{HIDF}/still-binder.png", width=900, height=900, ray=1)
print("STILLS_OK", flush=True)
