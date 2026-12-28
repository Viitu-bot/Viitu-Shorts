"""vd064 "A cadeira que salva do engasgo" em massinha — uma função por cena. Tempos ESTIMADOS até a voz ficar pronta (o dono ainda não liberou).
@cena(nome, começo no vídeo). Mapa: projetos/vd064_cadeira_engasgo/direcao.md"""
from viitu_banho import *
from viitu_quadros import cadeira, mesa
from pecas_agua import geladeira, coroa, ouro
from gato_agua import raios_luz, gira_raios

CENAS, FIM, INTEIRAS = [], 19.7, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()

ROSA, ROXO = '#D98474', '#C77F92'


# ---------- peças ----------
def bife(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Pedaço de bife com a tirinha de gordura."""
    g = vazio('bife', loc, pai, rot, e); bolha('bfc', [((-.05, 0, .0), (.095, .036, .070)), ((.055, 0, .015), (.075, .034, .055)), ((.02, 0, -.03), (.08, .034, .045))], massa('#8A4326', digital=.3, brilho=.65), .010, 4, g); rolinho('bfg', [(-.135, 0, .035), (-.06, 0, .080), (.04, 0, .078), (.125, 0, .045)], .021, massa('#F6DDB8', digital=0, brilho=.6), g, raios=[.5, 1, 1, .5])
    for k in range(3): rolinho('bfm', [(-.075 + .055 * k, -.036, -.045), (-.045 + .055 * k, -.040, .045)], .0065, massa('#5A2A1A', digital=0), g)
    return g


def garfo(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0):
    g = vazio('garfo', loc, pai, rot, e); I = inox(); rolinho('gf', [(0, 0, -.22), (0, 0, 0), (0, 0, .06)], .014, I, g); rolinho('gfu', [(-.036, 0, .17), (-.034, 0, .10), (0, 0, .065), (.034, 0, .10), (.036, 0, .17)], .010, I, g); rolinho('gfd', [(0, 0, .06), (0, 0, .17)], .010, I, g); return g


def cozinha_v(jan=(-.95, 1.75), gel=True, cor_='#FFE2A0', gx=1.12):
    dentro_de_casa(janela=jan, cor_=cor_)
    if gel:
        g = geladeira((gx, 1.10, .02)); LU = massa('#232A55', digital=0); prato('ima', (gx - .22, .775, 1.33), .065, .02, LU, rot=(90, 0, 0), chanfro=.006); rolinho('imal', [(gx - .23 + .034 * math.cos(R(a)), .76, 1.332 + .034 * math.sin(R(a))) for a in (70, 110, 150, 190, 230, 270, 300)], .011, massa('#FFF1B8', digital=0), None, raios=[.12, .6, 1, 1.15, 1, .6, .12]); return g


PESC = {s: [(s * .31, -.04, .86), (s * .29, -.17, .92), (s * .085, -.175, 1.035)] for s in (1, -1)}
def treme_t(T, t, base, a=.008): T['raiz'].location = (base[0] + forca(t, 66, a), base[1], base[2])


# ---------- 01 e 11 ----------
def _cad(t0, lente=False):
    """Cadeira na frente, ele roxo atrás. A última cena é esta mesma, com o bife escorregando na lente."""
    cozinha_v(); mesa((-.98, .75, .02), .95); T = cara((.10, .42, .02), -6, (.10, -.85), (4, 0, -6), PESC, 'susto', .0, cor_=ROXO); K = cadeira((.05, -.72, .02), 168, 1.0); RL = raios_luz(1.38, 1.05, 13, 1.9, '#FFF3B0', .05)
    for o in RL: o.visible_shadow = False
    A = (0, (.16, -4.6, 1.62), (.07, 0, .98), 84, (0, -.3, 1.0)); C = Cam(A, (t0 + 1.0, (.30, -3.1, .62), (.05, -.2, .98), 62, (.05, -.75, .9))); bf = bife(e=1.0) if lente else None
    if lente: d0 = Vector((.16, -4.6, 1.62)); d = (Vector((.07, 0, .98)) - d0).normalized(); c0 = d0 + d * .95; up = Vector((0, 0, 1)); rx = d.cross(up).normalized(); uy = rx.cross(d); rst = [bolha('rst', [((0, 0, 0), (.035 - .008 * i, .008, .045))], liso('#F6DDB8', .1, coat=1), .008, 2, mao=0) for i in range(3)]
    def pose(t):
        C(0 if lente else t); treme_t(T, t, (.10, .42, .02), .006); susto_sobr(T, .9); k = vai(t - t0, 1.0, 1.25, 0, 1) * (not lente); gira_raios(RL, t, .05, 1.38, 1.05, 1.9, k, .5)
        K.location.z = .02 + (pulo(t - t0, 1.0, .26, .10) if not lente else 0); K.scale = (1, 1, 1 + (.06 * SEN((t - t0 - 1.0) * 14) * max(0, 1 - (t - t0 - 1.0) * 2) if t - t0 > 1.0 and not lente else 0)); cab(T, 4, 0, -6 + 2 * SEN(t * 26)); rosto(T, .10 if k < .5 else -.05, -.85 if k < .5 else -.65, pisca(t, (.55,), 0))
        if lente:
            b = cai(t, .10, .16); w = max(0, t - .42); y = .02 - .16 * w - .62 * w * w; bf.location = c0 + uy * (y if b >= 1 else .02 + .10 * (1 - b)) + rx * (.02 * SEN(w * 5)) - d * .0 + d * (1.6 * (1 - b)); bf.scale = (2.1 * (1 + .16 * (b < 1)), 1, 2.1 * (1 - .10 * (.26 < t < .42))); bf.rotation_euler = (R(-8), R(18 + 30 * w), R(2)); esconde(bf, t < .10)
            for i, o in enumerate(rst): o.location = c0 + uy * (.06 + .07 * i - .04 * w) + rx * (-.10 + .10 * i); o.hide_render = w < .12 + .05 * i or y < -.42 - .05 * i; o.rotation_euler = (R(-8), 0, 0)
    return pose


@cena('01', 0)
def c01(): return _cad(0)


@cena('02', 1.90)
def c02():
    """Garfada gigante; o caroço para na garganta."""
    cozinha_v(gel=False); m = tijolo('mesaf', (0, -.42, .66), (2.6, .80, .07), massa('#F4F0E6', brilho=.6), .03); prato('pratoj', (.02, -.46, .705), .27, .03, massa('#5B9BD5', digital=0, brilho=.8), r2=.22, chanfro=.012); bif2 = bife((-.02, -.46, .745), 1.15, (88, 0, 12)); prato('cop', (.52, -.40, .80), .075, .20, liso('#BDEBFF', .06, coat=1), r2=.085, chanfro=.01)
    T = cara((0, .28, .02), 0, (0, -.2), (4, 0, 0), {1: [(.31, -.10, .84), (.33, -.32, .92), (.20, -.42, 1.10)], -1: [(-.31, -.10, .82), (-.34, -.30, .82), (-.26, -.42, .80)]}, 'susto', .10); PE = massa(PELE_V, sss=.2); ga = garfo(T['bracos'][1], (.015, -.44, .06), (12, -26, 0), 1.25); bg = bife((0, 0, .20), 1.15, (0, 0, 0), ga)
    car = bola('caroco', (0, -.135, 1.13), (.075, .062, .070), PE, T['raiz']); boch = [bola('bochecha', (s * .105, -.120, -.085), (.062, .058, .056), PE, T['cabeca']) for s in (1, -1)]; ex = [rolinho('exc', [(-.31 + dx, -.2, 1.70 + a), (-.31 + dx, -.2, 1.70 + b)], r, massa('#E8453C', digital=0, brilho=.6)) for dx, a, b, r in ((0, 0, .16, .032), (0, -.085, -.080, .034))]
    C = Cam((0, (0, -4.2, 1.32), (.02, 0, 1.16), 78, (0, .1, 1.3)))
    def pose(t):
        C(t); k = vai(t, .0, .26, 0, 1); T['bracos'][1].rotation_euler = (R(-20 * k), 0, R(24 * k)); esconde(bg, t > .28); mz = .28 < t < .66; [setattr(o, 'hide_render', not mz) for o in boch]; [tam(o, 1 + .18 * SEN(t * 30 + i * 2)) for i, o in enumerate(boch)]
        fala(T, 'susto' if t < .28 or t > .78 else 'reta'); d = vai(t, .60, .80, 0, 1); car.hide_render = t < .60; T['cabeca'].location.z = 1.30 + .085 * d; car.location = (0, -.085, 1.17 - .055 * d + .008 * SEN(t * 30) * (t > .8)); tam(car, .55 + .45 * d + .12 * max(0, 1 - abs(t - .84) * 10)); rosto(T, 0 if t < .8 else 0, -.5 if t < .7 else 0, .10 if t < .70 else 0); susto_sobr(T, vai(t, .72, .82, 0, 1.2)); cab(T, 4 - 16 * vai(t, .6, .8, 0, 1), 0, 0); [setattr(o, 'hide_render', t < .84) for o in ex]
    return pose


@cena('03', 3.15)
def c03():
    """Grita e sai um balão de fala vazio, que murcha."""
    cozinha_v((.80, 1.85), False); T = cara((.06, .22, .02), 10, (-.2, .1), (-6, 0, 6), PESC, 'susto', .0, cor_=ROSA); BR_ = massa('#FFFFFF', digital=.2, brilho=.6)
    g = vazio('balao', (-.13, -.30, 1.44)); bolha('bal', [((-.22, 0, .30), (.27, .05, .18)), ((-.08, 0, .10), (-.01, 0, .0), .05, .010)], BR_, .012, 5, g, mao=.004); [bola('pon', (-.33 + .11 * i, -.055, .30), .026, massa('#8E99A8', digital=0), g, seg=14) for i in range(3)]; C = Cam((0, (0, -3.3, 1.52), (-.15, .1, 1.46), 76, (0, 0, 1.4)))
    def pose(t):
        C(t); k = cai(t, .04, .22); m = vai(t, .42, .72, 0, 1); g.scale = (max(.001, k * (1 - .25 * m)), 1, max(.001, k * (1 - .80 * m))); g.rotation_euler = (0, R(-50 * m), 0); g.location.z = 1.44 - .10 * m; treme_t(T, t, (.06, .22, .02), .007); T['bocas']['susto'][0].scale = (1.12, 1, 1.20); susto_sobr(T, 1); cab(T, -6, 0, 6); rosto(T, -.2 - .4 * m, .1 + .3 * (1 - m) * k, 0)
    return pose


@cena('04', 3.95)
def c04():
    """Mesa de festa sem ninguém: ele se abraça sozinho, o pinguim só olha."""
    cozinha_v(gx=.86); PN = pinguim((.80, .98, 1.56), 14, 1.05); [cadeira((x, y, .02), r, .74, h) for x, y, r, h in ((-.74, .85, 150, '#2D7FC1'), (-.66, -.55, 128, '#F4B92E'), (.70, -.55, -128, '#12A5A0'))];
    T = cara((.0, .20, .02), 0, (0, 0), (0, 0, 0), {1: [(.33, -.14, .90), (.20, -.30, .98), (-.09, -.27, 1.03)], -1: [(-.33, -.14, .86), (-.20, -.28, .88), (.09, -.255, .90)]}, 'reta', .10, cor_=ROSA); gt = gota(T['cabeca'], (.15, -.13, .10), .026); C = Cam((0, (0, -5.6, 1.45), (.02, .2, 1.05), 62, (0, .1, 1.1)))
    def pose(t):
        C(t); a = vai(t, .10, .45, 0, 1); [setattr(o, 'rotation_euler', (0, 0, R(-s * 34 * (1 - a) * (1 if s > 0 else 1)))) for s, o in T['bracos'].items()]; o_ = SEN(t * 5.5); T['raiz'].rotation_euler = (0, R(5 * o_ * a), 0); cab(T, 6 * a, 7 * o_ * a, 0); rosto(T, -.9 if t < .30 else .9 if t < .60 else 0, 0 if t < .9 else -.3, pisca(t, (.30, .62, 1.4), .12)); fala(T, 'susto' if t < .7 else 'reta'); susto_sobr(T, 1)
        for i, q in enumerate(PN['asas']): q.rotation_euler = (0, R((1 if i else -1) * (8 + 22 * abs(SEN(t * 7)) * (t > 1.3))), 0)
        PN['raiz'].rotation_euler = (0, 0, R(14 + 26 * vai(t, 1.1, 1.3, 0, 1)))
    return pose


# ---------- 05, 06, 09: a manobra ----------
APOIO = {s: [(s * .34, -.04, .84), (s * .37, -.18, .82), (s * .29, -.27, .90)] for s in (1, -1)}
def _manobra(cor_, cam_, umb=True):
    """Ele de lado, barriga no encosto. A cadeira fica do lado de lá (assento para fora)."""
    cozinha_v((-.55, 2.25), False); z = vazio('pivo', (.34, .10, .02), None, (0, 0, -62)); T = cara((0, 0, 0), 0, (0, -.6), (0, 0, 0), APOIO, 'susto', .0, cor_=cor_); T['raiz'].parent = z
    K = cadeira((0, 0, 0), 0, .885); K.parent = z; K.location = (0, -.455, 0)        # encosto (z .87 a .92) logo acima do umbigo
    if umb: p, n = frente(filho(T, 'tronco'), 0, .775); q = bola('umbp', tuple(p + n * .002), (.050, .008, .050), massa(cor_, sss=.2), T['raiz']); bola('umbg', tuple(p + n * .010), (.012, .005, .016), massa('#8A4A3A', digital=0), T['raiz'])
    return T, K, z, Cam(*cam_)


@cena('05', 6.10)
def c05():
    T, K, z, C = _manobra(ROSA, [(0, (-1.9, -4.2, 1.35), (.10, -.05, .98), 72, (.1, -.1, 1.0)), (.80, (-1.75, -2.35, 1.06), (.17, -.08, .90), 80, (.14, -.15, .9))]); VM = massa('#E0242C', digital=0, brilho=.6)
    st = vazio('seta', (0, 0, 0), None, (0, 0, -40), .85); rolinho('st', [(-.34, 0, 0), (-.20, 0, .02), (-.08, 0, 0)], .026, VM, st); bolha('stp', [((-.10, 0, 0), (0, 0, 0), .062, .010)], VM, .008, 2, st, mao=0)
    def pose(t):
        C(t); k = vai(t, .15, .55, 0, 1); T['raiz'].location = (0, .22 * (1 - k), .03 * abs(SEN(t * 16)) * (t < .55)); treme_ = forca(t, 60, .004); T['raiz'].location.x = treme_; [setattr(o, 'rotation_euler', (R((26 if s > 0 else -26) * SEN(t * 16) * (t < .55)), 0, 0)) for s, o in T['pernas'].items()]; rosto(T, 0, -.8, pisca(t, (.7,), 0)); cab(T, 14, 0, 0); susto_sobr(T, 1)
        b = cai(t, .86, .22); q = .10 * abs(SEN((t - .86) * 9)) + .5 * (1 - b); st.location = (-.013 - .763 * q, .248 + .646 * q, .925); esconde(st, t < .86)
    return pose


def _empurra(T, K, t, a, f=1.0, solta=.16):
    """Um tranco: inclina o corpo e a cadeira afunda. a = segundo da batida."""
    u = t - a; k = vai(u, -.14, 0, 0, 1) * (1 - vai(u, solta, solta + .24, 0, 1)); T['raiz'].rotation_euler = (R(13 * k * f), 0, 0); T['raiz'].location.y = -.045 * k * f; K.rotation_euler = (R(4 * k), 0, 0); K.scale = (.885 * (1 + .03 * k), .885, .885 * (1 - .05 * k)); return k


@cena('06', 7.75)
def c06():
    T, K, z, C = _manobra(ROXO, [(0, (-1.9, -3.7, 1.20), (.10, -.10, 1.00), 76, (.1, -.15, 1.0))]); E_ = estrela((-.16, -.62, .92), .22); R_ = [rolinho('lin', [(0, 0, 0), (0, 0, .10), (0, 0, .20)], .012, massa('#FFFFFF', digital=0)) for _ in range(6)]
    def pose(t):
        C(t); k = _empurra(T, K, t, .42, 1.25, .40); s = max(0, 1 - abs(t - .45) / .14); E_.scale = (max(.001, .24 * s),) * 3; esconde(E_, s <= 0); E_.rotation_euler = (0, t * 2, 0); cab(T, 10 - 34 * k, 0, 0); rosto(T, 0, -.7 + .9 * k, 0); T['bocas']['susto'][0].scale = (1 + .2 * k, 1, 1 + .35 * k); susto_sobr(T, 1); z.location.x = .34 + forca(t, 80, .012) * (.42 < t < .62)
        for i, o in enumerate(R_): a = i * M.tau / 6 + .3; q = .20 + .9 * max(0, t - .42); o.location = (-.16 + SEN(a) * q, -.60, .92 + math.cos(a) * q); o.rotation_euler = (0, a, 0); o.hide_render = not .42 < t < .60
    return pose


# ---------- 07: por dentro ----------
@cena('07', 8.75)
def c07():
    """Corte do corpo: encosto empurra, o ar sobe e o bife vira rolha. Depois ele voa na lente."""
    limpar(); PARES.clear(); luz(False); tijolo('fundo', (0, 1.6, 1.9), (6, .2, 5), massa('#8FD8E0', digital=.6, escala=.5), .02, torto=0, cortes=2); PE = massa(PELE_V, sss=.2); IN = massa('#F6A08E', digital=.3); PU = massa('#F2668B', digital=.3, brilho=.6); DI = massa('#C93A4A', digital=.3, brilho=.6)
    g = vazio('corpo'); bolha('silh', [((0, .30, 1.10), (.66, .16, .56)), ((0, .30, .55), (.66, .16, .52)), ((-.56, .30, 1.42), (.56, .30, 1.42), .19, .19), ((0, .30, 1.5), (0, .30, 2.0), .19, .17)] + [((s * .60, .30, 1.42), (s * .88, .30, .75), .165, .13) for s in (1, -1)], PE, .024, 8, g); bolha('dentro', [((0, .16, 1.15), (.50, .06, .42)), ((0, .16, .62), (.52, .06, .42)), ((0, .16, 1.70), (.125, .06, .42))], IN, .020, 8, g)
    T = cara((0, .34, .52), 0, (0, -.6), (-6, 0, 0), None, 'susto', .0, cor_=PELE_V); T['raiz'].scale = (1.42,) * 3; fora = [o for o in T['raiz'].children if o is not T['cabeca']]; [setattr(q, 'hide_render', True) for o in fora for q in (o, *o.children_recursive)]
    pu = [vazio('pulm', (s * .27, .04, 1.22), g) for s in (1, -1)]; [bolha('pl', [((0, 0, .10), (.17, .10, .22)), ((s * .04, 0, -.10), (.20, .10, .17))], PU, .016, 6, q) for q, s in zip(pu, (1, -1))]
    OL = [olho('opl%d%d' % (i, s), (s * .062, -.105, .06), .045, q, (0, .8), iris='#3B2418') for i, q in enumerate(pu) for s in (1, -1)]; [rolinho('bpl', [(-.035, -.112, -.045), (0, -.118, -.032), (.035, -.112, -.045)], .010, massa('#7A1E3A', digital=0), q) for q in pu]
    for k in range(6): rolinho('anel', [(-.085, .06, 1.40 + .092 * k), (-.06, .0, 1.405 + .092 * k), (.06, .0, 1.405 + .092 * k), (.085, .06, 1.40 + .092 * k)], .030, massa('#FFF1E0', digital=0, brilho=.5), g)
    di = bolha('diaf', [((-.44, 0, -.06), (0, 0, .06), .075, .095), ((.44, 0, -.06), (0, 0, .06), .075, .095)], DI, .016, 6, g, loc=(0, .05, .84)); en = vazio('enc', (0, -.12, .10)); tijolo('encosto', (0, 0, 0), (.98, .16, .17), massa('#C9803E'), .05, pai=en); [rolinho('ept', [(s * .42, .02, 0), (s * .42, .02, -.40), (s * .42, .02, -.9)], .055, massa('#C9803E'), en) for s in (1, -1)]
    bf = bife((0, -.10, 1.70), 1.0, (0, 0, 0)); AR = particulas(26, massa('#FFFFFF', digital=0, brilho=.7), .032, ((-.05, .05), (-.10, -.04), (0, 1)), 4); CO = particulas(40, [massa(c, digital=0, brilho=.7) for c in ('#F4B92E', '#FFFFFF', '#F2668B', '#12A5A0')], .030, ((-1, 1), (-1, 0), (0, 1)), 6)
    C = Cam((0, (0, -5.8, 1.60), (0, 0, 1.56), 60, (0, 0, 1.3)))
    def pose(t):
        C(t); a = .62; k = vai(t, .10, a, 0, .45) + vai(t, a, a + .10, 0, .55); en.location = (0, -.14, .36 + .20 * k); di.location.z = .84 + .16 * k; di.scale = (1, 1, 1 + .5 * k)
        for q, s in zip(pu, (1, -1)): q.scale = (1 + .10 * k, 1, 1 - .24 * k); q.location = (s * .27, .04, 1.22 + .07 * k)
        [mirar(o, 0, .9) for o in OL]; v = max(0, t - a - .06); y = -.10 - 9.0 * max(0, v - .12) ** 1.6; rosto(T, 0, -.6 if t < a else .5, 0); T['bocas']['susto'][0].scale = (1 + .5 * (t > a), 1, 1 + .5 * (t > a)); T['cabeca'].rotation_euler = (R(-6 - 12 * (t > a)), 0, 0); susto_sobr(T, 1); bf.location = (.02 * SEN(t * 40) * (t < a), min(-.10, y), 1.70 + .02 * SEN(t * 30) * (t < a) + min(.46, 3.4 * v)); bf.rotation_euler = (R(200 * v), R(330 * v), R(120 * v)); esconde(bf, bf.location.y < -4.9)
        for o, x, y_, z, f in AR: u = (f + t * 3.0) % 1; on = t > a - .10; o.hide_render = not on or t > a + .75; o.location = (x * (1 + u), y_, 1.32 + .80 * u); tam(o, .6 + .9 * u)
        for o, x, y_, z, f in CO: u = t - a - .10 - f * .12; o.hide_render = not 0 < u < .95; o.location = (x * 1.3 * u, -.2 + y_ * 1.6 * u, 2.14 + (1.0 + 1.5 * z) * u - 2.4 * u * u); o.rotation_euler = (t * 9, f * 6, 0)
    return pose


# ---------- 08: abraço × cadeira ----------
def medidor(loc, cor_, alt=.95):
    """Tubo de pressão com marcas. Devolve a coluna que sobe."""
    g = vazio('med', loc); prato('mtb', (0, .03, alt / 2 + .05), .085, alt + .10, massa('#FFFFFF', digital=0, brilho=.7), g, chanfro=.03); prato('mtf', (0, -.03, alt / 2 + .05), .060, alt + .02, massa('#3A3347', digital=0), g, chanfro=.02); c = prato('mtc', (0, -.062, 0), .046, 1.0, emissao(cor_, 1.0), g, chanfro=.004); [tijolo('mtm', (.10, -.04, .10 + alt * k / 4), (.05, .02, .014), massa('#3A3347', digital=0), .003, pai=g, torto=0, cortes=0) for k in range(5)]; return g, c


@cena('08', 10.95)
def c08():
    """Ringue: dois braços apertam uma bola; a cadeira aperta a outra e ela sobe o dobro."""
    limpar(); PARES.clear(); luz(False); tijolo('fundo', (0, 1.6, 1.9), (6, .2, 5), massa('#8C86D6', digital=.6, escala=.5), .02, torto=0, cortes=2); tijolo('lona', (0, .2, .12), (2.5, 1.9, .24), massa('#2D7FC1', digital=.6), .03, torto=.004); tijolo('lonb', (0, -.77, .18), (2.6, .05, .13), massa('#F4F6FF', digital=0), .02, torto=0); [tijolo('saia', (-1.2 + .3 * k, -.76, -.62), (.29, .04, 1.50), massa(('#E8453C', '#F4F6FF')[k % 2], digital=.3), .012, torto=0, cortes=0) for k in range(9)]
    for s in (1, -1): prato('ptr', (s * 1.10, 1.02, .75), .05, 1.05, massa('#D8343B' if s > 0 else '#2A2431', digital=0, brilho=.6), chanfro=.02)
    for z_ in (.62, .88, 1.14): rolinho('corda', [(-1.10, 1.02, z_), (0, 1.05, z_ - .02), (1.10, 1.02, z_)], .022, massa('#FFFFFF' if z_ == .88 else '#E8453C', digital=0))
    PE, PR = massa(PELE_V, sss=.2), massa('#2B2833'); BO = [bola('bol', (x, .05, .74), (.25, .23, .27), massa(c, digital=.3, brilho=.6)) for x, c in ((-.56, '#F2668B'), (.56, '#F2668B'))]; tocos = [prato('toco', (x, .10, .34), .15, .22, massa('#A9623F'), chanfro=.03) for x in (-.56, .56)]
    T = cara((-.56, .42, .24), 0, (0, -.5), (4, 0, 0), {s: [(s * .42, -.18, .92), (s * .48, -.55, .84), (s * .17, -.90, .82)] for s in (1, -1)}, 'reta', .10); T['raiz'].scale = (.62,) * 3
    K = cadeira((.56, .62, .24), 0, .62); cr = coroa(K, z=.0, e=1.9); cr.location = (0, .26, 1.08); m1, c1 = medidor((-.13, .30, .24), '#F4B92E', .88); m2, c2 = medidor((.13, .30, .24), '#E8344A', .88); L1, L2 = [letras(x, (px * .86, -.42, 1.52), .30, massa(h, digital=0, brilho=.6), FONTE, (84, 0, 0), .03) for x, px, h in (('1X', -.56, '#F4B92E'), ('2X', .56, '#E8344A'))]
    C = Cam((0, (0, -6.6, 1.65), (0, .1, .98), 80, (0, .1, .9)))
    def pose(t):
        C(t); p = SEN(t * 9); a = vai(t, .15, .45, 0, 1); q = a * (.80 + .20 * p); [setattr(o, 'rotation_euler', (0, 0, R(s * (14 - 14 * q)))) for s, o in T['bracos'].items()]; rosto(T, 0 if t < .6 else .9, -.5 if t < .6 else -.1, .10 if t < .6 else 0); fala(T, 'reta' if t < 1.4 else 'susto'); susto_sobr(T, vai(t, 1.4, 1.5, 0, 1)); BO[0].scale = (.25 * (1 - .20 * q), .23, .27 * (1 + .12 * q)); h1 = .06 + .40 * q; c1.scale = (1, 1, h1); c1.location.z = .06 + h1 / 2
        b = vai(t, .85, 1.0, 0, 1) * (1 - vai(t, 1.18, 1.32, 0, 1)) + vai(t, 1.40, 1.52, 0, 1); K.location = (.56, .62 - .16 * b, .24 + .20 * vai(t, .60, .84, 0, 1) * (1 - b) + .02); K.rotation_euler = (R(16 * vai(t, .60, .84, 0, 1) * (1 - b)), 0, 0); K.location.z = .24 + .30 * vai(t, .55, .84, 0, 1) - .20 * b; BO[1].scale = (.25 * (1 + .34 * b), .23, .27 * (1 - .48 * b)); BO[1].location.z = .74 - .12 * b; h2 = .06 + .80 * max(b, vai(t, 1.40, 1.52, 0, 1)); c2.scale = (1, 1, h2); c2.location.z = .06 + h2 / 2
        for o, t0 in ((L1, .30), (L2, 1.48)): k = cai(t, t0, .24); o.scale = (max(.001, k * (1.35 if o is L2 else 1)),) * 3; o.hide_render = k <= 0
        k = cai(t, 1.75, .3); cr.scale = (max(.001, 1.9 * k),) * 3; esconde(cr, k <= 0)
    return pose


# ---------- 09: repete e médico ----------
@cena('09', 13.70)
def c09():
    T, K, z, C = _manobra(ROSA, [(0, (-1.9, -3.9, 1.30), (.04, -.10, 1.06), 70, (.1, -.15, 1.0))]); bf = bife((0, 0, 0), .8); po = particulas(14, massa('#FFFFFF', digital=0), .022, ((-1, 0), (-.4, .4), (-.3, .6)), 5)
    def pose(t):
        C(t); k = max((_empurra(T, K, t, a, 1.0), a) for a in (.16, .46, .78))[0]; _empurra(T, K, t, min((.16, .46, .78), key=lambda a: abs(t - a - .08)), 1.0); k = vai(t % .31, 0, .12, 0, 1); cab(T, 8 - 26 * k, 0, 0); rosto(T, 0, -.3, 0); u = t - .80; bf.location = (-.22 - 1.9 * u, -.42, 1.40 + .55 * u - 2.2 * u * u); bf.rotation_euler = (0, R(500 * u), 0); esconde(bf, u < 0); susto_sobr(T, 1)
        for o, x, y, q, f in po: v = u - f * .10; o.hide_render = not 0 < v < .5; o.location = (-.22 + x * 1.3 * v, -.42 + y * .5 * v, 1.40 + q * v - 1.4 * v * v)
    return pose


@cena('09b', 14.75)
def c09b():
    """No consultório, com a cadeira junto, de curativo."""
    dentro_de_casa(cor_='#BFE6C0'); quadro_lua(-.62, 1.86, '#F4B92E', .9); tijolo('maca', (.0, .95, .50), (2.2, .70, .14), massa('#FFFFFF', digital=.4), .05); tijolo('macb', (0, .95, .24), (2.0, .60, .40), massa('#8E99A8', digital=.2), .03); T = cara((.30, .42, .02), -8, (-.5, .1), (0, 0, 0), {1: [(.32, -.10, .92), (.30, -.28, 1.00), (.24, -.34, 1.18)], -1: [(-.30, -.06, .84), (-.34, -.14, .76), (-.46, -.18, .82)]}, 'feliz', .16)
    K = cadeira((-.52, .10, .02), 24, .86, '#C9803E'); CV = massa('#F6DDB8', digital=0); [tijolo('cur', (.0, .222, .985), (.26, .03, .075), CV, .02, (-8, r, 0), K, torto=0) for r in (32, -32)]; tijolo('curm', (0, .200, .985), (.07, .03, .07), massa('#FFFFFF', digital=0), .01, (-8, 0, 0), K, torto=0); ES = massa('#2A2431', digital=0); co = rolinho('est', [(-.26, .20, 1.03), (-.27, .12, .86), (-.18, .05, .72), (-.05, .10, .66)], .014, ES, K); prato('estd', (-.03, .09, .66), .045, .03, inox(), K, rot=(90, 0, 0), chanfro=.008); C = Cam((0, (0, -4.9, 1.40), (-.12, .2, 1.02), 64, (0, .2, 1.0)))
    def pose(t):
        C(t); k = pulo(t, .15, .26, .10) + pulo(t, .55, .24, .07); K.location.z = .02 + k; rosto(T, -.7 if t < .55 else 0, -.2 if t < .55 else 0, pisca(t, (.50,), .16)); fala(T, 'feliz' if t < .5 else 'rindo'); T['bracos'][1].rotation_euler = (0, 0, R(5 * SEN(t * 9))); cab(T, 0, 4 * SEN(t * 6), 0)
    return pose


# ---------- 10: condecora ----------
@cena('10', 15.75)
def c10():
    cozinha_v(); K = cadeira((-.44, -.10, .02), 20, 1.0); md = vazio('medal', (0, .195, .92), K, (-8, 0, 0)); [rolinho('ft', [(s * .07, .02, .10), (s * .035, 0, .0), (0, -.01, -.10)], .020, massa('#2D7FC1' if s > 0 else '#F4F6FF', digital=0), md) for s in (1, -1)]; prato('mdl', (0, -.02, -.15), .082, .03, ouro(), md, rot=(90, 0, 0), chanfro=.01); bola('mde', (0, -.045, -.15), (.03, .012, .03), massa('#D8343B', digital=0, brilho=.7), md)
    T = cara((.36, .20, .02), 0, (-.5, -.3), (4, 0, 0), {1: [(.32, -.16, .96), (.27, -.38, 1.04), (.15, -.56, 1.10)], -1: [(-.30, -.10, .88), (-.36, -.24, .92), (-.44, -.30, .98)]}, 'feliz', .18); E_ = [estrela((x, -.35, z), .10, '#FFF1B8', 4) for x, z in ((-.72, 1.18), (-.22, 1.30), (-.62, .82))]; C = Cam((0, (0, -5.0, 1.45), (-.02, .1, 1.04), 68, (0, 0, 1.0)))
    def pose(t):
        C(t); k = cai(t, .22, .24); md.scale = (max(.001, k),) * 3; md.location.z = .92 + .5 * (1 - k); esconde(md, k <= 0); K.location.z = .02 + pulo(t, .46, .26, .10); a = vai(t, 1.10, 1.30, 0, 1); T['bracos'][1].rotation_euler = (R(46 * (1 - a) + 4 * SEN(t * 14) * a), 0, 0); rosto(T, -.6 * (1 - a), -.4 * (1 - a), pisca(t, (.95,), .18)); fala(T, 'feliz' if t < 1.15 else 'rindo'); rir(T, t > 1.75); cab(T, 4 - 8 * a, 5 * a * SEN(t * 7), 0)
        for i, o in enumerate(E_): s = abs(SEN(t * 5 + i * 1.3)) * (t > .5); o.scale = (max(.001, .11 * s),) * 3; esconde(o, s < .05)
    return pose


@cena('11', 18.20)
def c11(): return _cad(0, True)
