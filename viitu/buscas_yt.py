"""O QUE O BRASIL DIGITA NA BUSCA DO YOUTUBE (dono 01/12).

Pedido do dono: "pesquisar o que está em alta para saber o que as pessoas estão pesquisando… a palavra avião sendo a mais
buscada e as pessoas encontrando o meu vídeo… quero que tenha esse viés na procura do tema". No vd018 o termo "avião"
trouxe 16,5% da busca do vídeo (print do Studio).

Fonte: o AUTOCOMPLETAR da busca do YouTube no Brasil (hl=pt, gl=BR) — são as buscas mais feitas que começam com aquele
texto, em ordem (1ª = mais buscada). Não dá volume em números (isso só o vidIQ/Studio), mas mostra O QUE é buscado e se a
pergunta de curiosidade existe ("por que o avião…", "como funciona o…").

Uso:
  python3 -m viitu.buscas_yt                      # radar: curiosidades mais buscadas agora (prefixos × letras)
  python3 -m viitu.buscas_yt avião navio "marcha do carro"   # nota de busca de cada assunto (0–100) + as buscas reais
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request

URL = "https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&hl=pt&gl=BR&q="
PREFIXOS = ["por que o", "por que a", "por que os", "como funciona o", "como funciona a", "o que acontece se",
            "como é feito", "por que não", "qual o maior", "como o"]
CURIOSIDADE = ("por que", "porque", "como funciona", "como é", "o que acontece", "qual", "como faz", "como o", "como a")


def sugestoes(q: str) -> list[str]:
    try:
        txt = urllib.request.urlopen(URL + urllib.parse.quote(q), timeout=15).read().decode("latin-1")
        dados = json.loads(txt[txt.index("(") + 1: txt.rindex(")")])
        return [s[0] for s in dados[1]]
    except Exception:
        return []


def nota_assunto(assunto: str) -> tuple[int, list[str]]:
    """0–100: o assunto sozinho é buscado (autocompleta) + existe pergunta de curiosidade sobre ele + quantas variações."""
    puras = sugestoes(assunto)
    perg = []
    for p in ("por que o", "por que a", "como funciona o", "como funciona a", "o que acontece se o"):
        perg += [s for s in sugestoes(f"{p} {assunto}") if assunto.split()[0].lower() in s.lower()]
        time.sleep(0.15)
    nota = 0
    if puras:
        nota += 40 if puras[0].lower().startswith(assunto.lower()) else 20
        nota += min(20, 2 * len(puras))
    nota += min(40, 8 * len(set(perg)))
    return nota, (puras[:5] + list(dict.fromkeys(perg))[:5])


def radar(letras: str = "abcdefghijlmnoprstv") -> list[tuple[str, int]]:
    """Curiosidades mais buscadas agora: cada prefixo + cada letra; posição 1 vale 10 pontos, a 10ª vale 1."""
    pts: dict[str, int] = {}
    for p in PREFIXOS:
        for l in [""] + list(letras):
            for i, s in enumerate(sugestoes(f"{p} {l}".strip())):
                if s.startswith(CURIOSIDADE):
                    pts[s] = pts.get(s, 0) + (10 - i)
            time.sleep(0.1)
    return sorted(pts.items(), key=lambda x: -x[1])


def main() -> None:
    a = sys.argv[1:]
    if a:
        for assunto in a:
            n, ex = nota_assunto(assunto)
            print(f"{n:3d}/100  {assunto:28s} · " + " | ".join(ex))
        return
    print("CURIOSIDADES MAIS BUSCADAS NO YOUTUBE BR AGORA (autocompletar; separar objeto/máquina/profissão e ignorar fofoca):")
    for s, p in radar()[:80]:
        print(f"  {p:3d}  {s}")


if __name__ == "__main__":
    main()
