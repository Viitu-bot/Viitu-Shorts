"""Arte do canal novo: foto de perfil (Biscoito com os óculos vinho da vó) e capa do canal (a turma na faixa que aparece no celular).
python arte_canal.py <saida.png> <perfil|capa> [larg alt amostras]
Capa 2560x1440: só a faixa do meio (1544x423) aparece no celular — nome e caras ficam dentro dela (support.google.com/youtube/answer/10456525).
Sem a camisa de nuvens (marca de terceiro): nada dela em logo, capa ou produto."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from elenco import *


def oculos_da_vo(h):
    """O mesmo aro vinho retangular da vó, na medida da cara do cachorro."""
    AR = massa(VINHO, digital=0, brilho=.75)
    for s in (1, -1):
        pts = [(s * x * 1.22, 0, q * 1.42) for x, q in ((-.062, .046), (.0, .050), (.070, .054), (.082, .040), (.076, -.020), (.058, -.046), (.0, -.050), (-.050, -.044), (-.066, -.020), (-.070, .030))]
        rolinho('aro', pts, .0155, AR, h, fechado=True, loc=(s * .102, -.232, .070), rot=(6, 0, s * 10)); rolinho('haste', [(s * .200, -.212, .108), (s * .232, -.10, .100), (s * .238, .03, .08)], .012, AR, h)
    rolinho('ponte', [(-.026, -.238, .098), (0, -.250, .108), (.026, -.238, .098)], .013, AR, h)


if __name__ == '__main__':
    saida, qual = sys.argv[1:3]; W, H, N_ = map(int, sys.argv[3:6]) if len(sys.argv) > 5 else ((1024, 1024, 48) if qual == 'perfil' else (2560, 1440, 24))
    if qual == 'perfil':
        quintal(roupa=False, cob=False); tijolo('fundo', (0, 1.10, 1.2), (6, .1, 5), massa('#17A79C', digital=0), .01, (0, 0, 0), None, torto=0, cortes=0)
        T = biscoito('liso', loc=(0, -.2, .02), vira=0, palp=(.44, .16), sobr=(-4, 14), boca='reta', cabeca=(4, 0, 0)); oculos_da_vo(T['cabeca'])
        bpy.context.view_layer.update(); c = T['cabeca'].matrix_world.translation; Cam((0, (c.x, c.y - 3.0, c.z + .10), (c.x, c.y, c.z + .035), 128, (c.x, c.y - .2, c.z)), f=8)(0)
    else:
        quintal(xf=4.7, y0=-5.0, cob=False); cobogo(-2.75, 1.47, 1.62, 3, 2)
        apelido('BICHOS|DA VÓ', .90, -.75, .53, -1.09)
        vo((.42, -.05, .02), 6, (0, .02), (0, 0, 0), boca='feliz')
        biscoito('liso', loc=(1.02, -.62, .02), vira=-4, palp=(.40, .30), sobr=(0, 8), boca='reta')
        g = casa((1.80, .30, .02), -10); g.scale = (.80,) * 3; gb = gamba((1.76, -.06, 1.09), -6, .1); gb['raiz'].scale = (.70,) * 3
        gato((1.72, -.75, .02), -12, (-.1, 0))
        Cam((0, (.10, -9.4, 1.45), (.10, 0, .82), 76, (.4, -.4, .8)), f=16)(0)
    from anim_teste import rapido
    from personagens import acertar_brilhos
    rapido(); acertar_brilhos(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; bpy.context.view_layer.update(); render(saida, W, H, N_, None, 0, 'Standard')
