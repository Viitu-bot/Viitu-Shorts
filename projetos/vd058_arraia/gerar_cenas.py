import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
SWELL = (F + "gen_sea_wave_swell_deep_water_surge.mp3", -10, 1.5, "ocean waves")
SPLASH = (F + "gen_wave_crest_breaking_with_a_water_splash.mp3", -9, 1.2, "water splashing")
SWIM = (F + "gen_a_swimmer_doing_freestyle_strokes_splashing_water_.mp3", -11, 1.3, "water splashing")

N = "tiktok_news.com.au_7707228370609753362.mp4"   # drone, limpo depois dos 3,3 s (antes há tarja do canal)
D = "drone_limpo.mp4"                              # mesma filmagem (cópia do accuweather) sem o texto do canto
PERTO = "pexels_40092050.mp4"                      # arraia grande e calma, de perto
IRWIN = "commons_steve_irwin.jpg"                  # foto de Richard Giles, CC BY 2.0 (Wikimedia Commons)
AREIA = "pexels_33502040.mp4"                      # arraia na areia; depois levanta areia e vai embora
PINTADA = "pixabay_207042.mp4"                     # arraia pintada na areia, rabo com ferrão à mostra
PERNAS = "pexels_12944899.mp4"                     # pernas andando debaixo d'água
PE = "pexels_40758238.mp4"                         # pé na areia do raso


def cena(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": "mar_costa", "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    cena("Um bicho", N, 2.75, [0.48, 0.6], [1.8, 1.96], "GANCHO", "susto",
         "REAL (gancho): a arraia enorme encostando nos dois e a água explodindo", "AÇÃO: espuma e os dois em cima do bicho (centro = o choque)",
         sfx=SPLASH, sfx_t=0.1, _sujeito=True, _nota=9),
    cena("o Caçador", IRWIN, 0.0, [0.47, 0.45], [1.0, 1.14], "GANCHO", "perigo",
         "FOTO real do Caçador de Crocodilos (Steve Irwin)", "AÇÃO: o rosto e o microfone (centro = o rosto)", legenda_y=1250),
    cena("E olha", N, 0.0, [0.75, 0.66], [1.62, 1.48], "INÍCIO", "espanto",
         "REAL: a sombra preta gigante vindo na direção dos dois (o tamanho)", "AÇÃO: a arraia à direita, os banhistas à esquerda (centro = a arraia)",
         sfx=SWELL, sfx_t=0.2, _sujeito=True, suave_ok="água lisa vista do drone: não é desfoque"),
    cena("tapete", D, 1.3, [0.66, 0.45], [1.45, 1.7], "INÍCIO", "aflição",
         "REAL: de perto, o tapete com ferrão chega no pé e encosta", "AÇÃO: a arraia tocando os dois (centro = o encontro)",
         sfx=SWELL, sfx_t=0.4, _sujeito=True, suave_ok="água lisa vista do drone: não é desfoque"),
    cena("Não é", PERTO, 1.0, [0.5, 0.55], [1.0, 1.12], "INÍCIO", "alívio",
         "APOIO: arraia calma parada perto da areia (ela não está atacando)", "AÇÃO: o corpo da arraia balançando devagar (centro = a arraia)", foco=[0.53, 0.5]),
    cena("arraia usa", PINTADA, 0.5, [0.5, 0.55], [1.0, 1.15], "INÍCIO", "curiosidade",
         "APOIO: o rabo comprido na areia, o ferrão é a defesa", "AÇÃO: o rabo esticado (centro = o rabo)", foco=[0.46, 0.5]),
    cena("Mas pisa", N, 6.2, [0.5, 0.47], [1.3, 1.5], "MEIO", "perigo",
         "REAL: os dois pisando e tropeçando em cima, espuma e areia", "AÇÃO: pernas e espuma (centro = os dois)",
         sfx=SPLASH, sfx_t=0.2, _sujeito=True, marca_erro="x", marca_em="pisa"),
    cena("pra ver", N, 8.75, [0.6, 0.55], [1.25, 1.45], "MEIO", "susto",
         "REAL: os dois saindo correndo, a mancha escura logo atrás", "AÇÃO: gente fugindo da arraia (centro = os dois)",
         sfx=SWIM, sfx_t=0.3, _sujeito=True),
    cena("O truque", PERNAS, 0.8, [0.5, 0.55], [1.0, 1.15], "MEIO", "curiosidade",
         "APOIO: pernas andando no fundo, visto debaixo d'água (arrastar o pé)", "AÇÃO: os passos no fundo (centro = os pés)",
         sfx=SWIM, sfx_t=0.3),
    cena("ela sente", AREIA, 3.0, [0.5, 0.55], [1.05, 1.2], "MEIO", "alívio",
         "APOIO: a arraia levanta areia e vaza", "AÇÃO: a arraia indo embora na nuvem de areia (centro = a arraia)",
         sfx=SWELL, sfx_t=0.2),
    cena("Quem", PE, 1.0, [0.45, 0.66], [1.15, 1.3], "CTA", "identificação",
         "APOIO: o pé arrastando na areia do raso", "AÇÃO: o pé entrando na água (centro = o pé)", sfx=(SPLASH[0], -13, 1.0, SPLASH[3]), sfx_t=0.2),
    cena("igual", D, 10.3, [0.72, 0.68], [1.2, 1.4], "CTA", "alívio",
         "REAL (prova na tela): os dois escapando pela onda", "AÇÃO: os dois saindo do susto (centro = os dois)",
         sfx=SPLASH, sfx_t=0.3, _sujeito=True),
    cena("Se não", N, 11.9, [0.45, 0.4], [1.3, 1.55], "FINAL", "tensão",
         "loop: a arraia sozinha, enorme, indo embora ('um bicho desses')", "AÇÃO: o vulto preto deslizando (centro = a arraia)",
         _sujeito=True),
]

cfg = {
    "_versao": "v1 24/12: F2-bruto — drone de Bermagui (@trapman_australia), voz nova, apoios Pexels; CTA elogio; loop no bicho",
    "formato": "erro_perigo",
    "impacto_em": ["Mas pisa"],
    "destaques": ["bicho", "matou", "tapete", "ferrão", "defender", "pisa", "arrastar", "esperto"],
    "musica": "jogo_antigo/tensao_perigo/chefe_masmorra_kevin_macleod.mp3",
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "sujeito": {"nome": "a arraia gigante e os dois banhistas", "tipo": "evento"},
    "sujeito_real_fonte": "filmagem de drone de Jason Moyce (@trapman_australia), Austrália, repostada no TikTok por @news.com.au e @accuweather",
    "bruto_livre": [N, D],
    "sem_3d": "formato bruto+edição (dono 17/12, BÍBLIA §0j) e F2 (dono 15/12): flagrante real com apoio de banco livre",
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "creditos_descricao": "Vídeo original (drone): Jason Moyce, @trapman_australia (TikTok via @news.com.au e @accuweather). Foto de Steve Irwin: Richard Giles, CC BY 2.0 (Wikimedia Commons). Apoio (Pexels): Pitter Pin, Jordi Alcazar González, Антон Залевський, Дар'я Ващенко-Панкіна. Apoio (Pixabay): NTbk. Música: \"8bit Dungeon Boss\" Kevin MacLeod (CC BY). Sons: ElevenLabs. Fatos: California State Parks e Poison Control.",
    "excecao_dono": {
        "teste_formatos": "F2 flagrante real 10–15 s (dono 15/12) · F2-bruto — dono 17/12 (\"Eu assumo o risco\"); ~22 s como o vd055–vd057",
        "bruto_de_terceiro": "BÍBLIA §0j: flagrante viral cru do TikTok, transformado; áudio original desligado; crédito na descrição",
        "loop_visual": "último clipe = a mesma arraia do gancho, em outro momento",
    },
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
