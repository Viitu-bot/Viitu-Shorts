"""DIRETOR DE EDIÇÃO (dono 06/12: "falta uma direção de edição").

Olha o vídeo INTEIRO como o dono olhava quando editava, antes do render, e barra o que as travas soltas não pegam:
  1. VOZ      — fala corrida demais, frases emendadas (sem respiro no ponto), palavra engolida, começo da fala cortado
                ("as palavras saem rápidas em sequência ou faltando o começo").
  2. BALÕES   — cada balão (evento b0/b1/b2 da animação) nasce DENTRO da sua cena, com tempo de ser lido antes do corte,
                e sem nascer colado no balão anterior ("balões e stickers não aparecem no lugar certo").
  3. SOM      — todo balão/evento tem efeito; toda cena real tem foley ou efeito; nada mudo ("sem animação em SFX").
  4. MARCAS   — círculo/seta vermelha no detalhe: mín. 2 por vídeo (1 a cada ~8 s); todo clipe real com alvo decidido;
               a marca diz o que marca ("_marca_em") e nunca é cenário (rio, céu, chão — #43).
  5. PROTAGONISTA — frase que fala dele («o cara», «ele», «homem-aranha»…) mostra ELE ("_quem": "protagonista: …"), #43.
  5. MÚSICA   — existe, escolhida pela emoção (jogo_antigo/ ou famosas_livres/), não repete a do vídeo anterior.
  + PLANO      — grava projetos/<p>/direcao.md: o vídeo do início ao fim (tempo, emoção, imagem, marca, balão, som).
  6. CENAS    — toda cena diz a EMOÇÃO (_sensacao) e a FUNÇÃO (_funcao) (dono 05/12: cena escolhida pela emoção);
                nenhuma cena pisca (< 0,8 s) nem arrasta (> 3,0 s sem acao_continua); gancho entra no 0,0 s.
Base: reclamacoes.md #21 (voz lenta) · #32 (fala) · #39/#40 (balões e som) · CLAUDE.md "História e cenas" e "Visual".
Uso: python3 -m viitu.diretor <projeto>   (entra no `viitu.pipeline previa`, depois do som final; sai 1 se houver ❌)
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

from viitu.editar import _norm

RAIZ = Path(__file__).resolve().parent.parent
FPS = 30
PAL_S_MAX = 3.7          # acima disso a fala atropela (medido: dono 2,70–3,50; alvo 3,15 — fontes_das_regras)
RESPIRO_PONTO = 0.20     # s mínimos de silêncio REAL depois de . ? ! (voz.respirar abre 0,25)
BALAO_LEITURA = 0.8      # s mínimos entre o balão nascer e a cena cortar
BALAO_INTERVALO = 0.6    # s mínimos entre dois balões da mesma cena


def _achar(palavras: list[dict], trecho: str, de: int, ate: int | None = None) -> int | None:
    alvo = [_norm(x) for x in trecho.split() if _norm(x)]
    nomes = [_norm(p["palavra"]) for p in palavras]
    fim = (ate if ate is not None else len(palavras)) - len(alvo) + 1
    for i in range(de, max(fim, de)):
        if nomes[i:i + len(alvo)] == alvo:
            return i
    return None


def _voz(pasta: Path, pal: list[dict]) -> tuple[list[str], list[str]]:
    err, av = [], []
    if not pal:
        return ["VOZ: palavras.json vazio"], []
    dur = pal[-1]["fim"]
    ritmo = len(pal) / dur
    if ritmo > PAL_S_MAX:
        err.append(f"VOZ: {ritmo:.2f} pal/s no vídeo todo (máx. {PAL_S_MAX}) — fala atropelada. Cortar texto, não acelerar.")
    # janelas de 3 s: trecho corrido demais
    for t in np.arange(0, max(dur - 3, 0.01), 1.0):
        n = sum(1 for p in pal if t <= p["inicio"] < t + 3)
        if n / 3 > 4.3:
            av.append(f"VOZ: {n} palavras entre {t:.0f}–{t + 3:.0f} s ({n / 3:.1f}/s) — trecho corrido, conferir no ouvido.")
            break
    # respiro medido no ÁUDIO (o carimbo da ElevenLabs marca o fim da palavra tarde e acusava pausa que existe)
    mp3v = pasta / "voz.mp3"
    medir = None
    if mp3v.exists():
        import librosa
        from viitu.voz import _silencio_real
        yv, srv = librosa.load(str(mp3v), sr=16000)
        medir = lambda a, b: _silencio_real(yv, srv, a["inicio"], b["inicio"] + 0.05)[1]
    gap = (lambda a, b: medir(a, b)) if medir else (lambda a, b: b["inicio"] - a["fim"])
    colados = []
    for a, b in zip(pal, pal[1:]):
        if a["palavra"].rstrip("\"'”»)").endswith((".", "?", "!", "…")):
            g = gap(a, b)
            if g < RESPIRO_PONTO:
                colados.append(f"«{a['palavra']}» → «{b['palavra']}» ({g:.2f} s)")
    if colados:
        av.append(f"VOZ: {len(colados)} frase(s) emendada(s) sem respiro: " + "; ".join(colados[:4]) +
                  " — rodar viitu.voz de novo (a etapa respirar abre 0,25 s no ponto).")
    engolidas = [p["palavra"] for p in pal if len(_norm(p["palavra"])) >= 4 and p["fim"] - p["inicio"] < 0.09]
    if engolidas:
        av.append(f"VOZ: palavra(s) que podem ter saído engolidas: {', '.join(engolidas[:6])} — ouvir.")
    if pal[0]["inicio"] > 0.25:
        err.append(f"VOZ: a 1ª palavra entra em {pal[0]['inicio']:.2f} s — o gancho tem de começar no 0,0 s (BÍBLIA).")
    # começo da fala cortado: o áudio já começa no volume cheio, sem ataque
    mp3 = pasta / "voz.mp3"
    if mp3.exists():
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-t", "0.2", "-ac", "1", "-ar", "16000", "-f",
                              "f32le", "-"], capture_output=True).stdout
        a = np.frombuffer(raw, np.float32)
        if a.size > 800:
            pico = float(np.abs(a).max()) + 1e-9
            if float(np.abs(a[:48]).max()) > 0.5 * pico:     # 3 ms iniciais já com metade do pico = cortou o ataque
                av.append("VOZ: o áudio começa no volume cheio — a 1ª sílaba pode ter sido cortada. Ouvir o 0,0 s.")
    return err, av


CENARIO = ("rio", "céu", "ceu", "mar", "chão", "chao", "paisagem", "altura", "cidade", "fundo", "horizonte", "vale",
           "cânion", "canion", "nuvem", "nuvens", "river", "sky", "sea", "ground", "city", "valley", "cloud", "landscape", "canyon")


def _cenas(cfg: dict, pal: list[dict], PASTAS_CLIPE: list[Path]) -> tuple[list[str], list[str]]:
    err, av = [], []
    cenas = cfg["cenas"]
    idx, ultimo = [], 0
    for c in cenas:
        i = _achar(pal, c["em"], ultimo)
        if i is None:
            err.append(f"CENA «{c['em']}»: a palavra não está na narração (depois da palavra {ultimo}).")
            return err, av
        idx.append(i)
        ultimo = i
    t0s = [0.0] + [pal[i]["inicio"] for i in idx[1:]]
    t1s = t0s[1:] + [pal[-1]["fim"]]
    for n, (c, i, t0, t1) in enumerate(zip(cenas, idx, t0s, t1s), 1):
        nome = f"CENA {n} «{c['em']}»"
        d = t1 - t0
        if not c.get("_sensacao") or not c.get("_funcao"):
            err.append(f"{nome}: sem _sensacao/_funcao — cena tem de ser escolhida pela EMOÇÃO (dono 05/12).")
        if d < 0.8 and n == len(cenas):
            av.append(f"{nome}: última cena com {d:.2f} s — ok se for a emenda do loop; senão some antes de ser vista.")
        elif d < 0.8:
            err.append(f"{nome}: dura {d:.2f} s — pisca na tela (mín. 0,8 s).")
        elif d > 3.0 and not c.get("acao_continua") and not c.get("animacao"):
            av.append(f"{nome}: dura {d:.2f} s sem acao_continua — o editor vai partir; conferir se o corte cai bem.")
        # clipe real: arquivo existe, enquadramento/alvo decididos (o olho vai onde o diretor quer)
        a = c.get("animacao")
        if not a and c.get("clipe"):
            if not any((pasta_clipes / c["clipe"]).exists() for pasta_clipes in PASTAS_CLIPE):
                err.append(f"{nome}: clipe {c['clipe']} não está na pasta do projeto.")
            if not c.get("alvo"):
                err.append(f"{nome}: sem 'alvo' — ninguém decidiu onde o olho vai (R16).")
        # 3) som

        if not a and not (c.get("sfx_cena") or c.get("foley")):
            av.append(f"{nome}: cena real sem foley nem efeito — fica muda sob a voz (Imersão, dono 27/11).")
        if not a:
            continue
        # 2) balões: cada evento nasce DENTRO desta cena, legível, sem colar no anterior
        fim_cena = idx[n] if n < len(idx) else len(pal)
        tempos = []
        for ev, w in a.get("eventos", {}).items():
            j = _achar(pal, w, i, fim_cena)
            if j is None:
                fora = _achar(pal, w, i)
                onde = f"só aparece em {pal[fora]['inicio']:.1f} s, DEPOIS do corte" if fora is not None else "não está na fala"
                err.append(f"{nome}: balão {ev} amarrado a «{w}», que {onde} (cena {t0:.1f}–{t1:.1f} s) — balão fora do lugar.")
                continue
            t = pal[j]["inicio"]
            tempos.append((t, ev))
            if t1 - t < BALAO_LEITURA:
                err.append(f"{nome}: balão {ev} («{w}») nasce {t1 - t:.2f} s antes do corte — não dá para ler (mín. {BALAO_LEITURA} s).")
        tempos.sort()
        for (ta, ea), (tb, eb) in zip(tempos, tempos[1:]):
            if tb - ta < BALAO_INTERVALO:
                av.append(f"{nome}: balões {ea} e {eb} nascem com {tb - ta:.2f} s de diferença — um cobre o outro.")
        sfx = a.get("sfx", [])
        com_ev = {s.get("evento") for s in sfx if s.get("evento")}
        sem = [ev for ev in a.get("eventos", {}) if ev not in com_ev]
        if sem and len(sfx) < len(a.get("eventos", {})) + 1:
            err.append(f"{nome}: evento(s) {', '.join(sem)} sem efeito sonoro amarrado — balão/ação muda (#39).")
    # PROTAGONISTA + MARCA NO DETALHE (dono 07/12, reclamação #43, vd034: "esse Homem-Aranha de capacete" em cima de um
    # amador na beira do prédio, e a seta apontando o rio)
    prot = cfg.get("protagonista") or {}
    nomes = [x.lower() for x in prot.get("chamado", [])]
    if not prot.get("quem") or not nomes:
        err.append('PROTAGONISTA: cenas.json sem "protagonista": {"quem": "<quem é, como aparece>", "chamado": '
                   '["<como a voz chama: o cara, ele, homem-aranha…>"]} — o clipe da frase que fala dele tem de mostrar ELE (#43).')
    for n, (c, i) in enumerate(zip(cenas, idx), 1):
        nome = f"CENA {n} «{c['em']}»"
        fim_cena = idx[n] if n < len(idx) else len(pal)
        fala = " " + " ".join(w["palavra"].lower().strip(".,!?…:;\"'") for w in pal[i:fim_cena]) + " "
        cita = [x for x in nomes if f" {x} " in fala]
        if cita and not c.get("animacao") and c.get("clipe"):
            quem = (c.get("_quem") or "").lower()
            if not quem.startswith("protagonista"):
                err.append(f"{nome}: a voz fala do protagonista («{cita[0]}») e o clipe não diz que mostra ELE — "
                           f'"_quem": "protagonista: <como ele aparece>" ou trocar o clipe (#43: outra pessoa = incoerente).')
        if c.get("seta") or c.get("marca") or c.get("seta_auto") or c.get("marca_auto") or (c.get("animacao") or {}).get("marca3d"):
            auto = (c.get("seta_auto") or c.get("marca_auto") or {}).get("texto", "") if isinstance(c.get("seta_auto") or c.get("marca_auto"), dict) else ""
            em = f"{c.get('_marca_em', '')} {auto}".lower()
            if not em.strip():
                err.append(f'{nome}: círculo/seta sem "_marca_em" (o detalhe marcado: o pé na beira, o gancho, a asinha).')
            elif any(f" {w}" in f" {em}" for w in CENARIO):
                err.append(f"{nome}: círculo/seta no CENÁRIO («{em.strip()}») — a imagem já mostra; marcar o detalhe da "
                           f"pessoa/objeto que a voz cita (#43: seta no rio, o certo era no pé dele).")
    # IMAGEM LITERAL (dono 08/12, vd039: a voz dizia "essa calça" e a tela mostrava serra e perna pelada)
    ok_ = [x.lower() for x in (cfg.get("objeto_chave") or {}).get("chamado", [])]
    if not ok_:
        err.append('OBJETO-CHAVE: cenas.json sem "objeto_chave": {"chamado": ["<como a voz chama o objeto>"]} — '
                   'o objeto que a voz diz tem de aparecer na tela (imagem literal, 08/12).')
    else:
        for n, (c, i) in enumerate(zip(cenas, idx), 1):
            fim_cena = idx[n] if n < len(idx) else len(pal)
            fala = " " + " ".join(w["palavra"].lower().strip(".,!?…:;\"'") for w in pal[i:fim_cena]) + " "
            cita = [x for x in ok_ if f" {x} " in fala]
            if cita and not any(x in (c.get("_mostra") or "").lower() for x in ok_):
                err.append(f"CENA {n} «{c['em']}»: a voz diz «{cita[0]}» e a cena não declara mostrá-lo "
                           f'("_mostra": "<{cita[0]} visível, onde>") — trocar a imagem por uma que mostre o objeto (imagem literal, 08/12).')
    # círculo/seta vermelha no detalhe (CLAUDE.md "Visual"; dono 06/12: "falta círculos, setas… parece amador")
    marcas = sum(1 for c in cenas if c.get("marca_auto") or c.get("seta_auto") or c.get("marca") or c.get("seta")
                 or (c.get("animacao") or {}).get("marca3d"))   # 3D: o anel vermelho é desenhado no próprio componente, seguindo o objeto (dono 10/12, vd041)
    minimo = max(2, round(t1s[-1] / 8))
    if marcas < minimo:
        err.append(f"MARCAS: {marcas} círculo/seta no vídeo (mín. {minimo}: 1 a cada ~8 s). Pôr \"marca_auto\" ou "
                   f"\"seta_auto\" {{\"texto\": \"<objeto em inglês>\"}} nas cenas reais onde está o detalhe que a voz cita.")
    return err, av


def _abertura(cfg: dict, pal: list[dict], p: str) -> tuple[list[str], list[str]]:
    """FASE 2 (dono 11/12, /conselho 2026-12-11_0319): abertura em AÇÃO e PERTO. Por ora só AVISOS (meta nova, sem medida
    própria): vira trava depois de 3 vídeos medidos (curva do Studio). Base: Hall n=17 (frame 0 = pessoa fazendo algo
    absurdo ou close da coisa em ação; seta no frame 0 em 12/16) e vd041 (plano aberto no quadro 0)."""
    err, av = [], []
    m = re.match(r"vd(\d+)", p)
    if not ((m and int(m.group(1)) >= 42) or cfg.get("regras_11_12")):
        return err, av
    c0 = cfg["cenas"][0]
    q = c0.get("_quadro0") or {}
    if not q:
        av.append('ABERTURA: cena 1 sem "_quadro0": {"plano": "perto|medio|aberto", "acao": "<o que se mexe no quadro 0>"} '
                  "— o quadro 0 tem de ser pessoa/bicho/máquina FAZENDO a coisa, perto (nunca plano aberto nem objeto parado).")
    else:
        if str(q.get("plano", "")).lower() == "aberto":
            av.append("ABERTURA: quadro 0 em plano ABERTO — o vd041 abriu assim e o canal medido perde mais gente nos 2 primeiros segundos; "
                      "começar perto, no meio da ação.")
        if not q.get("acao"):
            av.append('ABERTURA: "_quadro0" sem "acao" — o que acontece (se mexe) no quadro 0?')
        # dono 11/12 (vd042, reclamação #46, /conselho 2026-12-11_1418): "só mostra o pombo… um pombo parado, a gente precisa de
        # um pombo fazendo alguma coisa, algo engraçado/fora do comum, alguém fazendo algo com o pombo" -> TRAVA
        if not str(q.get("anomalia", "")).strip():
            err.append('ABERTURA SEM ANOMALIA: "_quadro0" precisa de "anomalia": o que há de ENGRAÇADO/ABSURDO/FORA DO COMUM no quadro 0 '
                       '(ex.: "homem coberto de pombos"). Bicho/objeto comum só existindo ou parado não segura os 2 primeiros segundos.')
        elif re.search(r"\b(parad[oa]s?|olhando|posando|descansando)\b", str(q.get("acao", "")).lower()):
            err.append('ABERTURA PARADA: "acao" do quadro 0 descreve bicho/pessoa parado — trocar por clipe em que alguém FAZ algo.')
    if not (c0.get("seta") or c0.get("seta_auto") or c0.get("marca") or c0.get("marca_auto") or (c0.get("animacao") or {}).get("marca3d")):
        av.append("ABERTURA: sem seta/círculo no quadro 0 (12 de 16 virais do Hall têm seta no frame 0).")
    # 1ª frase curta e objeto nomeado cedo
    n, fim_frase = 0, None
    for w in pal:
        n += 1
        if re.search(r"[.!?…]$", w["palavra"].strip()):
            fim_frase = w["fim"]
            break
    if n > 8:
        av.append(f"ABERTURA: 1ª frase com {n} palavras (meta ≤ 8 = ~2,5 s; risco/absurdo/aposta logo).")
    chamado = [x.lower() for x in (cfg.get("objeto_chave") or {}).get("chamado", [])]
    for w in pal:
        pw = w["palavra"].lower().strip(".,!?…:;\"'")
        if any(pw == x.split()[0] for x in chamado if x):
            if w["inicio"] > 4.0:
                av.append(f"ABERTURA: o objeto-chave «{pw}» só é dito aos {w['inicio']:.1f} s (meta ≤ 4 s: o espectador precisa saber do que se trata).")
            break
    dur = pal[-1]["fim"] if pal else 0
    if dur > 22.5:
        av.append(f"DURAÇÃO: {dur:.1f} s — fase 2 mira 17–22 s (teto 25 s); os curtos (~18 s) foram os melhores do canal.")
    return err, av


def _musica(cfg: dict, p: str) -> tuple[list[str], list[str]]:
    """Trilha: existe, não repete a do vídeo anterior, crédito CC BY lembrado (o pacote barra sem crédito)."""
    err, av = [], []
    mus = str(cfg.get("musica", ""))
    if mus.startswith("app:"):
        return err, ["MÚSICA: pelo app do YouTube — lembrar no kit."]
    if not mus or not (RAIZ / "assets" / "musica" / mus).exists():
        return [f"MÚSICA: «{mus}» não existe em assets/musica/ (escolher em jogo_antigo/, estilo_jogos/ ou famosas_livres/ pela emoção)."], []
    proj = sorted(d.name for d in (RAIZ / "projetos").iterdir() if d.is_dir() and d.name[:2] == "vd")
    ant = [d for d in proj if d < p]
    if ant:
        try:
            m_ant = json.loads((RAIZ / "projetos" / ant[-1] / "cenas.json").read_text(encoding="utf-8")).get("musica")
            if m_ant == mus:
                err.append(f"MÚSICA: a mesma faixa do {ant[-1]} — não repetir em 2 vídeos seguidos.")
        except (OSError, ValueError):
            pass
    return err, av


def plano(p: str) -> Path:
    """O vídeo do início ao fim numa tabela só (o que o diretor decidiu) → projetos/<p>/direcao.md."""
    pasta = RAIZ / "projetos" / p
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    pal = json.loads((pasta / "palavras.json").read_text(encoding="utf-8")) if (pasta / "palavras.json").exists() else []
    linhas = [f"# Direção — {p}", "", f"Música: `{cfg.get('musica', '?')}` · CTA: {cfg.get('cta_tipo', '?')}", "",
              "| # | Tempo | Fala começa em | Emoção | Função | Imagem | Marca | Balões | Som |", "|---|---|---|---|---|---|---|---|---|"]
    ultimo = 0
    for n, c in enumerate(cfg["cenas"], 1):
        i = _achar(pal, c["em"], ultimo) if pal else None
        t = f"{pal[i]['inicio']:.1f} s" if i is not None else "?"
        ultimo = i if i is not None else ultimo
        a = c.get("animacao")
        img = f"3D {a['nome']}/{a.get('fase', '')}" if a else c.get("clipe", "?")
        marca = "círculo" if c.get("marca_auto") or c.get("marca") else "seta" if c.get("seta_auto") or c.get("seta") else "—"
        bal = ", ".join(f"{k}={v}" for k, v in (a or {}).get("eventos", {}).items()) or "—"
        som = ", ".join([s.get("desc", "efeito") for s in (c.get("sfx_cena") or (a or {}).get("sfx", []))][:2] +
                        ([f"foley {c['foley']}"] if c.get("foley") else [])) or "—"
        linhas.append(f"| {n} | {t} | «{c['em']}» | {c.get('_sensacao', '❌')} | {c.get('_funcao', '❌')} | {img} | {marca} | {bal} | {som} |")
    arq = pasta / "direcao.md"
    arq.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return arq


def dirigir(p: str) -> int:
    pasta = RAIZ / "projetos" / p
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    pal = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
    e1, a1 = _voz(pasta, pal)
    e2, a2 = _cenas(cfg, pal, [pasta / "clipes", pasta, RAIZ / "clipes"])
    e3, a3 = _musica(cfg, p)
    e4, a4 = _abertura(cfg, pal, p)
    err, av = e1 + e2 + e3 + e4, a1 + a2 + a3 + a4
    print(f"  📋 plano do vídeo: {plano(p).relative_to(RAIZ)}")
    print(f"🎬 DIRETOR DE EDIÇÃO — {p}: {len(cfg['cenas'])} cenas, {len(pal)} palavras, {pal[-1]['fim']:.1f} s")
    for a in av:
        print("  ⚠️ ", a)
    for e in err:
        print("  ❌", e)
    print("  ✅ direção aprovada" if not err else f"  ⛔ {len(err)} problema(s) — corrigir antes do render")
    return 1 if err else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    raise SystemExit(dirigir(sys.argv[1]))
