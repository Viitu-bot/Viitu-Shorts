"""VERIFICADOR DO ROTEIRO EM ESCADA (dono 01/12, vd026: "não parece bem escrito… 'ele tenta, levanta e trava' é encher linguiça").

Barra, ANTES de o roteiro ir ao dono, o que quebra o ritmo do canal: enchimento (narrar o que a imagem já mostra,
repetição, muletas), frase comprida, resposta do gancho cedo demais, "Mas" que não vem colado na resposta, e escada sem
pergunta aberta (o espectador já entendeu tudo e pula). Calibrado no vd018 Stuka (viral), vd004 e vd025.

O roteiro.md precisa de duas seções (vd026 em diante):
  ## ✅ TEXTO FINAL PARA A VOZ …   (cada LINHA = 1 batida/degrau)
  ## Mapa do espectador            (tabela: uma linha por batida do texto)
     | # | Batida (resumo) | O espectador fica sabendo | Pergunta que fica aberta | Tipo | Liga com a anterior porque |
     Tipo = GANCHO · APOSTA (mito/risco que aumenta a aposta) · RESPOSTA · MAS · PAYOFF · TWIST · CTA (pode juntar: MAS/PAYOFF)

Uso: python3 -m viitu.roteiro_lint <projeto|arquivo.md> [--sem-mapa]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VEL = 3.15                    # palavras/s da voz Otto depois do auto-cut (medido: vd025 3,15; vd026 3,23)
STOP = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pra para com sem e ou mas que se é foi ser
ele ela eles elas isso esse essa esta este aí já só mais muito todo toda você te me eu nem não sim ao à pelo pela quem
como quando onde porque pro pros""".split())
MULETAS = ["olha só", "pois é", "ou seja", "basicamente", "na verdade", "é o seguinte", "vamos lá", "né?", "tipo assim",
           "meio que", "digamos", "até tenta", "ele até", "sabe?", "veja bem", "então tá"]
ERROS_PT = {r"\btodo músculo\b": "«todo músculo» não existe: é «musculoso» / «cheio de músculo»",
            r"\bcurto e todo\b": "«curto e todo …» — concordância/estrutura errada"}   # cresce a cada erro de português achado pelo dono
GATILHOS_MAS = ("mas ", "só que ", "porém", "acontece que", "e o pior", "e o mais")


def _voz(md: str) -> list[str]:
    m = re.search(r"##[^\n]*TEXTO FINAL PARA A VOZ[^\n]*\n(.*?)(?=\n##|\Z)", md, re.S)
    if not m:
        return []
    return [l.strip() for l in m.group(1).split("\n") if l.strip() and not l.strip().startswith(("(", "#", "|", ">", "-", "*"))]


def _palavras(s: str) -> list[str]:
    return re.findall(r"[\wÀ-ÿ]+", s.lower())


def _frases(linhas: list[str]) -> list[str]:
    out = []
    for l in linhas:
        out += [x.strip() for x in re.split(r"(?<=[.?!…])\s+", l) if x.strip()]
    return out


def _mapa(md: str) -> list[list[str]] | None:
    m = re.search(r"##\s*Mapa do espectador[^\n]*\n(.*?)(?=\n##|\Z)", md, re.S)
    if not m:
        return None
    rows = []
    for l in m.group(1).split("\n"):
        l = l.strip()
        if not l.startswith("|") or set(l.replace("|", "").strip()) <= set("-: "):
            continue
        cel = [c.strip() for c in l.strip("|").split("|")]
        if cel and cel[0].lower() in ("#", "n", "nº"):
            continue
        rows.append(cel)
    return rows


def checar(arq: Path, exigir_mapa: bool = True) -> tuple[list[str], list[str], dict]:
    md = arq.read_text(encoding="utf-8")
    linhas = _voz(md)
    err: list[str] = []
    av: list[str] = []
    if not linhas:
        return ["ROTEIRO: seção 'TEXTO FINAL PARA A VOZ' vazia ou ausente."], [], {}
    frases = _frases(linhas)
    por_linha = [len(_palavras(l)) for l in linhas]
    total = sum(por_linha)
    dur = total / VEL
    info = {"palavras": total, "segundos": round(dur, 1), "linhas": len(linhas)}

    # 1) tamanho / ritmo (alvo ~20 s, máx. 25 s — BÍBLIA §0e)
    # Teste de formatos (dono 15/12, dados/experimentos.md): F4 explicação longa = 45–60 s (~140–190 palavras)
    f4 = bool(re.search(r"Formato do teste:\s*\**\s*F4", md))
    # Formatos d'A Vida (dono 20/12, analises_concorrencia/2026-12-20_avida_formatos.md): F5 processo, F6 top 3,
    # F7 achado temático = 60–90 s (~185–285 palavras); loop e CTA-ponte continuam.
    f567 = re.search(r"Formato do teste:\s*\**\s*(F[567])", md)
    if f567:
        fx = f567.group(1)
        if total > 285 or dur > 90:
            err.append(f"TAMANHO ({fx}): {total} palavras ≈ {dur:.1f} s — passa de 90 s. Cortar informação.")
        elif total < 185:
            err.append(f"TAMANHO ({fx}): {total} palavras ≈ {dur:.1f} s — curto para {fx} (60–90 s, mín. 185).")
    elif f4:
        if total > 190 or dur > 60:
            err.append(f"TAMANHO (F4): {total} palavras ≈ {dur:.1f} s — passa de 60 s. Cortar informação.")
        elif total < 130:
            err.append(f"TAMANHO (F4): {total} palavras ≈ {dur:.1f} s — curto para F4 (45–60 s, mín. 130).")
    elif total > 75 or dur > 24.5:
        err.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s — passa do máximo (≤ 75 palavras / 25 s). Cortar informação, nunca acelerar.")
    elif total < 48:
        err.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s — curto demais para a escada (mín. 48).")
    elif not 56 <= total <= 70:
        av.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s (alvo 56–70).")

    # 2) gancho curto
    n_gancho = len(_palavras(frases[0]))
    if n_gancho > 10:
        err.append(f"GANCHO: {n_gancho} palavras na 1ª frase (máx. 10 = até ~3 s).")

    # 2b) gancho: nos roteiros de referência (vd018, vd004, vd016, vd017) é AFIRMAÇÃO/imperativo, nunca pergunta (edicao/molde_roteiro.md)
    if re.match(r"(por que|porque|como|o que|qual|quem|será)\b", frases[0].lower()):
        av.append("GANCHO EM PERGUNTA: os 4 roteiros de referência abrem com AFIRMAÇÃO/imperativo e fecham num conectivo que o gancho "
                  "completa; a pergunta buscada vai no TÍTULO (edicao/molde_roteiro.md).")
    elif _palavras(frases[-1])[-1] not in ("que", "porque", "quando", "e", "se", "pra", "para", "mas", "antes", "como", "de", "sabia"):
        av.append("LOOP: o gancho é afirmação; o fim devia terminar num CONECTIVO (…que / …porque / …quando) que ele completa.")
    # 2c) erros de português já cometidos
    for pad, msg in ERROS_PT.items():
        if re.search(pad, " ".join(linhas).lower()):
            err.append(f"PORTUGUÊS: {msg}.")

    # 3) frases longas
    for f in frases:
        n = len(_palavras(f))
        if n > 16:
            err.append(f"FRASE LONGA ({n} palavras): «{f[:60]}…» — quebrar em duas batidas.")

    # 4) repetição (mesma palavra de conteúdo a ≤ 4 palavras de distância)
    for f in frases:
        w = _palavras(f)
        for i, a in enumerate(w):
            if a in STOP or len(a) < 3:
                continue
            if a in w[i + 1:i + 5]:
                err.append(f"REPETIÇÃO: «{a}» repetida em «{f[:60]}» — é enchimento (a imagem já mostra).")
                break

    # 5) clássico "ele tenta, levanta, e trava": cláusulas de 1–2 palavras empilhadas (narração de imagem)
    for k, f in enumerate(frases):
        if re.search(r"comenta|inscri|sinaliza", f.lower()) or k == len(frases) - 1:
            continue
        clausulas = [c for c in re.split(r"[,:;…—]", f) if _palavras(c)]
        curtas = [c.strip() for c in clausulas if len(_palavras(c)) <= 2]
        if len(curtas) >= 2:
            err.append(f"ENCHIMENTO: cláusulas curtas empilhadas {curtas} em «{f[:60]}» — narrar o que a imagem já mostra "
                       "gasta tempo; cada cláusula tem que trazer fato novo.")

    # 6) muletas
    baixo = " ".join(linhas).lower()
    for mu in MULETAS:
        if mu in baixo:
            err.append(f"MULETA: «{mu}» — cortar.")
    if re.search(r"\btipo [a-zçãõé]+", baixo):
        av.append("COMPARAÇÃO COM «tipo …»: no vd018 o «tipo estilingue» entre a resposta e o «Mas» coincidiu com a queda de retenção "
                  "(108%→100%). Só fica se for curta E a imagem for forte.")

    # 7) escada: 1º "Mas" no meio do texto e COLADO (começa a batida)
    pos, acum = None, 0
    for i, l in enumerate(linhas):
        for fr in _frases([l]):
            if pos is None and fr.lower().startswith(GATILHOS_MAS):
                pos = (acum / total, i)
            acum += len(_palavras(fr))
    if pos is None:
        err.append("ESCADA: não achei a virada («Mas…», «Só que…», «E o pior…») começando uma frase.")
    else:
        p, _ = pos
        if p < 0.40:
            err.append(f"ESCADA: a virada («Mas…») começa em {p:.0%} do texto — cedo demais (mín. 40%); falta degrau antes dela.")
        elif p > 0.85:
            err.append(f"ESCADA: a virada começa em {p:.0%} do texto — tarde demais (máx. 85%).")
        info["mas_em"] = f"{p:.0%}"

    # 8) loop: última frase suspensa
    if linhas[-1].rstrip().endswith("."):
        err.append("LOOP: o texto termina em ponto final; tem que fechar suspenso (…porque…, …que).")

    # 8b) emenda do loop: o fim NÃO pode repetir o começo (dono 01/12, vd026 v2: "porque o porco não consegue" + "Por que o porco não consegue")
    cauda, cabeca = _palavras(frases[-1])[-6:], _palavras(frases[0])[:9]
    pares = {(cabeca[i], cabeca[i + 1]) for i in range(len(cabeca) - 1)}
    rep = [f"{cauda[i]} {cauda[i + 1]}" for i in range(len(cauda) - 1) if (cauda[i], cauda[i + 1]) in pares]
    if rep:
        err.append(f"LOOP: o fim e o começo repetem «{rep[0]}» — na emenda do loop vira a mesma frase duas vezes. "
                   "O fim tem que ser um LEAD-IN do gancho (ex.: «…e me diz nos comentários…» → «Por que…?»), não um eco dele.")

    # 8c) frase de boteco e quem recebe (dono 24/12, vd062+) — só avisa
    n_vd = re.search(r"vd(\d{3})", str(arq))
    if n_vd and int(n_vd.group(1)) >= 62:
        boteco = re.search(r"Frase de boteco:\**\s*[\"“«](.+?)[\"”»]", md, re.I)
        if not boteco:
            av.append('BOTECO: falta a linha `Frase de boteco: "…"` (a comparação que a pessoa repetiria).')
        elif " ".join(_palavras(boteco.group(1))) not in " ".join(_palavras(" ".join(linhas))):
            av.append("BOTECO: a frase de boteco anotada não está no texto da voz.")
        if not re.search(r"Quem recebe:\**[^\S\n]*\S", md, re.I):
            av.append("QUEM RECEBE: falta a linha `Quem recebe: …` (para quem a pessoa manda o vídeo, e por quê).")

    # 9) mapa do espectador (obrigatório do vd026 em diante)
    mapa = _mapa(md)
    if mapa is None:
        (err if exigir_mapa else av).append("MAPA DO ESPECTADOR ausente: tabela '## Mapa do espectador' (uma linha por batida, "
                                            "com a pergunta que fica aberta e o tipo).")
    else:
        if len(mapa) != len(linhas):
            err.append(f"MAPA: {len(mapa)} linhas na tabela ≠ {len(linhas)} batidas no texto (uma linha de tabela por linha de texto).")
        else:
            ini, tipos = [], []
            a = 0
            for k, n in enumerate(por_linha):
                ini.append(a / total); a += n
                tipos.append((mapa[k][4] if len(mapa[k]) > 4 else "").upper())
            for k, c in enumerate(mapa[:-1]):
                aberta = (c[3] if len(c) > 3 else "").strip().lower()
                if aberta in ("", "—", "-", "–", "nenhuma", "nada"):
                    err.append(f"MAPA batida {k + 1}: NENHUMA pergunta aberta depois dela — o espectador já entendeu tudo e pode pular. "
                               "Cada batida responde uma coisa e abre a próxima.")
            # FIO CONDUTOR (dono 01/12, vd026 v2: "o texto não tem nexo"): toda batida diz POR QUE decorre da anterior
            for k in range(1, len(mapa)):
                liga = (mapa[k][5] if len(mapa[k]) > 5 else "").strip().lower()
                if liga in ("", "—", "-", "–", "nenhuma", "nada"):
                    err.append(f"MAPA batida {k + 1}: sem «Liga com a anterior porque…» — se não dá para explicar por que ela decorre da "
                               "anterior (e daí? então?), ela não tem nexo: cortar ou trocar.")
            idx = lambda t: [k for k, x in enumerate(tipos) if t in x]
            if not tipos or "GANCHO" not in tipos[0]:
                err.append("MAPA: a 1ª batida tem que ser do tipo GANCHO.")
            if "CTA" not in tipos[-1]:
                err.append("MAPA: a última batida tem que ser do tipo CTA.")
            r, m_, p_ = idx("RESPOSTA"), idx("MAS"), idx("PAYOFF")
            if not r or not m_ or not p_:
                err.append("MAPA: faltam tipos RESPOSTA, MAS e PAYOFF (a escada precisa de resposta → virada → payoff).")
            else:
                if ini[r[0]] < 0.25:
                    err.append(f"MAPA: a 1ª RESPOSTA começa em {ini[r[0]]:.0%} do texto — cedo demais (mín. 25%): o espectador "
                               "entende o porquê e pula. Antes dela vem aposta/mito/tentativa que mantenha o gancho aberto.")
                if ini[p_[0]] < 0.40:      # calibrado no vd018 Stuka (payoff a 43%)
                    err.append(f"MAPA: o PAYOFF começa em {ini[p_[0]]:.0%} do texto — cedo demais (mín. 40%).")
                if m_[0] - r[-1] > 1:
                    err.append(f"MAPA: entre a última RESPOSTA (batida {r[-1] + 1}) e o MAS (batida {m_[0] + 1}) há "
                               f"{m_[0] - r[-1] - 1} batida(s) de enchimento — o «Mas» vem COLADO na resposta (§0d).")
                if m_[0] < r[0]:
                    err.append("MAPA: o MAS vem antes de qualquer RESPOSTA.")
    return err, av, info


def calibrar() -> int:
    """Teste fixo: o roteiro viral TEM que passar e cada roteiro ruim conhecido TEM que ser barrado pelo motivo certo."""
    import json
    falhas = 0
    for fx in json.loads((RAIZ / "edicao" / "fixtures_roteiro" / "fixtures.json").read_text(encoding="utf-8")):
        err, av, _ = checar(RAIZ / fx["arquivo"], exigir_mapa=fx.get("mapa", False))
        txt = " | ".join(err)
        ok = (not err) if fx["esperado"] == "ok" else all(k in txt for k in fx["esperado"])
        falhas += 0 if ok else 1
        print(("✅" if ok else "❌"), fx["arquivo"], "—", fx["nota"], "" if ok else f"(erros: {txt[:200] or 'nenhum'})")
    return falhas


def main() -> None:
    if "--calibrar" in sys.argv:
        sys.exit(1 if calibrar() else 0)
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        print(__doc__)
        sys.exit(2)
    arq = Path(a[0])
    if not arq.exists():
        arq = RAIZ / "projetos" / a[0] / "roteiro.md"
    erros, avisos, info = checar(arq, exigir_mapa="--sem-mapa" not in sys.argv)
    print(f"ROTEIRO {arq.parent.name}: {info.get('palavras', '?')} palavras ≈ {info.get('segundos', '?')} s · "
          f"{info.get('linhas', '?')} batidas · virada em {info.get('mas_em', '?')}")
    for e in erros:
        print("  ❌", e)
    for w in avisos:
        print("  ⚠️", w)
    if not erros:
        print("  ✅ roteiro passa no verificador (ainda falta o OLHO: ler em voz alta e cortar o que não for fato novo)")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
