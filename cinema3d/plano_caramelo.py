"""Mapa de sons, música e movimento de câmera do piloto do caramelo → projetos/bv001_caramelo/plano.json.
Cada som: (cena, segundo dentro da cena, arquivo, volume de pico em dB). O arquivo é medido: o auge cai no instante pedido e o pico fica no volume pedido."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
RAIZ = Path(__file__).resolve().parent.parent; B = RAIZ / 'biblioteca_sfx'
src = (RAIZ / 'cinema3d/caramelo.py').read_text(); src = src[src.index('CENAS = ['):]
C = [(a, float(b)) for a, b in re.findall(r"\('(\w+)', ([\d.]+), \w+\)", src)]; FIM = float(re.search(r'FIM = ([\d.]+)', src)[1]); 
sys.path.insert(0, str(RAIZ / 'cinema3d')); from ritmo import novo
INI = dict(C); N = lambda c, t: novo(INI[c] + t); C = [(c, novo(t)) for c, t in C]; FIM = novo(FIM)
q = [round(t * 12) for _, t in C] + [round(FIM * 12)]
T, F = '02_transicoes_sutis/', '03_foley_textura/'
PESO, LAJE, BAQUE = F + 'gen_a_heavy_weight_slamming_down_with_a_deep_thud.mp3', F + 'gen_a_heavy_concrete_slab_landing_on_the_floor_with_a_.mp3', F + 'baque_capim.mp3'
POP, SW, WG, WR, W2 = T + 'pop_macio.mp3', T + 'swish_pano.mp3', T + 'whoosh_grave.mp3', T + 'whoosh_rapido.mp3', T + 'woosh2.mp3'
PASSO, RANGE, FRITA, DING = F + 'gen_quick_footsteps_hopping_on_a_concrete_floor.mp3', F + 'gen_old_wooden_floor_board_creaking_pried_up.mp3', F + 'gen_meat_sizzling_in_a_frying_pan.mp3', F + 'gen_a_short_crisp_metallic_ding_like_tapping_a_glass_w.mp3'
ARRASTA, VIDRO, SINOS = F + 'gen_plastic_stools_and_small_tables_being_dragged_quickly_o.mp3', F + 'gen_single_crystal_glass_ting_bright_and_clear.mp3', F + 'gen_tiny_golden_bells_ringing_magical_shimmer.mp3'
FRIO, FOGOS = '05_ambiencia/vento_gelado.mp3', F + 'explosao_abafada.mp3'
S = [('01', .17, PESO, -11), ('02', 0, WR, -17), ('03', .42, SW, -20), ('04', .1, PASSO, -23), ('05', .28, T + 'clique_seco.mp3', -19), ('06', 0, WG, -18), ('07', .05, SW, -19), ('08', 0, WR, -17), ('08', .1, FRITA, -18), ('08', .78, POP, -16), ('08', .95, POP, -18),
     ('09', .32, BAQUE, -13), ('09', .4, FRITA, -23), ('10', .1, ARRASTA, -21), ('11', .44, BAQUE, -14), ('11', .86, LAJE, -17), ('11', 1.3, F + 'gen_slow_soft_air_leaking_hiss_from_a_small_hole.mp3', -20), ('13', .05, WR, -18), ('13', .62, POP, -16), ('13', .8, POP, -18), ('13', 1.05, SINOS, -21),
     ('14', .1, VIDRO, -18), ('14', .8, WR, -18), ('15', 0, FRIO, -22), ('16', 0, W2, -18), ('16', .3, RANGE, -19), ('17', .16, LAJE, -16), ('17', .77, PESO, -12), ('17', 2.05, POP, -16), ('17', 2.25, POP, -18),
     ('19', 0, WR, -18), ('19', .55, PESO, -14), ('19', 1.0, BAQUE, -14), ('19', 1.42, PESO, -14), ('19', 1.82, BAQUE, -14), ('19', 2.76, '01_gancho_impacto/hit_enfase.mp3', -11), ('21', 0, WG, -18), ('22', 0, FRIO, -23), ('22', .1, VIDRO, -20), ('23', .15, SW, -17),
     ('24', .05, PASSO, -23), ('24', 1.75, BAQUE, -17), ('25', .05, F + 'gen_two_tone_bright_chime_ding_dong_clean_and_crisp.mp3', -19), ('25', .58, POP, -17), ('25', .78, POP, -19), ('26', .6, F + 'gen_a_strong_gust_of_wind_howling_and_roaring_past.mp3', -20), ('26', .86, SW, -16), ('27', .3, '05_ambiencia/chuva.mp3', -21),
     ('28', .5, RANGE, -19), ('28', 1.08, BAQUE, -16), ('29', 0, WG, -18), ('30', .4, WR, -18), ('30', .6, POP, -16), ('30', .85, POP, -18), ('31', .1, F + 'gota_agua.mp3', -18), ('31', .8, F + 'water_drip.mp3', -19), ('32a', .22, F + 'gen_wave_crest_breaking_with_a_water_splash.mp3', -16), ('32a', .92, F + 'gen_wave_crest_breaking_with_a_water_splash.mp3', -17),
     ('32b', .2, F + 'gen_calm_sea_water_settling_gentle_quiet_ripple.mp3', -20), ('33', .1, SW, -18), ('33', .6, F + 'gen_felt_fabric_rubbed_and_pressed_onto_a_rubber_ball_.mp3', -19), ('34', 0, WR, -18), ('34', 1.2, BAQUE, -14), ('35', .05, DING, -18), ('35', .62, POP, -17), ('35', .85, POP, -19),
     ('36', .02, PASSO, -23), ('36', 1.75, W2, -18), ('38', 1.28, SW, -15), ('39', .1, F + 'macaneta_abre.mp3', -17), ('39', .4, POP, -16), ('40', 0, SW, -18), ('40', 2.08, BAQUE, -17), ('41', .56, POP, -17), ('41', .8, POP, -19), ('42a', .2, ARRASTA, -22), ('42a', 1.1, ARRASTA, -24),
     ('42b', .5, F + 'gen_a_heavy_steel_prison_door_slamming_shut_with_an_ec.mp3', -13), ('43a', .15, SW, -17), ('43a', .68, POP, -17), ('43b', 0, PASSO, -22), ('44', .05, F + 'carro_acelera.mp3', -20), ('44', .6, POP, -16), ('44', .8, POP, -18), ('45', 0, WG, -19), *[('45', x, DING, -17) for x in (1.02, 1.72, 2.34, 3.06)],
     ('46', 0, PASSO, -24), ('46', 1.88, BAQUE, -17), ('47', .80, T + 'clique_seco.mp3', -9), ('47', 1.25, POP, -15), ('47', 1.42, POP, -17), ('48', .55, VIDRO, -19), ('49', 0, WG, -18), ('50', .45, SW, -21), ('51', 0, WG, -19), ('52', 1.15, WR, -19), ('52', 1.95, W2, -19), ('52', 2.6, WR, -19), ('52', 2.8, F + 'gen_metal_pans_and_spoons_clinking_in_a_busy_restauran.mp3', -21),
     ('53', 1.3, BAQUE, -14), ('54', 0, WR, -17), ('54', .2, PASSO, -22), ('55', .43, PESO, -11), ('56', 0, PASSO, -21), ('56', .42, WR, -16), ('56', 2.86, POP, -14), ('58', 1.42, '01_gancho_impacto/hit_enfase.mp3', -16), ('58', 2.47, BAQUE, -14), ('58', 3.2, BAQUE, -14), ('59', .05, W2, -17), ('60', 1.88, F + 'gen_a_vintage_camera_shutter_click.mp3', -14),
     ('61a', 0, WG, -18), ('61b', .75, DING, -18), ('62', .3, RANGE, -21), ('62', 2.12, F + 'gen_metal_pans_and_spoons_clinking_in_a_busy_restauran.mp3', -17), ('62', 2.48, POP, -17), ('62', 2.66, POP, -19), ('64', .05, SINOS, -20), ('66', 0, WG, -19), ('67a', 0, FRIO, -23), *[('67b', x, FOGOS, -15) for x in (.05, .42, .80, 1.25, 1.6)],
     ('68', 0, WG, -19), ('69', .95, WR, -19), ('70', .12, WG, -17)]
med = {}
def mede(a):
    if a not in med:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(B / a), '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); r = np.sqrt((x[:len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)); cedo = r[:120]
        med[a] = (20 * np.log10(np.abs(x[:35200]).max() + 1e-9), float(np.argmax(cedo)) / 100)
    return med[a]
sons = []
for c, t, a, db in S:
    pk, au = mede(a); longo = a.startswith('05_') or any(k in a for k in ('footsteps', 'dragged', 'frying', 'creaking', 'ripple', 'felt', 'gust', 'acelera', 'leaking')); at = N(c, t) - (0 if longo else au); sons.append(['biblioteca_sfx/' + a, round(max(0, at), 3), round(float(db - pk), 1)])
M = 'assets/musica/'; FIM_ = FIM      # termina num compasso (28,125 s da faixa) em que ela ainda soa: o tempo forte seguinte é o começo do vídeo
P = dict(fade_fim=.03, planos=[[c, (q[i + 1] - q[i]) / 12] for i, (c, _) in enumerate(C)], max_som=2.2, sons=sons,
         musica=[[M + 'upbeat_brincalhao.mp3', 0, novo(97.5), 0, 1.5, 0, .02], [M + 'descoberta_leve.mp3', novo(98.7), novo(114.05), 2, .5, .5, .4], [M + 'upbeat_brincalhao.mp3', novo(114.0), novo(127.5), 0, 1.5, .02, .5], [M + 'emocional_piano.mp3', novo(127.2), novo(141.1), 1, 1, .5, .4], [M + 'upbeat_brincalhao.mp3', novo(141.0), FIM_, 28.125 - (FIM_ - novo(141.0)), 1.5, .05, .0]],
         zoom_padrao=[1.0, 1.045], zoom={'70': [1, 1], '01': [1, 1.09], '02': [1, 1.07], '03': [1, 1.08], '19': [1, 1.02], '30': [1, 1.02], '53': [1, 1.07], '65': [1, 1.09], '50': [1, 1.08], '15': [1, 1.08], '48': [1, 1.06], '05': [1, 1.10], '44': [1, 1]},
         tremor=[[N(c, t), a] for c, t, a in (('01', .17, 14), ('09', .32, 8), ('17', .77, 12), ('19', .55, 8), ('19', 1.42, 8), ('19', 2.76, 14), ('42b', .5, 9), ('55', .43, 14), ('58', 1.42, 6), ('67b', .05, 5), ('67b', .8, 5), ('67b', 1.25, 9))], flash=[N('60', 1.88)])
(RAIZ / 'projetos/bv001_caramelo/plano.json').write_text(json.dumps(P, ensure_ascii=False, indent=1)); print(len(P['planos']), 'cenas', len(sons), 'sons', sum(d for _, d in P['planos']))
