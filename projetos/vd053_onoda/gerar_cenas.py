import json
F = "biblioteca_sfx/03_foley_textura/"; T = "biblioteca_sfx/02_transicoes_sutis/"
JET = (F + "gen_a_fighter_jet_flying_fast_overhead_with_a_loud_roa.mp3", -9, 2.0, "a fighter jet flying overhead")
ROCK = (F + "gen_a_rocket_motor_igniting_with_a_sudden_explosive_bl.mp3", -8, 1.5, "a rocket motor igniting")
THUD = (F + "gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3", -9, 1.0, "a heavy thud")
BONE = (F + "gen_a_dry_bone_cracking_snap.mp3", -10, 0.8, "a bone cracking")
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


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, foley="voo", sfx=None, **kw):
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [sx(sfx, em.split()[0], round(ini + 0.3, 2))]
    d.update(kw)
    return d


def tres(em, fase, ev, sfx, parte, sens, func, enq, cortes=None, **kw):
    an = {"nome": "onodatoy3d", "fase": fase, "eventos": ev, "sfx": sfx}
    if cortes: an["cortes"] = cortes
    return {"em": em, "animacao": an,
            "clipe": "pexels_39522542.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": "floresta_dia", "som_original": False, "revisao": "manual", "_sujeito": True, **kw}


STEP = (F + "gen_hiking_boots_footsteps_on_dirt_forest_trail.mp3", -11, 1.2, "boots footsteps on dirt")
TEAR = (F + "gen_a_sheet_of_paper_being_torn_in_half_quickly.mp3", -9, 1.2, "paper being torn")
DROP = (F + "gen_a_wooden_rifle_dropping_onto_soft_jungle_dirt_with_a_d.mp3", -9, 1.2, "a rifle dropping on dirt")
KNOCK = (F + "gen_a_knife_scratching_a_notch_into_tree_bark.mp3", -10, 0.8, "scratching wood")
CLICK = (F + "obturador.mp3", -10, 0.6, "a camera shutter")
RISE = (T + "whoosh_rapido.mp3", -10, 0.6, "a fast whoosh")
COCK = (F + "gen_a_rifle_bolt_being_cocked_metallic_click_clack.mp3", -10, 0.8, "a rifle bolt being cocked")
BR = "fotos reais de 1944/1974 (domínio público): únicas imagens livres do Onoda, conferidas quadro a quadro"
FILME = "filme real de 1945 do Arquivo Nacional dos EUA (domínio público): único registro livre da rendição, conferido quadro a quadro"

cenas = [
    real("Esse", "pexels_31447876.mp4", 0.3, [0.5, 0.5], [1.15, 1.35], "GANCHO", "mistério", "REAL: a selva fechada das Filipinas, a câmera procurando no meio do mato (o soldado está escondido ali)", "AÇÃO: a câmera varrendo a selva (centro = o mato)", foley="floresta_dia", sfx=STEP),
    tres("lutou", "selva", {"mira": "29"}, [sx(STEP, None), sx(COCK, None, ev="mira")], "GANCHO", "espanto", "3D: o personagem do canal no papel do Onoda, mirando o fuzil no meio da selva; câmera chegando; contador 0→29 ANOS no '29'", "AÇÃO: o soldado mirando na selva (centro = o soldado)", contador={"ate": 29, "em": "29", "ate_palavra": "anos", "sufixo": " ANOS"}),
    real("numa", "commons_President_Marcos_and_Hiroo_Onoda.jpg", 0, [0.8, 0.35], [1.0, 1.18], "GANCHO", "incredulidade", "FOTO REAL 1974: o Onoda de verdade entregando a espada (a guerra já tinha acabado)", "ROSTO: o Onoda real de quepe (centro = o Onoda)", foley="escritorio", sfx=QW, _sujeito=True, baixa_res_ok=BR, foco=[0.82, 0.3]),
    real("O Japão", "pexels_34181253.mp4", 1.0, [0.5, 0.45], [1.0, 1.15], "INÍCIO", "prova", "a bandeira do Japão: o país que se rendeu em 1945", "AÇÃO: a bandeira do Japão balançando (centro = a bandeira)", foley="vento_alto", sfx=W),
    tres("ele", "patrulha", {"b1": "Filipinas."}, [sx(STEP, None), sx(QW, None, ev="b1")], "INÍCIO", "teimosia", "3D: o Onoda patrulhando a selva com o fuzil; balão FILIPINAS", "AÇÃO: o soldado andando na selva (centro = o soldado)"),
    real("A ordem:", "commons_Hiroo_Onoda_young.jpg", 0, [0.5, 0.38], [1.05, 1.22], "INÍCIO", "seriedade", "FOTO REAL 1944: o jovem oficial Onoda, que recebeu a ordem de nunca se render", "ROSTO: o Onoda jovem de quepe (centro = o rosto)", foley="escritorio", sfx=QW, _sujeito=True, baixa_res_ok=BR, suave_ok=BR, foco=[0.5, 0.4]),
    tres("Panfleto", "panfleto", {"b1": "acabou?", "b2": "Truque"}, [sx(W, None), sx(QW, None, ev="b1"), sx(TEAR, None, ev="b2")], "MEIO", "humor", "3D: panfletos A GUERRA ACABOU caem; ele pega, lê e RASGA no 'Truque' (balão TRUQUE!)", "AÇÃO: o soldado rasgando o panfleto (centro = o panfleto)", acao_continua="o soldado pega o panfleto e rasga"),
    tres("Mas", "marcas", {"b1": "porém:"}, [sx(W, None), sx(KNOCK, None, ev="b1")], "MEIO", "tempo", "3D: o tronco cheio de risquinhos, um por mês, e o ano correndo 1945→1973", "AÇÃO: o soldado riscando o tronco (centro = os risquinhos)"),
    tres("só", "livraria", {"b1": "chefe"}, [sx(W, None), sx(QW, None, ev="b1")], "MEIO", "curiosidade", "3D: o antigo chefe, grisalho de óculos, na livraria dele (balão O CHEFE)", "AÇÃO: o chefe arrumando os livros (centro = o chefe)", foley="escritorio", _sujeito=False),
    tres("O chefe", "chefe", {"b1": "livreiro,", "b2": "1974"}, [sx(STEP, None), sx(QW, None, ev="b1"), sx(RISE, None, ev="b2")], "MEIO", "ironia", "3D: o chefe livreiro atravessa a selva com os livros e a ORDEM na mão; balões LIVREIRO → 1974", "AÇÃO: o chefe andando na selva com a ordem (centro = o chefe)", _sujeito=False),
    tres("mandar", "encontro", {"b1": "parar."}, [sx(W, None), sx(DROP, None, ev="b1")], "PAYOFF", "alívio", "3D: o chefe mostra a ordem PODE PARAR e o Onoda larga o fuzil no chão no 'parar' (ÁPICE VISÍVEL: sim)", "AÇÃO: o soldado largando o fuzil (centro = os dois)", acao_continua="o chefe mostra a ordem e o fuzil cai"),
    real("Depois,", "pexels_39522542.mp4", 1.0, [0.5, 0.5], [1.0, 1.14], "PAYOFF", "virada", "o gado Nelore no pasto brasileiro: ele virou fazendeiro no Mato Grosso do Sul", "AÇÃO: o gado andando no pasto (centro = o gado)", foley="fazenda", sfx=W),
    tres("Você", "fazenda", {"b1": "anos?"}, [sx(W, None), sx(QW, None, ev="b1")], "CTA", "dúvida", "3D: o Onoda fazendeiro de chapéu, gado atrás, dá de ombros; balão 29 ANOS? (CTA pergunta)", "AÇÃO: o fazendeiro dando de ombros (centro = o fazendeiro)", foley="fazenda"),
    real("Comenta", "pexels_31447876.mp4", 4.0, [0.5, 0.5], [1.15, 1.35], "FINAL", "loop", "LOOP REAL: a mesma selva do gancho, outro trecho da câmera — emenda no 'Esse soldado'", "AÇÃO: a câmera varrendo a selva (centro = o mato)", foley="floresta_dia", sfx=W),
]
cfg = {"_versao": "v1 18/12: F3 história de pessoa — fotos reais do Onoda (domínio público) + filme da rendição 1945 + gado Nelore (Pexels) + 3D onodatoy3d (personagem do canal no papel dele); CTA pergunta; loop 3D na selva do gancho; reclamações #43 #44 #45 aplicadas",
       "formato": "recorde_historia", "impacto_em": ["Mas tem"],
       "destaques": ["29", "anos", "guerra", "selva", "ordem", "Panfleto", "Truque", "chefe", "livreiro", "1974", "gado", "Mato"],
       "musica": "jogo_antigo/misterio/castelo_assombrado_wolfgang.mp3",
       "cta": {"em": "ordem por", "texto": "💬 COMENTA"}, "cta_tipo": "pergunta",
       "sujeito": {"nome": "Hiroo Onoda", "tipo": "pessoa"},
       "revisao_pt_ok": "revisão manual do Claude (18/12): texto sem erro de português; dono pediu produção automática",
       "excecao_dono": {"teste_formatos": "F3 história de pessoa 20–25 s (dono 15/12)",
                        "3d_intercalado": "não existe vídeo livre do Onoda na selva; fotos reais dele + o personagem do canal no papel dele (R23)",
                        "loop_visual": "último clipe = a mesma selva real do gancho, outro trecho"},
       "cenas": cenas}
cfg["creditos_descricao"] = ('Fotos do Hiroo Onoda (1944 e 1974): domínio público, Wikimedia Commons (Palácio Malacañang). '
 'Vídeos (Pexels): Syed Imtiaz, Jr Sardo, Dr. Mohammad Hoque. Modelos 3D (CC BY): "Palm Trees" by yadrogames, "Low Poly Jungle Plant Package" by PerfectioNH3, '
 '"Low-Poly Arisaka Type 99" by TastyTony, "Low Poly Cow" by kenchoo, "Mini Chibi Kid" by joaobaltieri. '
 'Música: "Castelo assombrado" Wolfgang_ (CC0). Sons: ElevenLabs.')
json.dump(cfg, open("/home/user/Viitu-Shorts/projetos/vd053_onoda/cenas.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(cenas))
