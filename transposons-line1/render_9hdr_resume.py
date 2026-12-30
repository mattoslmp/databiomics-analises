import os, subprocess
HIDF = os.path.dirname(os.path.abspath(__file__))
from pymol import cmd
cmd.set("bg_rgb", [0.012, 0.063, 0.102]); cmd.set("antialias", 1)
cmd.set("cartoon_fancy_helices", 1); cmd.set("cartoon_smooth_loops", 1)
cmd.set("specular", 0.4); cmd.set("depth_cue", 1)
cmd.set_color("violetx", [0.60, 0.42, 0.95]); cmd.set_color("dnax", [0.467, 0.784, 1.0]); cmd.set_color("rnax", [0.45, 0.95, 0.72])
cmd.load(f"{HIDF}/assets/pdb/9HDR.cif", "orf2p")
cmd.remove("orf2p and chain G"); cmd.remove("orf2p and resn D3T"); cmd.remove("solvent")
cmd.remove("orf2p and chain A and resi -999-0"); cmd.remove("orf2p and metals")
cmd.hide("everything")
cmd.show_as("cartoon", "orf2p and chain A"); cmd.color("violetx", "orf2p and chain A")
cmd.show("sticks", "orf2p and chain B+C+E+F"); cmd.color("dnax", "orf2p and chain B+C+E+F")
cmd.show("sticks", "orf2p and chain D"); cmd.color("rnax", "orf2p and chain D")
cmd.set("stick_radius", 0.28)
cmd.orient("orf2p"); cmd.zoom("orf2p", 6)
fdir = f"{HIDF}/frames-orf2p-9hdr"
step = 360.0 / 48
# reproduz a rotacao dos frames ja renderizados (0..23) sem desenhar
for i in range(24): cmd.rotate("y", step)
for i in range(24, 48):
    if not os.path.exists(f"{fdir}/f{i:03d}.png"):
        cmd.png(f"{fdir}/f{i:03d}.png", width=720, height=1280, ray=0)
    cmd.rotate("y", step)
out_mp4 = f"{HIDF}/clip-orf2p-9hdr.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "8", "-i", f"{fdir}/f%03d.png",
                "-vf", "scale=1080:1920,fps=24,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                "-preset", "veryfast", out_mp4], check=True)
print("CLIP_OK", out_mp4, flush=True)
