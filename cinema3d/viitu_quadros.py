"""Primeira imagem do vd063 (raio no chuveiro) e do vd064 (cadeira do engasgo) em massinha, para o dono ver antes de animar.
python viitu_quadros.py <saida.png> <raio|cadeira> [larg alt amostras]"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from viitu_cara import *
from pecas_agua import dentro_de_casa, lados, fio, corre, geladeira, agua_c


def raio(pts, r=.026, seed=1, galhos=2, pai=None, passo=.17, treme=.075):
    """Raio de massinha numa peça só: miolo branco, casca azul, ponta fina e galhos."""
    g = vazio('raio', (0, 0, 0), pai); rd = random.Random(seed); P_ = []; AZ, BC = emissao('#2E9BFF', 1.25), emissao('#FFFFFF', 2.4)
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); n = max(1, round((b - a).length / passo)); P_ += [a.lerp(b, i / n) + (Vector((rd.uniform(-1, 1), 0, rd.uniform(-1, 1))) * treme if P_ or i else Vector()) for i in range(n)]
    P_.append(Vector(pts[-1]))

    def linha(P, q, m, y, fina=.35):
        cu = bpy.data.curves.new('rz', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = q; cu.bevel_resolution = 4; cu.use_fill_caps = True; k = cu.splines.new('POLY'); k.points.add(len(P) - 1)
        for i, p in enumerate(P): k.points[i].co = (p.x, p.y + y, p.z, 1); k.points[i].radius = 1 - (1 - fina) * (i / (len(P) - 1)) ** 2
        o = bpy.data.objects.new('rz', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); o.parent = g
    linha(P_, r, AZ, 0); linha(P_, r * .52, BC, -r * .75)
    for k in range(galhos):
        i = rd.randrange(1, len(P_) - 1) if len(P_) > 2 else 0; a = P_[i]; s_ = rd.choice((-1, 1)); L = [a, a + Vector((s_ * .10, 0, -.02)), a + Vector((s_ * .14, 0, -.10)), a + Vector((s_ * .23, 0, -.13))]; linha(L, r * .55, AZ, 0, .15); linha(L, r * .26, BC, -r * .42, .15)
    return g


def luz_raio(loc, forca=30, tam=.4):
    l = bpy.data.lights.new('lraio', 'POINT'); l.energy = forca; l.color = (.45, .78, 1); l.shadow_soft_size = tam; o = bpy.data.objects.new('lraio', l); bpy.context.scene.collection.objects.link(o); o.location = loc; return o


def cadeira(loc, vira=0, e=1.0, hexa='#C9803E'):
    """Cadeira de madeira de cozinha: encosto na altura da barriga do personagem."""
    g = vazio('cadeira', loc, rot=(0, 0, vira), esc=e); M, M2 = massa(hexa), massa('#A9622B')
    for x in (-.20, .20):
        rolinho('pe', [(x, -.20, .0), (x, -.20, .24), (x, -.20, .47)], .030, M, g); rolinho('pet', [(x, .21, .0), (x, .20, .30), (x, .20, .50), (x * 1.02, .235, .80), (x * 1.05, .265, 1.02)], .030, M, g)
        rolinho('trava', [(x, -.19, .20), (x, 0, .20), (x, .20, .20)], .017, M2, g)
    tijolo('assento', (0, 0, .485), (.50, .49, .055), M, .025, pai=g); tijolo('almof', (0, -.01, .53), (.43, .42, .05), massa('#D8343B'), .024, pai=g)
    tijolo('encosto', (0, .262, .985), (.53, .058, .105), M, .026, (-8, 0, 0), g); tijolo('encosto2', (0, .243, .80), (.42, .035, .060), M2, .014, (-8, 0, 0), g)
    for x in (-.10, 0, .10): rolinho('vareta', [(x, .205, .52), (x, .228, .74), (x, .258, .95)], .0135, M2, g)
    return g


def mesa(loc, e=1.0):
    g = vazio('mesa', loc, esc=e); M = massa('#F4F0E6', brilho=.6); prato('tampo', (0, 0, .70), .46, .05, M, g, chanfro=.02); rolinho('pem', [(0, 0, 0), (0, 0, .35), (0, 0, .68)], .05, massa('#C9803E'), g); prato('basem', (0, 0, .03), .24, .05, massa('#C9803E'), g, chanfro=.02)
    prato('pratoj', (0, -.08, .735), .20, .025, massa('#5B9BD5', digital=0, brilho=.8), g, r2=.17, chanfro=.01); bolha('bife', [((-.03, -.08, .765), (.10, .075, .026)), ((.06, -.05, .765), (.055, .05, .022))], massa('#8A4326', digital=0, brilho=.6), .010, 4, g); return g


if __name__ == '__main__':
    saida, quem = sys.argv[1:3]; W, H, N_ = map(int, sys.argv[3:6]) if len(sys.argv) > 5 else (720, 1280, 8)
    if quem == 'raio':
        dentro_de_casa(cor_='#FFB59B', azulejo=(None, None)); lados(.02, 1.55)
        T = cara((-.02, .22, .02), 0, (.05, .75), (-13, 0, 4), {1: [(.32, -.04, 1.06), (.36, -.10, 1.30), (.30, -.13, 1.50)], -1: [(-.32, -.04, 1.06), (-.36, -.10, 1.30), (-.30, -.13, 1.50)]}, 'susto', .0, banho=True)
        for s_, o in zip((1, -1), T['sobr']): o.location = (0, 0, .022)
        chuveiro((0, .40, 2.14), e=1.30); raio([(1.02, .80, 3.22), (.62, .80, 3.05), (.46, .82, 2.86), (.10, .86, 2.61)], .056, 3, 3); raio([(.05, .14, 2.10), (-.06, .06, 1.97), (.05, .02, 1.88)], .040, 6, 3)
        V = [fio((x, .40 + y, 2.10), (x * 1.5, .36 + y, 1.72 - abs(x)), .013, abre=1.6) for x, y in ((-.10, 0), (-.055, -.05), (.055, -.05), (.10, 0))]; [corre(v, i / 12) for i, v in enumerate(V)]
        luz_raio((.05, .0, 2.02), 16); luz_raio((.5, .7, 2.75), 26); Cam((0, (0, -4.0, 1.42), (.03, .2, 1.80), 80, (0, .1, 1.5)))(0)
    else:
        dentro_de_casa(janela=(-.95, 1.75)); geladeira((1.12, 1.10, .02)); mesa((-.98, .55, .02), .95)
        T = cara((.10, .42, .02), -6, (.10, -.85), (4, 0, -6), {1: [(.31, -.04, .86), (.29, -.17, .92), (.085, -.175, 1.035)], -1: [(-.31, -.04, .86), (-.29, -.17, .92), (-.085, -.175, 1.035)]}, 'susto', .0, cor_='#C77F92')
        for o in T['sobr']: o.location = (0, 0, .020)
        cadeira((.05, -.72, .02), 168, 1.0); Cam((0, (.16, -4.6, 1.62), (.07, 0, .98), 84, (0, -.3, 1.0)))(0)
    from anim_teste import rapido
    from personagens import acertar_brilhos
    rapido(); acertar_brilhos(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; bpy.context.view_layer.update(); render(saida, W, H, N_, None, 0, 'Standard')
