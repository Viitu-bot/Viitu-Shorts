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
    an = {"nome": "ejetortoy3d", "fase": fase, "eventos": ev, "sfx": sfx}
    if cortes: an["cortes"] = cortes
    return {**kw, "em": em, "animacao": an,
            "clipe": "pexels_32298290.mp4", "inicio": 0, "manter": True, "_parte": parte, "_sensacao": sens,
            "_funcao": func, "_enquadramento": enq, "foley": "voo", "som_original": False, "revisao": "manual", "_sujeito": True}


cenas = [
    real("Ejetar", "pexels_32298290.mp4", 3.4, [0.5, 0.4], [1.2, 1.35], "GANCHO", "perigo", "gancho real: o caça F-16 passando colado na câmera", "AÇÃO: o caça cortando o céu (centro = o caça)", sfx=JET, _sujeito=True),
    real("pode", "dod52563_a10perto.mp4", 1.5, [0.5, 0.45], [1.0, 1.12], "GANCHO", "espanto", "EJEÇÃO REAL de perto: a cobertura voa, o foguete do assento explode e o piloto sai voando de dentro do caça (filme da Força Aérea dos EUA)", "AÇÃO: o assento saindo do caça com o foguete aceso (centro = o assento)", sfx=ROCK, _sujeito=True, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro"),
    real("e isso", "dod52563_alca2.mp4", 1.0, [0.5, 0.5], [1.0, 1.12], "GANCHO", "tensão", "REAL: dentro da cabine, o assento arranca e sai pra cima (filme da Força Aérea dos EUA)", "AÇÃO: o assento saindo da cabine (centro = o assento)", foley="hangar", sfx=THUD, _sujeito=True, velocidade=0.7, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro", layout="inteiro"),
    tres("Embaixo", "voo", {"foguete": "foguete.", "fogo": "dispara"}, [sx(JET, None), sx(QW, None, ev="foguete"), sx(ROCK, None, ev="fogo")], "INÍCIO", "impacto", "3D: o personagem do canal pilotando o caça em voo, câmera na janela da cabine (nuvens e chão passando); no 'foguete' o caça fica transparente e mostra o foguete embaixo do assento; no 'dispara' a cobertura voa e o assento sai do caça", "AÇÃO: o piloto voando na cabine e ejetando do caça (centro = o piloto)", acao_continua="o caça voando e o piloto ejetando", cortes=[{"em": "foguete", "zoom": 1.0, "foco": [0.5, 0.5]}]),
    tres("A força", "forca", {"b1": "dezoito"}, [sx(W, None), sx(THUD, None, ev="b1")], "INÍCIO", "pressão", "3D: o assento no ar, seta vermelha de baixo pra cima: 18 G", "AÇÃO: o piloto esmagado no assento (centro = o piloto)"),
    real("É", "dod52563_a10.mp4", 5.6, [0.5, 0.45], [1.0, 1.12], "INÍCIO", "susto", "EJEÇÃO REAL de longe: o rastro do foguete subindo e o assento lá no alto, longe do caça (filme da Força Aérea dos EUA)", "AÇÃO: o rastro do foguete e o assento no alto (centro = o rastro)", foley="vento", sfx=W, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro", layout="inteiro"),
    tres("empurrando", "coluna", {"b1": "cima."}, [sx(W, None), sx(THUD, None, ev="b1")], "INÍCIO", "pressão", "3D: a coluna de ossinhos em cima do assento, a seta vermelha empurra de baixo pra cima e os discos encolhem no 'cima'", "AÇÃO: a coluna sendo empurrada pra cima (centro = a coluna)"),
    real("Um piloto", "pexels_10419525.mp4", 0.1, [0.5, 0.5], [1.1, 1.25], "MEIO", "tensão", "a cabine do avião, onde o piloto senta", "AÇÃO: painel aceso da cabine (centro = o painel)", sfx=JET),
    tres("vira", "forca", {"b1": "vira", "b2": "tonelada"}, [sx(W, None), sx(QW, None, ev="b1"), sx(THUD, None, ev="b2")], "MEIO", "peso", "3D: o bloco de 1,4 tonelada desce em cima do piloto (80 KG = 1,4 TON)", "AÇÃO: o peso esmagando o piloto (centro = o piloto)"),
    real("em cima da", "pexels_5030439.mp4", 0.5, [0.5, 0.4], [1.2, 1.35], "MEIO", "detalhe", "raio-x da coluna (onde o peso cai)", "CLOSE: a coluna no raio-x (centro = a coluna)", foley="hangar", sfx=QW),
    real("Só", "pexels_9196825.mp4", 0.5, [0.5, 0.45], [1.0, 1.15], "MEIO", "curiosidade", "torre de bloquinhos: a coluna não é uma barra, é peça em cima de peça", "AÇÃO: a torre de bloquinhos (centro = a torre)", foley="hangar", suave_ok="fundo branco liso, conferido quadro a quadro"),
    real("São", "pexels_6952627.mp4", 0.5, [0.45, 0.5], [1.1, 1.25], "MEIO", "fragilidade", "bloquinhos empilhados um em cima do outro (ossinhos empilhados)", "MÃO: a mão empilhando (centro = a pilha)", foley="hangar", sfx=THUD, suave_ok="mesa lisa, conferido quadro a quadro"),
    tres("na pancada", "coluna", {"b1": "amassam"}, [sx(W, None), sx(THUD, None, ev="b1")], "MEIO", "choque", "3D: a coluna de ossinhos; a força empurra de baixo e os discos amassam (AMASSA)", "AÇÃO: os ossinhos se amassando (centro = a coluna)"),
    real("Mas", "dod52563_formacao.mp4", 0.2, [0.6, 0.5], [1.1, 1.24], "MEIO", "virada", "REAL: quatro caças voando juntos: mas tem um porém, de cada dez pilotos que se salvam… (filme da Força Aérea dos EUA)", "AÇÃO: os caças em formação (centro = os caças)", sfx=THUD, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro", layout="inteiro"),
    tres("dois", "coluna", {"b1": "dois", "b2": "quebram"}, [sx(W, None), sx(THUD, None, ev="b1"), sx(BONE, None, ev="b2")], "MEIO", "dor", "3D: a coluna amassa e dois ossinhos ficam vermelhos: QUEBRA", "AÇÃO: os ossinhos rachando (centro = os ossinhos vermelhos)"),
    real("Um tripulante", "dod52563_chute.mp4", 5.6, [0.55, 0.55], [1.38, 1.52], "MEIO", "alívio", "EJEÇÃO REAL: o tripulante que ejetou caindo e o paraquedas saindo (filme da Força Aérea dos EUA)", "AÇÃO: o piloto e o paraquedas no céu (centro = o piloto)", foley="vento", sfx=W, _sujeito=True, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro", layout="inteiro"),
    tres("contou", "coluna", {"b1": "contou", "b3": "polegada"}, [sx(W, None), sx(THUD, None, ev="b1"), sx(QW, None, ev="b3")], "MEIO", "espanto", "3D: a coluna amassa e a régua mostra a altura que ele perdeu: −2,5 CM", "AÇÃO: a régua marcando −2,5 CM (centro = a régua)", cortes=[{"em": "isso", "zoom": 1.25, "foco": [0.66, 0.45]}]),
    tres("Os estudos", "reto", {"b1": "reto", "fogo": "tranco."}, [sx(W, None), sx(QW, None, ev="b1"), sx(ROCK, None, ev="fogo")], "MEIO", "firmeza", "3D: o piloto curvado na cabine se endireita no 'reto' (balão COLUNA RETA) e ejeta do caça no 'tranco'", "AÇÃO: o piloto se endireitando e ejetando (centro = o piloto)", acao_continua="o piloto se endireita e ejeta", cortes=[{"em": "reto", "zoom": 1.12, "foco": [0.5, 0.45]}]),
    real("E mesmo", "dod52563_separa.mp4", 6.5, [0.45, 0.45], [1.0, 1.12], "PAYOFF", "alívio", "EJEÇÃO REAL: o piloto se solta do assento e o paraquedas abre: o assento salvou (filme da Força Aérea dos EUA)", "AÇÃO: o paraquedas abrindo (centro = o piloto)", foley="vento", sfx=W, _sujeito=True, baixa_res_ok="filme real de 1981 da Força Aérea dos EUA: único registro livre de ejeção real, conferido quadro a quadro", layout="inteiro"),
    real("cerca", "pexels_33800546.mp4", 3.5, [0.55, 0.6], [1.3, 1.45], "PAYOFF", "orgulho", "o caça de volta na pista", "AÇÃO: o caça taxiando (centro = o caça)", sfx=JET),
    tres("Quem", "paraquedas", {"b1": "alto."}, [sx(W, None), sx(QW, None, ev="b1")], "CTA", "elogio", "3D: o personagem do canal descendo de paraquedas, salvo, o assento vazio caindo; no 'alto' ele ergue o punho (balão MAIS ALTO)", "AÇÃO: o piloto no paraquedas comemorando (centro = o piloto)"),
    real("Se", "pexels_32298290.mp4", 1.95, [0.5, 0.4], [1.2, 1.35], "FINAL", "loop", "LOOP: o mesmo caça do gancho, termina onde o vídeo começa", "AÇÃO: o caça (centro = o caça)", sfx=JET, suave_ok="céu liso, conferido quadro a quadro"),
]
cfg = {"_versao": "v3 17/12 (reclamação #44: sem reação de banco de imagem; personagem e filme real no lugar) · v2 (reclamação #43): 3D com o caça voando e a ejeção na palavra + ejeções reais do filme da Força Aérea (domínio público); antes v1: F4 explicação longa — caças reais (Pexels) + 3D ejetortoy3d (dispara, forca, coluna) intercalado; CTA elogio; loop no caça do gancho",
       "formato": "por_dentro", "impacto_em": ["Mas tem"],
       "destaques": ["baixo", "foguete", "dezoito", "coluna", "tonelada", "ossinhos", "amassam", "quebram", "polegada", "reto", "nove"],
       "musica": "jogo_antigo/acao/fase2_subspaceaudio.mp3",
       "cta": {"em": "fim", "texto": "🔔 SE INSCREVE"}, "cta_tipo": "elogio",
       "sujeito": {"nome": "o piloto que ejeta do caça", "tipo": "coisa"},
       "revisao_pt_ok": "revisão manual do Claude (17/12): texto sem erro de português; dono pediu produção automática",
       "excecao_dono": {"teste_formatos": "F4 explicação longa 45–60 s (dono 15/12)",
                        "3d_intercalado": "não existe vídeo livre de ejeção real nem de dentro da coluna; o 3D entra em blocos curtos entre os clipes reais",
                        "loop_visual": "último clipe = o mesmo caça do gancho, termina onde o vídeo começa"},
       "cenas": cenas}
cfg["creditos_descricao"] = ('Vídeos (Pexels): Ali, Giannis Brakopoulos, Ivan S, Ron Lach, Artem Podrez, Osman Başkurt. '
 'Ejeções reais: filme "Ejection Decision – A Second Too Late" (1981), Departamento de Defesa dos EUA (domínio público, archive.org). '
 'Caça 3D: "F-16 jet" by rickslash (CC BY). Personagem 3D: "Mini Chibi Kid" by joaobaltieri (CC BY). Assento e coluna 3D: animação Viitu Shorts. '
 'Música: "5 Action Chiptunes – Stage 2" Juhani Junkala/SubspaceAudio (CC0). Sons: ElevenLabs.')
json.dump(cfg, open("/home/user/Viitu-Shorts/projetos/vd052_ejetor/cenas.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(cenas))
