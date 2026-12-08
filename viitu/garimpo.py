"""GARIMPO — radar de temas BARATO (dono 08/12: "buscar tema sem depender de crédito nem de tema guardado").

Por que existe: o radar antigo gastava ~5,5 mil das 10 mil unidades/dia da API do YouTube (busca = 100 cada) e o vidIQ
(150 créditos/mês). Aqui a descoberta custa ~100 unidades/dia:
  1. Lista de canais bons (`dados/canais_garimpo.json`) → playlist SÓ DE SHORTS de cada um (UUSH…): playlistItems = 1 unidade
     + videos.list = 1 unidade por 50 vídeos. Nada de search.list.
  2. BASE LOCAL (`dados/base_shorts.json`): tudo que já vimos (título, views, canal, data) — cresce a cada rodada e serve de
     memória: mediana do canal (breakout), e LACUNA PT-BR sem gastar cota (os canais BR da lista estão na base).
  3. DEMANDA BR de graça: autocompletar da busca do YouTube Brasil (`viitu.buscas_yt`) — o que o brasileiro digita agora.
  4. Trava 0 (`viitu.jafeito`): o que o canal já fez nunca entra.

Uso:
  python3 -m viitu.garimpo                 # coleta (cache do dia) e mostra os Shorts que mais subiram → alimenta o radar
  python3 -m viitu.garimpo --demanda       # só a demanda BR (0 cota): curiosidades mais buscadas, sem o que já fizemos
  python3 -m viitu.garimpo --semear        # (re)monta a lista de canais a partir dos radares antigos + BR
  python3 -m viitu.garimpo --lacuna "<tema>" [--busca-pt "..."]   # lacuna PT-BR pela base local + demanda (0 cota)
Custo típico: ~2 unidades por canal (≈ 100 por rodada com ~45 canais); cache por dia → 2ª rodada = 0.
"""
from __future__ import annotations

import datetime as dt
import glob
import json
import statistics
import sys
from pathlib import Path

from viitu import youtube_api as yt

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "dados" / "pesquisas"
CANAIS = RAIZ / "dados" / "canais_garimpo.json"
BASE = RAIZ / "dados" / "base_shorts.json"
# canais que aparecem nos radares mas não são do nicho (viagem, comida, marca, game, vlog…)
NEGATIVOS = ("mrbeast", "bmw", "vivo ", "hindware", "japan", "lost in", "kenro", "max the meat", "minimoochi", "nexcraft",
             "christi rose", "heytails", "megan and ben", "pharmacist", "quantity surveying", "china trends", "pranay",
             "sunny ki", "kuldeep", "floperalex", "tyler morgan", "serdar", "alex baka", "vlg-", "johanvii", "cosmic thrust")
BR_HANDLES = ["@avidamaravilha", "@ivangeneraltv", "@ksodescobre", "@pordentrodetodo"]


def _carregar(arq: Path, padrao):
    try:
        return json.loads(arq.read_text(encoding="utf-8"))
    except Exception:
        return padrao


def semear() -> dict:
    """Monta dados/canais_garimpo.json: canais que mais apareceram nos radares antigos (≥3x, no nicho) + canais BR por handle."""
    cont: dict[str, dict] = {}
    for f in glob.glob(str(PASTA / "*.json")):
        d = _carregar(Path(f), [])
        lista = d if isinstance(d, list) else (d.get("itens") or d.get("videos") or []) if isinstance(d, dict) else []
        for v in lista if isinstance(lista, list) else []:
            if isinstance(v, dict) and v.get("canal_id"):
                c = cont.setdefault(v["canal_id"], {"id": v["canal_id"], "nome": v.get("canal") or "?", "n": 0, "melhor": 0})
                c["n"] += 1
                c["melhor"] = max(c["melhor"], v.get("views", 0))
    canais = [c for c in cont.values() if c["n"] >= 3 and not any(x in c["nome"].lower() for x in NEGATIVOS)]
    canais.sort(key=lambda c: -c["n"])
    ja = {c["id"] for c in canais}
    for h in BR_HANDLES:                                   # os concorrentes BR são a base da LACUNA em português
        try:
            r = yt._get("channels", 1, part="id,snippet", forHandle=h)
            for it in r.get("items", []):
                if it["id"] not in ja:
                    canais.append({"id": it["id"], "nome": it["snippet"]["title"], "n": 99, "melhor": 0, "idioma": "pt"})
                    ja.add(it["id"])
        except Exception as e:
            print(f"(handle {h}: {str(e)[:60]})")
    dados = {"_leia": "Canais do garimpo. Tire canal fora do nicho; ponha o id (UC…) de um bom. idioma 'pt' = base da lacuna BR.",
             "atualizado": dt.date.today().isoformat(), "canais": canais}
    CANAIS.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"canais_garimpo.json: {len(canais)} canais (custo {yt.cota_usada} unidades)")
    return dados


def _shorts_do_canal(cid: str, maximo: int = 50) -> list[str]:
    """IDs dos Shorts mais novos do canal: playlist UUSH… (só Shorts), 1 unidade."""
    r = yt._get("playlistItems", 1, part="contentDetails", playlistId="UUSH" + cid[2:], maxResults=maximo)
    return [i["contentDetails"]["videoId"] for i in r.get("items", [])]


def coletar(forcar: bool = False) -> dict:
    """Atualiza a base com os Shorts recentes de cada canal. Cache do dia (2ª rodada = 0 cota)."""
    hoje = dt.date.today().isoformat()
    base = _carregar(BASE, {})
    sel = _carregar(CANAIS, None) or semear()
    marca = PASTA / f"{hoje}_garimpo_ok.json"
    if marca.exists() and not forcar:
        return base
    PASTA.mkdir(parents=True, exist_ok=True)
    falhas = 0
    for c in sel["canais"]:
        try:
            ids = _shorts_do_canal(c["id"])
            for v in yt.detalhes_videos(ids):
                base[v["id"]] = {"t": v["titulo"], "c": v["canal"], "cid": v["canal_id"], "d": v["publicado"],
                                 "v": v["views"], "s": v["duracao_s"], "i": v["idioma"], "snap": hoje}
        except RuntimeError as e:
            falhas += 1
            if "quota" in str(e).lower():
                print("(cota acabou: segue com a base que já temos)")
                break
    BASE.write_text(json.dumps(base, ensure_ascii=False), encoding="utf-8")
    marca.write_text(json.dumps({"canais": len(sel["canais"]), "falhas": falhas, "cota": yt.cota_usada}), encoding="utf-8")
    print(f"garimpo: {len(sel['canais'])} canais, {len(base)} Shorts na base, {falhas} falhas — cota usada {yt.cota_usada}")
    return base


def perfis(base: dict) -> dict[str, dict]:
    """Mediana de views por canal, tirada da própria base (0 cota). Alimenta o x_canal do radar."""
    por: dict[str, list[int]] = {}
    for v in base.values():
        por.setdefault(v["cid"], []).append(v["v"])
    return {cid: {"mediana_views": int(statistics.median(vs)), "n": len(vs)} for cid, vs in por.items() if len(vs) >= 8}


import re
# títulos que nunca são curiosidade técnica (ficção, vlog, compra, receita, opinião) — filtro grátis antes de classificar
LIXO = re.compile(r"fiction|folktale|murder|mystery|minivlog|vlog|dhanteras|rupees|₹|\bvs\b.*\$|recipe|how to cook|asmr|"
                  r"payoff|psychology|why we stay|what rare|let's go to|time travel|thanos|dog|cat\b|kitten|puppy|rescued|"
                  r"gold prosthesis|payment ring|kidney|brain dead|skinny|obese", re.I)


def candidatos(dias_fresco: int = 14, dias_validado: int = 120) -> dict[str, dict]:
    """IDs para o radar: {id: {"fontes": {...}}} — Shorts que subiram sobre a própria mediana do canal."""
    base = coletar()
    pf = perfis(base)
    hoje = dt.date.today()
    out: dict[str, dict] = {}
    for vid, v in base.items():
        if LIXO.search(v["t"]):
            continue
        dias = (hoje - dt.date.fromisoformat(v["d"])).days
        med = pf.get(v["cid"], {}).get("mediana_views") or 0
        x = v["v"] / med if med else 0
        if dias <= dias_fresco and (x >= 2.5 or v["v"] >= 300_000):
            out.setdefault(vid, {"fontes": set()})["fontes"].add("fresco")
        elif dias <= dias_validado and v["v"] >= 1_000_000 and x >= 4:
            out.setdefault(vid, {"fontes": set()})["fontes"].add("validado")
    return out


def _pt(v: dict) -> bool:
    t = v["t"].lower()
    return v.get("i", "?").startswith("pt") or any(c in t for c in "ãõçéêíóú") or any(w in f" {t} " for w in (" por que ", " como ", " o que ", " você ", " não "))


def lacuna_local(buscas: list[str]) -> tuple[int, list[str]]:
    """Maior Short em PORTUGUÊS na base local que fala do mesmo assunto (0 cota). -1 = base sem canais BR (não medida)."""
    from viitu.jafeito import tokens
    base = _carregar(BASE, {})
    pts = [v for v in base.values() if _pt(v)]
    if len(pts) < 30:
        return -1, ["(base local sem Shorts BR suficientes: rode `viitu.garimpo --semear` e `viitu.garimpo`)"]
    alvo = set()
    for b in buscas[:3]:
        alvo |= tokens(b)
    ach = []
    for v in pts:
        comuns = alvo & tokens(v["t"])
        if len(comuns) >= 2:
            ach.append((v["v"], f"{v['v']:,} | {v['t'][:70]} ({v['c']})"))
    ach.sort(reverse=True)
    return (ach[0][0] if ach else 0), [t for _, t in ach[:3]]


def demanda() -> list[tuple[str, int]]:
    """O que o Brasil digita agora (autocompletar, 0 cota), sem o que o canal já fez (Trava 0)."""
    from viitu import buscas_yt, jafeito
    saida = []
    for s, p in buscas_yt.radar():
        e, _ = jafeito.veredito(s)
        if not e:
            saida.append((s, p))
    return saida


def main() -> None:
    a = sys.argv[1:]
    if "--semear" in a:
        semear()
    elif "--demanda" in a:
        for s, p in demanda()[:40]:
            print(f"{p:3d}  {s}")
    elif "--lacuna" in a:
        i = a.index("--lacuna")
        buscas = [a[i + 1]] + [a[j + 1] for j, x in enumerate(a) if x == "--busca-pt" and j + 1 < len(a)]
        mx, tit = lacuna_local(buscas)
        print(f"LACUNA PT-BR (base local): maior = {mx:,}" if mx >= 0 else "LACUNA: não medida")
        for t in tit:
            print("  ", t)
    else:
        base = coletar("--forcar" in a)
        c = candidatos()
        print(f"{len(c)} Shorts que subiram (fresco/validado). Próximo: python3 -m viitu.radar (classifica e dá nota).")
        top = sorted(c, key=lambda i: -base[i]["v"])[:15]
        for i in top:
            v = base[i]
            print(f"  {v['v']:>11,}  {v['d']}  {v['c'][:22]:22}  {v['t'][:70]}")
        print(f"cota usada nesta rodada: {yt.cota_usada}")


if __name__ == "__main__":
    main()
