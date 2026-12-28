#!/usr/bin/env python3
"""
DEMO 2 — LADO QUE SALVA (ambiente/agro)
NDVI REAL calculado de bandas públicas do Sentinel-2 (ESA/Copernicus, via
Microsoft Planetary Computer): banda vermelha B04 e infravermelho próximo B08.
NDVI = (NIR - Vermelho) / (NIR + Vermelho). Vegetação sadia reflete muito NIR
e absorve vermelho -> NDVI alto. Solo exposto/desmatado -> NDVI baixo.
Classifica cada pixel e mede, em hectares, floresta x vegetação rala x solo exposto.
É a mesma matemática por trás de DETER/PRODES (INPE) e MapBiomas Alerta.
"""
import json, sys
import numpy as np
import requests
import rasterio
from rasterio.windows import Window
from PIL import Image

STAC = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
SIGN = "https://planetarycomputer.microsoft.com/api/sas/v1/sign"

# Recortes candidatos (espinha de peixe do desmatamento): Apuí/AM (BR-230) e Rondônia (BR-364)
CANDIDATOS = [
    ("Apui-AM", [-59.65, -7.55, -58.95, -6.95]),
    ("Rondonia-BR364", [-63.95, -8.95, -63.35, -8.35]),
]
JANELA_PX = 2200  # 2200 px x 10 m = 22 km x 22 km

def assinar(href):
    r = requests.get(SIGN, params={"href": href}, timeout=60)
    r.raise_for_status()
    return r.json()["href"]

def buscar_cenas(bbox, max_nuvem=25):
    body = {"collections": ["sentinel-2-l2a"], "bbox": bbox,
            "datetime": "2025-06-01T00:00:00Z/2025-10-31T23:59:59Z",
            "query": {"eo:cloud_cover": {"lt": max_nuvem}}, "limit": 25,
            "sortby": [{"field": "properties.eo:cloud_cover", "direction": "asc"}]}
    r = requests.post(STAC, json=body, timeout=60)
    r.raise_for_status()
    return r.json()["features"]

def janela_da_bbox(ds, bbox):
    from rasterio.warp import transform_bounds
    from rasterio.windows import Window as Win, transform as win_transform
    b = transform_bounds("EPSG:4326", ds.crs, *bbox)
    win = ds.window(*b)
    # recorta para dentro do tile
    win = win.intersection(Win(0, 0, ds.width, ds.height))
    return win

def stretch(a, lo=2, hi=98):
    a = a.astype(np.float32)
    p1, p2 = np.percentile(a, lo), np.percentile(a, hi)
    return np.clip((a - p1) / max(p2 - p1, 1e-6), 0, 1)

def main():
    env = rasterio.Env(GDAL_HTTP_UNSAFESSL="YES", GDAL_HTTP_MAX_RETRY="3",
                       GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR")
    env.__enter__()
    # Escolhe a cena que REALMENTE cobre o recorte (fração de pixels válidos na bbox)
    cena, nome, bbox, win_global = None, None, None, None
    for n, b in CANDIDATOS:
        for cand in buscar_cenas(b):
            href = assinar(cand["assets"]["B04"]["href"])
            with rasterio.open(href) as ds:
                win = janela_da_bbox(ds, b)
                if win.width < 500 or win.height < 500:
                    continue
                amostra = ds.read(1, window=win, out_shape=(150, 150))
                frac = float((amostra > 0).mean())
            print(f"  candidata {cand['id'][:40]}... cobertura valida no recorte: {frac*100:.0f}%")
            if frac >= 0.85:
                cena, nome, bbox = cand, n, b
                break
        if cena:
            break
    if not cena:
        print("Nenhuma cena cobre bem os recortes."); sys.exit(1)
    props = cena["properties"]
    print("Cena:", cena["id"], "| data:", props["datetime"][:10],
          "| nuvens %:", round(props.get("eo:cloud_cover", -1), 1), "| recorte:", nome)

    # Varredura: dentro do recorte, escolhe a sub-janela de 22x22 km onde a
    # fronteira floresta x área aberta aparece de verdade (padrão espinha de peixe)
    href4 = assinar(cena["assets"]["B04"]["href"])
    href8 = assinar(cena["assets"]["B08"]["href"])
    with rasterio.open(href4) as ds4, rasterio.open(href8) as ds8:
        win = janela_da_bbox(ds4, bbox)
        FATOR = 5
        r_c = ds4.read(1, window=win, out_shape=(int(win.height)//FATOR, int(win.width)//FATOR)).astype(np.float32)
        n_c = ds8.read(1, window=win, out_shape=(int(win.height)//FATOR, int(win.width)//FATOR)).astype(np.float32)
    val_c = (r_c > 0) & (n_c > 0)
    ndvi_c = np.where(val_c, (n_c - r_c) / (n_c + r_c + 1e-9), -999)
    sub = JANELA_PX // FATOR
    melhor, melhor_score = None, -1
    for yy in range(0, ndvi_c.shape[0] - sub + 1, 40):
        for xx in range(0, ndvi_c.shape[1] - sub + 1, 40):
            bloco = ndvi_c[yy:yy+sub, xx:xx+sub]
            v = bloco[bloco > -900]
            if v.size < 0.9 * sub * sub:
                continue
            frac_aberta = float(((v <= 0.45)).mean())
            frac_densa = float((v > 0.45).mean())
            if 0.55 <= frac_densa <= 0.92:  # quer floresta E abertura na mesma tela
                score = frac_aberta
                if score > melhor_score:
                    melhor_score, melhor = score, (xx * FATOR, yy * FATOR)
    if melhor is None:
        melhor = (int((win.width - JANELA_PX) / 2), int((win.height - JANELA_PX) / 2))
    print("Sub-janela escolhida (offset no tile):", melhor,
          "| fracao aberta nela:", round(melhor_score, 3))
    off_x = int(win.col_off) + melhor[0]
    off_y = int(win.row_off) + melhor[1]

    bandas = {}
    for nome_banda in ["B04", "B08", "B03", "B02"]:
        href = assinar(cena["assets"][nome_banda]["href"])
        with rasterio.open(href) as ds:
            bandas[nome_banda] = ds.read(1, window=Window(off_x, off_y, JANELA_PX, JANELA_PX)).astype(np.float32)
    red, nir = bandas["B04"], bandas["B08"]
    valido = (red > 0) & (nir > 0)
    ndvi = np.where(valido, (nir - red) / (nir + red + 1e-9), -999)
    ndvi = np.clip(ndvi, -1, 1)

    total = int(valido.sum())
    px_ha = 0.01  # pixel de 10 m x 10 m = 100 m2 = 0,01 ha
    classes = {
        "vegetacao_densa (NDVI > 0,45)": valido & (ndvi > 0.45),
        "vegetacao_rala/pastagem (0,20-0,45)": valido & (ndvi > 0.20) & (ndvi <= 0.45),
        "solo_exposto/agua (NDVI <= 0,20)": valido & (ndvi <= 0.20),
    }
    resultado = {
        "cena_sentinel2": cena["id"], "data": props["datetime"][:10],
        "nuvens_%": round(props.get("eo:cloud_cover", -1), 1),
        "recorte": nome, "bbox": bbox, "janela_px": [int(ndvi.shape[1]), int(ndvi.shape[0])],
        "lado_km": round(ndvi.shape[1] * 10 / 1000, 1),
        "area_valida_ha": round(total * px_ha),
        "ndvi_medio": round(float(ndvi[valido].mean()), 3),
        "classes": {},
    }
    for k, m in classes.items():
        n = int(m.sum())
        resultado["classes"][k] = {"pixels": n, "%": round(100 * n / total, 1),
                                   "hectares": round(n * px_ha)}
    with open("resultados_ndvi.json", "w") as f:
        json.dump(resultado, f, indent=2, ensure_ascii=False)
    print(json.dumps(resultado, indent=2, ensure_ascii=False))

    # ---- imagens de saída (as "telas" do vídeo) ----
    H, W = ndvi.shape
    # RGB verdadeiro
    rgb = np.dstack([stretch(bandas[b]) for b in ["B04", "B03", "B02"]])
    Image.fromarray((rgb * 255).astype(np.uint8)).save("print_satelite_rgb.png")
    # Falsa-cor (NIR no canal vermelho: floresta = vermelho vivo, desmatado = ciano/verde-água)
    fc = np.dstack([stretch(bandas[b]) for b in ["B08", "B04", "B03"]])
    Image.fromarray((fc * 255).astype(np.uint8)).save("print_satelite_falsacor.png")
    # Mapa NDVI (marrom -> amarelo -> verde)
    t = np.clip((ndvi + 0.1) / 1.0, 0, 1)
    mapa = np.zeros((H, W, 3), np.uint8)
    mapa[..., 0] = np.where(t < 0.5, 200 - 120 * t * 2, 60 + 40 * (1 - t))
    mapa[..., 1] = np.where(t < 0.5, 120 * t * 2 + 60, 160)
    mapa[..., 2] = np.where(t < 0.5, 40, 60 * (1 - t))
    Image.fromarray(mapa).save("print_ndvi_mapa.png")
    # Mapa de classes (verde escuro / verde-amarelado / marrom-avermelhado)
    cm = np.zeros((H, W, 3), np.uint8)
    cm[classes["solo_exposto/agua (NDVI <= 0,20)"]] = (178, 84, 52)
    cm[classes["vegetacao_rala/pastagem (0,20-0,45)"]] = (196, 190, 90)
    cm[classes["vegetacao_densa (NDVI > 0,45)"]] = (34, 120, 50)
    Image.fromarray(cm).save("print_ndvi_classes.png")
    print("Imagens salvas: print_satelite_rgb.png, print_satelite_falsacor.png,",
          "print_ndvi_mapa.png, print_ndvi_classes.png")

if __name__ == "__main__":
    main()
