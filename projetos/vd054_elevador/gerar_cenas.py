import json
F = "biblioteca_sfx/03_foley_textura/"; T = "biblioteca_sfx/02_transicoes_sutis/"
SNAP = (F + "gen_a_steel_elevator_cable_snapping_with_a_sharp_metallic_.mp3", -8, 1.0, "a metallic clang")
CRASH = (F + "gen_a_small_toy_car_crashing_into_a_brick_wall_with_crunch.mp3", -8, 1.2, "a car crash")
GRIND = (F + "gen_metal_brake_shoes_grinding_hard_against_a_steel_rail_w.mp3", -9, 1.2, "metal grinding screech")
RATCH = (F + "gen_a_metal_flywheel_spinning_up_fast_then_a_sharp_mechani.mp3", -10, 1.2, "a ratchet clicking")
AXE = (F + "gen_an_axe_chopping_through_a_thick_rope.mp3", -8, 0.9, "an axe chop")
CLANG = (F + "gen_a_single_loud_heavy_iron_clang.mp3", -9, 1.0, "a metallic clang")
DOOR = (F + "gen_a_metal_sliding_door_rolling_shut.mp3", -10, 1.0, "a sliding door closing")
VENTO = (F + "queda_vento.mp3", -11, 1.6, "rushing wind")
THUD = (F + "gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3", -8, 1.0, "a heavy thud")
FIRE = (F + "gen_fire_crackling_and_roaring_inside_a_room.mp3", -11, 1.5, "fire crackling")
PANO = (T + "swish_pano.mp3", -11, 0.6, "cloth swish")
STEP = (F + "gen_quick_footsteps_hopping_on_a_concrete_floor.mp3", -11, 0.8, "footsteps on concrete")
AVIAO = (F + "aviao_passa.mp3", -10, 1.5, "an airplane flying overhead")
DING = (F + "gen_a_short_crisp_metallic_ding_like_tapping_a_glass_w.mp3", -12, 0.6, "a bell ding")
W = (T + "whoosh_grave.mp3", -9, 0.7, "a deep whoosh")
QW = (T + "cc0_whoosh_fs-683101-quick-woosh.ogg", -9, 0.6, "a quick whoosh")


def sx(t, em, ini=None, ev=None):
    d = {"arquivo": t[0], "db": t[1], "dur": t[2], "desc": t[3]}
    if ev:
        d["evento"] = ev
    else:
        d["em"] = em
    if ini is not None:
        d["no_clipe"] = ini
    return d


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, foley="fabrica", sfx=None, sfx_t=None, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [sx(sfx, em.split()[0], round(ini + (sfx_t if sfx_t is not None else 0.3), 2))]
    d.update(kw)
    return d


def tres(em, fase, ev, sfx, parte, sens, func, enq, foley="fabrica", cortes=None, **kw):
    an = {"nome": "elevadortoy3d", "fase": fase, "eventos": ev, "sfx": sfx}
    if cortes: an["cortes"] = cortes
    return {"em": em, "animacao": an,
            "clipe": "pixabay_18162.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual", "_sujeito": True, **kw}


FOTO = "gravura/foto de domínio público (Wikimedia Commons): a única imagem livre do acontecimento real, conferida quadro a quadro"

cenas = [
    real("Se", "pixabay_18162.mp4", 16.0, [0.5, 0.5], [1.1, 1.3], "GANCHO", "vertigem", "REAL: o poço do elevador visto de cima, trilhos e cabos correndo e o topo da cabine subindo na direção da câmera", "AÇÃO: os cabos correndo no poço (centro = os cabos)", foley="vento_alto", sfx=SNAP, sfx_t=1.0, _sujeito=True),
    tres("pular", "pulo", {"b1": "pular", "b2": "não"}, [sx(VENTO, None), sx(STEP, None, ev="b1"), sx(QW, None, ev="b2")], "GANCHO", "susto", "3D: a cabine despencando no poço, o personagem PULA lá dentro no 'pular'; balão NÃO SALVA", "AÇÃO: o personagem pulando na cabine que cai (centro = ele)", foley="vento_alto"),
    tres("Caindo", "queda", {"c2": "quase", "imp": "hora"}, [sx(VENTO, None), sx(QW, None, ev="c2"), sx(THUD, None, ev="imp")], "INÍCIO", "tensão", "3D: dez andares vistos de fora com a cabine caindo; no 'quase' a câmera vai pro fundo do poço e a cabine bate nos para-choques no 'hora'; contador 0→90 KM/H", "AÇÃO: a cabine caindo no poço (centro = a cabine)", foley="vento_alto",
         contador={"ate": 90, "em": "noventa", "ate_palavra": "hora", "sufixo": " KM/H"}),
    tres("Teu", "pulo2", {"b1": "pulo", "b2": "dez"}, [sx(W, None), sx(STEP, None, ev="b1"), sx(QW, None, ev="b2")], "INÍCIO", "ironia", "3D: ele pula dentro da cabine caindo; balões 90 KM/H e −10 no 'dez'", "AÇÃO: o personagem pulando (centro = ele)", foley="vento_alto"),
    tres("É", "carro", {"b1": "pular", "b2": "muro"}, [sx(W, None), sx(STEP, None, ev="b1"), sx(CRASH, None, ev="b2")], "INÍCIO", "humor", "3D: o carrinho vermelho indo contra o muro de tijolo; ele pula no 'pular' e a batida vem no 'muro' (comparação pop)", "AÇÃO: o carro batendo no muro (centro = o carro)", foley="rua_cidade"),
    real("Na real,", "pexels_37149347.mp4", 1.0, [0.5, 0.4], [1.0, 1.12], "INÍCIO", "alívio", "REAL: elevador de vidro descendo tranquilo no poço aberto de um prédio", "AÇÃO: a cabine de vidro descendo (centro = a cabine)", foley="escritorio", sfx=DING, sfx_t=1.2, _sujeito=True),
    tres("Ele", "cabos", {"b1": "cabos"}, [sx(W, None), sx(QW, None, ev="b1")], "MEIO", "curiosidade", "3D: a câmera sobe pelos 6 cabos de aço até a polia; balão 6 CABOS no 'cabos'", "AÇÃO: a câmera subindo pelos cabos (centro = os cabos)"),
    tres("e cada", "cada", {"s0": "cada", "b1": "segura"}, [sx(QW, None), sx(SNAP, None, ev="s0"), sx(CLANG, None, ev="b1")], "MEIO", "mentira!", "3D: 5 cabos estouram um a um e a cabine nem balança; o último brilha; balão 1 SEGURA TUDO", "AÇÃO: os cabos estourando (centro = o topo da cabine)"),
    tres("E se todos", "freio", {"a": "arrebentarem", "c2": "regulador", "b1": "velocidade", "c3": "trava", "b2": "garras"},
         [sx(W, None), sx(SNAP, None, ev="a"), sx(RATCH, None, ev="c2"), sx(QW, None, ev="b1"), sx(GRIND, None, ev="c3"), sx(CLANG, None, ev="b2")],
         "MEIO", "ápice", "3D: o último cabo arrebenta e a cabine cai; corte pro REGULADOR girando, os pesinhos abrem e disparam; corte pras GARRAS mordendo o trilho com faísca no 'trava'; balão TRAVOU! (ÁPICE VISÍVEL: sim)", "AÇÃO: as garras travando no trilho (centro = as garras)",
         acao_continua="a cabine cai, o regulador dispara e as garras travam no trilho"),
    tres("Esse", "otis", {"b1": "dono"}, [sx(W, None), sx(QW, None, ev="b1")], "MEIO", "admiração", "3D: Nova York 1854, o Otis (personagem do canal de sobrecasaca, sem chapéu) na plataforma diante do público; balão O DONO", "AÇÃO: o Otis apresentando a plataforma (centro = o Otis)", foley="feira"),
    real("em 1854,", "commons_Elisha_OTIS_1854.jpg", 0, [0.63, 0.36], [1.0, 1.16], "MEIO", "prova", "GRAVURA REAL: o Otis na plataforma, a corda sendo cortada diante do público (domínio público)", "ROSTO: o Otis na plataforma (centro = o Otis)", foley="feira", sfx=AXE, sfx_t=0.9, _sujeito=True, baixa_res_ok=FOTO, foco=[0.63, 0.36]),
    tres("subiu", "subiu", {"b1": "Nova"}, [sx(W, None), sx(QW, None, ev="b1")], "MEIO", "tensão", "3D: a plataforma sobe pela torre de madeira, ele acena; balão NOVA YORK 1854", "AÇÃO: a plataforma subindo (centro = o Otis)", foley="feira"),
    tres("Mandou", "corta", {"c": "cortar", "ch": "público", "c2": "e ela", "q": "caiu", "t": "travou"},
         [sx(QW, None), sx(PANO, None, ev="c"), sx(AXE, None, ev="ch"), sx(W, None, ev="c2"), sx(VENTO, None, ev="q"), sx(CLANG, None, ev="t")],
         "PAYOFF", "ápice", "3D: o ajudante ergue o machado no 'cortar' e corta no 'público'; close na mola achatando e na lingueta entrando no dente: cai no 'caiu', TRAVA no 'travou' (ÁPICE VISÍVEL: sim)", "AÇÃO: a lingueta travando no dente (centro = a trava)", foley="feira",
         acao_continua="o machado corta a corda, a plataforma cai e trava"),
    real("Mas", "pexels_7076539.mp4", 2.0, [0.46, 0.5], [1.0, 1.15], "VIRADA", "virada", "REAL: o Empire State visto do alto, Nova York de verdade", "AÇÃO: o Empire State no meio da cidade (centro = o prédio)", foley="vento_alto", sfx=AVIAO, sfx_t=1.8, _sujeito=False),
    real("um bombardeiro", "commons_Empire_State_Building_on_fire_1945_by_INP.jpg", 0, [0.55, 0.32], [1.0, 1.16], "VIRADA", "choque", "FOTO REAL 1945: o Empire State pegando fogo depois da batida do bombardeiro (domínio público)", "AÇÃO: o fogo no topo do prédio (centro = a fumaça)", foley="rua_cidade", sfx=FIRE, sfx_t=0.4, _sujeito=False, baixa_res_ok=FOTO, foco=[0.55, 0.32]),
    tres("e estragou", "estrago", {"b1": "estragou"}, [sx(FIRE, None), sx(SNAP, None, ev="b1")], "VIRADA", "perigo", "3D: a casa de máquinas em chamas, faíscas e os cabos estourando no 'estragou'", "AÇÃO: os cabos estourando no fogo (centro = a polia)"),
    tres("Uma", "entra", {"b1": "descer"}, [sx(STEP, None), sx(DOOR, None, ev="b1")], "VIRADA", "apreensão", "3D: corredor do 75º andar com fumaça; a ascensorista (uniforme vermelho, sem chapéu) entra mancando, vira e as portas fecham no 'descer'", "AÇÃO: a ascensorista entrando na cabine (centro = ela)", foley="escritorio"),
    tres("e ele despencou", "despenca", {"c": "despencou"}, [sx(W, None), sx(VENTO, None, ev="c")], "VIRADA", "pavor", "3D: a cabine despenca no poço e o número do andar corre 75→1 no balão", "AÇÃO: a cabine despencando (centro = a cabine)", foley="vento_alto"),
    tres("Ela", "fundo", {"s": "sobreviveu", "c2": "ar", "c3": "cabo", "c4": "amorteceram"},
         [sx(QW, None), sx(PANO, None, ev="s"), sx(W, None, ev="c2"), sx(QW, None, ev="c3"), sx(THUD, None, ev="c4")],
         "PAYOFF", "alívio", "3D: ela levanta os braços (SOBREVIVEU); setas do AR ESPREMIDO embaixo da cabine no 'ar'; o monte de cabo brilha (CABO = MOLA) no 'cabo'; a cabine pousa e o monte achata no 'amorteceram'", "AÇÃO: a cabine pousando no monte de cabo (centro = a cabine)",
         acao_continua="o ar e o cabo amortecem a cabine até ela pousar"),
    tres("Sorte", "sai", {"b1": "você", "b2": "inscrito"}, [sx(STEP, None), sx(PANO, None, ev="b1"), sx(QW, None, ev="b2")], "CTA", "elogio", "3D CTA: ela sai da cabine no saguão do térreo, bate a poeira, aponta pra você no 'você' e comemora no 'inscrito'; botão SE INSCREVE", "AÇÃO: a ascensorista apontando pra câmera (centro = ela)", foley="escritorio"),
    real("Se não", "pixabay_18162.mp4", 3.0, [0.5, 0.5], [1.1, 1.3], "FINAL", "loop", "LOOP REAL: o mesmo poço do gancho, outro trecho dos cabos correndo — emenda no 'Se o cabo do elevador arrebentar'", "AÇÃO: os cabos correndo no poço (centro = os cabos)", foley="vento_alto", sfx=W, _sujeito=True),
]
cfg = {"_versao": "v1 19/12: F4 explicação longa — poço real (Pixabay) + elevador de vidro e Empire State (Pexels) + gravura do Otis e foto de 1945 (domínio público) + 3D elevadortoy3d (poço em corte, regulador, garras, Otis e ascensorista = personagem do canal); CTA elogio; reclamações #43 #44 #45 aplicadas",
       "formato": "por_dentro", "impacto_em": ["Mas tem"],
       "destaques": ["pular", "noventa", "carro", "muro", "cabos", "segura", "regulador", "trava", "1854", "Otis", "travou", "bombardeiro", "despencou", "sobreviveu", "amorteceram"],
       "musica": "jogo_antigo/tensao_perigo/complexo_mecanico_hydrogene.mp3",
       "cta": {"em": "inscrito", "texto": "🔔 SE INSCREVE"}, "cta_tipo": "elogio",
       "sujeito": {"nome": "o elevador", "tipo": "coisa"},
       "revisao_pt_ok": "revisão manual do Claude (19/12): texto sem erro de português; dono pediu produção automática",
       "excecao_dono": {"teste_formatos": "F4 explicação longa 45–60 s (dono 15/12)",
                        "3d_intercalado": "o mecanismo (cabos, regulador, garras), o teste do Otis e a queda de 1945 não existem em vídeo livre; clipes reais e fotos de domínio público entre os blocos 3D",
                        "loop_visual": "último clipe = o mesmo poço real do gancho, outro trecho"},
       "cenas": cenas}
cfg["creditos_descricao"] = ('Vídeos: tiburi (Pixabay); Marlon Castor e Laura Tancredi (Pexels). '
 'Gravura do teste de Elisha Otis (1854) e foto do Empire State em 1945 (International News Photos): domínio público, Wikimedia Commons. '
 'Modelos 3D (CC BY): "Cartoon Low Poly Car" by antonmoek, "Mini Chibi Kid" by joaobaltieri. '
 'Música: "Complexo Mecânico" HydroGene (CC0). Sons: ElevenLabs.')
json.dump(cfg, open("/home/user/Viitu-Shorts/projetos/vd054_elevador/cenas.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(cenas))
