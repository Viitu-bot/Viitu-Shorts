"""Mapa de cenas do vd090 (rodar da raiz: python3 projetos/vd090/gera_cenas.py)."""
import sys; sys.path.insert(0, ".")
from viitu.cena_real import cena as c, som as s, salvar
A = "vento_calmo"
pano = lambda db, em, t: s("swish_pano", db, .5, "cloth whipping through the air", em, t)
cenas = [
 c("Essa mulher", "anda.mp4", 0.0, [.45, .62], 1.45, "GANCHO", "espanto", "REAL: ela dá passos de caminhada em pé, com as nuvens embaixo dos tênis (ÁPICE VISÍVEL: sim)", "AÇÃO: ela andando no céu (centro = ela)", A, _choque="contradicao", legenda_y=330,
   sfx_cena=s("vento_queda_livre", -14, 1.0, "a gust of wind rushing past", "mulher", .15)),
 c("em cima", "nuvens.mp4", 0.05, [.47, .48], 1.5, "GANCHO", "vertigem", "REAL: de outro ângulo, ela segue andando com o mundo lá embaixo", "AÇÃO: ela caminhando acima das nuvens (centro = ela)", A, _choque="contradicao", legenda_y=1300),
 c("Sem cabo", "cabo.mp4", 0.05, [.45, .5], 1.05, "INÍCIO", "desconfiança", "REAL: bem de perto, dá para ver que não tem cabo nenhum nela", "CLOSE: ela inteira, sem nada segurando (centro = ela)", A, _choque="contraste", legenda_y=1300, sfx_cena=pano(-10, "cabo,", .35)),
 c("sem fundo", "verde.mp4", 0.05, [.5, .55], 1.25, "INÍCIO", "assombro", "REAL: ela gira num pé só com o planeta curvando atrás", "AÇÃO: ela girando no ar (centro = ela)", A, _choque="contradicao", legenda_y=330),
 c("e sem", "chao.mp4", 0.05, [.55, .4], 1.1, "INÍCIO", "frio na barriga", "REAL: os tênis dela andando e, embaixo, só as plantações minúsculas", "CLOSE: os pés no vazio (centro = os tênis)", A, _choque="perigo", legenda_y=1300, seta_ang=45, seta_atraso=.2,
   seta=[[.2, 420, 1000, 80], [.5, 440, 1000, 80], [.85, 460, 1000, 80]]),
 c("Um passo", "falso.mp4", 0.0, [.55, .65], 1.4, "INÍCIO", "suspense", "REAL: ela chuta o ar e perde a postura", "AÇÃO: o chute que desmonta ela (centro = ela)", A, _choque="perigo", legenda_y=330, sfx_cena=pano(-9, "falso,", .85)),
 c("e ela", "roda.mp4", 0.03, [.45, .48], 1.3, "INÍCIO", "susto", "REAL: ela vira de cabeça para baixo e sai rodando", "AÇÃO: ela dando cambalhota no ar (centro = ela)", A, _choque="perigo", legenda_y=1300,
   sfx_cena=s("queda_vento", -8, 1.0, "a fast whoosh", "rodando.", .4)),
 c("É que", "cai.mp4", 0.05, [.55, .5], 1.05, "INÍCIO", "queda no estômago", "REAL: ela larga o avião e despenca na direção das nuvens (ÁPICE VISÍVEL: sim)", "AÇÃO: ela saltando do avião (centro = ela)", A, _choque="contradicao", legenda_y=330,
   sfx_cena=s("vento_queda_livre", -9, 1.2, "a gust of wind rushing past", "despencando,", .4)),
 c("a mais", "duzentos.mp4", 0.05, [.5, .5], 1.1, "INÍCIO", "velocidade", "REAL: o avião de onde ela pulou vai ficando pequeno lá em cima", "AÇÃO: ela caindo com o avião sumindo (centro = ela e o avião)", A, _choque="contraste", legenda_y=1300),
 c("Só parece", "parada.mp4", 0.05, [.47, .52], 1.35, "INÍCIO", "calma falsa", "REAL: ela de braço aberto, parecendo parada em cima das nuvens", "AÇÃO: ela parada no quadro (centro = ela)", A, _choque="contradicao", legenda_y=330),
 c("porque quem", "filma.mp4", 0.05, [.45, .55], 1.1, "INÍCIO", "estalo", "REAL: ela mergulha até a câmera e encosta a mão em quem filma (ÁPICE VISÍVEL: sim)", "CLOSE: a mão dela chegando na lente (centro = a mão)", A, _choque="contradicao", legenda_y=1300, sfx_cena=pano(-9, "filma", 1.0)),
 c("na mesma", "mesma.mp4", 0.05, [.55, .6], 1.25, "INÍCIO", "encanto", "REAL: ela faz pose de bailarina olhando para a câmera, quem filma caindo junto", "AÇÃO: ela equilibrada num pé no céu (centro = ela)", A, _choque="contraste", legenda_y=330),
 c("Mas o", "tunel.mp4", 0.05, [.44, .612], 1.27, "MEIO", "surpresa", "REAL: dentro de um tubo de vidro, ela anda no ar sem encostar no chão", "AÇÃO: ela andando no túnel de vento (centro = ela)", A, _choque="contradicao", legenda_y=1300,
   sfx_cena=s("strong_gust", -11, 1.2, "wind blowing", "treino", .3)),
 c("foram anos", "anos.mp4", 0.02, [.5, .68], 1.6, "MEIO", "graça", "REAL: ela deitada no tapetinho, rindo, esperando o vento ligar", "CLOSE: a cara dela rindo (centro = ela)", A, _choque="contraste", legenda_y=330),
 c("ventilador gigante", "ventilador.mp4", 0.05, [.6, .66], 1.52, "MEIO", "deboche", "REAL: o vento liga e ela deita no ar em cima do tapete voador", "AÇÃO: ela flutuando deitada (centro = ela)", A, _choque="contradicao", legenda_y=1300,
   sfx_cena=pano(-9, "ventilador", .3)),
 c("Quem vive", "lua.mp4", 0.05, [.5, .45], 1.1, "CTA", "riso", "REAL: ela tomba e fica de ponta-cabeça no céu", "AÇÃO: ela virando de cabeça para baixo (centro = ela)", A, _choque="simbolo", legenda_y=1300, sfx_cena=pano(-10, "mundo", .5)),
 c("é dos", "nossos.mp4", 0.02, [.5, .5], 1.05, "CTA", "simpatia", "REAL: ela sorri para a câmera pendurada do lado de fora do avião", "CLOSE: o sorriso dela no capacete (centro = ela)", A, _choque="contraste", legenda_y=1300),
 c("se inscreve", "volta.mp4", 0.05, [.5, .48], 1.3, "FINAL", "leveza", "REAL: ela desce de braço aberto e pousa os pés nas nuvens; emenda no gancho, que é ela andando", "AÇÃO: ela chegando nas nuvens (centro = ela)", A, _choque="contradicao", legenda_y=1300),
]
salvar("vd090", cenas, link="https://www.tiktok.com/@kuczynska.maja/video/7509561904889679126", views=18300000,
 musica="aventura_descoberta/pixelland_kevin_macleod.mp3", cta_em="dos nossos", cta_tipo="elogio", anterior="vd089", impacto="Mas o treino",
 destaques=["andando", "nuvens.", "cabo,", "verde", "chão.", "rodando.", "despencando,", "duzentos", "filma", "ventilador", "lua", "nossos,"],
 sujeito="Maja Kuczyńska, paraquedista (@kuczynska.maja)", fonte="vídeos do TikTok da própria atleta (crédito na descrição)",
 creditos="Imagens (TikTok): @kuczynska.maja (câmera: Mairis Laiva). Música: Pixelland, Kevin MacLeod (CC BY). Sons: ElevenLabs.",
 revisao="revisor de português (Gemini) 30/12: 0 graves", manter=["swish_pano@6", "queda_vento@7", "vento_queda@8", "swish_pano@11", "strong_gust@13"],
 musica_db=-13, musica_grave=-9, sfx_db=1, whoosh_em=["Mas o treino", "Quem vive"],
 area_livre_ok=[dict(de=14.5, ate=16.6, motivo="nome do túnel pintado no chão e na parede (filmagem), não é letreiro nosso")])
