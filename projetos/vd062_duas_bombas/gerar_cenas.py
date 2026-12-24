import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"; T = "biblioteca_sfx/02_transicoes_sutis/"
BOOM = (F + "explosao_abafada.mp3", -9, 1.4, "muffled explosion boom")
RAIO = (F + "gen_a_sharp_close_lightning_strike_thunder_crack.mp3", -9, 1.2, "lightning strike thunder crack")
TROVAO = (F + "gen_deep_distant_thunder_rumble_rolling.mp3", -10, 1.6, "distant thunder rumble")
PASSO = (F + "gen_footsteps_walking_on_gravel_between_railway_tracks.mp3", -11, 1.3, "footsteps on gravel")
SINOS = (F + "gen_tiny_golden_bells_ringing_magical_shimmer.mp3", -12, 1.0, "tiny bells ringing")
DING = (F + "gen_single_crystal_glass_ting_bright_and_clear.mp3", -11, 0.7, "a bright glass ting")
W = (T + "whoosh_grave.mp3", -9, 0.7, "a deep whoosh")
QW = (T + "cc0_whoosh_fs-683101-quick-woosh.ogg", -9, 0.6, "a quick whoosh")


def sx(t, ev=None):
    d = {"arquivo": t[0], "db": t[1], "dur": t[2], "desc": t[3]}
    if ev:
        d["evento"] = ev
    return d


def tres(em, fase, ev, sfx, parte, sens, func, enq, **kw):
    return {"em": em, "animacao": {"nome": "yamaguchitoy3d", "fase": fase, "eventos": ev, "sfx": sfx},
            "clipe": "base_3d.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual",
            "_sujeito": True, **kw}


cenas = [
    {"em": "Esse", "clipe": "archive_nagasaki_burst.mp4", "inicio": 36.5, "alvo": [0.42, 0.4], "zoom": [1.2, 1.45],
     "layout": "inteiro", "_parte": "GANCHO", "_sensacao": "susto", "_nota": 9, "_choque": "contraste",
     "_funcao": "REAL (gancho): o cogumelo de Nagasaki, filmado em 1945", "_enquadramento": "AÇÃO: o cogumelo (centro = a nuvem)",
     "foley": "vento_calmo", "som_original": False, "revisao": "manual",
     "sfx_cena": [{"arquivo": BOOM[0], "db": BOOM[1], "dur": BOOM[2], "desc": BOOM[3], "em": "Esse", "no_clipe": 36.55}]},
    tres("duas", "gancho", {"b1": "bombas"}, [sx(W), sx(BOOM, "b1")], "GANCHO", "espanto",
         "3D: o Yamaguchi (personagem do canal) assustado entre duas nuvens de cogumelo; balão 2 BOMBAS!",
         "AÇÃO: ele assustado e as nuvens (centro = ele)", _choque="contraste", _nota=9),
    tres("Raio", "raio", {"b1": "duas", "b2": "caboclo", "b3": "caiu."}, [sx(TROVAO), sx(RAIO, "b1"), sx(RAIO, "b2"), sx(DING, "b3")], "GANCHO",
         "incredulidade", "3D: raio cai duas vezes do lado dele, ele pula; balão 2x!", "AÇÃO: o raio caindo (centro = ele)"),
    tres("Ele", "hiroshima", {"b1": "Hiroshima", "b2": "clarão."}, [sx(PASSO), sx(DING, "b1"), sx(BOOM, "b2")], "INÍCIO", "tensão",
         "3D: andando de maleta numa rua de Hiroshima; clarão branco no 'clarão'", "AÇÃO: ele andando e o clarão (centro = ele)"),
    tres("Todo", "ferido", {"b1": "casa."}, [sx(PASSO), sx(QW, "b1")], "MEIO", "aflição",
         "3D: com faixas, caminhando devagar pra casa; balão PRA CASA", "AÇÃO: ele andando ferido (centro = ele)"),
    tres("Só", "nagasaki", {"b1": "Nagasaki."}, [sx(QW), sx(DING, "b1")], "MEIO", "surpresa",
         "3D: chega em casa e a placa diz NAGASAKI; mãos no rosto", "AÇÃO: ele e a placa (centro = a placa e ele)"),
    tres("Três", "chefe", {"b1": "maluco,"}, [sx(W), sx(QW, "b1")], "MEIO", "humor",
         "3D: no escritório (9 de agosto) ele explica e o chefe aponta a cabeça: MALUCO!", "AÇÃO: os dois discutindo (centro = os dois)"),
    tres("quando a", "janela", {"b1": "janela"}, [sx(QW), sx(TROVAO, "b1")], "PAYOFF", "susto",
         "3D: a janela fica branca, os dois viram (ÁPICE VISÍVEL: sim)", "AÇÃO: a janela branca (centro = a janela)",
         acao_continua="a janela fica branca no meio da conversa"),
    tres("Sobreviveu", "velho", {"b1": "noventa"}, [sx(W), sx(DING, "b1")], "PAYOFF", "alívio",
         "3D: velhinho de 93 anos sorrindo sob a cerejeira; contador até 93", "AÇÃO: o velhinho sorrindo (centro = ele)",
         contador={"ate": 93, "em": "noventa", "ate_palavra": "três.", "sufixo": " ANOS"}),
    tres("Sorte", "cta", {"b1": "você,", "b2": "Sorte"}, [sx(SINOS), sx(QW, "b1"), sx(DING, "b2")], "CTA", "identificação",
         "3D: o velhinho aponta pra quem assiste, trevos caindo; SORTE! → VOCÊ!", "AÇÃO: ele apontando (centro = ele)"),
    tres("Se não", "loop", {"b1": "inscreve,"}, [sx(PASSO), sx(W, "b1")], "FINAL", "suspense",
         "3D: antes de tudo — de costas na rua, ele se vira pra câmera (emenda no gancho)",
         "AÇÃO: ele se virando (centro = ele)"),
]

cfg = {
    "_versao": "v1 24/12: F3 história de pessoa — 3D yamaguchitoy3d (personagem do canal no papel dele); CTA elogio; loop",
    "formato": "recorde_historia",
    "impacto_em": ["Só que"],
    "destaques": ["duas", "bombas", "raio", "Hiroshima", "clarão", "queimado", "Nagasaki", "maluco", "branca", "noventa", "sorte"],
    "musica": "jogo_antigo/emocional/arcadia_kevin_macleod.mp3",
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "video_anterior": "vd057_rede_pesca",
    "sujeito": {"nome": "Tsutomu Yamaguchi", "tipo": "pessoa"},
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "excecao_dono": {"teste_formatos": "F3 história de pessoa 20–25 s (dono 15/12)"},
    "creditos_descricao": "Cogumelo de Nagasaki (1945): U.S. Navy / National Archives, domínio público. Animação 3D própria (boneco do canal). Modelo 3D (CC BY): \"Mini Chibi Kid\" by joaobaltieri. Música: \"Arcadia\", Kevin MacLeod (CC BY). Sons: ElevenLabs. Fatos: Wikipedia e Japan Times (Tsutomu Yamaguchi).",
    "cenas": cenas,
}
Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
