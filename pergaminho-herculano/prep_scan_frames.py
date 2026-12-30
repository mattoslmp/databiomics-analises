#!/usr/bin/env python3
"""Prepara os 4 quadros 1080x1920 do trecho NOVO do escaneamento (etapa por
etapa) a partir das imagens REAIS de hidden_files/pergaminho-scan/, no mesmo
estilo fill_card do prep_assets.py original (fundo = a propria imagem
ampliada/desfocada/escurecida; frente = imagem inteira, sem distorcer).
Uso: ~/workspace/.venv-xtts/bin/python3 prep_scan_frames.py
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.expanduser("~/workspace/goals/100-seguidores-qualificados-por-dia-no-instagram")
HID2 = os.path.dirname(os.path.abspath(__file__))
SCAN = os.path.join(HID2, "scan")
W, H = 1080, 1920

def fill_card(src, out, max_h=1240, dark=0.45):
    im = Image.open(src).convert("RGB")
    bg = im.copy()
    s = max(W / bg.size[0], H / bg.size[1])
    bg = bg.resize((int(bg.size[0] * s) + 2, int(bg.size[1] * s) + 2), Image.LANCZOS)
    x = (bg.size[0] - W) // 2; y = (bg.size[1] - H) // 2
    bg = bg.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.eval(bg, lambda v: int(v * (1 - dark)))
    fg = im.copy()
    s2 = min((W - 48) / fg.size[0], max_h / fg.size[1])
    fg = fg.resize((int(fg.size[0] * s2), int(fg.size[1] * s2)), Image.LANCZOS)
    bg.paste(fg, ((W - fg.size[0]) // 2, (H - fg.size[1]) // 2))
    bg.save(out, quality=92)
    print("fill_card", os.path.basename(out), fg.size, flush=True)
    return out

fill_card(f"{SCAN}/foto-diamond-equipe.jpg", f"{HID2}/cena-scan1-diamond.jpg", max_h=1150)
fill_card(f"{SCAN}/fatia-tomografia.webp", f"{HID2}/cena-scan2-fatia.jpg")
fill_card(f"{SCAN}/desenrolamento-virtual.webp", f"{HID2}/cena-scan3-desenrola.jpg")
fill_card(f"{SCAN}/tinta-emergindo.webp", f"{HID2}/cena-scan4-tinta.jpg")
print("PREP_SCAN_DONE", flush=True)
