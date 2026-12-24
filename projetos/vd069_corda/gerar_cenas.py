import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"; T = "biblioteca_sfx/02_transicoes_sutis/"
VENTO = (F + "gen_a_strong_gust_of_wind_howling_and_roaring_past.mp3", -11, 1.6, "a strong gust of wind")
TENSA = (F + "gen_a_thick_rope_being_pulled_tight_then_released_on_a.mp3", -8, 1.4, "a thick rope pulled tight")
CORTE = (F + "gen_an_axe_chopping_through_a_thick_rope.mp3", -8, 0.9, "an axe chopping a rope")
OSSO = (F + "gen_a_dry_bone_cracking_snap.mp3", -9, 0.7, "a dry crack snap")
TIC = (F + "tick.mp3", -9, 0.5, "a ratchet clicking")
CLIQUE = (F + "gen_a_carabiner_snapping_shut_on_a_steel_cable_metallic_cli.mp3", -9, 0.6, "scissors cutting")
BAQUE = (F + "gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3", -9, 0.9, "a heavy thud")
DING = (F + "gen_single_crystal_glass_ting_bright_and_clear.mp3", -11, 0.7, "a bright glass ting")
QW = (T + "cc0_whoosh_fs-683101-quick-woosh.ogg", -9, 0.6, "a quick whoosh")
W = (T + "whoosh_grave.mp3", -9, 0.7, "a deep whoosh")

CUME = "pexels_32693341.mp4"    # cume de gelo visto de cima (Alex Chasiguano)
CORDA = "pexels_27952580.mp4"   # escalador com corda vermelha (Alex Moliski)
ANDES = "pexels_29904835.mp4"   # paredão dos Andes com escaladores (Juan Castelblanco)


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
    return {"em": em, "animacao": {"nome": "cordatoy3d", "fase": fase, "eventos": ev, "sfx": sfx},
            "clipe": "base_3d.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": "vento_calmo", "som_original": False, "revisao": "manual",
            "_sujeito": True, **kw}


cenas = [
    tres("Esse", "gancho", {"b1": "corda"}, [sx(VENTO), sx(CORTE, "b1")], "GANCHO", "susto",
         "3D (gancho): o amigo pendurado no paredão, a lâmina na corda e ela arrebenta", "AÇÃO: a corda na beirada (centro = a corda)"),
    tres("E você", "voce", {"b1": "faria"}, [sx(QW), sx(DING, "b1")], "INÍCIO", "identificação",
         "3D: o boneco aponta pra quem assiste", "AÇÃO: o rosto e o dedo (centro = o boneco)"),
    tres("No Peru", "perna", {"c2": "quebrou", "b1": "perna"}, [sx(VENTO), sx(QW, "c2"), sx(OSSO, "b1")], "INÍCIO", "aflição",
         "3D: os dois no cume (PERU, 1985); o de laranja escorrega e quebra a perna", "AÇÃO: o tombo (centro = o de laranja)",
         acao_continua="escorrega e quebra a perna"),
    tres("Descia", "descida", {"c2": "até", "b1": "pendurado"}, [sx(TENSA), sx(QW, "c2"), sx(TENSA, "b1")], "MEIO", "tensão",
         "3D: desce pela beirada até ficar pendurado no ar (ÁPICE VISÍVEL: sim)", "AÇÃO: o amigo pendurado (centro = a corda)",
         acao_continua="o amigo vai descendo até pendurar"),
    tres("Mas puxar", "puxa", {"b1": "dois"}, [sx(W), sx(TENSA, "b1")], "MEIO", "perigo",
         "3D: o de preto escorrega para a beirada", "AÇÃO: quem segura indo pro buraco (centro = o boneco)",
         acao_continua="escorrega até a beirada"),
    tres("Depois", "hora", {"b1": "hora"}, [sx(TIC), sx(DING, "b1")], "PAYOFF", "angústia",
         "3D: o relógio girando e o contador de minutos", "AÇÃO: o relógio e a corda (centro = o relógio)",
         contador={"ate": 90, "em": "uma", "ate_palavra": "meia,", "sufixo": " MIN"}),
    tres("ele cortou", "corte", {"b1": "cortou."}, [sx(QW), sx(CORTE, "b1")], "PAYOFF", "choque",
         "3D: close da lâmina e a corda arrebentando", "AÇÃO: a corda (centro = o corte)"),
    tres("O outro", "fenda", {"b1": "fenda"}, [sx(W), sx(BAQUE, "b1")], "PAYOFF", "medo",
         "3D: cai no fundo da fenda de gelo", "AÇÃO: o de laranja lá no fundo (centro = o boneco)"),
    tres("e se", "rasteja", {"b1": "dias"}, [sx(VENTO), sx(DING, "b1")], "PAYOFF", "alívio",
         "3D: se arrasta até a barraca, DIA 1, 2, 3", "AÇÃO: o de laranja rastejando (centro = o boneco)",
         acao_continua="rasteja até a barraca"),
    tres("E defendeu", "defende", {"b1": "quem"}, [sx(W), sx(DING, "b1")], "PAYOFF", "ternura",
         "3D: os dois juntos, tapinha no ombro: FEZ CERTO!", "AÇÃO: o abraço (centro = os dois)"),
    tres("Você cortava", "cta", {"b1": "Você", "b2": "cortava?"}, [sx(TENSA), sx(CLIQUE, "b1"), sx(DING, "b2")], "CTA",
         "identificação", "3D: corda na mão olhando pra câmera: CORTA? SEGURA?", "AÇÃO: o boneco com a corda (centro = o boneco)"),
    real("Comenta", CORDA, 2.0, [0.45, 0.52], [1.08, 1.3], "FINAL", "curiosidade",
         "a corda vermelha esticada num paredão de verdade", "AÇÃO: o escalador e a corda (centro = a corda)",
         sfx=TENSA, sfx_t=0.1),
    real("lembrando", ANDES, 25.0, [0.5, 0.47], [1.2, 1.4], "FINAL", "tensão",
         "loop: escaladores pequenos num paredão dos Andes, emenda no gancho", "AÇÃO: o paredão (centro = o escalador)",
         sfx=VENTO, sfx_t=0.1),
]
cenas[0]["_choque"] = "contraste"

cfg = {
    "_versao": "v1 24/12: boneco do canal faz os dois (cordatoy3d) + montanha real (Pexels); CTA pergunta",
    "formato": "recorde_historia",
    "impacto_em": ["Mas puxar"],
    "destaques": ["cortou", "corda", "perna", "nevasca", "ar", "juntos", "fenda", "três", "defendeu"],
    "musica": "jogo_antigo/acao/derrote_o_mal_hydrogene.mp3",
    "cta": {"em": "Você cortava", "texto": "💬 COMENTA AÍ"},
    "cta_tipo": "pergunta",
    "video_anterior": "vd068",   # agenda: 05/01 06h (onda, a fazer) tem que usar CTA = elogio
    "sujeito": {"nome": "os dois alpinistas", "tipo": "pessoa"},
    "excecao_dono": {
        "teste_formatos": "F3 história de pessoa 20–25 s (dono 15/12)",
        "gancho_3d": "BÍBLIA §0i item 2 (dono 15/12): sem imagem real livre dos alpinistas, o gancho já é com o personagem 3D (aplicado pelo Claude; avisado ao dono na entrega)",
    },
    "revisao_pt_ok": "revisor de português (Gemini) 24/12: 0 graves",
    "creditos_descricao": "Apoio (Pexels): Alex Moliski, Juan Castelblanco. Animação 3D própria (boneco do canal). Modelo 3D (CC BY): \"Mini Chibi Kid\" by joaobaltieri. Música: \"Slay the Evil\", HydroGene (CC0). Sons: ElevenLabs. Fatos: Joe Simpson e Simon Yates, Siula Grande, 1985.",
    "cenas": cenas,
}
Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
