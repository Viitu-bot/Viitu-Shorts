"""PLACAR DOS VÍDEOS (24/12, estudo ABRAhub + conselho): a tabela de resultado estava vazia, então regra nenhuma podia ser
conferida. Junta o que o vidIQ devolve (números do YouTube Studio) em dados/placar.json (histórico) e escreve a tabela em
dados/desempenho.md. Também lista quem estourou e pede continuação.

Antes de rodar, chamar no vidIQ (5 créditos cada):
  1. vidiq_user_videos (50 mais novos)
  2. vidiq_channel_analytics dimensions=[video] metrics=[views,engagedViews,averageViewPercentage,shares,subscribersGained]
  3. vidiq_channel_analytics dimensions=[video,day] metrics=[views,engagedViews] filters=video==ID1,ID2,…

Uso: python3 -m viitu.placar                 (pega os resultados mais novos do vidIQ na própria conversa)
     python3 -m viitu.placar a.json b.json…  (ou de arquivos com os JSON devolvidos)
"""
from __future__ import annotations

import json
import re
import statistics
import sys
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "dados" / "placar.json"
TABELA = RAIZ / "dados" / "desempenho.md"
INI, FIM = "<!-- placar:inicio -->", "<!-- placar:fim -->"
ESTOURO = 20_000          # views em 2 dias que pedem continuação (conselho 24/12)
CHOQUES = {"contraste": "Contraste", "contradicao": "Contradição", "simbolo": "Símbolo"}


NOSSO = "UCjqDLi6JgTjo0o05WrHQ3nA"


def _da_conversa(todos: bool = False) -> list[dict]:
    """Resultados do vidIQ guardados na conversa do Claude, do mais antigo para o mais novo. Só os do nosso canal
    (25/12: as listas dos concorrentes estavam entrando no placar); todos=True é para o viitu.nicho."""
    achados = []
    logs = sorted(Path.home().glob(".claude/projects/*/*.jsonl"), key=lambda p: p.stat().st_mtime)
    for log in logs:
        for linha in log.open(encoding="utf-8"):
            if '\\"channelId\\"' not in linha:
                continue
            try:
                conteudo = (json.loads(linha).get("message") or {}).get("content")
            except json.JSONDecodeError:
                continue
            for bloco in conteudo if isinstance(conteudo, list) else []:
                if bloco.get("type") != "tool_result":
                    continue
                texto = bloco.get("content")
                if not isinstance(texto, str):
                    texto = "".join(x.get("text", "") for x in texto or [] if isinstance(x, dict))
                if texto.startswith('{"channelId"'):
                    try:
                        r = json.loads(texto)
                    except json.JSONDecodeError:
                        continue
                    if todos or r["channelId"] in (NOSSO, "MINE", None):
                        achados.append(r)
    return achados


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())


def _projetos_por_titulo() -> dict[str, str]:
    out: dict[str, str] = {}
    for kit in sorted(RAIZ.glob("projetos/*/kit_publicacao.txt")):     # versão mais nova (_v4) sobrescreve
        m = re.search(r"T[íi]tulo:\s*(.+)", kit.read_text(encoding="utf-8"))
        if m:
            out[_norm(m.group(1).split("  (")[0])] = kit.parent.name
    return out


def _do_projeto(proj: str) -> dict:
    try:
        cfg = json.loads((RAIZ / "projetos" / proj / "cenas.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    cenas = cfg.get("cenas") or []
    teste = re.match(r"F\d", str((cfg.get("excecao_dono") or {}).get("teste_formatos", "")))
    n = re.match(r"vd(\d+)", proj)
    real = cfg.get("formato") == "cena_real" or str((cfg.get("excecao_dono") or {}).get("teste_formatos", "")).startswith("cena real")
    formato = "cena real" if real else teste.group(0) if teste else ("F1" if n and 43 <= int(n.group(1)) <= 50 else None)
    return {"formato": formato,
            "cenas3d": round(100 * sum(1 for c in cenas if c.get("animacao")) / len(cenas)) if cenas else None,
            "choque": CHOQUES.get(str(cenas[0].get("_choque", "")).lower()) if cenas else None,
            "continuacao_de": cfg.get("continuacao_de"), "onda": cfg.get("onda")}


def atualizar(resultados: list[dict]) -> dict:
    base = json.loads(BASE.read_text(encoding="utf-8")) if BASE.exists() else {}
    dias: dict[str, dict[str, tuple[int, int]]] = {}
    ultimo_dia = None
    for r in resultados:
        if "videos" in r:                                             # lista de vídeos do canal
            for v in r["videos"]:
                d = base.setdefault(v["videoId"], {})
                dur = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", v.get("duration") or "PT0S") or re.match(r"()()", "")   # "P0D" = ainda subindo (30/12)
                d.update(titulo=v["title"], publicado=v.get("publishedAt"), visibilidade=v.get("privacyStatus"),
                         agendado=v.get("scheduledPublishAt"), duracao=int(dur.group(1) or 0) * 60 + int(dur.group(2) or 0))
            continue
        cols = [c["name"] for c in r.get("columnHeaders", [])]
        if cols[:2] == ["video", "day"]:
            for linha in r["rows"]:
                x = dict(zip(cols, linha))
                dias.setdefault(x["video"], {})[x["day"]] = (x.get("views", 0), x.get("engagedViews", 0))
                ultimo_dia = max(ultimo_dia or x["day"], x["day"])
        elif cols[:1] == ["video"] and "averageViewPercentage" in cols:
            for linha in r["rows"]:
                x = dict(zip(cols, linha))
                if x["video"] in base:
                    base[x["video"]].update(views=x["views"], engajadas=x.get("engagedViews"),
                                            retencao=round(x["averageViewPercentage"]),
                                            compart=x.get("shares"), inscritos=x.get("subscribersGained"))
    for vid, por_dia in dias.items():                                 # views no dia da estreia + o seguinte
        d = base.get(vid)
        if not d or not d.get("publicado") or d.get("visibilidade") != "public":
            continue
        estreia = datetime.fromisoformat(d["publicado"].replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles")).date()
        seguinte = estreia + timedelta(days=1)
        if ultimo_dia and date.fromisoformat(ultimo_dia) >= seguinte:
            janela = [por_dia.get(x.isoformat(), (0, 0)) for x in (estreia, seguinte)]
            if sum(v for v, _ in janela):
                d["views2d"] = sum(v for v, _ in janela)
    por_titulo: dict[str, list[str]] = {}
    for vid, d in base.items():
        por_titulo.setdefault(_norm(d.get("titulo", "")), []).append(vid)
    for vids in por_titulo.values():                                  # versão trocada antes de sair (25/12, os _v2): privada,
        if len(vids) > 1:                                             # sem data e sem views = guardada, não conta no placar
            for vid in vids:
                d = base[vid]
                if d.get("visibilidade") == "private" and not d.get("agendado") and not d.get("views"):
                    del base[vid]
    titulos = _projetos_por_titulo()
    for d in base.values():
        k = _norm(d.get("titulo", ""))
        proj = titulos.get(k) or next((p for t, p in titulos.items() if t[:18] and (t.startswith(k[:18]) or k.startswith(t[:18]))), None)
        if proj:
            d["projeto"] = proj
            d.update({a: b for a, b in _do_projeto(proj).items() if b is not None})
    BASE.write_text(json.dumps(base, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return base


def guardar_curvas(resultados: list[dict]) -> int:
    """Curva de retenção de cada vídeo (100 pontos) em dados/curvas.json, para o viitu.regua julgar."""
    arq = RAIZ / "dados" / "curvas.json"
    curvas = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    for r in resultados:
        cols = [c["name"] for c in r.get("columnHeaders", [])]
        if r.get("retention") and "audienceWatchRatio" in cols:
            k = cols.index("audienceWatchRatio")
            curvas[r["retention"]["videoId"]] = [round(x[k], 3) for x in r["rows"]]
    arq.write_text(json.dumps(curvas, separators=(",", ":"), sort_keys=True), encoding="utf-8")
    return len(curvas)


def _n(x) -> str:
    return "—" if x is None else f"{x:,}".replace(",", ".")


def tabela(base: dict) -> str:
    pub = sorted((v for v in base.items() if v[1].get("visibilidade") == "public"), key=lambda v: v[1]["publicado"], reverse=True)
    linhas = [INI, f"_Atualizado em {date.today():%d/%m/%Y} por `python3 -m viitu.placar` (números do YouTube Studio via vidIQ)._", "",
              "| Estreia | Vídeo | Projeto | Formato | Onda | Duração | Cenas 3D | Choque na cena 1 | Views em 2 dias | Views total | Ficaram* | Retenção média | Inscritos |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for vid, d in pub:
        v, e = d.get("views"), d.get("engajadas")
        estreia = datetime.fromisoformat(d["publicado"].replace("Z", "+00:00")).astimezone(ZoneInfo("America/Sao_Paulo"))
        fogo = " 🔥" if (d.get("views2d") or 0) > ESTOURO else ""
        linhas.append(f"| {estreia:%d/%m} | {d['titulo'].split(' #')[0]} ({vid}) | {(d.get('projeto') or '—').split('_')[0]} | "
                      f"{d.get('formato') or '—'} | {d.get('onda') or '—'} | {d.get('duracao', 0)} s | {'—' if d.get('cenas3d') is None else str(d['cenas3d']) + '%'} | "
                      f"{d.get('choque') or '—'} | {_n(d.get('views2d'))}{fogo} | {_n(v)} | "
                      f"{'—' if not v or e is None else f'{e / v:.0%}'} | {'—' if d.get('retencao') is None else str(d['retencao']) + '%'} | "
                      f"{_n(d.get('inscritos'))} |")
    dois = [d["views2d"] for _, d in pub if d.get("views2d")]
    linhas += ["", "\\* Ficaram = views engajadas ÷ views. Não é o mesmo número que o \"continuaram assistindo\" do Studio.",
               "\"—\" = o relatório do YouTube ainda não tem o dado (atrasa 2 a 3 dias) ou o vídeo é de antes do registro."]
    if dois:
        linhas.append(f"Mediana de views em 2 dias: **{_n(int(statistics.median(dois)))}** ({len(dois)} vídeos).")
    feitas = {d.get("continuacao_de") for d in base.values()}
    pedem = [(vid, d) for vid, d in pub if (d.get("views2d") or 0) > ESTOURO and vid not in feitas]
    linhas += ["", f"## Pedem continuação (mais de {_n(ESTOURO)} views em 2 dias e ainda sem continuação)"]
    linhas += [f"- {d['titulo']} ({vid}): {_n(d['views2d'])} views em 2 dias, {d.get('duracao')} s" for vid, d in pedem] or ["- nenhum"]
    return "\n".join(linhas + [FIM])


def main() -> None:
    res = [json.loads(Path(a).read_text(encoding="utf-8")) for a in sys.argv[1:]] or _da_conversa()
    if not res:
        sys.exit("placar: nenhum resultado do vidIQ encontrado (chame as 3 consultas do cabeçalho antes).")
    bloco = tabela(atualizar(res))
    print(f"Curvas de retenção guardadas: {guardar_curvas(res)}")
    md = TABELA.read_text(encoding="utf-8")
    if INI in md:
        md = md[:md.index(INI)] + bloco + md[md.index(FIM) + len(FIM):]
    else:   # 1ª vez: entra no lugar do cabeçalho vazio
        md = re.sub(r"\| Vídeo \| Formato \| Duração \| % 3D \|[^\n]*\n\|[-| ]+\|\n", lambda _: bloco + "\n", md, count=1)
        if INI not in md:
            md += "\n" + bloco + "\n"
    TABELA.write_text(md, encoding="utf-8")
    print(bloco)


if __name__ == "__main__":
    main()
