"""As cenas de "E se a sua sombra fizesse tudo dez segundos antes de você?" (projetos/es003). Cada cena monta o cenário e devolve pose(t).
Tempos em sombra_plano.py · peças em sombra_kit.py · filmar: CENAS=sombra_cenas <python do blender> cinema3d/filmar_seco.py <pasta> <cena> <larg> <amostras> [desenhos]"""
from sombra_kit import *
from sombra_kit import CENAS  # noqa: F401

BOLSOS = {**BOLSO_E, **BOLSO_D}
LARGO = dict(maoE=(-.50, -.05, 1.42), poseE='punho', maoD=(.50, -.05, 1.42), poseD='punho')      # braços bem abertos: na sombra não sobra buraco do lado da cabeça
CAI = dict(maoE=(-.26, -.42, 1.22), poseE='aberta', maoD=(.26, -.42, 1.10), poseD='aberta', peE=(-.085, .22, .22), peD=(.085, .10, .06), pitchE=-40, pitchD=-20)      # de lado, voando de cara
CHAO = dict(maoE=(-.30, -.20, 1.34), poseE='aberta', maoD=(.30, -.30, 1.16), poseD='aberta', peE=(-.085, .05, .02), peD=(.085, -.02, .02), pitchE=-50, pitchD=-50)


def queda(S_, t, x0=-.52, **k):
    """Tropeça, mete a cara no chão com a perna para cima, a perna cai."""
    a = lin(t, 0, .26); b = suave(t, .44, .66); q = math.sin(math.pi * lin(t, .66, .86)) * .05
    if a < 1: return S_.pose(x0 + .16 * a, .05 + .62 * a ** 1.4, 90, tomba=(mix(38, 112, a ** 1.3), 0, 0), giro=(-14, 0, 0), **CAI)
    return S_.pose(x0 + .16 + .10 * b, mix(.67, .285, b ** 1.6) + q, 90, tomba=(mix(112, 89, b ** 1.6), 0, 0), giro=(-10, 0, 0), **{**CHAO, **k})


@cena('01', (1.0, 1.04))
def c01():      # a sombra mergulha de cara; ele, parado
    muro(); S_ = Sombra(e=.98); Lg = Liga(); h = Ator(heroi_, **BOLSOS); ra = raios((.98, .42), .34, .52, (20, 55, 90, 125, 160), .015); po = [ovo((0, 0, -9), (.10, .01, .07), aceso(ROXO), 0, seg=20) for _ in range(4)]
    def pose(t):
        queda(S_, t, -.46); hit = t >= .26; g = t - .26; ra.location.z = .36 if 0 <= g < .25 else -9; ra.scale = (1 + 1.2 * max(0, g),) * 3
        for i, o in enumerate(po): o.location = (1.02 + (i - 1.5) * .22 * (1 + 1.6 * g), PAR, .08 + .16 * g) if 0 <= g < .42 else (0, 0, -9); o.scale = (max(.02, 1 - 2.2 * g),) * 3
        k = suave(t, .50, .74); h.pose((-.34, -1.25, 0), 14, (8 * k, 0, 6 + 26 * k), humor='desconfia' if t < .55 else ('desconfia', {'s': (.030, .086)}), mira=(.020, -.010 - .014 * k)); Lg.vai(-.30, -1.16, -.30 if t < .44 else -.16)
    quadra(.20, 1.16, 2.92); return pose


@cena('02', (1.0, 1.07))
def c02():      # dez segundos antes: ele olha a sombra, olha para você
    muro(); S_ = Sombra(e=.94); Lg = Liga(); h = Ator(heroi_, **BOLSOS); queda(S_, 9, -.86); Lg.vai(-.10, -1.16, -.10); st = [estrelinha(aceso(ROXO), .060) for _ in range(3)]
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
        i, s_, v = espirro(t, K); S_.pose(.26, .02, 90, **corpo_espirro(i, s_, v)); g = t - K
        for o, a, r_ in got: o.location = (.90 + 1.25 * g * r_ * math.cos(R(a)) + .1, PAR, 1.18 + 1.25 * g * r_ * math.sin(R(a)) - .7 * g * g) if 0 < g < .45 else (0, 0, -9)
        k = suave(t, .1, .35); h.pose((-.48, -1.25, 0), 18, (0, 0, 24 * k), humor='desconfia' if t < K + .1 else ('desconfia', {'s': (.06, .09), 'p': .30}), mira=(.022, .004)); Lg.vai(-.46, -1.16, .26)
    quadra(.14, 1.12, 2.84); return pose


@cena('08', (1.0, 1.07))
def c08():      # dez segundos depois, ele espirra igualzinho
    muro(); S_ = Sombra(); Lg = Liga(); S_.pose(.84, .02, 90, maoE=(-.10, -.30, 1.20), maoD=(.225, -.14, .74), poseE='relax'); h = Ator(heroi_); got = [(ovo((0, 0, -9), .018 + .007 * (i % 3), aceso('#dff3ff'), TR * .6, seg=14), -30 + 11 * i, .5 + .5 * ((i * 7) % 5) / 5) for i in range(9)]; K = 1.02
    def pose(t):
        i, s_, v = espirro(t, K); g = t - K; q = corpo_espirro(i, s_, v); b = i * (1 - s_); hu = 'seco' if t < K - .5 else ('aperta', {'b': 'o' if b > .5 else 'ondinha'}) if t < K else 'bocao' if g < .30 else 'desconfia' if g < .8 else 'seco'
        h.pose((-.40, -1.25, 0), mix(44, 10, suave(t, K + .65, K + .9)), humor=hu, **{**q, **(dict(maoD=(.10, -.37, 1.17), poseD='relax') if .62 < g < 1.0 else {})}); Lg.vai(-.36, -1.16, .84)
        for o, a, r_ in got: o.location = (.02 + 1.3 * g * r_ * math.cos(R(a)), -1.55, 1.20 + 1.3 * g * r_ * math.sin(R(a)) - .8 * g * g) if 0 < g < .45 else (0, 0, -9)
    quadra(.08, 1.12, 2.46); return pose


def come(n, c): colher(n, (.06, -.44, 1.245), (-50, 0, -14), .95)
@cena('09', (1.0, 1.05))
def c09():      # no quintal, de colher na boca; a sombra dispara
    quintal(); S_ = Sombra(); Lg = Liga(); h = Ator(heroi_)
    def prato_(f): return lambda n, c: pudim(n, (-.03, -.44, .935), .95, f)
    def pose(t):
        foge = t >= .74; w = max(0, t - .74); k, z = corre(t * 2.9) if foge else ({}, 0)
        if foge: S_.pose(.34 + 3.1 * w * w + .5 * w, .02 + z, 90, tomba=(16, 0, 0), **k)
        else: S_.pose(.34, .02, mix(24, 90, suave(t, .55, .72)), maoE=(-.18, -.40, .88), maoD=(.18, -.40, .88) if t < .5 else (.34, -.16, 1.40), poseD='aberta', giro=(0, 0, 0))
        g = suave(t, .86, 1.02); h.pose((-.34, -1.25, 0), 12, (4, 0, 2 + 30 * g), humor=(masca(t) if t < .86 else ('susto', {'b': 'reta', 'r': .030})), mira=(.030 * g, 0), maoE=(-.17, -.42, .90), poseE='segura', eixoE=((.9, -.4, .1), (.2, 0, 1)), maoD=(.11, -.44, .90) if t < .86 else (.17, -.42, .90), poseD='segura', eixoD=((-.9, -.4, .1), (-.2, 0, 1)), com=prato_(1 if t > .0 else 0)); Lg.vai(-.30, -1.16, min(2.2, .34 + 3.1 * w * w + .5 * w))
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
        h.pose((-.56, -1.25, 0), 10, (0, 0, 4), humor='seco' if t < 1.2 else ('seco', {'p': .52}), maoD=mix(A, (.36, -.12, 1.50), u2), poseD='aberta', eixoD=((.1, 0, 1), (0, -1, 0))); Lg.vai(-.52, -1.16, .02)
        w1 = suave(t, .34, .5); w2 = suave(t, 1.10, 1.26); w3 = mola(t, 1.52, 1.74); hu = ('normal', {'p': .1}) if t < .45 else ('susto', {'b': 'o', 'r': .030}) if t < 1.52 else ('guloso', {'b': 'sorriso', 'e': round(1 + .22 * w3, 2), 'r': .050})
        b.pose((.56, -1.15, 0), -10 - 26 * w1 * (1 - w3), (0, 0, -18 * w1 * (1 - w2) - 40 * w2 * (1 - w3)), humor=hu, mira=(-.022 * w1 * (1 - w3), .010 * w1 * (1 - w2)), maoE=mix((-.235, -.10, .66), (-.10, -.40, 1.06), w3), maoD=mix((.235, -.10, .66), (.10, -.40, 1.08), w3), poseE='punho' if w3 > .3 else 'relax', poseD='punho' if w3 > .3 else 'relax')
    quadra(.0, 1.20, 2.74); return pose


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
        h.pose((-.52, -1.25, 0), 16, (0, 0, 26), humor=('desconfia', {'s': (.05, .08)}), mira=(.022, .012)); Lg.vai(-.48, -1.16, .36)
    quadra(.06, 1.14, 2.58); return pose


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
        h.pose((-.50, -1.25, 0), 16, (0, 0, 24), humor=('desconfia', {'s': (.05, .08)}), mira=(.022, .004)); Lg.vai(-.46, -1.16, .36)
    quadra(.06, 1.14, 2.58); return pose


@cena('19', (1.0, 1.06))
def c19():      # passa a vez: a torta era dele
    quermesse(False); barraca(.0, 1.3, 2.3, '#e0a02f', nome='TORTA NA CARA', lona='#3b4a80'); h = Ator(heroi_, **BOLSO_E); c = Ator(CARECA); K = .56; to = nada((0, 0, -9)); disco((0, 0, 0), .20, .05, n0('#d99a4e'), TR, to, (90, 0, 0)); funde([('ovo', (.13 * math.cos(R(a)), -.05, .13 * math.sin(R(a))), (.085, .06, .085)) for a in range(0, 360, 51)] + [('ovo', (0, -.05, 0), (.14, .07, .14))], n0('#ffffff', '#c3b8d6'), TR, .010, 4, to)
    sp = nada((0, 0, -9)); funde([('ovo', (.15 * math.cos(R(a)), 0, .15 * math.sin(R(a))), (.10, .06, .10 + .03 * (i % 2))) for i, a in enumerate(range(0, 360, 45))] + [('ovo', (0, .0, 0), (.20, .08, .20)), ('cap', (-.10, -.02, -.16), (-.11, -.02, -.32), .040, .026), ('cap', (.08, -.02, -.16), (.09, -.02, -.28), .036, .022)], n0('#ffffff', '#c3b8d6'), TR, .010, 4, sp); gt = [ovo((0, 0, -9), .030 + .012 * (i % 3), n0('#ffffff', '#c3b8d6'), TR * .8, seg=18) for i in range(9)]
    def pose(t):
        v = chega(t, .0, .26); g = t - K; h.pose((mix(.02, -.52, v), -1.3, 0), 18, (0, 0, 10), humor='seco' if t < K + .1 else 'sorri', mira=(.020, 0), maoD=(.40, -.24, 1.02), poseD='aberta', eixoD=((.7, -.5, .3), (0, -.2, 1))); x = mix(1.0, .36, chega(t, .0, .34)); c.pose((x, -1.05, 0), -6, (-16 * chega(g, 0, .08) * (g > 0), 0, 0), (-8 * chega(g, 0, .1) * (g > 0), 0, 0), humor='feliz' if t < .42 else ('susto', {'r': .018}), maoE=(-.34, -.16, 1.30) if g > 0 else (-.24, -.12, .74), poseE='aberta' if g > 0 else 'punho', maoD=(.34, -.16, 1.30) if g > 0 else (.24, -.12, .74), poseD='aberta' if g > 0 else 'punho')
        to.location = (.36, mix(-3.2, -1.36, lin(t, K - .16, K)), mix(1.05, 1.36, lin(t, K - .16, K))) if K - .16 < t < K else (0, 0, -9); sp.location = (.36, -1.34, 1.42) if g >= 0 else (0, 0, -9); sp.scale = (1 + .35 * max(0, 1 - g / .12),) * 3
        for i, o in enumerate(gt): a = R(40 * i); o.location = (.36 + 1.7 * g * math.cos(a), -1.45, 1.42 + 1.7 * g * math.sin(a) - 2.2 * g * g) if 0 < g < .5 else (0, 0, -9)
    quadra(-.03, 1.16, 2.40); return pose


@cena('20', (1.0, 1.06))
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


@cena('21', (1.0, 1.10))
def c21():      # e um frango… vivo
    quermesse(False); n = nada((0, -.4, 0)); caixa((0, .12, .36), (2.4, .8, .72), n0('#c8623a', '#8a3f3a'), TR, .01, n); caixa((0, .12, .74), (2.5, .9, .05), n0('#e0a02f', '#a8702a'), TR, .01, n)
    for x, y, e, r_, i in ((-.50, .05, .98, 8, 0), (.52, .05, .98, -8, 1), (-.27, .36, 1.0, 0, 2), (.28, .36, 1.0, 0, 3), (-.78, .34, .95, 6, 4), (.80, .34, .95, -6, 6)): urso(n, (x, y, .765), (0, 0, r_), e, *CU[i])
    f = Frango(1.06); K = 1.19
    def pose(t): g = t - K; v = mola(t, K + .14, K + .30, .1); pis = 0 <= g < .10 or .36 < g < .44; f.pose((0, -.46, .765), 0, (0, 9 * v, 24 * v), 'fecha' if t < K - .0 and False else ('fecha' if pis else 'seco'), esc=(1, 1, 1 + .05 * math.sin(math.pi * lin(g, 0, .2))))
    quadra(.0, 1.02, 1.18, y=-.5, d=4.4, dz=.16); return pose


@cena('22', (1.0, 1.06))
def c22():      # dorme com o Beto (e com o travesseiro)
    quarto(); b = Ator(beto_, **AR); f = Frango(1.05, touca=True); zz = [(letra('Z', .17 + .04 * i, aceso('#ffffff'), None, (0, 0, -9), (90, 10, 0), TR), i) for i in range(4)]; funde([('ovo', (-.44, .10, .70), (.27, .17, .15)), ('ovo', (-.20, .10, .66), (.24, .19, .14))], cr0('#c8312f', '#8a2226'), TR, .014, 7)
    def pose(t):
        s_ = .5 + .5 * math.sin(t * 5.2); b.pose((.66, .58, .80), 0, (0, 14 + 2 * s_, 0), (0, -88, 0), humor=('dorme', {'b': 'o' if s_ > .5 else 'reta', 'eb': .7}), esc=(1 + .014 * s_, 1, 1)); f.pose((-.60, .08, .62 + .012 * (1 - s_)), 16, (6, 10 - 3 * s_, 0), 'fecha', esc=(1 + .05 * (1 - s_), 1, 1 + .04 * (1 - s_)))
        for q, i in zz: u = (t * .5 + i / 4) % 1; d = i % 2; q.location = ((-.92 if d else -.38) + .07 * math.sin(u * 6 + i), .0, (1.28 if d else 1.42) + .72 * u) if u < .9 else (0, 0, -9); q.scale = (.4 + .7 * u,) * 3
    quadra(-.32, 1.16, 2.02, y=.3, d=5.0, dz=.5); return pose


def botao(muda=False):
    """Painel com botão grandão. Devolve (placa A, placa B, botão)."""
    n = nada((.34, -.30, 0)); caixa((0, 0, .40), (.62, .42, .80), n0('#33415e', '#262a48'), TR, .03, n); disco((0, 0, .82), .25, .06, n0('#c9ced9', '#8d93ad'), TR, n); b = nada((0, 0, .86), (0, 0, 0), n); disco((0, 0, .03), .19, .12, n0('#e5383b', '#9a2233'), TR, b); funde([('ovo', (0, 0, .09), (.185, .185, .060))], n0('#e5383b', '#9a2233'), 0, .012, 4, b); return n, b
def painel(txt, c, cor_='#ffffff', x=.10, z=2.06, w=1.36): n = nada((x, .16, z)); caixa((0, 0, 0), (w, .05, .38), n0(c, escuro(c)), TR, .08, n); letra(txt, .25, aceso(cor_), n, (0, -.030, -.005)); return n


@cena('23', (1.0, 1.05))
def c23():      # se inscreve
    muro(alt=2.75, varal=False); painel('INSCREVER-SE', '#e5383b'); n, bt = botao(); n.location = (.22, -.95, 0); h = Ator(heroi_, **BOLSO_E); S_ = Sombra(e=1.0); Lg = Liga()
    def pose(t): v = mola(t, .10, .32); h.pose((-.44, -1.15, 0), 10, (0, 0, -6 + 4 * v), humor='seco' if t < .9 else 'desconfia', mira=(0, 0) if t < .9 else (.020, 0), maoD=mix((.235, -.10, .66), (.40, -.18, 1.02), v), poseD='aberta', eixoD=((1, -.1, .1), (0, -.2, 1))); S_.pose(.86, .02, -70, maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66)); Lg.vai(-.40, -1.06, .86)
    quadra(.08, 1.22, 2.66); return pose


@cena('24', (1.0, 1.06))
def c24():      # a sombra já apertou
    muro(alt=2.75, varal=False); a = painel('INSCREVER-SE', '#e5383b', x=.28); b = painel('INSCRITO', '#3f4358', x=.28); S_ = Sombra(e=1.06); Lg = Liga(); h = Ator(heroi_); K = .40; BT = [caixa((.66, PAR, .40), (.50, .004, .80), aceso(ROXO), 0, 0), caixa((.66, PAR, .815), (.42, .004, .05), aceso(ROXO), 0, 0)]; dm = disco((.66, PAR, .88), .16, .004, aceso(ROXO), 0, None, (90, 0, 0)); ra = raios((.66, .98), .24, .40, (35, 62, 90, 118, 145), .013); sn = nada((.28, .10, 2.06)); [chapa([(-.014, .30), (.014, .30), (0, .44)], .01, aceso('#fff3c4'), TR * .6, nada((0, 0, 0), (0, q, 0), sn), canto=0) for q in (-70, -50, 50, 70)]
    def pose(t):
        g = t - K; ap = chega(t, K - .12, K) - .5 * suave(t, K + .14, K + .3) + .5 * (1.0 < t < 1.12); up = suave(t, 1.30, 1.55); dm.scale = (1, 1.0 - .55 * (ap > .8), 1); S_.pose(.10, .02, 90 if t < 1.35 else 0, tomba=(14 * ap * (1 - up), 0, 0), maoE=(-.20, -.10, .70), maoD=mix(mix((.10, -.34, 1.34), (.06, -.40, 1.00), ap), (.26, -.08, .70), up), poseD='aberta' if up < .5 else 'punho', **({} if up < .5 else dict(cotD=(.50, .02, .90), cotE=(-.50, .02, .90), maoE=(-.26, -.08, .70), poseE='punho')))
        on = g >= 0; e = 1 + .22 * (mola(g, 0, .2, .5) - chega(g, .06, .24)) if on else 1; a.location.y = -40 if on else .16; a.location.z = -9 if on else 2.06; b.location.z = 2.06 if on else -9; b.scale = (e,) * 3; ra.scale = (1 + 1.1 * max(0, g),) * 3; ra.location.z = .92 if 0 <= g < .24 else -9; sn.location.z = 2.06 if 0 <= g < .5 else -9; sn.scale = (1.5 + .5 * g, 1, 1 + .8 * g)
        h.pose((-.52, -1.2, 0), 16, (0, 0, 22), humor='desconfia' if t < K + .2 else ('desconfia', {'s': (.06, .09), 'p': .26}), mira=(.022, .006), maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66) if t > .35 else (.34, -.20, .96), poseD='aberta' if t < .35 else 'relax'); Lg.vai(-.48, -1.1, .10)
    quadra(.06, 1.24, 2.72); return pose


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
        q = t - K - .40; ra.location.z = .22 if 0 <= q < .25 else -9; ra.scale = (1 + 1.2 * max(0, q),) * 3; h.pose((-.46, -1.28, 0), 12, (0, 0, 22), humor='desconfia' if t < K + .4 else ('desconfia', {'s': (.05, .09), 'p': .24}), mira=(.022, .0), maoD=(.16, -.06, .80), maoE=(-.235, -.10, .66)); Lg.vai(-.46, -1.2, -.1)
    quadra(.10, 1.14, 2.76); return pose


@cena('27', (1.0, 1.05))
def c27():      # vende a bicicleta
    rua_base(False); bb, rd = bici(None, (0, 0, 0), (0, 0, 0), .98); pl = nada((-.02, -.05, .40), (0, 4, 0), bb); caixa((0, 0, 0), (.62, .015, .24), n0('#ffffff', '#c3b8d6'), TR, .006, pl); letra('VENDE-SE', .165, aceso('#c8312f'), pl, (0, -.012, 0)); h = Ator(heroi_, **BOLSOS); m_ = Ator(MOLEQUE); K = .58
    def pose(t):
        g = max(0, t - K); x = .34 + 1.5 * g * g + .25 * g; bb.location = (x, -.75, .01); bb.rotation_euler = (0, -6 * suave(t, K, K + .2), 0); [setattr(q, 'rotation_euler', (0, 5 * (x - .34), 0)) for q in rd]; h.pose((-.40, -1.05, 0), 12, (0, 0, 20), humor='seco', mira=(.012, 0))
        if t < K: m_.pose((mix(1.5, .16, chega(t, .05, .42)), -.72, mix(0, .12, suave(t, .3, .42))), 90, humor='feliz', **PEDAL, **pedala(0)) if t > .05 else m_.pose((2, 0, -9))
        else: m_.pose((x - .18, -.72, .13), 90, tomba=(12, 0, 0), giro=(0, 0, -30), humor='feliz', **PEDAL, **pedala(t * 1.8))
        pl.location.z = .40 if t < K - .05 else -9
    quadra(.06, 1.10, 2.60); return pose


@cena('28', (1.0, 1.05))
def c28():      # a sombra leva um fora
    muro(); S_ = Sombra(e=.96); M = Sombra(COL1, .96); Lg = Liga(); h = Ator(heroi_, **BOLSO_E)
    def pose(t):
        f = suave(t, .02, .18); u = mola(t, .44, .58); v = suave(t, .76, .92); w = chega(t, .74, .96); S_.pose(-.10, .02, 90, tomba=(8 * f * (1 - w), 0, 0), giro=(26 * w, 0, 0), maoE=(-.20, -.06, .68), maoD=mix((.06, -.44, 1.06), (.10, -.26, .66), w), poseD='punho', com=lambda n, c: flor(n, mix((.06, -.47, 1.00), (.10, -.28, .62), w), (0 + 150 * round(w, 1), 0, 0), 1.25))
        M.pose(.84 + .25 * v, .02, -90 if t < .80 else 80, maoE=(-.235, -.10, .66), maoD=mix((.235, -.10, .66), (.08, -.44, 1.26), u) if t < .80 else (.235, -.10, .66), poseD='aberta', eixoD=((0, -.1, 1), (0, -1, 0))); h.pose((-.56, -1.25, 0), 16, (0, 0, 24), humor=('normal', {'p': .3}) if t < .5 else ('desconfia', {'b': 'triste'}), mira=(.022, .0), maoD=(.26, -.30, .98), poseD='punho', com=lambda n, c: flor(n, (.26, -.36, .96), (-10, 10, 0), .95)); Lg.vai(-.52, -1.16, -.10)
    quadra(.10, 1.14, 2.74); return pose


@cena('29', (1.0, 1.05))
def c29():      # nem dá oi
    muro(varal=False); h = Ator(heroi_); m_ = Ator(COL1)
    def pose(t): k, z = anda(t * 1.9, False, .16); u = suave(t, .55, .8); h.pose((-.62 + 1.25 * t, -1.35, z), 76, (4, 0, -6), humor=('seco', {'m': (.020, 0)}), maoE=(-.20, .16, .74), maoD=(.16, .22, .80), poseD='punho', com=lambda n, c: flor(n, (.16, .24, .84), (200, 0, 0), .9), **k); m_.pose((.50, -.45, 0), -24, (6 * u, 0, -6 + 34 * u), humor='feliz' if t < .58 else 'triste', maoE=(-.235, -.10, .66), maoD=mix((.34 + .07 * math.sin(t * 22), -.14, 1.50), (.28, -.12, .96), u), poseD='aberta', eixoD=((.2 * math.sin(t * 22), 0, 1), (0, -1, 0)))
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
        u = suave(t, 1.05, 1.35); b.pose((.66, 1.60, .42 - .03 * u), -14, (6 * u, 0, -6), humor=('feliz' if t < .95 else 'triste'), maoE=(-.235, -.10, .80), maoD=mix((.32 + .05 * math.sin(t * 20), -.10, 1.44), (.26, -.10, .90), u), poseD='aberta', eixoD=((0, 0, 1), (0, -1, 0))); b.no.scale = (.94, .03, .94); f.pose((.33, 1.50, 1.335), 10, (0, 8 * math.sin(t * 2), 0), 'seco'); f.no.scale = (.62, .1, .62)
        h.pose((-.34, .02, .04), 0, (4, 0, 0), humor=('seco', {'p': .58, 'i': -.06, 'b': 'triste' if t > 1.1 else 'reta', 'm': (.020, .0) if .55 < t < 1.1 else (0, -.006)}), maoE=(-.16, -.28, .68), maoD=(.16, -.28, .68))
    quadra(-.02, 1.18, 2.56, y=0, d=5.4); return pose
