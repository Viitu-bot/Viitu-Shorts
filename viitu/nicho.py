"""BASE DO NICHO (dono 25/12: "estudar meu nicho nesse algoritmo").

Junta em dados/nicho.json todo vídeo de concorrente que o vidIQ já devolveu (vidiq_channel_videos, 5 créditos por canal) e
mede cada vídeo CONTRA O PRÓPRIO CANAL dele (views ÷ mediana do canal). Assim um canal grande não esconde o que funciona.
Vídeo com menos de 3 dias fica fora da conta: ainda está rodando.

  python3 -m viitu.nicho                 lê os resultados do vidIQ que estão na conversa e atualiza a base
  python3 -m viitu.nicho arq1.json …     idem, a partir de arquivos
  python3 -m viitu.nicho --ver           só mostra os padrões da base guardada

Limite honesto: o assunto é adivinhado pelo TÍTULO. Título vago ("ISSO É INCRÍVEL") cai em "sem pista".
"""
from __future__ import annotations

import json
import re
import statistics as st
import sys
import unicodedata
from datetime import date, datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ / "dados" / "nicho.json"
NOSSO = "UCjqDLi6JgTjo0o05WrHQ3nA"
FORA = {"ABRAhub Studio"}                       # canais lidos por outro motivo, não são de curiosidade
MIN_DIAS, MIN_N = 3, 8                        # vídeo novo não entra; grupo com menos de 8 vídeos não vira padrão

ASSUNTOS = {                                  # palavras inteiras do título, sem acento; a 1ª que casar vale
    "bicho": "cachorro cachorros gato gatos gata gatinha gatinho animal animais bicho peixe polvo aranha abelha abelhas "
             "cavalo galinha jacare sapo baleia lagartixa tartaruga cobra tubarao inseto pinguim guepardo doberman lontra "
             "esquilo pavao raposa enguia ovelhas mosca arraia felino capivara",
    "familia/crianca": "pai pais mae filho filha filhos bebe bebes garoto garota garotinha garotinho menino menina crianca "
                       "criancas familia avo casal namorado namorada marido esposa infancia",
    "gente fazendo": "cara caras homem mulher artista pintor trabalhador trabalhadores pescador piloto soldado mergulhador "
                     "bombeiro ele ela eles elas amigos pessoa pessoas maluco tiozinho funcionario careca",
    "maquina/veiculo": "maquina carro carros aviao navio trem caminhao moto motor trator tesla ferrari guindaste submarino "
                       "helicoptero barco pneu",
    "processo/feito a mao": "feito feita fazem fabricam fabrica processo madeira jade ouro vidro pincel pinceis artesao "
                            "constroi construcao fabricado",
    "lugar": "cidade ponte predio casa museu ilha china japao dubai piscina rio mar montanha prisao",
    "jogo/famoso": "gta minecraft roblox neymar cristiano ronaldo messi mrbeast jogo",
}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9? ]", " ", s)


def assunto(titulo: str) -> str:
    pal = set(norm(titulo.split("#")[0]).replace("?", " ").split())
    return next((k for k, v in ASSUNTOS.items() if pal & set(v.split())), "sem pista")


def forma(titulo: str) -> str:
    t = norm(titulo.split("#")[0]).strip()
    if "?" in titulo.split("#")[0] or re.match(r"(por que|como|o que|qual|quem|sera que|voce)\b", t):
        return "pergunta"
    if re.match(r"(ess[ea]s?|est[ea]s?|el[ea]s?|o cara|a mulher|o homem)\b", t):
        return "aponta alguém/algo (esse, ele)"
    return "afirmação"


def _segundos(d: str) -> int:
    m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", d or "")
    return int(m.group(1) or 0) * 60 + int(m.group(2) or 0) if m else 0


def juntar(resultados: list[dict]) -> dict:
    base = json.loads(BASE.read_text(encoding="utf-8")) if BASE.exists() else {"canais": {}, "videos": {}}
    for r in resultados:
        cid = r.get("channelId")
        if "videos" not in r or not cid or cid == NOSSO or r.get("channelTitle") in FORA:
            continue
        base["canais"][cid] = {"nome": r.get("channelTitle") or cid, "visto_em": date.today().isoformat()}
        for v in r["videos"]:
            if v.get("viewCount") is None:
                continue
            velho = base["videos"].get(v["videoId"], {})
            if v["viewCount"] >= velho.get("views", 0):               # a foto mais nova vale
                base["videos"][v["videoId"]] = {
                    "canal": cid, "titulo": v["title"], "publicado": v["publishedAt"], "views": v["viewCount"],
                    "likes": v.get("likeCount"), "coment": v.get("commentCount"), "duracao": _segundos(v.get("duration", "")),
                    "medido": date.today().isoformat()}
    fora = {c for c, i in base["canais"].items() if i["nome"] in FORA}
    base["canais"] = {c: i for c, i in base["canais"].items() if c not in fora}
    base["videos"] = {v: i for v, i in base["videos"].items() if i["canal"] not in fora}
    BASE.write_text(json.dumps(base, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return base


def medir(base: dict) -> list[dict]:
    hoje, linhas = datetime.now(timezone.utc), []
    for vid, v in base["videos"].items():
        dias = (hoje - datetime.fromisoformat(v["publicado"].replace("Z", "+00:00"))).days
        if dias >= MIN_DIAS and v["duracao"] <= 90:
            linhas.append({**v, "id": vid, "dias": dias})
    por = {}
    for x in linhas:
        por.setdefault(x["canal"], []).append(x["views"])
    for x in linhas:
        x["rel"] = x["views"] / max(st.median(por[x["canal"]]), 1)
        x["assunto"], x["forma"] = assunto(x["titulo"]), forma(x["titulo"])
    return linhas


def faixa(s: int) -> str:
    return "até 15 s" if s <= 15 else "16–19 s" if s <= 19 else "20–25 s" if s <= 25 else "mais de 25 s"


def padroes(linhas: list[dict]) -> dict:
    out = {}
    for nome, chave in (("assunto", lambda x: x["assunto"]), ("forma do título", lambda x: x["forma"]),
                        ("duração", lambda x: faixa(x["duracao"]))):
        g: dict[str, list[dict]] = {}
        for x in linhas:
            g.setdefault(chave(x), []).append(x)
        out[nome] = {k: {"n": len(v), "canais": len({x["canal"] for x in v}), "vezes_a_mediana": round(st.median(x["rel"] for x in v), 2),
                         "estouros_pct": round(100 * sum(x["rel"] >= 3 for x in v) / len(v))}
                     for k, v in sorted(g.items(), key=lambda i: -st.median(x["rel"] for x in i[1])) if len(v) >= MIN_N}
    return out


def gente_nos_extremos(linhas: list[dict], n: int = 70) -> tuple[int, int]:
    """% de vídeos com gente no título entre os n mais fortes e os n mais fracos (cada um contra o próprio canal)."""
    g = lambda xs: round(100 * sum(x["assunto"] in ("familia/crianca", "gente fazendo") for x in xs) / max(len(xs), 1))
    o = sorted(linhas, key=lambda x: -x["rel"])
    return g(o[:n]), g(o[-n:])


def mostrar(base: dict) -> None:
    L = medir(base)
    print(f"NICHO: {len(L)} vídeos com 3+ dias, de {len({x['canal'] for x in L})} canais\n")
    for cid, c in base["canais"].items():
        v = [x for x in L if x["canal"] == cid]
        if v:
            print(f"  {c['nome'][:26]:26} mediana {st.median(x['views'] for x in v):>9,.0f} · {len(v)} vídeos · {st.median(x['duracao'] for x in v):.0f} s")
    for nome, g in padroes(L).items():
        print(f"\n{nome.upper()}  (1,00 = igual ao normal do canal; estouro = 3x o normal)")
        for k, r in g.items():
            print(f"  {k:32} {r['vezes_a_mediana']:.2f}x · estouro {r['estouros_pct']}% · {r['n']} vídeos em {r['canais']} canais")
    a, b = gente_nos_extremos(L)
    print(f"\nGENTE no título: {a}% dos 70 mais fortes × {b}% dos 70 mais fracos")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--ver"]
    if "--ver" in sys.argv:
        b = json.loads(BASE.read_text(encoding="utf-8"))
    else:
        from viitu.placar import _da_conversa
        res = [json.loads(Path(a).read_text(encoding="utf-8")) for a in args] or _da_conversa(todos=True)
        b = juntar(res)
    mostrar(b)
