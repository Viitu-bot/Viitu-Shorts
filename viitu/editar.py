"""Monta o Short: cortes sincronizados com a voz, 9:16, flash, zoom, SFX e legenda.

Uso:
  python -m viitu.editar <projeto>
Entrada em projetos/<projeto>/:
  voz.mp3, palavras.json (de viitu.voz) e cenas.json (lista de cenas, ver abaixo)
Saída:
  projetos/<projeto>/saida/short_final.mp4   (com legenda)
  projetos/<projeto>/saida/short_base.mp4    (sem legenda, para finalizar no CapCut)
  projetos/<projeto>/saida/legenda.srt

cenas.json:
{
  "cenas": [
    {"em": "Repara", "clipe": "foto.jpg", "foco": [0.5, 0.5], "zoom": [1.0, 1.3]},
    {"em": "quem caça", "clipe": "croc.mp4", "inicio": 2.0},
    {"em": "inclinada", "clipe": "foto.jpg", "efeito": "girar", "angulo": 40},
    {"em": "gira", "clipe": "foto.jpg", "efeito": "desgirar", "angulo": 40}
  ],
  "impacto_em": ["Mas tem um porém"],
  "destaques": ["gato", "crocodilo"]     # palavras da legenda em amarelo (opcional)
}
"em" = trecho da narração onde a cena COMEÇA (procura depois da cena anterior).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
MAX_CENA = __import__("json").loads((Path(__file__).resolve().parent.parent / "edicao" / "especificacao.json").read_text(encoding="utf-8"))["visual"]["max_cena"]   # da engenharia reversa (1,5 s/cena nos canais)
MODO_REMOTION = False   # True: não queima legenda/marcas; exporta plano para o Remotion      # cena maior que isso é dividida (regra dos 2–3 s)
FONTES = RAIZ / "assets" / "fontes"
SFX = RAIZ / "assets" / "sfx"


def _norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", t)


def _peso_na_faixa(video, quadros: list[int], y0: int, y1: int) -> float:
    """Quanto de "coisa importante" há na faixa horizontal [y0, y1] (contorno + movimento) nos quadros pedidos."""
    import cv2
    cap = cv2.VideoCapture(str(video))
    total, soma, n = 0.0, 0.0, 0
    for q in quadros:
        cap.set(cv2.CAP_PROP_POS_FRAMES, q)
        ok1, a = cap.read()
        ok2, b = cap.read()
        if not (ok1 and ok2):
            continue
        a = cv2.cvtColor(cv2.resize(a, (270, 480)), cv2.COLOR_BGR2GRAY)
        b = cv2.cvtColor(cv2.resize(b, (270, 480)), cv2.COLOR_BGR2GRAY)
        mapa = cv2.Canny(a, 60, 140).astype(np.float32) + 3 * cv2.absdiff(a, b).astype(np.float32)
        soma += float(mapa[y0 // 4:y1 // 4, 25:245].mean())
        total += float(mapa.mean()) + 1e-6
        n += 1
    cap.release()
    return soma / total if n else 0.0


def _baloes(cfg: dict, palavras: list[dict], segs: list[dict], fundo, legendas: list[dict]) -> list[dict]:
    """cfg["baloes"] (e o antigo "noticias"): escolhe entre 3 alturas do meio a que menos cobre o sujeito."""
    pedidos = list(cfg.get("baloes", [])) + [{**x, "tipo": "noticia"} for x in cfg.get("noticias", [])]
    saida = []
    for x in pedidos:
        f0 = round(palavras[achar_palavra(palavras, x["em"], 0)]["inicio"] * FPS)
        dur = int(x.get("dur", 3) * FPS)
        # PLACA DE FATO vale só para a cena dela (vd066, 25/12: "Tacoma, 1940" sobrava em cima dos soldados da cena
        # seguinte) e nunca fica no rodapé, onde o YouTube põe nome e título (vd062, 25/12: o aviso ficava escondido).
        if x.get("tipo", "fato") == "fato":
            cena = next((g for g in segs if g["f0"] <= f0 < g["f1"]), None)
            if cena and f0 + dur > cena["f1"] and not x.get("atravessa"):
                novo = cena["f1"] - f0
                if novo < 18:
                    raise SystemExit(f"PLACA '{x['titulo']}': só {novo} quadros até o corte. Começar numa palavra antes "
                                     f"(ou \"atravessa\": true se a cena seguinte for do mesmo assunto).")
                print(f"  placa '{x['titulo']}' termina no corte da cena ({dur} → {novo} quadros)")
                dur = novo
            if (x.get("y") or 0) > 1340:
                raise SystemExit(f"PLACA '{x['titulo']}': y {x['y']} fica embaixo do nome/título do YouTube; usar até 1340.")
        quadros = [f0 + int(dur * k) for k in (0.1, 0.4, 0.7, 0.95)]
        alvos = [s.get("_alvo_y_out", s.get("alvo", [0.5, 0.5])[1] * H) for s in segs if s["f0"] < f0 + dur and s["f1"] > f0]
        nota = {}
        for c in (880, 960, 1060):                        # meio da tela (dono 22/12: "ficou muito embaixo")
            cobre = sum(1 for a in alvos if abs(a - c) < 200) / max(len(alvos), 1)
            nota[c] = _peso_na_faixa(fundo, quadros, c - 190, c + 190) + 0.5 * cobre + abs(c - 960) / 600
        y = x.get("y") or min(nota, key=nota.get)          # "y" no cenas.json: balão que precisa cobrir algo
        for w in legendas:                                # a legenda sobe para não ficar embaixo do balão
            if f0 - 2 <= w["f0"] < f0 + dur - 4:
                w["y"] = x.get("legenda_y", 520)           # sujeito no alto: a legenda desce
        saida.append({"f0": f0, "dur": dur, "y": y, "tipo": x.get("tipo", "fato"), "data": x.get("data", ""),
                      "titulo": x["titulo"], "fonte": x.get("fonte", "")})
    saida.sort(key=lambda b: b["f0"])
    for x, y in zip(saida, saida[1:]):                    # nunca dois balões na tela ao mesmo tempo
        x["dur"] = min(x["dur"], max(y["f0"] - x["f0"] - 2, 24))
    return saida


def achar_palavra(palavras: list[dict], trecho: str, depois_de: int) -> int:
    alvo = [_norm(x) for x in trecho.split() if _norm(x)]
    nomes = [_norm(p["palavra"]) for p in palavras]
    for i in range(depois_de, len(palavras) - len(alvo) + 1):
        if nomes[i:i + len(alvo)] == alvo:
            return i
    raise SystemExit(f"Não achei '{trecho}' na narração (depois da palavra {depois_de}).")


def montar_linha_do_tempo(palavras: list[dict], cfg: dict, fim_audio: float) -> list[dict]:
    """Converte as cenas em segmentos com início/fim em FRAMES, sempre na borda de uma palavra."""
    segs, ultimo = [], 0
    for c in cfg["cenas"]:
        i = achar_palavra(palavras, c["em"], ultimo)
        ultimo = i
        segs.append({**c, "palavra_i": i, "t0": 0.0 if not segs else palavras[i]["inicio"]})
    for a, b in zip(segs, segs[1:] + [None]):
        a["t1"] = b["t0"] if b else fim_audio

    # divide cenas longas na borda da palavra mais perto do meio (corte seco + punch-in)
    final = []
    for s in segs:
        pendentes = [s]
        while pendentes:
            x = pendentes.pop(0)
            # NÃO PICOTAR (dono, 19/11): dividir uma ação contínua em vários cortes do MESMO clipe parecia "clipe repetido".
            # A troca de cena a cada 2–3 s vem de clipes/etapas diferentes no cenas.json; dividir só com "dividir": true.
            if not x.get("dividir") or x["t1"] - x["t0"] <= MAX_CENA or x.get("efeito") or x.get("manter"):
                final.append(x)
                continue
            meio = (x["t0"] + x["t1"]) / 2
            cand = [p["inicio"] for p in palavras if x["t0"] + 0.7 < p["inicio"] < x["t1"] - 0.7]
            if not cand:
                final.append(x)
                continue
            corte = min(cand, key=lambda t: abs(t - meio))
            z = x.get("zoom", [1.0, 1.12])
            a = {**x, "t1": corte}
            b = {**x, "t0": corte, "inicio": x.get("inicio", 0) + (corte - x["t0"]),
                 "zoom": [z[1] + 0.12, z[1] + 0.2], "dividida": True}
            if x.get("bumerangue"):
                # BUMERANGUE: a 2ª parte começa no último quadro da 1ª e toca AO CONTRÁRIO (sem pulo de "copiar e colar")
                vel = float(x.get("velocidade", 1.0))
                la, lb = (corte - x["t0"]) * vel, (x["t1"] - corte) * vel
                b.update(inicio=max(x.get("inicio", 0) + la - lb, 0), reverso=not x.get("reverso", False),
                         zoom=[z[1], z[1] + 0.06], bumerangue=False)
            pendentes[:0] = [a, b]
    for s in final:
        s["f0"], s["f1"] = round(s["t0"] * FPS), round(s["t1"] * FPS)
    return [s for s in final if s["f1"] > s["f0"]]


def _lento(s: dict) -> str:
    v = float(s.get("velocidade", 1.0))
    return "" if v == 1.0 else f"setpts=PTS/{v},framerate=fps={FPS}:interp_start=0:interp_end=255,"


SEM_BORDA = False      # estética "exagero_limpo" (25/12): o vídeo inteiro sem canto escuro; ligada pelo cenas.json


def _filtro_cena(s: dict, entrada: str, eh_foto: bool, n_frames: int, primeira: bool) -> str:
    fx, fy = s.get("foco", [0.5, 0.5])
    sx, sy = s.get("alvo", [0.5, 0.5])        # ponto do sujeito dentro do recorte (para o zoom)
    z0, z1 = s.get("zoom", [1.0, 1.12])
    efeito = s.get("efeito")
    if efeito in ("girar", "desgirar"):
        ang = float(s.get("angulo", 40)) * 3.14159265 / 180
        dur = n_frames / FPS
        expr = f"{ang}" if efeito == "girar" else f"{ang}*pow(1-min(t/{dur:.3f}\\,1)\\,2)"
        # fundo borrado + imagem inteira girando por cima (mostra a pupila "torta")
        f = (f"[{entrada}]split=2[bg][fg];"
             f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,"
             f"eq=brightness=-0.15[bgb];"
             f"[fg]scale={int(W * 1.15)}:-2,format=rgba,rotate='{expr}':c=black@0:ow=hypot(iw\\,ih):oh=ow[fgr];"
             f"[bgb][fgr]overlay=(W-w)/2:(H-h)/2:shortest=1,fps={FPS}")
    elif s.get("_cam"):
        c = s["_cam"]
        f = (f"[{entrada}]{_lento(s)}setpts=PTS-STARTPTS,"
             f"crop={c['w']}:{c['h']}:'{_expr_keyframes(c['t'], c['x'])}':'{_expr_keyframes(c['t'], c['y'])}',"
             f"scale={W}:{H}:flags=lanczos,fps={FPS}")
    elif s.get("layout") == "inteiro":
        # clipe inteiro (sem cortar nada, logo/crédito visível) sobre ele mesmo desfocado
        fh = s["_fh"]
        zexpr = f"{z0}+({z1}-{z0})*on/{max(n_frames - 1, 1)}"
        f = (f"[{entrada}]{_lento(s)}split=2[bg][fg];"
             f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:3,"
             f"eq=brightness=0.04:saturation=1.15[bgb];"
             f"[fg]scale={W * 2}:{fh * 2}:flags=lanczos,"
             f"zoompan=z='{zexpr}':x='max(0\\,min(iw-iw/zoom\\,iw*{sx}-iw/zoom/2))'"
             f":y='max(0\\,min(ih-ih/zoom\\,ih*{sy}-ih/zoom/2))':d=1:s={W}x{fh}:fps={FPS}[fgz];"
             f"[bgb][fgz]overlay=0:{(H - fh) // 2}:shortest=1,fps={FPS}")
    else:
        # recorte 9:16 no ponto de foco, depois zoom suave (Ken Burns) com zoompan
        crop = (f"crop='min(iw\\,ih*{W}/{H})':'min(ih\\,iw*{H}/{W})':"
                f"'(iw-min(iw\\,ih*{W}/{H}))*{fx}':'(ih-min(ih\\,iw*{H}/{W}))*{fy}'")
        zexpr = f"{z0}+({z1}-{z0})*on/{max(n_frames - 1, 1)}"
        f = (f"[{entrada}]{_lento(s)}{crop},scale={W * 2}:{H * 2}:flags=lanczos,"
             f"zoompan=z='{zexpr}':x='max(0\\,min(iw-iw/zoom\\,iw*{sx}-iw/zoom/2))'"
             f":y='max(0\\,min(ih-ih/zoom\\,ih*{sy}-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS}")
    if s.get("espelhar"):
        f += ",hflip"                       # inverte o lado (o cérebro não se acostuma)
    if s.get("reverso"):
        f += f",trim=end_frame={n_frames},reverse"   # corta o trecho exato e toca ao contrário (clipe reaproveitado vira "continuação", não repetição)
    if s.get("_escura"):
        f += ",eq=gamma=1.35:brightness=0.04"   # cena escura demais: levanta as sombras sem estourar o fogo
    vin = "" if s.get("sem_vinheta") or SEM_BORDA else ",vignette=PI/5"   # filme antigo escuro: a vinheta vira canto preto redondo (vd018)
    f += f",eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.5{vin},setsar=1,format=yuv420p"     # bordas escuras guiam o olhar
    if not primeira and not MODO_REMOTION:
        f += ",fade=t=in:st=0:d=0.12:color=white"   # flash nos cortes (no Remotion: glitch RGB)
    return f + "[v]"


def _para_tela(s: dict, ex: float, ey: float, z: float, iw: float, ih: float,
               t_cena: float = 0.0) -> tuple[float, float, float]:
    """Converte ponto (0–1 no clipe original) para pixels na tela 1080x1920. Retorna (x, y, escala)."""
    if s.get("_cam"):
        c = s["_cam"]
        x0 = float(np.interp(t_cena, c["t"], c["x"]))
        y0 = float(np.interp(t_cena, c["t"], c["y"]))
        return (ex * iw - x0) / c["w"] * W, (ey * ih - y0) / c["h"] * H, iw / c["w"] * W
    sx, sy = s.get("alvo", [0.5, 0.5])
    j = 1 / z
    if s.get("layout") == "inteiro":
        fh = s["_fh"]
        x0 = min(max(sx - j / 2, 0), 1 - j)
        y0 = min(max(sy - j / 2, 0), 1 - j)
        return (ex - x0) / j * W, (H - fh) / 2 + (ey - y0) / j * fh, W / j
    fx, fy = s.get("foco", [0.5, 0.5])
    cw = min(1.0, ih * W / H / iw)
    ch = min(1.0, iw * H / W / ih)
    cx0, cy0 = (1 - cw) * fx, (1 - ch) * fy
    px, py = (ex - cx0) / cw, (ey - cy0) / ch
    x0 = min(max(sx - j / 2, 0), 1 - j)
    y0 = min(max(sy - j / 2, 0), 1 - j)
    return (px - x0) / j * W, (py - y0) / j * H, W / cw / j


def marca_que_segue(s: dict, clipe: Path, n: int, pasta: Path, idx: int) -> Path | None:
    """Localiza o objeto descrito (OWLv2), rastreia e desenha o círculo animado em cima dele."""
    import cv2
    from viitu.animacao import circulo_animado
    from viitu.inteligencia import localizar
    m = s["marca_auto"]
    vel = float(s.get("velocidade", 1.0))
    t0 = s.get("inicio", 0)
    t1 = t0 + n / FPS * vel
    pontos = localizar(clipe, m["texto"], t0, t1, passos=max(4, min(10, int((t1 - t0) * 3) + 2)))
    if not pontos:
        print(f"    aviso: não achei '{m['texto']}' em {clipe.name}")
        return None
    cap = cv2.VideoCapture(str(clipe))
    iw, ih = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    cap.release()
    ts = [p["t"] for p in pontos]
    z0, z1 = s.get("zoom", [1.0, 1.12])
    pos = []
    for i in range(n):
        t = t0 + i / FPS * vel
        cx = float(np.interp(t, ts, [p["x"] + p["w"] / 2 for p in pontos]))
        cy = float(np.interp(t, ts, [p["y"] + p["h"] / 2 for p in pontos]))
        tam = float(np.interp(t, ts, [max(p["w"], p["h"] * ih / iw) for p in pontos]))
        z = z0 + (z1 - z0) * i / max(n - 1, 1)
        x, y, esc = _para_tela(s, cx, cy, z, iw, ih, i / FPS)
        pos.append((x, y, min(max(tam * esc * 0.62, 70), 320)))
    # suaviza o tremido da detecção (média móvel)
    k = 7
    xs = np.convolve([p[0] for p in pos], np.ones(k) / k, mode="same")
    ys = np.convolve([p[1] for p in pos], np.ones(k) / k, mode="same")
    for i in range(min(k // 2, n)):
        xs[i], ys[i] = pos[i][0], pos[i][1]
        xs[-1 - i], ys[-1 - i] = pos[-1 - i][0], pos[-1 - i][1]
    pos = [(float(a), float(b), p[2]) for a, b, p in zip(xs, ys, pos)]
    if s.get("espelhar"):
        pos = [(W - a, b, c) for a, b, c in pos]
    s["_marca_pos"] = [[round(a, 1), round(b, 1), round(c, 1)] for a, b, c in pos]
    if MODO_REMOTION:
        return None
    saida = pasta / "saida" / "cenas" / f"{idx:03d}_marca.mov"
    return circulo_animado(pos, saida, atraso_frames=int(m.get("atraso", 0.15) * FPS))


def enquadrar_por_texto(s: dict, clipe: Path, n_frames: int) -> bool:
    """Enquadra no objeto descrito (ex.: 'the head of a goat') com OWLv2. Mais preciso que o YOLO
    quando o importante é uma parte do animal (cabeça, olho) e não o corpo inteiro."""
    import cv2
    from viitu.inteligencia import localizar
    t0 = s.get("inicio", 0)
    t1 = t0 + n_frames / FPS * float(s.get("velocidade", 1.0))
    pts = localizar(clipe, s["sujeito"], t0, t1, passos=3)
    if not pts:
        print(f"    aviso: não achei '{s['sujeito']}' em {clipe.name}; usando YOLO")
        return False
    cap = cv2.VideoCapture(str(clipe))
    iw, ih = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    cap.release()
    cx = sum(p["x"] + p["w"] / 2 for p in pts) / len(pts)
    cy = sum(p["y"] + p["h"] / 2 for p in pts) / len(pts)
    h = sum(p["h"] for p in pts) / len(pts)
    if "eye" in s["sujeito"]:
        h = h * 4          # a cabeça tem ~4x a altura do olho
    cw = min(iw, ih * W / H) / iw
    fx = min(max((cx - cw / 2) / (1 - cw), 0), 1) if cw < 1 else 0.5
    x0 = fx * (1 - cw)
    s.setdefault("foco", [round(fx, 3), 0.5])
    # cabeça um pouco acima do centro (regra dos terços: olhos na linha de cima)
    s.setdefault("alvo", [round(min(max((cx - x0) / cw, 0.2), 0.8), 3), round(min(max(cy + 0.04, 0.25), 0.75), 3)])
    if "zoom" not in s:
        z = min(max(0.38 / max(h, 0.05), 1.0), 1.7)      # cabeça ocupando ~38% da altura
        s["zoom"] = [round(z, 2), round(min(z + 0.1, 1.8), 2)]
    return True


def camera_virtual(s: dict, clipe: Path, n_frames: int) -> bool:
    """Câmera que acompanha o ponto de atenção ao longo da cena (keyframes suavizados).
    Atenção = sujeito principal; em cena de ação com 2 sujeitos grandes, o centro entre eles.
    Com "sujeito" (texto), usa o OWLv2 nessa parte do animal."""
    import cv2
    from viitu.visao import detectar
    vel = float(s.get("velocidade", 1.0))
    t0 = s.get("inicio", 0)
    dur = n_frames / FPS
    cap = cv2.VideoCapture(str(clipe))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    iw, ih = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    amostras = max(4, min(int(dur * 5), 16))          # ~5 leituras por segundo
    tempos = [dur * k / (amostras - 1) for k in range(amostras)]   # tempo na cena (saída)
    pontos = []
    if s.get("sujeito"):
        from viitu.inteligencia import localizar
        cap.release()
        achados = localizar(clipe, s["sujeito"], t0, t0 + dur * vel, passos=min(amostras, 8))
        for a in achados:
            mult = 8 if "eye" in s["sujeito"] else 1.3   # olho → cabeça inteira com folga
            pontos.append(((a["t"] - t0) / vel, a["x"] + a["w"] / 2, a["y"] + a["h"] / 2, a["h"] * mult))
    else:
        for tc in tempos:
            cap.set(cv2.CAP_PROP_POS_FRAMES, min(int((t0 + tc * vel) * fps), max(total - 1, 0)))
            ok, img = cap.read()
            if not ok:
                continue
            d = detectar(img)
            if not d:
                continue
            x, y, w, h = d[0]["caixa"]
            if len(d) > 1 and d[1]["caixa"][2] * d[1]["caixa"][3] > 0.3 * w * h:   # ação entre dois
                x2, y2, w2, h2 = d[1]["caixa"]
                xa, ya = min(x, x2), min(y, y2)
                w, h = max(x + w, x2 + w2) - xa, max(y + h, y2 + h2) - ya
                x, y = xa, ya
            pontos.append((tc, x + w / 2, y + h * s.get("cabeca", 0.35), h))
        cap.release()
    if len(pontos) < 2:
        return False
    # suavização: média ponderada no tempo (sem tremer) e limite de velocidade de pan
    ts = np.array([p[0] for p in pontos])
    cx = np.array([p[1] for p in pontos])
    cy = np.array([p[2] for p in pontos])
    hs = np.array([p[3] for p in pontos])
    kt = np.linspace(0, dur, max(int(dur * 4) + 1, 2))           # keyframe a cada 0,25 s
    kx = np.interp(kt, ts, cx)
    ky = np.interp(kt, ts, cy)
    for _ in range(2):                                            # duas passadas de suavização
        kx = np.convolve(np.pad(kx, 2, mode="edge"), np.ones(5) / 5, mode="valid")
        ky = np.convolve(np.pad(ky, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    # tamanho do recorte: sujeito ocupando ~55% da altura (ou o zoom pedido), sempre 9:16
    z = s["zoom"][0] if "zoom" in s else float(min(max(0.55 / max(np.median(hs), 0.05), 1.0), 1.8))
    ch = ih / z
    cw = ch * W / H
    if cw > iw:
        cw, ch = iw, iw * H / W
    xs = np.clip(kx * iw - cw / 2, 0, iw - cw)
    ys = np.clip(ky * ih - ch / 2, 0, ih - ch)
    s["_alvo_y_out"] = float(np.mean((ky * ih - ys) / ch * H))
    if "eye" in s.get("sujeito", ""):
        s["_alvo_y_out"] += 0.18 * H      # o rosto fica abaixo do olho
    s["_cam"] = {"t": kt.round(3).tolist(), "x": xs.round(1).tolist(), "y": ys.round(1).tolist(),
                 "w": round(cw / 2) * 2, "h": round(ch / 2) * 2}
    return True


def _expr_keyframes(ts: list, vs: list) -> str:
    """Expressão FFmpeg piecewise-linear (interpolação entre keyframes) em função de t."""
    e = f"{vs[-1]}"
    for i in range(len(ts) - 2, -1, -1):
        t0, t1, v0, v1 = ts[i], ts[i + 1], vs[i], vs[i + 1]
        e = f"if(lt(t\\,{t1})\\,{v0}+({v1 - v0:.1f})*(t-{t0})/{max(t1 - t0, 0.001):.3f}\\,{e})"
    return e


def auto_enquadrar(s: dict, clipe: Path, n_frames: int) -> None:
    """Acha o sujeito (animal/pessoa) no trecho usado e centraliza o recorte 9:16 nele."""
    import cv2
    from viitu.visao import detectar
    if s.get("sujeito") and enquadrar_por_texto(s, clipe, n_frames):
        return
    cap = cv2.VideoCapture(str(clipe))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    iw, ih = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    total = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    dur = n_frames / FPS
    caixas = []
    for frac in (0.15, 0.5, 0.85):
        t = s.get("inicio", 0) + dur * frac
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps) % max(int(total), 1))
        ok, img = cap.read()
        if ok:
            d = detectar(img)
            if d:
                caixas.append(d[0]["caixa"])
    cap.release()
    if not caixas or not iw:
        return
    x, y, w, h = (sum(c[i] for c in caixas) / len(caixas) for i in range(4))
    cx = x + w / 2                      # centro do sujeito (0–1 na largura original)
    cy = y + h * s.get("cabeca", 0.3)   # um pouco acima do centro: onde costuma estar a cabeça
    cw = min(iw, ih * W / H) / iw       # largura do recorte 9:16 (fração da largura original)
    if cw < 1:
        fx = min(max((cx - cw / 2) / (1 - cw), 0), 1)
        x0 = fx * (1 - cw)
        s.setdefault("foco", [round(fx, 3), 0.5])
        s.setdefault("alvo", [round(min(max((cx - x0) / cw, 0.2), 0.8), 3), round(min(max(cy, 0.2), 0.8), 3)])
    else:
        s.setdefault("alvo", [round(cx, 3), round(min(max(cy, 0.2), 0.8), 3)])
    # sujeito pequeno no quadro → aproxima mais (sem passar de 1,6x)
    if "zoom" not in s:
        alvo_h = 0.55
        z = min(max(alvo_h / max(h, 0.05), 1.0), 1.6)
        s["zoom"] = [round(z, 2), round(min(z + 0.12, 1.75), 2)]


_FIM_UTIL: dict = {}


def eh_tela_final(img) -> bool:
    """Tela de encerramento de TikTok/Reels: fundo escuro quase uniforme (azul-marinho/preto)."""
    import cv2
    g = cv2.resize(img, (72, 128))
    hsv = cv2.cvtColor(g, cv2.COLOR_BGR2HSV)
    escuro = (hsv[..., 2] < 60)
    if escuro.mean() < 0.75:
        return False
    quente = ((hsv[..., 0] < 30) & (hsv[..., 1] > 120) & (hsv[..., 2] > 120)).mean()   # fogo/luz laranja
    b, r = g[..., 0][escuro].astype(int).mean(), g[..., 2][escuro].astype(int).mean()
    return quente < 0.005 and b > r + 4          # fundo azul-marinho, sem nenhuma chama


def fim_util(clipe: Path) -> float:
    """Último segundo utilizável do clipe (antes da tela final do TikTok/Reels), com 0,4 s de folga."""
    import cv2
    if clipe in _FIM_UTIL:
        return _FIM_UTIL[clipe]
    cap = cv2.VideoCapture(str(clipe))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fim = n / fps
    for f in range(n - 1, max(n - int(8 * fps), 0), -2):     # procura do fim para trás (até 8 s)
        cap.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, img = cap.read()
        if ok and not eh_tela_final(img):
            fim = (f + 2) / fps
            break
    cap.release()
    _FIM_UTIL[clipe] = max(fim - 0.4, 0.5) if fim < n / fps - 0.5 else n / fps
    return _FIM_UTIL[clipe]


def _clipe_vertical(clipe: Path) -> tuple[bool, float]:
    import cv2
    cap = cv2.VideoCapture(str(clipe))
    w, h = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    d = (cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0) / (cap.get(cv2.CAP_PROP_FPS) or 30)
    cap.release()
    return (h > 0 and abs(w / h - W / H) < 0.04), d


def renderizar_cena(s: dict, pasta: Path, idx: int) -> Path:
    clipe = pasta / "clipes" / s["clipe"]
    eh_foto = clipe.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")
    n = s["f1"] - s["f0"]
    if not eh_foto:
        import cv2
        cap = cv2.VideoCapture(str(clipe))
        cap.set(cv2.CAP_PROP_POS_FRAMES, int((s.get("inicio", 0) + n / FPS / 2) * (cap.get(cv2.CAP_PROP_FPS) or 30)))
        ok, amostra = cap.read()
        cap.release()
        if ok and cv2.cvtColor(cv2.resize(amostra, (90, 160)), cv2.COLOR_BGR2GRAY).mean() < 45:
            s["_escura"] = True
        if s["clipe"].startswith("pixabay") and "zoom" not in s and not s.get("seguir", True) is False:
            s.setdefault("zoom", [1.0, 1.12])       # banco de imagem costuma ser estático: Ken Burns leve
        vertical, dur_clipe = _clipe_vertical(clipe)
        if vertical and not s.get("efeito"):
            # clipe já 9:16 (TikTok/Reels): sem câmera virtual e sem zoom forte — zoom amplia a marca
            # d'água ("logo estourado") e borra vídeo de baixa resolução
            s.setdefault("foco", [0.5, 0.5]); s.setdefault("alvo", [0.5, 0.5]); s.setdefault("zoom", [1.0, 1.04])
        # TRIAGEM: a cena tem que caber num trecho aprovado do clipe (sem tela de app, preto, corte interno)
        tri = pasta / "clipes" / "triagem.json"
        if tri.exists():
            t = json.loads(tri.read_text(encoding="utf-8")).get(s["clipe"])
            uso = n / FPS * float(s.get("velocidade", 1.0))
            ini0 = s.get("inicio", 0)
            tr = t["trechos_utilizaveis"] if t else []
            cabe = any(a <= ini0 and ini0 + uso <= b + 0.01 for a, b in tr)
            if t and not cabe and s.get("_bruto"):
                # BRUTO CRONOLÓGICO: pode atravessar os cortes internos do próprio bruto (lacunas curtas ≤ 0,6 s entre
                # trechos), nunca tela preta/app (lacunas longas)
                dentro = [(a, b) for a, b in tr if b > ini0 and a < ini0 + uso]
                lacunas = [b2[0] - b1[1] for b1, b2 in zip(dentro, dentro[1:])]
                cabe = bool(dentro) and dentro[0][0] <= ini0 + 0.3 and dentro[-1][1] + 0.3 >= ini0 + uso and all(g <= 0.6 for g in lacunas)
            if t and not cabe and s.get("trecho_conferido"):
                # tomada curta que a triagem não lista, mas que o Claude OLHOU quadro a quadro (motivo escrito)
                print(f"  👁 cena '{s['em']}': trecho conferido à mão — {s['trecho_conferido']}")
                cabe = True
            if t and not cabe:
                # SEM ESCOLHA AUTOMÁTICA (vd011, 19/11): antes a cena era MOVIDA em silêncio para outro trecho (o gancho
                # virou o operário). Agora para e mostra as opções para o Claude decidir conferindo a imagem.
                cabem = [(a, b) for a, b in tr if b - a >= uso]
                raise SystemExit(f"Cena '{s['em']}' ({s['clipe']}@{ini0}s, {uso:.1f}s) não cabe num trecho aprovado. "
                                 f"Trechos com {uso:.1f}s+: {cabem[:8]} — escolher na prancha e corrigir o cenas.json.")
        if True:
            # nunca usar a tela final (logo + @) de TikTok/Reels: detectada no próprio clipe
            limite = fim_util(clipe)
            uso = n / FPS * float(s.get("velocidade", 1.0))
            if s.get("inicio", 0) + uso > limite:
                s["inicio"] = max(limite - uso, 0)
                print(f"    aviso: cena '{s['em']}' recuada para não pegar o fim do clipe ({limite:.1f}s)")
    if s.get("layout") == "inteiro":
        import cv2
        cap = cv2.VideoCapture(str(clipe))
        iw, ih = cap.get(cv2.CAP_PROP_FRAME_WIDTH), cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        cap.release()
        s["_fh"] = int(round(W * ih / iw / 2) * 2)
    elif not eh_foto and not s.get("efeito") and "foco" not in s:
        if not (s.get("seguir", True) and camera_virtual(s, clipe, n)):
            auto_enquadrar(s, clipe, n)
    saida = pasta / "saida" / "cenas" / f"{idx:03d}.mp4"
    entrada = (["-loop", "1", "-framerate", str(FPS), "-i", str(clipe)] if eh_foto else
               ["-stream_loop", "-1", "-ss", f"{s.get('inicio', 0):.3f}", "-i", str(clipe)])
    filtro = _filtro_cena(s, "0:v", eh_foto, n, idx == 0)
    cmd = ["ffmpeg", "-v", "error", "-y", *entrada, "-filter_complex", filtro, "-map", "[v]",
           "-frames:v", str(n), "-r", str(FPS), "-an", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "18", str(saida)]
    subprocess.run(cmd, check=True)
    if s.get("seta") and not s.get("dividida"):
        # seta FIXA (x, y, r em pixels da tela 1080x1920) — quando o detector acha o objeto errado
        # ou CAMINHO [[segundo da cena, x, y, r], …] quando o alvo anda na tela (vd084: a câmera desce até o freio)
        if isinstance(s["seta"][0], (list, tuple)):
            tt, *xyr = zip(*s["seta"])
            s["_seta_pos"] = [[round(float(np.interp(k / FPS, tt, v)), 1) for v in xyr] for k in range(n)]
        else:
            x, y, r = s["seta"]
            s["_seta_pos"] = [[x, y, r]] * n
    elif s.get("seta_auto") and not s.get("dividida"):
        s2 = dict(s, marca_auto=s["seta_auto"])
        global MODO_REMOTION
        _m = MODO_REMOTION
        MODO_REMOTION = True                 # só calcula as posições (a seta é desenhada no Remotion)
        marca_que_segue(s2, clipe, n, pasta, idx)
        MODO_REMOTION = _m
        if s2.get("_marca_pos"):
            s["_seta_pos"] = s2["_marca_pos"]
    if s.get("marca_auto") and not s.get("dividida"):
        mov = marca_que_segue(s, clipe, n, pasta, idx)
        if mov:
            tmp = saida.with_name(saida.stem + "_m.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(saida), "-i", str(mov),
                            "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]",
                            "-map", "[v]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "18", str(tmp)], check=True)
            tmp.replace(saida)
    return saida


def _ass_tempo(t: float) -> str:
    h, r = divmod(max(t, 0), 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _circulo(r: int) -> str:
    """Círculo desenhado de 0 a 2r (o libass centraliza a caixa no \\pos com \\an5)."""
    k = int(r * 0.5523)
    c = r
    return (f"m {c} 0 b {c + k} 0 {2 * r} {c - k} {2 * r} {c} b {2 * r} {c + k} {c + k} {2 * r} {c} {2 * r} "
            f"b {c - k} {2 * r} 0 {c + k} 0 {c} b 0 {c - k} {c - k} 0 {c} 0")


def marcas_ass(segs: list[dict]) -> list[str]:
    """Círculo vermelho que 'pula' em cima do detalhe, para guiar o olho do espectador."""
    linhas = []
    for s in segs:
        m = s.get("marca")
        if not m or s.get("dividida"):
            continue
        t0, t1 = s["f0"] / FPS + m.get("atraso", 0.15), s["f1"] / FPS
        r = int(m.get("r", 200))
        desenho = (rf"{{\an5\pos({m['x']},{m['y']})\1a&HFF&\3c&H0000FF&\bord12\shad0"
                   rf"\fscx40\fscy40\t(0,180,\fscx105\fscy105)\t(180,260,\fscx100\fscy100)\p1}}"
                   f"{_circulo(r)}{{\\p0}}")
        linhas.append(f"Dialogue: 1,{_ass_tempo(t0)},{_ass_tempo(t1)},Viitu,,0,0,0,,{desenho}")
    return linhas


def gerar_legendas(palavras: list[dict], destaques: set[str], pasta: Path, fim: float,
                   segs: list[dict] | None = None) -> tuple[Path, Path]:
    cab = (
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
        "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, "
        "Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: Viitu,Anton,128,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,"
        "7,3,5,60,60,0,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )
    linhas, srt = [], []
    for i, p in enumerate(palavras):
        ini = p["inicio"]
        fim_p = palavras[i + 1]["inicio"] if i + 1 < len(palavras) else fim
        txt = re.sub(r"[.,:;!…]+$", "", p["palavra"]).replace("...", "").upper()
        if not txt:
            continue
        cor = r"{\c&H00D7FF&}" if _norm(p["palavra"]) in destaques else ""
        pop = r"{\pos(540,680)\fscx75\fscy75\t(0,90,\fscx100\fscy100)}"
        linhas.append(f"Dialogue: 0,{_ass_tempo(ini)},{_ass_tempo(fim_p)},Viitu,,0,0,0,,{pop}{cor}{txt}")
        srt.append((ini, fim_p, txt))
    ass = pasta / "saida" / "legenda.ass"
    linhas = marcas_ass(segs or []) + linhas
    ass.write_text(cab + "\n".join(linhas) + "\n", encoding="utf-8")
    def ts(t):
        ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    srt_arq = pasta / "saida" / "legenda.srt"
    srt_arq.write_text("\n".join(f"{k + 1}\n{ts(a)} --> {ts(b)}\n{t}\n" for k, (a, b, t) in enumerate(srt)),
                       encoding="utf-8")
    return ass, srt_arq


def mixar_audio(pasta: Path, segs: list[dict], palavras: list[dict], cfg: dict, dur: float) -> Path:
    saida = pasta / "saida" / "audio_final.wav"
    entradas = ["-i", str(pasta / "voz.mp3")]
    filtros = [f"[0:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,loudnorm=I=-14:TP=-1.5:LRA=11,"
               f"aresample=48000[voz]"]
    rotulos = ["[voz]"]
    k = 1
    impactos = set()
    for trecho in cfg.get("impacto_em", []):
        impactos.add(round(palavras[achar_palavra(palavras, trecho, 0)]["inicio"] * FPS))
    for s in segs[1:]:
        som, vol = ("impacto", 0.55) if s["f0"] in impactos else ("woosh", 0.22)
        atraso = max(int(s["f0"] / FPS * 1000) - (80 if som == "woosh" else 0), 0)
        entradas += ["-i", str(SFX / f"{som}.mp3")]
        filtros.append(f"[{k}:a]volume={vol},adelay={atraso}|{atraso},aresample=48000[s{k}]")
        rotulos.append(f"[s{k}]")
        k += 1
    filtros.append(f"{''.join(rotulos)}amix=inputs={len(rotulos)}:normalize=0:duration=first,"
                   f"atrim=0:{dur:.3f}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
                    "-map", "[a]", "-ac", "2", str(saida)], check=True)
    return saida


def som_ambiente(pasta: Path, segs: list[dict], dur: float) -> Path:
    """Som original de cada clipe (chiado, raspagem, bicho...) cortado igual às cenas.
    Padrão dos virais do Hall: o som real fica audível por baixo da narração."""
    partes = []
    for i, s in enumerate(segs):
        n = s["f1"] - s["f0"]
        d = n / FPS
        out = pasta / "saida" / "cenas" / f"{i:03d}_amb.wav"
        clipe = pasta / "clipes" / s["clipe"]
        vel = float(s.get("velocidade", 1.0))
        tem_audio = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                    "-of", "csv=p=0", str(clipe)], capture_output=True, text=True).stdout.strip()
        if tem_audio and clipe.suffix.lower() not in (".jpg", ".png") and s.get("som_original", True):
            filtro = f"atempo={max(vel, 0.5)}," if vel != 1.0 else ""
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-ss", f"{s.get('inicio', 0):.3f}",
                            "-i", str(clipe), "-t", f"{d * vel:.3f}", "-af",
                            f"{filtro}apad,atrim=0:{d:.3f},afade=t=in:d=0.04,afade=t=out:st={max(d - 0.06, 0):.3f}:d=0.06",
                            "-ar", "48000", "-ac", "2", str(out)], check=True)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                            "-t", f"{d:.3f}", str(out)], check=True)
        partes.append(out)
    lista = pasta / "saida" / "cenas" / "amb.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes), encoding="utf-8")
    saida = pasta / "saida" / "ambiente.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-af", f"atrim=0:{dur:.3f},loudnorm=I=-14:TP=-2", str(saida)], check=True)
    return saida


def _inicio_musica(arq: Path) -> float:
    """Primeiro segundo em que a trilha já está a até 4 dB do volume típico dela (pula a intro quase muda)."""
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(arq), "-af",
                          "aresample=48000,asetnsamples=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    rms = [float(x) for x in re.findall(r"RMS_level=(-?[\d.]+)", out)]
    if not rms:
        return 0.0
    alvo = float(np.median(rms)) - 4
    return float(next((i for i, r in enumerate(rms) if r >= alvo), 0))


NUMERO = re.compile(r"^\d|^(mil|milh[aã]o|milh[oõ]es|bilh[aã]o|bilh[oõ]es|dobro|metade)$", re.I)
DINHEIRO = re.compile(r"^(reais|real|d[oó]lar(es)?|caro|cara|preço|custa|r\$)", re.I)


def _kit_e_sfx(cfg: dict, palavras: list[dict], pub: Path) -> tuple[dict, list[dict]]:
    """Copia o kit de identidade (assets/kit) para o Remotion e monta os sons de FUNÇÃO:
    - automáticos: número → ding_fato · dinheiro → dinheiro (máx. 4, ≥ 3 s entre eles)
    - manuais: cfg["sfx_em"] = [{"em": "acha", "som": "errado_mito", "vol": 0.5}]"""
    import shutil
    kj = RAIZ / "assets" / "kit" / "kit.json"
    if not kj.exists():
        return {}, []
    from viitu.kit import baixar
    kit = json.loads(kj.read_text(encoding="utf-8"))
    nomes = {}
    for func, v in kit.items():
        nomes[func] = []
        for i, sm in enumerate(v["sons"]):
            dst = f"kit_{func}_{i}.mp3"
            from viitu.mix import normalizar
            normalizar(baixar(sm), pub / dst, "pontual")
            nomes[func].append(dst)
    # dono 27/11: whoosh em TODA troca, da biblioteca dele, alternando suave / rápido / grave (não cansa o ouvido)
    nomes["whoosh_corte"] = []
    for i, w in enumerate(["cc0_whoosh_fs830856.ogg", "whoosh_rapido.mp3", "whoosh_grave.mp3"]):
        src = RAIZ / "biblioteca_sfx" / "02_transicoes_sutis" / w
        if src.exists():
            from viitu.mix import normalizar
            normalizar(src.resolve(), pub / f"kit_whoosh_corte_{i}.mp3", "pontual")
            nomes["whoosh_corte"].append(f"kit_whoosh_corte_{i}.mp3")
    eventos, ultimo = [], -99.0
    if cfg.get("sfx_auto", False):      # só ligar quando houver gráfico de número/dinheiro na tela
        for p in palavras:
            w = re.sub(r"[^\wR$]", "", p["palavra"])
            func = "dinheiro" if DINHEIRO.match(w) else ("ding_fato" if NUMERO.match(w) else None)
            if func and p["inicio"] - ultimo >= 3 and len(eventos) < 4 and p["inicio"] > 1.0:
                eventos.append({"f": round(p["inicio"] * FPS), "som": nomes[func][len(eventos) % 3], "vol": 0.45})
                ultimo = p["inicio"]
    for e in cfg.get("sfx_em", []):
        i = achar_palavra(palavras, e["em"], 0)
        # regra: som de função só na PAUSA (fim da frase onde está a palavra), nunca sobre a fala
        j = i
        while j + 1 < len(palavras) and palavras[j + 1]["inicio"] - palavras[j].get("fim", palavras[j + 1]["inicio"]) < 0.25:
            j += 1
        t = palavras[j].get("fim", palavras[j]["inicio"] + 0.3)
        eventos.append({"f": round(t * FPS), "som": nomes[e["som"]][e.get("var", 0) % 3],
                        "vol": e.get("vol", 0.5)})
    return nomes, eventos


NEGACAO = {"nao", "nunca", "nenhum", "nenhuma", "ninguem", "jamais"}


def _hits(cfg: dict, palavras: list[dict], impactos: list[int], pub: Path) -> list[dict]:
    """HIT de ênfase (padrão A vida é uma maravilha/KSO): pancada seca curta NA palavra forte — negação ("não",
    "nunca"), número ou dinheiro. Máx. 3 por vídeo, ≥ 3 s de distância, nunca perto da virada (que já tem boom).
    Manual: "hits_em": ["não tem", "pegou"]; desligar: "hits_em": []."""
    from viitu.mix import normalizar, ganho
    if "hits_em" in cfg:
        alvos = [achar_palavra(palavras, t, 0) for t in cfg["hits_em"]]
    else:
        alvos, ultimo = [], -9.0
        for i, p in enumerate(palavras):
            w = re.sub(r"[^\wR$]", "", p["palavra"])
            cond = i > 0 and _norm(palavras[i - 1]["palavra"]) == "se"      # "se não é" (CTA) não é ênfase
            forte = (_norm(w) in NEGACAO and not cond) or NUMERO.match(w) or DINHEIRO.match(w)
            perto = any(abs(round(p["inicio"] * FPS) - f) < 20 for f in impactos)
            if forte and not perto and p["inicio"] > 1.0 and p["inicio"] - ultimo >= 3 and len(alvos) < 3:
                alvos.append(i)
                ultimo = p["inicio"]
    if not alvos:
        return []
    normalizar(RAIZ / "assets" / "sfx" / "hit_enfase.mp3", pub / "hit_enfase.mp3", "pontual")
    return [{"f": round(palavras[i]["inicio"] * FPS), "som": "hit_enfase.mp3", "vol": round(ganho("hit"), 4), "dur": 30}
            for i in alvos]


def _ataque(arq: Path) -> float:
    """Segundo em que o som "acontece" no arquivo: 1º ponto a 30% do pico (−10 dB), menos 30 ms de respiro."""
    bruto = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-t", "3", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                           capture_output=True, check=True).stdout
    x = np.abs(np.frombuffer(bruto, np.int16).astype(np.float32))
    if not len(x) or x.max() == 0:
        return 0.0
    return max(int(np.argmax(x >= 0.3 * x.max())) / 8000 - 0.03, 0.0)


def _sons_da_cena(segs: list[dict], palavras: list[dict], pub: Path) -> list[dict]:
    """Foley de AÇÃO em cena de clipe real (não é som de função): toca NA palavra, não na pausa.
    "sfx_cena": [{"em": "pegou", "arquivo": "assets/sfx/x.mp3" | "busca": "<som em inglês>", "db": -4, "dur": 2, "desloc": 0}]"""
    from viitu.mix import normalizar
    from viitu.foley import _som_sonniss
    out = []
    vistos = set()                  # cena longa dividida em vários cortes repetia o efeito (vd010: +6 dB em 4 cenas)
    for s in segs:
        i0 = next((i for i, p in enumerate(palavras) if p["inicio"] >= s.get("t0", 0) - 0.05), 0)
        for k, e in enumerate(s.get("sfx_cena", [])):
            chave = (e["em"], e.get("busca") or e.get("arquivo"), s.get("em"))
            if chave in vistos:
                continue
            vistos.add(chave)
            if not e.get("arquivo"):                     # "busca": som em inglês → biblioteca Sonniss (CLAP escolhe)
                arq = _som_sonniss(e["busca"], e.get("min", 0.5), e.get("exigir"))
                if not arq:
                    print(f"  ⚠️ som de cena não achado: {e['busca']}")
                    continue
                e = {**e, "arquivo": str(Path(arq).relative_to(RAIZ)) if str(arq).startswith(str(RAIZ)) else arq}
            # SOM NA AÇÃO DA IMAGEM (dono, vd011: "os efeitos não encaixam"): o som caía na PALAVRA, não no instante
            # em que a coisa acontece no clipe. "no_clipe": segundo do CLIPE onde a ação acontece (visto na prancha).
            if "no_clipe" in e:
                t_cena = (float(e["no_clipe"]) - float(s.get("inicio", 0))) / float(s.get("velocidade", 1.0))
                f = s["f0"] + round(t_cena * FPS)
                if not s["f0"] <= f < s["f1"]:
                    sys.exit(f"❌ som '{e['em']}': no_clipe {e['no_clipe']}s cai fora da cena {s.get('em')!r} — conferir a prancha")
            else:   # palavra procurada a partir do começo DESTA cena (vd010: "tripulação" caía na 1ª ocorrência)
                f = round(palavras[achar_palavra(palavras, e["em"], i0)]["inicio"] * FPS) + int(e.get("desloc", 0) * FPS)
            nome = f"cena_sfx_{s['f0']}_{k}.mp3"
            dur = e.get("dur", 3)
            corte = pub / f"_tmpc_{k}.mp3"
            # o "pico" do arquivo (batida, estalo) cai no quadro da ação, não o começo do arquivo (sons gerados têm
            # silêncio/ataque antes do golpe — o efeito soava atrasado)
            ini = e["ini"] if "ini" in e else _ataque(RAIZ / e["arquivo"])
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.2f}", "-i", str(RAIZ / e["arquivo"]), "-t", f"{dur:.2f}",
                            "-af", f"afade=t=out:st={max(dur - 0.4, 0):.2f}:d=0.4", str(corte)], check=True)
            normalizar(corte, pub / nome, "pontual")
            corte.unlink(missing_ok=True)
            out.append({"f": max(f, 0), "som": nome, "vol": round(10 ** (e.get("db", -6) / 20), 4), "dur": int(dur * FPS) + 10,
                        "desc": e.get("desc", e.get("busca", ""))})
    return out


def _sons_da_animacao(segs: list[dict], animacoes: list[dict], pub: Path) -> list[dict]:
    """SOUND DESIGN DO 3D: cada cena de animação declara seus efeitos amarrados aos eventos dela:
    "animacao": {..., "sfx": [{"evento": "batesse", "busca": "<som em inglês>", "exigir": "regex", "db": -4,
                               "desloc": 0, "dur": 3}]}
    O som vem da biblioteca Sonniss (CLAP escuta e escolhe; escolha guardada em escolhas.json), normalizado à
    referência da voz (viitu/mix.py) e tocado no quadro do evento com o nível "db" relativo à voz."""
    from viitu.foley import _som_sonniss
    from viitu.mix import normalizar
    out, n = [], 0
    for s, a in zip([g for g in segs if g.get("animacao")], animacoes):
        for e in s["animacao"].get("sfx", []):
            arq = str(RAIZ / e["arquivo"]) if e.get("arquivo") else _som_sonniss(e["busca"], e.get("min", 0.5), e.get("exigir"))
            if not arq:
                continue
            ev = e.get("evento")
            f = a["f0"] + (a["eventos"].get(ev, 0) if ev else 0) + int(e.get("desloc", 0) * FPS)
            nome = f"anim_sfx_{n}.mp3"
            dur = e.get("dur", 4)
            corte = pasta_tmp = pub / f"_tmp_{n}.mp3"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{e.get('ini', 0):.2f}", "-i", arq, "-t", f"{dur:.2f}",
                            "-af", f"afade=t=out:st={max(dur - 0.4, 0):.2f}:d=0.4", str(corte)], check=True)
            normalizar(corte, pub / nome, "pontual")
            corte.unlink(missing_ok=True)
            out.append({"f": max(f, 0), "som": nome, "vol": round(10 ** (e.get("db", -6) / 20), 4),
                        "dur": int(dur * FPS) + 10, "desc": e.get("desc", e.get("busca", "")),
                        "de_3d": f"{s['animacao'].get('fase', '')}:{ev or 'inicio'}"})
            n += 1
    if out:
        print("Sons do 3D:", ", ".join(f"{o['som']}@{o['f'] / FPS:.1f}s" for o in out))
    return out


def exportar_remotion(pasta: Path, segs: list[dict], palavras: list[dict], cfg: dict,
                      video: Path, audio: Path, dur: float) -> None:
    import shutil
    pub = RAIZ / "remotion" / "public"
    pub.mkdir(parents=True, exist_ok=True)
    shutil.copy(video, pub / "fundo.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(audio), "-c:a", "aac", "-b:a", "192k",
                    str(pub / "audio.m4a")], check=True)
    from viitu.mix import normalizar, ganho, espec
    if (RAIZ / "assets" / "texturas").exists():          # texturas CC0 (Poly Haven) para o 3D
        shutil.copytree(RAIZ / "assets" / "texturas", pub / "tex", dirs_exist_ok=True)
    if (RAIZ / "assets" / "modelos").exists():           # modelos 3D prontos (Sketchfab CC-BY, Poly Haven CC0)
        (pub / "modelos").mkdir(exist_ok=True)
        for g in (RAIZ / "assets" / "modelos").glob("*.glb"):
            shutil.copy(g, pub / "modelos" / g.name)
    for som in SFX.glob("*.mp3"):          # sons próprios: normalizados à referência da voz
        normalizar(som, pub / som.name, "pontual")
    # som original só de clipes livres (Pixabay/próprios): áudio de TikTok/Reels costuma ter música com direitos
    for g in segs:
        if g["clipe"].startswith(("tiktok", "bruto_", "ancora")) and "som_original" not in g:
            g["som_original"] = False
    amb = som_ambiente(pasta, segs, dur)
    from viitu.foley import escolher, mixar, x_movimento
    faixas_foley = escolher(segs, pasta, FPS)
    for f in faixas_foley:          # pan pelo lado onde a ação acontece NA TELA (vídeo final)
        f["x"] = x_movimento(video, f["f0"], f["f1"])
    print("Foley:", ", ".join(f"{f['_som']} {f['f0'] / FPS:.1f}-{f['f1'] / FPS:.1f}s pan {f['x']:.2f}" for f in faixas_foley))
    from viitu.foley import camadas
    faixas_foley = camadas(faixas_foley)
    fol = mixar(faixas_foley, FPS, dur, pasta / "saida" / "foley.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fol), "-c:a", "aac", "-b:a", "192k",
                    str(pub / "foley.m4a")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(amb), "-c:a", "aac", "-b:a", "160k",
                    str(pub / "ambiente.m4a")], check=True)
    musica = cfg.get("musica", "curioso_documentario.mp3")
    if musica.startswith("app:"):
        # música FAMOSA (com direitos): o vídeo sai SEM trilha e o dono adiciona no app do YouTube ("Adicionar som"),
        # que é licenciado para Shorts. O sidechain não alcança essa trilha: volume dela baixo no app (ver /publicar).
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "1",
                        "-q:a", "9", str(pub / "musica.mp3")], check=True)
        print(f"Trilha: SEM música no arquivo; adicionar no app do YouTube: {musica[4:]}")
    else:
        ini_mus = _inicio_musica(RAIZ / "assets" / "musica" / musica)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ini_mus:.2f}", "-i", str(RAIZ / "assets" / "musica" / musica),
                        "-c:a", "libmp3lame", "-q:a", "2", str(pasta / "saida" / "musica_crua.mp3")], check=True)
        normalizar(pasta / "saida" / "musica_crua.mp3", pub / "musica.mp3", "leito")
    kit_plano, sfx_plano = _kit_e_sfx(cfg, palavras, pub)
    destaques = {_norm(x) for x in cfg.get("destaques", [])}

    def y_legenda(f: int) -> int:
        """Na hora do botão (SE INSCREVE/COMENTA) a legenda de baixo sobe, para os dois caberem acima do nome do canal (#56)."""
        y, c = _y_legenda(f), cfg.get("cta")
        if isinstance(c, dict) and c.get("em") and y > 1080:
            c0 = palavras[achar_palavra(palavras, c["em"], 0)]["inicio"] * FPS
            if c0 - 8 <= f <= c0 + 75:
                return 1080
        return y

    def _y_legenda(f: int) -> int:
        """Legenda longe do ponto de atenção: sujeito na metade de cima → legenda embaixo."""
        seg = next((g for g in segs if g["f0"] <= f < g["f1"]), segs[-1])
        if seg.get("legenda_y"):                 # override da cena (vd046: a legenda cobria a placa do painel)
            return int(seg["legenda_y"])
        if seg.get("layout") == "inteiro":
            alvo = H / 2
        elif "_alvo_y_out" in seg:
            alvo = seg["_alvo_y_out"]
        else:
            alvo = seg.get("alvo", [0.5, 0.5])[1] * H
        # padrão dos virais do Hall: legenda no centro-inferior (logo acima da interface do YouTube);
        # só sobe para o terço de cima quando o sujeito está na parte de baixo da tela
        # formato do dono: legenda no TERÇO SUPERIOR; só desce se o sujeito estiver em cima (não cobrir o sujeito)
        v = espec()["visual"]
        return v.get("legenda_y", 560) if alvo > 760 else v.get("legenda_y_alternativa", 1250)

    plano = {
        "fps": FPS, "duracao_frames": segs[-1]["f1"],
        "palavras": [{"texto": re.sub(r"[.,:;!…]+$", "", p["palavra"]).replace("...", "").upper(),
                      "f0": round(p["inicio"] * FPS),
                      "f1": round((palavras[i + 1]["inicio"] if i + 1 < len(palavras) else dur) * FPS),
                      "destaque": _norm(p["palavra"]) in destaques,
                      "y": y_legenda(round(p["inicio"] * FPS))}
                     for i, p in enumerate(palavras)],
        "marcas": [{"f0": s["f0"] + int(s["marca_auto"].get("atraso", 0.15) * FPS), "cena_f0": s["f0"], "f1": s["f1"],
                    "pos": s["_marca_pos"], "tipo": "circulo"} for s in segs if s.get("_marca_pos")]
                  + [{"f0": s["f0"] + int((s.get("seta_atraso") or s.get("seta_auto", {}).get("atraso", 0.0)) * FPS), "cena_f0": s["f0"], "f1": s["f1"],
                      "pos": s["_seta_pos"], "tipo": "seta", **({"ang": s["seta_ang"]} if s.get("seta_ang") else {})} for s in segs if s.get("_seta_pos")],
        "cortes": [s["f0"] for s in segs[1:]],
        "tremidas": [],
        "impactos": [round(palavras[achar_palavra(palavras, t, 0)]["inicio"] * FPS)
                     for t in cfg.get("impacto_em", [])],
        "foley": [{"f0": f["f0"], "f1": f["f1"], "som": f["som"], "vol": f["vol"]} for f in faixas_foley],
        "foley_mix": True,
        "kit": kit_plano,
        "visual": {**{k: v for k, v in espec()["visual"].items() if isinstance(v, (bool, int, float))},
                   **({"v2": True} if cfg.get("visual_v2") else {}),     # estilo novo (dono 21/12): legenda branca quicando + câmera
                   **({"limpo": True} if cfg.get("estetica") == "exagero_limpo" else {})},   # estética (25/12): sem borda escura, cor de assinatura
        # volume da trilha: sob a fala / nas pausas (cfg "mix" sobrescreve) — ver logica_editor.md
        # MIXAGEM POR REGRA: ganhos tirados de edicao/especificacao.json (dB relativos à voz; viitu/mix.py)
        "mix": {k: round(10 ** (v / 20), 4) for k, v in {**espec()["mix_db"], **cfg.get("mix_db", {})}.items()},
        "sfx": sfx_plano,
        # animação explicativa própria: {"animacao": {"nome", "fase", "eventos": {evento: "palavra"}}} na cena
        "animacoes": [{"nome": s["animacao"]["nome"], "fase": s["animacao"].get("fase", ""), "f0": s["f0"], "f1": s["f1"],
                       "eventos": {k: round(palavras[achar_palavra(palavras, w, s["palavra_i"])]["inicio"] * FPS) - s["f0"]
                                   for k, w in s["animacao"].get("eventos", {}).items()},
                       # CORTES DE CÂMERA no 3D (R9, dono 24/11): troca seca de enquadramento sem reiniciar a animação
                       "cortes": [{"f": round(palavras[achar_palavra(palavras, c["em"], s["palavra_i"])]["inicio"] * FPS) - s["f0"],
                                   "zoom": c.get("zoom", 1.0), "foco": c.get("foco", [0.5, 0.5])}
                                  for c in s["animacao"].get("cortes", [])]}
                      for s in segs if s.get("animacao")],
        # o botão some ANTES do loop (vd011: o botão ficava sobre o último quadro e quebrava a emenda com o frame 0)
        # a palavra do botão é procurada a partir da 1ª cena da parte CTA (sem a marca, da PENÚLTIMA cena): vd049 tinha "omelete"
        # no começo do vídeo e o botão saiu aos 7 s, em cima do omelete do cozinheiro; vd083 tem DUAS cenas de CTA
        "cta": (lambda c: {"f0": round(palavras[achar_palavra(palavras, c["em"],
                                                               next((s["palavra_i"] for s in segs if s.get("_parte") == "CTA"),
                                                                    segs[-2]["palavra_i"] if len(segs) > 1 else 0))]["inicio"] * FPS),
                           "f1": segs[-1]["f0"] if cfg.get("loop", True) and len(segs) > 1 else None,
                           "texto": c.get("texto", "💬 COMENTA")} if isinstance(c, dict)
                else ({"f0": segs[-1]["f0"] + 6, "texto": "INSCREVA-SE"} if c else None))(cfg.get("cta", False)),   # canais: sem CTA explícito na maioria
    }
    # BALÕES (dono 22/12): notícia / fato / aviso no MEIO da tela, na frase certa, sem cobrir o sujeito nem a legenda
    plano["baloes"] = _baloes(cfg, palavras, segs, pub / "fundo.mp4", plano["palavras"])
    cta_p = plano["cta"]
    if cta_p and cta_p.get("f1") is not None and cta_p["f1"] - cta_p["f0"] < 24:
        # vd048 (14/12): a palavra do botão caía DENTRO da cena do loop → o botão durava 1 quadro e sumia
        raise SystemExit(f"CTA: o botão '{cta_p['texto']}' ficaria só {max(0, cta_p['f1'] - cta_p['f0'])} quadros na tela "
                         f"(a palavra cta.em cai na cena do loop). Escolher uma palavra da cena do CTA ou começar o loop depois.")
    # X VERMELHO / ✔ VERDE ("marca_erro": "x"|"certo", opcional "marca_em": palavra) e CONTADOR ("contador": {"ate": N,
    # "de": 0, "prefixo": "", "sufixo": "", "em": palavra}) — formatos.md §2; o som do kit entra como sfx
    vistos_g = set()
    plano["marcas_erro"], plano["contadores"] = [], []
    for s in segs:
        i0 = s.get("palavra_i", 0)
        if s.get("marca_erro") and ("me", s["em"]) not in vistos_g:
            vistos_g.add(("me", s["em"]))
            f = round(palavras[achar_palavra(palavras, s.get("marca_em", s["em"]), i0)]["inicio"] * FPS) + 3
            # some no corte da cena (vd046: o X ficava por cima do rosto na cena seguinte) e pode ir no objeto ("marca_pos": [x, y])
            plano["marcas_erro"].append({"f": f, "tipo": s["marca_erro"], "dur": max(12, min(45, s["f1"] - f)),
                                         **({"pos": s["marca_pos"]} if s.get("marca_pos") else {})})
            som = "kit_errado_mito_0.mp3" if s["marca_erro"] == "x" else "kit_certo_resposta_0.mp3"
            if (pub / som).exists():
                plano["sfx"].append({"f": f, "som": som, "vol": 0.5, "dur": 30})
        c = s.get("contador")
        if c and ("ct", s["em"]) not in vistos_g:
            vistos_g.add(("ct", s["em"]))
            i_num = achar_palavra(palavras, c.get("em", s["em"]), i0)
            f = round(palavras[i_num]["inicio"] * FPS)
            # dura as palavras do número/unidade ("até": "metros", senão 2 palavras) + 0,5 s, no máximo até o fim da cena
            i_fim = achar_palavra(palavras, c["ate_palavra"], i_num) if c.get("ate_palavra") else min(i_num + 1, len(palavras) - 1)
            f1 = min(s["f1"], round((palavras[i_fim]["fim"] + 0.5) * FPS)) if not c.get("cena_toda") else s["f1"]
            plano["contadores"].append({"f0": f, "f1": max(f1, f + 30), "de": c.get("de", 0), "ate": c["ate"],
                                        "prefixo": c.get("prefixo", ""), "sufixo": c.get("sufixo", "")})
            if (pub / "kit_ding_fato_0.mp3").exists():
                plano["sfx"].append({"f": f + 24, "som": "kit_ding_fato_0.mp3", "vol": 0.4, "dur": 30})
    plano["sfx"] += _sons_da_animacao(segs, plano["animacoes"], pub)
    _cena = _sons_da_cena(segs, palavras, pub)
    plano["sfx"] += _cena
    # TREMIDA nos efeitos de impacto (tiro, explosão, batida) — dono 24/11: "leve tremor nos momentos de impacto"
    import re as _re
    _imp = _re.compile(r"boom|firing|fire|explos|impact|blast|crash|slam|cannon|artiller", _re.I)
    plano["tremidas"] = sorted({e["f"] for e in _cena + plano.get("sfx", []) if _imp.search(str(e.get("desc", "")) + " " + str(e.get("som", "")))})
    plano["sfx"] += _hits(cfg, palavras, plano["impactos"], pub)
    from viitu.montagem import hash_cenas
    plano["_cenas_hash"] = hash_cenas(cfg)            # a entrega confere se o vídeo saiu DESTE cenas.json
    (pub / "plano.json").write_text(json.dumps(plano, ensure_ascii=False), encoding="utf-8")
    print(f"Plano Remotion exportado: {pub.relative_to(RAIZ)}/plano.json")
    from viitu.mixagem import aplicar as _mix
    _mix()                                   # sidechain + recorte de frequência: a voz nunca fica coberta


def editar(projeto: str) -> None:
    pasta = RAIZ / "projetos" / projeto
    # TRAVA: a planta da montagem (reclamações recorrentes do dono) precisa passar antes de gastar render
    from viitu.montagem import checar
    erros, avisos = checar(projeto)
    for a in avisos:
        print("  ⚠️", a)
    if erros and "--forcar" not in sys.argv:
        print("PLANTA DA MONTAGEM REPROVADA — corrigir o cenas.json (edicao/reclamacoes.md):")
        for e in erros:
            print("  ❌", e)
        sys.exit(1)
    palavras = json.loads((pasta / "palavras.json").read_text(encoding="utf-8"))
    cfg = json.loads((pasta / "cenas.json").read_text(encoding="utf-8"))
    global SEM_BORDA
    SEM_BORDA = cfg.get("estetica") == "exagero_limpo"
    (pasta / "saida" / "cenas").mkdir(parents=True, exist_ok=True)

    # CORTE FINAL SECO (dono, 24/11: queda de retenção nos últimos 5 s do vd004): o vídeo termina no ÚLTIMO SOM da voz,
    # medido no áudio (o alinhamento deixava ~0,2 s de sobra), menos a margem "corte_final_s" (0,3 s), sem cortar a palavra
    # antes do seu som real − 0,08 s. Nenhum silêncio depois da última palavra.
    _esp = json.loads((RAIZ / "edicao" / "especificacao.json").read_text(encoding="utf-8"))
    _margem = float(_esp.get("corte_final_s", 0.3))
    _bruto = subprocess.run(["ffmpeg", "-v", "error", "-i", str(pasta / "voz.mp3"), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                            capture_output=True).stdout
    _x = np.frombuffer(_bruto, np.float32)
    _e = np.array([np.sqrt(np.mean(_x[i:i + 160] ** 2)) for i in range(0, max(len(_x) - 160, 0), 160)]) if len(_x) else np.zeros(1)
    _ref = np.percentile(_e[_e > 0], 90) if (_e > 0).any() else 1.0
    _i0 = int(palavras[-1]["inicio"] * 100)
    _acima = np.where(_e[_i0:] > _ref * 10 ** (-30 / 20))[0]
    _som_real = (_i0 + _acima[-1] + 1) / 100 if len(_acima) else palavras[-1]["fim"]
    fim_audio = max(min(palavras[-1]["fim"] + 0.02 - _margem, _som_real), _som_real - 0.08, palavras[-1]["inicio"] + 0.15)
    print(f"Corte final: {palavras[-1]['fim'] + 0.02:.2f}s → {fim_audio:.2f}s (último som da voz em {_som_real:.2f}s)")
    segs = montar_linha_do_tempo(palavras, cfg, fim_audio)
    dur = segs[-1]["f1"] / FPS
    print(f"{len(segs)} cortes em {dur:.2f} s (média {dur / len(segs):.2f} s por cena)")

    for s in segs:                                     # bruto cronológico pode atravessar os cortes internos dele
        _br = cfg.get("bruto_cronologico") or []
        s["_bruto"] = s.get("clipe") in ([_br] if isinstance(_br, str) else _br) + list(cfg.get("bruto_livre", []))
    arquivos = []
    for i, s in enumerate(segs):
        arquivos.append(renderizar_cena(s, pasta, i))
        print(f"  cena {i + 1:02d} {s['t0']:6.2f}-{s['t1']:6.2f}s  {s['clipe']}"
              f"{'  [' + s['efeito'] + ']' if s.get('efeito') else ''}")

    lista = pasta / "saida" / "cenas" / "lista.txt"
    lista.write_text("".join(f"file '{a.name}'\n" for a in arquivos), encoding="utf-8")
    video = pasta / "saida" / "video_mudo.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-c", "copy", str(video)], check=True)

    if MODO_REMOTION:
        audio = pasta / "saida" / "voz_limpa.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pasta / "voz.mp3"), "-af",
                        f"atrim=0:{dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", str(audio)], check=True)
    else:
        audio = mixar_audio(pasta, segs, palavras, cfg, dur)
    destaques = {_norm(x) for x in cfg.get("destaques", [])}
    ass, srt = gerar_legendas(palavras, destaques, pasta, dur, segs)

    if MODO_REMOTION:
        exportar_remotion(pasta, segs, palavras, cfg, video, audio, dur)
        return
    base = pasta / "saida" / "short_base.mp4"
    final = pasta / "saida" / "short_final.mp4"
    comum = ["-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest",
             "-movflags", "+faststart"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(audio),
                    "-c:v", "copy", *comum, str(base)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(audio),
                    "-vf", f"ass={ass}:fontsdir={FONTES}", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "19", "-pix_fmt", "yuv420p", *comum, str(final)], check=True)
    print(f"\nPronto:\n  {final.relative_to(RAIZ)}\n  {base.relative_to(RAIZ)}\n  {srt.relative_to(RAIZ)}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("projeto")
    p.add_argument("--remotion", action="store_true", help="exporta vídeo limpo + plano para o Remotion")
    p.add_argument("--forcar", action="store_true", help="pula a trava da montagem (só com aval do dono)")
    a = p.parse_args()
    global MODO_REMOTION
    MODO_REMOTION = a.remotion
    editar(a.projeto)


if __name__ == "__main__":
    main()
