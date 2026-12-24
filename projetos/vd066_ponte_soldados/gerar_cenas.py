import json
from pathlib import Path

S = "biblioteca_sfx/03_foley_textura/"
BOTA = (S + "gen_boots_stepping_on_a_metal_grate_walkway.mp3", -9, 1.2, "boots on metal walkway")
RANGE = (S + "gen_a_metal_suspension_bridge_creaking_and_rattling_in_stro.mp3", -10, 1.4, "metal bridge creaking")
CABO = (S + "gen_a_steel_elevator_cable_snapping_with_a_sharp_metallic_.mp3", -8, 1.2, "metal cable snapping")
AGUA = (S + "gen_heavy_water_slamming_into_ground_deep_rumble_and_c.mp3", -8, 1.3, "heavy water crash")
APITO = (S + "gen_a_police_whistle_blowing_two_sharp_blasts.mp3", -12, 0.9, "police whistle blowing")
CASCALHO = (S + "gen_footsteps_walking_on_gravel_between_railway_tracks.mp3", -11, 1.2, "footsteps on gravel")
GENTE = (S + "gen_a_crowd_of_tourists_chattering_excitedly_outdoors.mp3", -13, 1.2, "crowd chattering outdoors")
CORDA = (S + "gen_a_thick_rope_being_pulled_tight_then_released_on_a.mp3", -11, 1.2, "rope pulled tight")

C = {k: f"pexels_{k}.mp4" for k in ("41730553", "854848", "9467039", "40431476", "7884813", "38043791", "9467096", "9466137",
                                    "16694045", "11877189", "9466206", "4216164", "20602284", "11280495", "35235329",
                                    "27922767", "7467343", "39387906", "6138312", "6099374", "5695140", "5677454",
                                    "37601950", "37552281", "8865474", "31704457")}
C["43185"] = "pixabay_43185.mp4"
C["73236"] = "pixabay_73236.mp4"
C["286086"] = "pixabay_286086.mp4"


def cena(em, clipe, ini, parte, sens, func, enq, fx=None, alvo=(0.5, 0.5), zoom=(1.0, 1.14), sfx=None, sfx_t=0.2, **kw):
    d = {"em": em, "clipe": C[clipe], "inicio": ini, "alvo": list(alvo), "zoom": list(zoom), "_parte": parte,
         "_sensacao": sens, "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False,
         "revisao": "manual", "_sujeito": True}
    d["foco"] = [0.5 if fx is None else fx, 0.5]
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    cena("Marchando juntos", "41730553", 1.0, "GANCHO", "impacto", "REAL (gancho): botas batendo juntas no chão",
         "AÇÃO: as pernas marchando (centro = as botas)", zoom=(1.1, 1.3), sfx=BOTA, sfx_t=0.0, _choque="contraste"),
    cena("soldados derrubam", "854848", 4.0, "GANCHO", "perigo", "REAL: ponte suspensa de tábuas em cima do rio barrento",
         "AÇÃO: a ponte sobre a água (centro = a ponte)", fx=0.42, zoom=(1.05, 1.22), efeito="tremer"),
    cena("Por isso", "9467039", 14.0, "INÍCIO", "curiosidade", "soldados de época de costas, a tropa do comandante",
         "AÇÃO: a tropa andando (centro = os soldados)", fx=0.35),
    cena("quebrar o", "40431476", 1.0, "INÍCIO", "tensão", "a travessia: ponte suspensa antiga",
         "AÇÃO: a ponte em perspectiva (centro = o fim da ponte)", sfx=RANGE),
    cena("Cada um", "7884813", 3.0, "INÍCIO", "leveza", "cada um andando do seu jeito na passarela",
         "AÇÃO: os pés de gente diferente (centro = os pés)", zoom=(1.14, 1.0), sfx=GENTE),
    cena("parece bagunça", "38043791", 1.0, "INÍCIO", "espanto", "a bagunça de pernas na rua",
         "AÇÃO: várias pernas cruzando (centro = as pernas)"),
    cena("Em 1831", "9467096", 0.0, "INÍCIO", "curiosidade", "soldados de época em fila no campo",
         "AÇÃO: a fila de soldados (centro = a fila)", fx=0.18, sfx=CASCALHO),
    cena("setenta e", "9466137", 2.0, "INÍCIO", "espanto", "a tropa marchando em fila",
         "AÇÃO: os soldados marchando (centro = a tropa)", zoom=(1.0, 1.16)),
    cena("cruzaram marchando", "16694045", 1.0, "INÍCIO", "tensão", "a ponte suspensa comprida que eles atravessaram",
         "AÇÃO: a ponte até o fim (centro = a ponte)", zoom=(1.0, 1.18), sfx=BOTA, sfx_t=0.3),
    cena("Quando ela", "11877189", 2.0, "INÍCIO", "perigo", "a ponte com gente passando, balançando",
         "AÇÃO: a ponte vista de cima (centro = a ponte)", fx=0.45, zoom=(1.1, 1.3), sfx=RANGE, efeito="tremer"),
    cena("eles acharam", "9466206", 0.0, "INÍCIO", "leveza", "o soldado de boca aberta, rindo da zoeira",
         "AÇÃO: o rosto do soldado (centro = o rosto)", fx=0.3, alvo=(0.5, 0.4), zoom=(1.1, 1.3)),
    cena("Entraram no", "43185", 4.0, "INÍCIO", "tensão", "botas no mesmo ritmo, bem de perto",
         "AÇÃO: as botas (centro = as botas)", zoom=(1.0, 1.18), sfx=CASCALHO),
    cena("Um parafuso", "4216164", 2.0, "MEIO", "aflição", "ferro enferrujado com parafusos de ponte",
         "AÇÃO: os parafusos (centro = os parafusos)", zoom=(1.05, 1.3), sfx=CABO, sfx_t=0.8),
    cena("e a", "20602284", 3.0, "MEIO", "impacto", "o baque na água: a ponte caiu no rio",
         "AÇÃO: a água estourando (centro = o splash)", sfx=AGUA, sfx_t=0.0, efeito="tremer"),
    cena("O nome", "11280495", 2.0, "MEIO", "curiosidade", "a vibração desenhando ondas (ressonância)",
         "AÇÃO: as ondas pulsando (centro = o padrão)", zoom=(1.0, 1.16)),
    cena("igual empurrar", "35235329", 0.0, "MEIO", "alívio", "empurrando a criança no balanço",
         "AÇÃO: a mão empurrando o balanço (centro = o balanço)", sfx=CORDA),
    cena("Cada empurrãozinho", "27922767", 0.5, "MEIO", "espanto", "o balanço indo cada vez mais alto",
         "AÇÃO: o balanço em movimento (centro = o balanço)", zoom=(1.0, 1.18)),
    cena("Setenta homens", "7467343", 5.0, "MEIO", "impacto", "uma tropa inteira pisando junto",
         "AÇÃO: a formação marchando (centro = a tropa)", fx=0.55, sfx=BOTA, sfx_t=0.0),
    cena("são setenta", "39387906", 38.0, "MEIO", "perigo", "a ponte cheia de gente em cima do rio barrento",
         "AÇÃO: a ponte e o rio (centro = a ponte)", fx=0.5, zoom=(1.1, 1.3), efeito="tremer", sfx=RANGE),
    cena("Mas tem", "6138312", 1.0, "MEIO", "curiosidade", "gente comum andando numa ponte de pedestre em Londres",
         "AÇÃO: as pessoas andando (centro = as pessoas)", fx=0.25, zoom=(1.0, 1.16)),
    cena("Em 2000", "6099374", 2.0, "MEIO", "espanto", "Londres vista de cima, o rio Tâmisa",
         "AÇÃO: a cidade e o rio (centro = o rio)", zoom=(1.0, 1.14)),
    cena("uma ponte", "73236", 1.0, "MEIO", "admiração", "REAL: a Millennium Bridge, a ponte novinha",
         "AÇÃO: a estrutura de metal (centro = a ponte)", zoom=(1.0, 1.18)),
    cena("Ela balançou", "5695140", 2.0, "MEIO", "perigo", "REAL: a Millennium Bridge cheia de gente",
         "AÇÃO: o povo na ponte (centro = a ponte)", zoom=(1.1, 1.28), efeito="tremer", sfx=RANGE),
    cena("e o", "5677454", 2.0, "MEIO", "aflição", "os pés acertando o passo sem perceber",
         "AÇÃO: os pés no tabuado (centro = os pés)", zoom=(1.0, 1.16), sfx=CASCALHO),
    cena("Quanto mais", "37601950", 1.0, "MEIO", "tensão", "REAL: a grade da Millennium Bridge e o povo passando",
         "AÇÃO: a ponte e as pessoas (centro = o povo)", fx=0.62, zoom=(1.05, 1.25)),
    cena("Fechou em", "37552281", 2.0, "MEIO", "alívio", "grades fechando a passagem",
         "AÇÃO: as grades de obra (centro = as grades)", zoom=(1.0, 1.18), sfx=APITO),
    cena("e só", "286086", 1.0, "MEIO", "leveza", "REAL: a Millennium Bridge de volta, com gente",
         "AÇÃO: a ponte com o povo (centro = a ponte)", zoom=(1.0, 1.14)),
    cena("Ter o", "8865474", 6.0, "CTA", "identificação", "duas pessoas andando cada uma no seu passo",
         "AÇÃO: as pernas andando (centro = as pernas)", zoom=(1.0, 1.16)),
    cena("igual você", "31704457", 0.2, "CTA", "leveza", "o povo atravessando a ponte, cada um do seu jeito",
         "AÇÃO: a multidão na ponte (centro = a ponte)", zoom=(1.0, 1.14), sfx=GENTE),
    cena("e nunca", "41730553", 4.0, "FINAL", "impacto", "loop: as botas marchando juntas de novo",
         "AÇÃO: as pernas marchando (centro = as botas)", zoom=(1.1, 1.3), sfx=BOTA, sfx_t=0.0),
]

cfg = {
    "_versao": "v1 24/12: F4 explicação longa — soldados de época, marcha, pontes suspensas e a Millennium Bridge real (Pexels/Pixabay); CTA elogio; loop nas botas",
    "formato": "motivo_oculto",
    "impacto_em": ["Mas tem"],
    "destaques": ["ponte", "quebrar", "passo", "graça", "parafuso", "rio", "ressonância", "balanço", "soldado", "amortecedores"],
    "musica": "jogo_antigo/aventura_descoberta/precisa_de_heroi_zanelittle.mp3",
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "video_anterior": "vd065_botijao",
    "sujeito": {"nome": "a ponte balançando", "tipo": "coisa"},
    "sujeito_real_fonte": "Millennium Bridge real (Pexels/Pixabay); Broughton (1831) sem imagem, mostrada com pontes suspensas reais e soldados de época",
    "sem_3d": "a explicação é mostrada com pontes suspensas reais, a Millennium Bridge real, soldados de época e o balanço",
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "excecao_dono": {"teste_formatos": "F4 explicação longa 45–60 s (dono 15/12)"},
    "creditos_descricao": "Vídeos (Pexels): Mikhail Nilov, Md muntasir Mamun, Pixabay, Jozef Papp, Kampus Production, Kelly, AMA RED, George Sultan, SANTSCHi FILMS, Acres of Film, Merlin Lightpainting, Emir Taha Ergün, iddea photo, Gulied Maarso, Padzluddin Hamid, Sam Jae, Mike Bird, Neville Kershaw, Florian Delée, Ivan Chumak, MART PRODUCTION, Daniela Sánchez. Pixabay: sergo75-75, Primrose, Whitechappel79. Música: \"Precisa de Herói\", Zane Little (CC0). Sons: ElevenLabs. Fatos: Broughton Suspension Bridge (1831) e Millennium Bridge (2000).",
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
