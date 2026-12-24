import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
FOGO = (F + "gen_flames_igniting_with_a_sudden_fire_whoosh.mp3", -7, 1.5, "fire whoosh flames igniting")
CHIA = (F + "gen_meat_sizzling_in_a_frying_pan.mp3", -11, 1.5, "frying pan sizzling")
PANELA = (F + "gen_metal_pans_and_spoons_clinking_in_a_busy_restauran.mp3", -13, 0.8, "metal pans clinking")
AGUA = (F + "water_drip.mp3", -10, 1.0, "pouring water")
BRASA = (F + "gen_fire_crackling_and_roaring_inside_a_room.mp3", -12, 1.8, "fire crackling")

DOD = "dvids_770021_bombeiros.mp4"          # demonstração dos bombeiros (DoD, domínio público)
PIA = "pixabay_143162.mp4"
COPO = "pixabay_109879.mp4"
OLEO = "pexels_6822617.mp4"
FRITA = "pixabay_7271.mp4"
VAPOR = "pixabay_267.mp4"
CALMA = "pexels_7653023.mp4"
BOTAO = "pexels_5515634.mp4"
TAMPA = "tampa_recortada.mp4"                 # pexels 40801693 sem a faixa preta
SINO = "pexels_8674550.mp4"
TAMPADA = "tampada_recortada.mp4"             # pexels 40801691 sem a faixa preta
COBERTA = "pixabay_38538.mp4"


def cena(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    cena("Água nesse", DOD, 61.7, [0.6, 0.45], [1.0, 1.12], "GANCHO", "susto",
         "REAL (gancho): a água bate no óleo e sobe a bola de fogo", "AÇÃO: a bola de fogo (centro = o fogo)",
         sfx=FOGO, sfx_t=0.1, _sujeito=True, _nota=9, _choque="contraste", foco=[0.64, 0.5]),
    cena("E todo", PIA, 0.5, [0.55, 0.5], [1.0, 1.14], "INÍCIO", "identificação",
         "a pessoa indo pra pia (o reflexo de todo mundo)", "AÇÃO: a pessoa na pia (centro = a pessoa)"),
    cena("enche um", COPO, 4.9, [0.35, 0.6], [1.05, 1.2], "INÍCIO", "curiosidade",
         "o copo enchendo na torneira (o jeito errado)", "AÇÃO: o copo enchendo (centro = o copo)",
         sfx=AGUA, sfx_t=0.1, marca_erro="x", marca_em="copo"),
    cena("A água", OLEO, 10.2, [0.5, 0.45], [1.22, 1.36], "INÍCIO", "aflição",
         "o óleo na panela, o líquido caindo", "AÇÃO: o fio caindo no óleo (centro = a panela)", sfx=CHIA, sfx_t=0.2, _sujeito=True),
    cena("afunda", FRITA, 1.0, [0.45, 0.5], [1.0, 1.18], "INÍCIO", "perigo",
         "óleo fervendo com força (o que a água vira lá embaixo)", "AÇÃO: as bolhas estourando (centro = o óleo)",
         sfx=CHIA, sfx_t=0.3, _sujeito=True),
    cena("O vapor", VAPOR, 8.0, [0.45, 0.3], [1.36, 1.5], "INÍCIO", "espanto",
         "o vapor estufando da panela", "AÇÃO: a nuvem de vapor subindo (centro = o vapor)", sfx=CHIA, sfx_t=0.5),
    cena("e vira", DOD, 40.0, [0.62, 0.45], [1.0, 1.14], "INÍCIO", "susto",
         "REAL: o lança-chamas de cozinha, outro teste dos bombeiros", "AÇÃO: a labareda gigante (centro = o fogo)",
         sfx=FOGO, sfx_t=0.1, _sujeito=True, foco=[0.675, 0.5]),
    cena("Mas dá", CALMA, 1.0, [0.45, 0.55], [1.0, 1.12], "MEIO", "alívio",
         "cozinha calma: existe saída", "AÇÃO: a pessoa tranquila no fogão (centro = a pessoa)"),
    cena("Desliga", BOTAO, 1.6, [0.45, 0.35], [1.05, 1.2], "MEIO", "curiosidade",
         "a mão desligando o botão", "AÇÃO: a mão girando o botão (centro = a mão)"),
    cena("e tampa", TAMPA, 0.0, [0.5, 0.45], [1.0, 1.12], "MEIO", "alívio",
         "a mão com a tampa na panela", "AÇÃO: a tampa e a mão (centro = a tampa)", sfx=PANELA, sfx_t=0.1,
         marca_erro="certo", marca_em="tampa", _sujeito=True),
    cena("que sem", SINO, 0.3, [0.45, 0.45], [1.0, 1.15], "MEIO", "espanto",
         "a chama abafada some na hora (sem ar o fogo morre)", "AÇÃO: o abafador cobrindo a chama (centro = a chama)"),
    cena("Cabeça", TAMPADA, 1.0, [0.5, 0.5], [1.05, 1.2], "CTA", "alívio",
         "panela tampada, tudo sob controle", "AÇÃO: a tampa suada (centro = a tampa)", sfx=CHIA, sfx_t=0.2),
    cena("igual", COBERTA, 6.0, [0.5, 0.55], [1.0, 1.14], "CTA", "identificação",
         "REAL (prova na tela): a panela coberta com o vapor preso", "AÇÃO: a panela coberta (centro = a panela)"),
    cena("Se não", DOD, 59.0, [0.4, 0.55], [1.0, 1.12], "FINAL", "tensão",
         "loop: a panela pegando fogo, o bombeiro vai jogar a água", "AÇÃO: o foguinho na panela (centro = a panela)",
         sfx=BRASA, sfx_t=0.2, _sujeito=True, foco=[0.354, 0.5]),
]

cfg = {
    "_versao": "v1 24/12: água no óleo com a demonstração real dos bombeiros (DoD, domínio público); CTA elogio; loop no fogo",
    "formato": "erro_perigo",
    "impacto_em": ["Mas dá"],
    "destaques": ["água", "bola", "pia", "afunda", "vapor", "mil", "lança-chamas", "apagar", "tampa", "ar"],
    "musica": "jogo_antigo/acao/fase3_subspaceaudio.mp3",
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "video_anterior": "vd069_corda",
    "sujeito": {"nome": "a panela de óleo pegando fogo", "tipo": "coisa"},
    "sujeito_real_fonte": "demonstração de bombeiros, vídeo de Pierre Courtejoie, U.S. DoD (domínio público), DVIDS 770021",
    "bruto_livre": [DOD],
    "sem_3d": "a explicação é mostrada com a demonstração real dos bombeiros (domínio público) e cenas de cozinha",
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "creditos_descricao": "Demonstração de incêndio: Pierre Courtejoie / U.S. Department of Defense (domínio público, DVIDS 770021; a presença não significa apoio do DoD). Apoio (Pexels): cottonbro studio, ShotPot, Ivan S, Kuiyibo Campos, RDNE Stock project. Apoio (Pixabay): muhammedguv, Martin_Grabo, Coverr-Free-Footage, Life-Of-Vids, Engin_Akyurt. Música: SubspaceAudio (CC0). Sons: ElevenLabs. Fatos: NFPA e Cambridge Fire Department. Não carregue a panela; se não apagar, saia e ligue 193.",
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
