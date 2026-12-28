# IA: Os Dois Lados — Ep. 1: A mesma IA que mira é a que planta

Códigos das **duas demonstrações reais** executadas na tela do episódio 1 da série **IA: Os Dois Lados** (Databiomics, 28/12/2026): a mesma ideia — olhar pixels e classificar o que vê — apontada para dois lados opostos.

## 1) `detector_yolo.py` — o lado da vigilância

Detector de objetos **YOLO11n** (COCO, ONNX) rodando sobre uma foto aérea real de estacionamento (Wikimedia Commons, CC BY-SA 4.0). Como os veículos são pequenos no quadro inteiro, o script faz uma **varredura em blocos** da imagem.

**Resultado da execução (28/12/2026):** 111 detecções — 107 carros, 3 caminhões e 1 ônibus — confiança média 0,35, em 5,91 s. No quadro inteiro, sem a varredura, só 9 carros. Saída completa em `resultados_detector_estacionamento.json`.

## 2) `ndvi_sentinel2.py` — o lado que salva

Cálculo do **NDVI** (índice de vegetação por diferença normalizada) a partir de uma cena real **Sentinel-2 L2A** (ESA/Copernicus, via Microsoft Planetary Computer) de 20/07/2025 sobre **Apuí, Amazonas** — bandas B08 (infravermelho próximo) e B04 (vermelho), com classificação pixel a pixel em floresta densa, vegetação rala/pastagem e solo exposto/água.

**Resultado da execução (28/12/2026):** janela de 22 × 22 km = 48.400 ha — floresta densa 75,3% (36.423 ha) · vegetação rala/pastagem 23,9% (11.552 ha) · solo exposto/água 0,9% (425 ha) → **11.977 ha já abertos (24,8%)**; NDVI médio 0,476. Saída completa em `resultados_ndvi.json`.

## Como rodar

Cada script traz as instruções e dependências no topo do próprio arquivo. Os dados são públicos e baixados pelo código (a cena do Sentinel-2 exige acesso ao Planetary Computer; a foto aérea está referenciada no script).

---
© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e Sistemas. Reuso com autorização e citação do vídeo e do canal de origem: @databiomicsai.
