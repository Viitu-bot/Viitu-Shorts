"""Caça de imagens (dono 23/12, reclamação #50): muitos candidatos por frase, escolhidos OLHANDO.

Uso:
  python3 -m viitu.cacar <caca.json> <pasta_saida>

caca.json = {"nome_da_cena": {"frase": "...", "buscas": ["pile of old cell phones", "..."]}, ...}

Busca cada frase de busca no Pexels e no Pixabay, baixa só as miniaturas (no corte 9:16) e monta uma prancha por cena,
com o rótulo para baixar depois: `python3 -m viitu.clipes baixar <projeto> pexels <id>`.
"""

from __future__ import annotations

import io
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageOps

from viitu.clipes import _env

LARG, ALT, COLS = 200, 356, 8


def _pexels(termo: str, n: int) -> list[dict]:
    r = requests.get("https://api.pexels.com/videos/search", timeout=30,
                     headers={"Authorization": _env("PEXELS_API_KEY") or ""},
                     params={"query": termo, "per_page": n}).json()
    return [{"rotulo": f"pexels {v['id']} {v.get('duration')}s", "mini": v.get("image", ""),
             "alt": v.get("height", 0)} for v in r.get("videos", [])]


def _pixabay(termo: str, n: int) -> list[dict]:
    r = requests.get("https://pixabay.com/api/videos/", timeout=30,
                     params={"key": _env("PIXABAY_API_KEY"), "q": termo[:100], "per_page": max(n, 3),
                             "safesearch": "true"}).json()
    return [{"rotulo": f"pixabay {h['id']} {h['duration']}s", "mini": h["videos"]["medium"].get("thumbnail", ""),
             "alt": h["videos"]["medium"].get("height", 0)} for h in r.get("hits", [])[:n]]


def _miniatura(c: dict):
    try:
        img = Image.open(io.BytesIO(requests.get(c["mini"], timeout=30).content)).convert("RGB")
        return ImageOps.fit(img, (LARG, ALT))
    except Exception:  # noqa: BLE001 — miniatura ruim só sai da prancha
        return None


def cacar(cena: str, dados: dict, pasta: Path, por_busca: int = 8) -> int:
    vistos, cands = set(), []
    for termo in dados["buscas"]:
        for fonte in (_pexels, _pixabay):
            try:
                achados = fonte(termo, por_busca)
            except Exception as e:  # noqa: BLE001
                print(f"  ⚠️ {fonte.__name__[1:]} '{termo}': {type(e).__name__}")
                continue
            for c in achados:
                chave = c["rotulo"].rsplit(" ", 1)[0]
                if c["mini"] and chave not in vistos:
                    vistos.add(chave)
                    cands.append(c)
    with ThreadPoolExecutor(8) as ex:
        imgs = list(ex.map(_miniatura, cands))
    pares = [(c, i) for c, i in zip(cands, imgs) if i is not None]
    if not pares:
        print(f"{cena}: nada encontrado")
        return 0
    linhas = (len(pares) + COLS - 1) // COLS
    folha = Image.new("RGB", (LARG * COLS, (ALT + 18) * linhas), "white")
    d = ImageDraw.Draw(folha)
    for k, (c, img) in enumerate(pares):
        x, y = (k % COLS) * LARG, (k // COLS) * (ALT + 18)
        folha.paste(img, (x, y + 18))
        d.text((x + 3, y + 3), c["rotulo"], fill="black")
    pasta.mkdir(parents=True, exist_ok=True)
    folha.save(pasta / f"{cena}.jpg", quality=80)
    print(f"{cena}: {len(pares)} candidatos → {pasta / (cena + '.jpg')}")
    return len(pares)


if __name__ == "__main__":
    mapa = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for nome, dados in mapa.items():
        cacar(nome, dados, Path(sys.argv[2]))
