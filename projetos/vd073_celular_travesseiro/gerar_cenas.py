import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
FOGO = (F + "gen_flames_igniting_with_a_sudden_fire_whoosh.mp3", -9, 1.2, "fire whoosh flames igniting")
CHIA = (F + "gen_heated_metal_press_sizzling_soft_hiss_of_hot_rubbe.mp3", -8, 1.4, "sizzling hiss")
VAZA = (F + "gen_slow_soft_air_leaking_hiss_from_a_small_hole.mp3", -7, 1.4, "air hissing leaking")
PANO = (F + "gen_felt_fabric_rubbed_and_pressed_onto_a_rubber_ball_.mp3", -6, 1.0, "fabric rubbing")
CLIQUE = (F + "gen_cockpit_switches_and_buttons_clicking_with_soft_el.mp3", -8, 0.8, "a single keyboard key press")

D = "dvids_992138_cor.mp4"               # celular soltando fumaça, bombeiros da Marinha dos EUA (domínio público; cor realçada)
ROSTO = "pexels_7489506.mp4"             # dormindo com o celular do lado do rosto
DEBAIXO = "pexels_10473647.mp4"          # celular debaixo do travesseiro
CARGA = "pexels_4820379.mp4"             # mão ligando o carregador no celular
COBERTA = "pexels_7986973.mp4"           # celular debaixo do cobertor
FORNO = "pexels_7986972.mp4"             # pessoa enfiada no cobertor (o "forninho")
PRONTO = "pexels_8946457.mp4"            # celular em cima do lençol
MESA = "pexels_5083547.mp4"              # celular na mesa
LONGE = "pexels_7593905.mp4"             # celular no criado-mudo, longe da cama
CAMA = "pexels_6961733.mp4"              # pessoa na cama mexendo no celular


def cena(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    cena("Seu travesseiro", D, 102.3, [0.5, 0.64], [1.2, 1.45], "GANCHO", "susto",
         "REAL (gancho): o celular soltando fumaça de verdade", "AÇÃO: o celular e a fumaça (centro = o celular)",
         sfx=FOGO, sfx_t=0.2, _sujeito=True, _nota=9, _choque="contraste", foco=[0.42, 0.5]),
    cena("E muita", ROSTO, 1.0, [0.38, 0.6], [1.0, 1.14], "INÍCIO", "identificação",
         "gente dormindo com o celular colado no rosto", "AÇÃO: o rosto e o celular (centro = o celular)", _sujeito=True),
    cena("com a", DEBAIXO, 0.5, [0.45, 0.55], [1.05, 1.2], "INÍCIO", "aflição",
         "o celular enfiado debaixo do travesseiro", "AÇÃO: o vão do travesseiro (centro = o celular)",
         sfx=PANO, sfx_t=0.2, marca_erro="x", marca_em="cabeça", _sujeito=True),
    cena("Carregando", CARGA, 1.2, [0.5, 0.55], [1.0, 1.14], "INÍCIO", "curiosidade",
         "o celular no carregador, esquentando", "AÇÃO: o cabo ligado (centro = o celular)",
         sfx=CLIQUE, sfx_t=0.3, suave_ok="quarto à noite com pouca luz, foco suave", _sujeito=True),
    cena("e o", COBERTA, 0.5, [0.45, 0.5], [1.0, 1.14], "INÍCIO", "aflição",
         "o cobertor em volta do celular", "AÇÃO: o rosto e a tela debaixo do pano (centro = o rosto)",
         sfx=PANO, sfx_t=0.4, _sujeito=True),
    cena("Vira um", FORNO, 0.5, [0.5, 0.55], [1.0, 1.15], "INÍCIO", "espanto",
         "o forninho de pano: tudo fechado lá dentro", "AÇÃO: a pessoa dentro do cobertor (centro = o rosto)",
         sfx=PANO, sfx_t=0.2),
    cena("Mas tem", D, 105.0, [0.5, 0.45], [1.15, 1.35], "MEIO", "perigo",
         "REAL: a fumaça estourando do celular", "AÇÃO: a nuvem de fumaça (centro = o celular)",
         sfx=VAZA, sfx_t=0.1, _sujeito=True, foco=[0.36, 0.5]),
    cena("bateria quente", D, 108.0, [0.5, 0.5], [1.25, 1.55], "MEIO", "espanto",
         "REAL: a bateria pegando fogo sozinha", "AÇÃO: o celular derretendo na fumaça (centro = o celular)",
         sfx=FOGO, sfx_t=0.2, _sujeito=True, foco=[0.46, 0.5]),
    cena("Os bombeiros", D, 118.5, [0.45, 0.55], [1.0, 1.15], "MEIO", "tensão",
         "REAL: a mão do bombeiro com a luva", "AÇÃO: a luva pegando o celular (centro = a mão)", _sujeito=True),
    cena("carrega em", MESA, 6.0, [0.5, 0.45], [1.0, 1.15], "MEIO", "alívio",
         "o jeito certo: celular na mesa", "AÇÃO: a mão colocando na mesa (centro = o celular)",
         sfx=CLIQUE, sfx_t=0.5, marca_erro="certo", marca_em="mesa", _sujeito=True, foco=[0.22, 0.5]),
    cena("longe da", LONGE, 7.5, [0.55, 0.62], [1.0, 1.14], "MEIO", "curiosidade",
         "o celular longe, no criado-mudo", "AÇÃO: o criado-mudo com o celular (centro = o celular)",
         suave_ok="quarto com foco suave no fundo", _sujeito=True),
    cena("E o", CAMA, 4.0, [0.62, 0.55], [1.0, 1.15], "CTA", "identificação",
         "quem assiste na cama, com o celular", "AÇÃO: a pessoa e o celular (centro = o celular)", _sujeito=True),
    cena("na cama", PRONTO, 0.0, [0.42, 0.55], [1.0, 1.16], "CTA", "alívio",
         "o celular largado em cima da cama (a pergunta: cama ou mesa?)", "AÇÃO: o celular no lençol (centro = o celular)", _sujeito=True),
    cena("Comenta", D, 98.5, [0.55, 0.55], [1.2, 1.45], "FINAL", "tensão",
         "loop: o bombeiro cutuca o celular, e ele vai soltar fumaça", "AÇÃO: a ferramenta no celular (centro = o celular)",
         sfx=CLIQUE, sfx_t=0.3, _sujeito=True),
]

cfg = {
    "_versao": "v1 24/12: celular que solta fumaça de verdade (U.S. Navy, domínio público) + apoios; CTA pergunta; loop",
    "formato": "erro_perigo",
    "impacto_em": ["Mas tem"],
    "destaques": ["travesseiro", "cozinhar", "dorme", "pano", "forninho", "fogo", "mesa", "cama"],
    "musica": "jogo_antigo/misterio/masmorra_kevin_macleod.mp3",
    "cta": {"em": "na cama", "texto": "💬 COMENTA AÍ"},
    "cta_tipo": "pergunta",
    "video_anterior": "vd072_caravela",
    "sujeito": {"nome": "o celular que esquenta debaixo do travesseiro", "tipo": "coisa"},
    "sujeito_real_fonte": "vídeo de Petty Officer 3rd Class Brianna Bonilla, U.S. Navy, DVIDS 992138 (domínio público)",
    "bruto_livre": [D],
    "sem_3d": "a explicação é mostrada com o celular soltando fumaça de verdade (domínio público) e cenas reais de quarto",
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "creditos_descricao": "Celular em chamas: Petty Officer 3rd Class Brianna Bonilla, U.S. Navy / DVIDS 992138 (domínio público; a presença não significa apoio do DoD). Apoio (Pexels): Kampus Production, Ron Lach, Aghyad Najjar, SHVETS production, cottonbro studio, Miriam Alonso, ArtHouse Studio, KoolShooters. Música: \"8bit Dungeon Level\", Kevin MacLeod (CC BY). Sons: ElevenLabs. Fatos: Corpo de Bombeiros do Paraná.",
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
