"""As cenas de "E se a sua sombra fizesse tudo dez segundos antes de você?" (projetos/es003). Cada cena monta o cenário e devolve pose(t).
Tempos em sombra_plano.py · peças em sombra_kit.py · filmar: CENAS=sombra_cenas <python do blender> cinema3d/filmar_seco.py <pasta> <cena> <larg> <amostras> [desenhos]"""
from sombra_kit import *
from sombra_kit import CENAS  # noqa: F401

BOLSOS = {**BOLSO_E, **BOLSO_D}
LARGO = dict(maoE=(-.50, -.05, 1.42), poseE='punho', maoD=(.50, -.05, 1.42), poseD='punho')      # braços bem abertos: na sombra não sobra buraco do lado da cabeça
CAI = dict(maoE=(-.26, -.42, 1.22), poseE='aberta', maoD=(.26, -.42, 1.10), poseD='aberta', peE=(-.085, .22, .22), peD=(.085, .10, .06), pitchE=-40, pitchD=-20)      # de lado, voando de cara
CHAO = dict(maoE=(-.30, -.20, 1.34), poseE='aberta', maoD=(.30, -.30, 1.16), poseD='aberta', peE=(-.085, .05, .02), peD=(.085, -.02, .02), pitchE=-50, pitchD=-50)


def queda(S_, t, x0=-.52, k_=.42, **k):
    """Tropeça, mete a cara no chão com a perna para cima, a perna cai. k_ = instante da batida."""
    a = lin(t, -.06, k_); b = suave(t, k_ + .18, k_ + .40); q = math.sin(math.pi * lin(t, k_ + .40, k_ + .60)) * .05
    if a < 1: return S_.pose(x0 + .16 * a, .05 + .74 * math.sin(math.pi * .5 * min(1, a * 1.15)) - .12 * a, 90, tomba=(mix(26, 112, a ** 1.2), 0, 0), giro=(-14, 0, 0), **CAI)
    return S_.pose(x0 + .16 + .10 * b, mix(.67, .285, b ** 1.6) + q, 90, tomba=(mix(112, 89, b ** 1.6), 0, 0), giro=(-10, 0, 0), **{**CHAO, **k})


@cena('01', (1.0, 1.05))
def c01():      # a sombra mergulha de cara; ele, parado
    muro(); S_ = Sombra(e=.88); Lg = Liga(); h = Ator(heroi_, **BOLSOS); K = .42; X = -.66; ra = raios((.66, .38), .32, .50, (20, 55, 90, 125, 160), .015); po = [ovo((0, 0, -9), (.10, .01, .07), aceso(ROXO), 0, seg=20) for _ in range(4)]; st = [estrelinha(aceso(ROXO), .062) for _ in range(3)]
    def pose(t):
        u = mola(t, 1.18, 1.36, .3) - suave(t, 1.56, 1.66); queda(S_, t, X, K, **(dict(maoD=mix(CHAO['maoD'], (.22, -.48, 1.10), u), eixoD=((0, -1, .1), (-1, 0, 0))) if t > 1.1 else {})); g = t - K; ra.location.z = .32 if 0 <= g < .25 else -9; ra.scale = (1 + 1.2 * max(0, g),) * 3
        for i, o in enumerate(po): o.location = (.66 + (i - 1.5) * .22 * (1 + 1.6 * g), PAR, .08 + .16 * g) if 0 <= g < .42 else (0, 0, -9); o.scale = (max(.02, 1 - 2.2 * g),) * 3
        for i, o in enumerate(st): a = t * 5 + i * 2.1; o.location = (.72 + .25 * math.cos(a), PAR, .70 + .07 * math.sin(a)) if g > .36 else (0, 0, -9)
        k = suave(t, .60, .80); h.pose((-.36, -1.25, 0), 14, (8 * k, 0, 6 + 26 * k), humor='desconfia' if t < .66 else ('desconfia', {'s': (.030, .086), 'p': .5 if 1.02 < t < 1.1 else .30}), mira=(.020, -.010 - .014 * k)); Lg.vai(-.32, -1.16, -.46 if t < .6 else -.34)
    quadra(.16, 1.14, 2.88); return pose


@cena('02', (1.0, 1.07))
def c02():      # dez segundos antes: ele olha a sombra, olha para você
    muro(); S_ = Sombra(e=.90); Lg = Liga(); h = Ator(heroi_, **BOLSOS); queda(S_, 9, -.80); Lg.vai(-.10, -1.16, -.10); st = [estrelinha(aceso(ROXO), .060) for _ in range(3)]
    def pose(t):
        v = mola(t, .78, 1.02); h.pose((-.12, -1.25, 0), mix(26, -2, v), (mix(14, 0, v), 0, mix(30, 0, v)), humor=('desconfia', {'s': (.03, .03 + .05 * v)}) if t < 1.3 else 'seco', mira=(.024 * (1 - v), -.022 * (1 - v)))
        for i, q in enumerate(st): a = t * 5 + i * 2.1; q.location = (.76 + .24 * math.cos(a), PAR, .74 + .07 * math.sin(a))
    quadra(.10, 1.06, 2.20); return pose


@cena('03', (1.0, 1.05))
def c03():      # de cara no chão: levanta a mão, desiste
    muro(); S_ = Sombra(); st = [estrelinha(aceso(ROXO), .056) for _ in range(4)]; Ator(heroi_).pose((-.62, -.62, 0), 50, humor='seco', peE=(-.10, -.10, 0), peD=(.10, .06, 0))
    def pose(t):
        u = mola(t, .62, .86, .3) - suave(t, 1.42, 1.56); q = .03 * abs(math.sin(t * 22)) * (.3 < t < .55); S_.pose(-.30, .285 + q, 90, tomba=(89, 0, 0), giro=(-10 - 16 * u, 0, 0), **{**CHAO, 'maoD': mix(CHAO['maoD'], (.22, -.02 - .46, 1.10), u), 'poseD': 'aberta', 'eixoD': ((0, -1, .1), (-1, 0, 0)), 'peE': (-.085, .05 + .10 * abs(math.sin(t * 9)) * (t < .6), .02)})
        for i, s in enumerate(st): a = t * 4.6 + i * 1.57; s.location = (1.08 + .30 * math.cos(a), PAR, .80 + .075 * math.sin(a)); s.rotation_euler = (0, a, 0)
    quadra(.86, .74, 1.70, y=.2, d=4.4, dz=.14); return pose


@cena('04', (1.0, 1.08))
def c04():      # você, ainda não
    muro(); S_ = Sombra(); queda(S_, 9, -.60); Lg = Liga(); Lg.vai(-.10, -1.16, -.02); h = Ator(heroi_, **BOLSOS); st = [estrelinha(aceso(ROXO), .055) for _ in range(3)]
    def pose(t):
        pis = .42 < t < .55 or .70 < t < .80; h.pose((-.10, -1.25, 0), 4, (0, 6 * suave(t, .75, 1.0), 0), humor=('seco', {'p': 1}) if pis else 'seco')
        for i, q in enumerate(st): a = t * 5 + i * 2.1; q.location = (.88 + .22 * math.cos(a), PAR, .74 + .07 * math.sin(a))
    quadra(-.05, 1.16, 1.92); return pose


@cena('05', (1.0, 1.06))
def c05():      # olha para o pé (câmera no chão)
    muro(); h = Ator(heroi_, **BOLSOS)
    def pose(t): v = mola(t, .22, .46, .1); h.pose((0, -1.2, 0), 4, (34 * v, 0, 0), humor=('desconfia', {'m': (0, -.006 - .026 * v), 'p': .30}) if t > .2 else 'seco', peE=(-.105, -.01, 0), peD=(.115, -.10 * v, 0), pitchD=-16 * v)
    quadra(.02, .98, 1.98, d=4.2, dz=.30); return pose


@cena('06', (1.0, 1.10))
def c06():      # cadarço desamarrado, e o outro pé em cima
    muro(); W = n0('#ffffff', '#b9aecb'); h = Ator(heroi_, **BOLSOS); tubo([(.085, -1.40, .175), (.02, -1.52, .10), (-.09, -1.57, .022), (-.17, -1.50, .016), (-.125, -1.38, .018), (-.04, -1.43, .016), (.03, -1.60, .016), (.16, -1.66, .016)], .0085, W, TR * .7, None, n=60, seg=10); ponta = nada((.145, -1.40, .175)); tubo([(0, 0, 0), (.07, -.10, -.06), (.17, -.16, -.140), (.27, -.10, -.158), (.24, -.01, -.158), (.15, -.06, -.158), (.20, -.20, -.158)], .0085, W, TR * .7, ponta, n=50, seg=10)
    def pose(t): w = math.sin(max(0, t - .5) * 14) * (.5 < t < 1.1); h.pose((0, -1.2, 0), 0, humor='seco', peE=(-.105, -.20, .012), peD=(.115, -.06, 0), pitchD=-10 * max(0, w)); ponta.rotation_euler = (0, 0, R(5 * w))
    camera((.16, -3.0, .62), (.02, -1.42, .215), 78); return pose


def espirro(t, a):
    """0 inclina para trás, 1 explode para a frente, volta."""
    i = suave(t, a - .55, a - .10); s_ = chega(t, a - .02, a + .10); v = suave(t, a + .32, a + .62); return i, s_, v
def corpo_espirro(i, s_, v):
    b = i * (1 - s_); f = s_ * (1 - v); return dict(tomba=(-13 * b + 26 * f, 0, 0), giro=(-22 * b + 20 * f, 0, 0), maoE=mix((-.225, -.14, .74), (-.24, .22, 1.02), f), maoD=mix(mix((.225, -.14, .74), (.10, -.36, 1.12), b), (.24, .24, 1.04), f), poseE='aberta' if f > .3 else 'relax', poseD='aberta')


@cena('07', (1.0, 1.05))
def c07():      # a regra: a sombra espirra primeiro
    muro(); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_, **BOLSOS); got = [(ovo((0, 0, -9), .020 + .008 * (i % 3), aceso(ROXO), 0, seg=14), -30 + 11 * i, .5 + .5 * ((i * 7) % 5) / 5) for i in range(9)]; K = 1.16
    def pose(t):
        i, s_, v = espirro(t, K); co = suave(t, .06, .18) - suave(t, .50, .62); ce = corpo_espirro(i, s_, v); co > .05 and ce.update(maoD=mix((.225, -.14, .74), (.06, -.36 + .02 * math.sin(t * 40), 1.28), co)); S_.pose(.22, .02, 90, **ce); g = t - K
        for o, a, r_ in got: o.location = (.86 + 1.25 * g * r_ * math.cos(R(a)) + .1, PAR, 1.18 + 1.25 * g * r_ * math.sin(R(a)) - .7 * g * g) if 0 < g < .45 else (0, 0, -9)
        k = suave(t, .1, .35); h.pose((-.38, -1.25, 0), 18, (0, 0, 24 * k), humor='desconfia' if t < K + .1 else ('desconfia', {'s': (.06, .09), 'p': .30}), mira=(.022, .004)); Lg.vai(-.36, -1.16, .22)
    quadra(.16, 1.14, 3.0); return pose


@cena('08', (1.0, 1.07))
def c08():      # dez segundos depois, ele espirra igualzinho
    muro(); S_ = Sombra(); Lg = Liga(); S_.pose(.72, .02, 90, maoE=(-.10, -.30, 1.20), maoD=(.225, -.14, .74), poseE='relax'); h = Ator(heroi_); got = [(ovo((0, 0, -9), .018 + .007 * (i % 3), aceso('#dff3ff'), TR * .6, seg=14), -30 + 11 * i, .5 + .5 * ((i * 7) % 5) / 5) for i in range(9)]; K = 1.02
    def pose(t):
        i, s_, v = espirro(t, K); g = t - K; q = corpo_espirro(i, s_, v); b = i * (1 - s_); hu = 'seco' if t < K - .5 else ('aperta', {'b': 'o' if b > .5 else 'ondinha'}) if t < K else 'bocao' if g < .30 else 'desconfia' if g < .8 else 'seco'
        h.pose((-.26, -1.25, 0), mix(44, 10, suave(t, K + .65, K + .9)), humor=hu, **{**q, **(dict(maoD=(.10, -.37, 1.17), poseD='relax') if .62 < g < 1.0 else {})}); Lg.vai(-.22, -1.16, .72)
        for o, a, r_ in got: o.location = (.16 + 1.3 * g * r_ * math.cos(R(a)), -1.55, 1.20 + 1.3 * g * r_ * math.sin(R(a)) - .8 * g * g) if 0 < g < .45 else (0, 0, -9)
    quadra(.10, 1.13, 2.60); return pose


def come(n, c): colher(n, (.06, -.44, 1.245), (-50, 0, -14), .95)
@cena('09', (1.0, 1.05))
def c09():      # no quintal, de colher na boca; a sombra dispara
    quintal(); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_)
    def come2(n, c): pudim(n, (-.03, -.44, .935), .95, 0); colher(c, (.085, -.300, -.155), (-64, 0, 30), .95)
    def prato_(f): return lambda n, c: pudim(n, (-.03, -.44, .935), .95, f)
    def pose(t):
        foge = t >= .74; w = max(0, t - .74); k, z = corre(t * 2.9) if foge else ({}, 0)
        if foge: S_.pose(.34 + 3.1 * w * w + .5 * w, .02 + z, 90, tomba=(16, 0, 0), **k)
        else: S_.pose(.34, .02, mix(24, 90, suave(t, .55, .72)), maoE=(-.18, -.40, .88), maoD=(.18, -.40, .88) if t < .5 else (.34, -.16, 1.40), poseD='aberta', giro=(0, 0, 0))
        g = suave(t, .86, 1.02); h.pose((-.34, -1.25, 0), 12, (4, 0, 2 + 30 * g), humor=(masca(t) if t < .86 else ('susto', {'b': 'reta', 'r': .030})), mira=(.030 * g, 0), maoE=(-.17, -.42, .90), poseE='segura', eixoE=((.9, -.4, .1), (.2, 0, 1)), maoD=(.11, -.44, .90) if t < .86 else (.17, -.42, .90), poseD='segura', eixoD=((-.9, -.4, .1), (-.2, 0, 1)), com=come2 if t > .70 else prato_(0)); Lg.vai(-.30, -1.16, min(2.2, .34 + 3.1 * w * w + .5 * w))
    quadra(.06, 1.12, 2.62); return pose


@cena('10', (1.0, 1.04))
def c10():      # corre sem saber por quê
    n = agrupa(muro, L=22, casas=tuple((-3 + 1.9 * i, (4.1, 4.7, 4.2)[i % 3], ('#c65b45', '#3b8c84', '#5b7fb0', '#d9a63c')[i % 4]) for i in range(8))); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_); po = [ovo((0, 0, -9), (.10, .06, .07), cr0('#d9c3a8', '#a89a9a'), TR * .8, seg=20) for _ in range(5)]
    def pose(t):
        n.location = (-2.9 * t, 0, 0); k, z = corre(t * 2.6 + .1); S_.pose(.42 + .05 * math.sin(t * 6), .02 + z, 90, tomba=(17, 0, 0), **k); k2, z2 = corre(t * 2.6 + .45); d = suave(t, 1.05, 1.25) - suave(t, 1.75, 1.95)
        if d > .02: k2.update(maoE=mix(k2['maoE'], (-.40, -.20, 1.06), d), maoD=mix(k2['maoD'], (.40, -.20, 1.06), d), poseE='aberta', poseD='aberta', eixoE=((-.8, -.3, .5), (0, -.3, 1)), eixoD=((.8, -.3, .5), (0, -.3, 1)))
        h.pose((-.34, -1.25, z2), 52, (0, 7 * d, -36 * suave(t, .9, 1.1)), (9, 0, 0), humor=('desconfia', {'p': .22, 's': (.05, .09), 'b': 'mastiga' if int(t * 6) % 2 else 'mastiga2'}), mira=(-.010, 0), com=lambda n_, c: colher(c, (.085, -.300, -.155), (-64, 0, 30), .95), **k2); Lg.vai(-.30, -1.16, .38)
        for i, o in enumerate(po): a = (t * 2.2 + i * .2) % 1; o.location = (-.55 - 1.1 * a, -1.2 + .05 * (i % 2), .05 + .14 * a); o.scale = (1 - .8 * a,) * 3
    quadra(.08, 1.12, 2.84); return pose


@cena('11', (1.0, 1.10))
def c11():      # o prato vazio; uma sombra de mãos na cintura cresce na parede
    caixa((0, .30, 1.3), (6, .16, 3), n0('#7fb8b0', '#4f8a8a'), 0, 0); [caixa((i * .26, .214, 1.3), (.008, .004, 3), aceso('#5f9c98'), 0, 0) for i in range(-6, 7)]; [caixa((0, .214, .26 * i), (6, .004, .008), aceso('#5f9c98'), 0, 0) for i in range(11)]; caixa((0, -.55, .62), (5, 1.5, .08), n0('#d99a4e', '#a8703a'), TR, .01); caixa((0, -1.34, .50), (5, .04, .30), n0('#b8773a'), TR, .01); ceu('#7fb8b0', '#7fb8b0', 1.0)
    pudim(None, (-.03, -.86, .684), 1.25, 1); colher(None, (.30, -.92, .685), (88, 0, 62), 1.25); disco((.62, -.45, .78), .085, .20, n0('#c8312f'), TR); disco((-.66, -.40, .76), .07, .16, n0('#5b7fb0'), TR); S_ = Sombra(MAE, .74)
    def pose(t): u = chega(t, .30, .85); S_.pose(-.06, mix(-.70, .36, u), 0, esc=1.0 + .06 * u, maoE=(-.24, -.10, .74), cotE=(-.42, .02, .90), poseE='punho', maoD=(.36, -.14, 1.36) if t > .9 else (.24, -.10, .74), poseD='punho', com=(lambda n, c: chinelo_(n, (.36, -.16, 1.56), (0, 10, 0), 1.25)) if t > .9 else None)
    quadra(.0, .98, 1.50, y=-.8, d=4.4, dz=.42); return pose


def chinelo_(pai, loc, rot, e): n = chinelo(loc, rot, e); n.parent = pai; return n
@cena('12', (1.0, 1.06))
def c12():      # QUEM COMEU O PUDIM?
    caixa((0, 1.6, 1.4), (9, .1, 6), aceso('#c8452f'), 0, 0); ceu('#c8452f', '#c8452f', 1.0); rs = nada((0, 1.5, 1.30)); [chapa([(0, 0), (.34, 4), (-.34, 4)], .004, aceso('#e0702f'), 0, rs, (0, 0, 0), (0, a, 0), canto=0) for a in range(0, 360, 30)]; m = Ator(MAE)
    def pose(t):
        rs.rotation_euler = (0, t * .5, 0); ab = (t < .62 or .70 < t < 1.14) and int(t * FPS / 2) % 2 == 0; s_ = treme(t, .012) if t < 1.1 else 0; u = mola(t, 0, .18, .3)
        m.pose((s_, -.9 - .25 * u, abs(s_)), 0, (6, 0, 5 * math.sin(t * 15) * (t < 1.1)), humor=('raiva', {'b': 'aberta' if ab or t < .1 else 'dentes', 'eb': 1.7}), maoD=(.34, -.20, 1.46), poseD='punho', maoE=(-.30, -.42, 1.02), poseE='segura', eixoE=((.3, -.9, .2), (0, 0, 1)), com=lambda n, c: (chinelo_(n, (.34, -.24, 1.66), (0, 14, 0), 1.3), pudim(n, (-.26, -.52, 1.06), .85, 1, (52, 0, 0))))
    quadra(.02, 1.24, 1.66, y=-1.1, d=4.2); return pose


@cena('13', (1.0, 1.05))
def c13():      # em outro bairro, mão no bolso
    rua_base(False); tubo([(.60, -.10, 0), (.60, -.10, 2.25)], .035, n0('#8d93ad'), TR, n=3, seg=14); caixa((.25, -.14, 2.10), (1.24, .05, .56), n0('#2f8f63', '#23694c'), TR, .04); contorno_fio([(-.33, -.170, 1.86), (.83, -.170, 1.86), (.83, -.170, 2.34), (-.33, -.170, 2.34)], .008, aceso('#ffffff'), None); letra('BEM-VINDO A', .125, aceso('#ffffff'), None, (.25, -.172, 2.235)); letra('OUTRO BAIRRO', .205, aceso('#ffffff'), None, (.25, -.172, 2.02)); h = Ator(heroi_); po = [ovo((0, 0, -9), (.13, .07, .09), cr0('#d9c3a8', '#a89a9a'), TR * .8, seg=20) for _ in range(5)]
    def pose(t):
        a = chega(t, 0, .36); k, z = corre(t * 2.6) if t < .2 else ({}, 0); g = t - .12
        if t < .36: h.pose((mix(-1.05, -.34, a), -1.1, z), mix(60, 24, a), (0, 0, 0), (-10 * a, 0, 0), humor=('desconfia', {'b': 'reta'}), **(k if k else dict(maoE=(-.34, -.10, 1.10), maoD=(.34, -.10, 1.10), poseE='aberta', poseD='aberta', peE=(-.09, -.18, 0), peD=(.10, .12, 0), pitchE=-22)))
        else: q = 1 - .012 * math.sin(t * 11); h.pose((-.34, -1.1, 0), 12, (0, 0, 0), esc=(1, 1, q), humor=('seco', {'p': 1}) if .86 < t < .98 else 'seco', **BOLSOS)
        for i, o in enumerate(po): o.location = (-.55 - .16 * i - .5 * g, -1.15, .06 + .25 * g + .03 * (i % 2)) if 0 < g < .6 else (0, 0, -9); o.scale = (max(.05, 1 - 1.5 * g),) * 3
    quadra(.06, 1.32, 2.84); return pose


@cena('14', (1.0, 1.07))
def c14():      # o Beto entende
    muro(alt=2.75); S_ = Sombra(e=1.30); Lg = Liga(); h = Ator(heroi_, **BOLSO_E); b = Ator(beto_)
    def pose(t):
        up = mola(t, .22, .42); u2 = mola(t, 1.00, 1.20); A = (.235, -.10, .66); O = (.30, -.06, 1.66); S_.pose(.02, .02, 0, maoE=(-.235, -.10, .66), maoD=mix(A, (.34, -.08, 1.56), up), poseD='aberta', eixoD=((.1, 0, 1), (0, -1, 0)), giro=(0, 8 * up, 0))
        h.pose((-.49, -1.25, 0), 10, (0, 0, 4), humor='seco' if t < 1.2 else ('seco', {'p': .52}), maoD=mix(A, (.36, -.12, 1.50), u2), poseD='aberta', eixoD=((.1, 0, 1), (0, -1, 0))); Lg.vai(-.45, -1.16, .02)
        w1 = suave(t, .34, .5); w2 = suave(t, 1.10, 1.26); w3 = mola(t, 1.52, 1.74); hu = ('normal', {'p': .1}) if t < .45 else ('susto', {'b': 'o', 'r': .030}) if t < 1.52 else ('guloso', {'b': 'sorriso', 'e': round(1 + .22 * w3, 2), 'r': .050})
        b.pose((.49, -1.15, 0), -10 - 26 * w1 * (1 - w3), (0, 0, -18 * w1 * (1 - w2) - 40 * w2 * (1 - w3)), humor=hu, mira=(-.022 * w1 * (1 - w3), .010 * w1 * (1 - w2)), maoE=mix((-.235, -.10, .66), (-.10, -.40, 1.06), w3), maoD=mix((.235, -.10, .66), (.10, -.40, 1.08), w3), poseE='punho' if w3 > .3 else 'relax', poseD='punho' if w3 > .3 else 'relax')
    quadra(.0, 1.20, 2.92); return pose


TAGS = (('ARGOLA', -.02, .88, 6), ('LATA', .10, 1.02, -9), ('PESCA', -.125, .72, -6), ('BINGO', .11, .80, 8), ('SACO', -.10, 1.05, 12), ('TUDO', .0, 1.52, -5))
@cena('15', (1.0, 1.06))
def c15():      # inscrito em tudo
    quermesse(); barraca(-.95, 1.6, 1.3, '#c8312f', nome='PESCARIA'); barraca(1.05, 1.9, 1.4, '#2f8f63', nome='BINGO'); h = Ator(heroi_, **AR); b = Ator(beto_); Q = []
    for i, (tx, x, z, r_) in enumerate(TAGS): n = nada((0, 0, 0), esc=.001); g = nada((0, 0, 0), (0, r_, 0), n); w = .064 * len(tx) + .06 if i < 5 else .36; caixa((0, 0, 0), (w, .010, .155), n0('#ffffff' if i % 2 else '#ffe08a', '#c3b8d6'), TR * .8, .004, g); letra(tx, .125, aceso('#c8312f' if i % 2 else '#2f4486'), g, (0, -.008, 0)); Q.append(n)
    T0 = (.10, .34, .56, .78, .98, 1.22)
    def pose(t):
        im = sum(math.sin(math.pi * lin(t, a, a + .12)) for a in T0); h.pose((-.10, -1.25, 0), 4, (-7 * math.sin(math.pi * lin(t, 1.22, 1.40)), 0, 0), (0, 2.2 * im, 0), humor=('seco', {'p': .44 + .08 * (t > .8)}))
        for i, (n, a) in enumerate(zip(Q, T0)): f = lin(t, a, a + .14); n.location = (-.10 + TAGS[i][1], -1.25 - (.195 if i < 5 else .318), TAGS[i][2]); n.scale = (mix(1.9, 1, f) if t >= a else .001,) * 3
        i = sum(t >= a for a in T0); d = max(0, max([1 - abs(t - a) / .10 for a in T0])); b.pose((.58, -.92, .02 * abs(math.sin(t * 9))), -34, (4, 0, -8), humor=('feliz', {'b': 'dentes'}) if t > 1.2 else ('guloso', {'e': 1.1, 'r': .044, 'b': 'sorriso'}), maoE=mix((-.24, -.34, 1.10), (-.36, -.44, 1.06 + .03 * (i % 3)), d), poseE='aberta', maoD=(.20, -.30, .98), poseD='segura', com=lambda n, c: [caixa((.16, -.36, .98 + .012 * q), (.24, .17, .010), n0('#ffffff' if q % 2 else '#ffe08a', '#c3b8d6'), TR * .6, .002, n, (0, 0, 9 * q)) for q in range(5)])
    quadra(.10, 1.14, 2.26); return pose


def tenda(): quermesse(False); caixa((0, .30, 1.28), (9, .16, 2.56), aceso('#f3e2c0'), 0, 0); [caixa((x, .216, 1.28), (.30, .004, 2.56), aceso('#e9c58e'), 0, 0) for x in (-2.4, -1.6, -.8, 0, .8, 1.6, 2.4)]; [chapa([(-.20, .12), (.20, .12), (.20, -.10), (0, -.22), (-.20, -.10)], .03, n0('#c8312f' if i % 2 else '#fbf0dc', '#8a2226' if i % 2 else '#b9aecb'), TR, None, (-2.0 + .40 * i, .17, 2.46), canto=.003) for i in range(11)]


@cena('16', (1.0, 1.05))
def c16():      # a sombra comemora
    tenda(); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_, **BOLSOS); cf = [(chapa([(-.030, -.018), (.030, -.018), (.030, .018), (-.030, .018)], .003, aceso(ROXO), 0, None, canto=0), .5 + .62 * math.sin(i * 2.4), .2 + (i * .37) % 1.8, i) for i in range(14)]
    def pose(t):
        z = .20 * abs(math.sin(t * 8.5)); S_.pose(.36, .02 + z, 0, tomba=(0, 6 * math.sin(t * 8.5), 0), **LARGO, peE=(-.16, 0, .12 if z > .1 else 0), peD=(.16, 0, .12 if z > .1 else 0))
        for o, x, zz, i in cf: o.location = (x, PAR, (zz + 2.2 - 1.1 * t) % 2.3); o.rotation_euler = (0, t * 6 + i, 0)
        h.pose((-.41, -1.25, 0), 16, (0, 0, 26), humor=('desconfia', {'s': (.05, .08)}), mira=(.022, .012)); Lg.vai(-.37, -1.16, .36)
    quadra(.08, 1.16, 2.82); return pose


def lata(x, y, z, pai=None): n = nada((x, y, z), (0, 0, 0), pai); disco((0, 0, 0), .078, .20, n0('#c8312f', '#8a2226'), TR, n); disco((0, 0, .0), .080, .075, n0('#fbf0dc', '#b9aecb'), TR * .5, n); disco((0, 0, .102), .070, .006, n0('#c9ced9'), 0, n); return n
def prateleira():
    quermesse(False); barraca(.10, 1.0, 2.2, '#2f6db0', nome='ACERTE A LATA', lona='#57407a', prof=.9); caixa((.10, 1.05, .50), (2.1, .42, 1.0), n0('#c8623a', '#8a3f3a'), TR, .01); caixa((.10, 1.0, 1.02), (2.2, .56, .06), n0('#e0a02f', '#a8702a'), TR, .01)
    [urso(None, (-.72 + .55 * i, 1.72, 1.66), (0, 0, 0), .62, *CU[i]) for i in range(4)]; caixa((.10, 1.74, 1.63), (2.0, .24, .04), n0('#8a5a34'), TR, .005)


@cena('17', (1.0, 1.05))
def c17():      # você joga: sem olhar
    prateleira(); P = [(.16 + .17 * (i - (3 - l - 1) / 2), 1.0, 1.15 + .205 * l) for l in range(3) for i in range(3 - l)]; L = [lata(*p) for p in P]; b = bola_(.62); h = Ator(heroi_, **BOLSO_E); K = .36
    def pose(t):
        f = lin(t, .08, .24); g = max(0, t - K); h.pose((-.46, -1.2, 0), -16, (0, 0, 2), (0, 0, 16 * f), humor=('aperta', {'b': 'bocao', 'eb': .8}) if t < .62 else 'seco', maoD=mix((.30, .10, 1.46), (.34, -.42, 1.16), f), poseD='aberta')
        b.location = Vector((-.12, -1.1, 1.52)).lerp(Vector((.16, .86, 1.28)), lin(t, .18, K)) if t < K else (.16 - .9 * g, .86 - .8 * g, 1.28 + 1.2 * g - 3.5 * g * g); rd = random.Random(4)
        for (x, y, z), n in zip(P, L): a, c_, w = rd.uniform(-1.6, 1.6), rd.uniform(1.0, 2.6), rd.uniform(-9, 9); n.location = (x + a * g, y + .3 * g, z + c_ * g - 3.4 * g * g); n.rotation_euler = (w * g, w * g * .7, 0)
    quadra(.0, 1.26, 2.44); return pose


@cena('18', (1.0, 1.05))
def c18():      # a sombra chora
    tenda(); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_, **BOLSOS); G = [chapa([(0, .055), (.026, .0), (.018, -.026), (-.018, -.026), (-.026, 0)], .003, aceso(ROXO), 0, None, canto=0) for _ in range(10)]; poca = disco((.36, PAR, .02), .50, .004, aceso(ROXO), 0, None, (90, 0, 0)); poca.scale = (1, 1, 1); poca.location.z = -.46
    def pose(t):
        s_ = .018 * math.sin(t * 24); S_.pose(.36, .0, 0, tomba=(0, 130 * s_, 0), giro=(0, 250 * s_, 0), esc=(.95 + s_ * .4), maoE=(-.13, -.30, 1.34), maoD=(.13, -.30, 1.34), cotE=(-.52, -.06, 1.16), cotD=(.52, -.06, 1.16), poseE='relax', poseD='relax', peE=(-.17, 0, 0), peD=(.17, 0, 0), joE=(-.07, -.1, .34), joD=(.07, -.1, .34)); poca.scale = (.4 + .9 * suave(t, 0, .9), 1, 1)
        for i, o in enumerate(G): a = (t * 1.9 + (i // 2) / 5) % 1; q = 1 if i % 2 else -1; o.location = (.36 + q * (.26 + .46 * a), PAR, 1.52 + .95 * a - 2.3 * a * a); o.rotation_euler = (0, q * (-.9 + 3.0 * a), 0); o.scale = (1.5,) * 3
        h.pose((-.41, -1.25, 0), 16, (0, 0, 24), humor=('desconfia', {'s': (.05, .08)}), mira=(.022, .004)); Lg.vai(-.37, -1.16, .36)
    quadra(.08, 1.16, 2.82); return pose


@cena('19', (1.0, 1.06))
def c19():      # passa a vez: a torta era dele
    quermesse(False); barraca(.0, 1.3, 2.3, '#e0a02f', nome='TORTA NA CARA', lona='#3b4a80'); h = Ator(heroi_, **BOLSO_E); c = Ator(CARECA); K = .56; to = nada((0, 0, -9)); disco((0, 0, 0), .20, .05, n0('#d99a4e'), TR, to, (90, 0, 0)); funde([('ovo', (.13 * math.cos(R(a)), -.05, .13 * math.sin(R(a))), (.085, .06, .085)) for a in range(0, 360, 51)] + [('ovo', (0, -.05, 0), (.14, .07, .14))], n0('#ffffff', '#c3b8d6'), TR, .010, 4, to)
    sp = nada((0, 0, -9)); funde([('ovo', (.15 * math.cos(R(a)), 0, .15 * math.sin(R(a))), (.10, .06, .10 + .03 * (i % 2))) for i, a in enumerate(range(0, 360, 45))] + [('ovo', (0, .0, 0), (.20, .08, .20)), ('cap', (-.10, -.02, -.16), (-.11, -.02, -.32), .040, .026), ('cap', (.08, -.02, -.16), (.09, -.02, -.28), .036, .022)], n0('#ffffff', '#c3b8d6'), TR, .010, 4, sp); gt = [ovo((0, 0, -9), .030 + .012 * (i % 3), n0('#ffffff', '#c3b8d6'), TR * .8, seg=18) for i in range(9)]
    def pose(t):
        v = chega(t, .0, .26); g = t - K; h.pose((mix(.02, -.46, v), -1.3, 0), 18, (0, 0, 10), humor='seco' if t < K + .1 else 'sorri', mira=(.020, 0), maoD=(.40, -.24, 1.02), poseD='aberta', eixoD=((.7, -.5, .3), (0, -.2, 1))); x = mix(1.0, .36, chega(t, .0, .34)); c.pose((x, -1.05, 0), -6, (-16 * chega(g, 0, .08) * (g > 0), 0, 0), (-8 * chega(g, 0, .1) * (g > 0), 0, 0), humor='feliz' if t < .42 else ('susto', {'r': .018}), maoE=(-.34, -.16, 1.30) if g > 0 else (-.24, -.12, .74), poseE='aberta' if g > 0 else 'punho', maoD=(.34, -.16, 1.30) if g > 0 else (.24, -.12, .74), poseD='aberta' if g > 0 else 'punho')
        to.location = (.36, mix(-3.2, -1.36, lin(t, K - .16, K)), mix(1.05, 1.36, lin(t, K - .16, K))) if K - .16 < t < K else (0, 0, -9); sp.location = (.36, -1.34, 1.42) if g >= 0 else (0, 0, -9); sp.scale = (1 + .35 * max(0, 1 - g / .12),) * 3
        for i, o in enumerate(gt): a = R(40 * i); o.location = (.36 + 1.7 * g * math.cos(a), -1.45, 1.42 + 1.7 * g * math.sin(a) - 2.2 * g * g) if 0 < g < .5 else (0, 0, -9)
    quadra(-.04, 1.18, 2.62); return pose


@cena('20', (1.0, 1.16))
def c20():      # voltam com nove ursos
    quermesse(); h = Ator(heroi_); b = Ator(beto_); gh = nada((0, 0, 0)); gb = nada((0, 0, 0)); fr = Frango(.92)
    for i, (x, y, z, e, r_) in enumerate(((-.16, -.36, .80, .92, 6), (.17, -.38, .78, .92, -6), (.0, -.44, 1.05, .86, 0), (-.34, .02, 1.02, .70, 18), (.0, -.02, 1.66, .78, 0))): urso(gh, (x, y, z), (0, r_, 0), e, *CU[i])
    for i, (x, y, z, e, r_) in enumerate(((-.20, -.36, .76, .92, 8), (.34, .02, 1.02, .70, -18), (-.02, -.03, 1.68, .78, 4), (-.36, .02, 1.02, .66, 18))): urso(gb, (x, y, z), (0, r_, 0), e, *CU[i + 5])
    fr.no.parent = gb
    def pose(t):
        y = -.2 - .42 * t; k, z = anda(t * 1.5, False, .14); k2, z2 = anda(t * 1.5 + .25, False, .14); A = 2.4 * math.sin(t * 9.4); h.pose((-.40, y, z), 2, (0, 0, 8), (0, A, 0), humor='seco', maoE=(-.24, -.46, .84), maoD=(.24, -.46, .84), poseE='relax', poseD='relax', eixoE=((.9, -.3, .1), (.3, 1, 0)), eixoD=((-.9, -.3, .1), (-.3, 1, 0)), **k); b.pose((.42, y + .1, z2), -4, (0, 0, -8), (0, -A, 0), humor='feliz', maoE=(-.26, -.44, .80), maoD=(.24, -.36, .86), poseE='relax', poseD='relax', eixoE=((.9, -.3, .1), (.3, 1, 0)), **k2)
        for g, a in ((gh, h), (gb, b)): g.location = a.no.location; g.rotation_euler = a.no.rotation_euler
        fr.pose((.17, -.30, .74), -4, (0, 0, 0), 'fecha')
    quadra(.0, 1.16, 2.72, y=-.7, d=5.2); return pose


@cena('21', (1.0, 1.14))
def c21():      # e um frango… vivo
    quermesse(False); n = nada((0, -.4, 0)); caixa((0, .12, .36), (2.4, .8, .72), n0('#c8623a', '#8a3f3a'), TR, .01, n); caixa((0, .12, .74), (2.5, .9, .05), n0('#e0a02f', '#a8702a'), TR, .01, n)
    for x, y, e, r_, i in ((-.50, .05, .98, 8, 0), (.52, .05, .98, -8, 1), (-.27, .36, 1.0, 0, 2), (.28, .36, 1.0, 0, 3), (-.78, .34, .95, 6, 4), (.80, .34, .95, -6, 6)): urso(n, (x, y, .765), (0, 0, r_), e, *CU[i])
    f = Frango(1.06); K = 1.19
    def pose(t): g = t - K; v = mola(t, K + .14, K + .30, .1); pis = 0 <= g < .10 or .36 < g < .44; f.pose((0, -.46, .765), 0, (0, 9 * v, 24 * v), 'fecha' if t < K - .0 and False else ('fecha' if pis else 'seco'), esc=(1, 1, 1 + .05 * math.sin(math.pi * lin(g, 0, .2))))
    quadra(.0, 1.02, 1.18, y=-.5, d=4.4, dz=.16); return pose


@cena('22', (1.0, 1.06))
def c22():      # dorme com o Beto (e com o travesseiro)
    quarto(); b = Ator(beto_, **AR); f = Frango(1.05, touca=True); zz = [(letra('Z', .17 + .04 * i, aceso('#ffffff'), None, (0, 0, -9), (90, 10, 0), TR), i) for i in range(4)]; 
    def pose(t):
        s_ = .5 + .5 * math.sin(t * 5.2); b.pose((.66, .58, .80), 0, (0, 14 + 2 * s_, 0), (0, -88, 0), humor=('dorme', {'b': 'o' if s_ > .5 else 'reta', 'eb': .7}), esc=(1 + .014 * s_, 1, 1)); f.pose((.02, .50, 1.00 + .020 * s_), 10, (6, 12 - 3 * s_, 0), 'fecha', esc=(1 + .05 * (1 - s_), 1, 1 + .04 * (1 - s_)))
        for q, i in zz: u = (t * .5 + i / 4) % 1; d = i % 2; q.location = ((-.74 if d else .0) + .07 * math.sin(u * 6 + i), .0, (1.24 if d else 1.66) + .62 * u) if u < .9 else (0, 0, -9); q.scale = (.4 + .7 * u,) * 3
    quadra(-.28, 1.34, 2.26, y=.3, d=5.0, dz=.5); return pose


def botao(muda=False):
    """Painel com botão grandão. Devolve (placa A, placa B, botão)."""
    n = nada((.34, -.30, 0)); caixa((0, 0, .40), (.62, .42, .80), n0('#33415e', '#262a48'), TR, .03, n); disco((0, 0, .82), .25, .06, n0('#c9ced9', '#8d93ad'), TR, n); b = nada((0, 0, .86), (0, 0, 0), n); disco((0, 0, .03), .19, .12, n0('#e5383b', '#9a2233'), TR, b); funde([('ovo', (0, 0, .09), (.185, .185, .060))], n0('#e5383b', '#9a2233'), 0, .012, 4, b); return n, b
def painel(txt, c, cor_='#ffffff', x=.10, z=2.06, w=1.36): n = nada((x, .16, z)); caixa((0, 0, 0), (w, .05, .38), n0(c, escuro(c)), TR, .08, n); letra(txt, .25, aceso(cor_), n, (0, -.030, -.005)); return n


@cena('23', (1.0, 1.10))
def c23():      # se inscreve
    muro(alt=2.75, varal=False); painel('INSCREVER-SE', '#e5383b'); n, bt = botao(); n.location = (.22, -.95, 0); h = Ator(heroi_, **BOLSO_E); S_ = Sombra(e=1.0); Lg = Liga()
    def pose(t): v = mola(t, .10, .32); h.pose((-.44, -1.15, 0), 10, (0, 0, -6 + 4 * v), humor='seco' if t < .9 else 'desconfia', mira=(0, 0) if t < .9 else (.020, 0), maoD=mix((.235, -.10, .66), (.40, -.18, 1.02), v), poseD='aberta', eixoD=((1, -.1, .1), (0, -.2, 1))); S_.pose(.86, .02, -70, maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66)); Lg.vai(-.40, -1.06, .86)
    quadra(.05, 1.22, 2.74); return pose


@cena('24', (1.0, 1.06))
def c24():      # a sombra já apertou
    muro(alt=2.75, varal=False); a = painel('INSCREVER-SE', '#e5383b', x=.20); b = painel('INSCRITO', '#3f4358', x=.20); S_ = Sombra(e=1.06); Lg = Liga(); h = Ator(heroi_); K = .40; BT = [caixa((.66, PAR, .40), (.50, .004, .80), aceso(ROXO), 0, 0), caixa((.66, PAR, .815), (.42, .004, .05), aceso(ROXO), 0, 0)]; dm = disco((.66, PAR, .88), .16, .004, aceso(ROXO), 0, None, (90, 0, 0)); ra = raios((.66, .98), .24, .40, (35, 62, 90, 118, 145), .013); sn = nada((.20, .10, 2.06)); [chapa([(-.014, .30), (.014, .30), (0, .44)], .01, aceso('#fff3c4'), TR * .6, nada((0, 0, 0), (0, q, 0), sn), canto=0) for q in (-70, -50, 50, 70)]
    def pose(t):
        g = t - K; ap = chega(t, K - .12, K) - .5 * suave(t, K + .14, K + .3) + .5 * (1.0 < t < 1.12); up = suave(t, 1.30, 1.55); dm.scale = (1, 1.0 - .55 * (ap > .8), 1); S_.pose(.12, .02, 90 if t < 1.35 else 0, tomba=(14 * ap * (1 - up), 0, 0), maoD=mix(mix((.10, -.34, 1.34), (.06, -.40, 1.00), ap), (.26, -.08, .70), up), poseD='aberta' if up < .5 else 'punho', **(dict(maoE=(-.20, -.10, .70)) if up < .5 else dict(cotD=(.50, .02, .90), cotE=(-.50, .02, .90), maoE=(-.26, -.08, .70), poseE='punho')))
        on = g >= 0; e = 1 + .22 * (mola(g, 0, .2, .5) - chega(g, .06, .24)) if on else 1; a.location.y = -40 if on else .16; a.location.z = -9 if on else 2.06; b.location.z = 2.06 if on else -9; b.scale = (e,) * 3; ra.scale = (1 + 1.1 * max(0, g),) * 3; ra.location.z = .92 if 0 <= g < .24 else -9; sn.location.z = 2.06 if 0 <= g < .5 else -9; sn.scale = (1.5 + .5 * g, 1, 1 + .8 * g)
        h.pose((-.44, -1.2, 0), 16, (0, 0, 22), humor='desconfia' if t < K + .2 else ('desconfia', {'s': (.06, .09), 'p': .26}), mira=(.022, .006), maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66) if t > .35 else (.34, -.20, .96), poseD='aberta' if t < .35 else 'relax'); Lg.vai(-.40, -1.1, .12)
    quadra(.10, 1.26, 2.94); return pose


@cena('25', (1.0, 1.12))
def c25():      # vicia: não tira o olho da sombra
    caixa((0, .9, 1.4), (9, .1, 6), aceso('#3d4a86'), 0, 0); ceu('#3d4a86', '#3d4a86', 1.0); disco((.40, .84, 1.42), 1.02, .01, aceso('#f2b469'), 0, None, (90, 0, 0)); abajur((-.78, -.1, .02), (0, 0, 0), None, 1.25); S_ = Sombra(e=1.3, y=.83); h = Ator(heroi_)
    def pose(t): i = int(t * FPS / 2) % 2; j = .5 + .5 * math.sin(t * 9); h.pose((-.16, -1.2, 0), 14, (0, 0, 18), humor=('guloso', {'b': 'ondinha', 'r': .016, 'e': 1.20, 's': (.08, .08)}), mira=(.030 + .004 * i, .002 * i), maoE=(-.12, -.36, 1.02), poseE='relax', maoD=(.12, -.36, 1.02), poseD='relax'); S_.pose(.62, .1, 0, maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66), tomba=(0, 3 * math.sin(t * 6), 0))
    quadra(.06, 1.26, 1.66); return pose


PEDAL = dict(maoE=(-.18, -.34, .86), maoD=(.18, -.34, .86), poseE='punho', poseD='punho')
def pedala(f): k = {}; [k.update({'pe' + n: (s * .07, -.10 - .09 * math.cos(2 * math.pi * f + d), -.02 + .09 * math.sin(2 * math.pi * f + d) + .05)}) for s, n, d in ((-1, 'E', 0), (1, 'D', math.pi))]; return k


@cena('26', (1.0, 1.05))
def c26():      # a sombra cai da bicicleta
    muro(); g = nada((0, PAR, 0), esc=1); g.scale = (.92, .016, .92); p = nada((0, 0, 0), (0, 0, 0), g); bb, rd = bici(p); chapado(bb); r_ = Ator(heroi_); r_.no.parent = p; ok = set(); pe_ = caixa((.44, PAR, .05), (.13, .004, .11), aceso(ROXO), 0, 0); h = Ator(heroi_); bike = nada((-.50, -.98, 0), (0, 0, 20)); bici(bike, e=.86); Lg = Liga(); K = .58; ra = raios((.95, .30), .30, .50, (15, 50, 85, 120, 155), .015)
    def pose(t):
        if t < K: x = -.80 + 1.42 * t; a = 0; z = 0
        else: u = chega(t, K, K + .42); x = .03 + .34 * u; a = 176 * u; z = .02 + .52 * math.sin(math.pi * min(1, u * .9)) + .58 * u
        g.location = (x, PAR, z + .01); p.rotation_euler = (0, R(a), 0); [setattr(q, 'rotation_euler', (0, t * 9, 0)) for q in rd]; k = pedala(t * 1.6) if t < K else dict(peE=(-.12, .18, .10), peD=(.12, -.16, .16)); n, c = r_.pose((-.19, 0, .12), 90, humor='seco', tomba=(14, 0, 0), **{**PEDAL, **(dict(maoE=(-.30, -.30, 1.30), maoD=(.30, -.34, 1.16)) if t > K else {})}, **k)
        if n.name not in ok: chapado(n); ok.add(n.name)
        q = t - K - .40; ra.location.z = .22 if 0 <= q < .25 else -9; ra.scale = (1 + 1.2 * max(0, q),) * 3; h.pose((-.41, -1.28, 0), 12, (0, 0, 22), humor='desconfia' if t < K + .4 else ('desconfia', {'s': (.05, .09), 'p': .24}), mira=(.022, .0), maoD=(.16, -.06, .80), maoE=(-.235, -.10, .66)); Lg.vai(-.46, -1.2, -.1)
    quadra(.11, 1.16, 2.94); return pose


@cena('27', (1.0, 1.05))
def c27():      # vende a bicicleta
    rua_base(False); bb, rd = bici(None, (0, 0, 0), (0, 0, 0), .98); pl = nada((-.02, -.05, .40), (0, 4, 0), bb); caixa((0, 0, 0), (.62, .015, .24), n0('#ffffff', '#c3b8d6'), TR, .006, pl); letra('VENDE-SE', .165, aceso('#c8312f'), pl, (0, -.012, 0)); h = Ator(heroi_, **BOLSOS); m_ = Ator(MOLEQUE); K = .58
    def pose(t):
        g = max(0, t - K); x = .34 + 1.5 * g * g + .25 * g; bb.location = (x, -.75, .01); bb.rotation_euler = (0, -.13 * suave(t, K, K + .2), 0); [setattr(q, 'rotation_euler', (0, 5 * (x - .34), 0)) for q in rd]; h.pose((-.40, -1.05, 0), 12, (0, 0, 20), humor='seco', mira=(.012, 0))
        if t < K: m_.pose((mix(1.5, .16, chega(t, .05, .42)), -.72, mix(0, .12, suave(t, .3, .42))), 90, humor='feliz', **PEDAL, **pedala(0)) if t > .05 else m_.pose((2, 0, -9))
        else: m_.pose((x - .18, -.72, .13), 90, tomba=(12, 0, 0), giro=(0, 0, -30), humor='feliz', **PEDAL, **pedala(t * 1.8))
        pl.location.z = .40 if t < K - .05 else -9
    quadra(.06, 1.10, 2.60); return pose


@cena('28', (1.0, 1.05))
def c28():      # a sombra leva um fora
    muro(); S_ = Sombra(e=.96); M = Sombra(COL1, .96); Lg = Liga(); h = Ator(heroi_, **BOLSO_E)
    def pose(t):
        f = suave(t, .02, .18); u = mola(t, .44, .58); v = suave(t, .76, .92); w = chega(t, .74, .96); S_.pose(.08, .02, 90, tomba=(8 * f * (1 - w), 0, 0), giro=(26 * w, 0, 0), maoE=(-.20, -.06, .68), maoD=mix((.06, -.44, 1.06), (.10, -.26, .66), w), poseD='punho', com=lambda n, c: flor(n, mix((.06, -.47, 1.00), (.10, -.28, .62), w), (0 + 150 * round(w, 1), 0, 0), 1.25))
        M.pose(.84 + .25 * v, .02, -90 if t < .80 else 80, maoE=(-.235, -.10, .66), maoD=mix((.235, -.10, .66), (.08, -.44, 1.26), u) if t < .80 else (.235, -.10, .66), poseD='aberta', eixoD=((0, -.1, 1), (0, -1, 0))); h.pose((-.41, -1.25, 0), 16, (0, 0, 24), humor=('normal', {'p': .3}) if t < .5 else ('desconfia', {'b': 'triste'}), mira=(.022, .0), maoD=(.26, -.30, .98), poseD='punho', com=lambda n, c: flor(n, (.26, -.36, .96), (-10, 10, 0), .95)); Lg.vai(-.37, -1.16, .08)
    quadra(.12, 1.16, 2.96); return pose


@cena('29', (1.0, 1.05))
def c29():      # nem dá oi
    muro(varal=False); h = Ator(heroi_); m_ = Ator(COL1)
    def pose(t): k, z = anda(t * 2.3, False, .16); u = suave(t, .58, .8); h.pose((-.50 + 1.75 * t, -1.35, z), 76, (4, 0, -6), humor=('seco', {'m': (.020, 0)}), maoE=(-.20, .16, .74), maoD=(.16, .22, .80), poseD='punho', com=lambda n, c: flor(n, (.16, .24, .84), (200, 0, 0), .9), **k); m_.pose((.14, -.45, 0), -10, (6 * u, 0, -6 + 34 * u), humor='feliz' if t < .58 else 'triste', maoE=(-.235, -.10, .66), maoD=mix((.34 + .07 * math.sin(t * 22), -.14, 1.50), (.28, -.12, .96), u), poseD='aberta', eixoD=((.2 * math.sin(t * 22), 0, 1), (0, -1, 0)))
    quadra(.10, 1.12, 2.46); return pose


def casa(escura=False, janela=True):
    """Sala da casa dele: sofá, quadro de erros e uma janela."""
    A = '#6f7fb0' if escura else '#5fa39a'; caixa((0, 1.6, 2.9), (9, .1, 5.8), aceso(A), 0, 0); caixa((0, 1.54, .10), (9, .06, .20), n0('#fbf0dc', '#b9aecb'), TR, .01); caixa((0, .5, -.06), (9, 9, .1), n0('#8f6a5c' if escura else '#b97a4c', '#7c4a4a'), 0, 0); [caixa((0, y, -.008), (9, .012, .004), aceso('#775548' if escura else '#96593f'), 0, 0) for y in (-2.4, -1.8, -1.2, -.6, 0, .6, 1.2)]


@cena('30', (1.0, 1.07))
def c30():      # um mês de zero erro
    casa(); sofa_((-.10, .10, .02), (0, 0, 0), 1.10); h = Ator(heroi_, **SENTADO); caixa((-.10, 1.52, 2.10), (1.44, .05, 1.20), n0('#fbf0dc', '#b9aecb'), TR, .02); caixa((-.10, 1.48, 2.60), (1.44, .05, .26), n0('#c8312f', '#8a2226'), TR, .02); letra('ERROS', .22, aceso('#ffffff'), None, (-.10, 1.45, 2.60)); Z = []
    for i in range(30): x, z = -.10 + (i % 6 - 2.5) * .222, 2.37 - (i // 6) * .178; caixa((x, 1.492, z), (.200, .01, .155), aceso('#efe0c4'), 0, 0); Z.append(letra('0', .150, aceso('#2f8f63'), None, (x, 1.475, z)))
    abajur((1.00, .75, 0), (0, 0, 0), None, 1.2); vaso((-1.14, .5, .0), 1.0)
    def pose(t):
        n = int(30 * lin(t, .08, 1.25) ** 1.25 + .5); [setattr(o, 'scale', ((1.5 if i == n - 1 else 1),) * 3 if i < n else (.001,) * 3) for i, o in enumerate(Z)]; pis = 1.50 < t < 1.62; h.pose((-.10, .02, .04), 0, (0, 0, 0), humor=('seco', {'p': 1}) if pis else 'seco', maoE=(-.16, -.28, .68), maoD=(.16, -.28, .68))
    quadra(-.08, 1.42, 2.80, y=0, d=5.4); return pose


@cena('31', (1.0, 1.09))
def c31():      # porque não tenta mais nada
    casa(True); sofa_((-.30, .10, .02), (0, 0, 0), 1.10); h = Ator(heroi_, **SENTADO); J = (.62, 1.55, 1.86); caixa(J, (1.02, .05, 1.10), aceso('#f2b469'), TR, 0); b = Ator(beto_); f = Frango(.9); [caixa(a, c_, n0('#fbf0dc', '#b9aecb'), TR, .005) for a, c_ in (((.62, 1.49, 1.30), (1.18, .14, .08)), ((.62, 1.49, 2.42), (1.18, .10, .07)), ((.10, 1.50, 1.86), (.07, .08, 1.18)), ((1.14, 1.50, 1.86), (.07, .08, 1.18)))]
    b_ = bola_(.95); b_.location = (-1.02, -.55, .13); T_ = aceso('#e9e6f2'); [contorno_fio([(-1.02 + .30 * math.cos(R(a)), -.50, .13 + .30 * math.sin(R(a))), (-1.02, -.68, .13)], .004, T_, None, False) for a in range(0, 181, 30)]; [contorno_fio([(-1.02 + q * math.cos(R(a)), -.66 + .4 * (q - .1), .13 + q * math.sin(R(a))) for a in range(0, 181, 30)], .004, T_, None, False) for q in (.16, .23)]
    def pose(t):
        u = suave(t, 1.05, 1.35); b.pose((.74, 1.47, .42 - .03 * u), -14, (6 * u, 0, -6), humor=('feliz' if t < .95 else 'triste'), maoE=(-.235, -.10, .80), maoD=mix((.32 + .05 * math.sin(t * 20), -.10, 1.44), (.26, -.10, .90), u), poseD='aberta', eixoD=((0, 0, 1), (0, -1, 0))); b.no.scale = (.94, .05, .94); f.pose((.33, 1.50, 1.335), 10, (0, 8 * math.sin(t * 2), 0), 'seco'); f.no.scale = (.62, .1, .62)
        h.pose((-.34, .02, .04), 0, (4, 0, 0), humor=('seco', {'p': .58, 'i': -.06, 'b': 'triste' if t > 1.1 else 'reta', 'm': (.020, .0) if .55 < t < 1.1 else (0, -.006)}), maoE=(-.16, -.28, .68), maoD=(.16, -.28, .68))
    quadra(-.02, 1.18, 2.56, y=0, d=5.4); return pose


CABE = dict(maoE=(-.215, -.12, 1.52), maoD=(.215, -.12, 1.52), cotE=(-.50, -.02, 1.24), cotD=(.50, -.02, 1.24), poseE='aberta', poseD='aberta', eixoE=((.55, 0, .8), (.8, -.3, -.55)), eixoD=((-.55, 0, .8), (-.8, -.3, -.55)))      # mãos na cabeça com os cotovelos abertos (a sombra só se lê pelo contorno)
def sem(T_, i=1): a, x = T_.pop(i); a.pose((0, 6, -9), 0); return T_      # tira alguém da torcida (para o frango aparecer limpo em cima da cabeça dele)
def trave(x=.98): caixa((x, PAR, .86), (.075, .004, 1.72), aceso(ROXO), 0, 0); caixa((x + .6, PAR, 1.70), (1.27, .004, .075), aceso(ROXO), 0, 0)
def fundo_campo():
    """O campo visto de dentro do gol: chão, céu, casinhas, bandeirinhas."""
    caixa((0, 4, -.06), (30, 30, .1), n0('#c07f48', '#7c4a4a'), 0, 0); ceu_(); casinhas(((-3.4, 2.5, '#d98f3f'), (-1.6, 3.2, '#3b8c84'), (.2, 2.7, '#c65b45'), (2.0, 3.4, '#d9a63c'), (3.8, 2.6, '#5b7fb0')), 7.0); bandeirinhas(0, [((-3, 3.0, 2.9), (3.2, 3.0, 2.7), .24, 16)])
def dentro(n, loc, rot=(0, 0, 0), e=.95): b = bola_(e, n); b.location = loc; b.rotation_euler = rot; return b
def danca(t): a = math.sin(t * 11); return dict(maoE=(-.34, -.10, 1.52 + .10 * a), poseE='punho', maoD=(.34, -.10, 1.52 - .10 * a), poseD='punho', peE=(-.15, 0, .05 * max(0, a)), peD=(.15, 0, .05 * max(0, -a)))


@cena('32', (1.0, 1.06))
def c32():      # final do bairro, um a um
    T_ = campo(); caixa((0, 3.24, 2.92), (1.05, .04, .36), n0('#22324a', '#1a2338'), TR, .02); letra('1 X 1', .27, aceso('#ffe08a'), None, (0, 3.21, 2.92)); g = Ator(GOLEIRO); f = Frango(1.0); h = Ator(heroi_, **BOLSOS); b = Ator(beto_)
    def pose(t):
        pula(T_, t); q = .12 * math.sin(t * 7); g.pose((.10 + q, 1.15, .02 + .04 * abs(math.sin(t * 7))), 0, (0, 0, 0), humor='bravo', **GUARDA); f.pose((1.06, .95, 0), -16, (0, 0, 0), 'seco'); h.pose((-.62, -1.7, 0), 14, (0, 0, 4), humor='seco'); s_ = .012 * math.sin(t * 40); b.pose((.52 + s_, -1.7, 0), -14, (0, 0, -4), humor=('amarelo', {'b': 'dentes'}), maoE=(-.11, -.33, 1.22), poseE='relax', maoD=(.11, -.33, 1.24), poseD='relax')
    filma((.0, -7.0, 1.55), (.0, 0, 1.42), 52); return pose


@cena('33', (1.0, 1.08))
def c33():      # último lance: pênalti
    T_ = campo(); g = Ator(GOLEIRO); f = Frango(1.15); b = bola_(1.5); b.location = (-.05, -2.35, .21); disco((-.05, -2.35, .003), .17, .004, aceso('#ffffff'), 0)
    def pose(t): pula(T_, t); q = .16 * math.sin(t * 6); g.pose((q, 1.10, .03 * abs(math.sin(t * 6))), 0, (0, 0, 0), humor=('bravo', {'b': 'dentes'}), **GUARDA); f.pose((.98, .55, 0), -14, (0, 0, 0), 'seco' if not 1.0 < t < 1.1 else 'fecha')
    filma((-.02, -5.6, .62), (.02, 0, .98), 46); return pose


def dois(t): return None
@cena('34', (1.0, 1.05))
def c34():      # o Beto te dá a bola
    T_ = campo2(); h = Ator(heroi_, **BOLSO_E); b = Ator(beto_); bl = bola_(1.0); S_ = Sombra(); Lg = Liga(); S_.pose(-.02, .02, 0, maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66)); Lg.vai(-.46, -1.16, -.02)
    def pose(t):
        pula2(T_, t); f = mola(t, .30, .56, .2); b.pose((.54, -1.15, 0), -42, (4, 0, -6), humor=('feliz' if t > .5 else 'amarelo'), maoE=(-.13, mix(-.30, -.44, f), .98), maoD=(.13, mix(-.30, -.44, f), .98), poseE='aberta', poseD='aberta', eixoE=((.2, -.5, .6), (1, 0, 0)), eixoD=((-.2, -.5, .6), (-1, 0, 0)))
        bl.location = (mix(.36, .08, f), mix(-1.42, -1.56, f), 1.00); bl.rotation_euler = (0, -2 * f, 0); h.pose((-.45, -1.25, 0), 34, (12 * f, 0, 6), humor='seco' if t < .55 else ('desconfia', {'m': (.018, -.024), 'p': .34}), maoD=mix((.235, -.10, .66), (.10, -.42, .98), suave(t, .40, .62)), poseD='aberta', eixoD=((-.3, -.6, .5), (-.2, 0, 1)))
    quadra(.04, 1.22, 2.78); return pose


@cena('35', (1.0, 1.05))
def c35():      # a sombra chuta: na trave
    T_ = campo2(); trave(.82); S_ = Sombra(e=.96); h = Ator(heroi_, **BOLSO_E); Lg = Liga(); bs = disco((0, PAR, 0), .125, .004, aceso(ROXO), 0, None, (90, 0, 0)); K = .65; H_ = K + .22; ra = raios((.76, .98), .16, .30, (100, 135, 170, 205, 240), .014)
    def pose(t):
        pula2(T_, t, 'grito' if t < H_ else 'susto'); g = lin(t, K - .16, K + .08)
        if t < K - .16: k, z = corre(t * 2.4); S_.pose(-.56 + .60 * lin(t, 0, K - .16), .02 + z, 90, tomba=(10, 0, 0), **k)
        else: S_.pose(.04, .02, 90, tomba=(mix(6, -12, g), 0, 0), maoE=(-.34, -.10, 1.10), maoD=(.34, .20, 1.00), poseE='aberta', poseD='aberta', peE=(-.09, .02, 0), peD=mix((.10, .34, .24), (.10, -.42, .40), g), pitchD=mix(-40, 40, g), joD=mix((.10, -.04, .40), (.10, -.24, .52), g))
        u = lin(t, K, H_); v = max(0, t - H_); bs.location = (mix(.34, .67, u), PAR, mix(.14, .98, u)) if t < H_ else (.67 - .95 * v, PAR, .98 + 1.9 * v - 1.2 * v * v); q = t - H_; ra.location.z = .98 if 0 <= q < .24 else -9; ra.scale = (1 + 1.6 * max(0, q),) * 3
        h.pose((-.48, -1.30, 0), 16, (0, 0, 24), humor=('desconfia', {'s': (.03, .06)}) if t < H_ else ('desconfia', {'s': (.07, .10), 'p': .22}), mira=(.022, .0), maoD=(.25, -.28, .86), poseD='segura', com=lambda n, c: dentro(n, (.20, -.30, .98))); Lg.vai(-.44, -1.2, .04)
    quadra(.06, 1.18, 2.96); return pose


@cena('36', (1.0, 1.06))
def c36():      # e bota as mãos na cabeça
    T_ = campo2(); trave(.96); S_ = Sombra(e=1.02); h = Ator(heroi_, **BOLSO_E); Lg = Liga()
    def pose(t):
        pula2(T_, t, 'susto', f=0); f = mola(t, .34, .54); S_.pose(.40, .02, 0, giro=(0, 10 * math.sin(t * 7) * f, 0), maoE=mix((-.235, -.10, .66), CABE['maoE'], f), maoD=mix((.235, -.10, .66), CABE['maoD'], f), **({k: v for k, v in CABE.items() if k not in ('maoE', 'maoD')} if f > .4 else {}))
        v = mola(t, .98, 1.18); h.pose((-.44, -1.30, 0), mix(18, 0, v), (0, 0, mix(24, 0, v)), humor=('desconfia', {'s': (.05, .09), 'p': .24}) if t < 1.0 else ('seco', {'p': .30, 'b': 'ondinha'}), mira=(.022 * (1 - v), .004), maoD=(.25, -.28, .86), poseD='segura', com=lambda n, c: dentro(n, (.20, -.30, .98))); Lg.vai(-.40, -1.2, .40)
    quadra(.06, 1.18, 2.78); return pose


@cena('37', (1.0, 1.06))
def c37():      # bate você, Beto
    T_ = campo2(); h = Ator(heroi_, **BOLSO_E); b = Ator(beto_); bl = bola_(1.0)
    def pose(t):
        pula2(T_, t, f=4); f = mola(t, .10, .32, .2); fa = fala(t, .04, 1.16); h.pose((-.42, -1.25, 0), 42, (0, 0, 4), humor=('seco', {'b': 'fala' if fa else 'reta', 'm': (.020, 0)}), maoD=mix((.18, -.30, .98), (.05, -.44, 1.00), f), poseD='aberta', eixoD=((0, -.3, 1), (0, -1, .1))); bl.location = (mix(.0, .24, f), -1.52, 1.00); bl.rotation_euler = (0, 1.6 * f, 0)
        b.pose((.52, -1.20, 0), -34, (-8 * f, 0, 4), humor=('susto', {'r': .022}) if t > .2 else 'normal', maoE=(-.15, -.33, .98) if t > .26 else (-.235, -.10, .66), maoD=(.11, -.36, .96) if t > .26 else (.235, -.10, .66), poseE='aberta', poseD='aberta', eixoE=((.2, -.5, .6), (1, 0, 0)), eixoD=((-.2, -.5, .6), (-1, 0, 0)))
    quadra(.04, 1.22, 2.64); return pose


@cena('38', (1.0, 1.10))
def c38():      # errar junto eu topo
    campo2(gente_=False); b = Ator(beto_)
    def pose(t): fa = fala(t, .04, .98); b.pose((.02, -1.1, 0), -8, (0, 0, -6), humor=('normal', {'p': .16, 's': (.02, .02), 'a': (.16, .16), 'b': 'fala' if fa else 'reta' if t < 1.0 else 'canto'}), mira=(-.016, .0), maoE=(-.13, -.34, .92), maoD=(.13, -.34, .92), poseE='aberta', poseD='aberta', eixoE=((.2, -.5, .6), (1, 0, 0)), eixoD=((-.2, -.5, .6), (-1, 0, 0)), com=lambda n, c: dentro(n, (0, -.38, .96)))
    quadra(.0, 1.28, 1.42, d=4.4); return pose


@cena('39', (1.0, 1.06))
def c39():      # fugir, não
    T_ = campo2(); h = Ator(heroi_); b = Ator(beto_); bl = bola_(1.0); K = .34;
    def pose(t):
        pula2(T_, t, f=4); f = mola(t, K - .14, K + .06, .2); e = math.sin(math.pi * lin(t, K, K + .30)); fa = fala(t, .02, .60); b.pose((.50 - .08 * f, -1.20, 0), -48, (4, 0, 0), (8 * f, 0, 0), humor=('bravo', {'b': 'fala' if fa else 'reta'}), maoE=(-.10, mix(-.28, -.46, f), 1.00), maoD=(.14, mix(-.28, -.46, f), .98), poseE='aberta', poseD='aberta', eixoE=((.2, -.2, 1), (.2, -1, 0)), eixoD=((-.2, -.2, 1), (-.2, -1, 0)))
        bl.location = (mix(.18, -.08, f), -1.54, 1.00); h.pose((-.42 - .07 * e, -1.25, 0), 42, (10 * e, 0, 0), (-9 * e, 0, 0), humor=('susto', {'b': 'ondinha', 'r': .030}) if t > K else 'seco', maoE=(-.12, -.36, .98) if t > K else (-.235, -.10, .66), maoD=(.14, -.34, .96) if t > K else (.235, -.10, .66), poseE='aberta', poseD='aberta', eixoE=((.2, -.5, .6), (1, 0, 0)), eixoD=((-.2, -.5, .6), (-1, 0, 0)))
    quadra(.0, 1.22, 2.60); return pose


@cena('40', (1.0, 1.04))
def c40():      # você chuta
    fundo_campo(); b = bola_(); h = Ator(heroi_); K = .50; po = [ovo((0, 0, -9), (.11, .06, .08), cr0('#d9a76a', '#c08a5a'), TR * .8, seg=20) for _ in range(5)]
    def pose(t):
        if t < K - .16: f = lin(t, 0, K - .16); k, z = anda(t * 2.6, True, .24, .16); h.pose((-.44 + .28 * f, 1.5 - 1.1 * f, z + .02), 8, (-6, 0, 0), humor='aperta', **k)
        else: a = lin(t, K - .16, K + .08); h.pose((-.16, .42, .02), 6, (-10, 0, 0), (-10 * a, 0, 0), humor='aperta' if t < K else 'grito', maoE=(-.42, .10, 1.05), poseE='aberta', maoD=(.44, -.10, .92), poseD='aberta', peE=(-.09, .02, 0), peD=mix((.12, .36, .26), (.12, -.44, .46), a), pitchD=mix(-40, 40, a), joD=mix((.12, -.04, .40), (.12, -.26, .55), a))
        g = max(0, t - K); b.location = (.0 + .28 * g, -.16 - 8.4 * g, .135 + 3.0 * g); b.rotation_euler = (g * 16, g * 6, 0)
        for i, q in enumerate(po): q.location = ((i - 2) * .16 * (1 + 2.2 * g), -.02 - .1 * g, .05 + .10 * g + .05 * (i % 2)) if 0 < g < .42 else (0, 0, -9); q.scale = (max(.01, 1 - 2.2 * g),) * 3
    filma((.10, -4.2, .72), (.02, 0, .92), 50); return pose


@cena('41', (1.0, 1.06))
def c41():      # na trave
    T_ = campo(); g = Ator(GOLEIRO); b = bola_(1.2); K = .16; f = Frango(1.05); st = nada((1.20, 1.36, 1.30)); [chapa([(-.030, .16), (.030, .16), (0, .46 + .10 * (i % 2))], .012, aceso('#fff3c4'), TR * .7, nada((0, 0, 0), (0, a, 0), st), canto=0) for i, a in enumerate(range(10, 360, 36))]
    def pose(t):
        pula(T_, 0 if t < K else .2); q = t - K; u = lin(t, 0, K); b.location = (mix(.30, 1.20, u), mix(-3.0, 1.28, u), mix(.9, 1.30, u)) if q < 0 else (1.20 - .9 * q, 1.28 - 1.6 * q, 1.30 + 3.0 * q); b.rotation_euler = (t * 14, t * 6, 0); st.location.z = 1.30 if 0 <= q < .25 else -9; st.scale = (.7 + 2.2 * max(0, q),) * 3
        w = suave(t, 0, .4); g.pose((.94 - .20 * w, 1.05, .62 + .22 * math.sin(math.pi * .5 * w)), 0, (0, 10, 0), (0, -72 - 10 * w, 0), humor='grito', maoE=(-.20, -.12, 1.56), poseE='aberta', maoD=(.20, -.12, 1.60), poseD='aberta', peE=(-.12, .10, .08), peD=(.14, -.10, -.03)); f.pose((1.02, .62, 0), -10, (0, 0, 0), 'seco')
    filma((.62, -5.4, 1.20), (.70, 1, 1.06), 56); return pose


@cena('42', (1.0, 1.10))
def c42():      # mãos na cabeça
    campo2(); h = Ator(heroi_)
    def pose(t): f = mola(t, .20, .38); h.pose((0, -1.1, 0), 0, (0, 0, 4 * math.sin(t * 26) * (t > .4)), humor=('susto', {'r': .026, 'b': 'ondinha' if t > .3 else 'o'}), **{**{k: v for k, v in CABE.items() if k not in ('maoE', 'maoD')}, 'maoE': mix((-.30, -.20, 1.0), CABE['maoE'], f), 'maoD': mix((.30, -.20, 1.0), CABE['maoD'], f)})
    quadra(.0, 1.32, 1.50, d=4.4); return pose


@cena('43', (1.0, 1.06))
def c43():      # igualzinho à sombra
    T_ = campo2(); S_ = Sombra(e=1.02); h = Ator(heroi_); Lg = Liga()
    def pose(t): pula2(T_, t, 'susto', f=0); a = 10 * math.sin(t * 7); S_.pose(.40, .02, 0, giro=(0, a, 0), **CABE); v = mola(t, .72, .92); h.pose((-.40, -1.25, 0), mix(0, 16, v), (0, a * (1 - v), 30 * v), humor=('susto', {'r': .026, 'b': 'ondinha'}) if t < .76 else ('desconfia', {'b': 'ondinha'}), mira=(.022 * v, 0), **CABE); Lg.vai(-.36, -1.16, .40)
    quadra(.02, 1.20, 2.84); return pose


@cena('44', (1.0, 1.0))
def c44_():      # oito: a bola sobe
    ceu_(); casinhas(((-2.2, 2.4, '#d98f3f'), (-.4, 3.0, '#3b8c84'), (1.4, 2.6, '#c65b45'), (3.0, 3.2, '#d9a63c')), 7.0); b = bola_(1.5); nv = nada((0, 9, 0)); [funde([('ovo', (x - .6, 0, z - .10), (.62, .2, .34)), ('ovo', (x, 0, z), (.78, .2, .54)), ('ovo', (x + .7, 0, z - .08), (.62, .2, .36))], aceso('#fbf0dc'), 0, .05, 5, nv) for x, z in ((-1.5, 7.4), (1.9, 9.2), (-.6, 11.4))]
    def pose(t): b.location = (.50 - .75 * t, .0, 2.2 + 2.6 * t - .9 * t * t); b.rotation_euler = (t * 9, t * 6, 0); b.scale = (1.5 - .5 * t,) * 3; nv.location = (0, 9, -2.2 * t)
    camera((0, -4.6, 1.0), (0, 0, 2.9), 44); return pose


@cena('45', (1.0, 1.08))
def c45_():      # nove: o frango olha para cima
    campo(True, False, False); f = Frango(1.25); so = disco((0, .02, .004), .34, .004, aceso('#7c4a4a'), 0)
    def pose(t): f.pose((0, 0, 0), -4, (-40 * suave(t, .16, .42), 0, 0), 'seco' if t < .44 else 'susto'); so.scale = (mix(.35, 1.15, lin(t, .05, .75)),) * 2 + (1,)
    quadra(.0, .46, 1.18, y=0, d=4.2, dz=.24); return pose


@cena('46', (1.0, 1.06))
def c46_():      # dez: o goleiro comemora de costas
    fundo_campo(); g = Ator(GOLEIRO); b = bola_(1.0); h = Ator(heroi_); h.pose((-1.05, 3.6, 0), 10, humor=('susto', {'b': 'ondinha'}), **CABE)
    def pose(t): g.pose((.02 + .05 * math.sin(t * 11), -.6, .05 * abs(math.sin(t * 11))), 4, (0, 0, 8 * math.sin(t * 11)), (0, 4 * math.sin(t * 11), 0), humor='feliz_cheio' if False else ('feliz', {'b': 'dentes'}), **danca(t)); b.location = (.52 + .06 * t, 2.2, 2.62 + .10 * t); b.rotation_euler = (t * 8, t * 5, 0)
    quadra(.04, 1.26, 2.36, y=-.6, d=4.8); return pose


@cena('47', (1.0, 1.07))
def c47_():      # só que ela só mostra dez
    T_ = campo2(); S_ = Sombra(e=1.08); h = Ator(heroi_); Lg = Liga()
    def pose(t): pula2(T_, t, 'susto', f=0); f = mola(t, .78, 1.0, .2); S_.pose(.34, .02 + .02 * f, 0, giro=(0, 14 * f, 0), maoE=mix(CABE['maoE'], (-.52, -.08, 1.06), f), maoD=mix(CABE['maoD'], (.52, -.08, 1.06), f), **(dict(poseE='aberta', poseD='aberta', eixoE=((-.9, 0, .3), (0, -.3, 1)), eixoD=((.9, 0, .3), (0, -.3, 1)), cotE=(-.34, .02, .86), cotD=(.34, .02, .86)) if f > .4 else {k: v for k, v in CABE.items() if k not in ('maoE', 'maoD')})); h.pose((-.44, -1.25, 0), 16, (0, 0, 28), humor=('susto', {'b': 'ondinha', 'r': .030}) if t < .95 else ('desconfia', {'s': (.07, .10), 'p': .18, 'b': 'o'}), mira=(.022, 0), **CABE); Lg.vai(-.40, -1.16, .34)
    quadra(.04, 1.20, 2.86); return pose


@cena('48', (1.0, 1.05))
def c48():      # onze: a bola volta
    T_ = campo(); g = Ator(GOLEIRO); f = Frango(1.1); b = bola_(1.15); so = disco((.84, -.20, .004), .20, .004, aceso('#7c4a4a'), 0)
    def pose(t): pula(T_, t); a = math.sin(t * 11); g.pose((-.42 + .05 * a, .70, .05 * abs(a)), 180, (0, 0, 8 * a), (0, 4 * a, 0), humor='feliz', **danca(t)); u = lin(t, .25, 2.08); b.location = (mix(.15, .74, u), mix(-1.2, -.2, u), 3.1 - 1.9 * u ** 2.1); b.rotation_euler = (t * 7, t * 4, 0); f.pose((.84, -.05, 0), -8, (-22 * suave(t, 1.2, 1.5), 0, 0), 'seco'); so.scale = (mix(.2, 1, u),) * 2 + (1,)
    filma((.10, -6.3, 1.45), (.10, 0, 1.28), 54); return pose


@cena('49', (1.0, 1.05))
def c49_():      # bate no frango
    campo(True, False, False); f = Frango(1.25); b = bola_(1.35); pn = penas(13, 3); K = .37
    def pose(t): g = t - K; e = math.sin(math.pi * lin(g, 0, .18)) if g > 0 else 0; f.pose((0, 0, .10 * math.sin(math.pi * lin(g, .12, .45)) if g > 0 else 0), -4, (16 * e, 0, 0), 'seco' if g < 0 else 'susto', asa=70 * abs(math.sin(g * 16)) * (1 - lin(g, .5, .8)) if g > 0 else 0, esc=(1 + .28 * e, 1, 1 - .30 * e)); b.location = (.10 * (1 - lin(t, 0, K)) - .0, -.13, mix(1.9, .86, lin(t, 0, K) ** 1.3)) if g < 0 else (-.72 * g, -.13 - .2 * g, .86 + 1.5 * g - 2.6 * g * g); b.rotation_euler = (t * 7, -t * 8, 0); pn(g, (0, -.15, .46))
    quadra(.0, .64, 1.46, y=0, d=4.4, dz=.14); return pose


@cena('50', (1.0, 1.08))
def c50_():      # e entra, devagarinho, no meio das pernas
    T_ = campo(faixa=False, humor='susto'); g = Ator(GOLEIRO); b = bola_(.95); caixa((0, 1.5, .003), (2.64, .07, .004), aceso('#ffffff'), 0, 0)
    def pose(t): a = math.sin(t * 11) * (1 - suave(t, .55, .75)); v = suave(t, .72, .95); g.pose((.0, .90, 0), 180, (34 * v, 0, 0), humor='feliz', maoE=mix((-.34, -.10, 1.52 + .10 * a), (-.30, -.10, 1.05), v), poseE='punho', maoD=mix((.34, -.10, 1.52 - .10 * a), (.30, -.10, 1.05), v), poseD='punho', peE=(-.25, 0, 0), peD=(.25, 0, 0), joE=(-.24, -.10, .30), joD=(.24, -.10, .30)); y = -.55 + 2.45 * lin(t, 0, 1.05) ** .9; b.location = (.14 * (1 - lin(t, 0, .6)), y, .128); b.rotation_euler = (y * 7.5, 0, 0)
    quadra(.0, .66, 1.72, y=.9, d=4.8, dz=.10); return pose


@cena('51', (1.0, 1.08))
def c51_():      # o goleiro jura
    campo(faixa=False, humor='normal'); g = Ator(GOLEIRO)
    def pose(t): fa = fala(t, .04, 1.72); s_ = math.sin(t * 9); g.pose((0, -.4, 0), 0, (0, 0, 14 * s_), humor=('susto', {'b': 'aberta' if fa else 'dentes', 'r': .030, 'lagrima': 1}) if t > .6 else ('triste', {'b': 'fala' if fa else 'reta'}), maoD=(.02, -.33, .94), poseD='aberta', eixoD=((-.8, 0, .5), (0, 1, 0)), maoE=(-.34, -.20, 1.36), poseE='aberta', eixoE=((0, 0, 1), (0, -1, 0)))
    quadra(.0, 1.26, 1.66, y=-.4, d=4.6); return pose


@cena('52', (1.0, 1.10))
def c52_():      # foi
    C.ALC[0] = .26; campo(False, False, False);      # sombra curta: a rede não risca a bola
    f = Frango(1.3); b = bola_(1.35); b.location = (-.30, .10, .185); b.rotation_euler = (1.15, .55, .35); G = aceso('#fbf0dc'); pn = [chapa([(0, -.055), (.022, -.01), (.014, .045), (0, .065), (-.014, .045), (-.022, -.01)], .005, n0('#fffaf0', '#c3b4d2'), TR * .6, None, p, r_, canto=0) for p, r_ in (((-.10, -.25, .02), (80, 0, 40)), ((.44, -.20, .02), (80, 0, -60)), ((.30, -.35, .02), (80, 0, 10)))]; pena = chapa([(0, -.055), (.022, -.01), (.014, .045), (0, .065), (-.014, .045), (-.022, -.01)], .005, n0('#fffaf0', '#c3b4d2'), TR * .6, None, canto=0)
    for i in range(-8, 9): contorno_fio([(i * .17, -.45, -.02), (i * .17, -.45, 1.9)], .007, G, None, False)
    for i in range(0, 12): contorno_fio([(-1.4, -.45, i * .17), (1.4, -.45, i * .17)], .007, G, None, False)
    def pose(t): f.pose((.14, .05, 0), -6, (0, 0, 0), 'fecha' if .62 < t < .72 else 'seco'); pena.location = (.30 + .08 * math.sin(t * 5), -.28, 1.15 - .55 * t); pena.rotation_euler = (.2, .9 * math.sin(t * 5), .2)
    quadra(-.04, .54, 1.42, y=0, d=4.2, dz=.14); return pose


@cena('53', (1.0, 1.05))
def c53_():      # o bairro invade o campo
    fundo_campo(); P = [(Ator(TORCIDA[i]), x, y, i) for i, (x, y) in enumerate(((-.78, 1.1), (.80, 1.3), (-.02, 2.2), (-1.0, 2.9), (1.05, 3.1)))]; b = Ator(beto_); cf = confete(46, 2.4, -1.6, 1.6, 5)
    def pose(t):
        cf(t); k, z = corre(t * 2.4); b.pose((.0, 1.2 - 2.1 * t, z + .02), 0, (-6, 0, 0), (8, 0, 0), humor=('feliz', {'b': 'bocao'}), peE=k['peE'], peD=k['peD'], maoE=(-.40, -.16, 1.50), poseE='aberta', maoD=(.40, -.16, 1.50), poseD='aberta')
        for a, x, y, i in P: k, z = corre(t * 2.3 + i * .21); a.pose((x * (1 + .1 * t), y + .7 - 2.0 * t, z + .02), 0, (-6, 0, 0), (8, 0, 0), humor='grito' if i % 2 else 'feliz', peE=k['peE'], peD=k['peD'], maoE=(-.34, -.20, 1.48), poseE='aberta', maoD=(.34, -.20, 1.44), poseD='aberta')
    filma((.0, -5.4, 1.15), (.0, 0, 1.16), 46); return pose


@cena('54', (1.0, 1.10))
def c54_():      # o Beto te abraça chorando
    fundo_campo(); h, b = Ator(heroi_), Ator(beto_); cf = confete(30, 2.0, -1.0, .8, 9)
    def pose(t):
        cf(t); a = mola(t, .05, .38, .08); s_ = 1.2 * math.sin(t * 9); d = mix(.60, .272, a); v = mix(26, 34, a); perto = a > .5; h.pose((-d, -1.12, 0), v, (0, 10 * a, -30 * a), (0, 3 * a + s_, 0), humor='seco' if t < .30 else ('susto', {'p': .1, 'b': 'reta', 'a': (-.16, -.16)}) if t < 1.15 else ('feliz', {'b': 'canto', 'a': (-.16, -.16)}), maoE=mix((-.24, -.26, .84), (-.235, -.12, .66), a), maoD=mix((.24, -.26, .84), (.262, -.40, 1.00), a), **(dict(poseD='aberta', eixoD=((.75, -.2, .55), (-.3, 1, .1)), poseE='relax') if perto else {}))
        b.pose((d, -1.06, 0), -v, (0, -10 * a + 2 * s_, 30 * a), (0, -3 * a + s_, 0), humor=('emocao', {'b': 'bocao' if int(t * 5) % 2 else 'triste', 'a': (-.46, -.46), 's': (.074, .074), 'lagrima': 2 + (int(t * 12) % 4) / 4 if perto else 1}), maoD=mix((.24, -.26, .84), (.235, -.12, .66), a), maoE=mix((-.24, -.26, .84), (-.255, .10, .74), a), **(dict(poseE='relax', poseD='relax') if perto else {}))
    filma((.0, -4.5, 1.42), (.0, -1, 1.22), 62); return pose


@cena('55', (1.0, 1.06))
def c55_():      # pela primeira vez em um mês
    fundo_campo(); h, b = Ator(heroi_), Ator(beto_); f = Frango(.95); cf = confete(40, 2.2, -1.8, .6, 11)
    def pose(t):
        cf(t); z = .26 * abs(math.sin(t * 6.4)); z2 = .26 * abs(math.sin(t * 6.4 + .9)); K = dict(peE=(-.14, .0, .10 if z > .08 else 0), peD=(.14, 0, .14 if z > .08 else 0)); K2 = dict(peE=(-.14, .0, .12 if z2 > .08 else 0), peD=(.14, 0, .08 if z2 > .08 else 0)); h.pose((-.36, -.9, z), 8, (0, 0, 4), (0, 3 * math.sin(t * 6.4), 0), humor=('feliz', {'b': 'dentes'}), **{**FESTA, **K}); b.pose((.42, -.8, z2), -8, (0, 0, -4), (0, -3 * math.sin(t * 6.4), 0), humor=('feliz', {'b': 'bocao', 'lagrima': 1}), **{**FESTA, **K2}); f.pose((-.36, -.86, 1.655 + z + .03 * (z < .04)), 0, (0, 0, 0), 'seco', asa=50 * (z > .12))
    quadra(.03, 1.42, 2.94, y=-.9, d=5.0); return pose


def festa_(T_, h, b, f, t, v=0):
    pula2(T_, t); z = .18 * abs(math.sin(t * 6.4)); h.pose((-.50, -1.25, z), 4, (0, 0, 0), humor=('feliz', {'b': 'dentes'}), **{**FESTA, 'peE': (-.14, 0, .10 * (z > .06)), 'peD': (.14, 0, .12 * (z > .06))}); f.pose((-.50, -1.21, 1.655 + z + .02 * (z < .03)), 0, (0, 0, 0), 'seco', asa=40 * (z > .09)); return z
def aviso(pai=None): n = nada((0, 0, 0), (0, 0, 0), pai); M = aceso('#e5383b'); chapa([(-.045, .30), (.045, .30), (.028, .05), (-.028, .05)], .02, M, TR, n, canto=.008); disco((0, 0, -.03), .042, .02, M, TR, n, (90, 0, 0)); return n


@cena('56', (1.0, 1.06))
def c56_():      # não olha para a sombra
    T_ = sem(campo2()); S_ = Sombra(e=1.02); h = Ator(heroi_); f = Frango(.95); cf = confete(26, 2.2, -1.9, -.4, 13); Lg = Liga(); av = aviso()
    def pose(t):
        cf(t); z = festa_(T_, h, None, f, t); u = suave(t, .84, 1.0); w = mola(t, 1.10, 1.28)
        if t < .9: q = .18 * abs(math.sin(t * 6.4 + 1)); S_.pose(.36, .02 + q, 0, **{**LARGO, 'peE': (-.15, 0, .10 * (q > .06)), 'peD': (.15, 0, .10 * (q > .06))})
        else: S_.pose(.36, .02 + .10 * math.sin(math.pi * lin(t, 1.10, 1.32)), 0, giro=(0, 0, 0), maoE=mix((-.28, -.10, .80), CABE['maoE'], w), maoD=mix((.28, -.10, .80), CABE['maoD'], w), **({k: v for k, v in CABE.items() if k not in ('maoE', 'maoD')} if w > .4 else {}))
        av.location = (.36, .10, 1.86 + .05 * w) if t > 1.10 else (0, 0, -9); av.scale = (max(.01, w),) * 3; Lg.vai(-.46, -1.16, .36)
    quadra(.02, 1.28, 2.92); return pose


@cena('57', (1.0, 1.14))
def c57_():      # devia
    campo2(gente_=False); S_ = Sombra(e=1.22); av = aviso()
    def pose(t): a = math.sin(t * 20); S_.pose(0, -.42 + .03 * abs(a), 0, giro=(0, 0, 0), tomba=(0, 2.5 * a, 0), maoE=(-.50, -.05, 1.40 + .06 * a), poseE='aberta', maoD=(.50, -.05, 1.40 - .06 * a), poseD='aberta'); av.location = (.0, .05, 1.70); av.scale = (1.0 + .12 * a,) * 3
    quadra(.0, 1.22, 2.06, y=.2, d=4.4); return pose


@cena('58', (1.0, 1.05))
def c58_():      # ela já está correndo
    T_ = sem(campo2()); S_ = Sombra(e=1.0); h = Ator(heroi_); f = Frango(.95); cf = confete(26, 2.2, -1.9, -.4, 13); po = [ovo((0, 0, -9), (.10, .01, .07), aceso(ROXO), 0, seg=20) for _ in range(5)]
    def pose(t):
        cf(t); festa_(T_, h, None, f, t); g = max(0, t - .30); k, z = corre(t * 3.4)
        if t < .30: S_.pose(.12 - .05 * lin(t, 0, .3), .02, 90, tomba=(-8 * lin(t, 0, .3), 0, 0), maoE=(-.24, -.24, .96), maoD=(.24, .24, .96), poseE='punho', poseD='punho', peE=(-.09, -.20, .16), peD=(.09, .06, 0))
        else: S_.pose(.07 + .5 * g + 1.9 * g * g, .02 + z, 90, tomba=(22, 0, 0), **k)
        for i, o in enumerate(po): q = g - .07 * i; x = .07 + .5 * max(0, q) + 1.9 * max(0, q) ** 2; o.location = (x - .25, PAR, .07 + .25 * (g - .07 * i)) if 0 < q < .9 and x < 1.1 else (0, 0, -9); o.scale = (max(.05, 1 - .9 * max(0, q)),) * 3
    quadra(.02, 1.28, 2.92); return pose


@cena('59', (1.0, 1.05))
def c59_():      # quem comeu o outro pudim?
    T_ = sem(campo2()); m = Ator(MAE); h = Ator(heroi_); f = Frango(1.0, calda=True); b = Ator(beto_); K = 1.28
    def pose(t):
        pula2(T_, 0 if t > .1 else t, 'susto', f=0); ab = t < 1.24 and int(t * FPS / 2) % 2 == 0; u = mola(t, 0, .18, .3); s_ = treme(t, .012) if t < 1.2 else 0; c = max(0, t - K)
        k, z = corre(t * 2.6); M = dict(humor=('raiva', {'b': 'aberta' if ab else 'dentes', 'eb': 1.5}), maoD=(.34, -.20, 1.46), poseD='punho')
        if c == 0: m.pose((.50 + s_, -.55, abs(s_)), -22, (6, 0, 5 * math.sin(t * 15) * (t < 1.1)), maoE=(-.28, -.42, 1.02), poseE='segura', eixoE=((.3, -.9, .2), (0, 0, 1)), com=lambda n, q: (chinelo_(n, (.34, -.24, 1.66), (0, 14, 0), 1.3), pudim(n, (-.24, -.52, 1.06), .85, 1, (52, 0, 0))), **M); h.pose((-.44, -1.20, 0), 0, (0, 0, 20 * suave(t, .30, .46)), humor=('feliz', {'b': 'dentes'}) if t < .22 else ('susto', {'b': 'ondinha', 'r': .020}), mira=(.030 * suave(t, .3, .46), .004), **({**FESTA} if t < .26 else dict(maoE=(-.30, -.14, .90), maoD=(.30, -.14, .90), poseE='aberta', poseD='aberta'))); f.pose((-.44, -1.16, 1.655), 0, (0, 0, -46 * suave(t, .72, .92)), 'seco')
        else: x = -.44 - .9 * c - 1.6 * c * c; h.pose((x, -1.25, z), -66, (0, 0, 0), (12, 0, 0), humor=('susto', {'b': 'bocao', 'r': .020}), **k); f.pose((x - .05, -1.21, 1.63 + z), -40, (0, 0, 0), 'susto', asa=60 * abs(math.sin(t * 14))); k2, z2 = corre(t * 2.6 + .3); m.pose((.50 - .7 * c - 1.2 * c * c, -.55, z2), -62, (0, 0, 0), (12, 0, 0), maoE=k2['maoE'], poseE='punho', peE=k2['peE'], peD=k2['peD'], com=lambda n, q: chinelo_(n, (.34, -.24, 1.66), (0, 14, 0), 1.3), **M)
    quadra(.02, 1.26, 2.62); return pose
