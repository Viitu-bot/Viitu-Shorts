"""FAIXA RÁPIDA (teste aprovado pelo dono em 29/12, "pode tudo"; BÍBLIA §0k).

Um vídeo do NOSSO formato (cena real narrada em português, curto) estourou no Brasil há no máximo 3 dias → respondemos em
até 3 dias com OUTRA cena real do mesmo tipo de proeza, roteiro e gancho nossos. Teste fechado: 5 vídeos, até 2 por semana,
na vaga normal do dia. Base: `dados/onda/LEIA.md` (resposta em até 3 dias passou de 3× em 5 de 17).

  python3 -m viitu.faixa_rapida                       # quem estourou agora (≈ 310 unidades da cota, 1× por dia)
  python3 -m viitu.faixa_rapida usar <projeto> <link do vídeo que estourou>   # registra 1 dos 5 testes (barra se passar do limite)
  python3 -m viitu.faixa_rapida placar                # quantos dos testes passaram de 3× o normal do canal
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from viitu.youtube_api import _get, detalhes_videos

RAIZ = Path(__file__).resolve().parent.parent
CANAIS = RAIZ / "dados" / "onda" / "canais_radar.json"
REG = RAIZ / "dados" / "onda" / "faixa_rapida.json"
DIAS, VEZES, MIN_VIEWS, MAX_SEG = 3, 3, 100_000, 60
TOTAL, POR_SEMANA, META = 5, 2, 5_500


def _registro() -> list[dict]:
    return json.loads(REG.read_text(encoding="utf-8")) if REG.exists() else []


def estourando() -> list[dict]:
    canais = {c["id"]: c for c in json.loads(CANAIS.read_text(encoding="utf-8"))["canais"]}
    corte = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=DIAS)

    def recentes(cid: str) -> list[str]:
        try:                                              # UUSH… = só os Shorts do canal; 1 unidade
            d = _get("playlistItems", 1, part="contentDetails", playlistId="UUSH" + cid[2:], maxResults=15)
        except RuntimeError as e:
            if "quota" in str(e).lower():
                raise
            return []                                     # canal sem Shorts públicos ou apagado
        return [i["contentDetails"]["videoId"] for i in d.get("items", [])
                if dt.datetime.fromisoformat(i["contentDetails"].get("videoPublishedAt", "2000-01-01T00:00:00Z").replace("Z", "+00:00")) >= corte]

    with ThreadPoolExecutor(8) as ex:
        ids = [v for lote in ex.map(recentes, canais) for v in lote]
    print(f"{len(canais)} canais, {len(ids)} Shorts dos últimos {DIAS} dias")
    bons = []
    for v in detalhes_videos(ids):
        normal = max(canais.get(v["canal_id"], {}).get("normal", 0), 1)
        if v["duracao_s"] <= MAX_SEG and v["views"] >= MIN_VIEWS and v["views"] >= VEZES * normal:
            bons.append({**v, "normal": normal, "vezes": round(v["views"] / normal, 1)})
    return sorted(bons, key=lambda v: -v["views"])


def usar(projeto: str, link: str) -> int:
    reg, hoje = _registro(), dt.date.today()
    semana = [r for r in reg if (hoje - dt.date.fromisoformat(r["em"])).days < 7]
    if any(r["projeto"] == projeto for r in reg):
        print(f"{projeto} já está registrado."); return 0
    if len(reg) >= TOTAL or len(semana) >= POR_SEMANA:
        print(f"❌ limite do teste: {len(reg)}/{TOTAL} no total, {len(semana)}/{POR_SEMANA} nesta semana."); return 1
    reg.append({"projeto": projeto, "em": hoje.isoformat(), "resposta_a": link, "id_nosso": "", "views_7d": None})
    REG.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"✅ teste {len(reg)} de {TOTAL}: {projeto}"); return 0


def placar() -> None:
    reg = _registro(); medidos = [r for r in reg if r["views_7d"] is not None]
    ok = sum(r["views_7d"] >= META for r in medidos)
    print(f"{len(reg)}/{TOTAL} testes usados · {len(medidos)} com 7 dias · {ok} passaram de {META} views")
    if len(medidos) == TOTAL:
        print("→ vira regra (2 ou mais passaram)" if ok >= 2 else "→ sai do processo (0 ou 1 passou)")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["usar"] and len(a) == 3:
        sys.exit(usar(a[1], a[2]))
    elif a[:1] == ["placar"]:
        placar()
    else:
        for v in estourando()[:25]:
            print(f"{v['vezes']:>6}× {v['views']:>10,} · {v['duracao_s']:>3}s · {v['publicado']} · {v['canal'][:22]:22} · {v['titulo'][:70]} · {v['link']}")
        print("Olhar um por um: só vale CENA REAL narrada com uma PESSOA fazendo o que parece impossível.")
