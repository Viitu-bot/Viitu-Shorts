"""ENQUADRAMENTO (dono 02/01/2027, #58): "mais atenção para o enquadramento de algumas cenas na tomada de decisão do que vai
estar enquadrado, porque muitas vezes eu notei alguns erros".
Até aqui o plano dizia ONDE mirar (R16) e O QUE fica no centro (R21), mas ninguém olhava o resultado cena por cena.
Esta conferência olha o VÍDEO (prévia ou pronto), com a tela do YouTube por cima, no começo, no meio e no fim de cada cena.

python3 -m viitu.enquadramento <projeto>             → folha saida/enquadramento_*.jpg + o que a máquina achou suspeito
python3 -m viitu.enquadramento <projeto> --gravar v.json  → grava o veredito de quem OLHOU (um por cena); é o que a R27 cobra

Veredito por cena: {"1": {"ve": "o que aparece", "ok": true}, ...}. As 5 perguntas, na ordem:
  1. O que a voz fala nesta hora está INTEIRO no quadro? (a ferramenta, a mão e o rosto, não o pedaço)
  2. É a primeira coisa que o olho pega? (grande, no terço do meio, sem fundo maior que ela)
  3. Ninguém cortado: cabeça, mão que age, ponta do objeto. Corte só no meio da perna ou do peito, de propósito.
  4. Nada importante embaixo do nome do canal, dos botões ou da legenda?
  5. Continua valendo no FIM da cena? (o zoom e o movimento não podem jogar o assunto para fora)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
LARG, ALT = 270, 480


def video(p: str) -> Path:
    for a in (RAIZ / "projetos" / p / f"{p}.mp4", RAIZ / "projetos" / p / "saida" / "previa.mp4"):
        if a.exists():
            return a
    raise SystemExit(f"❌ {p}: sem vídeo nem prévia para olhar.")


def _tela(im: np.ndarray) -> np.ndarray:
    """Sombreia o que o YouTube cobre: nome/título embaixo e botões à direita."""
    im = cv2.resize(im, (LARG, ALT), interpolation=cv2.INTER_AREA)
    k = ALT / 1920
    for x0, y0, x1, y1 in ((0, int(1420 * k), LARG, ALT), (int(930 * k), int(960 * k), LARG, int(1420 * k))):
        im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * .55 + np.array((90, 20, 20)) * .45).astype(np.uint8)
    cv2.line(im, (LARG // 3, 0), (LARG // 3, ALT), (200, 200, 200), 1); cv2.line(im, (2 * LARG // 3, 0), (2 * LARG // 3, ALT), (200, 200, 200), 1)
    return im


def folhas(p: str, por_folha: int = 6) -> list[Path]:
    from PIL import Image, ImageDraw, ImageFont
    from viitu.montagem import _tempos
    pasta = RAIZ / "projetos" / p
    cenas = json.loads((pasta / "cenas.json").read_text())["cenas"]
    tempos = _tempos(pasta, cenas)
    palavras = json.loads((pasta / "palavras.json").read_text())
    cap = cv2.VideoCapture(str(video(p)))
    fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
    saidas, blocos = [], []
    for k, (c, (a, b)) in enumerate(zip(cenas, tempos)):
        linha = []
        for t in (a + .12, (a + b) / 2, max(a + .12, b - .12)):
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
            ok, im = cap.read()
            linha.append(_tela(im) if ok else np.zeros((ALT, LARG, 3), np.uint8))
        fala = " ".join(x["palavra"] for x in palavras if a - .05 <= x["inicio"] < b - .05)
        faixa = Image.new("RGB", (LARG * 3, 62), (20, 20, 20))
        d = ImageDraw.Draw(faixa)
        d.text((6, 3), f"{k + 1} · {a:.1f}–{b:.1f}s · VOZ: {fala}"[:96], font=fonte, fill=(255, 230, 90))
        alvo = str(c.get("_enquadramento", ""))
        d.text((6, 22), alvo[:98], font=fonte, fill=(235, 235, 235)); d.text((6, 41), alvo[98:196], font=fonte, fill=(235, 235, 235))
        blocos.append(np.vstack([cv2.cvtColor(np.array(faixa), cv2.COLOR_RGB2BGR), np.hstack(linha)]))
    while len(blocos) % por_folha:
        blocos.append(np.zeros_like(blocos[0]))
    (pasta / "saida").mkdir(exist_ok=True)
    for n in range(0, len(blocos), por_folha):
        g = blocos[n:n + por_folha]
        img = np.vstack([np.hstack(g[:por_folha // 2]), np.hstack(g[por_folha // 2:])])
        arq = pasta / "saida" / f"enquadramento_{n // por_folha + 1}.jpg"
        cv2.imwrite(str(arq), img, [cv2.IMWRITE_JPEG_QUALITY, 82]); saidas.append(arq)
    return saidas


def _pessoas(quadros: list[np.ndarray]) -> list[list[tuple[float, ...]]]:
    """Caixas de gente (x0, y0, x1, y1 de 0 a 1) em cada quadro. Detector leve: ~0,3 s por quadro, sem placa de vídeo."""
    import torch
    from transformers import AutoImageProcessor, AutoModelForObjectDetection
    nome = "PekingU/rtdetr_r18vd_coco_o365"
    try:
        proc, mod = (c.from_pretrained(nome, local_files_only=True) for c in (AutoImageProcessor, AutoModelForObjectDetection))
    except OSError:
        proc, mod = (c.from_pretrained(nome) for c in (AutoImageProcessor, AutoModelForObjectDetection))
    mod.eval(); saida = []
    for im in quadros:
        h, w = im.shape[:2]
        with torch.no_grad():
            o = mod(**proc(images=cv2.cvtColor(im, cv2.COLOR_BGR2RGB), return_tensors="pt"))
        r = proc.post_process_object_detection(o, target_sizes=[(h, w)], threshold=.55)[0]
        saida.append([tuple(float(v) / (w if i % 2 == 0 else h) for i, v in enumerate(b))
                      for l, b in zip(r["labels"], r["boxes"]) if mod.config.id2label[int(l)] == "person"])
    return saida


def _olhar(caixas: list[list[tuple[float, ...]]]) -> list[str]:
    """O que dá para medir: gente cortada na beirada, que sai do quadro, sem cabeça ou atrás da tela do YouTube."""
    def area(b): return (b[2] - b[0]) * (b[3] - b[1])
    maior = [max(c, key=area) if c else None for c in caixas]
    grandes = [b for b in maior if b and area(b) > .03]
    if not grandes:
        return []
    r, onde = [], ("começo", "meio", "fim")
    for q, b in zip(onde, maior):
        if not b or area(b) <= .03:
            continue
        cx = (b[0] + b[2]) / 2
        if (b[0] < .015 or b[2] > .985) and not .22 <= cx <= .78 and b[2] - b[0] < .6:
            r.append(f"{q}: gente cortada na beirada {'esquerda' if cx < .5 else 'direita'}")
        elif b[1] < .008 and b[3] - b[1] > .35 and b[3] < .97:
            r.append(f"{q}: cabeça cortada em cima")
        elif b[1] > .6 and b[3] > .74:
            r.append(f"{q}: gente embaixo do nome do canal")
    if maior[0] and area(maior[0]) > .05 and (not maior[2] or area(maior[2]) < .3 * area(maior[0])):
        r.append("a pessoa sai do quadro antes do fim da cena")
    return r


def suspeitas(p: str) -> dict[str, list[str]]:
    from viitu.montagem import _tempos
    pasta = RAIZ / "projetos" / p
    cenas = json.loads((pasta / "cenas.json").read_text())["cenas"]
    cap, qs = cv2.VideoCapture(str(video(p))), []
    for a, b in _tempos(pasta, cenas):
        for t in (a + .12, (a + b) / 2, max(a + .12, b - .12)):
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
            ok, im = cap.read(); qs.append(im if ok else np.zeros((1920, 1080, 3), np.uint8))
    cx = _pessoas(qs)
    return {str(k + 1): s for k in range(len(cenas)) if (s := _olhar(cx[3 * k:3 * k + 3]))}


def gravar(p: str, arq: Path) -> None:
    from viitu.montagem import hash_cenas
    pasta = RAIZ / "projetos" / p
    cfg = json.loads((pasta / "cenas.json").read_text())
    json.dump({"hash": hash_cenas(cfg), "maquina": suspeitas(p), "cenas": json.loads(arq.read_text())},
              open(pasta / "enquadramento.json", "w"), ensure_ascii=False, indent=1)


def pendencias(p: str) -> list[str]:
    """Trava R27: todo vídeo do vd091 em diante só renderiza com TODAS as cenas olhadas nesta versão do plano."""
    import re
    from viitu.montagem import hash_cenas
    n = re.match(r"vd(\d+)", p)
    if not n or int(n[1]) < 91:
        return []
    pasta = RAIZ / "projetos" / p
    cfg = json.loads((pasta / "cenas.json").read_text())
    arq = pasta / "enquadramento.json"
    if not arq.exists():
        return ["R27 ENQUADRAMENTO: ninguém olhou as cenas. Rodar viitu.enquadramento, olhar as folhas e gravar o veredito."]
    v = json.loads(arq.read_text())
    if v.get("hash") != hash_cenas(cfg):
        return ["R27 ENQUADRAMENTO: as cenas mudaram depois da conferência; olhar de novo."]
    r = []
    for k in range(1, len(cfg["cenas"]) + 1):
        c = v["cenas"].get(str(k)) or {}
        if len(str(c.get("ve", ""))) < 12:
            r.append(f"R27 ENQUADRAMENTO: cena {k} sem \"ve\" (escrever o que aparece, não copiar o plano).")
        elif not c.get("ok"):
            r.append(f"R27 ENQUADRAMENTO: cena {k} reprovada: {c.get('motivo', '?')}")
        elif str(k) in v.get("maquina", {}) and not c.get("motivo"):
            r.append(f"R27 ENQUADRAMENTO: cena {k}, a máquina viu \"{'; '.join(v['maquina'][str(k)])}\"; arrumar ou escrever em \"motivo\" por que está certo.")
    return r


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__); return
    p = sys.argv[1]
    if "--gravar" in sys.argv:
        gravar(p, Path(sys.argv[sys.argv.index("--gravar") + 1]))
    elif "--cobrar" not in sys.argv:
        for a in folhas(p):
            print(a)
        for k, s in suspeitas(p).items():
            print(f"⚠️ cena {k}: {'; '.join(s)}")
        return
    r = pendencias(p)
    print("\n".join("❌ " + x for x in r) or "✅ enquadramento conferido cena por cena"); sys.exit(bool(r))


if __name__ == "__main__":
    main()
