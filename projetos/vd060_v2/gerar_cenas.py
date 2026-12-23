"""vd060 v2 (dono 23/12, #50): balanço mais forte no gancho + clipes pelo universo do tema + estilo aprovado (v2)."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent
v1 = json.loads((P.parent / "vd060_pontes_medo" / "cenas.json").read_text(encoding="utf-8"))

FOX, ABC, SEV = ("tiktok_foxnews_7712157175216344350.mp4", "tiktok_abcnews_7712035729592831263.mp4",
                 "tiktok_7newsaustralia_7711998329890016519.mp4")
CAM, JET, IPP = ("tiktok_camtravelz_7709182502077811982.mp4", "tiktok_jetsetting_jacki_7696351839431822613.mp4",
                 "tiktok_alessandro.ippati_7696175604684590358.mp4")
PONTE = ["_sujeito"]
sfx = lambda nome, db, em, no, desc, dur=2.0: {"arquivo": f"biblioteca_sfx/03_foley_textura/{nome}.mp3", "db": db,
                                                "dur": dur, "desc": desc, "em": em, "no_clipe": no}
RAJADA = "gen_a_strong_gust_of_wind_howling_and_roaring_past"
RANGE = "gen_a_metal_suspension_bridge_creaking_and_rattling_in_stro"
GRADE = "gen_boots_stepping_on_a_metal_grate_walkway"
ESCADA = "gen_boots_climbing_metal_ladder_rungs_metallic_clanks"
MOSQUETAO = "gen_a_carabiner_snapping_shut_on_a_steel_cable_metallic_cli"
CORDA = "gen_a_thick_rope_being_pulled_tight_then_released_on_a"

cenas = []


def c(em, clipe, inicio, parte, sens, func, enq, zoom=(1.1, 1.3), alvo=(0.5, 0.55), ponte=False, **mais):
    s = {"em": em, "clipe": clipe, "inicio": inicio, "alvo": list(alvo), "zoom": list(zoom), "_parte": parte,
         "_sensacao": sens, "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False,
         "revisao": "manual", **mais}
    if ponte:
        s["_sujeito"] = True
    cenas.append(s)


# GANCHO: o balanço mais forte
c("O vento", SEV, 24.0, "GANCHO", "pavor", "REAL (gancho): o turista quase deitado com a ponte torcida (ÁPICE VISÍVEL: sim)",
  "AÇÃO: o homem na ponte virando", zoom=(1.3, 1.45), ponte=True,
  sfx_cena=[sfx(RAJADA, -9, "O", 24.1, "a gust of wind"), sfx(RANGE, -11, "essa", 25.0, "metal creaking")])
# INÍCIO
c("E ela", "pexels_41431180.mp4", 2.6, "INÍCIO", "vertigem", "UNIVERSO: outra ponte assustadora, de cipó sobre a água (ela nem é a única)",
  "POV: os pés na ponte estreita", zoom=(1.05, 1.22), foco=[0.59, 0.5])
c("tem três", JET, 10.05, "INÍCIO", "curiosidade", "TEASER: ela na escada colada no paredão (uma das três)", "AÇÃO: a mulher na escada",
  zoom=(1.1, 1.3), ponte=True, sfx_cena=[sfx(ESCADA, -12, "três", 10.2, "metallic clanks", 1.5)])
c("que ninguém", "pexels_35883341.mp4", 12.6, "INÍCIO", "aflição", "UNIVERSO: ponte sem fim e uma pessoa sozinha vindo",
  "POV: a ponte e a pessoa no meio", zoom=(1.05, 1.3), alvo=(0.5, 0.5))
c("Vou da", "pexels_39190312.mp4", 4.0, "INÍCIO", "adrenalina", "FRASE PARADA → UNIVERSO: equilibrista numa fita no céu (a mais braba)",
  "AÇÃO: o equilibrista balançando", zoom=(1.05, 1.25), alvo=(0.5, 0.4), foco=[0.5, 0.5])
c("A número", "pexels_13600150.mp4", 3.0, "INÍCIO", "escala", "APOIO: o paredão de Lauterbrunnen (Suíça)",
  "AÇÃO de longe: o paredão e o vale", zoom=(1.05, 1.22), alvo=(0.55, 0.45))
c("grade de", CAM, 0.2, "INÍCIO", "frio na barriga", "REAL: os pés na grade sobre o vazio", "POV: o pé na grade",
  zoom=(1.2, 1.35), ponte=True, velocidade=0.8, sfx_cena=[sfx(GRADE, -11, "grade", 0.4, "boots on grate", 1.5)])
c("Embaixo", CAM, 2.7, "INÍCIO", "vertigem", "REAL: a grade estreita balançando no alto", "POV: a grade e o buraco",
  zoom=(1.2, 1.4), ponte=True, velocidade=0.6)
c("quatrocentos", "pexels_18444530.mp4", 0.6, "INÍCIO", "altura", "UNIVERSO: pés soltos na beira do abismo (o tamanho do buraco)",
  "POV: os pés e o penhasco", zoom=(1.08, 1.25), alvo=(0.5, 0.55),
  contador={"ate": 400, "em": "quatrocentos", "ate_palavra": "metros", "sufixo": " M"})
c("E você", CAM, 5.2, "INÍCIO", "pavor", "REAL: o vale lá embaixo visto pela grade", "POV: o vale lá no fundo",
  zoom=(1.2, 1.38), ponte=True, velocidade=0.65, sfx_cena=[sfx(RAJADA, -14, "E", 5.4, "a gust of wind")])
c("a cada", "pexels_12823910.mp4", 0.5, "INÍCIO", "aflição", "UNIVERSO: andando numa passarela de grade", "POV: a grade passando embaixo",
  zoom=(1.1, 1.3), sfx_cena=[sfx(GRADE, -11, "a", 0.6, "boots on grate", 1.5)])
c("O pulo", "pexels_41285303.mp4", 1.0, "INÍCIO", "alívio", "APOIO: escalador de capacete preso no cabo", "AÇÃO: o escalador na parede",
  zoom=(1.35, 1.55), alvo=(0.45, 0.7), foco=[0.34, 0.5])
c("preso", "pexels_8727846.mp4", 8.0, "INÍCIO", "segurança", "DETALHE: os mosquetões no cinto", "CLOSE: os mosquetões",
  zoom=(1.05, 1.25), alvo=(0.45, 0.6), sfx_cena=[sfx(MOSQUETAO, -8, "preso", 8.1, "a pen click", 1.2)])
c("Escorregou", "pexels_39190312.mp4", 12.1, "INÍCIO", "susto", "UNIVERSO: o equilibrista escorrega e a corda segura (a frase em imagem)",
  "AÇÃO: a queda presa pela corda", zoom=(1.05, 1.18), alvo=(0.5, 0.5), foco=[0.43, 0.5], acao_continua="a queda até a corda segurar",
  sfx_cena=[sfx(CORDA, -8, "Escorregou", 12.6, "a rubber stretch", 1.5)])
c("o susto", CAM, 9.0, "INÍCIO", "respiro", "REAL: o vale e o paredão depois do susto", "AÇÃO de longe: o vale",
  zoom=(1.15, 1.3), ponte=True)
# MEIO — número 2
c("A número", IPP, 3.55, "MEIO", "espanto", "REAL: a montanha com a passarela da escada do céu", "AÇÃO de longe: a montanha",
  zoom=(1.15, 1.32), ponte=True, velocidade=0.8)
c("é uma", IPP, 7.6, "MEIO", "absurdo", "REAL: a escada deitada no céu com gente andando", "AÇÃO de longe: as pessoas na escada",
  zoom=(1.2, 1.4), alvo=(0.5, 0.4), ponte=True, sfx_cena=[sfx(RAJADA, -12, "é", 7.8, "a gust of wind")])
c("São cento", JET, 80.0, "MEIO", "escala", "REAL: a escada sumindo nas nuvens", "AÇÃO de longe: a escada", ponte=True,
  zoom=(1.1, 1.3), contador={"ate": 168, "em": "cento", "ate_palavra": "metros", "sufixo": " M"},
  sfx_cena=[sfx(ESCADA, -11, "São", 80.2, "metallic clanks", 1.5)])
c("de degrau", JET, 99.6, "MEIO", "vertigem", "REAL: os degraus entre os paredões vistos de perto", "POV: os degraus no vazio",
  zoom=(1.1, 1.28), ponte=True)
c("Ela fica", "pixabay_267749.mp4", 2.0, "MEIO", "grandeza", "UNIVERSO: os pilares de pedra de Zhangjiajie", "AÇÃO de longe: os pilares",
  zoom=(1.05, 1.22), alvo=(0.5, 0.45))
c("mil e", JET, 117.4, "MEIO", "conquista", "REAL: ela bate o sino lá no topo", "AÇÃO: a mulher e o sino", ponte=True,
  zoom=(1.12, 1.3), contador={"ate": 1500, "em": "mil", "ate_palavra": "metros", "sufixo": " M"})
c("meio das", "pixabay_347325.mp4", 8.0, "MEIO", "deslumbre", "UNIVERSO: mar de nuvens laranja entre os picos", "AÇÃO de longe: as nuvens",
  zoom=(1.05, 1.22), alvo=(0.45, 0.5))
c("O passeio", JET, 105.0, "MEIO", "cansaço", "REAL: ela agarrada na escada, sem pressa", "AÇÃO: a mulher na escada", ponte=True,
  zoom=(1.2, 1.38), sfx_cena=[sfx(ESCADA, -11, "O", 105.2, "metallic clanks", 1.5)])
c("com o", JET, 83.3, "MEIO", "pavor", "REAL: as pernas soltas sobre o vazio", "POV: os pés no vazio", ponte=True,
  zoom=(1.1, 1.3), velocidade=0.9, sfx_cena=[sfx(RAJADA, -14, "com", 83.6, "a gust of wind")])
# MEIO — número 1
c("Só que", "pexels_17554058.mp4", 4.0, "MEIO", "virada", "UNIVERSO: as árvores dobrando no vendaval (o vento chegando)",
  "AÇÃO: as árvores dobrando", zoom=(1.08, 1.25), alvo=(0.55, 0.5), sfx_cena=[sfx(RAJADA, -9, "Só", 4.2, "a gust of wind")])
c("chega perto", SEV, 27.0, "MEIO", "ameaça", "REAL: a ponte torta de novo com o turista agarrado", "AÇÃO: o homem na ponte torta",
  zoom=(1.3, 1.45), ponte=True, sfx_cena=[sfx(RANGE, -11, "chega", 27.1, "metal creaking")])
c("A número", "pexels_39730323.mp4", 5.0, "MEIO", "expectativa", "UNIVERSO: os picos de Torres del Paine (onde fica)",
  "AÇÃO de longe: os picos", zoom=(1.05, 1.25), alvo=(0.5, 0.45))
c("e esse", FOX, 5.5, "MEIO", "peso", "REAL: o turista de costas com a mochila enorme", "AÇÃO: o homem de costas",
  zoom=(1.45, 1.6), alvo=(0.45, 0.4), ponte=True)
c("uma mochila", FOX, 8.6, "MEIO", "esforço", "REAL: ele se equilibrando com a mochila", "CLOSE: a mochila",
  zoom=(1.6, 1.75), alvo=(0.45, 0.42), ponte=True, contador={"ate": 18, "em": "dezoito", "ate_palavra": "quilos", "sufixo": " KG"},
  sfx_cena=[sfx(GRADE, -11, "uma", 8.9, "footsteps on metal", 1.5)])
c("No meio", FOX, 11.5, "MEIO", "tensão", "REAL: no meio da ponte, abrindo as pernas", "AÇÃO: o homem no meio", zoom=(1.45, 1.6),
  alvo=(0.45, 0.42), ponte=True)
c("a rajada", SEV, 1.4, "MEIO", "pavor", "REAL + NOTÍCIA: a ponte virando de lado (o cartão cobre a legenda da TV)",
  "AÇÃO: a ponte torta", zoom=(1.3, 1.45), ponte=True,
  sfx_cena=[sfx(RAJADA, -8, "a", 1.5, "a gust of wind"), sfx(RANGE, -11, "virou", 2.6, "metal creaking")])
c("Ele ficou", SEV, 9.3, "MEIO", "aflição", "REAL: a mão agarrada no poste do cabo", "CLOSE: a mão no cabo", zoom=(1.3, 1.45),
  alvo=(0.55, 0.45), ponte=True, sfx_cena=[sfx(RANGE, -11, "Ele", 9.5, "metal creaking")])
c("igual roupa", "pixabay_27178.mp4", 1.5, "MEIO", "humor", "PIADA LITERAL: roupa no varal sacudindo na ventania",
  "AÇÃO: a roupa voando", zoom=(1.1, 1.32), alvo=(0.45, 0.45), foco=[0.28, 0.5],
  sfx_cena=[sfx(RAJADA, -13, "igual", 1.7, "wind flapping")])
c("A namorada", "pexels_34964337.mp4", 0.4, "MEIO", "contraste", "UNIVERSO: casal passando tranquilo numa ponte",
  "AÇÃO: o casal andando", zoom=(1.2, 1.4), alvo=(0.5, 0.65))
c("com o", FOX, 33.05, "MEIO", "calma", "REAL: a ponte calma vista de longe", "AÇÃO de longe: a ponte", zoom=(1.3, 1.45),
  alvo=(0.45, 0.45), ponte=True)
c("Mas ali", ABC, 43.5, "MEIO", "virada", "REAL: a câmera sacode com a ventania", "POV: a ponte sacudindo", zoom=(1.3, 1.45),
  alvo=(0.45, 0.55), ponte=True, sfx_cena=[sfx(RANGE, -11, "Mas", 43.7, "metal creaking")])
c("cem por", "pexels_13930910.mp4", 3.5, "MEIO", "alerta", "UNIVERSO: o medidor de vento girando feito doido",
  "CLOSE: o medidor girando", zoom=(1.1, 1.3), foco=[0.486, 0.5], suave_ok="fundo desfocado de propósito; o medidor está nítido",
  contador={"ate": 100, "em": "cem", "ate_palavra": "hora", "sufixo": " KM/H"},
  sfx_cena=[sfx(RAJADA, -9, "cem", 3.6, "a gust of wind")])
c("O caboclo", FOX, 27.2, "MEIO", "alívio", "REAL: o turista chegando lá longe", "AÇÃO de longe: o homem chegando",
  zoom=(1.45, 1.65), alvo=(0.45, 0.33), ponte=True)
c("e o guarda", "pexels_13039628.mp4", 28.0, "MEIO", "desfecho", "UNIVERSO: cancela fechada na trilha", "AÇÃO: a cancela",
  zoom=(1.05, 1.2), alvo=(0.5, 0.45), foco=[0.37, 0.5])
# CTA e FINAL
c("E aí", ABC, 29.0, "CTA", "dúvida", "REAL: a ponte inteira e o turista no meio", "POV: a ponte até o fundo", zoom=(1.3, 1.45),
  alvo=(0.45, 0.5), ponte=True, sfx_cena=[sfx(RANGE, -12, "E", 29.2, "metal creaking")])
c("esperava", FOX, 14.5, "CTA", "provocação", "REAL: ele parado, agarrado, esperando", "AÇÃO: o homem parado", zoom=(1.55, 1.7),
  alvo=(0.45, 0.42), ponte=True)
c("Comenta", ABC, 17.0, "FINAL", "expectativa", "REAL (loop): o turista começando a atravessar", "AÇÃO: o homem entrando na ponte",
  zoom=(1.3, 1.45), alvo=(0.5, 0.55), ponte=True, sfx_cena=[sfx(RAJADA, -13, "Comenta", 17.3, "a gust of wind")])

cfg = {k: v for k, v in v1.items() if k not in ("cenas", "_versao")}
cfg.update({
    "_versao": "v2 23/12 (#50): balanço mais forte no gancho, clipes pelo universo do tema, estilo aprovado (legenda branca, balões, mistério)",
    "musica": "misterio/subida_2.mp3",
    "visual_v2": True,
    "som_v2": {"musica_alvo_db": -11, "whoosh_em": ["número três", "número dois", "Só que", "número um"],
               "sfx_passa_baixa": 6500, "sfx_manter": ["strong_gust", "carabiner", "thick_rope", "suspension_bridge_creaking"],
               "sfx_db": -2, "transicao": {"sons": ["pop_macio", "clique_seco"], "repete": 3, "db": -11}},
    "bruto_livre": v1["bruto_livre"] + ["pexels_39190312.mp4"],
    "baloes": [
        {"tipo": "fato", "em": "tem três", "dur": 2.2, "data": "PONTES DO MEDO", "titulo": "TOP 3"},
        {"tipo": "fato", "em": "número três", "dur": 1.9, "data": "SUÍÇA", "titulo": "Nº 3"},
        {"tipo": "fato", "em": "número dois", "dur": 2.2, "data": "CHINA", "titulo": "Nº 2"},
        {"tipo": "fato", "em": "número um", "dur": 1.7, "data": "PATAGÔNIA · CHILE", "titulo": "Nº 1"},
        {"tipo": "noticia", "em": "a rajada", "dur": 2.4, "data": "CHILE · NOV 2026",
         "titulo": "Vento quase derruba turista de ponte na Patagônia", "fonte": "Fox News", "y": 1120},
        {"tipo": "aviso", "em": "fechou a", "dur": 1.6, "titulo": "FECHADO", "data": "PASSAGEM INTERDITADA", "y": 1250},
    ],
    "creditos_descricao": "Imagens: Patagônia — filmagem de Martín Esteban González López (via Storyful), exibida por 7NEWS, ABC News e Fox News (TikTok); Suíça — @camtravelz (TikTok); China — @alessandro.ippati e @jetsetting_jacki (TikTok). Apoio (Pexels): Tom Shutkin, Official Youth, Fábio Rocha, SwissHumanity Stories, Mike Derkach, Kmeel.com, Jędrzej Koralewski, Katya Wolf, Ünal Karabiber, Marek Piwnicki, Anil Sharma, Olavi Anttila, Darina Evstafeva. (Pixabay): TungArt7, doktorkleinmusic, MabelAmber. Música: mistério, ElevenLabs. Sons: ElevenLabs. Fatos: Euronews, ABC News, CNN, China Daily, Swissactivities.",
})
cfg.pop("destaques_amarelos", None)
for s in cenas:                                   # R14: trechos olhados quadro a quadro (23/12)
    if (s["clipe"], s["inicio"]) in {(SEV, 24.0), (SEV, 27.0), (SEV, 1.4), (CAM, 2.7), (CAM, 5.2), (JET, 105.0), (ABC, 43.5)}:
        s["trecho_conferido"] = "olhado quadro a quadro: sem corte interno (a triagem confunde o balanço com corte)"
# enquadramento conferido na prévia (23/12): sem logo nem legenda de TV, balão sem tampar ninguém
AJUSTES = {
    (SEV, 24.0): {"alvo": [0.5, 0.56]},
    (JET, 10.05): {"alvo": [0.5, 0.42]},
    (FOX, 5.5): {"alvo": [0.6, 0.56]},
    (FOX, 8.6): {"alvo": [0.66, 0.55]},
    (FOX, 11.5): {"alvo": [0.6, 0.65]},
    (FOX, 14.5): {"zoom": [1.65, 1.8], "alvo": [0.5, 0.54]},   # nome do cinegrafista fora (saía pela metade)
    (FOX, 27.2): {"alvo": [0.52, 0.52]},
    (SEV, 9.3): {"zoom": [1.6, 1.75], "alvo": [0.6, 0.4]},
    (FOX, 33.05): {"clipe": ABC, "inicio": 6.5, "zoom": [1.3, 1.45], "alvo": [0.45, 0.45]},
    (SEV, 1.4): {"clipe": FOX, "inicio": 35.9, "zoom": [1.6, 1.75], "alvo": [0.33, 0.25],
                 "_funcao": "REAL + NOTÍCIA: a ponte vira quase de lado (ÁPICE VISÍVEL: sim)",
                 "sfx_cena": [sfx(RAJADA, -8, "a", 36.0, "a gust of wind"), sfx(RANGE, -11, "virou", 37.0, "metal creaking")]},
}
for s in cenas:
    novo = AJUSTES.get((s["clipe"], s["inicio"]))
    if novo:
        s.update(novo)
    if (s["clipe"], s["inicio"]) == (FOX, 35.9):
        s["trecho_conferido"] = "olhado quadro a quadro: sem corte interno (a triagem confunde o balanço com corte)"
baloes = {b["em"]: b for b in cfg["baloes"]}
baloes["tem três"].update(y=780, dur=1.9)
baloes["a rajada"].update(y=1150, legenda_y=1480)
fecho = baloes["fechou a"]
fecho.update(em="o guarda", dur=2.2)
cfg["cenas"] = cenas
(P / "cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(cenas), "cenas")
