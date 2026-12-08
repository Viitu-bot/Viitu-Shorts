"""ESPELHO DO CANAL + IMAGEM LIVRE para o /tema (dono 06/12: "a qualidade tava só descendo, vamos refazer do /tema").

1) `python3 -m viitu.espelho canal` → views REAIS (YouTube Data API) dos últimos vídeos do @viitushorts: os que bombaram,
   os que travaram, mediana. Grava dados/espelho_canal.json. O /tema compara cada candidato com isso.
2) `python3 -m viitu.espelho tema "<tema em PT>" --en "<busca em inglês>" [--en ...] [--titulo "..."] [--gancho "..."]`
   → confere o candidato: parecido com vídeo que travou? · normas do YouTube no título/gancho · imagem livre
   (Pexels + Pixabay + domínio público/Commons) · modelo 3D no Sketchfab (baixável). Sai com ❌ se não passar.
Base: dados/desempenho.md (API 06/12) · dados/studio_diagnostico_2026-12-03.md (gancho com pessoa em risco 77–81% ×
estrutura parada 43–59%; carro/caminhão o pior assunto, mediana 1,3 mil) · CLAUDE.md "Sem pedir permissão" (05/12).
"""
from __future__ import annotations

import argparse
import json
import re
import statistics as st
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
ARQ = RAIZ / "dados" / "espelho_canal.json"
# assuntos que o Studio/API mostraram fracos no canal (renovar com o espelho)
FRACOS = {"carro/caminhão/marcha": r"\b(carro|caminh[aã]o|marcha|c[aâ]mbio|motor do carro|pneu|embreagem)\b",
          "objeto parado explicado": r"\b(fita m[eé]trica|trena|porca|parafuso|bola de|estrada|barragem|navio parado)\b"}


def canal(n: int = 30) -> dict:
    from viitu import canal as c
    info, vids = c.coletar("@viitushorts", n)
    vids = [v for v in vids if v.get("views") is not None]
    madur = [v for v in vids[2:]]                       # os 2 mais novos ainda estão subindo
    med = st.median([v["views"] for v in madur]) if madur else 0
    top = sorted(madur, key=lambda v: -v["views"])[:6]
    fim = sorted(madur, key=lambda v: v["views"])[:6]
    d = {"inscritos": info.get("inscritos"), "mediana": med, "fortes": [(v["views"], v["titulo"]) for v in top],
         "fracos": [(v["views"], v["titulo"]) for v in fim]}
    ARQ.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ESPELHO @viitushorts — {d['inscritos']} inscritos · mediana {med:,.0f}".replace(",", ".") +
          f" views (últimos {len(madur)}, sem os 2 mais novos)")
    print("  🔥 bombaram:")
    for v, t in d["fortes"]:
        print(f"     {v:>8,} · {t}".replace(",", "."))
    print("  🧊 travaram:")
    for v, t in d["fracos"]:
        print(f"     {v:>8,} · {t}".replace(",", "."))
    return d


def _sketchfab(q: str) -> int:
    try:
        r = requests.get("https://api.sketchfab.com/v3/search", params={"type": "models", "q": q, "downloadable": "true",
                         "count": 24}, headers={"Authorization": "proxy-injected"}, timeout=25)
        return len(r.json().get("results", []))
    except Exception:
        return -1


def tema(pt: str, ens: list[str], titulo: str = "", gancho: str = "", dono_pediu: bool = False) -> int:
    from viitu import clipes, normas
    err, av = [], []
    from viitu import jafeito                     # TRAVA 0 — JÁ FIZEMOS ISSO? (dono 08/12, vd038 repetiu o vd019)
    e0, a0 = jafeito.veredito(f"{pt} {titulo} {gancho}")
    if dono_pediu:
        a0 += [f"{x} [dono pediu para repetir]" for x in e0]
        e0 = []
    err += e0
    av += a0
    for nome, rx in FRACOS.items():
        if re.search(rx, f"{pt} {titulo} {gancho}", re.I):
            err.append(f"ESPELHO: parece com o que travou no canal ({nome}) — só entra se o dono pedir.")
    for txt, onde in ((titulo, "título"), (gancho, "gancho")):
        if txt:
            e, a = normas.checar(txt, onde)
            err += [f"NORMAS: {x}" for x in e]
            av += [f"NORMAS: {x}" for x in a]
    total, linhas = 0, []
    for q in ens or [pt]:
        cont = {}
        for nome, f in (("Pexels", clipes.pexels_buscar), ("Pixabay", clipes.pixabay_buscar), ("Commons", clipes.commons_buscar)):
            try:
                cont[nome] = len(f(q, 15))
            except Exception:
                cont[nome] = 0
        total += sum(cont.values())
        linhas.append(f"«{q}»: " + " · ".join(f"{k} {v}" for k, v in cont.items()) + f" · Sketchfab 3D {_sketchfab(q)}")
    if total < 7:
        err.append(f"IMAGEM LIVRE: só {total} clipes/fotos livres (mín. 7) — vira 3D ou fica guardado (dono 05/12).")
    print(f"TEMA «{pt}»")
    for l in linhas:
        print("  🎞 ", l)
    for a in av:
        print("  ⚠️ ", a)
    for e in err:
        print("  ❌", e)
    if not err:
        print("  ✅ passa no já-feito, no espelho, nas normas e na imagem livre (falta: teste do gancho, detalhe para círculo/seta, música)")
    return 1 if err else 0


def main() -> None:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("canal")
    c.add_argument("--n", type=int, default=30)
    t = sub.add_parser("tema")
    t.add_argument("pt")
    t.add_argument("--en", action="append", default=[])
    t.add_argument("--titulo", default="")
    t.add_argument("--gancho", default="")
    t.add_argument("--dono-pediu", action="store_true", help="o dono pediu para repetir o assunto (JÁ FIZEMOS vira aviso)")
    a = p.parse_args()
    if a.cmd == "canal":
        canal(a.n)
    else:
        raise SystemExit(tema(a.pt, a.en, a.titulo, a.gancho, a.dono_pediu))


if __name__ == "__main__":
    main()
