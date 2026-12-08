"""DIRETOR DE RETENÇÃO (dono 06/12, vd034): confere SOZINHO, depois do editor e antes de renderizar as partes,
os erros que o dono pegou na prévia do vd034 e que nenhuma trava via:

  L1 LOOP DE VERDADE   o último quadro emenda no primeiro: a última cena é o mesmo clipe e TERMINA no segundo em que
                       a 1ª cena começa (±0,15 s), no mesmo zoom/alvo — assim o vídeo gira sem pulo.
  M1 MARCA NO LUGAR    círculo/seta com o centro dentro da área útil (x 10–90%, y 6–74%: embaixo o YouTube põe nome e
                       descrição) e o círculo inteiro na tela (o do vd034 caiu no braço, cortado na borda).
  V1 CLIPE QUE SE MEXE movimento medido no trecho usado do arquivo original (diferença média entre quadros a cada
                       0,2 s, imagem 72×128). Calibrado no vd034: os 2 clipes reprovados pelo dono mediram 6,5 e 8,1;
                       os aprovados/novos, 15–30. CTA (últimos segundos) < 12 = ❌ (dono: "clipe forte pra prender a
                       atenção nos últimos segundos"); outras cenas reais < 10 = ⚠️. Gancho e loop ficam de fora (o
                       gancho é escolhido pela anomalia, não pelo movimento — o do vd034 mede 5,1 e segurou).

Uso: python3 -m viitu.retencao <projeto>   (roda dentro do `viitu.pipeline previa`, depois do editor)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
MOV_CTA, MOV_CENA = 12.0, 10.0


def movimento(arq: Path, t0: float, t1: float) -> float:
    cap = cv2.VideoCapture(str(arq))
    ant, ds, t = None, [], t0
    while t < max(t1, t0 + 0.6):
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, fr = cap.read()
        if not ok:
            break
        g = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(fr, (72, 128)), cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(float)
        if ant is not None:
            ds.append(np.abs(g - ant).mean())
        ant, t = g, t + 0.2
    cap.release()
    return float(np.median(ds)) if ds else 0.0


def conferir(p: str) -> tuple[list[str], list[str]]:
    pasta = RAIZ / "projetos" / p
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    plano = json.loads((RAIZ / "remotion" / "public" / "plano.json").read_text(encoding="utf-8"))
    cenas, fps = cfg["cenas"], plano.get("fps", 30)
    cortes = [0] + list(plano["cortes"]) + [plano["duracao_frames"]]
    erros, avisos = [], []
    if len(cortes) - 1 != len(cenas):
        avisos.append(f"cortes do plano ({len(cortes) - 1}) ≠ cenas ({len(cenas)}): durações aproximadas")
    dur = lambda k: (cortes[k + 1] - cortes[k]) / fps if k + 1 < len(cortes) else 2.0

    # L1 loop
    a, z = cenas[0], cenas[-1]
    if cfg.get("loop", True) and len(cenas) > 1:
        if z.get("clipe") != a.get("clipe"):
            erros.append("L1 LOOP: a última cena não é o mesmo clipe da primeira.")
        else:
            fim = z.get("inicio", 0) + dur(len(cenas) - 1) * float(z.get("velocidade", 1.0))
            ini = a.get("inicio", 0)
            if abs(fim - ini) > 0.15:
                certo = round(ini - dur(len(cenas) - 1) * float(z.get("velocidade", 1.0)), 2)
                erros.append(f"L1 LOOP: a última cena termina em {fim:.2f} s do clipe e a 1ª começa em {ini:.2f} s — o último "
                             f"quadro não emenda no primeiro. Use \"inicio\": {certo} na última cena.")
            za, zz = a.get("zoom", [1.0, 1.0]), z.get("zoom", [1.0, 1.0])
            if abs(zz[-1] - za[0]) > 0.02 or z.get("alvo") != a.get("alvo") or z.get("foco") != a.get("foco"):
                erros.append(f"L1 LOOP: o zoom/alvo do fim (zoom {zz[-1]}, alvo {z.get('alvo')}) não é o do começo "
                             f"(zoom {za[0]}, alvo {a.get('alvo')}).")

    # M1 marcas
    for m in plano.get("marcas", []):
        k = max(i for i, c in enumerate(cortes[:-1]) if c <= m.get("cena_f0", m["f0"]))
        nome = f"cena {k + 1} «{cenas[k]['em'] if k < len(cenas) else '?'}» ({m['tipo']})"
        ruins = 0
        for x, y, r in m["pos"]:
            fora = not (0.10 * W <= x <= 0.90 * W and 0.06 * H <= y <= 0.74 * H)
            if m["tipo"] == "circulo":
                fora = fora or x - r < -0.04 * W or x + r > 1.04 * W
            ruins += fora
        if ruins > 0.25 * len(m["pos"]):
            erros.append(f"M1 MARCA: {nome} fora da área útil ou cortada na borda em {ruins}/{len(m['pos'])} quadros "
                         f"(início em x {m['pos'][0][0]:.0f}, y {m['pos'][0][1]:.0f}). O detector não achou o objeto: "
                         f"troque o texto do marca_auto, use posição fixa ou tire a marca.")

    # V1 movimento
    ult = len(cenas) - 1
    for k, c in enumerate(cenas):
        if c.get("animacao") or k == 0 or (k == ult and c.get("clipe") == a.get("clipe")):
            continue
        arq = pasta / "clipes" / c["clipe"]
        if not arq.exists() or arq.suffix.lower() not in (".mp4", ".mov", ".webm", ".mkv"):
            continue
        t0 = c.get("inicio", 0)
        v = movimento(arq, t0, t0 + dur(k) * float(c.get("velocidade", 1.0)))
        cta = c.get("_parte") == "CTA"
        lim = MOV_CTA if cta else MOV_CENA
        if v < lim:
            msg = f"V1 CLIPE PARADO: cena {k + 1} «{c['em']}» ({c['clipe']} @{t0}) mexe {v:.1f} (mínimo {lim:.0f})"
            if cta and c.get("movimento_conferido"):   # olhado e aceito de propósito (motivo no cenas.json), como trecho_conferido
                avisos.append(msg + f" — aceito: {c['movimento_conferido']}")
            else:
                (erros if cta else avisos).append(msg + (" — o CTA precisa do clipe mais forte do fim." if cta else "."))
    return erros, avisos


def main() -> None:
    p = sys.argv[1]
    erros, avisos = conferir(p)
    print(f"   🎯 DIRETOR DE RETENÇÃO — {p}")
    for a in avisos:
        print(f"     ⚠️  {a}")
    for e in erros:
        print(f"     ❌ {e}")
    if erros:
        print("     ⛔ retenção reprovada")
        sys.exit(1)
    print("     ✅ retenção aprovada (loop, marcas, movimento)")


if __name__ == "__main__":
    main()
