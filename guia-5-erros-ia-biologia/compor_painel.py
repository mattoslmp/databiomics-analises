#!/usr/bin/env python3
"""Compoe o painel '5 erros de quem usa IA em biologia' (1080x1920).

Fundo gerado por IA (sem texto) + todo o texto desenhado via PIL,
para garantir portugues correto e legibilidade.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import textwrap
import os

BASE = os.path.dirname(os.path.abspath(__file__))
GOAL = os.path.abspath(os.path.join(BASE, "..", ".."))
BG = os.path.join(BASE, "media-generation-vertical-infographic-backgroun-0-a55de33e-8c41-4fa7-899f-c23b8b03b351.webp")
OUT = os.path.join(GOAL, "files", "guia-5-erros-painel.png")

W, H = 1080, 1920
NOTO = "/usr/share/fonts/truetype/noto"
F_BOLD = f"{NOTO}/NotoSans-Bold.ttf"
F_SEMI = f"{NOTO}/NotoSans-SemiBold.ttf"
F_MED = f"{NOTO}/NotoSans-Medium.ttf"
F_REG = f"{NOTO}/NotoSans-Regular.ttf"

WHITE = (255, 255, 255)
OFFWHITE = (214, 232, 240)
CYAN = (45, 212, 227)
TEAL = (32, 201, 178)
CARD_FILL = (5, 24, 46, 205)
CARD_BORDER = (45, 212, 227, 120)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, text, fnt, y, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = f"{cur} {wd}".strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


img = Image.open(BG).convert("RGB").resize((W, H))
# leve escurecimento central para contraste do texto
shade = Image.new("L", (W, H), 0)
sd = ImageDraw.Draw(shade)
sd.rectangle([0, 330, W, 1760], fill=90)
shade = shade.filter(ImageFilter.GaussianBlur(120))
dark = Image.new("RGB", (W, H), (3, 14, 30))
img = Image.composite(dark, img, shade.point(lambda v: v // 3))

draw = ImageDraw.Draw(img, "RGBA")

# ---------- cabecalho ----------
y = 78
centered(draw, "G U I A   R Á P I D O   D A   D A T A B I O M I C S", font(F_SEMI, 33), y, CYAN)

y = 138
f_big = font(F_BOLD, 118)
centered(draw, "5 ERROS", f_big, y, WHITE)
y += 138
f_t2 = font(F_BOLD, 63)
centered(draw, "DE QUEM USA IA", f_t2, y, WHITE)
y += 74
centered(draw, "EM BIOLOGIA", f_t2, y, TEAL)
y += 92

# divisor
draw.line([(W // 2 - 150, y), (W // 2 + 150, y)], fill=CYAN, width=4)
y += 26

f_sub = font(F_REG, 37)
for ln in wrap(draw, "A IA acerta muito — mas, quando erra, quase sempre é por um destes 5 motivos. Todos dá pra evitar.", f_sub, 880):
    centered(draw, ln, f_sub, y, OFFWHITE)
    y += 48

# ---------- cartoes dos 5 erros ----------
erros = [
    ("CORRELAÇÃO ESPÚRIA",
     "A IA aprende o fundo, não o sinal: chamou o husky de lobo só por causa da neve."),
    ("VAZAMENTO DE DADOS",
     "Informação do teste vaza pro treino — e a métrica vira mentira."),
    ("SEM VALIDAÇÃO EXTERNA",
     "Testar no mesmo dado do treino mede memorização, não generalização."),
    ("VIÉS NOS DADOS",
     "Dado torto, modelo torto: a IA aprende o atalho, não a tarefa."),
    ("MÉTRICA NO PROBLEMA ERRADO",
     "Nota alta medindo a coisa errada não vale nada. Inspecione os erros."),
]

CARD_X0, CARD_X1 = 56, W - 56
CARD_H, GAP = 208, 20
y += 22
f_title = font(F_BOLD, 40)
f_desc = font(F_REG, 34)

for i, (titulo, desc) in enumerate(erros, start=1):
    y0, y1 = y, y + CARD_H
    draw.rounded_rectangle([CARD_X0, y0, CARD_X1, y1], radius=26,
                           fill=CARD_FILL, outline=CARD_BORDER, width=2)
    # circulo com numero
    cx, cy, r = CARD_X0 + 92, (y0 + y1) // 2, 54
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(8, 145, 178))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=3)
    f_num = font(F_BOLD, 62)
    nw = draw.textlength(str(i), font=f_num)
    draw.text((cx - nw / 2, cy - 44), str(i), font=f_num, fill=WHITE)
    # titulo + descricao
    tx = CARD_X0 + 178
    max_w = CARD_X1 - tx - 30
    draw.text((tx, y0 + 30), titulo, font=f_title, fill=WHITE)
    dy = y0 + 88
    for ln in wrap(draw, desc, f_desc, max_w):
        draw.text((tx, dy), ln, font=f_desc, fill=OFFWHITE)
        dy += 44
    y = y1 + GAP

# ---------- rodape ----------
y += 6
# faixa escura atras do rodape para a onda clara do fundo nao cruzar o texto
draw.rounded_rectangle([CARD_X0, y - 16, CARD_X1, H - 44], radius=26,
                       fill=(5, 24, 46, 190))
draw.line([(W // 2 - 150, y), (W // 2 + 150, y)], fill=CYAN, width=4)
y += 30
centered(draw, "@databiomicsai  •  Leandro de Mattos Pereira, PhD", font(F_SEMI, 38), y, WHITE)
y += 54
centered(draw, "Databiomics  •  databiomics.com", font(F_REG, 32), y, CYAN)

img.save(OUT, "PNG")
print("salvo:", OUT, img.size)
