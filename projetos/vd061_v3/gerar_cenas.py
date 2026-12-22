import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
TREM = (F + "trem_passando.mp3", -11, 2.0, "train wheels on rails")                                              # earshot 20/12: plausible (#1)
TREM2 = (F + "gen_a_diesel_train_rumbling_slowly_past_at_close_range_stee.mp3", -12, 2.0, "train wheels on rails")  # earshot 20/12: plausible
APITO = (F + "gen_a_police_whistle_blowing_two_sharp_blasts.mp3", -13, 1.2, "a whistle")                          # earshot 20/12: plausible
THUD = (F + "gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3", -9, 1.0, "a heavy thud")                      # usado no vd053/vd054
XICARA = (F + "gen_coffee_cups_and_glasses_clinking_on_a_small_cafe_table.mp3", -14, 1.2, "glass clinking")     # earshot 20/12: strong
MOTO = (F + "gen_a_motorcycle_engine_putt_putting_slowly_past_at_close.mp3", -14, 1.8, "a motorbike")             # earshot 20/12: strong
MULTIDAO = (F + "gen_a_crowd_of_tourists_chattering_excitedly_outdoors.mp3", -15, 2.0, "a crowd chattering")     # earshot 20/12: plausible
PASSOS = (F + "gen_footsteps_walking_on_gravel_between_railway_tracks.mp3", -14, 1.5, "footsteps on gravel")     # earshot 20/12: strong
BANCO = (F + "gen_plastic_stools_and_small_tables_being_dragged_quickly_o.mp3", -13, 1.5, "furniture being dragged")  # earshot 20/12: plausible

# Brutos crus do TikTok (turista filmando; áudio original desligado; crédito na descrição)
NAC = "tiktok_travelwithnac_7700944078623624479.mp4"     # moça com coco na mesa, o trem passa colado (444 mil); letreiro de local dela em y 0,32–0,36 → zoom ≥ 1,6 com alvo embaixo
ISA = "tiktok_isabellenihan_7700625474841546006.mp4"     # mesa do café, trem passando do lado (413 mil); legenda dela no MEIO → recorte de cima
# Apoio livre (Pexels/Pixabay)
P359 = "pexels_37581359.mp4"    # trem passando a centímetros dos celulares (Na)
P334 = "pexels_37581334.mp4"    # noite: multidão no trilho esperando, o trem chega lá longe (Na)
P091 = "pexels_28170091.mp4"    # vista do alto da rua do trem, cafés dos dois lados (Long Bui)
P956 = "pexels_33572956.mp4"    # trem de passageiro cruzando a rua em Hanói (Huyen Vu)
P846 = "pexels_34549846.mp4"    # noite: mesas do café na beira do trilho, o trem chegando (Natalie Birdy)
P875 = "pexels_34549875.mp4"    # o trilho atravessando a rua cheia de gente e moto (Natalie Birdy)
P877 = "pexels_34549877.mp4"    # motos e gente cruzando o trilho na entrada da rua (Natalie Birdy)
PX = "pixabay_183314.mp4"       # câmera no chão entre os trilhos; o trem passa colado (Anewlifetraveling, Pixabay)

TOPO = dict(alvo=[0.45, 0.3], zoom=[1.8, 1.95])          # ISA: só a metade de cima (a legenda dela fica em 0,60–0,71)


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, foley="feira", **kw):
    zoom = [zoom[0], round(max(zoom[1], zoom[0] + 0.15), 2)]     # R16: a câmera anda ≥ 0,12 até o alvo
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    # GANCHO — o trem passando colado na mesa (o quadro mais forte)
    real("Nessa", P846, 7.4, [0.5, 0.5], [1.05, 1.2], "GANCHO", "espanto",
         "REAL (gancho): o trem chegando colado na mesa onde a moça toma coco (ÁPICE VISÍVEL: sim)",
         "AÇÃO: o trem passando atrás da mesa (centro = o trem e a moça)", sfx=TREM, sfx_t=0.1, _sujeito=True),
    real("E o povo", ISA, 0.4, TOPO["alvo"], TOPO["zoom"], "GANCHO", "absurdo",
         "REAL: a moça bebendo tranquila com o trem passando atrás", "ROSTO: a moça bebendo, o trem atrás (centro = o rosto)",
         _sujeito=True),
    real("como se", NAC, 4.2, [0.45, 0.75], [1.6, 1.75], "GANCHO", "humor",
         "REAL: o trem encostando nas mesas do café à noite, igual ônibus no ponto", "AÇÃO: o trem do lado das mesas (centro = o trem)",
         sfx=TREM2, sfx_t=0.2, _sujeito=True),
    # INÍCIO — onde é e por que o trilho está ali
    real("Isso é", P091, 0.5, [0.5, 0.5], [1.0, 1.15], "INÍCIO", "escala",
         "REAL: a rua do trem vista do alto, cafés dos dois lados do trilho", "AÇÃO de longe: a rua inteira (centro = o trilho)",
         _sujeito=True),
    real("num trilho", PX, 2.0, [0.5, 0.5], [1.0, 1.15], "INÍCIO", "curiosidade",
         "REAL: câmera no chão entre os trilhos, as casas coladas dos dois lados", "POV: o trilho no meio das casas (centro = o trilho)",
         _sujeito=True),
    real("em mil", P877, 0.5, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "movimento",
         "REAL: o trilho velho cortando a rua, gente e moto passando em cima", "AÇÃO: as motos cruzando o trilho (centro = o trilho)",
         _sujeito=True),
    real("As casinhas", PX, 7.0, [0.5, 0.5], [1.05, 1.2], "INÍCIO", "aperto",
         "REAL: as casinhas encostadas no trilho, vistas do chão", "POV: as portas das casas na beira do trilho (centro = as casas)",
         _sujeito=True),
    real("eram dos", P091, 9.0, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "cotidiano",
         "REAL: moradora andando no trilho, as casas dos ferroviários dos dois lados", "AÇÃO de longe: a moradora no trilho (centro = a pessoa)",
         _sujeito=True),
    real("E o trilho", P875, 0.5, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "aperto",
         "REAL: o trilho tomando a rua, a multidão espremida em volta", "AÇÃO: a multidão em volta do trilho (centro = o trilho)",
         _sujeito=True),
    real("em alguns", PX, 11.0, [0.5, 0.5], [1.1, 1.25], "INÍCIO", "aflição",
         "REAL: o vão estreito entre o trilho e a parede (menos de um metro)", "POV: o vão entre o trilho e a casa (centro = o vão)",
         _sujeito=True),
    real("Aí o povo", P091, 17.0, [0.5, 0.5], [1.05, 1.2], "INÍCIO", "esperteza",
         "REAL: os cafés montados na beira do trilho, cheios de gente", "AÇÃO de longe: as mesas na beira do trilho (centro = os cafés)",
         _sujeito=True),
    real("sala de casa", P846, 0.3, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "aconchego",
         "REAL: as mesinhas do café na porta das casas, gente sentada na beira do trilho", "AÇÃO: as pessoas nas mesas (centro = as mesas)",
         _sujeito=True),
    real("E turista", P334, 3.0, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "multidão",
         "REAL: turista do mundo inteiro na beira do trilho, celular pro alto", "AÇÃO: os braços com celular (centro = os celulares)",
         _sujeito=True),
    real("sentar do", P359, 9.4, [0.55, 0.55], [1.05, 1.2], "INÍCIO", "diversão",
         "REAL: o tiozinho filmando o trem passando na cara dele", "MÃO: o celular filmando o trem (centro = a mão e o celular)",
         _sujeito=True),
    # MEIO — o pulo do gato: o horário do trem
    real("O pulo", P334, 10.5, [0.5, 0.5], [1.05, 1.2], "MEIO", "expectativa",
         "REAL: a multidão no trilho olhando pro fim da rua, esperando a hora", "AÇÃO: as pessoas esperando (centro = o trilho)",
         _sujeito=True),
    real("passam uns", P956, 9.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "ritmo",
         "REAL: o trem cruzando a rua de Hanói", "AÇÃO: o trem passando (centro = o trem)",
         contador={"ate": 7, "em": "sete", "ate_palavra": "dia", "sufixo": " TRENS"}, sfx=TREM, sfx_t=0.2, _sujeito=True),
    real("Quando o", P334, 19.5, [0.5, 0.5], [1.05, 1.2], "MEIO", "tensão",
         "REAL: o farol do trem aparecendo no fim da rua, o povo de lado", "AÇÃO de longe: o trem vindo (centro = o farol)",
         _sujeito=True),
    real("puxa banquinho", P846, 4.3, [0.5, 0.5], [1.05, 1.2], "MEIO", "correria",
         "REAL: o povo encostado nas mesas, o trem chegando de frente", "AÇÃO: o trem vindo na direção das mesas (centro = o trem)",
         _sujeito=True),
    real("E o trem passa", P359, 1.5, [0.4, 0.45], [1.05, 1.2], "MEIO", "pavor",
         "REAL: o trem vindo de frente pra câmera, a centímetros dos celulares (ÁPICE VISÍVEL: sim)", "AÇÃO: a frente do trem (centro = o trem)",
         contador={"ate": 10, "em": "dez", "ate_palavra": "hora", "sufixo": " KM/H"}, sfx=TREM, sfx_t=0.2, _sujeito=True),
    real("a um palmo", PX, 22.0, [0.5, 0.5], [1.05, 1.2], "MEIO", "aflição",
         "REAL: a lateral do trem passando colada na câmera do chão", "POV: o trem a um palmo (centro = as rodas)",
         _sujeito=True),
    real("Tem turista", P359, 4.5, [0.55, 0.6], [1.05, 1.2], "MEIO", "agonia",
         "REAL: as mãos com celular a centímetros do trem passando", "MÃO: as mãos e o trem (centro = as mãos)",
         sfx=TREM2, sfx_t=0.2, _sujeito=True),
    real("no último", ISA, 4.1, TOPO["alvo"], TOPO["zoom"], "MEIO", "susto",
         "REAL: a lateral do trem passando a um palmo da mesa", "CLOSE: o trem a centímetros (centro = o trem)",
         _sujeito=True),
    # VIRADA
    real("Mas essa", PX, 40.0, [0.5, 0.5], [1.1, 1.25], "MEIO", "perigo",
         "REAL: o trem passando colado na câmera do chão (a festa que deu ruim)", "POV: as rodas passando (centro = o trem)",
         _sujeito=True),
    real("Em dois", P334, 7.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "caos",
         "REAL: a multidão em cima do trilho à noite", "AÇÃO: a multidão no trilho (centro = as pessoas)", _sujeito=True),
    real("fez o trem", P956, 40.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "consequência",
         "REAL: o trem passando por outro caminho da cidade", "AÇÃO: o trem cruzando a rua (centro = o trem)",
         sfx=TREM, sfx_t=0.2, _sujeito=True),
    real("A prefeitura", P875, 6.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "proibição",
         "REAL: a entrada da rua do trem cheia de gente", "AÇÃO: o povo na entrada do trilho (centro = a entrada)", _sujeito=True),
    real("grade e", P877, 5.5, [0.5, 0.55], [1.05, 1.2], "MEIO", "tensão",
         "REAL: a entrada do trilho no cruzamento (onde botaram grade e polícia)", "AÇÃO: as motos parando na entrada (centro = o trilho)",
         sfx=APITO, sfx_t=0.2, _sujeito=True),
    real("Não adiantou", P877, 9.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "malandragem",
         "REAL: o povo e as motos passando pelo trilho do mesmo jeito", "AÇÃO: as motos cruzando (centro = as pessoas)", _sujeito=True),
    real("e os cafés", P091, 23.0, [0.5, 0.5], [1.05, 1.2], "MEIO", "volta",
         "REAL: os cafés cheios de novo na beira do trilho", "AÇÃO de longe: as mesas cheias (centro = os cafés)", _sujeito=True),
    real("Teve até", P359, 12.5, [0.55, 0.55], [1.05, 1.2], "MEIO", "tensão",
         "REAL: o turista grudado no trem que passa, celular na mão", "MÃO: o celular a centímetros do trem (centro = a mão)", _sujeito=True),
    real("pancada", PX, 30.0, [0.5, 0.5], [1.1, 1.25], "MEIO", "impacto",
         "REAL: o trem passando colado na câmera do chão (a pancada)", "POV: as rodas passando (centro = o trem)",
         sfx=THUD, sfx_t=0.1, _sujeito=True, espelhar=True),
    real("Agora a", P956, 60.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "incerteza",
         "REAL: os vagões de passageiro passando no meio da cidade", "AÇÃO: os vagões passando (centro = o trem)", _sujeito=True),
    real("passageiro", P091, 4.0, [0.5, 0.5], [1.05, 1.2], "MEIO", "nostalgia",
         "REAL: a rua do trem vista do alto (o que pode acabar)", "AÇÃO de longe: a rua inteira (centro = o trilho)", _sujeito=True),
    # CTA — elogio com a prova na tela
    real("Quem toma", NAC, 1.5, [0.5, 0.75], [1.6, 1.75], "CTA", "admiração",
         "REAL (prova na tela): a moça tomando coco de boa com o trem vindo atrás dela", "ROSTO: a moça bebendo, o trem atrás (centro = o rosto)",
         _sujeito=True, acao_continua="a moça bebendo com o trem chegando atrás"),
    real("igual você", NAC, 7.0, [0.65, 0.7], [1.6, 1.75], "CTA", "orgulho",
         "REAL: a moça rindo com o trem passando a um palmo (rosto positivo no elogio)", "REAÇÃO: o rosto da moça rindo (centro = o rosto)",
         _sujeito=True),
    # FINAL — loop: o farol do trem chegando no fim da rua; o primeiro quadro é o trem raspando na mesa
    real("Se ainda", P334, 22.0, [0.5, 0.5], [1.05, 1.2], "FINAL", "expectativa",
         "loop: o trem vindo de frente no fim da rua lotada (o próximo quadro é ele raspando na mesa do café, do gancho)",
         "AÇÃO de longe: o farol do trem chegando (centro = o trem)", _sujeito=True),
]

# SOM DO QUE APARECE (R8: metade das cenas), baixo e espaçado (reclamação #47: nada de zoeira por cima da voz)
EXTRA = {"E o povo": (XICARA, 0.3), "em mil": (MOTO, 0.3), "eram dos": (PASSOS, 0.3), "E o trilho": (MULTIDAO, 0.3),
         "Aí o povo": (XICARA, 0.3), "E turista": (MULTIDAO, 0.3), "puxa banquinho": (BANCO, 0.2), "Em dois": (MULTIDAO, 0.2),
         "Não adiantou": (MOTO, 0.8), "Quem toma": (TREM2, 0.5), "Se ainda": (TREM, 0.3)}
for c in cenas:
    if c["em"] in EXTRA and "sfx_cena" not in c:
        (arq, db, dur, desc), t = EXTRA[c["em"]]
        c["sfx_cena"] = [{"arquivo": arq, "db": db, "dur": dur, "desc": desc, "em": c["em"].split()[0], "no_clipe": round(c["inicio"] + t, 2)}]
cenas[0]["acao_continua"] = "o trem passando colado na mesa da moça até a cara dela de susto"

cfg = {
    "_versao": "v1 20/12: F7 achado temático (formato d'A Vida, 60–90 s) — a Rua do Trem de Hanói; brutos do TikTok + apoio Pexels/Pixabay; CTA elogio; loop no trem chegando",
    "formato": "motivo_oculto",
    "impacto_em": ["Mas essa"],
    "destaques": ["trem", "café", "Hanói", "franceses", "metro", "cafeteria", "foto", "relógio", "sete", "parede", "dez",
                  "palmo", "dezenove", "polícia", "pancada", "frio"],
    "musica": "misterio/misterio_123bpm.mp3",
    "visual_v2": True,
    "som_v2": {"musica_alvo_db": -11, "whoosh_em": ["Isso é", "O pulo", "Mas essa", "Agora a"], "sfx_passa_baixa": 6500,
               "sfx_manter": ["trem_passando", "diesel_train", "police_whistle", "heavy_weight"], "sfx_db": -2},
    "noticias": [
        {"em": "Em dois", "dur": 3.4, "data": "OUTUBRO DE 2019", "titulo": "Trem faz parada de emergência para não atropelar turistas", "fonte": "Reuters"},
        {"em": "Teve até", "dur": 3.4, "data": "SETEMBRO DE 2022", "titulo": "Trem atinge turista da Coreia do Sul que tentava tirar foto", "fonte": "Tuoi Tre News"}],
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "sujeito": {"nome": "a Rua do Trem de Hanói (o trem passando colado nos cafés)", "tipo": "lugar"},
    "sujeito_real_fonte": "filmagem crua de turistas na rua do trem: @travelwithnac e @isabellenihan (TikTok) + Pexels/Pixabay",
    "bruto_livre": [NAC, ISA, P359, P334, P091, P956, P846, P875, P877, PX],
    "sem_3d": "teste F7 achado temático (dono 20/12): imagem real do lugar, como A Vida é uma Maravilha",
    "revisao_pt_ok": "revisão manual do Claude (20/12): texto sem erro de português; dono pediu produção automática",
    "creditos_descricao": ("Imagens: @travelwithnac e @isabellenihan (TikTok); Na, Long Bui, Huyen Vu e Natalie Birdy (Pexels); "
                           "Anewlifetraveling (Pixabay). Música: \"Happy Adventure\" TinyWorlds (OpenGameArt), CC0. Sons: ElevenLabs. "
                           "Fatos: Wikipedia (Hanoi Train Street), VnExpress, AFP."),
    "excecao_dono": {
        "teste_formatos": "F7 achado temático 60–90 s — dono 20/12 (formatos d'A Vida, dados/experimentos.md Rodada 2)",
        "bruto_de_terceiro": "BÍBLIA §0j ampliada 20/12: 2 brutos virais crus do TikTok (turistas filmando), transformados; legenda da @isabellenihan cortada no recorte; áudio original desligado; crédito na descrição",
    },
    "cenas": cenas,
}

cfg["som_v2"]["transicao"] = {"sons": ["pop_macio", "clique_seco"], "repete": 3, "db": -11}
cfg["noticias"] = cfg["noticias"] + [{"em": "Agora a", "dur": 3.2, "data": "JANEIRO DE 2026", "titulo": "Hanói propõe tirar os trens de passageiros da rua dos cafés", "fonte": "VnExpress"}]
cfg["baloes"] = [{"tipo": "fato", "em": "em mil", "dur": 2.6, "data": "TRILHO FRANCÊS DE", "titulo": "1902"},
                 {"tipo": "fato", "em": "em alguns", "dur": 2.8, "data": "SOBRA MENOS DE", "titulo": "1 METRO"}]
Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
