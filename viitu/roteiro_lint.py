"""VERIFICADOR DO ROTEIRO EM ESCADA (dono 01/12, vd026: "não parece bem escrito… 'ele tenta, levanta e trava' é encher linguiça").

Barra, ANTES de o roteiro ir ao dono, o que quebra o ritmo do canal: enchimento (narrar o que a imagem já mostra,
repetição, muletas), frase comprida, resposta do gancho cedo demais, "Mas" que não vem colado na resposta, e escada sem
pergunta aberta (o espectador já entendeu tudo e pula). Calibrado no vd018 Stuka (viral), vd004 e vd025.

O roteiro.md precisa de duas seções (vd026 em diante):
  ## ✅ TEXTO FINAL PARA A VOZ …   (cada LINHA = 1 batida/degrau)
  ## Mapa do espectador            (tabela: uma linha por batida do texto)
     | # | Batida (resumo) | O espectador fica sabendo | Pergunta que fica aberta | Tipo | Liga com a anterior porque |
     Tipo = GANCHO · APOSTA (mito/risco que aumenta a aposta) · RESPOSTA · MAS · PAYOFF · TWIST · CTA (pode juntar: MAS/PAYOFF)

ESTRUTURA (dono 09/12, vd040: "que cidade proibida, que pedra, por que levaram uma pedra?" — /conselho 09/12, `edicao/estrutura_roteiro.md`):
a partir do vd040 o roteiro.md ganha mais 3 partes e o verificador barra DÍVIDA DE CONTEXTO, falta de PROPÓSITO e LIVRO-CAIXA aberto:
  ## Entidades               | Coisa | 1ª menção (batida) | Identidade (batida) | Na tela? |   (todo nome próprio do texto precisa estar aqui,
                              com a identidade dada na mesma batida ou na seguinte, e a coisa na tela)
  Propósito: <quem quer o quê, pra quê> · chave: palavra1, palavra2     (uma chave aparece no texto até 40%)
  ## Livro-caixa de dúvidas  | # | Abre | Fecha | Abertas depois |   (ids D1, D2…; «L1 (loop)» = a dúvida do loop; ≤ 2 abertas juntas;
                              a promessa D1 fecha no PAYOFF ou depois; no fim só o loop fica aberto)

Uso: python3 -m viitu.roteiro_lint <projeto|arquivo.md> [--sem-mapa] [--sem-estrutura]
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
GATILHOS_MAS = ("mas ", "só que ", "porém", "acontece que", "e o pior", "e o mais", "o problema é", "o problema:")   # "o problema é que" (dono 09/12, vd040: variar o «Mas tem um porém»)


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


def _mapa(md: str, titulo: str = "Mapa do espectador") -> list[list[str]] | None:
    m = re.search(r"##\s*" + titulo + r"[^\n]*\n(.*?)(?=\n##|\Z)", md, re.S)
    if not m:
        return None
    rows = []
    for l in m.group(1).split("\n"):
        l = l.strip()
        if not l.startswith("|") or set(l.replace("|", "").strip()) <= set("-: "):
            continue
        cel = [c.strip() for c in l.strip("|").split("|")]
        if cel and cel[0].lower() in ("#", "n", "nº", "coisa"):
            continue
        rows.append(cel)
    return rows


def _num_projeto(arq: Path) -> int:
    m = re.match(r"vd(\d+)", arq.parent.name)
    return int(m.group(1)) if m else 0


def _entidades_no_texto(frases: list[str]) -> list[str]:
    """Nomes próprios (palavras com maiúscula no MEIO da frase; seguidas viram um nome só: «Cidade Proibida»)."""
    out = []
    for f in frases:
        toks = re.findall(r"[\wÀ-ÿ]+|[^\w\s]", f)
        atual = []
        for i, t in enumerate(toks):
            if i > 0 and t[:1].isupper() and len(t) > 2 and not t.isupper():
                atual.append(t)
            else:
                if atual:
                    out.append(" ".join(atual)); atual = []
        if atual:
            out.append(" ".join(atual))
    return out


def _ids(txt: str) -> list[str]:
    return re.findall(r"[A-Z]\d+", txt.upper())


def checar_estrutura(md: str, linhas: list[str], frases: list[str], por_linha: list[int], total: int,
                     tipos: list[str]) -> tuple[list[str], list[str]]:
    """Dívida de CONTEXTO, PROPÓSITO e LIVRO-CAIXA (edicao/estrutura_roteiro.md)."""
    err: list[str] = []
    av: list[str] = []
    # A) ENTIDADES: todo nome próprio tem identidade em ≤ 1 batida e está na tela
    ent = _mapa(md, "Entidades")
    if ent is None:
        err.append("ENTIDADES ausente: tabela '## Entidades' (| Coisa | 1ª menção | Identidade | Na tela? |). Toda coisa/nome que o espectador "
                   "pode não conhecer precisa de identidade em até 1 batida (dívida de contexto, vd040).")
        ent = []
    nomes = [e[0].lower() for e in ent if e]
    for n in _entidades_no_texto(frases):
        if not any(n.lower() in x or x in n.lower() for x in nomes):
            err.append(f"CONTEXTO: «{n}» é nome próprio no texto e não está em '## Entidades' — o espectador não sabe o que é. "
                       "Dar identidade em ≤ 1 batida («o palácio do imperador, em Pequim») ou cortar o nome.")
    for e in ent:
        if len(e) < 4:
            err.append(f"ENTIDADES: linha incompleta «{' | '.join(e)}» (precisa de 4 colunas).")
            continue
        coisa, men, ide, tela = e[0], re.findall(r"\d+", e[1]), re.findall(r"\d+", e[2]), e[3].strip().lower()
        if not men or not ide:
            err.append(f"CONTEXTO: «{coisa}» sem batida de menção/identidade (use números das batidas).")
        elif int(ide[0]) - int(men[0]) > 1 or int(ide[0]) < int(men[0]) - 0:
            err.append(f"CONTEXTO: «{coisa}» citada na batida {men[0]} e só explicada na {ide[0]} — identidade tem que vir na mesma batida ou na seguinte.")
        if not tela.startswith("sim"):
            err.append(f"CONTEXTO: «{coisa}» não aparece na tela (regra da imagem literal) — mostrar (clipe/foto/3D) ou cortar o nome.")
    # B) PROPÓSITO
    m = re.search(r"Prop[óo]sito:?\*{0,2}\s*([^\n]+)", md)
    if not m:
        err.append("PROPÓSITO ausente: linha «Propósito: <quem quer o quê, pra quê> · chave: palavra, palavra» no roteiro.md — sem o 'pra quê' "
                   "confirmado com fonte, o espectador pergunta «por que fizeram isso?» e sai (vd040).")
    else:
        ch = re.search(r"chave:\s*([^\n]+)", m.group(1), re.I)
        chaves = [c.strip().lower() for c in re.split(r"[,;]", ch.group(1)) if c.strip()] if ch else []
        if not chaves:
            err.append("PROPÓSITO sem «chave:» — liste 1–3 palavras do texto que carregam o propósito.")
        else:
            lim, acum, ate40 = 0.40, 0, []
            for l in linhas:
                for w in _palavras(l):
                    if acum / total <= lim:
                        ate40.append(w)
                    acum += 1
            if not any(any(w.startswith(c[:5]) for w in ate40) for c in chaves):
                err.append(f"PROPÓSITO: nenhuma das chaves {chaves} aparece nos primeiros 40% do texto — o «pra quê» tem que ser dito até 40%.")
    # C) LIVRO-CAIXA
    lc = _mapa(md, "Livro-caixa de dúvidas")
    if lc is None:
        err.append("LIVRO-CAIXA ausente: tabela '## Livro-caixa de dúvidas' (| # | Abre | Fecha | Abertas depois |): cada batida abre/fecha dúvidas; "
                   "≤ 2 abertas juntas; só a do loop (L1) fica aberta no fim.")
        return err, av
    if len(lc) != len(linhas):
        err.append(f"LIVRO-CAIXA: {len(lc)} linhas ≠ {len(linhas)} batidas.")
        return err, av
    abertas: list[str] = []
    loop_ids: set[str] = set()
    promessa = None
    fechada_em: dict[str, int] = {}
    for k, c in enumerate(lc):
        abre = c[1] if len(c) > 1 else ""
        fecha = c[2] if len(c) > 2 else ""
        for i in _ids(fecha):
            if i not in abertas:
                err.append(f"LIVRO-CAIXA batida {k + 1}: fecha {i}, que não estava aberta.")
            else:
                abertas.remove(i); fechada_em[i] = k
        for i in _ids(abre):
            if re.search(i + r"\s*\(loop\)", abre, re.I):
                loop_ids.add(i)
            if promessa is None:
                promessa = i
            abertas.append(i)
        if len(abertas) > 2:
            err.append(f"LIVRO-CAIXA batida {k + 1}: {len(abertas)} dúvidas abertas juntas {abertas} — máximo 2 (o espectador perde o fio; vd040 tinha 5).")
    sobra = [i for i in abertas if i not in loop_ids]
    if sobra:
        err.append(f"LIVRO-CAIXA: dúvida(s) {sobra} abertas e nunca fechadas — só a do loop (marcada «(loop)») pode ficar aberta no fim.")
    if not loop_ids:
        av.append("LIVRO-CAIXA: nenhuma dúvida marcada «(loop)» — o fim deve deixar UMA aberta que o gancho completa.")
    if promessa:
        k = fechada_em.get(promessa)
        pay = [j for j, t in enumerate(tipos) if "PAYOFF" in t or "TWIST" in t]
        if k is None:
            err.append(f"LIVRO-CAIXA: a PROMESSA do gancho ({promessa}) nunca é fechada — o gancho prometeu e o vídeo não pagou.")
        elif pay and k < pay[0]:
            err.append(f"LIVRO-CAIXA: a promessa ({promessa}) fecha na batida {k + 1}, antes do PAYOFF (batida {pay[0] + 1}) — a maior dúvida fecha por último.")
    return err, av


def checar(arq: Path, exigir_mapa: bool = True, estrutura: bool | None = None) -> tuple[list[str], list[str], dict]:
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

    # 0) JÁ FIZEMOS? (dono 08/12: o vd038 repetiu o vd019) — compara com tudo que o canal já fez, menos este próprio projeto
    if arq.parent.parent.name == "projetos":
        from viitu import jafeito
        e0, a0 = jafeito.veredito(f"{md.splitlines()[0]} {linhas[0]}", ignorar=arq.parent.name.split("_")[0])
        err += e0
        av += a0

    # 1) tamanho / ritmo (alvo ~20 s, máx. 25 s — BÍBLIA §0e)
    if total > 75 or dur > 24.5:
        err.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s — passa do máximo (≤ 75 palavras / 25 s). Cortar informação, nunca acelerar.")
    elif total < 48:
        err.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s — curto demais para a escada (mín. 48).")
    elif not 51 <= total <= 66:
        av.append(f"TAMANHO: {total} palavras ≈ {dur:.1f} s (alvo 51–66 = 17–22 s, fase 2 de 11/12; teto 25 s).")

    # 2) gancho curto
    n_gancho = len(_palavras(frases[0]))
    if 8 < n_gancho <= 10:
        av.append(f"GANCHO: {n_gancho} palavras na 1ª frase — meta da fase 2 (11/12) é ≤ 8, com risco/absurdo/aposta e o objeto nomeado logo.")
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
            sem_cta = "SEM CTA" in md.upper()          # teste do dono 08/12 (vd039): o loop faz o fecho
            if _num_projeto(arq) >= 42:                # FASE 2 (dono 11/12): final sem pedido; a última batida é LOOP
                if "LOOP" not in tipos[-1] or "CTA" in tipos[-1]:
                    err.append("MAPA: fase 2 (11/12) — a última batida é do tipo LOOP (a história emendando no gancho), sem CTA falado.")
            elif "CTA" not in tipos[-1] and not (sem_cta and "LOOP" in tipos[-1]):
                err.append("MAPA: a última batida tem que ser do tipo CTA (ou LOOP, só com «SEM CTA» declarado no roteiro).")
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
    # 9b) FASE 2 (dono 11/12): final sem pedido falado; payoff até ~80%; sem apelo ao espectador nos últimos 30%
    if _num_projeto(arq) >= 42:
        cauda = " ".join(linhas)[int(len(" ".join(linhas)) * 0.70):].lower()
        ped = re.findall(r"\binscrev\w*|\bcomenta\w*|\bcomente\w*|\bcurt(?:a|e|am|ir)\b|\blike\b|\bsegue\b|\bsiga\b", cauda)
        if ped:
            err.append(f"FINAL COM PEDIDO: {sorted(set(ped))} nos últimos 30% — fase 2 (11/12): o final só continua a história e emenda no gancho.")
        if re.search(r"\bvocê\b|\bvoce\b", cauda):
            av.append("FINAL: «você» nos últimos 30% — a maior queda do canal (vd026, −41 pts) foi numa pergunta ao espectador; prefira continuar a história.")
    # 10) ESTRUTURA (dono 09/12): contexto, propósito, livro-caixa — obrigatório do vd040 em diante (ou quando a seção existir)
    if estrutura is None:
        estrutura = _num_projeto(arq) >= 40 or "## Livro-caixa" in md
    if estrutura:
        tp = []
        if mapa and len(mapa) == len(linhas):
            tp = [(r[4] if len(r) > 4 else "").upper() for r in mapa]
        e_e, a_e = checar_estrutura(md, linhas, frases, por_linha, total, tp)
        err += e_e
        av += a_e
    # NORMAS DO YOUTUBE (dono 06/12): o gancho não pode ser ato perigoso imitável contado como façanha
    from viitu import normas
    e_n, a_n = normas.checar(linhas[0], "gancho (1ª fala)")
    err += [f"NORMAS: {x}" for x in e_n]
    av += [f"NORMAS: {x}" for x in a_n]
    return err, av, info


def calibrar() -> int:
    """Teste fixo: o roteiro viral TEM que passar e cada roteiro ruim conhecido TEM que ser barrado pelo motivo certo."""
    import json
    falhas = 0
    for fx in json.loads((RAIZ / "edicao" / "fixtures_roteiro" / "fixtures.json").read_text(encoding="utf-8")):
        err, av, _ = checar(RAIZ / fx["arquivo"], exigir_mapa=fx.get("mapa", False), estrutura=fx.get("estrutura", False))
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
    erros, avisos, info = checar(arq, exigir_mapa="--sem-mapa" not in sys.argv,
                                 estrutura=False if "--sem-estrutura" in sys.argv else None)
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
