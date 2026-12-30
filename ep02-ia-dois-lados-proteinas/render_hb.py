#!/usr/bin/env python3
"""Somente hemoglobina (1A3N) — retomada apos queda do processo principal.
Mesmos parametros de render_pdb_ep2.py. Saida: clip-hemoglobina.mp4."""
import os, subprocess
HIDF = os.path.dirname(os.path.abspath(__file__))
PDB = f"{HIDF}/pdb"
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
    cmd.set_color("redx", [0.92, 0.35, 0.32])
    cmd.set_color("darkredx", [0.65, 0.22, 0.25])

def render(pdb, name, label, setup):
    cmd.reinitialize()
    base_settings()
    cmd.load(pdb, name)
    cmd.remove("solvent")
    cmd.hide("everything")
    setup(name)
    cmd.orient(name)
    cmd.zoom(name, 8)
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

def setup_hemoglobin(n):
    cmd.show_as("cartoon", n)
    chains = cmd.get_chains(n)
    cols = ["redx", "darkredx", "redx", "darkredx"]
    for i, ch in enumerate(chains[:4]):
        cmd.color(cols[i % len(cols)], f"{n} and chain {ch}")
    cmd.show("spheres", f"{n} and resn HEM")
    cmd.color("amberx", f"{n} and resn HEM")
    cmd.set("sphere_scale", 0.9, f"{n} and resn HEM")

render(f"{PDB}/1A3N.pdb", "hemoglobina", "hemoglobina", setup_hemoglobin)
print("PDB_HB_DONE", flush=True)
