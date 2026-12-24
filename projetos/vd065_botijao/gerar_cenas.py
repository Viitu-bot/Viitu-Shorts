import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"; T = "biblioteca_sfx/02_transicoes_sutis/"
FOGO = (F + "gen_flames_igniting_with_a_sudden_fire_whoosh.mp3", -9, 1.2, "fire whoosh flames igniting")
CHIA = (F + "gen_heated_metal_press_sizzling_soft_hiss_of_hot_rubbe.mp3", -8, 1.4, "sizzling hiss")
VAZA = (F + "gen_slow_soft_air_leaking_hiss_from_a_small_hole.mp3", -7, 1.4, "air hissing leaking")
BOOM = (F + "explosao_abafada.mp3", -9, 1.4, "muffled explosion boom")
DING = (F + "gen_single_crystal_glass_ting_bright_and_clear.mp3", -11, 0.7, "a bright glass ting")
QW = (T + "cc0_whoosh_fs-683101-quick-woosh.ogg", -9, 0.6, "a quick whoosh")
W = (T + "whoosh_grave.mp3", -9, 0.7, "a deep whoosh")

D = "dvids_872872.mp4"              # treino de fogo de propano, Força Aérea dos EUA (domínio público)
FONE = "pexels_7698463.mp4"         # mão discando no celular à noite
FOGAO = "pexels_39584330.mp4"       # fogão a gás acendendo


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.2, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


def sx(t, ev=None):
    d = {"arquivo": t[0], "db": t[1], "dur": t[2], "desc": t[3]}
    if ev:
        d["evento"] = ev
    return d


def tres(em, fase, ev, sfx, parte, sens, func, enq, **kw):
    return {"em": em, "animacao": {"nome": "botijaotoy3d", "fase": fase, "eventos": ev, "sfx": sfx},
            "clipe": "base_3d.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual",
            "_sujeito": True, **kw}


cenas = [
    real("Botijão pegando", D, 20.3, [0.5, 0.42], [1.2, 1.45], "GANCHO", "susto",
         "REAL (gancho): fogo de gás rugindo num treino de bombeiros", "AÇÃO: a labareda (centro = o fogo)",
         sfx=FOGO, foco=[0.09, 0.5], _nota=9, _choque="contraste"),
    tres("quase", "gancho", {"b1": "nunca"}, [sx(W), sx(QW, "b1")], "GANCHO", "espanto",
         "3D: o botijão cuspindo fogo e o cara pulando pra trás; balão NÃO EXPLODE!", "AÇÃO: o botijão em chamas (centro = o botijão)"),
    tres("A chama", "panico", {"c2": "vizinha", "b1": "grita,", "b2": "voar."}, [sx(FOGO), sx(QW, "c2"), sx(DING, "b1"), sx(QW, "b2")], "INÍCIO", "tensão",
         "3D: a vizinha grita na cerca e o botijão sobe feito foguete na imaginação (ÁPICE VISÍVEL: sim)",
         "AÇÃO: a vizinha e o botijão (centro = os dois)", acao_continua="o botijão sobe como foguete",
         marca_erro="x", marca_em="voar.", marca_pos=[0.66, 0.36]),
    tres("Lá dentro", "dentro", {"b1": "ar,", "b2": "fora."}, [sx(W), sx(DING, "b1"), sx(FOGO, "b2")], "INÍCIO", "curiosidade",
         "3D: o botijão aberto, gás líquido e vapor, sem ar; fogo só do lado de fora", "AÇÃO: o corte do botijão (centro = o botijão)"),
    tres("E se", "plugue", {"b1": "plugue", "b2": "derrete", "b3": "gás."},
         [sx(CHIA), sx(DING, "b1"), sx(CHIA, "b2"), sx(VAZA, "b3")], "INÍCIO", "aflição",
         "3D: o botijão esquenta, o plugue derrete e o gás sai", "AÇÃO: o plugue (centro = o plugue)"),
    tres("Mas tem", "cozinha", {"c2": "quem", "b1": "explode", "b2": "cozinha"}, [sx(VAZA), sx(W, "c2"), sx(BOOM, "b1"), sx(QW, "b2")], "MEIO", "perigo",
         "3D: a cozinha enche de gás e é ELA que explode", "AÇÃO: a cozinha cheia de gás (centro = a cozinha)",
         acao_continua="a nuvem de gás enche a cozinha e estoura"),
    real("Pegou", D, 32.8, [0.5, 0.45], [1.05, 1.22], "MEIO", "tensão",
         "REAL: os bombeiros avançando com a mangueira", "AÇÃO: os bombeiros e o fogo (centro = a água no fogo)",
         sfx=FOGO, sfx_t=0.1, foco=[0.56, 0.5]),
    real("Sai de", FONE, 1.4, [0.5, 0.52], [1.0, 1.15], "MEIO", "urgência",
         "a mão discando de noite", "AÇÃO: o dedo na tela (centro = o celular)", sfx=DING, sfx_t=0.5,
         suave_ok="noite, só a tela acesa"),
    real("Seu", FOGAO, 1.2, [0.45, 0.6], [1.0, 1.16], "CTA", "identificação",
         "o fogão de casa acendendo (o botijão fica onde?)", "AÇÃO: a chama azul (centro = o fogão)", sfx=FOGO, sfx_t=0.3),
    real("Comenta", D, 35.6, [0.5, 0.45], [1.1, 1.3], "FINAL", "tensão",
         "loop: o fogo ainda rugindo, emenda no gancho", "AÇÃO: o fogo e o bombeiro (centro = o fogo)",
         sfx=FOGO, sfx_t=0.2, foco=[0.6, 0.5]),
]

cfg = {
    "_versao": "v1 24/12: fogo real (USAF, domínio público) no gancho e no loop + 3D botijaotoy3d; CTA pergunta",
    "formato": "erro_perigo",
    "impacto_em": ["Mas tem"],
    "destaques": ["fogo", "nunca", "voar", "ar", "fora", "plugue", "derrete", "cozinha", "gás", "casa"],
    "musica": "jogo_antigo/tensao_perigo/chefe_nes_sketchylogic.mp3",
    "cta": {"em": "Seu", "texto": "💬 COMENTA AÍ"},
    "cta_tipo": "pergunta",
    "video_anterior": "vd064",
    "sujeito": {"nome": "o botijão de gás", "tipo": "coisa"},
    "sujeito_real_fonte": "fogo de propano real: Senior Airman Ethan Sherwood, U.S. Air Force, DVIDS 872872 (domínio público)",
    "bruto_livre": [D],
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "creditos_descricao": "Fogo de gás real: Senior Airman Ethan Sherwood, 17th Training Wing, U.S. Air Force / DVIDS 872872 (domínio público; a presença não significa apoio do DoD). Apoio (Pexels): MART PRODUCTION, Okan DEMİRCAN. Animação 3D própria (boneco do canal). Modelo 3D (CC BY): \"Mini Chibi Kid\" by joaobaltieri. Música: \"Boss\", SketchyLogic (CC0). Sons: ElevenLabs. Fatos: Sindigás e Corpo de Bombeiros de MG.",
    "cenas": cenas,
}
Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
