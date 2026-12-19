import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
JET = (F + "gen_a_jet_ski_engine_revving_and_speeding_across_the_o.mp3", -9, 1.5, "a jet ski engine")
SWIM = (F + "gen_a_swimmer_doing_freestyle_strokes_splashing_water_.mp3", -10, 1.5, "water splashing")
PRAIA = (F + "gen_a_crowd_of_people_on_a_busy_beach_with_waves_and_s.mp3", -12, 1.8, "a crowd at the beach")
SWELL = (F + "gen_sea_wave_swell_deep_water_surge.mp3", -10, 1.5, "ocean waves")
SPLASH = (F + "gen_wave_crest_breaking_with_a_water_splash.mp3", -9, 1.2, "water splashing")

P1 = "tiktok_user98059378063344_7687273270479031565.mp4"   # drone, parte 1: os três lá no fundo + chegada do jet ski
P2 = "tiktok_user98059378063344_7708054078235921677.mp4"   # drone, parte 2: o jet ski levando todo mundo pra areia
NADADOR = "pixabay_175032.mp4"                               # apoio: nadador indo de lado em mar aberto (visto de cima)


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": "mar_costa", "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


cenas = [
    real("Olha", P1, 57.0, [0.48, 0.55], [1.0, 1.13], "GANCHO", "susto",
         "REAL (gancho): a praia pequenininha lá no horizonte e o grupo boiando no meio do mar", "AÇÃO: o grupo agarrado nas pranchas, longe da areia (centro = o grupo)",
         sfx=SWELL, sfx_t=0.2, _sujeito=True),
    real("o mar", P1, 73.0, [0.6, 0.76], [1.55, 1.72], "GANCHO", "aflição",
         "REAL: de perto, os três agarrados nas pranchas dos surfistas", "AÇÃO: as cabeças e as pranchas balançando (centro = o grupo)", _sujeito=True),
    real("Todo", P1, 35.5, [0.5, 0.6], [1.05, 1.2], "INÍCIO", "reconhecimento",
         "REAL: banhistas na espuma perto da areia, a praia cheia atrás (onde todo mundo tenta voltar)", "AÇÃO: gente no mar com a areia atrás (centro = os banhistas)",
         sfx=SPLASH, sfx_t=0.4, marca_erro="x", marca_em="reto"),
    real("E é isso", P1, 64.5, [0.52, 0.72], [1.2, 1.36], "INÍCIO", "aflição",
         "REAL: o grupo cansado no meio do mar, a praia longe (isso que afoga: tentar voltar reto)", "AÇÃO: gente agarrada na prancha (centro = o grupo)", _sujeito=True),
    real("pode correr", P1, 20.3, [0.5, 0.5], [1.05, 1.2], "INÍCIO", "velocidade",
         "REAL: o drone sai da areia lotada e dispara pro mar, por cima das ondas (a força pra fora; troca 19/12: o mar vazio de antes era fraco)", "AÇÃO: a praia cheia ficando pra trás e as ondas passando rápido (centro = a linha das ondas)", velocidade=1.4,
         sfx=SWELL, sfx_t=0.3, suave_ok="mar aberto visto do drone: água lisa, não é desfoque"),
    real("Mas ela", P1, 29.5, [0.5, 0.5], [1.0, 1.25], "MEIO", "virada",
         "REAL: a faixa de água escura e lisa entre a espuma das ondas (o corredor estreito)", "AÇÃO: a espuma quebrando ao lado da água escura (centro = a faixa escura)"),
    real("nadando", NADADOR, 2.0, [0.42, 0.58], [1.45, 1.6], "MEIO", "alívio",
         "APOIO: nadador indo DE LADO em mar aberto, visto de cima (o pulo do gato)", "AÇÃO: o nadador cruzando a tela de lado (centro = o nadador)",
         sfx=SWIM, sfx_t=0.2, marca_erro="certo", marca_em="lado"),
    real("Esses três", P1, 76.5, [0.55, 0.62], [1.15, 1.3], "MEIO", "torcida",
         "REAL: os surfistas segurando os três nas pranchas e o jet ski vindo lá da areia (a sorte chegando)", "AÇÃO: o grupo nas pranchas e o jet ski vindo (centro = o grupo)", sfx=(SPLASH[0], -12, 1.2, SPLASH[3]), sfx_t=0.3, _sujeito=True),
    real("e o jet", P2, 0.3, [0.55, 0.5], [1.15, 1.3], "MEIO", "humor",
         "REAL: o jet ski acelerando com os resgatados na prancha-maca (o 'táxi')", "AÇÃO: o jet ski passando com a galera em cima (centro = o jet ski)",
         sfx=JET, sfx_t=0.2, _sujeito=True),
    real("E você", P2, 8.5, [0.42, 0.62], [1.0, 1.14], "CTA", "pergunta",
         "REAL (prova na tela): o jet ski levando os três pra areia, a praia cheia na frente", "AÇÃO: o jet ski indo pra praia (centro = o jet ski)", _sujeito=True),
    real("ia nadar", P2, 27.5, [0.45, 0.62], [1.05, 1.2], "CTA", "alívio",
         "REAL (prova na tela): o jet ski chegando na areia, bombeiros e povo em volta", "AÇÃO: gente ajudando na beira (centro = o jet ski)",
         sfx=PRAIA, sfx_t=0.3, _sujeito=True),
    real("Comenta", P1, 55.0, [0.45, 0.58], [1.25, 1.1], "FINAL", "tensão",
         "loop: o drone chegando no grupo lá no fundo, termina onde o vídeo começa (a praia lá atrás)", "AÇÃO: o grupo boiando longe da areia (centro = o grupo)", _sujeito=True),
]

cfg = {
    "_versao": "v1 19/12: F2-bruto — drone do resgate de Seaside Park (TikTok do autor do drone, partes 1 e 2), faixa do título e borrado cortados; apoio Pixabay (nadador); CTA pergunta; loop no grupo lá no fundo",
    "formato": "erro_perigo",
    "impacto_em": ["Mas ela"],
    "destaques": ["praia", "três", "reto", "retorno", "olímpico", "estreita", "lado", "sorte", "táxi", "sete"],
    "musica": "jogo_antigo/tensao_perigo/grande_chefe_springspring.mp3",
    "cta": {"em": "ia", "texto": "💬 COMENTA"},
    "cta_tipo": "pergunta",
    "sujeito": {"nome": "os três banhistas levados pela corrente de retorno em Seaside Park", "tipo": "evento"},
    "sujeito_real_fonte": "filmagem de drone do resgate em Seaside Park (Nova Jersey, EUA), postada no TikTok pelo autor do drone @user98059378063344",
    "bruto_livre": [P1, P2],
    "sem_3d": "teste do formato bruto+edição (dono 17/12, BÍBLIA §0j) e F2 (dono 15/12): flagrante real do início ao fim",
    "revisao_pt_ok": "revisão manual do Claude (19/12): texto sem erro de português; dono pediu produção automática",
    "creditos_descricao": "Vídeo original (drone): @user98059378063344 no TikTok — resgate em Seaside Park, Nova Jersey (EUA). Apoio (Pixabay): Engin_Akyurt. Música: \"Great Boss\" Spring Spring (OpenGameArt, CC0). Sons: ElevenLabs. Fatos: NOAA Ocean Service e National Weather Service.",
    "excecao_dono": {
        "teste_formatos": "F2 flagrante real 10–15 s (dono 15/12) · F2-bruto — dono 17/12 (\"Eu assumo o risco\"); ~21 s como o vd056/vd057",
        "bruto_de_terceiro": "BÍBLIA §0j: flagrante viral cru do TikTok, transformado; áudio original desligado; crédito na descrição",
        "loop_visual": "último clipe = o mesmo do gancho (outro momento), termina onde o vídeo começa",
    },
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
