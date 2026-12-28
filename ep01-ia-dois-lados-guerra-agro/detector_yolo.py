#!/usr/bin/env python3
"""
DEMO 1 — LADO GUERRA/VIGILÂNCIA
Detector de objetos REAL (YOLO11n, pesos COCO, exportado em ONNX pela Ultralytics)
rodando sobre fotografia aérea licenciada (Wikimedia Commons).
É o mesmo tipo de pipeline de visão computacional usado para varrer imagens
de drone/satélite: a rede olha a imagem inteira e devolve caixas + classe + confiança.

Uso: python detector_yolo.py <imagem> <saida_anotada.jpg> <resultados.json>
"""
import sys, json, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import onnxruntime as ort

COCO = ["person","bicycle","car","motorcycle","airplane","bus","train","truck","boat",
"traffic light","fire hydrant","stop sign","parking meter","bench","bird","cat","dog",
"horse","sheep","cow","elephant","bear","zebra","giraffe","backpack","umbrella","handbag",
"tie","suitcase","frisbee","skis","snowboard","sports ball","kite","baseball bat",
"baseball glove","skateboard","surfboard","tennis racket","bottle","wine glass","cup",
"fork","knife","spoon","bowl","banana","apple","sandwich","orange","broccoli","carrot",
"hot dog","pizza","donut","cake","chair","couch","potted plant","bed","dining table",
"toilet","tv","laptop","mouse","remote","keyboard","cell phone","microwave","oven",
"toaster","sink","refrigerator","book","clock","vase","scissors","teddy bear","hair drier",
"toothbrush"]

MODEL = "yolo11n.onnx"
IMG_SIZE = 1280
CONF_TH = 0.25
IOU_TH = 0.45

def letterbox(img, size):
    w, h = img.size
    scale = min(size / w, size / h)
    nw, nh = int(w * scale), int(h * scale)
    resized = img.resize((nw, nh), Image.BILINEAR)
    canvas = Image.new("RGB", (size, size), (114, 114, 114))
    canvas.paste(resized, ((size - nw) // 2, (size - nh) // 2))
    return canvas, scale, (size - nw) // 2, (size - nh) // 2

def nms(boxes, scores, iou_th):
    x1, y1, x2, y2 = boxes[:, 0], boxes[:, 1], boxes[:, 2], boxes[:, 3]
    areas = (x2 - x1) * (y2 - y1)
    order = scores.argsort()[::-1]
    keep = []
    while order.size > 0:
        i = order[0]
        keep.append(i)
        xx1 = np.maximum(x1[i], x1[order[1:]])
        yy1 = np.maximum(y1[i], y1[order[1:]])
        xx2 = np.minimum(x2[i], x2[order[1:]])
        yy2 = np.minimum(y2[i], y2[order[1:]])
        inter = np.maximum(0, xx2 - xx1) * np.maximum(0, yy2 - yy1)
        iou = inter / (areas[i] + areas[order[1:]] - inter + 1e-9)
        order = order[1:][iou <= iou_th]
    return keep

def infer(sess, img):
    """Roda o YOLO num recorte e devolve caixas xyxy nas coordenadas do recorte."""
    boxed, scale, padx, pady = letterbox(img, IMG_SIZE)
    arr = np.asarray(boxed).astype(np.float32) / 255.0
    arr = arr.transpose(2, 0, 1)[None, :, :, :]
    out = sess.run(None, {"images": arr})[0][0]  # (84, N)
    boxes_cxcywh = out[:4, :].T
    scores_all = out[4:, :].T
    cls = scores_all.argmax(axis=1)
    conf = scores_all.max(axis=1)
    mask = conf >= CONF_TH
    boxes_cxcywh, cls, conf = boxes_cxcywh[mask], cls[mask], conf[mask]
    if len(conf) == 0:
        return np.zeros((0, 4)), np.array([]), np.array([])
    xyxy = np.zeros_like(boxes_cxcywh)
    xyxy[:, 0] = boxes_cxcywh[:, 0] - boxes_cxcywh[:, 2] / 2
    xyxy[:, 1] = boxes_cxcywh[:, 1] - boxes_cxcywh[:, 3] / 2
    xyxy[:, 2] = boxes_cxcywh[:, 0] + boxes_cxcywh[:, 2] / 2
    xyxy[:, 3] = boxes_cxcywh[:, 1] + boxes_cxcywh[:, 3] / 2
    xyxy[:, [0, 2]] = (xyxy[:, [0, 2]] - padx) / scale
    xyxy[:, [1, 3]] = (xyxy[:, [1, 3]] - pady) / scale
    return xyxy, cls, conf

def main():
    src, out_img, out_json = sys.argv[1], sys.argv[2], sys.argv[3]
    use_tiles = len(sys.argv) > 4 and sys.argv[4] == "--tiles"
    img = Image.open(src).convert("RGB")
    W, H = img.size
    sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])
    t0 = time.time()
    if use_tiles:
        # Varredura em blocos (técnica padrão p/ imagem aérea: objetos pequenos
        # somem quando a foto inteira é reduzida; em blocos eles ficam grandes)
        TILE, OVERLAP = 900, 150
        xs = list(range(0, max(1, W - TILE + 1), TILE - OVERLAP)) or [0]
        ys = list(range(0, max(1, H - TILE + 1), TILE - OVERLAP)) or [0]
        if xs[-1] + TILE < W: xs.append(W - TILE)
        if ys[-1] + TILE < H: ys.append(H - TILE)
        all_b, all_c, all_f = [], [], []
        for y in ys:
            for x in xs:
                tile = img.crop((x, y, min(x + TILE, W), min(y + TILE, H)))
                b, c, f = infer(sess, tile)
                if len(f):
                    b = b.copy(); b[:, [0, 2]] += x; b[:, [1, 3]] += y
                    all_b.append(b); all_c.append(c); all_f.append(f)
        xyxy = np.concatenate(all_b) if all_b else np.zeros((0, 4))
        cls = np.concatenate(all_c) if all_c else np.array([])
        conf = np.concatenate(all_f) if all_f else np.array([])
        modo = f"blocos {TILE}px (varredura)"
    else:
        xyxy, cls, conf = infer(sess, img)
        modo = "quadro inteiro"
    dt = time.time() - t0
    if len(conf):
        keep = nms(xyxy, conf, IOU_TH)
        xyxy, cls, conf = xyxy[keep], cls[keep], conf[keep]

    dets = []
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(18, W // 90))
    except Exception:
        font = ImageFont.load_default()
    lw = max(3, W // 500)
    for (x1, y1, x2, y2), c, cf in zip(xyxy, cls, conf):
        label = COCO[int(c)]
        dets.append({"classe": label, "confianca": round(float(cf), 3),
                     "caixa": [round(float(v), 1) for v in (x1, y1, x2, y2)]})
        draw.rectangle([x1, y1, x2, y2], outline=(255, 60, 60), width=lw)
        txt = f"{label} {cf:.2f}"
        tw = draw.textlength(txt, font=font)
        draw.rectangle([x1, max(0, y1 - (font.size + 8)), x1 + tw + 10, y1], fill=(255, 60, 60))
        draw.text((x1 + 5, max(0, y1 - (font.size + 6))), txt, fill=(255, 255, 255), font=font)
    img.save(out_img, quality=90)

    from collections import Counter
    contagem = Counter(d["classe"] for d in dets)
    resumo = {
        "imagem": src, "tamanho_px": [W, H], "modelo": "YOLO11n (COCO, ONNX, Ultralytics)",
        "modo": modo,
        "tempo_inferencia_s": round(dt, 2), "limiar_confianca": CONF_TH,
        "total_deteccoes": len(dets), "por_classe": dict(contagem),
        "confianca_media": round(float(np.mean([d["confianca"] for d in dets])), 3) if dets else 0,
        "deteccoes": dets,
    }
    with open(out_json, "w") as f:
        json.dump(resumo, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: resumo[k] for k in
          ["imagem", "total_deteccoes", "por_classe", "confianca_media", "tempo_inferencia_s"]},
          indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
