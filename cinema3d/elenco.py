"""Teste de elenco do canal novo (dono 26/12): opções de personagem para o dono escolher antes de redesenhar o vídeo.
python elenco.py <saida.png> <genro|neto|tio|liso|dente|lingua> [larg alt amostras]
Regra dos 3 pilares aplicada ao personagem: ATRAI (contraste que se lê em 1 s) · FICA (uma marca só dele, igual em todo vídeo) · ESPALHA (todo mundo tem um desses na família)."""
import sys, math; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from caramelo import *


def biscoito(marca, **k):
    """marca = liso (escolhido pelo dono em 26/12) | lingua."""
    T = caramelo(**k)
    if marca == 'lingua': bolha('lingueta', [((.030, -.288, -.112), (.040, -.300, -.175), .030, .032)], massa('#F0708A', digital=0, brilho=.7), .006, 5, T['cabeca'], mao=0); rolinho('vinco', [(.032, -.322, -.125), (.040, -.334, -.175)], .004, massa('#C94F6C', digital=0), T['cabeca'])
    return T


if __name__ == '__main__':
    saida, quem = sys.argv[1:3]; W, H, N_ = map(int, sys.argv[3:6]) if len(sys.argv) > 5 else (720, 1280, 10)
    quintal(roupa=False, cob=False)
    if quem in ('liso', 'dente', 'lingua'):
        g = casa((.42, .84, .02), -8, nome='BISCOITO'); tapete((-.27, -.30, .02), 8); d = biscoito(quem, loc=(-.25, -.26, .05), vira=6, palp=(.40, .30), sobr=(0, 8), boca='feliz' if quem == 'lingua' else 'reta'); Cam((0, (-.02, -5.2, 1.05), (.02, 0, .66), 78, (-.2, -.4, .7)))(0)
    elif quem == 'vo': vo((0, -.1, .02), 6, (0, .02), (-2, 0, 0), boca='feliz'); Cam((0, (0, -6.6, 1.15), (0, 0, .72), 80, (0, -.2, 1.0)))(0)
    elif quem == 'vorosto': vo((0, -.1, .02), 6, (0, .02), (-2, 0, 0), boca='feliz'); Cam((0, (0, -3.6, 1.20), (0, 0, .97), 92, (0, -.2, 1.1)))(0)
    elif quem == 'vosol': vo((0, -.1, .02), 6, (0, .02), (-4, 0, 4), boca='torta', sol=True); Cam((0, (0, -3.6, 1.20), (0, 0, .97), 92, (0, -.2, 1.1)))(0)
    elif quem == 'netorosto': gente('neto', (0, -.1, .02), 14, (.25, .02), (-2, 0, 4), {1: [(.27, -.05, .82), (.27, -.20, .88), (.17, -.29, .98)], -1: [(-.31, .0, .84), (-.33, -.05, .68), (-.21, -.12, .62)]}, 'feliz', .42); Cam((0, (0, -3.6, 1.46), (0, 0, 1.28), 112, (0, -.2, 1.35)))(0)
    elif quem == 'camisa':
        gente('neto', (-.20, .10, .02), 8, (.15, .02), (0, 0, 0), {1: [(.27, -.05, .82), (.30, -.14, .70), (.26, -.20, .62)], -1: [(-.31, .0, .84), (-.33, -.05, .68), (-.27, -.12, .60)]}, 'feliz', .34); biscoito('liso', loc=(.42, -.25, .02), vira=-8, palp=(.40, .30), sobr=(0, 8)); Cam((0, (.10, -5.2, 1.30), (.04, 0, .86), 96, (-.2, -.1, 1.0)))(0)
    elif quem == 'lados':
        for x, g in ((-.62, 60), (.02, -35), (.66, 178)): gente('neto', (x, .10, .02), g, (0, 0), (0, 0, 0), None, 'feliz', .34)
        Cam((0, (.02, -7.2, 1.30), (.02, 0, .86), 92, (0, -.1, 1.0)))(0)
    elif quem == 'gato': gato((-.10, -.30, .02), 10, (.05, 0), (0, 0, 0)); potinho((.40, -.50, .02), vira=-8); Cam((0, (.12, -4.6, .72), (.12, 0, .37), 128, (0, -.3, .5)))(0)
    elif quem == 'turma':
        vo((-.46, .16, .02), 10, (.15, -.1), (0, 0, 0), boca='torta'); gente('neto', (.48, .20, .02), -10, (-.15, 0), (0, 0, 0), {1: [(.27, -.05, .82), (.27, -.20, .88), (.17, -.29, .98)], -1: [(-.31, .0, .84), (-.33, -.05, .68), (-.21, -.12, .62)]})
        biscoito('liso', loc=(.02, -.62, .02), vira=0, palp=(.40, .30), sobr=(0, 8)); gato((-.55, -.80, .02), 14, (.2, 0)); potinho((-.90, -1.02, .02), vira=10); Cam((0, (0, -7.4, 1.30), (-.05, 0, .66), 104, (0, -.2, 1.0)))(0)
    else:
        P = {'genro': {1: [(.40, -.02, 1.02), (.47, -.08, 1.20), (.45, -.12, 1.38)], -1: [(-.40, .0, .84), (-.44, -.06, .70), (-.31, -.17, .68)]},
             'neto': {1: [(.27, -.05, .82), (.27, -.20, .88), (.17, -.29, .98)], -1: [(-.31, .0, .84), (-.33, -.05, .68), (-.21, -.12, .62)]},
             'tio': {1: [(.31, -.03, 1.12), (.42, -.09, 1.22), (.46, -.14, 1.40)], -1: [(-.31, -.03, 1.12), (-.42, -.09, 1.22), (-.46, -.14, 1.40)]}}[quem]
        T = gente(quem, (0, -.1, .02), 4, (0, .02), (-2, 0, 0), P)
        if quem == 'genro': martelo(T['raiz'], (.45, -.16, 1.40), (12, 14, 0))
        if quem == 'neto': tijolo('cel', (.145, -.335, 1.025), (.085, .016, .165), massa('#2B2A33', digital=0, brilho=.7), .012, (-14, 0, 8), T['raiz'], torto=0)
        if quem == 'tio': tijolo('fitacrepe', (.02, -.02, 0), (.001, .001, .001), massa('#FFFFFF'))
        k = 1.0 if quem != 'tio' else 1.12; Cam((0, (0, -6.6, 1.25), (0, 0, .80 * k), 92 / k, (0, -.2, 1.1)))(0)
    from anim_teste import rapido
    from personagens import acertar_brilhos
    rapido(); acertar_brilhos(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; bpy.context.view_layer.update(); render(saida, W, H, N_, None, 0, 'Standard')
