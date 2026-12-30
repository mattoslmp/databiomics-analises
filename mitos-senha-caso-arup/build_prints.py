#!/usr/bin/env python3
"""Prints REAIS limpos (metodo da casa, igual ao Mpox): extrai o CONTEUDO REAL
das paginas oficiais (FBI via snapshot do Wayback da pagina real do fbi.gov,
Google Project Zero, CNN), remove navegacao/anuncios e renderiza o documento
limpo com WeasyPrint -> PDF -> PNG (pdftoppm). Nenhuma palavra e alterada;
trechos-chave ganham destaque amarelo editorial (destaque nosso).
"""
import re, html, subprocess, os
from bs4 import BeautifulSoup

PR = os.path.dirname(os.path.abspath(__file__))

CSS = """
@page { size: 860px 1200px; margin: 44px 46px; }
body { font-family: 'DejaVu Sans', sans-serif; font-size: 16.5px; line-height: 1.5; color: #14202b; }
.topbar { border-bottom: 4px solid #0b3d66; padding-bottom: 10px; margin-bottom: 18px; }
.topbar .site { font-size: 21px; font-weight: bold; color: #0b3d66; letter-spacing: .4px; }
.topbar .url { font-size: 12.5px; color: #5a6b7a; }
h1 { font-size: 25px; line-height: 1.25; margin: 6px 0 10px; color: #0d1b28; }
h2.sec { font-size: 18.5px; color: #0b3d66; margin: 20px 0 6px; border-bottom: 1.5px solid #c9d6e2; padding-bottom: 3px; }
p { margin: 7px 0; text-align: left; }
ul { margin: 6px 0 10px 18px; padding: 0; }
li { margin: 5px 0; }
.meta { font-size: 14px; color: #43566a; margin-bottom: 8px; }
.hl { background: #ffe97a; padding: 0 2px; border-radius: 2px; }
.kicker { font-size: 13px; font-weight: bold; letter-spacing: 1.6px; color: #8a6d00; text-transform: uppercase; }
"""

def esc(t):
    return html.escape(t)

def hi(text, phrases):
    out = esc(text)
    for ph in phrases:
        e = esc(ph)
        if e in out:
            out = out.replace(e, f'<span class="hl">{e}</span>', 1)
    return out

def page(topbar_site, topbar_url, inner):
    return (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='topbar'><div class='site'>{topbar_site}</div>"
            f"<div class='url'>{topbar_url}</div></div>{inner}</body></html>")

def render(html_str, name):
    hp = f"{PR}/{name}.html"; pp = f"{PR}/{name}.pdf"
    open(hp, "w", encoding="utf-8").write(html_str)
    subprocess.run(["/home/hatch/workspace/.venv-xtts/bin/python3", "-m", "weasyprint", hp, pp],
                   check=True, capture_output=True, text=True)
    subprocess.run(["pdftoppm", "-png", "-r", "100", pp, f"{PR}/{name}"], check=True)
    pages = sorted(f for f in os.listdir(PR) if f.startswith(name + "-") and f.endswith(".png"))
    print(name, "pages:", pages)

# ---------------- FBI (pagina real via Wayback) ----------------
s = BeautifulSoup(open(f"{PR}/fbi-wayback.html", encoding="utf-8", errors="ignore"), "html.parser")
cell = None
for div in s.select("div.mosaic-grid-cell"):
    if len(div.get_text()) > 5000:
        cell = div; break
assert cell is not None
blocks = []  # (kind, text)
for el in cell.find_all(["h2", "h3", "p", "li"]):
    t = el.get_text(" ", strip=True)
    if not t:
        continue
    if el.name in ("h2", "h3"):
        blocks.append(("h", t))
    elif el.name == "li":
        blocks.append(("li", t))
    else:
        blocks.append(("p", t))
# dedup consecutivos (mosaic repete tiles)
clean = []
for b in blocks:
    if not clean or clean[-1] != b:
        clean.append(b)
print("FBI blocks:", len(clean))
for i, (k, t) in enumerate(clean):
    print("F", i, k, t[:90])

def fbi_html(blocks_sel, title_first=True):
    inner = ""
    if title_first:
        inner += ("<div class='kicker'>Public Service Announcement</div>"
                  "<h1>Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud</h1>"
                  "<div class='meta'>December 3, 2024 &nbsp;•&nbsp; Alert Number: I-120324-PSA &nbsp;•&nbsp; FBI — Internet Crime Complaint Center (IC3)</div>")
    for k, t in blocks_sel:
        if k == "h":
            inner += f"<h2 class='sec'>{esc(t)}</h2>"
        elif k == "li":
            inner += f"<li>{hi(t, HL_FBI)}</li>"
        else:
            inner += f"<p>{hi(t, HL_FBI)}</p>"
    # agrupa li soltos em ul simples (weasyprint aceita li fora de ul, mas agrupamos visualmente)
    inner = inner.replace("</li><li>", "</li><li>")
    return inner

HL_FBI = ["assist with language translations to limit grammatical or spelling errors",
          "short audio clips containing a loved one's voice to impersonate a close relative in a crisis situation",
          "videos for real time video chats with alleged company executives",
          "Create a secret word or phrase with your family to verify their identity"]

# FBI print 1: intro + AI-Generated Text (blocos 2,3,4-10)
sel1 = [clean[i] for i in [2, 3] + list(range(4, 11))]
render(page("FBI — Federal Bureau of Investigation", "fbi.gov/investigate/cyber/alerts/2024 — Public Service Announcement I-120324-PSA",
            fbi_html(sel1)), "fbi-print1")
# FBI print 2: Audio (20-23) + Videos (24-28) + Tips principais (30,31,34,35,36)
sel2 = [clean[i] for i in list(range(20, 29)) + [29, 30, 31, 34, 35, 36]]
render(page("FBI — Federal Bureau of Investigation", "fbi.gov — Public Service Announcement I-120324-PSA (3 Dec 2024)",
            "<style>body{font-size:15.5px}</style>"
            "<div class='kicker'>Public Service Announcement — I-120324-PSA</div>"
            "<h1>Criminals Use Generative AI to Facilitate Financial Fraud</h1>" + fbi_html(sel2, title_first=False)), "fbi-print2")

# ---------------- Google Project Zero ----------------
g = BeautifulSoup(open(f"{PR}/gpz-post.html", encoding="utf-8", errors="ignore"), "html.parser")
gbody = g.select_one(".post-body")
gels = [e for e in gbody.find_all(["h2", "h3", "h4", "p", "li"]) if e.get_text(strip=True)]
gtexts = [e.get_text(" ", strip=True) for e in gels]
HL_G = ["first real-world vulnerability discovered by the Big Sleep agent",
        "exploitable stack buffer underflow in SQLite",
        "fixed it on the same day"]
inner = ("<div class='kicker'>Google Project Zero — Blog</div>"
         "<h1>From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code</h1>"
         "<div class='meta'>Posted by the Big Sleep team &nbsp;•&nbsp; November 1, 2024 &nbsp;•&nbsp; googleprojectzero.blogspot.com</div>")
for t in gtexts[2:6]:  # Introduction + os 3 paragrafos seguintes (inclui a vulnerabilidade e a correcao no mesmo dia)
    inner += f"<p>{hi(t, HL_G)}</p>"
render(page("Project Zero", "googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html", inner), "gpz-print")

# ---------------- CNN ----------------
c = BeautifulSoup(open(f"{PR}/cnn.html", encoding="utf-8", errors="ignore"), "html.parser")
h1 = c.find("h1").get_text(" ", strip=True)
paras = []
for p in c.find_all("p"):
    t = p.get_text(" ", strip=True)
    if len(t) > 80 and t not in paras:
        paras.append(t)
print("CNN paras:", len(paras))
HL_C = ["fake voices and images were used", "confirmed that it was the target of a deepfake scam"]
inner = ("<div class='kicker'>CNN Business</div>"
         f"<h1>{esc(h1)}</h1>"
         "<div class='meta'>CNN — May 16, 2024 &nbsp;•&nbsp; cnn.com/2024/05/16/tech/arup-deepfake-scam-loss-hong-kong-intl-hnk</div>")
for t in paras[:4]:
    inner += f"<p>{hi(t, HL_C)}</p>"
render(page("CNN Business", "cnn.com — Tech", inner), "cnn-print")
print("PRINTS_DONE")
