"""ESPECIALISTA EM NORMAS DO YOUTUBE (dono 06/12: "você me propor um título que infringe normas do YouTube pode ser
prejudicial pra mim").

Por que existe: vd024 "Pulou do caminhão a 80 km/h e caiu em pé" (26 views em 27 h, 92% do tempo de inscritos — o feed
quase não testou) e vd021 "Ele enfiou o dedo na serra ligada" (1 view em 3 h). Hipótese, ainda sem confirmação no Studio:
leitura de "ato perigoso imitável". Base oficial (support.google.com/youtube/answer/2801964 e /6345162):
  - É proibido o que INCENTIVA atividade perigosa com risco real de ferimento grave (desafios, pegadinhas, acrobacias).
  - Exceção EDSA (educativo/documental/científico): o contexto tem de estar NA IMAGEM OU NO ÁUDIO do vídeo; título ou
    descrição sozinhos não bastam. "Não tente em casa" sozinho NÃO é contexto: precisa explicar o risco/o preparo.
  - Menor de idade em situação de risco: proibido, sem exceção educativa.
  - Acrobacia em ambiente profissional e controlado pode ter anúncio pleno; amadora/descontrolada, anúncio limitado.

O que o filtro faz (título, gancho e texto da voz):
  ❌ barra  = ação + PARTE DO CORPO em risco contada como façanha, sem o porquê (mutilação imitável), ou menor em risco.
  ⚠️ façanha perigosa sem o porquê (pulou de, encostou em…): passa se for profissional em ambiente controlado. Reescrever pelo MECANISMO/SEGURANÇA ("A serra que freia em 5 ms quando toca na pele").
  ⚠️ alerta = palavra de risco forte sem o "porquê" — conferir que o vídeo explica o risco na voz/imagem.
Uso: python3 -m viitu.normas "<título ou texto>"   ·   python3 -m viitu.normas --projeto <p>   (kit + roteiro)
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _n(s: str) -> str:
    return unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()


# ação feita PELA pessoa (o que o espectador pode copiar)
ACAO = r"\b(pul(ou|a|ar)|enfi(ou|a|ar)|encost(ou|a|ar)|engol(iu|e|ir)|lamb(eu|e|er)|segur(ou|a|ar)|coloc(ou|a|ar) a mao|" \
       r"pos a mao|bot(ou|a) a mao|tocou|toca|pegou|subiu|escal(ou|a)|atravess(ou|a)|bebeu|comeu|cheir(ou|a)|desafi)"
# o que torna a ação perigosa
RISCO = r"\b(dedo|mao|maos|braco|olho|pele|cabeca|serra|faca|lamina|fogo|chama|choque|volts?|tomada|fio|trilho|trem|" \
        r"caminhao|carro andando|moto|predio|telhado|ponte|penhasco|\d+ ?(km/h|metros|m)\b|sem paraquedas|sem protecao|" \
        r"sem corda|veneno|acido|gasolina|explos)"
# parte do corpo em risco + ação = o mais grave (mutilação imitável: o vd021 "enfiou o dedo na serra" teve 1 view em 3 h)
CORPO = r"\b(dedo|dedos|mao|maos|braco|olho|olhos|pele|lingua|cabeca)\b"
MENOR = r"\b(crianca|criancas|bebe|menino|menina|garoto|garota|filho de \d|adolescente)\b"
CONTEXTO = r"\b(por que|porque|como|segredo|truque|fisica|sensor|freia|protege|seguranca|treinad|profission|equipamento|" \
           r"tecnica|explica|engenharia|feito pra|de proposito)\b"
CHOQUE = r"\b(morreu|morte|mutil|decep|arranc|sangue|esmag|perdeu o dedo)\b"
# ORDEM ao espectador pra fazer o ato perigoso ou tirar a proteção (dono 06/12: "você deve saber o que infringe") — é o
# "INCENTIVA" da norma (2801964). Só o imperativo ("solte", "pule", "tente"); "solta"/"pula" de 3ª pessoa contam a história.
IMPERA = r"\b(solte|soltem|tire|tirem|pule|pulem|tente|tentem|experimente|suba|subam|se jogue|faca isso|facam isso|desafio)\b"
PROTECAO = r"\b(gancho|ganchos|corda|cordas|cinto|capacete|protecao|trava|mosquetao|equipamento|freio)\b"


def checar(texto: str, onde: str = "título") -> tuple[list[str], list[str]]:
    t = _n(texto)
    err, avs = [], []
    acao, risco = re.search(ACAO, t), re.search(RISCO, t)
    tem_ctx = bool(re.search(CONTEXTO, t))
    if re.search(MENOR, t) and risco:
        err.append(f"{onde}: menor de idade + risco — proibido pelo YouTube, sem exceção educativa.")
    corpo = re.search(CORPO, t)
    if acao and risco and corpo and not tem_ctx:
        err.append(f"{onde}: «{acao.group(0)} … {risco.group(0)}» = pessoa fazendo ato perigoso imitável contado como "
                   f"façanha. Reescrever pelo MECANISMO ou pela SEGURANÇA (o porquê), não pelo feito.")
    elif acao and risco and not tem_ctx:
        avs.append(f"{onde}: façanha perigosa («{acao.group(0)} … {risco.group(0)}»). Passa se for PROFISSIONAL em "
                   f"ambiente controlado (vd018-like: paraquedista, eletricista); se for amador/imitável, reescrever pelo "
                   f"mecanismo. O vd024 (pulou do caminhão) travou em 26 views.")
    elif acao and risco:
        avs.append(f"{onde}: ato perigoso com explicação («{acao.group(0)} … {risco.group(0)}»). Conferir que o risco "
                   f"e o porquê aparecem NA VOZ/IMAGEM, não só no título.")
    imp = re.search(IMPERA, t)
    if imp and (risco or re.search(PROTECAO, t)):
        err.append(f"{onde}: «{imp.group(0)}» manda o espectador fazer o ato perigoso/tirar a proteção — é o que a norma "
                   f"proíbe (incentivar). Contar o que ACONTECE ou o PORQUÊ, nunca dar a ordem.")
    if re.search(CHOQUE, t):
        avs.append(f"{onde}: palavra de choque/ferimento («{re.search(CHOQUE, t).group(0)}») — evitar no título e na 1ª fala.")
    return err, avs


def checar_projeto(p: str) -> tuple[list[str], list[str]]:
    pasta = RAIZ / "projetos" / p
    err, avs = [], []
    kit = pasta / "kit_publicacao.txt"
    if kit.exists():
        m = re.search(r"^T[íi]tulo:\s*(.+)$", kit.read_text(encoding="utf-8"), re.M)
        if m:
            e, a = checar(m.group(1), "título"); err += e; avs += a
    rot = pasta / "roteiro.md"
    if rot.exists():
        from viitu.roteiro_lint import _voz
        linhas = _voz(rot.read_text(encoding="utf-8"))
        if linhas:
            e, a = checar(linhas[0], "gancho (1ª fala)"); err += e; avs += a
    return err, avs


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == "--projeto":
        err, avs = checar_projeto(sys.argv[2])
    else:
        err, avs = checar(" ".join(sys.argv[1:]))
    for a in avs:
        print("⚠️ ", a)
    for e in err:
        print("❌", e)
    if not err:
        print("✅ NORMAS DO YOUTUBE: nada barrado")
    raise SystemExit(1 if err else 0)


if __name__ == "__main__":
    main()
