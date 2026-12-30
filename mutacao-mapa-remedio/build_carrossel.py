# Carrossel piloto "Mapa Mutação → Remédio" — 9 slides 1080x1350 (4:5)
# Fatos: SOMENTE os auditados de files/previa-2026-12-28-2130.md + estudo-carrosseis.
# Estruturas: crops dos renders REAIS do PDB produzidos pro video de Mutacoes.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser("~/workspace/goals/100-seguidores-qualificados-por-dia-no-instagram")
HID = f"{BASE}/hidden_files"
OUT = f"{BASE}/files/carrossel-mapa-mutacao"
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(size, bold=True): return ImageFont.truetype(FB if bold else FR, size)

BG_TOP = (8, 23, 38); BG_BOT = (4, 11, 18)
PANEL = (13, 33, 54); PANEL2 = (10, 26, 43)
CYAN = (103, 232, 249); CYAN2 = (53, 196, 232)
YELLOW = (255, 194, 31); WHITE = (255, 255, 255)
GRAY = (179, 205, 224); DGRAY = (120, 150, 175)
GREEN = (74, 222, 128)

def bg():
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        px_row = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        for x in range(0, W, 8):
            for dx in range(8):
                if x + dx < W: px[x + dx, y] = px_row
    return im.convert("RGBA")

def chip_logo(path, wdt):
    im = Image.open(path).convert("RGB")
    r = wdt / im.width
    im = im.resize((wdt, int(im.height * r)))
    chip = Image.new("RGBA", (im.width + 16, im.height + 16), (255, 255, 255, 255))
    chip.paste(im, (8, 8))
    return chip

LOGO_D = chip_logo(f"{HID}/transformer-mesa/logo-databiomics.png", 92)
LOGO_W = chip_logo(f"{HID}/logo-wbpereira-hires.png", 74)

def header(im, n, kicker="MAPA MUTAÇÃO → REMÉDIO"):
    im.alpha_composite(LOGO_D, (36, 30))
    im.alpha_composite(LOGO_W, (W - 36 - LOGO_W.width, 30))
    d = ImageDraw.Draw(im)
    tw = d.textlength(kicker, font=F(30))
    x0 = (W - tw) / 2 - 26
    d.rounded_rectangle([x0, 40, x0 + tw + 52, 96], 28, outline=CYAN2 + (255,), width=2)
    d.text((W / 2, 68), kicker, font=F(30), fill=CYAN + (255,), anchor="mm")
    d.text((W - 44, H - 46), f"{n}/9", font=F(30, False), fill=DGRAY + (255,), anchor="rs")
    d.text((44, H - 46), "@databiomicsai • Leandro de Mattos Pereira",
           font=F(28, False), fill=DGRAY + (255,), anchor="ls")
    return d

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def text_c(d, cx, y, text, font, fill=WHITE, lh=None, maxw=960):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(d, text, font, maxw):
        d.text((cx, y), ln, font=font, fill=fill + (255,), anchor="ma"); y += lh
    return y

def text_l(d, x, y, text, font, fill=WHITE, lh=None, maxw=980):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill + (255,), anchor="la"); y += lh
    return y

def panel(d, x0, y0, x1, y1, fill=PANEL):
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=fill + (255,),
                        outline=(38, 74, 102, 255), width=2)

def arrow(d, x0, y, x1, color=YELLOW, wdt=7):
    d.line([x0, y, x1 - 18, y], fill=color + (255,), width=wdt)
    d.polygon([(x1 - 20, y - 13), (x1 - 20, y + 13), (x1 + 6, y)], fill=color + (255,))

def struct_img(name, wdt):
    if name.startswith("DUO:"):  # dois renders lado a lado (cada um quadrado)
        a, b = name[4:].split("+")
        ia = Image.open(f"{HID}/mutacoes/destaque/{a}").convert("RGB")
        ib = Image.open(f"{HID}/mutacoes/destaque/{b}").convert("RGB")
        half = wdt // 2
        ia = ia.resize((half, half)); ib = ib.resize((half, half))
        comp = Image.new("RGB", (wdt, half))
        comp.paste(ia, (0, 0)); comp.paste(ib, (half, 0))
        return comp.convert("RGBA")
    if name.startswith("DEST:"):  # render proprio a partir do PDB, residuo destacado (quadrado, sem crop)
        im = Image.open(f"{HID}/mutacoes/destaque/{name[5:]}").convert("RGB")
        r = wdt / im.width
        return im.resize((wdt, int(im.height * r))).convert("RGBA")
    im = Image.open(f"{HID}/mutacoes/{name}").convert("RGB")
    im = im.crop((40, 380, 1040, 1420))  # so a estrutura (sem a legenda da cena)
    r = wdt / im.width
    return im.resize((wdt, int(im.height * r))).convert("RGBA")

def save(im, n, name=None):
    p = f"{OUT}/slide-{n}.png"
    im.convert("RGB").save(p, quality=95)
    print("saved", p)
    return p

# ---------- SLIDE 1 — MAPA-RESUMO DA TRÍADE (correcao Leandro 19:19) ----------
TRIADE = [("câncer de pulmão", "EGFR del19/L858R", "gefitinibe · osimertinibe"),
          ("câncer de pulmão", "EGFR T790M (resistência)", "osimertinibe"),
          ("câncer de pulmão", "KRAS G12C", "sotorasibe · adagrasibe"),
          ("leucemia mieloide crônica", "BCR-ABL1", "imatinibe"),
          ("melanoma", "BRAF V600E", "vemurafenibe"),
          ("mama/ovário hereditário", "BRCA1/2", "olaparibe"),
          ("câncer de mama", "HER2 amplificado", "trastuzumabe")]

def triade_rows(d, y, pitch=118, ph=100):
    for i, (canc, mut, rem) in enumerate(TRIADE):
        yy = y + i * pitch
        panel(d, 56, yy, W - 56, yy + ph, PANEL if i % 2 == 0 else PANEL2)
        cx = 88
        d.text((cx, yy + 12), canc + " · ", font=F(30, False), fill=GRAY + (255,), anchor="la")
        cx += d.textlength(canc + " · ", font=F(30, False))
        d.text((cx, yy + 10), mut, font=F(34), fill=WHITE + (255,), anchor="la")
        arrow(d, 88, yy + 72, 148)
        d.text((176, yy + 50), rem, font=F(32), fill=GREEN + (255,), anchor="la")
    return y + len(TRIADE) * pitch

im = bg(); d = header(im, 1)
y = text_c(d, W/2, 138, "O MAPA-RESUMO", F(62), YELLOW); y += 10
y = text_c(d, W/2, y, "câncer · mutação · remédio — a tríade de todos os casos", F(34, False), GRAY); y += 30
y = triade_rows(d, y)
y += 18
text_c(d, W/2, y, "A mutação que era sentença virou endereço de remédio. Arrasta →", F(34), CYAN)
save(im, 1)

# ---------- SLIDE 2 — segundo gancho ----------
im = bg(); d = header(im, 2)
y = text_c(d, W/2, 230, "Não é metáfora.", F(88), YELLOW)
y += 30
y = text_c(d, W/2, y, "Hoje o médico lê a letra trocada no DNA", F(50), WHITE)
y = text_c(d, W/2, y, "ANTES de escolher o remédio.", F(50), CYAN)
y += 60
genes = [("EGFR", "pulmão"), ("KRAS", "pulmão"), ("BCR-ABL", "leucemia"),
         ("BRAF", "melanoma"), ("BRCA", "mama/ovário"), ("HER2", "mama")]
bw, bh = 288, 96
for i, (g, canc) in enumerate(genes):
    cx = 44 + (i % 3) * (bw + 24); cy = y + (i // 3) * (bh + 24)
    panel(d, cx, cy, cx + bw, cy + bh, PANEL2)
    d.text((cx + bw/2, cy + 14), g, font=F(40), fill=WHITE + (255,), anchor="ma")
    d.text((cx + bw/2, cy + 62), canc, font=F(26, False), fill=GRAY + (255,), anchor="ma")
y += 2 * bh + 24 + 60
text_c(d, W/2, y, "6 exemplos reais →", F(54), YELLOW)
save(im, 2)

# ---------- SLIDES 3-5 — uma mutacao por slide ----------
def mut_slide(n, gene, cancer, troca_lines, efeito, remedio, ano, img, img_label, extra=None, imgw=320):
    im = bg(); d = header(im, n)
    y = 140
    d.text((W/2, y), gene, font=F(84), fill=CYAN + (255,), anchor="ma"); y += 106
    y = text_c(d, W/2, y, cancer, F(36, False), GRAY)
    y += 20
    ph = 40 + 54 * len(troca_lines)
    panel(d, 64, y, W - 64, y + ph)
    yy = y + 22
    for ln in troca_lines:
        d.text((W/2, yy), ln, font=F(40), fill=WHITE + (255,), anchor="ma"); yy += 54
    y += ph + 26
    y = text_c(d, W/2, y, efeito, F(38), WHITE)
    y += 18
    sim = struct_img(img, imgw)
    im.alpha_composite(sim, ((W - imgw)//2, y))
    ylab = text_c(d, W/2, y + sim.height + 6, img_label, F(25, False), DGRAY, maxw=1000)
    y += sim.height + 20 + (ylab - (y + sim.height + 6))
    arrow(d, W/2 - 30, y + 8, W/2 + 30)
    y += 36
    panel(d, 64, y, W - 64, y + 148, PANEL2)
    d.text((W/2, y + 16), remedio, font=F(44), fill=GREEN + (255,), anchor="ma")
    text_c(d, W/2, y + 78, ano, F(27, False), GRAY, maxw=920)
    save(im, n)

mut_slide(3, "EGFR", "câncer de pulmão",
          ["deleção no éxon 19 (E746–A750)", "e a troca L858R: CTG → CGG"],
          "O receptor de crescimento trava no modo “ligado”.",
          "gefitinibe · osimertinibe", "a troca vira o alvo do remédio",
          "DUO:destaque-2ity-del19.png+destaque-2itz-l858r.png", "Renders dos PDB 2ITY (esq.) e 2ITZ (dir.) — laranja: trecho 746–750, o que some na deleção · rosa: Arg858, a L858R · amarelo: gefitinibe",
          imgw=660)
mut_slide(4, "KRAS G12C", "câncer de pulmão e outros",
          ["códon 12: GGT → TGT", "glicina vira cisteína"],
          "A cisteína nova é uma fechadura química que a proteína normal não tem.",
          "sotorasibe", "aprovado em 2021 · KRAS era “não drogável” por quase 40 anos",
          "DEST:destaque-6oim-g12c.png", "Estrutura renderizada do PDB 6OIM — rosa: Cys12, a mutação G12C · amarelo: sotorasibe grudado nela")
mut_slide(5, "BCR-ABL1", "leucemia mieloide crônica",
          ["translocação t(9;22)", "o cromossomo Filadélfia"],
          "Dois genes se fundem e nasce uma enzima ligada sem desligar nunca.",
          "imatinibe", "aprovado em 2001 · o 1º inibidor de quinase desenhado contra uma alteração molecular",
          "DEST:destaque-2hyy.png", "Estrutura renderizada do PDB 2HYY — domínio quinase do ABL1 HUMANO, com o imatinibe (amarelo) no bolso; é a metade-alvo da fusão")

# ---------- SLIDE 6 — tres setas rapidas ----------
im = bg(); d = header(im, 6)
y = text_c(d, W/2, 170, "E tem mais três:", F(64), WHITE); y += 30
rows = [("BRAF V600E", "melanoma · GTG → GAG", "vemurafenibe (2011)", "DEST:destaque-3og7-cadeiaB.png"),
        ("BRCA1 / BRCA2", "câncer de mama/ovário · mutações herdadas", "olaparibe", None),
        ("HER2 amplificado", "câncer de mama · amplificação (cópias a mais do gene)", "trastuzumabe", None)]
for g, sub, rem, img in rows:
    panel(d, 64, y, W - 64, y + 268)
    d.text((100, y + 28), g, font=F(52), fill=CYAN + (255,), anchor="la")
    d.text((100, y + 100), sub, font=F(34, False), fill=GRAY + (255,), anchor="la")
    arrow(d, 100, y + 178, 168)
    d.text((196, y + 152), rem, font=F(46), fill=GREEN + (255,), anchor="la")
    if img:
        sim = struct_img(img, 190)
        im.alpha_composite(sim, (W - 64 - 190 - 18, y + 36))
    y += 268 + 30
text_c(d, W/2, y + 6, "Estrutura no 1º quadro: PDB 3OG7, cadeia B renderizada — Glu600 (V600E) em rosa. O vemurafenibe está depositado na cadeia A, onde a Glu600 não foi resolvida; por isso os dois não aparecem juntos.",
       F(26, False), DGRAY, maxw=1000)
save(im, 6)

# ---------- SLIDE 7 — limite honesto ----------
im = bg(); d = header(im, 7)
y = text_c(d, W/2, 240, "O limite honesto:", F(60), YELLOW); y += 26
y = text_c(d, W/2, y, "nem toda mutação tem remédio.", F(56), WHITE); y += 50
y = text_c(d, W/2, y, "Quem decide tratamento é o médico, com o teste validado. Isto é divulgação científica — não é recomendação.", F(40, False), GRAY); y += 60
panel(d, 64, y, W - 64, y + 240, PANEL2)
yy = text_l(d, 100, y + 34, "E é aí que a bioinformática entra:", F(44), CYAN, maxw=880); 
text_l(d, 100, yy + 6, "ler a letra certa, no gene certo, pra achar o endereço certo.", F(40, False), WHITE, maxw=880)
save(im, 7)

# ---------- SLIDE 8 — O MAPA (quadro completo; tambem e a entrega do DM) ----------
im = bg(); d = header(im, 8)
y = text_c(d, W/2, 146, "O MAPA COMPLETO", F(60), YELLOW); y += 12
y = text_c(d, W/2, y, "Mutação → remédio: salva este quadro.", F(36, False), GRAY); y += 36
y = triade_rows(d, y - 36, pitch=120, ph=102)
y += 22
text_c(d, W/2, y, "A mesma alteração que empurra o câncer é a que entrega o endereço do remédio.", F(36, False), CYAN)
save(im, 8)
# entrega do DM em alta (2x)
hi = Image.open(f"{OUT}/slide-8.png").resize((1620, 2025), Image.LANCZOS)
hi.save(f"{BASE}/files/mapa-mutacao-remedio-alta.png")
print("saved mapa alta")

# ---------- SLIDE 9 — CTA + referencias + creditos ----------
im = bg(); d = header(im, 9)
y = text_c(d, W/2, 170, "Manda pra quem acha que", F(58), WHITE)
y = text_c(d, W/2, y, "câncer é uma doença só.", F(58), YELLOW); y += 44
panel(d, 64, y, W - 64, y + 210, PANEL2)
yy = text_c(d, W/2, y + 26, "Segue @databiomicsai", F(46), CYAN)
text_c(d, W/2, yy + 4, "Comenta MUTAÇÃO que eu te mando este mapa em alta no DM.", F(38), WHITE)
y += 210 + 52
y = text_l(d, 64, y, "Referências (fontes primárias):", F(32), CYAN, maxw=950)
refs = ["• Lu et al., PLoS ONE 2011 (EGFR: 83% nos 42 pares) — DOI 10.1371/journal.pone.0024829",
        "• Canon et al., Nature 2019 (KRAS G12C/AMG 510) — DOI 10.1038/s41586-019-1694-1",
        "• Druker et al., NEJM 2001 (imatinibe) — DOI 10.1056/NEJM200104053441401",
        "• Estruturas renderizadas dos arquivos PDB: 2ITY, 2ITZ, 6JX4, 6OIM, 6UT0, 2HYY e 3OG7 (resíduo da mutação destacado)",
        "• Figuras de artigo: Nat Commun 2022 (Fig. 1b, deleções do éxon 19) · Trela et al. 2014 (Fig. 1, translocação)",
        "• Aprovações: FDA — imatinibe 2001 · vemurafenibe 2011 · osimertinibe 2015 · sotorasibe 2021"]
for r_ in refs:
    y = text_l(d, 64, y, r_, F(28, False), GRAY, lh=40, maxw=950)
y += 30
text_c(d, W/2, y, "Criado por Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas — Databiomics", F(30, False), WHITE)
save(im, 9)
print("CARROSSEL_DONE")
