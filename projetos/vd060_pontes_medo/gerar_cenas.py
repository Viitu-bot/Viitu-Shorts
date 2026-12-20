import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
RAJADA = (F + "gen_a_strong_gust_of_wind_howling_and_roaring_past.mp3", -9, 2.0, "a gust of wind")              # earshot 20/12: strong
RANGE = (F + "gen_a_metal_suspension_bridge_creaking_and_rattling_in_stro.mp3", -11, 2.0, "metal creaking")     # earshot 20/12: strong
PASSOS = (F + "gen_boots_stepping_on_a_metal_grate_walkway.mp3", -11, 1.5, "footsteps on metal")               # earshot 20/12: plausible
CLIQUE = (F + "gen_a_carabiner_snapping_shut_on_a_steel_cable_metallic_cli.mp3", -10, 0.8, "a pen click")       # soa como clique curto
DEGRAU = (F + "gen_boots_climbing_metal_ladder_rungs_metallic_clanks.mp3", -11, 1.5, "metallic clanks")        # earshot 20/12: strong

# Brutos (filmagem crua de turista, sem narração; áudio original desligado; crédito na descrição)
AB = "tiktok_abcnews_7712035729592831263.mp4"            # Patagônia (vídeo do turista, repost ABC News) 10,7 mi
SE = "tiktok_7newsaustralia_7711998329890016519.mp4"     # Patagônia (repost 7NEWS) 11,2 mi
FX = "tiktok_foxnews_7712157175216344350.mp4"            # Patagônia (repost Fox News) 17,4 mi
SU = "tiktok_camtravelz_7709182502077811982.mp4"         # Suíça, via ferrata de Mürren (POV na grade) 829 mil
AL = "tiktok_alessandro.ippati_7696175604684590358.mp4"  # China, escada do céu 12,6 mi
JK = "tiktok_jetsetting_jacki_7696351839431822613.mp4"   # China, escada do céu (vlog; só os planos sem rosto)
VF = "pexels_35218744.mp4"                               # via ferrata: gente presa no cabo no paredão (Ani Kameraj, Pexels)
LB = "pexels_14866029.mp4"                               # paredão de Lauterbrunnen, Suíça (Edward Rode, Pexels)
NU = "pixabay_385520.mp4"                                # pilares de Zhangjiajie na neblina (Razzak_100, Pixabay)

# zoom ≥ 1,3 com alvo y ≥ 0,6 nos reposts de TV: corta os logos do topo e a faixa lateral
TV = dict(alvo=[0.45, 0.6], zoom=[1.3, 1.45])


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, foley="vento_calmo", **kw):
    zoom = [zoom[0], round(max(zoom[1], zoom[0] + 0.15), 2)]     # R16: a câmera anda ≥ 0,12 até o alvo
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    # GANCHO — a ponte torcendo com o turista (o quadro mais forte do vídeo)
    real("O vento", AB, 36.3, TV["alvo"], TV["zoom"], "GANCHO", "pavor",
         "REAL (gancho): a ponte pênsil torcendo de lado com o turista agarrado (ÁPICE VISÍVEL: sim)",
         "AÇÃO de longe: a ponte virando com o homem (centro = o homem)", sfx=RAJADA, sfx_t=0.1, _sujeito=True),
    # INÍCIO — a promessa da lista
    real("E ela", FX, 18.3, TV["alvo"], TV["zoom"], "INÍCIO", "tensão",
         "REAL: o turista de mochila agarrado nos cabos da ponte balançando", "AÇÃO: o homem nos cabos (centro = o homem)",
         sfx=RANGE, sfx_t=0.2, _sujeito=True),
    real("tem três", VF, 0.2, [0.5, 0.45], [1.05, 1.2], "INÍCIO", "aflição",
         "APOIO: fila de gente agarrada no cabo do paredão (ninguém atravessa tranquilo)", "AÇÃO de longe: as pessoas no paredão (centro = a fila)"),
    real("Vou da", JK, 62.6, [0.5, 0.5], [1.15, 1.3], "INÍCIO", "vertigem",
         "REAL: alguém pendurado entre cabos em cima do vazio (amostra do que vem)", "AÇÃO de longe: a pessoa nos cabos (centro = a pessoa)",
         velocidade=0.7, trecho_conferido="62,57–64,27 s (cortes detectados): a cena usa 62,6–64,2", _sujeito=True),
    # Nº 3 — SUÍÇA (via ferrata de Mürren)
    real("A número três", LB, 0.5, [0.5, 0.5], [1.05, 1.2], "INÍCIO", "escala",
         "APOIO: o paredão de Lauterbrunnen com a cachoeira (a Suíça, onde fica a ponte)", "AÇÃO de longe: o paredão (centro = a cachoeira)"),
    real("grade de", SU, 0.2, [0.5, 0.55], [1.1, 1.25], "INÍCIO", "frio na barriga",
         "REAL: POV dos pés na grade de metal estreitinha, a ponte na frente", "POV: os pés na grade (centro = a grade)",
         velocidade=0.8, sfx=PASSOS, sfx_t=0.2, _sujeito=True),
    real("Embaixo", SU, 2.7, [0.5, 0.55], [1.1, 1.25], "INÍCIO", "vertigem",
         "REAL: a grade inclina e aparece o cânion lá embaixo (o buraco de 400 m)", "POV: a grade e o vazio (centro = o vão)",
         velocidade=0.6, trecho_conferido="2,6–4,0 s: a câmera vira para o vão de propósito (conferido quadro a quadro, sem corte)", _sujeito=True),
    real("quatrocentos", LB, 5.0, [0.5, 0.55], [1.1, 1.25], "INÍCIO", "escala",
         "APOIO: o paredão de 400 m de Lauterbrunnen com a cachoeira caindo (o tamanho do buraco)", "AÇÃO de longe: o paredão e a cachoeira (centro = a queda)",
         contador={"ate": 400, "em": "quatrocentos", "ate_palavra": "metros", "sufixo": " M"}),
    real("E você enxerga", SU, 5.2, [0.5, 0.5], [1.1, 1.25], "INÍCIO", "pavor",
         "REAL: o vale lá embaixo visto de cima do paredão (o que você vê pelos furinhos)", "POV: o vale lá embaixo (centro = o fundo)",
         velocidade=0.65, trecho_conferido="corte detectado em 6,67 s; a cena usa 5,2–6,55", sfx=(RAJADA[0], -14, 1.5, RAJADA[3]), sfx_t=0.2),
    real("a cada passo", VF, 3.2, [0.5, 0.55], [1.1, 1.25], "INÍCIO", "aflição",
         "APOIO: os pés andando devagar no paredão, a mão no cabo", "AÇÃO: a pessoa dando o passo (centro = os pés)", sfx=PASSOS, sfx_t=0.1),
    real("O pulo", VF, 6.5, [0.5, 0.45], [1.1, 1.25], "INÍCIO", "alívio",
         "APOIO: o grupo preso no cabo de aço do paredão (o pulo do gato)", "AÇÃO: as mãos no cabo (centro = o cabo)"),
    real("preso num", VF, 9.5, [0.5, 0.5], [1.1, 1.25], "INÍCIO", "segurança",
         "APOIO: as pessoas presas no cabo de aço no paredão (o que te segura)", "MÃO: as mãos no cabo (centro = o cabo)",
         sfx=CLIQUE, sfx_t=0.4),
    real("Escorregou", JK, 45.3, [0.5, 0.5], [1.15, 1.3], "INÍCIO", "susto",
         "REAL: alguém pendurado no paredão, o cabo segurando", "AÇÃO: a pessoa presa no cabo (centro = a pessoa)",
         trecho_conferido="42,97–48,6 s (cortes detectados): a cena usa 45,3–47,1", sfx=RANGE, sfx_t=0.3, _sujeito=True),
    real("o susto", SU, 9.0, [0.5, 0.5], [1.1, 1.25], "INÍCIO", "respiro",
         "REAL: o vale da Suíça lá de cima (o susto que fica)", "POV: o vale (centro = o fundo)",
         trecho_conferido="9,0–10,4 s: antes do letreiro que entra aos 11 s"),
    # Nº 2 — CHINA (escada do céu, monte Qixing, Zhangjiajie)
    real("A número dois", AL, 3.55, [0.5, 0.5], [1.15, 1.3], "MEIO", "espanto",
         "REAL: a escada colorida grudada no paredão da montanha", "AÇÃO de longe: a escada no paredão (centro = a escada)",
         velocidade=0.8, foley="vento_calmo", _sujeito=True),
    real("é uma escada", AL, 7.6, [0.5, 0.45], [1.15, 1.3], "MEIO", "absurdo",
         "REAL: a escada deitada no céu entre dois picos, com gente andando (ÁPICE VISÍVEL: sim)", "AÇÃO de longe: as pessoas na escada (centro = a escada)",
         sfx=RAJADA, sfx_t=0.2, foley="vento_calmo", _sujeito=True),
    real("São cento", JK, 78.2, [0.5, 0.45], [1.15, 1.3], "MEIO", "escala",
         "REAL: a escada sumindo na neblina com gente pendurada", "AÇÃO de longe: a escada na neblina (centro = a escada)",
         trecho_conferido="77,97–83,03 s (cortes detectados)", sfx=DEGRAU, sfx_t=0.3, foley="vento_calmo", _sujeito=True),
    real("de degrau", JK, 99.6, [0.5, 0.45], [1.15, 1.3], "MEIO", "vertigem",
         "REAL: os degraus saindo do paredão para dentro da nuvem", "AÇÃO de longe: a escada saindo do paredão (centro = a escada)",
         trecho_conferido="93,77–102,13 s (cortes detectados)", foley="vento_calmo", _sujeito=True),
    real("Ela fica", NU, 1.0, [0.5, 0.5], [1.05, 1.2], "MEIO", "grandeza",
         "APOIO: os paredões de Zhangjiajie no meio da neblina (a altitude)", "AÇÃO de longe: os pilares na neblina (centro = os pilares)",
         foley="vento_calmo"),
    real("mil e quinhentos", JK, 117.0, [0.5, 0.5], [1.15, 1.3], "MEIO", "vertigem",
         "REAL: a moça pendurada na escada colada no paredão, a floresta lá embaixo", "AÇÃO: a moça na escada (centro = a moça)",
         trecho_conferido="116,75–119,7 s (cortes detectados): a cena usa 117,0–119,1", foley="vento_calmo", _sujeito=True),
    real("meio das nuvens", NU, 7.0, [0.5, 0.5], [1.05, 1.2], "MEIO", "deslumbre",
         "APOIO: os picos de Zhangjiajie aparecendo no meio das nuvens", "AÇÃO de longe: os picos na nuvem (centro = os picos)",
         sfx=(RAJADA[0], -14, 1.5, RAJADA[3]), sfx_t=0.2, foley="vento_calmo"),
    real("O passeio", JK, 107.0, [0.5, 0.5], [1.15, 1.3], "MEIO", "cansaço",
         "REAL: alguém subindo degrau por degrau no paredão", "AÇÃO: a pessoa na escada (centro = a pessoa)",
         trecho_conferido="106,77–116,63 s (cortes detectados)", sfx=DEGRAU, sfx_t=0.4, foley="vento_calmo", _sujeito=True),
    real("com o vazio", JK, 83.3, [0.5, 0.55], [1.15, 1.3], "MEIO", "pavor",
         "REAL: POV dos pés pendurados com o vazio lá embaixo (ÁPICE VISÍVEL: sim)", "POV: os pés no vazio (centro = os pés)",
         velocidade=0.9, trecho_conferido="83,03–87,0 s (cortes detectados): a cena usa 83,3–85,7", sfx=(RAJADA[0], -14, 1.5, RAJADA[3]), sfx_t=0.3,
         foley="vento_calmo", _sujeito=True),
    # VIRADA — volta para a ponte do gancho
    real("Só que", SE, 24.0, [0.45, 0.6], [1.3, 1.45], "MEIO", "virada",
         "REAL: a ponte da Patagônia balançando com o turista (a número um)", "AÇÃO de longe: o homem na ponte torta (centro = o homem)",
         trecho_conferido="23,87–29,9 s (cortes detectados): a cena usa 24,0–25,4", sfx=RANGE, sfx_t=0.2, _sujeito=True),
    real("chega perto", AB, 29.2, TV["alvo"], TV["zoom"], "MEIO", "ameaça",
         "REAL: a ponte da Patagônia comprida e fina no meio do paredão", "AÇÃO de longe: o homem pequeno na ponte (centro = o homem)", _sujeito=True),
    # Nº 1 — PATAGÔNIA
    real("A número um", AB, 10.8, TV["alvo"], TV["zoom"], "MEIO", "expectativa",
         "REAL: o turista no meio da ponte, o paredão atrás", "AÇÃO de longe: o homem na ponte (centro = o homem)", _sujeito=True),
    real("e esse alemão", FX, 5.5, [0.45, 0.6], [1.3, 1.45], "MEIO", "peso",
         "REAL: o turista de costas com a mochila enorme, segurando os cabos", "AÇÃO: o homem de costas com a mochila (centro = a mochila)",
         _sujeito=True),
    real("uma mochila", FX, 8.6, [0.45, 0.6], [1.3, 1.45], "MEIO", "esforço",
         "REAL: o turista se equilibrando com a mochila enorme na ponte balançando", "AÇÃO: a mochila nas costas (centro = a mochila)",
         contador={"ate": 18, "em": "dezoito", "ate_palavra": "quilos", "sufixo": " KG"}, sfx=PASSOS, sfx_t=0.3, _sujeito=True),
    real("No meio da ponte", FX, 11.5, [0.45, 0.6], [1.3, 1.45], "MEIO", "tensão",
         "REAL: a ponte começa a balançar debaixo dele", "AÇÃO: o homem se equilibrando (centro = o homem)", _sujeito=True),
    real("a rajada chegou", SE, 27.0, [0.45, 0.6], [1.3, 1.45], "MEIO", "pavor",
         "REAL: a rajada vira a ponte de lado com ele em cima (ÁPICE VISÍVEL: sim)", "AÇÃO de longe: a ponte torta (centro = o homem)",
         trecho_conferido="23,87–29,9 s (cortes detectados): a cena usa 27,0–29,3", sfx=RAJADA, sfx_t=0.1, _sujeito=True),
    real("Ele ficou", SE, 9.3, [0.6, 0.38], [1.6, 1.75], "MEIO", "aflição",
         "REAL: as mãos agarradas no poste da ponte", "CLOSE: as mãos no poste (centro = as mãos)",
         trecho_conferido="4,93–11,9 s (cortes detectados): a cena usa 9,3–10,9; zoom 1,6 tira a legenda de baixo e o logo", sfx=RANGE, sfx_t=0.2, _sujeito=True),
    real("igual roupa", AB, 39.5, TV["alvo"], TV["zoom"], "MEIO", "humor",
         "REAL: o homem pendurado na ponte torta, igual roupa no varal", "AÇÃO de longe: o homem na ponte torta (centro = o homem)",
         sfx=(RAJADA[0], -13, 1.5, RAJADA[3]), sfx_t=0.2, _sujeito=True),
    real("A namorada", AB, 6.3, TV["alvo"], TV["zoom"], "MEIO", "contraste",
         "REAL: a ponte parada, o turista andando de boa no começo", "AÇÃO de longe: o homem andando (centro = o homem)", _sujeito=True),
    real("com o vento", FX, 33.05, [0.45, 0.6], [1.3, 1.45], "MEIO", "calma",
         "REAL: a ponte reta e quieta lá na frente (o vento calminho)", "AÇÃO de longe: o homem andando (centro = o homem)",
         trecho_conferido="33,0–34,45 s (cortes detectados)", _sujeito=True),
    real("Mas ali", AB, 22.0, TV["alvo"], TV["zoom"], "MEIO", "virada",
         "REAL: de costas, ele trava segurando os dois cabos", "AÇÃO: o homem segurando os cabos (centro = o homem)",
         sfx=RANGE, sfx_t=0.2, _sujeito=True),
    real("cem por", AB, 42.4, TV["alvo"], TV["zoom"], "MEIO", "pavor",
         "REAL: a ponte torcendo de novo com a rajada", "AÇÃO de longe: a ponte torta (centro = o homem)",
         contador={"ate": 100, "em": "cem", "ate_palavra": "hora", "sufixo": " KM/H"}, sfx=RAJADA, sfx_t=0.1, _sujeito=True),
    real("O caboclo", FX, 27.2, [0.45, 0.6], [1.3, 1.45], "MEIO", "alívio",
         "REAL: o turista chegando no fim da ponte, lá longe", "AÇÃO de longe: o homem andando (centro = o homem)", _sujeito=True),
    real("e o guarda", AB, 52.0, TV["alvo"], TV["zoom"], "MEIO", "desfecho",
         "REAL: a ponte vista de trás, vazia na frente dele (a passagem fechada depois)", "AÇÃO de longe: a ponte (centro = a ponte)",
         sfx=PASSOS, sfx_t=0.3, _sujeito=True),
    # CTA — a pergunta com a prova ainda na tela
    real("E aí", SE, 31.0, [0.45, 0.6], [1.3, 1.45], "CTA", "dúvida",
         "REAL (prova na tela): a ponte torta com ele agarrado", "AÇÃO de longe: o homem na ponte (centro = o homem)",
         trecho_conferido="29,9 s em diante (corte detectado em 29,9)", sfx=RANGE, sfx_t=0.2, _sujeito=True),
    real("esperava", FX, 14.5, [0.45, 0.6], [1.3, 1.45], "CTA", "provocação",
         "REAL (prova na tela): de costas, segurando os cabos, esperando o vento", "AÇÃO: o homem parado nos cabos (centro = o homem)",
         _sujeito=True),
    # FINAL — loop: ele entrando na ponte; o próximo quadro é a ponte torcendo
    real("Comenta", AB, 17.0, TV["alvo"], TV["zoom"], "FINAL", "expectativa",
         "loop: o turista de costas entrando no meio da ponte (o próximo quadro é a ponte torcendo do gancho)",
         "AÇÃO: o homem andando de costas (centro = o homem)", sfx=(RAJADA[0], -13, 1.5, RAJADA[3]), sfx_t=0.3, _sujeito=True),
]

cfg = {
    "_versao": "v1 20/12: F6 top 3 (formato d'A Vida, 60–90 s) — 3 pontes que dão medo (Suíça, China, Patagônia); brutos do TikTok + apoio Pexels/Pixabay; CTA pergunta; loop no turista entrando na ponte",
    "formato": "recorde_historia",
    "impacto_em": ["Só que"],
    "destaques": ["vento", "três", "grade", "quatrocentos", "furinhos", "cabo", "escada", "nuvens", "número", "dezoito",
                  "rajada", "varal", "cem", "guarda"],
    "musica": "jogo_antigo/tensao_perigo/chefe_masmorra_kevin_macleod.mp3",
    "cta": {"em": "esperava", "texto": "💬 COMENTA"},
    "cta_tipo": "pergunta",
    "sujeito": {"nome": "as 3 pontes que dão medo (e o turista na ponte da Patagônia)", "tipo": "coisa"},
    "sujeito_real_fonte": "filmagem crua dos turistas: Patagônia (Henry Thomas, via 7NEWS/ABC News/Fox News no TikTok), Suíça (@camtravelz), China (@alessandro.ippati, @jetsetting_jacki)",
    "bruto_livre": [AB, SE, FX, SU, AL, JK, VF, LB, NU],
    "sem_3d": "teste F6 top 3 (dono 20/12): imagem real das 3 pontes, como A Vida é uma Maravilha",
    "revisao_pt_ok": "revisão manual do Claude (20/12): texto sem erro de português; dono pediu produção automática",
    "creditos_descricao": ("Imagens: Patagônia — vídeo do turista Henry Thomas, via 7NEWS, ABC News e Fox News (TikTok); "
                           "Suíça — @camtravelz (TikTok); China — @alessandro.ippati e @jetsetting_jacki (TikTok). "
                           "Apoio: Ani Kameraj e Edward Rode (Pexels); Razzak_100 (Pixabay). "
                           "Música: \"8bit Dungeon Boss\" Kevin MacLeod (incompetech.com), licença CC BY 4.0. Sons: ElevenLabs. "
                           "Fatos: Euronews, ABC News, CNN, China Daily, Swissactivities."),
    "excecao_dono": {
        "teste_formatos": "F6 top 3 60–90 s — dono 20/12 (formatos d'A Vida, dados/experimentos.md Rodada 2)",
        "bruto_de_terceiro": "BÍBLIA §0j ampliada 20/12: vários brutos virais crus do TikTok (filmagem de turista), transformados; logos de TV cortados no zoom; áudio original desligado; crédito na descrição",
        "loop_visual": "último clipe = o mesmo do gancho (outro momento): o turista entrando na ponte; o primeiro quadro é a ponte torcendo",
    },
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
