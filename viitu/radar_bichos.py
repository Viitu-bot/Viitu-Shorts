"""Radar de tema do canal novo (dono 25/12: "onde eles pesquisam o tema, que é o mais importante").

O que o estudo provou (dados/canal_novo/estudo_modelos.md): os canais grandes daqui não inventam o assunto. Eles
acompanham um punhado de canais de fora e refazem o que já estourou, 1 a 3 semanas depois. Este radar faz a mesma
vigia todo dia, por ~2 unidades por canal: acha o que estourou lá, diz se já existe aqui (e se foi bem feito) e dá nota.
O TEMA vem daqui; o ROTEIRO é nosso (regra 3 do CLAUDE.md): nunca traduzir o vídeo achado.

  python3 -m viitu.radar_bichos            # busca, guarda a foto do dia e mostra os 12 melhores
  python3 -m viitu.radar_bichos --sem-rede # refaz a conta com a última foto
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import statistics

from viitu import youtube_api as yt

PASTA = yt.RAIZ / "dados" / "canal_novo"
FOTOS = PASTA / "radar"

# bicho: (padrão em inglês e português, cabe no quintal da vó?)
BICHOS = {
    "cachorro": (r"\bdogs?\b|\bpupp(y|ies)\b|cachorr|\bc[ãa]o\b|\bc[ãa]es\b|filhotes 🐶|caramelo|\bcadela", 1),
    "gato": (r"\bcats?\b|\bkittens?\b|\bgat[oa]s?\b|gatinh", 1),
    "galinha": (r"\bhens?\b|\bchickens?\b|\bchicks?\b|\brooster|galinh|pintinh|\bgalo\b|chocadeira", 1),
    "pato": (r"\bducks?\b|ducklings?|\bpat[oa]s?\b|patinh", 1),
    "coelho": (r"\brabbits?\b|\bbunn(y|ies)\b|coelh", 1),
    "hamster": (r"hamster", 1), "porquinho-da-índia": (r"guinea pig|porquinho-da-|porquinho da índia", 1),
    "periquito/papagaio": (r"parakeet|budgie|parrot|cockatiel|periquit|papagai|calopsit", 1),
    "peixe": (r"\bbetta|goldfish|\bfish\b|aquarium|peixe|aqu[áa]rio", 1),
    "tartaruga/jabuti": (r"turtle|tortoise|tartarug|jabuti|c[áa]gado", 1), "cabra": (r"\bgoats?\b|\bcabras?\b|bode\b", 1),
    "abelha": (r"\bbees?\b|beehive|honey|abelh|\bmel\b", 1), "gambá/guaxinim": (r"raccoon|possum|opossum|gamb[áa]|guaxinim", 1),
    "lagartixa/lagarto": (r"gecko|bearded dragon|iguana|lagartix|lagarto", 1), "cobra": (r"\bsnakes?\b|\bcobra", 1),
    "pombo/passarinho": (r"pigeon|sparrow|bird feeder|\bbirds?\b|pombo|passarinh|beija-flor|hummingbird", 1),
    "vaca/cavalo/porco": (r"\bcows?\b|\bhorses?\b|\bpigs?\b|cattle|\bvacas?\b|cavalo|\bporcos?\b", 1),
    "formiga/inseto": (r"\bants?\b|caterpillar|mosquito|cockroach|formig|lagarta\b|barata|mosquit|borbolet", 1),
    "furão/chinchila/ouriço": (r"ferret|chinchilla|hedgehog|fur[ãa]o|chinchil|ouri[çc]o", 0), "axolote": (r"axolotl|axolote", 0),
    "bicho selvagem": (r"gorilla|kangaroo|koala|otter|capybara|platypus|tiger|elephant|sugar glider|gorila|canguru|lontra|capivara|tigre|elefante|coala", 0),
    "humano de estimação": (r"\bhuman\b|humano", 0), "churrasqueira": (r"\bgrill|smoker|\bbbq|churrasqueir", 0),
    "casa/obra": (r"washing machine|balcony|varanda|telhado|escada|geladeira|m[áa]quina de lavar", 0),
}
# ideia do vídeo (o que faz dois títulos serem o MESMO tema)
IDEIAS = {
    "água": r"water|bebe|[áa]gua|bebedouro", "comida": r"\bfood\b|feed|\bmilk\b|carrot|comida|ra[çc][ãa]o|leite|cenoura|\bosso",
    "banheiro": r"litter|toilet|pee|poop|xixi|coc[ôo]|areia|banheiro", "banho": r"bath|bathing|banho",
    "filhote": r"bab(y|ies)|kitten|pupp|chicks?\b|newborn|litter of|filhote|ninhada|beb[êe]", "casa/gaiola": r"cage|hutch|house|home|crate|\bbox\b|bowl|tank|pen\b|casa|casinha|gaiola|caixa|pote|potinho|aqu[áa]rio",
    "poleiro": r"perch|poleiro", "medo/fogos": r"firework|thunder|fogos|trov[ãa]o|ano novo", "cama/chão": r"\bbed\b|hay|gravel|bedding|cama|caminha|feno|pedrinh|ch[ãa]o",
    "luz/calor": r"lamp|light|heat|temperature|l[âa]mpada|calor|\bluz", "ovo/choco": r"\beggs?\b|hen thinks|hatch|\bovos?\b|chocou", "fuga/rua": r"escape|outside|window|balcony|\brua\b|janela|fug",
    "barulho/latido": r"bark|meow|noise|late\b|latid|mia\b", "olho/troca de pele": r"\beyes?\b|shed|olhos?\b|pele", "arranhar/roer": r"scratch|chew|bites?\b|arranh|r[óo]i\b|roer",
    "sozinho/amigo": r"alone|lonely|friend|sozinh|colado|perto do seu", "varal/porta": r"\bdoor\b|porta\b", "respiro/ar": r"\bvents?\b|respiro", "fazenda/criação": r"\bfarm\b|fazenda", "de estimação": r"never give|if your human|walk your human|de estima[çc][ãa]o", "rato/invasor": r"raccoon|keep .* out|thief|gamb[áa]|invas",
}


def marcas(txt: str, tabela: dict) -> set[str]:
    t = txt.lower()
    return {k for k, p in tabela.items() if re.search(p if isinstance(p, str) else p[0], t)}


def fotografar(maximo: int = 50) -> dict:
    canais = json.loads((PASTA / "fontes_tema.json").read_text(encoding="utf-8"))["canais"]
    foto = {"dia": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "canais": []}
    for c in canais:
        try:
            vs, pag = [], ""
            for _ in range(c.get("paginas", 1)):  # canal que posta muito precisa de mais de 50 vídeos
                r = yt._get("playlistItems", 1, part="contentDetails", playlistId="UU" + c["id"][2:], maxResults=maximo, **({"pageToken": pag} if pag else {}))
                vs += yt._get("videos", 1, part="snippet,statistics,contentDetails", id=",".join(i["contentDetails"]["videoId"] for i in r["items"]))["items"]
                pag = r.get("nextPageToken", "")
                if not pag: break
        except Exception as e:  # canal apagado/fora do ar não derruba o radar, mas aparece no resultado
            foto["canais"].append({**c, "erro": str(e)[:120], "videos": []}); continue
        foto["canais"].append({**c, "videos": [[v["id"], v["snippet"]["title"], v["snippet"]["publishedAt"], int(v["statistics"].get("viewCount", 0)),
                                                yt.duracao_segundos(v["contentDetails"].get("duration", ""))] for v in vs]})
    FOTOS.mkdir(exist_ok=True)
    (FOTOS / f"{foto['dia'][:10]}.json").write_text(json.dumps(foto, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return foto


def analisar(foto: dict, dias: int = 35) -> list[dict]:
    agora = dt.datetime.fromisoformat(foto["dia"])
    idade = lambda d: (agora - dt.datetime.fromisoformat(d.replace("Z", "+00:00"))).total_seconds() / 86400
    fora, aqui = [], []
    for c in foto["canais"]:
        rec = [v for v in c["videos"] if idade(v[2]) <= 60]
        med = statistics.median([v[3] for v in rec if idade(v[2]) >= 2] or [1]) or 1
        for i, t, d, vis, s in c["videos"]:
            x = dict(id=i, titulo=t, canal=c["nome"], idade=round(idade(d), 1), views=vis, seg=s, vezes=round(vis / med, 1), bicho=marcas(t, BICHOS), ideia=marcas(t, IDEIAS))
            (fora if c["papel"] == "fonte" else aqui).append(x)
    mesmo = lambda a, b: bool(a["bicho"] & b["bicho"]) and bool(a["ideia"] & b["ideia"])
    saida = []
    for x in fora:
        if not (1 <= x["idade"] <= dias and x["bicho"] and x["views"] >= 100_000): continue
        pt = sorted([b for b in aqui if mesmo(x, b)], key=lambda b: -b["views"])
        parente = [] if pt or x["ideia"] else sorted([b for b in aqui if b["bicho"] & x["bicho"]], key=lambda b: -b["views"])[:2]
        outros = [o for o in fora if o["canal"] != x["canal"] and mesmo(x, o)]
        cabe = max(BICHOS[b][1] for b in x["bicho"])
        melhor = pt[0]["views"] if pt else 0
        vaga = 25 if not pt else 18 if melhor < 300_000 else 8 if melhor < 1_500_000 else 0
        nota = min(35, max(0, 35 * (math.log10(x["views"]) - 5) / 2)) + min(15, 5 * math.log2(max(1, x["vezes"]))) + min(10, 5 * len({o["canal"] for o in outros})) + vaga + 15 * cabe - (8 if x["seg"] < 50 else 0)
        saida.append({**x, "nota": round(nota), "pt": pt[:3], "parente": parente, "outros": sorted({o["canal"] for o in outros}), "cabe": cabe, "vaga": "livre (pelo título: conferir)" if not pt else "fraco aqui" if melhor < 300_000 else "já feito" if melhor < 1_500_000 else "já estourou aqui"})
    # no máximo 3 por canal: um canal de vídeo curtinho não pode tomar a lista inteira
    final, por = [], {}
    for x in sorted(saida, key=lambda x: -x["nota"]):
        por[x["canal"]] = por.get(x["canal"], 0) + 1
        if por[x["canal"]] <= 3: final.append(x)
    return final


def main() -> None:
    a = argparse.ArgumentParser(); a.add_argument("--sem-rede", action="store_true"); a.add_argument("--top", type=int, default=12); a.add_argument("--dias", type=int, default=35)
    o = a.parse_args()
    foto = json.loads(sorted(FOTOS.glob("*.json"))[-1].read_text(encoding="utf-8")) if o.sem_rede else fotografar()
    for c in foto["canais"]:
        if c.get("erro"): print(f"⚠️ {c['nome']}: {c['erro']}")
    r = analisar(foto, o.dias)
    print(f"Radar {foto['dia'][:16]} · {len(foto['canais'])} canais · {sum(len(c['videos']) for c in foto['canais'])} vídeos · {len(r)} candidatos · {yt.cota_usada} unidades")
    for x in r[:o.top]:
        print(f"\n{x['nota']:3d} | {x['vaga']} | {'/'.join(sorted(x['bicho']))} · {'/'.join(sorted(x['ideia'])) or 'ideia nova'}\n    {x['titulo']} — {x['canal']}, {x['views']/1e6:.2f} mi em {x['idade']:.0f} dias ({x['vezes']}x o normal dele, vídeo de {x['seg']} s) https://youtube.com/shorts/{x['id']}")
        for b in x["pt"]: print(f"      aqui: {b['titulo'][:70]} — {b['canal']}, {b['views']/1e6:.2f} mi, há {b['idade']:.0f} dias")
        for b in x["parente"]: print(f"      aqui, mesmo bicho (é o mesmo tema?): {b['titulo'][:60]} — {b['canal']}, {b['views']/1e6:.2f} mi")
        if x["outros"]: print("      também fizeram lá fora:", ", ".join(x["outros"]))


if __name__ == "__main__":
    main()
