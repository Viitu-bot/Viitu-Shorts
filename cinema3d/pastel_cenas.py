"""As cenas do teste "E se o tempo parasse toda vez que você morde um pastel?" (projetos/es001). Cada cena monta o cenário e devolve pose(t).
Tempos: plano em pastel_plano.py (saem do palavras.json)."""
from pastel_motor import *
from traco import _fim, _m

# ---------- gente do bairro ----------
def bibico(n, c):
    funde([('ovo', (0, .10, .04), (.272, .200, .170)), ('ovo', (-.245, .02, .02), (.036, .070, .080)), ('ovo', (.245, .02, .02), (.036, .070, .080))], cel0('#4a2a22', None, .1, False), TR, .012, 5, c); loft([(.140, .292, .282), (.270, .272, .260), (.322, .256, .244)], cel0('#fbf0dc', '#c3b4c8', .1, False), TR, c, quad=2.1); loft([(.150, .2955, .2855), (.196, .2885, .2785)], cel0('#c8312f', '#8a2226', .1, False), 0, c, quad=2.1, topo=False, base=False)


def avental(n, c, cor_='#c8312f', som='#8a2226'):
    J = cel0(cor_, som); loft([(.560, .186, .134), (.640, .186, .134), (.70, .182, .132), (.76, .174, .128), (.84, .174, .126), (.880, .178, .128)], J, TR * .8, n, base=False, topo=False)
    chapa([(-.100, .86), (.100, .86), (.086, 1.030), (-.086, 1.030)], .022, J, TR * .8, n, (0, -.146, 0), canto=.008)
    for s in (-1, 1): tubo([(s * .072, -.134, 1.020), (s * .088, -.108, 1.070), (s * .096, -.040, 1.104)], .012, J, TR * .7, n, n=14, seg=10)


def bone(c1, c2):
    def f(n, c): loft([(.120, .286, .278), (.210, .280, .272), (.290, .225, .218), (.330, .120, .116), (.336, .03, .03)], cel0(c1, c2, .1, False), TR, c, quad=2.0); funde([('ovo', (0, -.300, .128), (.190, .160, .016), (-10, 0, 0))], cel0(c2, None, .1, False), TR, .009, 4, c)
    return f


def longo(hexa):
    """Cabelo comprido, com franja de lado."""
    def f(n, c):
        H = cel0(hexa, None, .1, False); funde([('ovo', (0, .16, -.10), (.270, .150, .300)), ('ovo', (-.246, .06, -.14), (.050, .100, .230)), ('ovo', (.246, .06, -.14), (.050, .100, .230)), ('ovo', (0, .14, .12), (.270, .170, .200))], H, TR, .013, 6, c)
        pe._calota(c, hexa, .050, .026, .100, topo=.320)
    return f


def coque(hexa, oculos=False):
    def f(n, c):
        H = cel0(hexa, None, .1, False); funde([('ovo', (0, .045, .100), (.284, .258, .226)), ('ovo', (0, .15, -.02), (.236, .15, .18))], H, TR, .013, 6, c); ovo((0, .06, .385), (.118, .112, .104), H, TR, c, seg=32); tubo([(.098 * math.cos(R(w)), .06 + .096 * math.sin(R(w)), .318) for w in range(0, 361, 30)], .017, cel0('#c8312f', None, .1, False), TR * .8, c, n=30, seg=10, tampa=False)
        if oculos:
            for s in (-1, 1): tubo([(s * .100 + .088 * math.cos(R(w)), -.292 + .05 * abs(math.cos(R(w))) * (s * math.cos(R(w)) > 0), -.036 + .080 * math.sin(R(w))) for w in range(0, 361, 15)], .0075, tinta('#7a2b2b'), 0, c, n=60, seg=8, tampa=False)
            tubo([(-.016, -.296, -.030), (0, -.300, -.022), (.016, -.296, -.030)], .0065, tinta('#7a2b2b'), 0, c, n=6, seg=8)
    return f


PASTELEIRO = gente(dict(camisa='#fbf0dc', gola='#c8312f', calca='#33415e'), '#4a2a22', None, lambda n, c: (bibico(n, c), avental(n, c)))
MOLEQUE = gente(dict(camisa='#d9792b', gola='#fbf0dc', punho='#fbf0dc', calca='#33415e', tenis='#c8312f'), '#2a1a2e', 'curto')
CARECA = gente(dict(camisa='#3b8c84', gola='#23694c', calca='#6d5470', tenis='#fbf0dc'), '#5b4a48', 'careca')
VIZ1 = gente(dict(camisa='#b04a78', gola='#fbf0dc', calca='#33415e', tenis='#e0a02f'), '#6b3a22', None, longo('#6b3a22'))
VIZ2 = gente(dict(camisa='#e0a02f', gola='#fbf0dc', calca='#7a3b52', tenis='#fbf0dc'), '#8d8fa3', None, coque('#a9a3b8'))
AR = dict(maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66))      # braços soltos


# ---------- feira ----------
class Feira:
    def __init__(s, varal=VARAL, fora=()):
        """Rua da feira com cada coisa solta na mão: pastel no ar, pombo, bola, laranjas, gotas."""
        velho = pe.povo; pe.povo = lambda *a, **k: nada(); pe.NO_AR[0] = False; pe.FRIO[0] = 0; pe.feira(); pe.povo = velho; pe.NO_AR[0] = True; bandeirinhas(0, varal); ob = bpy.context.scene.objects
        perto = lambda p, tp, n='': next((o for o in ob if o.type == tp and o.name.startswith(n) and (o.location - Vector(p)).length < .02), None)
        s.pombo = perto((-1.02, 1.6, 2.10), 'EMPTY'); s.bola = perto((-1.34, .92, .74), 'EMPTY'); s.laranja = [(perto(p, 'MESH', 'ovo'), perto((p[0] + .012, p[1] - .02, p[2] + .064), 'MESH', 'ovo'), Vector(p)) for p in ((.96, .95, .34), (1.10, .90, .62), (.94, .92, .90), (1.16, .95, .16))]
        s.gota = [(perto((x, 1.16, z), 'MESH', 'ovo'), Vector((x, 1.16, z))) for x, z in ((1.02, 1.24), (1.22, 1.32), (1.36, 1.22), (.94, 1.40), (1.32, 1.46), (1.40, 1.36))]
        s.asas = [o for o in s.pombo.children if o.data.name.startswith('funde')][1:]; s.concha = [o for o in ob if o.type == 'MESH' and ((o.name.startswith('disco') and (o.location - Vector((1.13, 1.26, 1.19))).length < .02))]
        caixa((0, 15, 5), (60, .1, 30), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0)      # céu em painel, para azular junto
        for o in list(ob):      # sem a escumadeira solta da versão parada
            if o in s.concha or (o.name.startswith('tubo') and o.type == 'MESH' and o.parent is None and len(o.data.vertices) < 400 and (sum((Vector(c) for c in o.bound_box), Vector()) / 8 - Vector((1.28, 1.375, 1.13))).length < .06): bpy.data.objects.remove(o)
        s.pastel = nada((1.10, 1.20, 1.52)); pastel6(s.pastel, (0, 0, 0), (0, 0, 0), .80, 0, False); s.vend = Ator(PASTELEIRO, True, humor='normal', maoE=(-.42, -.34, 1.12), maoD=(.24, -.24, .92), poseE='segura', com=concha); s.mol = Ator(MOLEQUE, True, humor='normal'); mundo()

    def vivo(s, t, chute=.35):
        """Feira andando: pastel sobe e desce, laranjas quicam, pombo bate asa, moleque chuta."""
        z = abs(math.sin(math.pi * (t * 1.5 + .25))); s.pastel.location = (1.10, 1.20, 1.10 + .55 * z); s.pastel.rotation_euler = (0, R(t * 420), 0); s.vend.pose((1.86, 1.85, -.12), -14, (0, 4 * z, 4), humor='normal', maoE=(-.42, -.34, 1.04 + .10 * round(1 - z, 1)))
        for i, (o, f, p) in enumerate(s.laranja): q = abs(math.sin(math.pi * (t * 1.35 + i * .27))); o.location = (p.x, p.y, .07 + .30 * q); f.location = o.location + Vector((.012, -.02, .064))
        for i, (g, p) in enumerate(s.gota): q = (t * 1.6 + i * .37) % 1; g.location = (p.x, p.y, 1.02 + .42 * 4 * q * (1 - q))
        s.voa(t); b = max(0, t - chute); s.bola.location = (-1.52 + 1.5 * b, .92, .14 + (2.1 * b - 2.0 * b * b if b else 0)); s.bola.rotation_euler = (0, 7 * b, 0); s.mol.pose((-1.86, 1.55, .03), 20, (0, -6, 0), humor='chuta' if t < chute + .2 else 'normal', **CHUTE(max(0, min(1, (t - chute + .20) / .30))))

    def voa(s, t, p=(-1.02, 1.6, 2.10), dx=0, dz=0):
        s.pombo.location = (p[0] + dx, p[1], p[2] + dz + .03 * math.sin(t * 9)); a = 34 * math.sin(2 * math.pi * t * 4)
        for o, k in zip(s.asas, (1, -1)): o.rotation_euler = (R(a * k), 0, 0)

    def parado(s, humor='susto', pastel=True):
        """O instante congelado."""
        s.pastel.location = (1.10, 1.20, 1.60) if pastel else (0, 0, -9); s.pastel.rotation_euler = (0, R(-34), 0); s.vend.pose((1.86, 1.85, -.12), -14, (0, 4, 4), humor=humor); s.mol.pose((-1.86, 1.55, .03), 20, (0, -6, 0), humor=humor, **CHUTE(1)); s.bola.location = (-1.34, .92, .74); s.bola.rotation_euler = (.2, .3, .1); s.pombo.location = (-1.02, 1.6, 2.10)
        for o, f, p in s.laranja: o.location = p; f.location = p + Vector((.012, -.02, .064))
        for g, p in s.gota: g.location = p


def concha(n, c): tubo([(-.42, -.36, 1.12), (-.62, -.52, 1.17)], .012, cel0('#8d8fa3'), TR * .7, n, n=4, seg=10); disco((-.70, -.58, 1.19), .085, .012, cel0('#c9ced9'), TR * .8, n, (60, 0, 20))
def CHUTE(f): return dict(maoE=(-.42, .02, 1.02), poseE='aberta', maoD=(.38, -.02, .74), poseD='aberta', peE=(-.08, .04, 0), peD=mix((.14, .30, .16), (.33, -.36, .34), f), pitchD=mix(-20, 34, f), joD=mix((.13, -.02, .36), (.17, -.26, .46), f))


def gulp(t, a): return 'mastiga' if t < a and int(t * FPS / 2) % 2 else 'mastiga2' if t < a else 'engole' if t < a + .22 else 'desconfia'
def masca(t, n=3): return 'mastiga' if int(t * FPS / n) % 2 else 'mastiga2'


H0 = dict(**BOLSO_E); BOCA = (.222, -.400, 1.005)      # mão com o pastel encostado na boca


@cena('01', (1.0, 1.05))
def c01():      # o tempo já parado: ele colhe o pastel que ficou no ar
    F = Feira(); F.parado(pastel=False); frio(99); h = Ator(heroi_, **H0)
    def pose(t):
        f = mola(t, .42, .72); mao = mix((.545, -.02, 1.345), (.250, -.340, 1.000), f); p = mix((.605, -.025, 1.555), (.200, -.400, 1.185), f)
        h.pose((.50, .72, 0), 10, (0, mix(-4, 3, f), mix(10, 4, f)), humor='desconfia', mira=mix((.006, .012), (.0, -.014), f), maoD=mao, poseD='segura', eixoD=((mix(.35, -.25, f), 0, 1), (0, -1, 0)), pastel=dict(loc=p, rot=(0, mix(-20, -10, f), 0), e=.88, fase=0, papel=False))
    filma((.90, -4.6, 1.30), (.97, 0, 1.30), 57); return pose


@cena('02', (1.0, 1.06))
def c02():      # em cor: o pastel sobe até a boca
    F = Feira(); mundo(); frio(0); h = Ator(heroi_, **H0)
    def pose(t):
        F.vivo(t + .2, .75); f = suave(t, .55, 1.15); m_ = mix((.262, -.322, .900), BOCA, f)
        h.pose((-.12, -1.30, 0), 12, (mix(0, 6, f), 0, 3), humor=('bocao', {'eb': .8 + .25 * lin(t, .85, 1.25)}) if t > .80 else 'desconfia', mira=(-.010, -.012), **seg(m_, mix(-14, -15, f), 1.0, 0))
    filma((-.62, -4.7, 1.34), (.02, -1.3, 1.24), 66); return pose


@cena('03')
def c03():      # nhac: a onda azul sai da boca
    F = Feira(); mundo(); h = Ator(heroi_, **H0); mg = [nada((0, 0, 0)) for _ in range(7)]
    for i, q in enumerate(mg): ovo((0, 0, 0), .010 + .004 * (i % 3), cel0('#ffd27a', '#e39a3a'), TR * .5, q, seg=16)
    def pose(t):
        m_ = (t >= .16); F.vivo(min(t, .16) + 1.8, 1.9) if t < .2 else F.parado('susto'); a = lin(t, .16, .60); frio(onda(t, .16, .40), 0, (.02, -1.62, 1.24)); k = 1 - .05 * math.sin(math.pi * lin(t, .16, .36))
        h.pose((-.12, -1.30, 0), 12, (6 - 3 * m_, 0, 3), esc=(2 - k, 2 - k, k), humor='bocao' if not m_ else 'aperta' if t < .42 else 'mastiga2', mira=(-.010, -.012), **seg(BOCA if t < .42 else (.235, -.385, .955), -15, 1.0, 1 if m_ else 0))
        for i, q in enumerate(mg): w = math.pi * (.94 + 1.12 * i / 6) if i % 2 else math.pi * (.06 - .30 * i / 6); r = .10 + .30 * chega(a, 0, .8); q.location = (-.02 + r * math.cos(w), -1.74, 1.17 + r * math.sin(w) * .6 - .22 * a * a) if m_ else (0, 0, -9)
    filma((-.42, -3.85, 1.38), (.03, -1.3, 1.31), 78); return pose


@cena('04', (1.0, 1.08))
def c04():      # a feira inteira parada; só ele mastiga
    F = Feira(VARAL + [((-3, 1.6, 3.55), (3.2, 1.6, 3.62), .22, 15), ((-3, .6, 2.62), (3.2, .6, 2.50), .16, 17)]); F.parado(); Ator(VIZ2, True).pose((1.02, -.30, 0), -34, (0, 0, 0), humor='susto', maoE=(-.30, -.30, 1.10), poseE='aberta', maoD=(.30, -.10, .70), peE=(-.09, -.16, 0), peD=(.10, .16, .02), pitchD=-14); Ator(CARECA, True).pose((-1.12, .10, 0), 40, (0, 0, -6), humor='grito', maoE=(-.34, -.28, .95), poseE='aberta', maoD=(.36, -.22, 1.05), poseD='aberta', peE=(-.09, .20, .05), peD=(.10, -.24, .05), pitchE=-24)
    for i, (x, z) in enumerate(((.62, .98), (.74, 1.20), (.90, .78))): ovo((x, -.62, z), .062, cel0('#d97f2a'), TR * .9, seg=32)      # laranjas que fugiram da sacola
    mundo(); frio(99); h = Ator(heroi_, **H0)
    def pose(t): g = chega(t, .45, .72); k = chega(t, .95, 1.2); h.pose((-.10, -.70, 0), 6, (0, 0, -22 * g + 40 * k), humor=masca(t), mira=(-.030 * g + .040 * k, .0), **seg((.262, -.322, .90), -16, 1.0, 1))
    filma((-.05, -6.7, 1.55), (.0, 0, 1.30), 56); return pose


@cena('05')
def c05():      # gota de óleo parada no ar, o olho dele chega perto
    F = Feira(); F.parado(); mundo(); frio(99); h = Ator(heroi_, **AR, poseE='relax'); g = nada((0, 0, 0)); ovo((0, 0, 0), .040, cel0('#ffcf4a', '#e39a3a'), TR * .9, g, seg=32); ovo((-.012, -.034, .016), (.011, .005, .013), aceso('#fff6d8'), 0, g, seg=20)
    G2 = [nada((x, y, z)) for x, y, z in ((.80, 1.05, 1.24), (.60, .98, 1.62), (.88, 1.1, 1.56), (.98, 1.0, 1.30))]; [ovo((0, 0, 0), r_, cel0('#ffcf4a', '#e39a3a'), TR * .7, q, seg=24) for q, r_ in zip(G2, (.022, .016, .026, .018))]
    def pose(t):
        f = chega(t, .0, .30); b = lin(t, .70, .76); d = chega(t, .76, 1.1)
        h.pose((mix(-.20, .20, f), 1.0, .04), 50, (0, 0, mix(20, 2, f)), (0, mix(0, 6, f), 0), humor=('desconfia', {'p': .30, 'm': (.036, .004)}) if t > .28 else 'desconfia', maoD=mix((.24, -.30, .96), (.250, -.330, 1.330), chega(t, .42, .70)) if t < .74 else (.262, -.345, 1.345), poseD='segura', eixoD=((.5, -.6, .5), (0, .2, -1)))
        g.location = (.665 + .10 * d, .98, 1.440 + .035 * d); g.scale = (1 + .45 * b * (1 - d), 1, 1 - .28 * b * (1 - d))
    filma((.40, -2.6, 1.45), (.50, .98, 1.38), 84); return pose


@cena('06')
def c06():      # o pombo parado, e a encomenda dele também
    F = Feira(); F.parado(); Ator(CARECA, True).pose((-1.02, 1.05, 0), 6, (0, 0, 8), humor='normal'); mundo(); co = nada((-1.00, 1.05, 1.90)); funde([('ovo', (0, 0, 0), (.030, .030, .036)), ('cap', (0, 0, .02), (0, 0, .075), .020, .006)], cel0('#fbf0dc', '#c9c2dc'), TR * .9, .007, 3, co); mundo(); frio(99); h = Ator(heroi_, **BOLSO_E)
    def pose(t):
        a = suave(t, .25, .45); b = suave(t, .62, .80); h.pose((-.30, .72, 0), -26, (mix(-10, 4, b) * a, 0, -10), humor=masca(t) if t < .8 else 'sorri', mira=mix(mix((-.026, .0), (-.026, .028), a), (-.034, -.004), b), maoD=(.235, -.10, .66))
    filma((-.62, -3.7, 1.62), (-.60, 1.2, 1.56), 55); return pose


@cena('07', (1.0, 1.06))
def c07():      # fofoca parada no meio, ele escuta de perto
    F = Feira(); F.parado(); Ator(VIZ1, True).pose((-.62, .55, 0), 46, (0, 8, 0), humor='fala', maoE=(-.12, -.40, 1.16), poseE='aberta', eixoE=((.2, 0, 1), (1, 0, 0)), maoD=(.10, -.34, .86)); Ator(VIZ2, True).pose((.52, .55, 0), -46, (0, -8, 0), humor='susto', maoD=(.16, -.36, 1.12), poseD='aberta'); mundo(); frio(99); h = Ator(heroi_, **AR)
    def pose(t):
        f = mola(t, .10, .42, .10); g = suave(t, .62, .78); k = suave(t, 1.05, 1.2)
        h.pose((-.05, .10, mix(-1.45, -.20, f)), 0, (0, mix(0, 9, g) - 18 * k, mix(0, 26, g) - 52 * k), humor=masca(t), mira=(.034 * g - .068 * k, .004), maoE=mix((-.235, -.30, .80), (-.330, -.12, 1.36), g if k < .5 else 0), poseE='aberta', eixoE=((0, 0, 1), (1, -.4, 0)))
    filma((-.05, -3.9, 1.38), (-.05, .5, 1.26), 52); return pose


@cena('08')
def c08():      # só ele anda
    F = Feira(); F.parado(); Ator(CARECA, True).pose((-.72, .55, 0), 74, (0, 0, 0), humor='grito', maoE=(-.24, -.30, .90), maoD=(.24, .14, .78), peE=(-.09, .20, .06), peD=(.10, -.24, 0), pitchE=-24); Ator(VIZ1, True).pose((.75, .70, 0), -60, (0, 0, 0), humor='susto', maoE=(-.26, -.20, .98), poseE='aberta', peE=(-.09, -.18, 0), peD=(.10, .14, .03)); mundo(); frio(99); h = Ator(heroi_)
    def pose(t): k, z = anda(t * 1.55 + .1); h.pose((-1.05 + 1.62 * t, -.62, z), 66, (0, 0, -20 + 10 * math.sin(t * 3)), humor=masca(t), mira=(-.012, 0), **k)
    filma((-.02, -5.6, 1.18), (0, 0, 1.12), 58); return pose


@cena('09')
def c09():      # engoliu
    F = Feira(); mundo(); h = Ator(heroi_, **H0)
    def pose(t):
        F.parado() if t < .5 else F.vivo(t); frio(99, onda(t, .46, .30), (.02, -1.62, 1.18)); g = lin(t, .22, .46); h.pose((-.12, -1.30, 0), 12, (-10 * math.sin(math.pi * g), 0, 3), humor=gulp(t, .24) if t < .46 else 'seco', mira=(-.004, 0), **seg((.262, -.340, .860), -15, 1.0, 1))
        r = .012 * math.sin(math.pi * lin(t, .24, .46)); nn.location = (-.126, -1.360 - r, 1.215 - .085 * g) if 0 < g < 1 else (0, 0, -9)
    nn = nada((0, 0, -9)); ovo((0, 0, 0), .026, cel0('#cfc0d0', None, -.3, False), TR * .8, nn, seg=24); filma((-.42, -3.85, 1.38), (.03, -1.3, 1.27), 78); return pose


@cena('10')
def c10():      # volta tudo: a encomenda do pombo chega
    F = Feira(); cr = Ator(CARECA, True); mundo(); co = nada((-1.00, 1.05, 1.90)); funde([('ovo', (0, 0, 0), (.030, .030, .036)), ('cap', (0, 0, .02), (0, 0, .075), .020, .006)], cel0('#fbf0dc', '#c9c2dc'), TR * .9, .007, 3, co); sp = nada((0, 0, -9)); funde([('ovo', (0, 0, 0), (.075, .070, .022)), ('ovo', (.060, -.050, -.018), (.030, .030, .020)), ('ovo', (-.050, -.066, -.020), (.026, .024, .030)), ('cap', (.018, -.080, -.012), (.024, -.112, -.060), .018, .013)], cel0('#fbf0dc', '#c9c2dc'), TR * .8, .008, 3, sp); mundo(); h = Ator(heroi_, **BOLSO_E)
    def pose(t):
        F.vivo(t + .3); F.voa(t, dx=-.10 - 1.5 * t * t, dz=.9 * t * t); frio(99, onda(t, -.10, .30), (-.3, .6, 1.3)); b = t >= .25; z = 1.90 - 3.0 * t * t * 2; n, c = cr.pose((-1.02, 1.05, 0), 6, (0 if t < .55 else -8, 0, 8), humor='normal' if not b else 'aperta' if t < .55 else 'bravo', maoE=(-.235, -.10, .66), maoD=(.235, -.10, .66), esc=(1, 1, 1 - .04 * math.sin(math.pi * lin(t, .25, .45)))); co.location = (-1.00, 1.05, z) if not b else (0, 0, -9)
        sp.location = (-1.00, .985, 1.700) if b else (0, 0, -9); h.pose((-.30, .72, 0), -26, (0, 0, -10), humor='sorri', mira=(-.034, .004), maoD=(.235, -.10, .66))
    filma((-.62, -3.7, 1.62), (-.60, 1.2, 1.56), 55); return pose


# ---------- a regra e o Beto ----------
@cena('11', (1.0, 1.06))
def c11():      # "são cinco mordidas"
    F = Feira(); F.parado('normal', False); mundo(); frio(0)
    def pose(t):
        F.voa(t); a = mola(t, .95, 1.25); f = int(t * FPS / 2) % 2 and (t < .85 or 1.0 < t < 2.1); F.vend.pose((1.66, 1.72, -.10), -4, (0, -5 * a, 3), humor='fala' if f else 'fala2', maoE=mix((-.30, -.30, .92), (-.400, -.34, 1.300), round(a, 2)), poseE='segura' if a < .3 else 'aberta', eixoE=None if a < .3 else ((-.10, 0, 1), (0, -1, 0)), maoD=(.27, -.30, .90), com=None)
        for i, (g, p) in enumerate(F.gota): q = (t * 1.6 + i * .37) % 1; g.location = (1.02 + .075 * i, p.y, 1.02 + (.30 - .035 * i) * 4 * q * (1 - q))
    filma((1.42, -2.2, 1.34), (1.52, 1.6, 1.32), 68); return pose


@cena('12')
def c12():      # "depois, já era": amassa o papel
    F = Feira(); F.parado('normal', False); mundo(); frio(0); pp = nada((0, 0, -9)); rd = random.Random(5); facetas([((0, 0, 0), .070)], cel0('#ffffff', '#a79fc4', .25, False), pp, TR, 2, .16)
    def pose(t):
        F.voa(t + 2); f = t < 1.05 and int(t * FPS / 2) % 2; s = chega(t, .95, 1.15); q = max(0, t - .95); F.vend.pose((1.80, 1.72, -.10), -4, (4, 0, 0), humor=('bravo', {'b': 'fala'}) if f else 'bravo', maoE=(-.10, -.42, 1.02) if t < .95 else (-.24, -.44, 1.04), poseE='punho' if t < .95 else 'aberta', eixoE=((.5, -.2, .8), (0, -1, .1)) if t < .95 else ((-.2, -.7, .5), (0, -.3, 1)), maoD=(.27, -.30, .90), com=None)
        pp.location = (1.66, 1.22, 1.01) if t < .95 else (1.55, 1.18, 1.03 + .5 * q - 4.2 * q * q); pp.rotation_euler = (q * 8, q * 5, 0); pp.scale = (.9 + treme(t, .08),) * 3 if t < .9 else (1, 1, 1)
    filma((1.76, -1.4, 1.36), (1.78, 1.6, 1.22), 80); return pose


def fundo_feira(): F = Feira(); F.vend.pose((1.86, 1.85, -.12), -14, humor='normal'); F.mol.pose((-1.86, 1.55, .03), 20, humor='normal', **CHUTE(0)); F.bola.location = (-1.52, .92, .14); [setattr(o, 'location', (p.x + .1 * i, p.y, .07)) or setattr(f, 'location', (p.x + .1 * i + .012, p.y - .02, .134)) for i, (o, f, p) in enumerate(F.laranja)]; mundo(); frio(0); return F


def segb(p, e=1.0): return p


@cena('13')
def c13():      # o Beto cresce o olho (de verdade)
    F = fundo_feira(); b = Ator(beto_, **AR); h = Ator(heroi_, **H0)
    def pose(t):
        F.voa(t, dx=1.6 * t, dz=.1); e = 1 + .42 * mola(t, 1.02, 1.36, .3); x = mix(1.35, .34, mola(t, .0, .34, .12)); u = suave(t, .55, .75)
        b.pose((x, -1.15, 0), -26 if u else -10, (0, 0, -14 * u), (0, 10 * (1 - lin(t, .1, .4)) * (t < .4), 0), humor=('guloso', {'e': round(e, 2), 'r': round(.036 + .030 * (e - 1) / .42, 3), 'b': 'lingua' if e > 1.05 else 'sorriso', 'p': 0 if e > 1.05 else .16}), mira=(-.016 * u, -.012 * u), maoE=(-.225, -.26, .92), poseE='relax', maoD=(.225, -.26, .92))
        h.pose((-.46, -1.35, 0), 14, (0, 0, 4), humor=gulp(t, .5) if t < .8 else 'seco' if t < 1.3 else 'desconfia', **seg((.262, -.340, .900), -15, 1.0, 1))
    filma((-.10, -5.0, 1.34), (-.03, -1.3, 1.27), 56); return pose


@cena('14')
def c14():      # "me dá a pontinha?"
    F = fundo_feira(); b = Ator(beto_, **AR); h = Ator(heroi_, **H0)
    def pose(t):
        F.voa(t + 1.8, dx=2.6 + 1.2 * t, dz=.3); m_ = mola(t, .25, .55); f = int(t * FPS / 2) % 2 and t < 1.05; k = suave(t, .95, 1.15)
        b.pose((.36, -1.18, 0), -28, (0, 7 + 5 * m_, -14), (0, -3 * m_, 0), humor=('guloso', {'e': 1.18, 'b': 'fala' if f else 'sorriso', 'r': .052}), mira=(-.016, -.012 if t < .5 else -.004), maoE=mix((-.225, -.24, .84), (-.260, -.34, 1.06), m_), poseE='aberta', maoD=(.235, -.10, .66))
        h.pose((-.46, -1.32, 0), 16, (0, 0, 4 + 6 * k), humor='desconfia', mira=(.012 * k, 0), **seg((.262, -.340, .900), -15, 1.0, 1))
    filma((-.30, -4.9, 1.32), (-.06, -1.3, 1.26), 58); return pose


@cena('15')
def c15():      # "depois": vira o pastel para lá, e a ponta some
    F = fundo_feira(); b = Ator(beto_, **AR); h = Ator(heroi_, **H0)
    def pose(t):
        F.voa(t + 3, dx=5); v = mola(t, .04, .26, .1); r = lin(t, .36, .46); s = chega(t, .50, .74)
        h.pose((-.40, -1.42, 0), mix(16, -34, v), (0, 0, mix(4, -4, v)), humor='desconfia', mira=(-.020 * v, 0), **seg((.262, -.340, .900), -15, 1.0, 1, r < 1))
        mb = mix((-.255, -.38, 1.02), (-.300, -.44, 1.100), r) if t < .50 else mix((-.300, -.44, 1.100), (-.235, -.08, .80), s); b.pose((.42, -1.06, 0), -28, (0, 6, -8), humor=('sorri', {'p': .22, 'm': (-.020, -.004)}) if t > .48 else ('guloso', {'e': 1.18, 'r': .05, 'b': 'sorriso'}), maoE=mb, poseE='segura', eixoE=((-.05, -.12, 1), (0, -1, 0)) if r >= 1 else None, maoD=(.235, -.10, .66), com=(lambda n, c: pontinha(n, (mb[0] - .004, mb[1] - .050, mb[2] + .150), (0, 14, 0), .95)) if r >= 1 else None)
    filma((-.36, -4.9, 1.32), (-.12, -1.3, 1.26), 58); return pose


# ---------- sala de aula ----------
def cr0(h, s=None): return cel0(h, s, .16, True)


def carteira(x, y, vira=0, folha=None):
    n = nada((x, y, 0), (0, 0, vira)); caixa((0, 0, .735), (.66, .44, .035), cr0('#d99a4e'), TR, .010, n); caixa((0, -.17, .60), (.60, .025, .24), cr0('#b8773a'), TR, .008, n)
    for s in (-1, 1): tubo([(s * .29, -.16, .72), (s * .29, -.16, .0)], .016, cr0('#4d5a70'), TR * .8, n, n=3, seg=10); tubo([(s * .29, .16, .72), (s * .29, .16, .0)], .016, cr0('#4d5a70'), TR * .8, n, n=3, seg=10)
    caixa((0, .54, .43), (.44, .38, .035), cr0('#b8773a'), TR, .010, n); caixa((0, .76, .80), (.44, .030, .22), cr0('#b8773a'), TR, .010, n)
    for s in (-1, 1): tubo([(s * .19, .76, .88), (s * .19, .74, .0)], .014, cr0('#4d5a70'), TR * .8, n, n=3, seg=10); tubo([(s * .19, .40, .42), (s * .19, .40, .0)], .014, cr0('#4d5a70'), TR * .8, n, n=3, seg=10)
    if folha is not None: prova(n, (folha, -.02, .757), (0, 0, 6 - 20 * folha))
    return n


def prova(pai, loc, rot=(0, 0, 0), e=1.0, nome=None, emp=0):
    """Folha de prova deitada na mesa (emp = 90 deixa em pé, virada para a câmera)."""
    f = nada(loc, rot, pai, e); g = nada((0, 0, 0), (emp, 0, 0), f); caixa((0, 0, 0), (.24, .32, .004), cr0('#ffffff', '#cfc6dc'), TR * .7, 0, g); rd = random.Random(4); L = aceso('#8f95ad')
    for i in range(6): caixa((-.012 - .010 * rd.random(), .072 - .036 * i, .003), (.17 + .02 * rd.random(), .0075, .002), L, 0, 0, g)
    letra(nome or 'PROVA', .036, aceso('#2f4486'), g, (0, .118, .004), (0, 0, 0)); return f


def letra(txt, tam, mat, pai=None, loc=(0, 0, 0), rot=(90, 0, 0), traco=0, grossa=.001):
    """Texto em Anton, como malha."""
    cu = bpy.data.curves.new('letra', 'FONT'); cu.body = txt; cu.size = tam; cu.extrude = grossa; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; F_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', 'Anton.ttf'); cu.font = bpy.data.fonts.load(F_, check_existing=True); o = bpy.data.objects.new('letra', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat); o = bpy.data.objects.new('letra', me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = [R(a) for a in rot]
    if pai: o.parent = pai
    if traco: contorno(o, traco)
    return o


def sala():
    """Sala de aula vista de frente: quadro no fundo, janela, relógio, carteiras."""
    caixa((0, 3.4, 2.9), (9, .1, 5.8), cr0('#e2b767', '#b98645'), 0, 0); caixa((0, 3.34, .55), (9, .06, 1.10), cr0('#2f7f78', '#22605f'), TR, 0); caixa((0, 3.32, 1.12), (9, .08, .05), cr0('#fbf0dc'), TR, .01); caixa((0, 1, -.06), (9, 9, .1), cr0('#a9694a', '#74435a'), 0, 0)
    for i in range(-5, 6): caixa((i * .75, 1, -.008), (.012, 9, .004), aceso('#8c5340'), 0, 0)
    caixa((-.15, 3.30, 2.02), (2.5, .06, 1.24), cr0('#1f5a46', '#17463a'), 0, 0)
    for a, b in (((-.15, 3.28, 2.66), (2.62, .08, .07)), ((-.15, 3.28, 1.38), (2.62, .08, .07)), ((-1.43, 3.28, 2.02), (.07, .08, 1.35)), ((1.13, 3.28, 2.02), (.07, .08, 1.35))): caixa(a, b, cr0('#8a5a34'), TR, .01)
    G = aceso('#e9f2e4'); letra('PROVA', .40, G, None, (-.15, 3.26, 2.34)); letra('2X + 3 = ?', .30, G, None, (-.40, 3.26, 1.92)); letra('SEM COLA', .20, aceso('#f2c14e'), None, (.45, 3.26, 1.58), (90, -4, 0))
    disco((1.75, 3.28, 2.75), .25, .06, cr0('#fbf0dc'), TR, None, (90, 0, 0)); contorno_fio([(1.75, 3.24, 2.75), (1.75, 3.24, 2.92)], .014, tinta(), None, False); contorno_fio([(1.75, 3.24, 2.75), (1.87, 3.24, 2.70)], .014, tinta(), None, False)
    caixa((2.3, 3.30, 1.80), (1.5, .06, 1.2), aceso('#5aa9dd'), TR, 0); [caixa((x, 3.27, 1.80), (.05, .06, 1.3), cr0('#fbf0dc'), TR, .005) for x in (1.55, 2.3)]; caixa((2.3, 3.27, 1.17), (1.6, .10, .07), cr0('#fbf0dc'), TR, .005); caixa((2.3, 3.27, 2.43), (1.6, .10, .07), cr0('#fbf0dc'), TR, .005)
    for i, c_ in enumerate(('#c8312f', '#fbf0dc', '#2f6db0')): chapa([(-.17, -.22), (.17, -.22), (.17, .22), (-.17, .22)], .01, cr0(c_), TR, None, (-2.1 + .06 * i, 3.30, 2.55 - .52 * i), (0, 6 - 6 * i, 0))
    caixa((0, 9, 3), (60, .1, 40), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0); ceu('#4a9ad6', '#4a9ad6', 1.0)


SENTA = dict(peE=(-.115, -.24, .07), peD=(.115, -.24, .07), joE=(-.125, -.27, .56), joD=(.125, -.27, .56))
def lapis(p, rot=(0, 30, 0), e=1.0):
    def f(n, c): q = nada(p, rot, n, e); disco((0, 0, 0), .012, .15, cel0('#e0a02f'), TR * .6, q, seg=12, canto=0); disco((0, 0, -.090), .002, .03, cel0('#f3d9b0'), TR * .5, q, r2=.012, seg=12, canto=0); disco((0, 0, .084), .0125, .02, cel0('#e8697a'), TR * .5, q, seg=12, canto=0)
    return f


PROFA = gente(dict(camisa='#7a4a8c', gola='#fbf0dc', calca='#33415e', longa=True, tenis='#c8312f'), '#3a2430', None, coque('#3a2430', True))
COL1 = gente(dict(camisa='#fbf0dc', gola='#2f6db0', punho='#2f6db0', calca='#2f4486', tenis='#c8312f'), '#7a3b22', None, longo('#7a3b22'))
COL2 = gente(dict(camisa='#fbf0dc', gola='#2f6db0', punho='#2f6db0', calca='#2f4486', tenis='#c8312f'), '#1f1e29', 'curto')
COL3 = gente(dict(camisa='#fbf0dc', gola='#2f6db0', punho='#2f6db0', calca='#2f4486', tenis='#c8312f'), '#c98a3a', None, coque('#c98a3a'))


def aviao(loc, rot, e=1.0):
    n = nada(loc, rot, None, e); m_ = cr0('#ffffff', '#b9aecb')
    for T_ in ([(0, -.20, 0), (.13, .14, .03), (.012, .14, 0)], [(0, -.20, 0), (-.012, .14, 0), (-.13, .14, .03)], [(0, -.20, 0), (.012, .14, 0), (0, .14, -.07)], [(0, -.20, 0), (0, .14, -.07), (-.012, .14, 0)]):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in T_]); _fim('aviao', bm, m_, 0, n, (0, 0, 0), (0, 0, 0), False); contorno_fio(T_, .0045, tinta(), n)
    return n


def turma(humor='susto', beto_i=True, hx=.52):
    """A classe congelada. Devolve o Beto (do mundo)."""
    for x, y, q, k in ((-1.02, 1.55, COL1, dict(humor='aperta', maoE=(-.20, -.10, 1.38), poseE='aberta', maoD=(.10, -.40, .84), poseD='punho')), (0, 1.75, COL2, dict(humor='dorme', maoE=(-.10, -.36, .86), maoD=(.10, -.36, .86))), (1.05, 1.55, COL3, dict(humor=humor, maoE=(-.12, -.40, .86), poseE='punho', maoD=(.30, -.26, 1.30), poseD='aberta'))):
        carteira(x, y, 0, .0); Ator(q, True).pose((x, y + .50, -.07), 0, (14 if q is COL2 else 0, 0, 0), **k, **SENTA)


@cena('16')
def c16():      # segunda mordida, escondida na prova
    sala(); turma('normal'); carteira(0, -.55, 0, 0); mundo(); h = Ator(heroi_, **SENTA)
    def pose(t):
        up = suave(t, .28, .55); mo = t >= .78; o = -26 if t < .16 else 26 if t < .36 else 0; frio(onda(t, .78, .30), 0, (0, -.35, 1.15)); m_ = mix((.262, -.330, .60), (.222, -.400, 1.015), up)
        h.pose((0, -.05, -.07), 0, (mix(0, 5, up) - 5 * mo, 0, o), humor='desconfia' if t < .5 else ('bocao' if not mo else 'aperta' if t < .98 else 'mastiga2'), mira=(o * .001, -.004), maoE=(-.18, -.42, .84), poseE='relax', **seg(m_, -15, .95, 2 if mo else 1, False), esc=(1, 1, 1 - .035 * math.sin(math.pi * lin(t, .78, .98))))
    filma((0, -3.9, 1.42), (0, -.1, 1.16), 66); return pose


@cena('17', (1.0, 1.07))
def c17():      # a prova parada no tempo
    sala(); turma(); carteira(.52, -.35, 0, 0); carteira(-.52, -.35, 0, 0); Ator(beto_, True).pose((-.52, .13, -.07), 0, (12, 0, 6), humor=('aperta', {'b': 'lingua'}), maoE=(-.02, -.42, .86), poseE='punho', maoD=(.16, -.40, .82), com=lapis((-.015, -.46, .90), (10, 24, 0)), **SENTA); Ator(PROFA, True).pose((-1.32, .55, 0), 34, (0, 0, 0), humor='raiva', maoD=(.30, -.34, 1.36), poseD='punho', maoE=(-.25, -.12, .70), com=lambda n, c: tubo([(.30, -.36, 1.36), (.52, -.50, 1.62)], .014, cr0('#d99a4e'), TR * .7, n, n=4, seg=10)); aviao((.30, .55, 2.02), (8, 12, 118), 1.5); mundo(); frio(99); h = Ator(heroi_, **SENTA)
    def pose(t): f = chega(t, .50, .75); h.pose((.52, .13, -.07), 0, (0, 0, mix(0, -24, f)), humor=masca(t), mira=(-.02 * f, .0), maoE=(-.18, -.42, .84), **seg((.262, -.360, .92), -15, .95, 2, False))
    filma((0, -5.4, 1.75), (0, .2, 1.36), 56); return pose


@cena('18')
def c18():      # passeia entre as carteiras
    sala(); turma(); carteira(-.55, -.55, 0, 0); Ator(COL2, True).pose((-.55, -.07, -.07), 0, (10, 0, 0), humor='susto', maoE=(-.12, -.40, .86), poseE='punho', maoD=(.22, -.36, .84), com=lapis((-.115, -.44, .90), (10, 24, 0)), **SENTA); carteira(.62, -.55, 0, 0); Ator(COL1, True).pose((.62, -.07, -.07), 0, (6, 0, 10), humor='triste', maoE=(-.16, -.20, 1.30), poseE='aberta', maoD=(.20, -.38, .84), **SENTA); aviao((-.10, .50, 2.0), (8, 12, 70), 1.4); mundo(); frio(99); h = Ator(heroi_, **BOLSO_E, **BOLSO_D)
    def pose(t): k, z = anda(t * 1.35, False, .14); o = math.sin(t * 4.2); h.pose((-1.02 + .82 * t, .62, z + .02), 62, (0, 6, -34 + 26 * o), humor=masca(t), mira=(.010 * o, -.020), **k)
    filma((0, -4.9, 1.95), (0, .3, 1.22), 58); return pose


@cena('19')
def c19():      # copia tudo do Beto
    sala(); turma(); carteira(-.20, -.55, 0, 0); b = Ator(beto_, True); b.pose((-.20, -.07, -.07), 0, (14, 0, -8), humor=('aperta', {'b': 'lingua'}), maoE=(-.03, -.42, .86), poseE='punho', maoD=(.18, -.40, .82), com=lapis((-.025, -.46, .90), (10, 24, 0)), **SENTA); mundo(); frio(99); h = Ator(heroi_)
    def folhinha(q):
        def f(n, c): prova(n, (-.16, -.44, 1.00), (0, 0, 0), .85, None, 58); lapis((.02 + .05 * q[0], -.50, 1.04 - .05 * q[1]), (20, 34, 0), .9)(n, c)
        return f
    def pose(t):
        f = chega(t, 0, .22); i = int(t * FPS); q = ((i % 3) - 1, (i // 3) % 3); olha = (i // 5) % 2; h.pose((mix(.95, .44, f), -.02, .02), -30, (6 if olha else 14, 0, -20 if olha else 0), (0, -5, 0), humor=masca(t), mira=(-.034, -.014) if olha else (-.01, -.034), maoE=(-.24, -.38, .92), poseE='segura', eixoE=((.5, -.4, .7), (.6, -.6, 0)), maoD=(.05 + .05 * q[0], -.44, 1.02 - .05 * q[1]), poseD='punho', com=folhinha(q))
    filma((.10, -4.0, 1.48), (.06, 0, 1.18), 64); return pose


@cena('20')
def c20():      # zero, zero
    caixa((0, 0, -.03), (3, 3, .05), cr0('#d99a4e'), 0, 0); [caixa((0, y, .0), (3, .008, .004), aceso('#b8773a'), 0, 0) for y in (-.52, -.18, .20, .58)]; a = prova(None, (-.150, .02, .01), (0, 0, 5), 1.12, 'VOCÊ'); b = prova(None, (.150, -.02, .012), (0, 0, -7), 1.12, 'BETO'); V = aceso('#d8262a'); Z = []
    for q, r_ in ((a, 8), (b, -10)):
        z = nada((0, -.03, .02), (0, 0, r_), q); tubo([(.066 * math.cos(R(w)), .092 * math.sin(R(w)), 0) for w in range(80, 451, 15)], [.004] + [.012] * 22 + [.014, .010, .006][:2], V, 0, z, n=80, seg=10); contorno_fio([(-.075, -.118, 0), (.0, -.110, 0), (.080, -.120, 0)], .005, V, z, False); Z.append(z)
    ceu('#d99a4e', '#d99a4e', 1.0)
    def pose(t):
        for z, a_ in zip(Z, (.06, .30)): f = lin(t, a_, a_ + .17); z.scale = (mix(2.4, 1, f),) * 3 if t >= a_ else (0.0001,) * 3
        a.rotation_euler = (0, 0, R(5 + 3 * math.sin(math.pi * lin(t, .20, .40)))); b.rotation_euler = (0, 0, R(-7 - 3 * math.sin(math.pi * lin(t, .45, .65))))
    [z.children[0].__setattr__('scale', (.86,) * 3) for z in Z]; caixa((.02, .33, .02), (.46, .022, .022), cr0('#e0a02f'), TR * .8, .008, None, (0, 0, 12)); caixa((-.16, -.33, .018), (.13, .07, .035), cr0('#e8697a'), TR * .8, .010, None, (0, 0, 20)); filma((0, -.34, 2.0), (0, .03, 0), 72); return pose


@cena('21', (1.0, 1.08))
def c21():      # um tinha copiado do outro
    sala(); turma('normal'); carteira(-.44, -.45, 0, None); carteira(.44, -.45, 0, None); mundo(); frio(0); h = Ator(heroi_, **SENTA); b = Ator(beto_, **SENTA)
    def zero(x):
        def f(n, c): q = prova(n, (x, -.42, .98), (0, 0, 0), .95, None, 74); tubo([(.066 * math.cos(R(w)), .092 * math.sin(R(w)) - .03, .012) for w in range(0, 361, 20)], .012, aceso('#d8262a'), 0, q.children[0], n=60, seg=10, tampa=False)
        return f
    def pose(t):
        f = chega(t, .45, .85); g = chega(t, .70, .85); h.pose((-.44, .03, -.07), 4, (0, 0, mix(0, 40, f)), humor='seco' if t < .4 else 'desconfia', mira=(mix(0, .012, f), -.024 * (t < .4)), maoE=(-.21, -.36, .92), poseE='segura', maoD=(.21, -.36, .92), poseD='segura', com=zero(0))
        b.pose((.44, .03, -.07), -6, (0, 0, mix(-6, -20, g)), humor='normal' if t < .75 else ('amarelo', {'m': (-.022, .004) if t < 1.1 else (.024, .010)}), maoE=(-.21, -.36, .92), poseE='segura', maoD=(.21, -.36, .92), poseD='segura', com=zero(0))
    filma((0, -4.6, 1.46), (0, 0, 1.18), 60); return pose


# ---------- campinho ----------
def bola_(e=1.0, pai=None):
    b = nada((0, 0, 0), (12, 20, 8), pai, e); ovo((0, 0, 0), .135, cr0('#ffffff', '#a79fc4'), TR, b)
    for az, el in ((0, 6), (58, -12), (-58, -8), (28, 58), (-34, 56), (0, -56), (180, 10), (120, 40), (-120, -30)): a_, e_ = R(az), R(el); d = Vector((math.sin(a_) * math.cos(e_), -math.cos(a_) * math.cos(e_), math.sin(e_))); o = ovo(d * .132, (.040, .040, .008), tinta(), 0, b, seg=20); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return b


def luvas(n, c, cor_='#3fae5a', som='#23694c'):
    for q in n.children:
        if q.type == 'EMPTY' and q != c and any(x.name.startswith('ovo') for x in q.children) and abs(q.location.x) > .01 or (q.type == 'EMPTY' and q != c and q.name.startswith('no') and len(q.children) >= 6 and q.location.z > .3):
            q.matrix_local = q.matrix_local @ Matrix.Scale(1.38, 4)
            for o in q.children: o.data.materials[0] = cel0(cor_, som)


TORC = [(dict(camisa='#d9792b', gola='#fbf0dc', calca='#33415e', tenis='#c8312f'), '#2a1a2e', 'curto', None), (dict(camisa='#b04a78', gola='#fbf0dc', calca='#33415e', tenis='#e0a02f'), '#6b3a22', None, longo('#6b3a22')), (dict(camisa='#d9792b', gola='#fbf0dc', calca='#6d5470', tenis='#fbf0dc'), '#5b4a48', 'careca', None), (dict(camisa='#e0a02f', gola='#fbf0dc', calca='#7a3b52', tenis='#fbf0dc'), '#8d8fa3', None, coque('#a9a3b8')), (dict(camisa='#3b8c84', gola='#fbf0dc', calca='#33415e', tenis='#c8312f'), '#c98a3a', 'curto', None)]
TORCIDA = [gente(*q) for q in TORC]; CHUTADOR = gente(dict(camisa='#2f4486', gola='#fbf0dc', punho='#fbf0dc', calca='#fbf0dc', tenis='#1f1e29'), '#c98a3a', 'curto'); PULA = dict(maoE=(-.34, -.10, 1.44), poseE='aberta', maoD=(.34, -.10, 1.44), poseD='aberta')


def campo(gol=True, gente_=True, faixa=True, humor='grito'):
    caixa((0, 4, -.06), (30, 22, .1), cr0('#b9773f', '#7c4a4a'), 0, 0); caixa((0, 16, 8), (60, .1, 40), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0); ceu('#4a9ad6', '#4a9ad6', 1.0)
    for x, w, h, y, c1 in ((-3.6, 1.7, 2.4, 6.4, '#d98f3f'), (-1.9, 1.7, 3.1, 7.0, '#3b8c84'), (-.2, 1.7, 2.6, 6.6, '#c65b45'), (1.5, 1.7, 3.4, 7.2, '#d9a63c'), (3.2, 1.7, 2.7, 6.4, '#5b7fb0'), (-2.8, 1.6, 4.1, 8.4, '#c65b45'), (.6, 1.8, 4.5, 8.8, '#8fb0a0'), (2.6, 1.6, 4.3, 8.6, '#d98f3f')):      # morro de casinhas
        caixa((x, y, h / 2), (w, 1, h), cr0(c1), TR * 1.6, .02); caixa((x, y - .06, h + .05), (w + .12, 1.2, .10), cr0('#8f3b2e'), TR * 1.4, .02); [caixa((x + q, y - .52, h - .62), (.42, .05, .46), cr0('#fbf0dc'), TR * 1.2, .01) or caixa((x + q, y - .56, h - .62), (.33, .05, .37), aceso('#3f7ea6'), 0, 0) for q in (-.42, .42)]
    for x, y, e in ((-1.6, 14, 1.0), (2.2, 14, 1.2)): funde([('ovo', (x - .5 * e, y, 5.9), (.52 * e, .2, .30 * e)), ('ovo', (x, y, 6.1), (.62 * e, .2, .46 * e)), ('ovo', (x + .6 * e, y, 5.95), (.52 * e, .2, .32 * e))], aceso('#fbf0dc'), 0, .05, 5)
    caixa((0, 3.4, .42), (12, .12, .84), cr0('#fbf0dc', '#b9aecb'), TR, .01); caixa((0, 3.36, .20), (12, .14, .40), cr0('#2f6db0'), TR, .01)
    if gol:
        W = cr0('#ffffff', '#b9aecb'); G = aceso('#f3ead8'); X, Hg, Y = 1.32, 1.86, 1.5
        for s in (-1, 1): tubo([(s * X, Y, 0), (s * X, Y, Hg)], .042, W, TR * 1.1, n=4, seg=14)
        tubo([(-X - .02, Y, Hg), (X + .02, Y, Hg)], .042, W, TR * 1.1, n=4, seg=14)
        for i in range(17): x = -X + 2 * X * i / 16; contorno_fio([(x, Y + .02, Hg), (x, Y + .55, Hg - .10), (x, Y + .80, 0)], .006, G, None, False)
        for i in range(1, 10): f = i / 10; contorno_fio([(-X, Y + .55 + .25 * f, (Hg - .10) * (1 - f)), (X, Y + .55 + .25 * f, (Hg - .10) * (1 - f))], .006, G, None, False)
    if faixa:
        caixa((0, 3.30, 2.52), (2.7, .04, .46), cr0('#c8312f'), TR, .01); letra('FINAL DO BAIRRO', .32, aceso('#ffffff'), None, (0, 3.26, 2.52))
        for s in (-1, 1): tubo([(s * 1.40, 3.32, 0), (s * 1.40, 3.32, 2.85)], .030, cr0('#8a5a34'), TR, n=3, seg=12)
    T_ = []
    if gente_:
        for i, x in enumerate((-1.9, -1.05, -.25, .62, 1.5)): a = Ator(TORCIDA[i], True); T_.append((a, x)); a.pose((x, 4.0, .28 + .06 * (i % 2)), 0, (0, 0, 0), humor=humor, **(PULA if i % 2 == 0 else dict(maoE=(-.24, -.14, .80), maoD=(.34, -.10, 1.44), poseD='aberta')))
    return T_


def pula(T_, t):
    for i, (a, x) in enumerate(T_): a.pose((x, 4.0, .28 + .06 * (i % 2) + .16 * abs(math.sin(t * 7 + i * 1.3))), 0, (0, 0, 0), humor='grito', **(PULA if i % 2 == 0 else dict(maoE=(-.24, -.14, .80), maoD=(.34, -.10, 1.44), poseD='aberta')))


GUARDA = dict(maoE=(-.40, -.20, 1.00), poseE='aberta', maoD=(.40, -.20, 1.00), poseD='aberta', peE=(-.20, .02, 0), peD=(.20, .02, 0)); VOO = dict(maoE=(-.20, -.12, 1.56), poseE='aberta', maoD=(.20, -.12, 1.60), poseD='aberta', peE=(-.12, .10, .08), peD=(.14, -.10, -.03), com=luvas)


@cena('22', (1.0, 1.08))
def c22():      # final do bairro
    T_ = campo(); b = bola_(); b.location = (.12, -1.5, .135); ch = Ator(CHUTADOR, True); be = Ator(beto_, True, com=luvas); mundo(); frio(0)
    def pose(t):
        pula(T_, t); q = .10 * math.sin(t * 8); be.pose((q, 1.15, .02 + .05 * abs(math.sin(t * 8))), 0, (0, 0, -8 * math.sin(t * 8)), humor='amarelo' if t > .6 else 'susto', **GUARDA); ch.pose((-.62, -2.5, .015 * math.sin(t * 6)), 158, (0, 0, 0), humor='bravo', maoE=(-.27, .02, .72), poseE='punho', maoD=(.27, .02, .72), poseD='punho')
    filma((.10, -6.9, 1.85), (.0, 1, 1.42), 54); return pose


@cena('23')
def c23():      # pênalti no último minuto: o chute vem na câmera
    caixa((0, 4, -.06), (30, 30, .1), cr0('#b9773f', '#7c4a4a'), 0, 0); caixa((0, 16, 8), (60, .1, 40), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0); ceu('#4a9ad6', '#4a9ad6', 1.0)
    for x, h, c1 in ((-3.4, 2.5, '#d98f3f'), (-1.6, 3.2, '#3b8c84'), (.2, 2.7, '#c65b45'), (2.0, 3.4, '#d9a63c'), (3.8, 2.6, '#5b7fb0')): caixa((x, 7, h / 2), (1.75, 1, h), cr0(c1), TR * 1.6, .02); caixa((x, 6.9, h + .05), (1.9, 1.2, .10), cr0('#8f3b2e'), TR * 1.4, .02); [caixa((x + q, 6.48, h - .62), (.42, .05, .46), aceso('#3f7ea6'), TR * 1.2, .01) for q in (-.42, .42)]
    bandeirinhas(0, [((-3, 3.0, 2.9), (3.2, 3.0, 2.7), .24, 16)]); b = bola_(); po = [nada((0, 0, -9)) for _ in range(5)]; [funde([('ovo', (0, 0, 0), (.11, .06, .07)), ('ovo', (-.10, 0, -.02), (.07, .05, .05)), ('ovo', (.10, 0, -.02), (.08, .05, .05))], cr0('#d9a76a', '#c08a5a'), TR * .8, .012, 4, q) for q in po]; ch = Ator(CHUTADOR)
    def pose(t):
        K = .84; f = lin(t, 0, K)
        if t < K - .16: k, z = anda(t * 2.4, True, .24, .16); ch.pose((-.50 + .34 * f, 2.6 - 2.1 * f, z + .02), 8, (-6, 0, 0), humor='chuta', **k)
        else: a = lin(t, K - .16, K + .10); ch.pose((-.16, .42, .02), 6, (-10, 0, 0), (-10 * a, 0, 0), humor='chuta' if t < K + .1 else 'grito', maoE=(-.42, .10, 1.05), poseE='aberta', maoD=(.44, -.10, .92), poseD='aberta', peE=(-.09, .02, 0), peD=mix((.12, .36, .26), (.12, -.44, .46), a), pitchD=mix(-40, 40, a), joD=mix((.12, -.04, .40), (.12, -.26, .55), a))
        g = max(0, t - K); b.location = (.0 + .28 * g, -.16 - 7.4 * g, .135 + 2.7 * g); b.rotation_euler = (g * 16, g * 6, 0)
        for i, q in enumerate(po): q.location = ((i - 2) * .16 * (1 + 2.2 * g), -.02 - .1 * g, .05 + .10 * g + .05 * (i % 2)) if 0 < g < .42 else (0, 0, -9); q.scale = (max(.01, 1 - 2.2 * g),) * 3
    filma((.10, -4.2, .72), (.02, 0, .92), 50); return pose


@cena('24')
def c24():      # a bola para no ar
    T_ = campo(False, True, False); b = bola_(1.3); mundo(); h = Ator(heroi_, **H0)
    def pose(t):
        K = .42; pula(T_, min(t, K)); frio(onda(t, K, .30), 0, (.35, .3, 1.2)); x = -1.5 + 2.6 * min(t, K); b.location = (x, -.55, 1.22 + .5 * min(t, K)); b.rotation_euler = (0, 9 * min(t, K), .2); w = lin(t, .78, 1.18); k, z = anda(w * .9 + .1) if 0 < w < 1 else ({}, 0); m_ = t >= K; s_ = seg(BOCA if t < K + .2 else (.262, -.340, .900), -15, 1.0, 3 if m_ else 2, False); [k.pop(q, None) for q in ('maoE', 'maoD', 'cotE', 'cotD')]
        h.pose((.62 - .30 * w, .55 - .25 * w, z), mix(0, -24, chega(t, .62, .80)), (0, 0, -16 * chega(t, .62, .80)), humor='bocao' if not m_ else 'aperta' if t < K + .2 else masca(t), mira=(-.030 * chega(t, .62, .80), -.004), **s_, **k)
    filma((.0, -4.9, 1.38), (.0, 0, 1.24), 55); return pose


def gol_parado(T_, bx=-.15):
    b = bola_(1.1); b.location = (bx, .35, 1.16); b.rotation_euler = (.3, .6, .1); return b


@cena('25', (1.0, 1.05))
def c25():      # pulou pro lado errado
    T_ = campo(); gol_parado(T_); be = Ator(beto_, True, **VOO); be.pose((-.23, 1.02, .92), 0, (0, -6, 0), (0, 82, 0), humor='grito'); mundo(); frio(99); h = Ator(heroi_, **BOLSO_E, maoD=(.235, -.10, .66))
    def pose(t):
        w = lin(t, 0, .62); k, z = anda(w * 1.1, False) if w < 1 else ({}, 0); a = chega(t, .78, .95); c_ = chega(t, 1.30, 1.48); h.pose((-1.30 + .72 * w, -.40, z), mix(60, 14, suave(t, .55, .75)), (0, 0, 24 * a - 0 * c_ + 26 * c_), humor=masca(t) if t < 1.55 else 'desconfia', mira=(.034 * max(a, c_), -.004), **k)
    filma((.25, -6.1, 1.42), (.25, 1, 1.18), 54); return pose


@cena('26')
def c26():      # arrasta o Beto um metro para a esquerda
    T_ = campo(); gol_parado(T_); mundo(); be = Ator(beto_, True, **VOO); frio(99); h = Ator(heroi_, **BOLSO_E)
    def pose(t):
        P = [0, .30, .62, .94, 1.0]; n = 0; f = 0
        for i, a in enumerate((.42, .86, 1.30)): f += (chega(t, a, a + .24)) / 3
        x = -.23 - 1.30 * f; be.pose((x, 1.02, .92), 0, (0, -6, 0), (0, 82, 0), humor='grito'); g = lin(t, 0, .34); k, z = anda(t * 2.3, False, .13) if (t < .34 or any(a <= t < a + .26 for a in (.42, .86, 1.30))) else ({}, 0)
        hx = x + 2.06; h.pose((mix(hx + .9, hx, chega(t, 0, .34)), .72, z), mix(-60, -46, g), (0, 0, 10), (0, -8 * (f > 0) * (f < .999), 0), humor=masca(t), mira=(-.020, -.004), maoD=(-.10, -.44, .98) if t > .30 else (.20, -.30, .80), poseD='aberta', eixoD=((0, -.35, 1), (0, -1, 0)), **k)
    filma((.25, -6.1, 1.42), (.25, 1, 1.18), 54); return pose


@cena('27')
def c27():      # engole
    T_ = campo(False, True, False); mundo(); h = Ator(heroi_, **H0); nn = nada((0, 0, -9)); ovo((0, 0, 0), .026, cel0('#cfc0d0', None, -.3, False), TR * .8, nn, seg=24)
    def pose(t):
        pula(T_, max(0, t - .5)); frio(99, onda(t, .48, .30), (.02, -1.62, 1.18)); g = lin(t, .22, .46); h.pose((-.05, -1.30, 0), -12, (-10 * math.sin(math.pi * g), 0, -6), humor=gulp(t, .24) if t < .46 else 'sorri', mira=(-.004, 0), **seg((.262, -.340, .860), -15, 1.0, 3, False))
        r = .012 * math.sin(math.pi * g); nn.location = (-.05, -1.373 - r, 1.215 - .10 * g) if 0 < g < 1 else (0, 0, -9)
    filma((-.05, -3.85, 1.38), (-.02, -1.3, 1.27), 78); return pose


@cena('28')
def c28():      # defende com a cara
    T_ = campo(); b = bola_(1.1); be = Ator(beto_, True, **VOO); mundo(); frio(0); K = .80; R0 = [nada((0, 0, -9), (0, i * 30, 0)) for i in range(12)]
    for i, q in enumerate(R0): chapa([(-.030, .30), (.030, .30), (0, .62 if i % 2 else .50)], .01, aceso('#fff3c4'), TR, q, canto=0)
    def pose(t):
        a = lin(t, 0, K); hit = t >= K; g = max(0, t - K); s_ = 1 - .22 * math.sin(math.pi * lin(t, K, K + .25)); pula(T_, t * (.3 if not hit else 1) + .2); be.pose((-1.33 + .0 * a, 1.02, .92 - (3.2 * max(0, g - .16) ** 2)), 0, (0, -6, 0), (0, 82, 0), humor='susto' if t < .30 else ('grito', {'r': .016}) if not hit else ('aperta', {'b': 'ondinha'}), esc=(1, s_, 1))
        P0, P1 = Vector((-.34, -2.3, 1.34)), Vector((-.02, .66, 1.12)); b.location = P0.lerp(P1, a ** 1.6) if not hit else P1 + Vector((.5 * g, -3.4 * g, 1.6 * g - 2.4 * g * g)) if g > .09 else P1 + Vector((0, .05, 0)); b.scale = (1.1, 1.1, 1.1) if not 0 < g < .1 else (1.3, .8, 1.3); b.rotation_euler = (t * (3 if not hit else 14), .3, .2)
        for i, q in enumerate(R0): q.location = (-.02, .50, 1.12) if 0 <= t - K < .17 else (0, 0, -9); q.scale = (.9 + 3 * g,) * 3
    filma((-.05, -3.9, 1.30), (-.05, 1, 1.14), 78); return pose


CORES_F = ('#c8312f', '#e0a02f', '#2f6db0', '#fbf0dc', '#2f8f63')
def confete(n=46, W=2.6, y0=-1.2, y1=2.2, sem=3):
    rd = random.Random(sem); L = []
    for i in range(n): o = chapa([(-.028, -.018), (.028, -.018), (.028, .018), (-.028, .018)], .004, cr0(CORES_F[i % 5]), TR * .5, None, canto=0); L.append((o, rd.uniform(-W / 2, W / 2), rd.uniform(y0, y1), rd.uniform(0, 3.6), rd.uniform(.5, 1.0), rd.uniform(0, 6)))
    def f(t):
        for o, x, y, z, v, a in L: o.location = (x + .10 * math.sin(t * 3 + a), y, (z - v * t) % 3.6 + .02); o.rotation_euler = (t * 5 * v + a, a, t * 3 + a)
    return f


def ombros(h_ale='tonto'):
    T_ = campo(False, True, True); cf = confete(); c1, c2, c3 = Ator(TORCIDA[0], True), Ator(TORCIDA[2], True), Ator(TORCIDA[1], True); be = Ator(beto_, **SENTA); mundo(); frio(0); st = [nada((0, 0, 0)) for _ in range(4)]
    for q in st: chapa([(.075 * (1 if i % 2 == 0 else .44) * math.sin(math.pi * i / 5), .075 * (1 if i % 2 == 0 else .44) * math.cos(math.pi * i / 5)) for i in range(10)], .02, cel0('#ffd23f', '#e39a2a'), TR * .9, q, canto=0)
    def f(t, humor, giro=(0, 0, 0), estrela=True, **k):
        s_ = .07 * abs(math.sin(t * 7.5)); pula(T_, t); cf(t); U = dict(maoE=(-.20, -.14, 1.46), poseE='aberta', maoD=(.20, -.14, 1.46), poseD='aberta'); c1.pose((-.40, .05, s_), 10, (0, 0, 6), humor='feliz', **U); c2.pose((.42, .05, s_), -10, (0, 0, -6), humor='feliz', **U)
        be.pose((.02, .02, .98 + s_ * 1.3), 0, giro, humor=humor, **{**dict(maoE=(-.36, -.16, 1.32), poseE='aberta', maoD=(.36, -.16, 1.32), poseD='aberta'), **k})
        for i, q in enumerate(st): a = t * 5 + i * math.pi / 2; q.location = (.02 + .40 * math.cos(a), .02 + .34 * math.sin(a), 2.72 + s_ * 1.3 + .03 * math.sin(a * 2)) if estrela else (0, 0, -9); q.rotation_euler = (0, a, 0)
    return f


@cena('29')
def c29():      # vira herói
    f = ombros(); filma((.0, -5.7, 1.35), (.0, 0, 1.52), 50); return lambda t: f(t, 'tonto' if t > .4 else 'grito', (0, 0, 0), t > .4)


@cena('30')
def c30():      # não lembra nem o próprio nome
    f = ombros(); filma((.0, -3.9, 2.20), (.02, 0, 2.28), 68); return lambda t: f(t, ('tonto', {'gira': round(-t * 7, 1)}), (6 * math.sin(t * 5), 12 * math.sin(t * 4), 10 * math.cos(t * 4)))


@cena('31', (1.0, 1.10))
def c31():      # só lembra de uma coisa
    f = ombros(); h = Ator(heroi_, **H0)
    def pose(t):
        v = t >= 1.02; m_ = mola(t, 1.02, 1.26); fa = 1.2 < t < 1.9 and int(t * FPS / 2) % 2; f(t, ('tonto', {'gira': round(-t * 7, 1)}) if not v else ('guloso', {'e': 1.2, 'r': .052, 'b': 'fala' if fa else 'sorriso', 'm': (-.020, -.016)}), (4 * math.sin(t * 5), 10 * math.sin(t * 4), 0) if not v else (14 * m_, 4, -20 * m_), not v, **(dict(maoE=mix((-.36, -.16, 1.32), (-.330, -.40, .98), m_), poseE='aberta') if v else {}))
        h.pose((-.62, -.75, .0), 26, (-10 * m_, 0, 20 * m_), humor='seco', mira=(.012 * m_, .012 * m_), **seg((.262, -.340, .900), -15, 1.0, 3, False))
    filma((-.02, -5.3, 1.66), (-.08, 0, 1.60), 54); return pose


@cena('32')
def c32():      # "depois, Beto"
    T_ = campo(False, True, True); cf = confete(30, 2.2, .3, 2.4, 5); mundo(); frio(0); h = Ator(heroi_, **H0)
    def pose(t): pula(T_, t); cf(t + 1); v = mola(t, .10, .34); h.pose((-.02, -1.30, 0), mix(16, -20, v), (0, 0, mix(8, -6, v) + 5 * math.sin(max(0, t - .45) * 16) * (.45 < t < .85)), humor=('desconfia', {'b': 'fala'}) if .02 < t < .85 and int(t * FPS / 2) % 2 else 'desconfia', mira=(.024 * v, .010), **seg(mix((.262, -.340, .900), (.262, -.300, .820), v), -15, 1.0, 3, False))
    filma((.05, -3.95, 1.38), (.0, -1.3, 1.25), 74); return pose


@cena('33', (1.0, 1.05))
def c33():      # capricha no recheio
    F = Feira(); F.parado('normal', False); [setattr(g, 'location', (0, 0, -9)) for g, _ in F.gota]; mundo(); frio(0); E0 = .98; pa = nada((1.72, 1.12, .81)); inn = nada((0, 0, .17 * E0), (0, 0, 0), pa); pastel6(inn, (0, 0, 0), (0, 0, 0), E0, 0, False); rd = random.Random(2); Q = []
    for i in range(22): o = caixa((0, 0, 0), (.046, .046, .046), cel0('#fff0a6', '#e8c65a') if i % 3 else cel0('#c8312f', '#8a2226'), TR * .7, .010); Q.append((o, .10 + i * .078, rd.uniform(-.09, .09), rd.uniform(-5, 5)))
    qj = nada((0, 0, 0), (0, 0, 0), pa); funde([('ovo', (-.072, 0, 0), (.044, .040, .034)), ('ovo', (0, 0, .012), (.056, .044, .044)), ('ovo', (.070, 0, .002), (.046, .040, .036)), ('cap', (-.082, -.026, -.01), (-.088, -.036, -.085), .017, .011), ('cap', (.038, -.032, -.01), (.042, -.042, -.120), .018, .012)], cel0('#fff0a6', '#e8c65a'), TR * .9, .008, 4, qj)
    def pose(t):
        n = sum(t > a + .20 for _, a, _, _ in Q); g = 1 + .036 * n; gz = 1 + .004 * n; u = 1 + .05 * math.sin(math.pi * ((t * 13) % 1)) * (t < 1.9); inn.scale = (g * u, g * 1.4, gz); inn.location = (0, 0, .17 * E0 * gz); q = chega(t, .8, 1.5); qj.scale = (g * q + .001,) * 3; qj.location = (0, -.02, .335 * E0 * gz + .012); s_ = treme(t, .010) if t > 1.7 else 0; pa.rotation_euler = (0, s_ * 4, 0); pa.location = (1.72 + s_, 1.12, .81)
        for o, a, x, r_ in Q: z = lin(t, a, a + .20); o.location = (1.72 + x + (x * .6) * (1 - z), 1.10, 1.75 - .62 * z ** 2) if 0 < z < 1 else (0, 0, -9); o.rotation_euler = (r_ * z, r_ * z, 0)
        F.vend.pose((1.74, 1.72, .10), 0, (12 if t < 1.7 else 6, 0, 0), humor=('normal', {'m': (0, -.020)}) if t < 1.7 else ('amarelo', {'m': (0, -.014)}), maoE=(-.125 * g - .03, -.52, .86), poseE='segura', eixoE=((.35, -.2, .9), (1, 0, 0)), maoD=(.125 * g + .03, -.52, .86), poseD='segura', eixoD=((-.35, -.2, .9), (-1, 0, 0)), com=None)
    filma((1.70, -1.75, 1.42), (1.73, 1.6, 1.24), 74); return pose


# ---------- cozinha e quarto ----------
MAE = gente(dict(camisa='#b04a78', gola='#fbf0dc', calca='#33415e', tenis='#5b7fb0', tenis2='#fbf0dc'), '#6b3a22', None, lambda n, c: (longo('#6b3a22')(n, c), avental(n, c, '#e0a02f', '#a8702a')))


def prato(loc, rot=(0, 0, 0), r_=.17, c_='#fbf0dc', pai=None): n = nada(loc, rot, pai); disco((0, 0, 0), r_ * .62, .034, cr0(c_), TR * .9, n, r2=r_); disco((0, 0, .018), r_ * .66, .006, cr0(escuro(c_, (.88, .84, .92))), 0, n); return n


@cena('34')
def c34():      # foge da louça
    caixa((0, 3.0, 2.9), (9, .1, 5.8), cr0('#d98f5a', '#a8603f'), 0, 0); caixa((0, 2.93, .95), (9, .06, 1.9), cr0('#7fb8b0', '#4f8a8a'), 0, 0); caixa((0, .5, -.06), (9, 9, .1), cr0('#e8d3b0', '#9a7a8a'), 0, 0)
    for i in range(-8, 9): caixa((i * .30, 2.89, .95), (.012, .02, 1.9), aceso('#5f9c98'), 0, 0)
    for i in range(7): caixa((0, 2.89, .30 * i + .05), (9, .02, .012), aceso('#5f9c98'), 0, 0)
    for i in range(-6, 7):
        for j in range(-6, 6):
            if (i + j) % 2: caixa((i * .5, j * .5 + .4, -.006), (.5, .5, .004), cr0('#c86a4a', '#7c4453'), 0, 0)
    caixa((.72, 2.45, .42), (1.7, .75, .84), cr0('#fbf0dc'), TR, .015); caixa((.72, 2.42, .87), (1.8, .84, .06), cr0('#8d93ad'), TR, .012); [caixa((x, 2.06, .44), (.50, .03, .66), cr0('#e9dcc4'), TR * .8, .01) or ovo((x + .18, 2.03, .60), .022, cr0('#6d5470'), TR * .6, seg=16) for x in (.20, .74, 1.28)]
    caixa((-.95, 2.85, 2.35), (.9, .06, .8), aceso('#5aa9dd'), TR, 0); [caixa(a, b, cr0('#fbf0dc'), TR, .005) for a, b in (((-.95, 2.80, 2.35), (.04, .06, .85)), ((-.95, 2.80, 1.93), (1.0, .10, .07)), ((-.95, 2.80, 2.77), (1.0, .10, .07)))]
    tubo([(1.05, 2.70, .90), (1.05, 2.70, 1.22), (1.05, 2.52, 1.26), (1.05, 2.48, 1.16)], .024, cr0('#c9ced9'), TR * .8, n=20, seg=12); rd = random.Random(3); z = .92
    for i in range(13): prato((.55 + .10 * math.sin(i * .9), 2.35, z + .02), (0, rd.uniform(-5, 5), 0), .17 + .02 * (i % 3), ('#fbf0dc', '#e8a5a0', '#9cc7d8')[i % 3]); z += .062
    disco((.98, 2.32, 1.02), .17, .22, cr0('#6d5470'), TR); tubo([(1.14, 2.32, 1.08), (1.42, 2.24, 1.10)], .020, cr0('#33415e'), TR * .8, n=4, seg=10); disco((.98, 2.32, 1.22), .15, .16, cr0('#c8312f'), TR); disco((.99, 2.32, 1.37), .13, .12, cr0('#e0a02f'), TR); [disco((x, 2.15, .98), .055, .13, cr0(c_), TR * .8) for x, c_ in ((.24, '#5b7fb0'), (.10, '#fbf0dc'))]
    cai = [prato((.98, 2.05, 1.86), (18, 30, 0), .16), prato((1.10, 2.0, 1.45), (-30, -50, 10), .15, '#9cc7d8'), prato((.18, 2.0, 1.92), (40, -20, 0), .15, '#e8a5a0')]; P0 = [q.location.copy() for q in cai]; ma = Ator(MAE, True); mundo(); caixa((0, 9, 3), (60, .1, 40), aceso('#4a9ad6'), 0, 0); h = Ator(heroi_)
    def pose(t):
        K = .66; m_ = t >= K; tt = min(t, K); frio(onda(t, K, .30), 0, (.45, -.3, 1.2)); ma.pose((-.42, 1.45, .02 * abs(math.sin(tt * 14))), 14, (0, 0, 14 + 5 * math.sin(tt * 16)), humor=('raiva', {'b': 'aberta' if int(tt * FPS / 2) % 2 or m_ else 'fala'}), maoE=(-.24, -.16, .84), poseE='punho', maoD=(.50, -.26, 1.08), poseD='punho')
        for q, p_, v in zip(cai, P0, (.1, .25, .05)): q.location = p_ + Vector((0, 0, .5 * (K - tt)))
        if t < K + .30: h.pose((.46, -.25, 0), 10, (4, 0, 4), humor='desconfia' if t < .34 else 'bocao' if not m_ else 'aperta', mira=(-.026, .006) if t < .34 else (0, 0), **BOLSO_E, **seg(mix((.262, -.340, .860), BOCA, suave(t, .26, .52)), -15, 1.0, 4 if m_ else 3, False))
        else: w = lin(t, K + .30, 2.5); k, z_ = anda(w * 2.4, False, .15, .13); [k.__setitem__(q, 26) for q in ('pitchE', 'pitchD')]; h.pose((.46 - 1.62 * w, -.25, z_ + .04), -62, (0, -6, 22 + 26 * math.sin(w * 5)), (0, 5, 0), humor=masca(t), mira=(.012, .004), maoE=(-.20, -.32, 1.12), poseE='relax', eixoE=((0, -.7, -.5), (0, .4, -1)), maoD=(.20, -.32, 1.10), poseD='relax', eixoD=((0, -.7, -.5), (0, .4, -1)), **k)
    filma((-.05, -4.9, 1.55), (.02, 1, 1.24), 56); return pose


def despertador(loc, rot=(0, 0, 0), e=1.0):
    n = nada(loc, rot, None, e); disco((0, 0, 0), .150, .10, cr0('#c8312f', '#8a2226'), TR, n, (90, 0, 0)); disco((0, -.055, 0), .122, .012, cr0('#fbf0dc'), TR * .6, n, (90, 0, 0)); contorno_fio([(0, -.066, 0), (0, -.066, .080)], .008, tinta(), n, False); contorno_fio([(0, -.066, 0), (.050, -.066, -.030)], .009, tinta(), n, False)
    for s in (-1, 1): funde([('ovo', (s * .092, 0, .160), (.070, .055, .048), (0, s * 32, 0))], cr0('#e0a02f'), TR * .9, .008, 3, n); tubo([(s * .080, 0, -.120), (s * .115, 0, -.185)], .016, cr0('#6d5470'), TR * .8, n, n=3, seg=10)
    tubo([(-.030, 0, .200), (0, 0, .245), (.030, 0, .200)], .012, cr0('#6d5470'), TR * .7, n, n=12, seg=10); return n


def chinelo(loc, rot, e=1.0):
    n = nada(loc, rot, None, e); C_ = [(.062 * math.sin(a) * (1 - .22 * math.cos(a)) , .15 * math.cos(a)) for a in (2 * math.pi * i / 30 for i in range(30))]; chapa(C_, .030, cr0('#2f6db0', '#22497c'), TR, n, (0, 0, 0), canto=.004); chapa([(x * .90, z * .94) for x, z in C_], .008, cr0('#fbf0dc'), 0, n, (0, -.009, 0), canto=0)
    for s in (-1, 1): tubo([(0, -.016, .085), (s * .034, -.052, .050), (s * .058, -.014, -.020)], .011, cr0('#e0a02f'), TR * .8, n, n=14, seg=10)
    return n


def quarto():
    caixa((0, 2.2, 2.9), (9, .1, 5.8), cr0('#6f8fb8', '#4a628c'), 0, 0); caixa((0, .5, -.06), (9, 9, .1), cr0('#a9694a', '#74435a'), 0, 0); caixa((0, 2.14, .10), (9, .06, .20), cr0('#fbf0dc'), TR, .01)
    caixa((-.55, 2.10, 2.05), (1.0, .06, 1.1), aceso('#f2b469'), TR, 0); disco((-.40, 2.06, 1.80), .22, .02, aceso('#ffe3a0'), 0, None, (90, 0, 0)); [caixa(a, b, cr0('#fbf0dc'), TR, .005) for a, b in (((-.55, 2.04, 2.05), (.045, .06, 1.15)), ((-.55, 2.04, 1.48), (1.1, .12, .07)), ((-.55, 2.04, 2.62), (1.1, .12, .07)))]
    chapa([(-.30, -.40), (.30, -.40), (.30, .40), (-.30, .40)], .01, cr0('#e0a02f'), TR, None, (.72, 2.12, 2.15), (0, 4, 0)); b = bola_(1.25); b.location = (.72, 2.05, 2.18); b.scale = (1.25, .1, 1.25)
    caixa((0, .60, .20), (2.5, 1.15, .24), cr0('#8a5a34'), TR, .02); caixa((0, .60, .40), (2.42, 1.10, .22), cr0('#fbf0dc', '#c3b8d6'), TR, .06); caixa((-1.27, .60, .55), (.09, 1.2, 1.05), cr0('#8a5a34'), TR, .03)
    funde([('ovo', (-.80, .46, .60), (.36, .34, .115)), ('ovo', (-.86, .60, .60), (.30, .30, .12))], cr0('#ffffff', '#b9aecb'), TR, .016, 6)
    funde([('ovo', (.45, .52, .58), (.80, .46, .20)), ('ovo', (.05, .50, .60), (.44, .42, .19)), ('ovo', (1.0, .52, .54), (.30, .44, .16)), ('ovo', (.75, .40, .68), (.26, .24, .14))], cr0('#c8312f', '#8a2226'), TR, .018, 8)


DEITA = dict(maoE=(-.12, -.36, 1.02), poseE='nada', maoD=(.12, -.36, 1.10), poseD='nada')


@cena('35', (1.0, 1.10))
def c35():      # a quinta, num cochilo: o chinelo da mãe parado no ar
    quarto(); despertador((-.18, .10, 1.62), (0, 16, 0), 1.15); chinelo((.36, -.10, 1.44), (0, -58, 0), 1.5); [contorno_fio([(.60 + .05 * i, -.10, 1.32 + .09 * i), (.80 + .05 * i, -.10, 1.22 + .09 * i)], .009, aceso('#fbf0dc'), None, False) for i in range(3)]; Ator(MAE, True).pose((.90, 1.35, 0), -34, (0, 0, -10), humor='raiva', maoE=(-.44, -.26, 1.10), poseE='aberta', maoD=(.25, -.10, .74), poseD='punho'); mundo(); frio(99); h = Ator(heroi_, **AR)
    def pose(t): s_ = 1 + .012 * math.sin(t * 3.2); h.pose((.63, .34, .76), 0, (0, 16, 0), (0, -88, 0), humor=('dorme', {'b': 'mastiga' if int(t * FPS / 4) % 2 else 'mastiga2'}), esc=(s_, 1, 1), maoE=(-.10, -.20, .80), maoD=(.10, -.20, .80)); Z(t)
    zz = [letra('Z', .20 + .05 * i, cel0('#ffffff', None, -.9, False), None, (0, 0, -9), (90, 10, 0), TR) for i in range(3)]
    def Z(t):
        for i, q in enumerate(zz): u = (t * .55 + i / 3) % 1; q.location = (-.86 + .10 * math.sin(u * 6 + i) - .10 * u, .0, 1.12 + .80 * u) if u < .92 else (0, 0, -9); q.scale = (.4 + .8 * u,) * 3
    filma((-.34, -4.9, 1.75), (-.32, .6, 1.14), 55); return pose


@cena('36', (1.0, 1.08))
def c36():      # mastigando bem devagar
    quarto(); chinelo((-.10, .02, 1.12), (0, -58, 0), 1.25); mundo(); frio(99); h = Ator(heroi_, **AR); mg = [ovo((x, .02, z), .012, cel0('#ffd27a', '#e39a3a'), TR * .5, seg=14) for x, z in ((-.62, .57), (-.56, .555), (-.67, .55))]
    def pose(t): i = int(t / .42) % 2; ab = .30 < t % 1.6 < .0; h.pose((.63, .30, .76), 0, (0, 26 + 2 * math.sin(t * 2.4), 0), (0, -88, 0), humor=('dorme', {'b': 'mastiga' if i else 'mastiga2', 's': (.030 + .006 * i, .034)}), maoE=(-.10, -.20, .80), maoD=(.10, -.20, .80))
    filma((-.60, -2.7, 1.16), (-.55, .3, .86), 66); return pose


# ---------- a rua, o caminhão de mudança e a sala ----------
MOTOR = lambda bigode=False: gente(dict(camisa='#5b7fb0', gola='#fbf0dc', calca='#6d5470', tenis='#33415e'), '#3a2430', None, lambda n, c: (funde([('ovo', (0, .10, .02), (.276, .200, .180)), ('ovo', (-.247, .02, .0), (.036, .070, .090)), ('ovo', (.247, .02, .0), (.036, .070, .090))], cel0('#3a2430', None, .1, False), TR, .012, 5, c), bone('#2f8f63', '#23694c')(n, c), bigode and bigodao(c)))


def _rosto(c, pts, d=.300): return [(x, -math.sqrt(max(.0001, 1 - (x / .296) ** 2 - ((z + .01) / .300) ** 2)) * d, z) for x, z in pts]
def bigodao(c, ate=1.0):
    """Bigode de caneta, enrolado nas pontas. ate = quanto já foi desenhado (0 a 1)."""
    K = tinta('#15131f')
    for s, a, b in ((-1, 0, .5), (1, .5, 1)):
        f = lin(ate, a, b)
        if f <= 0: continue
        P = [(s * .006, -.118), (s * .040, -.106), (s * .080, -.122), (s * .122, -.120), (s * .150, -.092), (s * .142, -.066), (s * .120, -.068), (s * .118, -.086)]; k = max(2, round(len(P) * f)); contorno_fio(_rosto(c, P[:k], .304), .0125, K, c, False)


def papelao(loc, tam=(.46, .40, .36), rot=(0, 0, 0), txt=None, pai=None):
    n = nada(loc, rot, pai); caixa((0, 0, tam[2] / 2), tam, cr0('#cf9355', '#9a6238'), TR, .012, n); caixa((0, 0, tam[2] / 2), (.075, tam[1] + .006, tam[2] + .006), cr0('#ecd6a4', '#c4a070'), 0, .004, n)
    if txt: caixa((0, -tam[1] / 2 - .004, tam[2] * .46), (.030 + .088 * len(txt) * .62 + .03, .006, .13), cr0('#fbf0dc'), TR * .6, .004, n); letra(txt, .115, aceso('#33415e'), n, (0, -tam[1] / 2 - .010, tam[2] * .46))
    return n


def sofa_(loc, rot=(0, 0, 0), e=1.0, pai=None):
    n = nada(loc, rot, pai, e); A, B = cr0('#c8312f', '#8a2226'), cr0('#dd5548', '#a02c2c'); caixa((0, .02, .24), (1.36, .62, .24), A, TR, .05, n); caixa((0, .30, .50), (1.36, .20, .64), A, TR, .08, n)
    for s in (-1, 1): caixa((s * .68, -.0, .36), (.19, .66, .50), A, TR, .08, n); caixa((s * .295, -.05, .41), (.57, .56, .15), B, TR, .05, n); caixa((s * .295, .19, .62), (.56, .13, .40), B, TR, .055, n); [disco((s * .60, y, .06), .035, .12, cr0('#6b3a22'), TR * .8, n) for y in (-.22, .28)]
    return n


def geladeira(loc, rot=(0, 0, 0), pai=None): n = nada(loc, rot, pai); caixa((0, 0, .62), (.52, .48, 1.24), cr0('#eef1f0', '#aab4c8'), TR, .04, n); caixa((0, -.243, .84), (.50, .012, .012), tinta(), 0, 0, n); [tubo([(-.19, -.262, z), (-.19, -.262, z + .16)], .014, cr0('#8d93ad'), TR * .7, n, n=3, seg=10) for z in (.60, .90)]; caixa((.10, -.246, 1.02), (.07, .01, .07), cr0('#e0a02f'), TR * .6, 0, n); return n
def abajur(loc, rot=(0, 0, 0), pai=None, e=1.0): n = nada(loc, rot, pai, e); disco((0, 0, .02), .13, .04, cr0('#6b3a22'), TR, n); tubo([(0, 0, .04), (0, 0, .95)], .018, cr0('#6b3a22'), TR * .8, n, n=4, seg=10); disco((0, 0, 1.06), .24, .30, cr0('#e0a02f', '#b8773a'), TR, n, r2=.13); return n
def vaso(loc, e=1.0, pai=None):
    n = nada(loc, (0, 0, 0), pai, e); disco((0, 0, .12), .10, .24, cr0('#b8573a', '#8a3a30'), TR, n, r2=.14)
    for a, h in ((-38, .40), (-14, .52), (12, .50), (36, .42), (0, .34)): q = nada((0, 0, .22), (0, a, 0), n); chapa([(0, 0), (-.055, h * .45), (0, h), (.055, h * .45)], .02, cr0('#2f8f63', '#23694c'), TR * .8, q, canto=0)
    return n
def retrato(loc, rot=(0, 0, 0), pai=None):
    """Os dois num quadro."""
    n = nada(loc, rot, pai); caixa((0, 0, 0), (.62, .05, .50), cr0('#e0a02f', '#b8773a'), TR, .015, n); caixa((0, -.027, 0), (.52, .01, .40), aceso('#7fc0dc'), TR * .6, 0, n)
    for x, c_, b_ in ((-.115, '#33313f', 0), (.115, '#d9792b', 1)):
        chapa([(x - .085, -.198), (x + .085, -.198), (x + .062, -.095), (x - .062, -.095)], .012, aceso(c_), TR * .5, n, (0, -.034, 0), canto=0); disco((x, -.040, -.015), .085, .012, aceso(PELE_B), TR * .6, n, (90, 0, 0))
        if b_: funde([('ovo', (x + .030 * i, -.046, .058 + .014 * (1 - abs(i) / 2)), (.034, .012, .032)) for i in (-2.4, -1.2, 0, 1.2, 2.4)], aceso('#2b2a3a'), TR * .6, .007, 2, n)
        [disco((x + q, -.048, -.012), .010, .006, tinta(), 0, n, (90, 0, 0), seg=14) for q in (-.028, .028)]; contorno_fio([(x - .026, -.048, -.046), (x, -.048, -.056), (x + .026, -.048, -.046)], .0045, tinta(), n, False)
    return n


def tele(loc, rot=(0, 0, 0), pai=None): n = nada(loc, rot, pai); caixa((0, 0, .22), (.58, .36, .42), cr0('#8a5a34', '#5b3a2a'), TR, .04, n); caixa((-.06, -.182, .23), (.38, .02, .30), cr0('#7fb8b0', '#4f8a8a'), TR * .8, .03, n); [disco((.20, -.19, z), .030, .02, cr0('#e0a02f'), TR * .7, n, (90, 0, 0), seg=20) for z in (.30, .20)]; [tubo([(0, 0, .43), (s * .20, 0, .74)], .009, cr0('#33415e'), TR * .6, n, n=3, seg=8) for s in (-1, 1)]; return n


def rua_base(aluga=True):
    caixa((0, 4, -.16), (30, 26, .1), cr0('#6f6a86', '#4d4668'), 0, 0); caixa((0, 1.9, -.06), (30, 2.2, .14), cr0('#cdbfae', '#8f7f98'), TR, .02); [caixa((i * .7, 1.9, .012), (.014, 2.2, .003), aceso('#a99a9c'), 0, 0) for i in range(-6, 7)]
    caixa((0, 16, 8), (60, .1, 40), cel0('#4a9ad6', '#4a9ad6', .16, False), 0, 0); ceu('#4a9ad6', '#4a9ad6', 1.0)
    # casa do Beto
    caixa((-1.55, 4.1, 1.45), (2.9, 2.4, 2.9), cr0('#e0a83c', '#b07a35'), TR, .02); caixa((-1.55, 3.95, 2.98), (3.2, 2.9, .16), cr0('#8f3b2e', '#6b2c34'), TR, .03); caixa((-1.55, 2.88, .28), (2.9, .06, .56), cr0('#c8623a', '#96473a'), TR, .01)
    caixa((-.66, 2.88, 1.00), (.86, .06, 2.02), cr0('#fbf0dc'), TR, .012); caixa((-.66, 2.86, .98), (.70, .06, 1.90), cr0('#33284a', '#33284a'), TR, .01); caixa((-1.00, 2.52, .98), (.05, .66, 1.88), cr0('#2f8f63', '#23694c'), TR, .01, None, (0, 0, 12)); caixa((-.66, 2.72, .05), (1.0, .40, .10), cr0('#d9cbb8', '#a08fa3'), TR, .02)
    caixa((-1.95, 2.88, 1.55), (.96, .06, .90), cr0('#fbf0dc'), TR, .012); caixa((-1.95, 2.86, 1.55), (.80, .06, .74), aceso('#3f7ea6'), TR, 0); caixa((-1.95, 2.83, 1.55), (.05, .06, .78), cr0('#fbf0dc'), TR, .004)
    if aluga: caixa((-.66, 2.84, 2.36), (.96, .04, .34), cr0('#fbf0dc'), TR, .01, None, (0, -4, 0)); letra('ALUGA-SE', .23, aceso('#c8312f'), None, (-.66, 2.81, 2.36), (90, 4, 0))
    for x, h, c1 in ((1.3, 3.0, '#3b8c84'), (3.1, 3.5, '#c65b45'), (-3.9, 3.3, '#5b7fb0')): caixa((x, 7.2, h / 2), (1.8, 1, h), cr0(c1), TR * 1.4, .02); caixa((x, 7.1, h + .05), (1.95, 1.2, .10), cr0('#8f3b2e'), TR * 1.3, .02); [caixa((x + q, 6.68, h - .66), (.42, .05, .46), aceso('#3f7ea6'), TR * 1.1, .01) for q in (-.42, .42)]
    for x, y, z, e in ((-1.7, 14, 5.6, 1.0), (1.9, 14, 6.6, 1.2)): funde([('ovo', (x - .5 * e, y, z - .1), (.52 * e, .2, .30 * e)), ('ovo', (x, y, z + .1), (.62 * e, .2, .46 * e)), ('ovo', (x + .6 * e, y, z - .05), (.52 * e, .2, .32 * e))], aceso('#fbf0dc'), 0, .05, 5)


def caminhao(cheio=True, x=1.02, y0=.95, sofa=True):
    """Caminhão-baú visto por trás, aberto."""
    n = nada((x, y0, -.10)); L, W_, Z0, Hc = 3.0, 1.46, .62, 1.72; A = cr0('#f0e3c8', '#b8a5b4'); V = cr0('#2f6db0', '#22497c')
    caixa((0, L / 2, Z0 - .06), (W_, L, .14), cr0('#33415e', '#262a48'), TR, .02, n)
    for s in (-1, 1): caixa((s * (W_ / 2 - .03), L / 2, Z0 + Hc / 2), (.06, L, Hc), A, TR, .012, n); caixa((s * (W_ / 2 - .058), L / 2, Z0 + Hc / 2), (.006, L - .02, Hc - .06), cr0('#5b5478', '#4a4468'), 0, 0, n)
    caixa((0, L / 2, Z0 + Hc + .02), (W_ + .02, L + .02, .07), A, TR, .012, n); caixa((0, L - .06, Z0 + Hc / 2), (W_ - .1, .05, Hc), cr0('#474066', '#3c3558'), 0, 0, n); caixa((0, L / 2, Z0 + .012), (W_ - .1, L - .04, .014), cr0('#8a5a3c', '#5b3a40'), 0, 0, n)
    caixa((0, -.02, Z0 + Hc + .13), (W_ * .82, .05, .22), V, TR, .01, n); letra('MUDANÇAS', .165, aceso('#ffffff'), n, (0, -.05, Z0 + Hc + .13))
    for s in (-1, 1):      # portas abertas para os lados
        d = nada((s * W_ / 2, 0, 0), (0, 0, 24 if s > 0 else -86), n); caixa((s * .36, -.02, Z0 + Hc / 2), (.70, .045, Hc), A, TR, .012, d); caixa((s * .36, -.05, Z0 + .52), (.70, .012, .16), V, TR * .6, 0, d); caixa((s * .60, -.055, Z0 + .92), (.030, .02, .34), cr0('#6d6a86'), TR * .6, .004, d)
        disco((s * .56, .60, .30), .30, .20, cr0('#2b2a3a', '#201e30'), TR, n, (0, 90, 0)); caixa((s * .60, -.03, Z0 - .06), (.16, .05, .09), aceso('#e5483d'), TR * .8, .01, n)
    caixa((0, -.05, .40), (W_, .06, .09), cr0('#8d93ad'), TR, .01, n); caixa((0, -.09, .40), (.36, .02, .11), cr0('#fbf0dc'), TR * .6, .004, n); letra('BTO-0005', .072, tinta(), n, (0, -.104, .40))
    if cheio: Z = Z0 + .02; geladeira((-.42, .62, Z), (0, 0, 4), n); papelao((.40, .95, Z), (.60, .5, .46), (0, 0, -4), None, n); papelao((.38, .92, Z + .46), (.50, .44, .38), (0, 0, 6), 'BETO', n); papelao((.36, .95, Z + .84), (.40, .40, .30), (0, 0, -8), None, n); abajur((-.02, 1.1, Z), (0, 6, 0), n, 1.15); tele((-.44, .60, Z + 1.24), (0, -4, 6), n) if False else None; vaso((.02, .36, Z), .9, n); b = bola_(1.0, n); b.location = (.40, .30, Z + .135)
    return n


OLHO_T = {'p': .22, 'i': -.10, 'a': (-.24, -.24), 'b': 'reta', 'r': .036}      # o herói perde a pose
def cor_caixa(n, c, dz=0, bl=True): papelao((0, -.40, .74 + dz), (.52, .40, .36), (0, 0, 0), 'BETO', n); (lambda b: setattr(b, 'location', (-.13, -.40, 1.10 + dz + .100)))(bola_(.74, n)) if bl else None


@cena('37', (1.0, 1.05))
def c37():      # tem um caminhão de mudança
    rua_base(); caminhao(); d = Ator(MOTOR(), True); h = Ator(heroi_, **BOLSO_E); mundo(); frio(0); sf = lambda n, c: sofa_((0, .02, 1.52), (0, 0, 0), .82, n)
    def pose(t): k, z = anda(t * 1.9, False, .16); d.pose((-1.0 + .62 * t, .45, z + .01), 26, (0, 0, 8), (0, 3 * math.sin(t * 12), 0), humor='aperta' if int(t * 3) % 2 else 'chuta', maoE=(-.30, -.10, 1.46), poseE='aberta', maoD=(.30, -.10, 1.46), poseD='aberta', com=sf, **k); u = chega(t, .9, 1.3); h.pose((-.42, -2.10, -.12), 172, (0, 0, mix(-10, 14, u)), humor='seco', maoD=(.235, -.10, .66))
    filma((.12, -5.9, 1.75), (.22, 1, 1.32), 47); return pose


@cena('38')
def c38():      # na porta do Beto
    rua_base(); caminhao(); mundo(); frio(0); b = Ator(beto_)
    def pose(t): w = lin(t, 0, .72); k, z = anda(w * 1.25, False, .13); b.pose((-.66 + .10 * w, 2.55 - .75 * w, z + .04), mix(0, -8, w), (6 if t > .8 else 0, 0, -10 * chega(t, .8, 1.05)), humor='triste', mira=(-.020 * (t > .8), 0), maoE=(-.275, -.36, .82), poseE='aberta', eixoE=((.2, -.4, .9), (1, 0, 0)), maoD=(.275, -.36, .82), poseD='aberta', eixoD=((-.2, -.4, .9), (-1, 0, 0)), com=lambda n, c: cor_caixa(n, c, -.12), **k)
    filma((-.50, -2.6, 1.42), (-.44, 2, 1.26), 66); return pose


def dupla(fundo_dx=0):
    rua_base(False); caminhao(x=1.35, y0=1.5); mundo(); frio(0); return Ator(heroi_, **AR), Ator(beto_, **AR)


@cena('39')
def c39():      # ele vai embora
    h, b = dupla()
    def pose(t): u = chega(t, .20, .5); b.pose((.40, -.75, 0), -24, (6, 0, -6 + 4 * math.sin(t * 2)), humor=('triste', {'b': 'fala'}) if .1 < t < .9 and int(t * FPS / 2) % 2 else 'triste', mira=(-.018, .004), maoE=(-.275, -.36, .84), poseE='aberta', eixoE=((.2, -.4, .9), (1, 0, 0)), maoD=(.275, -.36, .84), poseD='aberta', eixoD=((-.2, -.4, .9), (-1, 0, 0)), com=lambda n, c: cor_caixa(n, c, -.10, False)); h.pose((-.42, -.85, 0), 24, (0, 0, 6), humor='seco' if t < .25 else ('normal', OLHO_T if t < 1.1 else {**OLHO_T, 'p': .16, 'r': .040}), mira=(.022, 0), **BOLSO_E, maoD=(.235, -.10, .66))
    filma((.0, -4.7, 1.40), (.0, -.8, 1.20), 54); return pose


@cena('40')
def c40():      # leva o pastel à boca
    rua_base(False); caminhao(x=1.35, y0=1.5); mundo(); frio(0); h = Ator(heroi_, **H0)
    def pose(t):
        up = suave(t, .12, .56); m_ = t >= .86; BP = (.222, -.400, 1.075); h.pose((-.02, -1.3, 0), 6, (5 * up - 7 * m_ * (1 - lin(t, .86, 1.05)), 0, 0), humor=('desconfia', {'m': (0, 0), 's': (.02, .02), 'a': (.22, .22)}) if t < .56 else 'bocao' if not m_ else 'aperta', **seg(mix((.262, -.340, .80), BP, up), -15, 1.0, 5, False))
    filma((-.02, -4.1, 1.40), (.02, -1.3, 1.24), 74); return pose


def vira_papel(mao, gira, e=1.0):
    """Só o papel, rodando em volta da mão (de boca para baixo quando gira = -110)."""
    rot = lambda x, z, a: (x * math.cos(R(a)) + z * math.sin(R(a)), -x * math.sin(R(a)) + z * math.cos(R(a))); x, z = rot(*rot(.177, -.095, 15), gira); return dict(maoD=tuple(mao), poseD='nada', pastel=dict(loc=(mao[0] - x, mao[1] - .043, mao[2] - z), rot=(0, gira, 0), e=e, fase=5))


@cena('41')
def c41():      # só tem papel
    rua_base(False); caminhao(x=1.35, y0=1.5); mundo(); frio(0); h = Ator(heroi_, **H0); fa = [ovo((0, 0, -9), .010 + .003 * (i % 3), cel0('#ffd27a', '#e39a3a'), TR * .5, seg=14) for i in range(7)]
    def pose(t):
        v = mola(t, .08, .32); ch = .5 < t < 1.0; h.pose((-.02, -1.3, 0), 6, (12 * v, 0, -4), humor=('susto', {'m': (.008, -.026), 'r': .024, 'b': 'reta' if t < .25 else 'o'}), **vira_papel(mix((.222, -.400, 1.05), (.165, -.41, .95), v), mix(-15, -112, v) + (9 * math.sin(t * 40) if ch else 0), 1.0))
        for i, q in enumerate(fa): a = t - .42 - i * .07; q.location = (-.02 + .020 * (i - 3), -1.80, .78 - 2.6 * a * a) if 0 < a < .5 else (0, 0, -9)
    filma((-.02, -4.1, 1.40), (.02, -1.3, 1.22), 74); return pose


def cabine(bigode=False, painel=True):
    """Cabine do caminhão pelo lado do motorista (ele olha para a câmera pela janela)."""
    rua_base(False); n = nada((0, 0, 0)); V = cr0('#2f6db0', '#22497c'); A = cr0('#f0e3c8', '#b8a5b4'); Y = -.55
    caixa((.95, Y + .7, 1.30), (.9, 1.4, 2.5), A, TR, .03, n)                       # baú
    chapa([(-1.02, .30), (.46, .30), (.46, 2.02), (-.70, 2.02), (-.98, 1.22)], .10, V, TR, n, (0, Y + .30, 0), canto=.02)
    J = [(-.78, 1.10), (.34, 1.10), (.34, 1.88), (-.56, 1.88)]; chapa(J, .02, cr0('#33284a', '#2a2140'), TR, n, (0, Y + .244, 0), canto=0); contorno_fio([(x, Y + .23, z) for x, z in J], .020, cr0('#fbf0dc'), n); F = Y - .36      # F = porta, na frente dele
    chapa([(-1.10, .16), (.44, .16), (.44, 1.14), (-1.02, 1.14), (-1.10, 1.08)], .10, V, TR, n, (0, F + .05, 0), canto=.02); caixa((-.33, F, 1.15), (1.44, .13, .045), cr0('#33415e'), TR * .8, .012, n)
    caixa((-.26, F - .02, .92), (1.24, .03, .035), cr0('#fbf0dc'), TR * .7, .004, n); caixa((.24, F - .03, .82), (.18, .03, .05), cr0('#c9ced9'), TR * .8, .01, n); contorno_fio([(-.80, F - .012, .24), (-.80, F - .012, 1.10)], .006, tinta(), n, False)
    disco((-.62, F - .05, .20), .33, .16, cr0('#2b2a3a', '#201e30'), TR, n, (90, 0, 0)); disco((-.62, F - .14, .20), .15, .03, cr0('#c9ced9'), TR, n, (90, 0, 0)); caixa((-1.12, F + .02, .62), (.08, .16, .16), aceso('#ffe08a'), TR, .02, n)
    tubo([(-.72, F, 1.20), (-.86, F - .06, 1.32)], .016, cr0('#33415e'), TR * .8, n, n=3, seg=10); caixa((-.88, F - .08, 1.46), (.15, .06, .32), cr0('#33415e'), TR, .02, n)
    return n


def no_banco(at, n_, t, humor, giro=(0, 0, 0), dz=0, **k): return at.pose((-.10, -.50, .27 + dz), 0, giro, humor=humor, maoE=(-.24, -.36, .945), poseE='relax', maoD=(.22, -.36, .945), poseD='relax', **k)


@cena('42')
def c42():      # o motorista liga o motor
    n = cabine(); d = Ator(MOTOR(), True); mundo(); frio(0); fu = [nada((0, 0, -9)) for _ in range(6)]; [funde([('ovo', (0, 0, 0), (.13, .08, .11)), ('ovo', (-.11, 0, -.03), (.09, .06, .08)), ('ovo', (.11, 0, -.02), (.10, .06, .08))], cr0('#cfc8d8', '#9a92ae'), TR, .014, 4, q) for q in fu]
    def pose(t):
        lig = t > .62; s_ = treme(t, .012) if lig else 0; n.location = (s_ * .5, 0, abs(s_)); no_banco(d, n, t, 'normal' if t < .62 else 'sorri', (0, 0, -16 * (t < .55)), abs(s_)); d.no.location.x += s_ * .5
        for i, q in enumerate(fu): a = (t - .66 - i * .09); q.location = (.36 + .16 * a + .06 * (i % 2), -1.12, .24 + .80 * a) if 0 < a < .7 else (0, 0, -9); q.scale = (.5 + 1.5 * max(0, a),) * 3
    filma((-.12, -4.3, 1.36), (-.10, -.5, 1.14), 58); return pose


@cena('43', (1.0, 1.08))
def c43():      # e o tempo não para: o mundo corre, ele é que fica parado
    rua_base(False); tr = caminhao(x=1.10, y0=1.7); W_ = dict(_m); G = [(Ator(q, humor=hu), a, v, y, vi) for q, hu, a, v, y, vi in ((MOLEQUE, 'feliz', -2.6, 2.5, .75, 78), (VIZ1, 'normal', 2.0, -2.0, .25, -78), (CARECA, 'normal', -4.0, 2.2, .50, 78), (VIZ2, 'feliz', 4.0, -2.1, .85, -78))]; b = Ator(beto_); po = nada((0, 0, 0)); funde([('ovo', (0, 0, 0), (.13, .07, .08)), ('ovo', (-.12, 0, .06), (.06, .05, .055)), ('ovo', (.15, 0, -.01), (.09, .045, .025))], cr0('#7a7f96', '#565a74'), TR, .010, 4, po); as_ = [chapa([(0, 0), (.10, .22), (-.04, .20), (-.08, .02)], .014, cr0('#9aa0b8', '#6d7290'), TR * .8, po, (0, s * .05, .03), (s * 30, 0, 0), canto=0) for s in (-1, 1)]
    for m_ in list(_m.values()): m_['mundo'] = 1                                       # daqui para trás ninguém azula: hoje quem para é ele
    _m.clear(); h = Ator(heroi_, True, **H0); h.pose((0, 0, 0), 4, humor=('triste', {'b': 'reta', 'p': .30, 'r': .034}), mira=(0, -.006), **vira_papel((.250, -.26, .78), -112, .95))
    def pose(t):
        frio(onda(t, .22, .5), 0, (-.02, -1.35, 1.2)); h.no.location = (-.02, -1.35, 0); n, c = h.guarda[h.atual][:2]; c.rotation_euler = (R(9 * suave(t, 1.2, 1.6)), 0, 0)
        for a, x, v, y, vi in G: k, z = anda(t * 2.6 + x, True, .20, .11); a.pose((x * .8 + v * t * 1.12, y, z), vi, **k)
        k, z = anda(t * 2.0, False, .15); b.pose((-.62 + .50 * t, 1.25, z), 40, (8, 0, 0), humor='triste', maoE=(-.275, -.36, .84), poseE='aberta', maoD=(.275, -.36, .84), poseD='aberta', com=lambda n, c: cor_caixa(n, c, -.10, False), **k)
        po.location = (1.6 - 1.7 * t, .2, 2.35 + .10 * math.sin(t * 9)); [setattr(o, 'rotation_euler', (R(s * (30 + 40 * math.sin(t * 26))), 0, 0)) for o, s in zip(as_, (-1, 1))]; q = treme(t, .010); tr.location = (1.10 + q, 1.7, -.10 + abs(q))
    filma((-.02, -4.6, 1.40), (.0, -1.3, 1.24), 60); return pose


@cena('44', (1.0, 1.07))
def c44():      # o abraço
    h, b = dupla()
    def pose(t):
        a = mola(t, .08, .42, .08); s_ = 1.2 * math.sin(t * 2.6); ap = suave(t, 1.0, 1.4) - suave(t, 2.0, 2.3); d = mix(.60, .272, a) - .008 * ap; v = mix(26, 34, a); perto = a > .5
        h.pose((-d, -1.12, 0), v, (0, 10 * a, -30 * a), (0, 3 * a + s_, 0), humor=('triste', {'p': .3, 'b': 'reta'}) if t < .28 else ('dorme', {'b': 'triste' if t < 1.5 else 'canto', 'a': (-.26, -.26), 's': (.05, .05)}), maoE=mix((-.24, -.26, .84), (-.235, -.12, .66), a), maoD=mix((.24, -.26, .84), (.262, -.40, 1.00), a), **(dict(poseD='aberta', eixoD=((.75, -.2, .55), (-.3, 1, .1)), poseE='relax') if perto else {}))
        b.pose((d, -1.06, 0), -v, (0, -10 * a, 30 * a), (0, -3 * a + s_, 0), humor='triste' if t < .28 else ('dorme', {'b': 'sorriso', 'a': (-.26, -.26), 's': (.05, .05)}), maoD=mix((.24, -.26, .84), (.235, -.12, .66), a), maoE=mix((-.24, -.26, .84), (-.255, .10, .74), a), **(dict(poseE='relax', poseD='relax') if perto else {}))
    filma((.0, -4.5, 1.42), (.0, -1, 1.22), 62); return pose


PALMA = dict(poseE='aberta', eixoE=((-.75, -.65, .10), (.05, -.40, 1)))
@cena('45', (1.0, 1.10))
def c45():      # abre a mão: é a pontinha
    rua_base(False); caminhao(x=1.35, y0=1.5); mundo(); frio(0); b = Ator(beto_, **AR); br_ = [nada((0, 0, -9), (0, i * 45, 0)) for i in range(8)]; [chapa([(-.010, .15), (.010, .15), (0, .21 if i % 2 else .24)], .01, aceso('#fff3c4'), TR * .7, q, canto=0) for i, q in enumerate(br_)]
    def pose(t):
        u = mola(t, .10, .42, .1); ab = t >= .74; M = mix((-.24, -.24, .86), (-.150, -.50, 1.00), u); po = (M[0] - .045, M[1] - .055, M[2] + .085); b.pose((.10, -1.30, 0), -4, (10, 0, 6), humor=('normal', {'m': (-.012, -.030), 'p': .30}) if t < 1.2 else ('emocao', {'m': (-.004, .004)}), maoE=M, maoD=(.235, -.10, .66), **(PALMA if ab else dict(poseE='punho', eixoE=((-.55, -.6, .4), (0, -.4, 1)))), com=(lambda n, c: pontinha(n, po, (0, 8, 0), 1.05)) if ab else None)
        g = lin(t, .74, 1.0); P = Vector((.10, -1.30, 0)) + Matrix.Rotation(R(-4), 3, 'Z') @ Vector(po)
        for q in br_: q.location = tuple(P + Vector((0, .02, 0))) if ab and t < 1.55 else (0, 0, -9); q.scale = (.55 + .30 * g + .05 * math.sin(t * 9),) * 3
    filma((.0, -3.9, 1.42), (.0, -1.3, 1.21), 74); return pose


@cena('46', (1.02, 1.12))
def c46():      # lembrança: a hora em que ele pegou (cena 15 de perto)
    f = c15.__wrapped__() if hasattr(c15, '__wrapped__') else c15(); filma((.16, -3.7, 1.34), (.20, -1.3, 1.20), 74); return lambda t: f(min(.82, t * .62 + .06))


@cena('47')
def c47():      # "guardei pra gente"
    rua_base(False); caminhao(x=1.35, y0=1.5); mundo(); frio(0); b = Ator(beto_, **AR)
    def pose(t): fa = .18 < t < .85 and int(t * FPS / 2) % 2; b.pose((.06, -1.30, 0), -10, (0, 0, -8 + 6 * math.sin(t * 3)), humor=('emocao', {'b': 'fala' if fa else 'sorriso', 'm': (-.014, .002), 'lagrima': 1}), maoE=(-.170, -.46, .98), maoD=(.235, -.10, .66), **PALMA, com=lambda n, c: pontinha(n, (-.215, -.515, 1.065), (0, 8, 0), 1.05))
    filma((-.04, -3.7, 1.42), (-.05, -1.3, 1.21), 70); return pose


def pega(s, M, e=1.2): return lambda n, c: pontinha(n, (M[0] - s * .010, M[1] - .048, M[2] + .118), (0, -12 * s, 0), e, s)
EM_PE = ((0, -.12, 1), (0, -1, 0))      # punho em pé, dedos para a câmera: o que ele segura sai por cima


@cena('48')
def c48():      # metade para cada um
    h, b = dupla()
    def pose(t):
        A, B = suave(t, .06, .26), suave(t, .95, 1.17); mh, mb = t >= .34, t >= 1.25; frio(onda(t, 1.42, .34), 0, (0, -1.2, 1.2)); MH = mix((.20, -.40, .95), (.075, -.395, 1.020), A); MB = mix((-.20, -.40, .95), (-.075, -.395, 1.020), B)
        if mh: MH = mix((.075, -.395, 1.020), (.215, -.16, .72), chega(t, .5, .75))
        if mb: MB = mix((-.075, -.395, 1.020), (-.215, -.16, .72), chega(t, 1.42, 1.65))
        h.pose((-.36, -1.10, 0), 16, (4 - 6 * (.34 <= t < .5), 0, 4), humor=('normal', {'p': .3, 'b': 'reta'}) if t < .16 else 'bocao' if not mh else 'aperta' if t < .5 else ('feliz_cheio' if t > 1.5 else masca(t)), mira=(.014 if t > .6 else 0, 0), maoD=MH, poseD='relax' if mh else 'segura', eixoD=None if mh else EM_PE, maoE=(-.235, -.10, .66), com=None if mh else pega(1, MH))
        b.pose((.36, -1.05, 0), -16, (4 - 6 * (1.25 <= t < 1.42), 0, -4), humor=('guloso', {'b': 'sorriso', 'e': 1.05, 'r': .044}) if t < 1.02 else 'bocao' if not mb else 'aperta' if t < 1.42 else 'feliz_cheio', maoE=MB, poseE='relax' if mb else 'segura', eixoE=None if mb else EM_PE, maoD=(.235, -.10, .66), com=None if mb else pega(-1, MB))
    filma((.0, -4.7, 1.40), (.0, -1, 1.22), 65); return pose


@cena('49', (1.0, 1.06))
def c49():      # a rua inteira congela, menos vocês dois
    rua_base(False); caminhao(x=1.10); Ator(MOTOR(), True).pose((.10, .62, 0), 58, (0, 0, 0), (0, 0, 0), humor='normal', maoE=(-.275, -.36, .98), poseE='aberta', maoD=(.275, -.36, .98), poseD='aberta', com=lambda n, c: cor_caixa(n, c, .04, False), peE=(-.085, -.16, 0), peD=(.085, .16, .05), pitchD=20); Ator(MOLEQUE, True).pose((-1.05, .85, .16), 74, (0, 0, 0), (8, 0, 0), humor='feliz', maoE=(-.24, .20, .80), maoD=(.24, -.26, .86), peE=(-.085, .22, .12), peD=(.085, -.24, .06), pitchE=30); b_ = bola_(); b_.location = (-.62, .70, .62); rd = random.Random(5)
    q = nada((.62, -.10, 2.38), (0, 0, -10), None, 1.1); funde([('ovo', (0, 0, 0), (.13, .07, .08)), ('ovo', (-.12, 0, .06), (.06, .05, .055)), ('ovo', (.15, 0, -.01), (.09, .045, .025))], cr0('#7a7f96', '#565a74'), TR, .010, 4, q); [chapa([(0, 0), (.10, .24), (-.04, .22), (-.08, .02)], .014, cr0('#9aa0b8', '#6d7290'), TR * .8, q, (0, s * .05, .03), (s * 34, 0, 0), canto=0) for s in (-1, 1)]; [chapa([(0, 0), (.045, .06), (0, .13), (-.045, .06)], .006, cr0('#e0a02f'), TR * .6, None, (rd.uniform(-1.1, 1.1), rd.uniform(-.6, .8), rd.uniform(.9, 2.5)), (rd.uniform(-60, 60), rd.uniform(0, 180), 0), canto=0) for _ in range(9)]
    mundo(); frio(99); h, b = Ator(heroi_, **AR), Ator(beto_, **AR)
    def pose(t):
        u = chega(t, .30, .55); v = chega(t, 1.36, 1.6); toca = mola(t, 1.66, 1.86); so = 1.80 < t < 2.05; hh = (.235, -.10, .66); hb = (-.235, -.10, .66)
        h.pose((-.40, -1.15, .03 * abs(math.sin(t * 5)) * (t < 1.3)), mix(8, 24, v), (-6 * u * (1 - v), 0, 20 * v - 24 * u * (1 - v)), humor=masca(t) if t < 1.5 else ('sorri', {'b': 'mastiga'}), mira=(.018 * v - .014 * u * (1 - v), .006), maoE=(-.235, -.10, .66), maoD=mix(hh, (.26, -.30, 1.10), toca), poseD='punho' if t > 1.6 else 'relax')
        b.pose((.40, -1.12, .03 * abs(math.sin(t * 5 + 1)) * (t < 1.3)), mix(-8, -24, v), (-6 * u * (1 - v), 0, -20 * v + 24 * u * (1 - v)), humor=('guloso', {'b': 'mastiga2', 'e': 1.05, 'r': .040}) if t < 1.4 else 'feliz_cheio', mira=(.014 * u * (1 - v), .006), maoD=(.235, -.10, .66), maoE=mix(hb, (-.26, -.30, 1.10), toca), poseE='punho' if t > 1.6 else 'relax')
    filma((.0, -5.2, 1.70), (.0, 0, 1.30), 48); return pose


SENTADO = dict(peE=(-.115, -.42, .20), peD=(.115, -.42, .20), joE=(-.115, -.33, .60), joD=(.115, -.33, .60))
@cena('50', (1.0, 1.06))
def c50():      # ninguém tem pressa de engolir
    rua_base(False); caminhao(x=1.10, y0=1.5); sofa_((0, -.30, .0), (0, 0, 0), 1.06); mundo(); frio(99); h, b = Ator(heroi_), Ator(beto_)
    def pose(t):
        s_ = .012 * math.sin(t * 2.2); i = int(t / .36) % 2; e_ = .05 * math.sin(t * 4.5); f_ = .05 * math.sin(t * 4.5 + 1.6)
        h.pose((-.33, -.36, -.02), 6, (-4, 0, 6 + 3 * math.sin(t * 1.6)), (-6, s_ * 60, 0), humor=('seco', {'p': .62, 'b': 'mastiga' if i else 'mastiga2', 's': (.030, .030), 'a': (-.04, -.04)}), mira=(.006, -.004), maoE=(-.150, .20, 1.27), cotE=(-.400, .02, 1.17), poseE='relax', maoD=(.15, -.27, .70), poseD='relax', **{**SENTADO, 'peE': (-.115, -.42 + e_, .20 + abs(e_))})
        b.pose((.34, -.36, -.02), -6, (-6, 0, -6 + 3 * math.sin(t * 1.6 + 1)), (-6, -s_ * 60, 0), humor=('feliz_cheio', {'b': 'mastiga2' if i else 'mastiga'}), maoE=(-.15, -.27, .70), poseE='relax', maoD=(.05, -.22, .80), poseD='relax', **{**SENTADO, 'peD': (.115, -.42 + f_, .20 + abs(f_))})
    filma((.0, -4.9, 1.40), (.0, 0, 1.06), 57); return pose


@cena('51', (1.0, 1.10))
def c51():      # quando o motorista pisca, tem um bigode desenhado
    n = cabine(); at = [Ator(gente(dict(camisa='#5b7fb0', gola='#fbf0dc', calca='#6d5470', tenis='#33415e'), '#3a2430', None, (lambda q: lambda n_, c: (funde([('ovo', (0, .10, .02), (.276, .200, .180)), ('ovo', (-.247, .02, .0), (.036, .070, .090)), ('ovo', (.247, .02, .0), (.036, .070, .090))], cel0('#3a2430', None, .1, False), TR, .012, 5, c), bone('#2f8f63', '#23694c')(n_, c), bigodao(c, q)))(q)), True) for q in (0, .25, .5, .75, 1)]; [a.pose((-.10, -.50, .27), 0, humor='normal', maoE=(-.24, -.36, .945), poseE='relax', maoD=(.22, -.36, .945), poseD='relax') for a in at]; mundo()
    mh = nada((0, 0, -9)); K = cel0(PELE_B); tubo([(.02, 0, -.02), (.20, .02, -.10), (.60, .06, -.26)], [.036, .040, .046], K, TR, mh, n=12, seg=18); tubo([(.34, .035, -.152), (.60, .06, -.26), (.95, .1, -.40)], [.088, .100, .11], cel0('#33313f', '#23212e'), TR, mh, n=10, seg=20); C.mao(nada((0, 0, 0), (0, 0, 0), mh), Vector((.03, -.01, -.02)), Vector((-.9, -.1, .35)), Vector((-.2, -1, .1)), K, 1, 'segura'); tubo([(-.075, -.040, .015), (-.150, .010, .010)], .017, cel0('#c8312f'), TR * .8, mh, n=3, seg=12); tubo([(-.150, .010, .010), (-.176, .024, .008)], [.013, .004], tinta(), 0, mh, n=3, seg=10)
    def pose(t):
        q = 0 if t < .10 else 1 if t < .22 else 2 if t < .34 else 3 if t < .46 else 4; V_ = .62; frio(99, onda(t, V_, .3), (-.10, -.9, 1.5)); pis = V_ + .16 <= t < V_ + .28 or V_ + .42 <= t < V_ + .54; ol = chega(t, 1.50, 1.68); su = t > 2.0; hu = 'normal' if t < V_ + .16 else ('dorme', {'b': 'reta'}) if pis else 'normal' if t < 1.5 else ('desconfia', {'m': (-.030, -.006), 'p': .2}) if not su else ('grito', {'m': (-.026, 0)})
        for i, a in enumerate(at): a.pose((-.10, -.50 - .10 * (i == q and su), .27 + (.03 * mola(t, 2.0, 2.2) if su else 0)), 0, (0, 0, -30 * ol) if i == q else (0, 0, 0), some=i != q, humor=hu if i == q else 'normal', maoE=(-.24, -.36, .945), poseE='relax', maoD=(.22, -.36, .945) if not su else (.27, -.18, 1.26), poseD='relax' if not su else 'aberta')
        P = [(-.02, -.112), (-.12, -.09), (.0, -.112), (.10, -.112), (.14, -.080)]; j = lin(t, .02, .50) * 4; i = min(3, int(j)); x, z = mix(P[i], P[i + 1], j - i); sai = suave(t, .50, .62); mh.location = (-.10 + x + .170 + 1.3 * sai, -.93, .27 + 1.392 + z - .01 - .3 * sai) if t < .64 else (0, 0, -9)
    filma((-.14, -4.0, 1.60), (-.12, -.5, 1.52), 74); return pose


@cena('52')
def c52():      # e o caminhão… tá vazio
    rua_base(False); caminhao(False); b_ = bola_(.0001); d = Ator(MOTOR(True)); mundo(); frio(0); te = [contorno_fio(P, .006, cr0('#fbf0dc'), None, False) for P in ([(.40, 1.02, 2.26), (.62, 1.02, 2.20), (.74, 1.02, 2.02)], [(.40, 1.02, 2.02), (.52, 1.02, 2.14), (.74, 1.02, 2.26)], [(.40, 1.02, 2.14), (.56, 1.02, 2.10), (.62, 1.02, 2.26)])]
    def pose(t): w = lin(t, 0, .30); k, z = anda(w * .9, False, .14) if w < 1 else ({}, 0); m_ = mola(t, .42, .62, .2); p_ = abs(math.sin(max(0, t - .62) * 11)) * .05 * (t > .62); d.pose((-.62 + .38 * w, .10, z - .02 + p_), 24, (-6 * m_, 0, 34 - 40 * suave(t, .72, .86)), humor='normal' if t < .42 else 'grito', maoE=mix((-.235, -.10, .66), (-.225, -.14, 1.50), m_), poseE='aberta', maoD=mix((.235, -.10, .66), (.225, -.14, 1.50), m_), poseD='aberta', **k)
    filma((.20, -5.4, 1.62), (.28, 1, 1.24), 56); return pose


@cena('53', (1.0, 1.05))
def c53():      # a casa montada de novo, toda torta
    caixa((0, 1.6, 2.9), (9, .1, 5.8), cr0('#5fa39a', '#3f7a7c'), 0, 0); caixa((0, 1.54, .10), (9, .06, .20), cr0('#fbf0dc'), TR, .01); caixa((0, .5, -.06), (9, 9, .1), cr0('#b97a4c', '#7c4a4a'), 0, 0); [caixa((0, y, -.008), (9, .012, .004), aceso('#96593f'), 0, 0) for y in (-2.4, -1.8, -1.2, -.6, 0, .6, 1.2)]
    funde([('ovo', (0, -.55, -.10), (1.15, .75, .13))], cr0('#e0a02f', '#b8773a'), TR, .03, 4); sofa_((0, .10, .02), (0, -3, 0), 1.06); retrato((.02, 1.52, 2.05), (0, 14, 0)); abajur((-1.02, .75, 0), (0, -13, 0), None, 1.25); geladeira((1.08, .85, .0), (0, 7, -8)); tele((1.06, .82, 1.26), (180, 4, 0)) if False else tele((1.02, .82, 1.27), (0, -10, 12)); vaso((-.98, -.15, .0), .95); papelao((.98, -.35, .0), (.44, .36, .32), (0, 0, 14), 'BETO')
    caixa((-.98, 1.54, 1.85), (.62, .05, .72), cr0('#fbf0dc'), TR, .01); caixa((-.98, 1.52, 1.85), (.50, .05, .60), aceso('#5aa9dd'), TR, 0); d = Ator(MOTOR(True)); mundo(); frio(0); h, b = Ator(heroi_), Ator(beto_)
    def pose(t):
        s_ = .012 * math.sin(t * 2.4); i = int(t / .34) % 2; o = chega(t, .55, .75) - chega(t, 1.35, 1.5); e_ = .05 * math.sin(t * 5); d.no.location = (0, 0, -9) ; d.pose((0, 0, -9), 0, some=True)
        h.pose((-.33, .03, .02), 6, (-3, 0, 6 + 16 * o), (-6, s_ * 60 + 3, 0), humor=('seco', {'b': 'mastiga' if i else 'mastiga2'}) if t < 1.45 else 'sorri', mira=(.018 * o, 0), maoE=(-.150, .20, 1.27), cotE=(-.400, .02, 1.17), poseE='relax', maoD=(.15, -.27, .70), poseD='relax', **{**SENTADO, 'peE': (-.115, -.42 + e_, .20 + abs(e_))})
        b.pose((.34, .03, .05), -6, (-6, 0, -6 - 14 * o), (-6, 3 - s_ * 60, 0), humor=('feliz_cheio', {'b': 'mastiga2' if i else 'mastiga'}) if t < 1.45 else 'sorri', mira=(-.024 * (t > 1.45), 0), maoE=(-.15, -.27, .70), poseE='relax', maoD=(.05, -.22, .80), poseD='relax', **{**SENTADO, 'peD': (.115, -.42 - e_, .20 + abs(e_))})
    filma((.0, -4.9, 1.50), (.0, 0, 1.13), 56); return pose
