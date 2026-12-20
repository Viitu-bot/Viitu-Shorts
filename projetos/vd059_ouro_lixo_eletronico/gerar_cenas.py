import json
from pathlib import Path

F = "biblioteca_sfx/03_foley_textura/"
FACA = (F + "gen_metal_blade_scraping_circuit_board.mp3", -10, 1.2, "a metal scrape")   # gerado 20/12, earshot strong
DESPEJA = (F + "gen_many_glass_marbles_pouring_into_a_metal_bucket.mp3", -11, 1.5, "coins dropping")   # earshot 20/12: strong
BOLHA = (F + "underwater_bubbles.mp3", -12, 1.5, "liquid bubbling")
PINGO = (F + "water_drip.mp3", -10, 1.2, "pouring water")   # earshot 20/12: strong
FOGO = (F + "gen_flames_igniting_with_a_sudden_fire_whoosh.mp3", -9, 1.5, "flames igniting")
DING = (F + "gen_a_short_crisp_metallic_ding_like_tapping_a_glass_w.mp3", -10, 0.8, "a short metallic ding")
CHIADO = (F + "gen_slow_soft_air_leaking_hiss_from_a_small_hole.mp3", -12, 1.5, "a soft hiss")

RIPPLE = (F + "gen_calm_sea_water_settling_gentle_quiet_ripple.mp3", -12, 1.5, "water rippling")
DESPEJO_AGUA = (F + "gen_water_jet_splashing_down_into_a_pool.mp3", -13, 1.5, "liquid pouring and splashing")
TINIDO = (F + "gen_single_glass_marble_clink.mp3", -12, 0.8, "a single clink")
ROLOS = (F + "gen_glass_marbles_rolling_on_spinning_metal_rollers_ra.mp3", -12, 1.5, "objects rolling on metal rollers")
CLIQUE = (F + "gen_cockpit_switches_and_buttons_clicking_with_soft_el.mp3", -13, 1.0, "switches clicking")
RUGIDO = (F + "gen_fire_crackling_and_roaring_inside_a_room.mp3", -12, 2.0, "fire roaring")

# Os 3 brutos são da mesma refinaria (@goldman.germany, TikTok): filmagem própria do processo, sem narração.
A = "tiktok_goldman.germany_7701778328323132705.mp4"   # 29,1 mi views: o processo inteiro, EM ORDEM (bruto cronológico)
B = "tiktok_goldman.germany_7700693416534969632.mp4"   # 16,6 mi: o mesmo processo com outra montagem + o fim com as barras
C = "tiktok_goldman.germany_7695338906845252897.mp4"   # 8,7 mi: o mesmo processo filmado de outro jeito
Q = "pexels_35761695.mp4"                               # pedreira com trator (ELLUJE, Pexels)
R = "pexels_10470834.mp4"                               # memória RGB de computador (boudib islam, Pexels)
S = "pexels_12271136.mp4"                               # computadores velhos empilhados (Sasha Poberailo, Pexels)
T = "pixabay_140076.mp4"                                # monte de placas trituradas (ke_nny, Pixabay)
K = "pexels_8326949.mp4"                                # cientista cheirando o vapor do frasco (Kindel Media, Pexels)


def real(em, clipe, ini, alvo, zoom, parte, sens, func, enq, sfx=None, sfx_t=0.3, foley="oficina", **kw):
    zoom = [zoom[0], round(max(zoom[1], zoom[0] + 0.15), 2)]     # R16: a câmera anda ≥ 0,12 até o alvo
    d = {"em": em, "clipe": clipe, "inicio": ini, "alvo": alvo, "zoom": zoom, "_parte": parte, "_sensacao": sens,
         "_funcao": func, "_enquadramento": enq, "foley": foley, "som_original": False, "revisao": "manual"}
    if sfx:
        d["sfx_cena"] = [{"arquivo": sfx[0], "db": sfx[1], "dur": sfx[2], "desc": sfx[3], "em": em.split()[0],
                          "no_clipe": round(ini + sfx_t, 2)}]
    d.update(kw)
    return d


# zoom ≥ 1,25 com alvo y ≥ 0,58 nos brutos: corta a faixa de texto do topo (A/B até 15% da altura, C até 17%)
cenas = [
    real("Esse ovo", B, 34.8, [0.5, 0.62], [1.3, 1.45], "GANCHO", "espanto",
         "REAL (gancho): o ovo de ouro maciço na palma da mão", "CLOSE no objeto: o ovo brilhando na mão (centro = o ovo)",
         trecho_conferido="34,75–36,25 s conferido quadro a quadro: a mesma mão com o ovo, sem corte", _sujeito=True),
    real("lixo de", A, 4.8, [0.5, 0.62], [1.25, 1.4], "GANCHO", "nojo",
         "REAL: saco de placas velhas despejado (o lixo de computador)", "AÇÃO: as placas caindo do saco (centro = as placas)",
         sfx=DESPEJA, sfx_t=0.1),
    real("E ninguém", Q, 0.3, [0.5, 0.55], [1.05, 1.2], "INÍCIO", "escala",
         "APOIO: pedreira com trator (o jeito velho de achar ouro: cavar)", "AÇÃO de longe: o trator na cava (centro = o trator)", foley="obra"),
    real("no chão", Q, 15.5, [0.5, 0.6], [1.12, 1.27], "INÍCIO", "peso",
         "APOIO: terra e pedra sendo revirada", "CLOSE: a pedra/terra (centro = a terra)", foley="obra"),
    real("Celular", S, 1.0, [0.5, 0.5], [1.05, 1.2], "INÍCIO", "reconhecimento",
         "APOIO: computadores velhos empilhados (o que todo mundo joga fora)", "CLOSE no objeto: os gabinetes e o teclado (centro = os computadores)"),
    real("escondem", C, 13.25, [0.5, 0.62], [1.3, 1.45], "INÍCIO", "curiosidade",
         "REAL: a mão revirando o monte de beiradas douradas (o ouro escondido)", "CLOSE: a mão no monte (centro = a mão)", velocidade=0.75, sfx=(DESPEJA[0], -14, 1.0, DESPEJA[3]), sfx_t=0.2, _sujeito=True),
    real("só que", C, 2.8, [0.5, 0.62], [1.3, 1.45], "INÍCIO", "detalhe",
         "REAL: lasquinhas de ouro fininhas saindo da placa (bem fininho)", "CLOSE (detalhe): a lâmina tirando a película (centro = as lascas)",
         sfx=FACA, sfx_t=0.6, _sujeito=True),
    real("Uma tonelada", T, 1.0, [0.5, 0.6], [1.1, 1.25], "INÍCIO", "escala",
         "APOIO: monte de placas trituradas (a tonelada de sucata)", "CLOSE: o monte de placas (centro = as placas)", foco=[0.3, 0.5]),
    real("cem vezes", B, 56.3, [0.5, 0.6], [1.25, 1.4], "INÍCIO", "ganância",
         "REAL: pilha de barras de ouro (o tamanho do prêmio)", "CLOSE no objeto: as barras empilhadas (centro = as barras)", sfx=(DING[0], -14, 0.8, DING[3]), sfx_t=0.35, _sujeito=True),
    real("que uma", Q, 4.0, [0.5, 0.55], [1.1, 1.25], "INÍCIO", "contraste",
         "APOIO: a pedreira de novo, pedra bruta sem brilho (a comparação)", "AÇÃO de longe: a cava de pedra (centro = a pedra)", foley="obra"),
    real("O tesouro", C, 7.0, [0.5, 0.62], [1.3, 1.45], "MEIO", "curiosidade",
         "REAL: o montinho de lascas douradas do lado da memória", "CLOSE (detalhe): as lascas e a placa (centro = as lascas)", velocidade=0.97, _sujeito=True),
    real("dentinhos", B, 0.3, [0.62, 0.6], [1.3, 1.45], "MEIO", "detalhe",
         "REAL: a faca raspando os dentinhos dourados da memória (o tesouro de perto)", "CLOSE (detalhe): a faca nos dentinhos (centro = os contatos)",
         sfx=FACA, sfx_t=0.2, seta=[430, 760, 140], _sujeito=True),
    real("Ouro não", C, 15.0, [0.5, 0.62], [1.3, 1.45], "MEIO", "satisfação",
         "REAL: punhado de contatos dourados na mão, brilhando sem ferrugem", "CLOSE: a mão cheia (centro = os contatos)",
         sfx=(DESPEJA[0], -14, 1.0, DESPEJA[3]), sfx_t=0.6, velocidade=0.9,
         trecho_conferido="15,0–16,4 s conferido no quadro: mão com os contatos, sem corte", _sujeito=True),
    real("o contato", R, 1.0, [0.5, 0.5], [1.08, 1.23], "MEIO", "reconhecimento",
         "APOIO: memória de computador acesa (o contato que nunca falha quando você encaixa)", "CLOSE no objeto: a memória (centro = a placa)"),
    real("Primeiro", C, 0.1, [0.5, 0.62], [1.3, 1.45], "MEIO", "ação",
         "REAL: o tiozinho raspando a beirada da placa", "CLOSE (detalhe): a lâmina na beirada (centro = a beirada)"),
    real("beirada dourada", A, 10.0, [0.5, 0.62], [1.25, 1.4], "MEIO", "fartura",
         "REAL: as beiradas douradas despencando na caixa", "AÇÃO: as beiradas caindo (centro = o monte)", sfx=DESPEJA, sfx_t=0.1),
    real("e o resto", B, 5.65, [0.5, 0.6], [1.25, 1.4], "MEIO", "desprezo",
         "REAL: o monte de placas velhas que sobra (a sucata)", "CLOSE: as placas amontoadas (centro = as placas)", velocidade=0.6,
         trecho_conferido="5,6–6,8 s: corte detectado em 5,60 e 6,83; a cena usa 5,65–6,81"),
    real("Aí entra", C, 17.3, [0.5, 0.62], [1.3, 1.45], "MEIO", "perigo",
         "REAL: o ácido sendo despejado no balde de contatos", "AÇÃO: o líquido caindo no balde (centro = o jato)", sfx=DESPEJO_AGUA, sfx_t=0.2),
    real("que come", A, 12.35, [0.5, 0.62], [1.25, 1.4], "MEIO", "tensão",
         "REAL: a mão de luva mexendo os contatos dentro do banho", "CLOSE: a mão dentro do líquido (centro = a mão)", velocidade=0.6,
         sfx=BOLHA, sfx_t=0.9, trecho_conferido="12,3–13,8 s conferido no quadro: mão no banho, sem corte"),
    real("Sem chão", A, 14.1, [0.5, 0.62], [1.25, 1.4], "MEIO", "revelação",
         "REAL: o balde com a película dourada soltando e boiando", "CLOSE: a película no balde (centro = o dourado)", sfx=RIPPLE, sfx_t=2.0, _sujeito=True),
    real("fica boiando", C, 8.5, [0.5, 0.62], [1.3, 1.45], "MEIO", "encanto",
         "REAL: o tubo cheio de lasquinhas douradas, igual purpurina", "CLOSE (detalhe): as lascas no tubo (centro = o tubo)", velocidade=0.88, _sujeito=True),
    real("Esse caldo", A, 18.0, [0.5, 0.62], [1.25, 1.4], "MEIO", "nojo",
         "REAL: o caldo verde (o cobre dissolvido) no balde", "CLOSE: a superfície verde (centro = o caldo)", velocidade=0.67, sfx=(BOLHA[0], -14, 1.2, BOLHA[3]), sfx_t=0.6),
    real("o ouro fica", C, 36.6, [0.5, 0.62], [1.3, 1.45], "MEIO", "alívio",
         "REAL: o caldo passando pelo pano e o ouro ficando preso", "AÇÃO: o despejo no pano (centro = o pano)", sfx=PINGO, sfx_t=0.2, _sujeito=True),
    real("Mas aquilo", A, 22.6, [0.5, 0.62], [1.25, 1.4], "MEIO", "virada",
         "REAL: a borra dourada no pano, ainda suja", "CLOSE: a borra no pano (centro = a borra)", velocidade=0.72, _sujeito=True),
    real("Ele dissolve", A, 25.1, [0.5, 0.62], [1.25, 1.4], "MEIO", "mistério",
         "REAL: a mão de luva trabalhando no balde de inox", "AÇÃO: a mão no balde (centro = a mão)", sfx=RIPPLE, sfx_t=0.7),
    real("e outro", C, 29.3, [0.5, 0.62], [1.3, 1.45], "MEIO", "química",
         "REAL: o tambor azul com o líquido da química", "CLOSE: o tambor (centro = o líquido)"),
    real("voltar", A, 27.8, [0.5, 0.62], [1.25, 1.4], "MEIO", "satisfação",
         "REAL: a esponja de ouro limpinha no fundo do balde", "CLOSE no objeto: a esponja dourada (centro = a esponja)", sfx=RIPPLE, sfx_t=0.9, _sujeito=True),
    real("Sobra", C, 39.6, [0.5, 0.64], [1.3, 1.45], "MEIO", "expectativa",
         "REAL: a esponja amarela no pano", "CLOSE: a esponja (centro = a esponja)", _sujeito=True),
    real("que vai", A, 30.1, [0.5, 0.62], [1.25, 1.4], "MEIO", "calor",
         "REAL: o maçarico derretendo o ouro na cumbuca", "AÇÃO: a chama no ouro (centro = a cumbuca)", sfx=FOGO, sfx_t=0.1, _sujeito=True),
    real("Derrete", A, 33.15, [0.5, 0.64], [1.25, 1.4], "MEIO", "orgulho",
         "REAL: a pepita pronta na mão (o ovo do gancho, agora com a resposta)", "CLOSE no objeto: o ovo na mão (centro = o ouro)", velocidade=0.97,
         trecho_conferido="33,1–35,0 s conferido no quadro: mão com o ovo, sem corte", _sujeito=True),
    real("e a balança", A, 42.9, [0.5, 0.6], [1.25, 1.4], "MEIO", "espanto",
         "REAL: a balança subindo até 2.000 g com a pepita em cima (ÁPICE VISÍVEL: sim)", "CLOSE (detalhe): o visor (centro = o número)",
         sfx=DING, sfx_t=1.1, _sujeito=True),
    real("Só que", C, 23.3, [0.5, 0.62], [1.3, 1.45], "MEIO", "alerta",
         "REAL: o caldo da química no balde (não é coisa de quintal)", "CLOSE: o caldo verde (centro = a superfície)"),
    real("o vapor", K, 1.0, [0.45, 0.45], [1.05, 1.2], "MEIO", "perigo",
         "APOIO: homem de jaleco cheirando o vapor do frasco de química (o perigo do vapor)", "CLOSE: o rosto e o frasco (centro = o nariz no vapor)",
         sfx=CHIADO, sfx_t=0.2),
    real("Tirar ouro", B, 52.0, [0.5, 0.6], [1.25, 1.4], "CTA", "satisfação",
         "REAL (prova na tela): as barras de ouro rolando prontas", "AÇÃO: as barras passando (centro = as barras)", sfx=ROLOS, sfx_t=0.8, _sujeito=True),
    real("igual você", B, 49.1, [0.5, 0.62], [1.25, 1.4], "CTA", "orgulho",
         "REAL (prova na tela): a pilha de barras sendo acertada no martelo", "AÇÃO: o martelo nas barras (centro = as barras)",
         sfx=(DING[0], -13, 0.8, DING[3]), sfx_t=0.7, _sujeito=True),
    real("Se ainda", C, 48.55, [0.5, 0.64], [1.3, 1.45], "FINAL", "expectativa",
         "loop: o maçarico derretendo o ouro (o próximo quadro é o ovo pronto do gancho)", "AÇÃO: a chama na cumbuca (centro = a cumbuca)",
         velocidade=0.82, sfx=RUGIDO, sfx_t=0.3, _sujeito=True),
]

cfg = {
    "_versao": "v1 20/12: F5 processo (formato d'A Vida, 60–90 s) — ouro do lixo eletrônico, 3 brutos do TikTok @goldman.germany + apoio Pexels/Pixabay; CTA elogio; loop no maçarico → ovo",
    "formato": "processo",
    "impacto_em": ["Mas aquilo"],
    "destaques": ["ouro", "lixo", "buraco", "cem", "dentinhos", "enferruja", "ácido", "purpurina", "verde", "sujeira",
                  "maçarico", "quilos", "pulmão", "esperta"],
    "musica": "jogo_antigo/aventura_descoberta/pixelland_kevin_macleod.mp3",
    "cta": {"em": "igual", "texto": "🔔 SE INSCREVE"},
    "cta_tipo": "elogio",
    "sujeito": {"nome": "o ouro tirado do lixo eletrônico", "tipo": "coisa"},
    "sujeito_real_fonte": "filmagem própria da refinaria @goldman.germany (TikTok), 3 vídeos do mesmo processo",
    "bruto_cronologico": A,
    "bruto_livre": [B, C, Q],
    "sem_3d": "teste F5 processo (dono 20/12): imagem real do processo do começo ao fim, como A Vida é uma Maravilha",
    "revisao_pt_ok": "revisão manual do Claude (20/12): texto sem erro de português; dono pediu produção automática",
    "creditos_descricao": ("Imagens do processo: @goldman.germany no TikTok. Apoio: ELLUJE, boudib islam, Sasha Poberailo e Kindel Media (Pexels); "
                           "ke_nny (Pixabay). Música: \"Pixelland\" Kevin MacLeod (incompetech.com), licença CC BY 4.0. "
                           "Sons: ElevenLabs. Fatos: Fórum Econômico Mundial / Coalizão da ONU para Lixo Eletrônico (2019), "
                           "World Gold Council, Transcend."),
    "excecao_dono": {
        "teste_formatos": "F5 processo 60–90 s — dono 20/12 (formatos d'A Vida, dados/experimentos.md Rodada 2)",
        "bruto_de_terceiro": "BÍBLIA §0j ampliada 20/12: vários brutos virais do TikTok da mesma refinaria, transformados; áudio original desligado; crédito na descrição",
        "loop_visual": "último clipe = o maçarico derretendo; o primeiro = o ovo pronto (o fim desemboca no começo)",
    },
    "cenas": cenas,
}

Path(__file__).with_name("cenas.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(len(cenas), "cenas")
