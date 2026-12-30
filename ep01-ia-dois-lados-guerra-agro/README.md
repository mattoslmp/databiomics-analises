# IA: Os Dois Lados — Ep. 1: a mesma IA, na guerra e no agro

Pacote completo do Ep. 1 da série **IA: Os Dois Lados** da Databiomics: duas
análises reais rodadas na produção do episódio — um **detector de veículos**
em foto aérea (YOLO11n) e um **mapa de vegetação por satélite** (NDVI,
Sentinel-2) — mais o dossiê com todas as fontes.

## O que tem nesta pasta

| Arquivo | O que é |
|---|---|
| `detector_yolo.py` | O detector de veículos (YOLO11n em ONNX): modo quadro inteiro e modo varredura em blocos (`--tiles`) |
| `ndvi_sentinel2.py` | O cálculo do NDVI sobre Apuí/AM (Sentinel-2 via Microsoft Planetary Computer) e os mapas |
| `resultados_detector_intercambio.json` | A saída da execução de produção do detector (modo varredura) |
| `resultados_detector.json` / `resultados_ndvi.json` / `execucao.log` | Saídas e log das execuções |
| `fontes-ia-guerra-agro.md` | O dossiê/fontes completo do episódio |
| `requirements.txt` | Versões do ambiente |

## Resultados esperados

### Detector de veículos (foto aérea de estacionamento, 1920×1203)

- Modo **varredura em blocos de 900 px** (`--tiles`): **111 veículos** —
  **107 carros, 3 caminhões e 1 ônibus** (confiança média 0,354).
- Modo quadro inteiro, sem varredura: só 9 detecções — é por isso que a
  varredura em blocos é a técnica padrão pra foto aérea: objeto pequeno
  some quando a foto inteira é reduzida.

> **Verificação de reprodução (2026-12-29):** o detector foi executado de
> novo sobre a foto de produção e reproduziu **exatamente** os 111
> veículos (107/3/1). Os pesos `yolo11n.onnx` são binários e **não estão
> nesta pasta** (limitação do canal de publicação): use o modelo oficial
> YOLO11n da Ultralytics exportado pra ONNX.

### NDVI — Apuí/AM (Sentinel-2; janela total de 15.902,6 ha)

- **Vegetação densa (NDVI > 0,6): 75,3%** da janela — **11.977,4 ha**.
- Vegetação esparsa: 13,3% (2.116,9 ha) · solo/água/nuvem: 11,4%
  (1.808,3 ha).
- **Índice médio: 0,653**; máscara de nuvem: 2,6%.

> ⚠️ **Nota de método (honestidade do episódio):** esses números foram
> calculados sobre os valores digitais brutos (DN) das bandas, **sem
> correção radiométrica** pra reflectância — o que enviesa os valores um
> pouco pra baixo. Os números acima são os da execução de produção (e os
> do vídeo); quem quiser a versão corrigida deve aplicar a conversão pra
> reflectância antes do cálculo. A reexecução do NDVI não foi refeita
> nesta conferência porque o ambiente com `rasterio` da produção não
> existe mais nesta máquina; o script e o JSON de saída são os arquivos
> originais da produção.

## Como rodar

```bash
pip install -r requirements.txt

# detector (precisa do yolo11n.onnx na pasta)
python detector_yolo.py foto_aerea.jpg saida.jpg resultados.json --tiles

# NDVI (precisa de internet — baixa a cena do Planetary Computer)
python ndvi_sentinel2.py
```

© Databiomics — Leandro de Mattos Pereira, PhD em Biologia Computacional e
Sistemas. Reuso com autorização e citação do vídeo e do canal de origem:
@databiomicsai.
