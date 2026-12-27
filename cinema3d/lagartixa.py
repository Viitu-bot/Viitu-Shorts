"""bv003 "A LAGARTIXA da parede trabalha de noite" — uma função por cena, no tempo exato da fala (projetos/bv003_lagartixa/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do gato_agua.py."""
from anim_teste import *
from pecas_lagartixa import *

M, SEN = math, math.sin
CENAS, FIM, INTEIRAS = [], 136.19, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- jeitos ----------
def esconde(o, on=True):
    o = o['raiz'] if isinstance(o, dict) else o
    for q in (o, *o.children_recursive):
        if 'h0' not in q: q['h0'] = int(q.hide_render)
        q.hide_render = bool(on) or bool(q['h0'])
    for q in (o, *o.children_recursive):
        if q.name.startswith(('og', 'ov', 'oj', 'ol', 'oz')) and 'r' in q: q['oculto'] = int(bool(on))
def forca(t, v=60, a=.008): return a * SEN(t * v)
def cresce(o, t, a, d=.35, e=1.0): k = cai(t, a, d); o.scale = (max(.001, k * e),) * 3; o.hide_render = k <= 0
def aponta(g, de, para, giro=0):
    """Objeto comprido (+Z) saindo de `de` na direção de `para`."""
    g.location = de; d = (Vector(para) - Vector(de)).normalized(); g.rotation_euler = (d.to_track_quat('Z', 'Y') @ Euler((0, 0, R(giro))).to_quaternion()).to_euler()
def anda_l(T, x, zz, giro=None, y=1.488):
    """Move a lagartixa na parede."""
    if giro is not None: T['raiz'].rotation_euler = (Matrix.Rotation(R(90), 3, 'X') @ Matrix.Rotation(R(giro), 3, 'Z')).to_euler()
    T['raiz'].location = (x, y, zz)
def orelhas_g(gt, k): [setattr(o, 'rotation_euler', (R(6 + 10 * k), R(s * (15 + 52 * k)), R(s * -8))) for o, s in zip(gt['orelhas'], (1, -1))]


def sala(jan=(-.62, 2.32), lum=None, noite=True, forca_=70, **k):
    dentro_de_casa(noite, jan, None, **k); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 34, '#ffcf9e'); return lustre(lum, forca=forca_) if lum else None
def forro(z=2.95, y=(-1.6, 1.6)):
    """Teto de madeira; não faz sombra, senão escurece o cômodo."""
    for i in range(9): o = tijolo('forro', (-2.0 + i * .5, sum(y) / 2, z + .05), (.485, y[1] - y[0], .10), massa(('#F3D9B0', '#EBCB9A')[i % 2], digital=.4), .016, torto=.004); o.visible_shadow = False
    area((0, -1.9, .9), (0, .2, z), 1.8, 62, '#ffe0b4')
def quadro_parede(x, z, e=1.0, hexa='#12A5A0'):
    g = vazio('quadrop', (x, 1.47, z), esc=e); tijolo('qpm', (0, 0, 0), (.46, .05, .56), massa('#A9623F'), .02, pai=g); tijolo('qpt', (0, -.022, 0), (.36, .03, .46), massa(hexa, digital=.3), .006, pai=g, torto=0); return g
def bota(loc, e=1.0, hexa='#F4B92E', pai=None, vira=0):
    g = vazio('bota', loc, pai, (0, 0, vira), e); M1 = massa(hexa, brilho=.7); bolha('btc', [((0, .03, .10), (0, .03, .36), .092, .098), ((0, -.010, .075), (0, -.150, .070), .088, .082)], M1, .010, 6, g, mao=.003)
    tijolo('bts', (0, -.055, .018), (.200, .350, .040), massa('#5B3B3A', digital=0), .016, pai=g, torto=0); prato('btb', (0, .03, .420), .112, .055, massa('#FFF6E4', digital=0), g, chanfro=.018); prato('btf', (0, .03, .440), .088, .02, massa('#6B4A1E', digital=0), g, chanfro=.002); return g
JUN_V = {1: [(.30, -.16, .98), (.24, -.34, 1.12), (.10, -.42, 1.20)], -1: [(-.29, -.18, .90), (-.20, -.38, 1.00), (-.02, -.44, 1.06)]}      # duas mãos no cabo da vassoura
PIV = Vector((.05, -.47, 1.13))
def segura(J, V, alvo): bpy.context.view_layer.update(); aponta(V, tuple(J['raiz'].matrix_world @ PIV), alvo, 20)


# ---------- 0 a 16 s: a vassourada, o rabo que pula, o boi de piranha ----------
def _golpe(bate_=.17):
    """Primeira cena e última (que é a mesma, só que antes): a vassoura vem vindo para cima dela."""
    sala((-.66, 2.36), (.60, 1.0, 2.18)); T = na_parede(.34, 1.50, 0, e=1.55, palp=.04, boca='aberta'); J = juninho((-.50, .84, .02), 44, (.75, .5), (-10, 0, 8), JUN_V, 'feliz', .10); V = vassoura(e=1.12); po = poeira([(.30, 1.25), (.62, 1.25), (.10, 1.25), (.46, 1.25)])
    C = Cam((0, (-.04, -4.0, 1.62), (-.04, 1.0, 1.40), 68, (.3, 1.4, 1.5)))
    def pose(t):
        u = t - bate_; C(t); k = min(1, max(0, 1 + u / .42)) ** 2.2; b = max(0, 1 - max(0, u) / .5) * SEN(max(0, u) * 26) * .05
        a0, a1 = Vector((-.90, .10, 2.65)), Vector((.36, 1.42, 1.83)); al = a0.lerp(a1, k); al.x += b; al.y -= abs(b); w = SEN(min(0, u + .42) * 8.5); al.z += .10 * w; al.x -= .08 * w; J['raiz'].rotation_euler = (R(-4 + 12 * k - 4 * w), 0, R(44)); segura(J, V, tuple(al))
        s = vai(u, -.22, .02, 0, 1); anda_l(T, .34 + .10 * s + forca(t, 70, .006) * (u > -.05) * (u < .7), 1.50 - .16 * s, 14 * s); encara(T, 0, 0, 0); [mirar(e, vai(u, -.4, -.3, 0, -.7) if u < .35 else vai(u, .35, .45, -.7, 0), .35 if u < .35 else 0) for e in T['olhos']]; [piscar(p, pisca(u, (-1.1,), .12) if u < -.55 else 0 if u < .7 else .1) for p in T['palp']]
        T['quepe'].location = (0, .012 + .02 * s, .086 + pulo(u, -.02, .42, .11)); T['quepe'].rotation_euler = (R(-8), R(16 * pulo(u, -.02, .42, 1)), 0); ondula(T['rabo'], t, 16, 12); [acena(T, q, 0, 0, q * 30 * s) for q in (1, -1)]; sobe_po(po, u, 0, 1.5, 1.80, .5)
    return pose


@cena('01', 0)
def c01(): return _golpe()


@cena('02', 1.30)
def c02():
    sala(None, (.50, .95, 2.34), forca_=60); quadro_parede(-.62, 2.05, 1.1); T = na_parede(.0, 1.55, 0, e=2.5, palp=.10); C = Cam((0, (0, -2.9, 1.35), (0, 1.4, 1.52), 92, (0, 1.1, 1.35)))
    def pose(t):
        C(t); k = cai(t, .30, .30); encara(T, 0, 6 * k, 0); acena(T, 1, 0, -14 * k, 104 * k); rosto(T, vai(t, 0, .12, .8, 0), 0, pisca(t, (.12, .95), .10)); ondula(T['rabo'], t, 5, 10)
    return pose


@cena('03', 2.60)
def c03():
    sala(None); g = vazio('ponto', (.34, 1.44, 1.52)); tijolo('ptc', (0, 0, 0), (.74, .22, 1.02), massa('#12A5A0', brilho=.5), .05, pai=g); prato('ptm', (0, -.115, .22), .25, .03, massa('#FFFDF5', digital=0), g, rot=(90, 0, 0)); rolinho('pta', [(CO(a) * .25, -.13, .22 + SI(a) * .25) for a in [k * M.tau / 20 for k in range(20)]], .022, ouro(), g, fechado=True)
    for k in range(12): a = k * M.tau / 12; bola('ptn', (CO(a) * .20, -.135, .22 + SI(a) * .20), .014, massa('#24356E', digital=0), g, seg=10)
    mi = rolinho('ptp', [(0, 0, 0), (0, 0, .09), (0, 0, .17)], .013, massa('#D8343B', digital=0), g, loc=(0, -.15, .22)); rolinho('pth', [(0, 0, 0), (-.05, 0, .05), (-.09, 0, .09)], .017, massa('#2A2431', digital=0), g, loc=(0, -.148, .22)); letras('PONTO', (0, -.125, -.14), .15, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .010, g); tijolo('ptf', (0, -.12, -.33), (.46, .03, .035), massa('#1B1524', digital=0), .006, pai=g, torto=0)
    T = na_parede(-.30, .92, 180, e=1.75, palp=.14); ct = vazio('cartao', (.34, 1.19, .90)); tijolo('ctp', (0, 0, 0), (.36, .02, .46), massa('#FFF1C9', digital=.2), .008, pai=ct, torto=0); [tijolo('ctl', (0, -.013, .10 - k * .075), (.27, .008, .018), massa('#D8343B' if k == 0 else '#24356E', digital=0), .002, pai=ct, torto=0, cortes=0) for k in range(4)]
    C = Cam((0, (.06, -3.9, 1.35), (.06, 1.3, 1.26), 74, (.2, 1.3, 1.3)))
    def pose(t):
        C(t); k = vai(t, .10, .46, 0, 1); g.location = (.34 + forca(t, 80, .010) * (.48 < t < .75), 1.44, 1.52); amassa(g, t, .48, .06, .3); mi.rotation_euler = (0, R(20 * t), 0); encara(T, 0, -4 * k, 6); acena(T, -1, 0, 0, 30 - 50 * k); bpy.context.view_layer.update(); hm = next(o for o in T['bracos'][-1].children if o.name.startswith('pata')).matrix_world.translation; ct.location = (hm.x + .17, 1.20, hm.z - .20); rosto(T, vai(t, 0, .1, .0, .8) if t < .75 else vai(t, .75, .85, .8, 0), .2 * (t < .8), pisca(t, (.55, 1.05), .16)); ondula(T['rabo'], t, 6, 10)
    return pose


@cena('04', 3.98)
def c04():
    sala((-.60, 2.30), (.62, .9, 2.45)); J = juninho((0, .20, .02), 0, (0, .25), (-6, 0, 0), {1: [(.33, -.06, 1.10), (.36, -.14, 1.32), (.30, -.18, 1.48)], -1: [(-.33, -.04, .84), (-.36, -.12, .66), (-.30, -.18, .58)]}, 'feliz', .34); V = vassoura((.26, -.02, 1.46), (0, 0, 0), 1.0); C = Cam((0, (.06, -3.8, .72), (.06, .2, 1.22), 62, (0, .1, 1.2)))
    def pose(t):
        C(t); p = SEN(t * 9); J['raiz'].location = (0, .55 - .62 * min(1, t / 1.2), .02 + .035 * abs(p)); J['raiz'].rotation_euler = (0, R(4 * p), 0); [setattr(q, 'rotation_euler', (R(26 * SEN(t * 9 + (0 if s == 1 else M.pi)) * (t < 1.25)), 0, 0)) for s, q in J['pernas'].items()]
        y = J['raiz'].location.y; V.location = (.31, y - .20, 1.44); V.rotation_euler = (R(-24), R(18 + 5 * p), 0); cab(J, -6 + 3 * p, 6 * vai(t, .9, 1.1, 0, 1), 0); rosto(J, 0, .15, pisca(t, (.7,), .34)); [setattr(o, 'location', (0, 0, .022 * vai(t, .85, .95, 0, 1) * (1 if i else .2))) for i, o in enumerate(J['sobr'])]
    return pose


@cena('05', 5.34)
def c05():
    sala(None); T = na_parede(.10, 1.72, 90, e=1.5, palp=0, boca='aberta'); V = vassoura(e=1.35); q_ = quadro_parede(-.62, 1.95, 1.2, '#F4B92E'); po = poeira([(-.3, 1.2), (.35, 1.2), (.0, 1.15), (.6, 1.2)]); C = Cam((0, (.10, -3.4, 1.10), (.05, 1.3, 1.42), 86, (0, 1.3, 1.5)))
    def pose(t):
        C(t); k = min(1, t / .16) ** 2; b = SEN(max(0, t - .16) * 30) * .04 * max(0, 1 - (t - .16) * 2.4); aponta(V, (-.40, -.10, .28), tuple(Vector((-1.4, .2, 2.3)).lerp(Vector((.02 + b, 1.36, 1.50)), k)), 10); s = vai(t, .10, .28, 0, 1); anda_l(T, .10 + .52 * s, 1.72 + .42 * s, 90 + 50 * s); corre_l(T, t, 40, 30); encara(T, 0, 10, 0); rosto(T, -.6, -.5, 0)
        q_.rotation_euler = (0, R(-26 * cai(t, .20, .45)), 0); q_.location.z = 1.95 - .10 * cai(t, .20, .4); sobe_po(po, t, .16, 1.7, 1.40, .45)
    return pose


@cena('06', 6.10)
def c06():
    sala(None); T = na_parede(0, 1.02, 0, e=2.3, palp=.10); C = Cam((0, (0, -3.2, 1.40), (0, 1.4, 1.27), 76, (0, 1.4, 1.4))); st = [rolinho('estalo', [(0, 0, .16), (0, 0, .30)], .020, massa('#FFFFFF', digital=0), loc=(0, 1.30, 1.53), rot=(0, a, 0), raios=[.4, 1]) for a in (-70, -35, 35, 70, 110, -110)]
    def pose(t):
        C(t); T['toco'].hide_render = t < .42; u = max(0, t - .42); z_ = .056 + .0; T['raborz'].location = (.10 * u, .195 + 1.1 * u - 1.35 * u * u, z_ + .34 * min(1, u * 3)); T['raborz'].rotation_euler = (0, 0, R(560 * u)); ondula(T['rabo'], t, 30 if u else 40, 24 if u else 7, .9)
        encara(T, 14 * vai(t, .42, .52, 0, 1), 0, 0); rosto(T, 0, vai(t, .05, .15, 0, .9), 0 if .40 < t < .75 else .12); fala(T, 'feliz' if t < .42 else 'aberta' if t < .74 else 'feliz'); [piscar(T['palp'][0], 1) if t > .84 else None]
        for o in st: o.hide_render = not .40 < t < .60; o.scale = (1, 1, .6 + 3 * max(0, t - .40))
    return pose


@cena('07', 7.10)
def c07():
    sala((-.62, 2.36), (.66, 1.0, 2.40)); T = na_parede(0, 1.2, 180, e=1.7, rabo=False, palp=0); q = quepe(None, (0, 1.30, 1.55), e=1.9); q.scale = (1.9,) * 3; po = poeira([(-.2, 1.25), (.2, 1.25), (0, 1.2), (.32, 1.2)]); C = Cam((0, (0, -3.6, 1.5), (0, 1.3, 1.62), 84, (0, 1.3, 1.6)))
    def pose(t):
        C(t); u = max(0, t - .06); esconde(T['quepe'], True); z_ = 1.2 + 9 * u * u + 1.2 * u; anda_l(T, .06 * SEN(t * 30), z_, 180); corre_l(T, t, 44, 34); sobe_po(po, t, .10, 1.8, 1.05, .5); encara(T, 0, 0, 0)
        v = max(0, t - .22); q.location = (0, 1.28, 1.74 + .5 * u - (2.2 * v * v)); q.rotation_euler = (R(12), R(260 * u), 0)
    return pose


def palco(x=0, y=-.2, r=.62):
    """Foco de luz redondo no chão, de show."""
    prato('foco', (x, y, .034), r, .006, emissao('#FFF0B8', .55), chanfro=.001)
def rabo_solto(e=1.6, loc=(0, -.25, .05)):
    g = vazio('solto', loc, esc=e); rz, J = cauda(g, (0, -.22, .05)); bola('rbt', (0, -.232, .05), (.044, .016, .038), massa('#D9604C', digital=0), g); return g, J
def pula_rabo(g, J, t, x=0, y=-.25, e=1.6, v=3.2, h=.42, giro=1):
    u = (t * v) % 1; n = int(t * v); s = 1 if n % 2 == 0 else -1; g.location = (x + .10 * s * (u - .5), y, .06 + h * SEN(u * M.pi)); g.rotation_euler = (R(0), R(24 * s * SEN(u * M.pi)), R(90 + giro * (n * 74 + 74 * u))); ondula(J, t, 24, 27, .8); [setattr(q, 'rotation_euler', (R(16 * SEN(t * 19 - i * .7)), 0, q.rotation_euler[2])) for i, q in enumerate(J)]


@cena('08', 7.86)
def c08():
    sala((-.60, 2.1)); palco(0, -.25, .70); g, J = rabo_solto(1.9); po = poeira([(-.25, -.3), (.25, -.3)]); C = Cam((0, (0, -3.7, 2.15), (0, -.1, .42), 66, (0, -.3, .3)))
    def pose(t): C(t); pula_rabo(g, J, t + .05, 0, -.25, 1.9); sobe_po(po, (t + .05) % .3125, .0, .9, .05, .28)
    return pose


@cena('09', 9.58)
def c09():
    dentro_de_casa(True, cor_='#A9B4F5'); g, J = rabo_solto(1.7, (0, -.35, .05)); gl = vazio('globo', (0, .15, 1.95)); bola('glb', (0, 0, 0), .27, liso('#C3CDD8', .12, .8), gl); rolinho('glf', [(0, 0, .27), (0, 0, .9), (0, 0, 1.6)], .012, massa('#2A2431', digital=0), gl); rd = random.Random(3)
    for i in range(70): zz = 1 - 2 * (i + .5) / 70; a = i * 2.39996; q = M.sqrt(1 - zz * zz); d = Vector((q * CO(a), q * SI(a), zz)); o = tijolo('glq', tuple(d * .272), (.052, .052, .012), emissao(('#FFFFFF', '#F78DD0', '#8FE3FF', '#FFE27A')[i % 4], .75), .004, pai=gl, torto=0, cortes=0); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    PT = [prato('pontol', (0, 0, 0), .07, .004, emissao(('#F78DD0', '#8FE3FF', '#FFE27A', '#9CF0A0')[i % 4], .85), rot=(90, 0, 0), chanfro=.001) for i in range(16)]; gt = gato((-.62, .35, .02), 24, palp=.5); gm = gamba((.62, .30, .32), -20); gm['raiz'].scale = (1.35,) * 3
    C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.08), 62, (0, -.3, .7)))
    def pose(t):
        C(t); pula_rabo(g, J, t, 0, -.35, 1.7, 3.4, .36); gl.rotation_euler = (0, 0, t * 2.4); b = abs(SEN(t * 10.7)); gt['raiz'].location.z = .02 + .06 * b; cab(gt, 0, 12 * SEN(t * 10.7), 0); gm['raiz'].location.z = .32 + .07 * b; gm['cabeca'].rotation_euler = (0, R(-12 * SEN(t * 10.7)), 0)
        for i, o in enumerate(PT): a = i * .74 + t * 1.5; o.location = (-1.25 + ((i * .43 + t * .42) % 1) * 2.5, 1.462, .95 + ((i * .618) % 1) * 1.75)
    return pose


@cena('10', 11.05)
def c10():
    sala(None); g, J = rabo_solto(1.35, (0, -.35, .05)); rl = vazio('relogiao', (0, 1.30, 1.55)); prato('rgf', (0, 0, 0), .66, .10, massa('#FFFDF5', digital=.2), rl, rot=(90, 0, 0), chanfro=.03); rolinho('rga', [(CO(a) * .66, -.03, SI(a) * .66) for a in [k * M.tau / 28 for k in range(28)]], .055, massa('#D8343B', brilho=.6), rl, fechado=True)
    fa = [bola('rgfa', (SEN(R(6 * k)) * .36, -.055, CO(R(6 * k)) * .36), (.085, .008, .085), massa('#FFD25A', digital=0), rl, seg=16) for k in range(1, 30)]
    for k in range(12): a = k * M.tau / 12; tijolo('rgn', (CO(a) * .54, -.06, SI(a) * .54), (.035, .02, .10 if k % 3 == 0 else .06), massa('#24356E', digital=0), .006, (0, 90 - M.degrees(a), 0), rl, torto=0, cortes=0)
    po_ = rolinho('rgp', [(0, 0, -.05), (0, 0, .2), (0, 0, .46)], .024, massa('#24356E', digital=0), rl, loc=(0, -.085, 0)); bola('rgc', (0, -.09, 0), .045, ouro(), rl); C = Cam((0, (0, -5.0, 1.25), (0, 0, 1.05), 72, (0, .6, 1.2)))
    def pose(t):
        C(t); k = min(1, max(0, (t - .04) / .72)); po_.rotation_euler = (0, R(180 * k), 0); [setattr(o, 'hide_render', 6 * (i + 1) > 180 * k) for i, o in enumerate(fa)]; amassa(rl, t, .76, .10, .3); pula_rabo(g, J, t, 0, -.35, 1.35, 3.6, .30)
    return pose


@cena('11', 12.16)
def c11():
    sala((-.60, 2.34), (.62, .9, 2.42)); g, J = rabo_solto(1.35, (0, -.45, .05)); Jn = juninho((-.9, .10, .02), 78, (.6, -.7), (14, 0, 0), JUN_V, 'feliz', .06); V = vassoura(e=1.0); T = na_parede(.10, 1.86, 90, e=1.35, rabo=False, palp=.36); C = Cam((0, (-.05, -5.0, 1.35), (-.05, .2, 1.10), 56, (0, 0, .9)))
    pp = vazio('pipoca', (0, 1.28, 1.62)); prato('ppb', (0, 0, 0), .070, .15, massa('#D8343B', digital=0), pp, r2=.095); [bola('ppp', (.05 * CO(k * 1.3), .04 * SI(k * 1.3), .085 + .012 * (k % 2)), .030, massa('#FFF3D0', digital=0), pp, seg=10) for k in range(7)]; pp.location = (.34, 1.30, 1.66)
    def pose(t):
        C(t); f = 1.45 * SEN(-.9 + t * 1.9); x = -.62 + .72 * t; pula_rabo(g, J, t, x + .60, -.50, 1.35, 3.8, .28); Jn['raiz'].location = (x - .35, .05, .02 + .05 * abs(SEN(t * 13))); Jn['raiz'].rotation_euler = (R(8), 0, R(70)); [setattr(q, 'rotation_euler', (R(40 * SEN(t * 13 + (0 if s == 1 else M.pi))), 0, 0)) for s, q in Jn['pernas'].items()]
        segura(Jn, V, (x + .75 + .1 * SEN(t * 22), -.55, .75 + .55 * SEN(t * 22))); encara(T, 0, 0, 14 * (x * .8)); rosto(T, -.7 + .95 * t, -.7, .36); acena(T, -1, 0, 0, 24 * abs(SEN(t * 7)))
    return pose


def piranha(loc, e=1.0, vira=0):
    g = vazio('piranha', loc, rot=(0, 0, vira), esc=e); M1, M2 = massa('#5C86C9'), massa('#E8453C'); bolha('prc', [((0, 0, 0), (.175, .070, .130)), ((.10, 0, -.01), (.100, .066, .105))], M1, .010, 6, g, mao=.004); bolha('prb', [((.04, 0, -.055), (.150, .072, .085))], M2, .010, 5, g, mao=0)
    bolha('prr', [((-.16, 0, 0), (-.27, 0, .075), .030, .034), ((-.16, 0, 0), (-.27, 0, -.075), .030, .034)], M1, .009, 4, g, mao=0); bolha('prn', [((-.02, 0, .10), (-.09, 0, .185), .040, .016)], M2, .008, 4, g, mao=0); bola('prbo', (.150, -.046, -.040), (.064, .034, .040), massa('#4A1018', digital=0), g, seg=20)
    for k in range(5): prato('prd', (.108 + k * .020, -.079, -.018 - .004 * k), .010, .030, massa('#FFFFFF', digital=0), g, r2=.001, rot=(180, 0, 0), chanfro=.001, seg=10); prato('prd', (.112 + k * .018, -.079, -.062), .010, .028, massa('#FFFFFF', digital=0), g, r2=.001, chanfro=.001, seg=10)
    bola('pro', (.105, -.062, .045), .034, liso('#FFFDF6', .2), g, seg=18); bola('prp', (.115, -.091, .043), .015, massa('#120A08', digital=0, brilho=.95), g, seg=12); rolinho('prs', [(.060, -.088, .090), (.150, -.086, .062)], .011, massa('#2C4A80', digital=0), g); return g


@cena('12', 14.11)
def c12():
    sala(None); L = apelido('BOI DE|PIRANHA', 1.92, -.10, .37); bc = vazio('bacia', (0, -.45, .02)); prato('bca', (0, 0, .13), .56, .26, massa('#12A5A0', brilho=.5), bc, r2=.66, chanfro=.03); prato('bcg', (0, 0, .245), .60, .03, agua_m(), bc, chanfro=.004); g, J = rabo_solto(1.5, (0, -.45, .8)); ch = [rolinho('chifre', [(0, 0, 0), (s * .07, 0, .02), (s * .10, 0, .10)], .022, massa('#FFF6E4', digital=0), g, raios=[1.2, .9, .2], loc=(s * .036, -.21, .085)) for s in (1, -1)]
    P = [piranha((0, 0, 0), .95) for _ in range(3)]; D = respingo(14, (0, -.55, .30), .55, .026); C = Cam((0, (0, -5.6, 1.6), (0, 0, 1.12), 66, (0, -.4, .8)))
    def pose(t):
        C(t); cair(L, t, .44, .03); u = t * 5; g.location = (.02 * SEN(t * 13), -.45, .86 + .10 * SEN(t * 9)); g.rotation_euler = (R(-20), R(10 * SEN(t * 11)), R(90 + 16 * SEN(t * 7))); ondula(J, t, 26, 24, .8); espirra(D, t % .5, 0, .28)
        for i, p in enumerate(P):
            f = (t * 1.55 + i / 3) % 1; s = (1, -1, 1)[i]; p.location = (s * (-.46 + .60 * f), -.62 - .06 * i, .20 + .62 * SEN(f * M.pi)); p.rotation_euler = (0, R(-(50 - 110 * f)), 0) if s == 1 else (0, R(50 - 110 * f), 0); p.scale = (.95 * s, .95, .95); esconde(p, f > .97)
    return pose


# ---------- 16 a 27 s: o teto e a bota de serviço ----------
def cama(loc=(0, .3, .02), hexa='#F2668B'):
    g = vazio('cama', loc); MD = massa('#A9623F'); tijolo('cmp', (0, .62, .55), (1.30, .09, 1.0), MD, .05, pai=g); tijolo('cmc', (0, -.35, .24), (1.24, 1.95, .24), massa('#FFF6E4'), .06, pai=g); tijolo('cmq', (0, -1.34, .24), (1.30, .09, .44), MD, .04, pai=g); bolha('cmt', [((-.14, .36, .42), (.14, .36, .42), .115, .115)], massa('#FFFFFF', digital=.3), .014, 6, g); return g
def edredom(pai, y0=.16, hexa='#5B9BD5'):
    bolha('edr', [((x, y, .42), (.24, .22, .10)) for x in (-.42, -.14, .14, .42) for y in (y0 - .14, -.34, -.64, -.96)] + [((x, y0 - .05, .47), (.17, .10, .085)) for x in (-.36, -.12, .12, .36)] + [((0, -.42, .46), (.30, .50, .15))], massa(hexa), .020, 6, pai, mao=.012)
def no_teto(x, y, giro=0, z=2.945, **k): T = lagartixa(pose='plana', **k); T['raiz'].rotation_euler = (Matrix.Rotation(R(180), 3, 'Y') @ Matrix.Rotation(R(giro), 3, 'Z')).to_euler(); T['raiz'].location = (x, y, z); return T


@cena('13', 15.78)
def c13():
    sala((-.66, 2.15)); forro(); T = no_teto(0, .1, 0, e=1.9, rabo=False, palp=.12); C = Cam((0, (0, -2.7, 1.30), (0, .30, 2.42), 62, (0, .1, 2.8)))
    def pose(t):
        C(t); x = vai(t, -.1, 1.05, 1.5, .02); a = float(t < 1.02); g = 90 if t < 1.0 else 90 - 90 * vai(t, 1.0, 1.2, 0, 1); T['raiz'].rotation_euler = (Matrix.Rotation(R(180), 3, 'Y') @ Matrix.Rotation(R(g), 3, 'Z')).to_euler(); T['raiz'].location = (x, .15, 2.945); corre_l(T, t, 24, 28, a); encara(T, vai(t, 1.0, 1.15, 0, 18), 180, 0, (0, -1, 0 if t < 1.05 else -.35)); rosto(T, vai(t, 1.0, 1.1, .5, 0), 0, pisca(t, (1.3,), .12))
    return pose


@cena('14', 17.49)
def c14():
    sala((-.72, 1.95)); forro(); cama(); g = vazio('cg', (0, .3, .02)); J = juninho((0, .60, -.52), 0, (0, .9), (-20, 0, 0), palp=.0, boca='reta'); edredom(g); T = no_teto(0, -.55, 0, e=2.0, rabo=False, palp=.30); C = Cam((0, (0, -5.4, 1.62), (0, .2, 1.62), 56, (0, .0, 1.5)))
    for s in (1, -1): bolha('dedo', [((s * .22 + d, .08, .57), (.030, .055, .034)) for d in (-.045, 0, .045)], massa('#DDA27C', sss=.2), .009, 4, g)
    def pose(t): C(t); encara(T, 0, 180, 0, (0, -1, -.5)); rosto(T, 0, .7, .30); [mirar(e, 0, -.6) for e in T['olhos']]; cab(J, -20 + 1.2 * SEN(t * 40), 0, 0); rosto(J, 0, 1, pisca(t, (.55, .8), 0)); [acena(T, s, 0, 0, 10 * SEN(t * 9) * s) for s in (1,)]
    return pose


@cena('15', 19.08)
def c15():
    sala((-.70, 2.05)); forro(); T = no_teto(0, .25, 0, e=2.6, rabo=False, palp=.36, boca='reta'); C = Cam((0, (0, -2.6, 2.15), (0, .3, 2.42), 52, (0, -.2, 2.6)))
    def pose(t): C(t); encara(T, 0, 180, 0, (0, -1, -.2)); u = max(0, t - .34); T['quepe'].location = (.05 * u, .012, .086 + 3.2 * u * u + .3 * u); T['quepe'].rotation_euler = (R(-8 + 90 * u), R(160 * u), 0); rosto(T, 0, 0 if t < .5 else .9, .36 if t < .5 else .12)
    return pose


def pata_grande(loc, e=1.0, tilt=0):
    """Sola da pata virada para quem assiste: cinco almofadas com as lâminas."""
    g = vazio('patona', loc, rot=(-90 + tilt, 0, 0), esc=e); PL, LM = pele(), massa('#FFC9A8', digital=0); bolha('pgb', [((0, .30, 0), (0, .02, 0), .062, .058), ((0, 0, 0), (.095, .100, .045))], PL, .010, 7, g, mao=.004)
    for a in (-80, -40, 0, 40, 80):
        d = Vector((SI(R(a)), -CO(R(a)), 0)); bolha('pgd', [(tuple(d * .05), tuple(d * .20), .040, .036), (tuple(d * .255), (.078, .078, .030))], PL, .009, 6, g, mao=.003); n = Vector((-d.y, d.x, 0))
        for k in range(6): c = d * (.200 + k * .021) + Vector((0, 0, -.028)); w = .062 * M.sqrt(max(.1, 1 - ((k - 2.6) / 3.4) ** 2)); rolinho('pgl', [tuple(c - n * w + d * .010), tuple(c - Vector((0, 0, .004))), tuple(c + n * w + d * .010)], .0088, LM, g, raios=[.7, 1, .7])
    return g
def tubo_cola(loc, e=1.0):
    g = vazio('cola', loc, esc=e); bolha('clc', [((0, 0, 0), (0, 0, .30), .105, .115)], massa('#FFFFFF', digital=.2, brilho=.6), .011, 6, g, mao=.004); prato('clb', (0, 0, .43), .075, .06, massa('#D8343B', digital=0), g, r2=.060); prato('clp', (0, 0, .52), .045, .13, massa('#D8343B', digital=0), g, r2=.014, chanfro=.004); tijolo('clr', (0, -.105, .13), (.17, .03, .17), massa('#2D7FC1', digital=0), .010, pai=g, torto=0); letras('COLA', (0, -.128, .13), .072, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .004, g); return g
def desentupidor(loc, e=1.0):
    g = vazio('desent', loc, esc=e); prato('dsb', (0, 0, .07), .150, .15, massa('#D8453B', digital=0, brilho=.7), g, r2=.060, chanfro=.022); rolinho('dsa', [(CO(a) * .150, SI(a) * .150, .012) for a in [k * M.tau / 14 for k in range(14)]], .020, massa('#B8342C', digital=0, brilho=.6), g, fechado=True); rolinho('dsc', [(0, 0, .14), (0, 0, .35), (0, 0, .62)], .026, massa('#E0A45C', digital=0), g); return g


@cena('16', 20.00)
def c16():
    sala(None); g = pata_grande((0, .1, 1.18), 2.0); a, b = tubo_cola((-.58, -.35, .42), 1.15), desentupidor((.58, -.35, .42), 1.05); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.08), 60, (0, 0, 1.1)))
    def pose(t):
        C(t); g.rotation_euler = (R(-90), 0, 0); k = pulo(t, .84, .34, 1); q = pulo(t, 1.48, .34, 1); g.rotation_euler = (R(-90), R(-34 * k + 34 * q), 0); g.location = (-.16 * k + .16 * q, .1 - .25 * (k + q), 1.18 - .22 * (k + q))
        for o, x, t0, s in ((a, -.58, .95, -1), (b, .58, 1.59, 1)): e_ = 1.15 if s < 0 else 1.05; cresce(o, t, .05 if s < 0 else .15, .3, e_); u = max(0, t - t0); o.location = (x + s * 2.6 * u, -.35, .42 + 1.6 * u - 3 * u * u); o.rotation_euler = (0, R(s * 520 * u), 0)
    return pose


@cena('17', 22.31)
def c17():
    limpar(); PARES.clear(); luz(False); G = bolha('pele', [((x * .36, y * .5, -.14 + .05 * SEN(x * 2 + y)), (.30, .36, .16)) for x in range(-4, 5) for y in range(-1, 5)], massa('#F79A70', digital=.2), .030, 6, mao=.015); rd = random.Random(2); base = None; H = []
    for i in range(-11, 12):
        for j in range(-3, 15):
            x, y = i * .115 + rd.uniform(-.03, .03) + (j % 2) * .055, j * .125 + rd.uniform(-.03, .03)
            if base is None:
                base = rolinho('pelo', [(0, 0, 0), (.004, 0, .20), (.012, -.01, .36), (.035, -.03, .46)], .0135, massa('#FFD9BE', digital=0, brilho=.5), raios=[1.5, 1, .8, .5]); o = base
            else: o = bpy.data.objects.new('pelo', base.data); bpy.context.scene.collection.objects.link(o)
            o.location = (x, y, .0 + .03 * SEN(x * 2)); s = rd.uniform(.85, 1.2); o.scale = (s, s, s); H.append((o, x, y, rd.uniform(-6, 6)))
    pt = rolinho('ponta', [(0, 0, 0), (.02, -.01, .03), (.05, -.012, .045)], .0085, massa('#FFF1E4', digital=0)); C = Cam((0, (0, -2.1, 1.02), (0, .35, .22), 60, (0, .1, .35)))
    for o, x, y, r in H:
        for a in (0, 120, 240): q = bpy.data.objects.new('ponta', pt.data); bpy.context.scene.collection.objects.link(q); q.parent = o; q.location = (.035, -.03, .455); q.rotation_euler = (0, 0, R(a))
    pt.hide_render = True
    def pose(t):
        C(t)
        for o, x, y, r in H: o.rotation_euler = (R(r + 9 * SEN(t * 5 + y * 4)), R(r * .6 + 13 * SEN(t * 5 + x * 3 + y)), 0)
    return pose


@cena('18', 23.71)
def c18():
    limpar(); PARES.clear(); luz(True); CR = massa('#FFF6E4'); bola('lua', (.42, 5.0, 2.55), (.36, .1, .36), emissao('#FFF3C4', .95)); rd = random.Random(6); [bola('est', (rd.uniform(-1.6, 1.6), 5.2, rd.uniform(1.4, 3.6)), .018, emissao('#FFFFFF', 1.2), seg=8) for _ in range(16)]; arvore((-1.1, 3.6, -.2), 1.2); tijolo('ceuf', (0, 7, 2), (9, .1, 8), emissao('#3C55B8', .75), .01, torto=0, cortes=0)
    for x, zz, w, h in ((0, 2.42, 1.9, .13), (0, .32, 2.0, .16), (-.86, 1.35, .13, 2.2), (.86, 1.35, .13, 2.2)): tijolo('caix', (x, 0, zz), (w, .16, h), CR, .025)
    T = lagartixa((0, .12, 1.18), pose='plana', e=2.05, rabo=False, palp=.10); T['raiz'].rotation_euler = (R(-90), 0, 0); br = [tijolo('brilho', (x, -.02, zz), (.05, .004, l), emissao('#FFFFFF', .55), .002, (0, 34, 0), torto=0, cortes=0) for x, zz, l in ((-.52, 1.95, .55), (-.40, 1.90, .34), (.58, .80, .40))]
    C = Cam((0, (0, -4.2, 1.30), (0, 0, 1.32), 72, (0, 0, 1.3))); area((0, -2.4, 2.2), (0, 0, 1.2), 1.6, 46, '#ffe7cf')
    def pose(t):
        C(t); f = t * 11; k = min(t, 1.1); T['raiz'].location = (.05 * SEN(f * .5), .12, .92 + .30 * k); [setattr(q, 'rotation_euler', (0, 0, R(24 * SEN(f + (0 if s == 1 else M.pi)) * (t < 1.1)))) for s, q in T['bracos'].items()]; [setattr(q, 'rotation_euler', (0, 0, R(24 * SEN(f + (M.pi if s == 1 else 0)) * (t < 1.1)))) for s, q in T['pernas'].items()]
        encara(T, 0, 8 * SEN(f * .5), 0); T['cabeca'].scale = (1.06, .86, 1.04) if t > 1.12 else (1, 1, 1); rosto(T, 0, 0, .10 if t < 1.12 else .02)
    return pose


@cena('19', 25.35)
def c19():
    sala(None); L = apelido('BOTA DE|SERVIÇO', 1.96, -.10, .345); T = lagartixa((0, -.35, .20), (0, 0, 0), pose='pe', e=1.75, rabo=False, palp=.20, maos={1: [(.140, .010, .300), (.075, -.070, .235)], -1: [(-.140, .010, .300), (-.075, -.070, .235)]}); B = [bota((s * .19, -.42, .02), .86, vira=s * 12) for s in (1, -1)]; po = poeira([(-.4, -.5), (.4, -.5)]); [setattr(o, 'hide_render', True) for q in T['pernas'].values() for p in q.children if p.name.startswith('pata') for o in p.children]; C = Cam((0, (0, -5.3, 1.45), (0, 0, 1.10), 68, (0, -.3, .8)))
    def pose(t):
        C(t); cair(L, t, .52, .03)
        for i, (o, s) in enumerate(zip(B, (1, -1))): h = pulo(t, .10 + .22 * i, .20, .20) + pulo(t, 1.05 + .2 * i, .18, .14); o.location.z = .02 + h; T['pernas'][s].rotation_euler = (R(-h * 60), 0, 0)
        T['raiz'].location.z = .20 + .02 * abs(SEN(t * 9)); encara(T, 0, 0, 8 * SEN(t * 5)); rosto(T, 0, vai(t, .35, .45, -.8, 0), pisca(t, (.5, 1.2), .20)); sobe_po(po, t, .30, 1.0, .05, .4)
    return pose


# ---------- 27 a 39 s: a vizinha, o cobreiro e a fofoca ----------
def muro(y=.55, h=1.12, hexa='#F2B66B'):
    tijolo('muro', (0, y, h / 2), (4.6, .20, h), massa(hexa, digital=.8, escala=.6), .03, torto=.012, cortes=16); tijolo('murot', (0, y, h + .035), (4.7, .30, .08), massa('#C8543A'), .025, torto=.008, cortes=16)
def rua_noite():
    limpar(); PARES.clear(); de_noite(True); caquinho(-2, 2, -2.9, 1.5, PAL['caco'], PAL['rejunte']); luz(True); tijolo('ceuf', (0, 6.5, 2.4), (12, .1, 9), emissao('#4A62C8', .75), .01, torto=0, cortes=0); bola('lua', (.78, 5.9, 3.15), (.30, .06, .30), emissao('#FFF3C4', .95)); area((.4, -2.8, 1.9), (0, .5, 1.1), 1.4, 46, '#ffcf9e'); rd = random.Random(5); [bola('est', (rd.uniform(-2, 2), 6.0, rd.uniform(2.0, 4.2)), .022, emissao('#FFFFFF', 1.2), seg=8) for _ in range(16)]


@cena('20', 27.11)
def c20():
    rua_noite(); muro(); v = vizinha((.22, .85, .10), -8, (-.4, -.4)); T = lagartixa((-.42, .42, .62), pose='plana', e=1.35, palp=.10); T['raiz'].rotation_euler = (Matrix.Rotation(R(90), 3, 'X') @ Matrix.Rotation(R(0), 3, 'Z')).to_euler(); C = Cam((0, (0, -4.2, 1.42), (0, .4, 1.20), 74, (0, .5, 1.3)))
    def pose(t):
        C(t); k = cai(t, .22, .40); v['raiz'].location.z = -.62 + 1.40 * k; cab(v, 4, 0, vai(t, .7, .85, 14, -10)); rosto(v, vai(t, .6, .7, .7, -.6), -.4, pisca(t, (.6,), .10)); fala(v, 'aberta' if t > .72 and int(t * 11) % 2 else 'reta'); encara(T, 0, 0, vai(t, .3, .45, 0, 26)); rosto(T, vai(t, .3, .4, 0, .8), .3, 0 if t > .3 else .1); ondula(T['rabo'], t, 5, 9)
    return pose


@cena('21', 28.46)
def c21():
    rua_noite(); muro(.62); v = vizinha((0, 1.02, .78), 0, (0, 0), palp=0); mg = vazio('megaf', (-.02, .02, 1.02)); C = Cam((0, (0, -3.0, 1.62), (0, .9, 1.50), 82, (0, .8, 1.6))); R3 = [[rolinho('onda', [(CO(R(a)) * r, 0, SI(R(a)) * r) for a in range(-34, 35, 17)], .015, massa('#FFFFFF', digital=0), loc=(s * .14, .62, 1.52), rot=(0, 0 if s > 0 else 180, 0)) for r in (.20, .30, .40)] for s in (1, -1)]
    def pose(t):
        C(t); b = abs(SEN(t * 16)); cab(v, -4 + 8 * b, 4 * SEN(t * 8), 5 * SEN(t * 5)); fala(v, 'aberta' if b > .35 else 'reta'); v['bracos'][-1].rotation_euler = (R(10 * SEN(t * 16)), 0, R(-8)); rosto(v, 0, 0, pisca(t, (.75,), 0)); v['raiz'].location.y = 1.02 - .10 * vai(t, .75, .90, 0, 1); v['raiz'].rotation_euler.x = R(vai(t, .75, .90, 0, 7))
        for Rr in R3:
            for i, o in enumerate(Rr): o.hide_render = (int(t * 12) + 3 - i) % 4 == 0 or b < .2
    return pose


@cena('22', 30.21)
def c22():
    sala(None, (.0, 1.1, 2.62), forca_=60); T = lagartixa((0, .1, .30), pose='pe', e=2.3, palp=.46, boca='reta', maos={1: [(.150, -.020, .320), (.020, -.115, .325)], -1: [(-.150, -.020, .310), (-.020, -.125, .300)]}); C = Cam((0, (0, -3.0, 1.42), (0, 0, 1.30), 70, (0, -.2, 1.4)))
    def pose(t): C(t); encara(T, 0, 0, 24 * SEN(t * 15) * vai(t, .0, .1, .3, 1) * (t < .62)); rosto(T, 0, 0, .46)
    return pose


@cena('23', 30.92)
def c23():
    dentro_de_casa(True, cor_='#A9B4F5'); V = virus((0, -.1, .9), 1.55, palp=.36); po = poeira([(-.4, -.2), (.4, -.2)]); LT = letreiro('CATAPORA', (0, -.35, 1.92), .222, FONTE, (84, 0, 0)) [1]; AM = [virus((s * .58, .85, .40), .60, palp=.5) for s in (1, -1)]; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.06), 74, (0, -.2, .9)))
    def pose(t):
        C(t); q = max(0, .25 - t); z_ = .52 + 14 * q * q + 7 * q; V['raiz'].location.z = z_ + pulo(t, .30, .42, .34) + pulo(t, .74, .30, .14) + pulo(t, 1.45, .3, .12); V['raiz'].rotation_euler = (0, R(vai(t, 0, .75, -200, 0)), 0); amassa(V['raiz'], t, .25, .25, .3, 1.55); rosto(V, vai(t, 1.0, 1.1, -.6, .6), 0, pisca(t, (.9, 1.6), .34)); sobe_po(po, t, .25, 1.4, .06); cair(LT, t, 1.32, .035)
        for i, a in enumerate(AM): a['raiz'].location.z = .32 + .22 * abs(SEN(t * 7 + i * 1.5)); a['raiz'].rotation_euler = (0, R(20 * SEN(t * 5 + i)), 0)
    return pose


@cena('24', 32.95)
def c24():
    sala((-.62, 2.20)); J = juninho((0, .30, .02), 0, (0, -.9), (18, 0, 0), {1: [(.34, .02, .84), (.36, -.06, .68), (.33, -.12, .58)], -1: [(-.34, .02, .84), (-.36, -.06, .68), (-.33, -.12, .58)]}, 'reta', .10); gv = vazio('gaveta', (0, .02, .80)); MD = massa('#A9623F'); tijolo('gvf', (0, -.36, 0), (.52, .05, .30), MD, .02, pai=gv); bola('gvp', (0, -.41, 0), .034, ouro(), gv); tijolo('gvb', (0, -.12, -.12), (.46, .48, .04), MD, .01, pai=gv)
    for s in (1, -1): tijolo('gvl', (s * .235, -.12, -.01), (.03, .48, .24), MD, .01, pai=gv)
    V = virus((0, -.14, .20), .80, gv, .97); Z = zzz((0, 0, 0), 3, .15); C = Cam((0, (0, -4.0, 1.75), (0, 0, 1.02), 80, (0, -.2, .9)))
    def pose(t):
        C(t); k = cai(t, .10, .35); gv.location.y = .34 - .36 * k; V['raiz'].scale = (.78, .78, .78 * (1 + .04 * SEN(t * 5))); cab(J, 18 * k, 0, 5 * SEN(t * 3)); rosto(J, 0, -.9 * k, pisca(t, (.9,), .02)); sobe_z(Z, t + .3, (.12, -.30, 1.02)); [setattr(z_, 'hide_render', t < .4) for z_ in Z]
    return pose


@cena('25', 34.74)
def c25():
    sala(None, (-.62, .8, 2.45)); T = lagartixa((-.16, -.05, .02), pose='pe', e=2.35, palp=.20, maos={1: [(.150, -.050, .360), (.165, -.130, .440)], -1: [(-.130, -.020, .320), (-.150, -.050, .250)]}); fr = vazio('frasco', (.42, -.42, 1.10)); VD = massa('#5E3B8C', digital=0, brilho=.85); bolha('frc', [((0, 0, .11), (.135, .135, .130)), ((0, 0, .22), (0, 0, .32), .055, .048)], VD, .010, 6, fr, mao=0); prato('frb', (0, 0, .345), .064, .05, VD, fr, chanfro=.012); tijolo('frr', (0, -.130, .11), (.20, .02, .11), massa('#FFF6E4', digital=0), .008, pai=fr, torto=0, cortes=0); letras('VENENO', (0, -.145, .11), .048, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .003, fr)
    Mp = mariposa((0, 0, 0), 1.5); C = Cam((0, (0, -4.4, 1.32), (0, 0, .98), 64, (0, -.3, 1.0)))
    def pose(t):
        C(t); k = vai(t, .55, .85, 0, 1); s = SEN(t * 24) * (.9 < t < 1.4); fr.rotation_euler = (0, R(172 * k), 0); fr.location = (.36, -.46, 1.04 + .36 * k + .05 * s); encara(T, 0, 0, vai(t, .0, .3, 0, 22)); rosto(T, .7 if t < 1.5 else 0, .3 * (t < 1.5), pisca(t, (.5, 1.55), .20)); acena(T, 1, 3 * s, 0, 0); ondula(T['rabo'], t, 5, 14, .5, base=8)
        u = max(0, t - 1.20); esconde(Mp, u <= 0); Mp['raiz'].location = (.36 + .10 * SEN(u * 9), -.48, .98 - .22 * min(1, u * 5) + 1.3 * u * u); Mp['raiz'].rotation_euler = (R(50), 0, R(30 * SEN(u * 9))); bate(Mp, t)
    return pose


@cena('26', 36.78)
def c26():
    rua_noite(); muro(.55, .98); v = vizinha((-.34, .82, .62), 34, (.8, 0), (0, 8, 0)); P = pinguim((.16, .62, 1.05), -30, 1.25); gm = gamba((.60, .66, 1.30), -24); gm['raiz'].scale = (1.0,) * 3; L = apelido('FOFOCA DO|CORREDOR', 2.32, .10, .29); T = lagartixa((.0, .42, .52), pose='plana', e=1.25, palp=.5, boca='reta'); T['raiz'].rotation_euler = (R(90), 0, 0); C = Cam((0, (0, -5.4, 1.62), (0, .4, 1.42), 62, (0, .5, 1.2)))
    def pose(t):
        C(t); cair(L, t, .46, .028); b = abs(SEN(t * 15)); fala(v, 'aberta' if b > .4 else 'reta'); cab(v, 4 * b, 12, 8 + 3 * b); rosto(v, .8, 0, .30); P['raiz'].rotation_euler = (0, R(-8 + 5 * SEN(t * 9)), R(-30)); [setattr(a, 'rotation_euler', (0, R(s * (30 + 26 * SEN(t * 12))), 0)) for a, s in zip(P['asas'], (1, -1))]; gm['cabeca'].rotation_euler = (0, 0, R(-20 * vai(t, .5, .7, 0, 1))); encara(T, 0, 0, 0); rosto(T, 0, .8, .5); ondula(T['rabo'], t, 4, 7)
    return pose


# ---------- 39 a 51 s: o cocozinho e o recibo ----------
def mesa(z=.70, y=.0, l=2.3, p=1.05): tijolo('mesa', (0, y, z - .045), (l, p, .09), massa('#A9623F'), .03); [tijolo('mesp', (s * (l / 2 - .14), y, (z - .09) / 2), (.11, .11, z - .09), massa('#8E4F33'), .02) for s in (1, -1)]
def braco_luva(**k):
    """Braço da vó de luva amarela de limpeza."""
    g = braco_vo(**k); LU = massa('#F7D13C', digital=.2, brilho=.7)
    for o in g.children_recursive:
        if o.name.startswith('mao'): o.data.materials[0] = LU
        if o.name.startswith(('unha', 'pulseira', 'mostr')): o.hide_render = True
    bolha('luvac', [((0, -.05, 0), (0, -.36, 0), .066, .082)], LU, .010, 6, g); rolinho('luvab', [(CO(a) * .086, -.37, SI(a) * .086) for a in [k_ * M.tau / 12 for k_ in range(12)]], .018, LU, g, fechado=True); return g
def bolhas(n, centro, r=.05, esp=(.30, .20, .10), semente=3):
    rd = random.Random(semente); L = []
    for i in range(n): q = r * rd.uniform(.5, 1.3); L.append((bola('sabao', (0, 0, 0), q, massa('#FFFFFF', digital=0, brilho=.8, mancha=.01) if i % 3 else massa('#CFEFFB', digital=0, brilho=.9), seg=16), centro[0] + rd.uniform(-1, 1) * esp[0], centro[1] + rd.uniform(-1, 1) * esp[1], centro[2] + rd.uniform(0, 1) * esp[2], rd.uniform(0, 1), q))
    return L


@cena('27', 38.65)
def c27():
    sala(None); mesa(.70, .2, 2.6, 1.5); tw = toalha((0, .05, .705), .62, 1.0); vz = vazio('vaso', (.05, .62, .70)); bolha('vsb', [((0, 0, .10), (.13, .13, .11)), ((0, 0, .18), (0, 0, .30), .07, .09)], massa('#2D7FC1', brilho=.7), .011, 6, vz)
    for k in range(5): a = k * 1.256; rolinho('vsc', [(0, 0, .28), (CO(a) * .08, SI(a) * .06, .42), (CO(a) * .17, SI(a) * .10, .52)], .012, massa('#3E8E4A', digital=0), vz); [bola('vsp', (CO(a) * .17 + CO(j * 1.256) * .045, SI(a) * .10 - .02, .53 + SI(j * 1.256) * .045), .032, massa(('#F2668B', '#FFD25A', '#FFFFFF')[k % 3], digital=0), vz, seg=12) for j in range(5)]
    cc = cocozinho((0, -.10, .72), 2.6); po = poeira([(-.14, -.12), (.14, -.12)]); C = Cam((0, (0, -2.9, 2.10), (0, .10, .78), 62, (0, -.1, .75)))
    def pose(t): C(t); q = max(0, .62 - t); cc.location = (0, -.10, .72 + 6.5 * q * q + 1.2 * q + pulo(t, .64, .22, .07)); cc.rotation_euler = (0, R(300 * q), R(24)); amassa(cc, t, .62, .35, .35, 2.6); sobe_po(po, t, .62, .8, .74, .4)
    return pose


@cena('28', 40.19)
def c28():
    sala((-.60, 2.28), (.60, .9, 2.40)); mesa(.70, -.35, 2.4, .85); tw = toalha((0, -.45, .705), .40); cocozinho((0, -.50, .72), 1.7); v = vo((0, .42, .02), 0, (0, -.8), (14, 0, 0), {1: [(.40, -.06, .92), (.34, -.20, 1.10), (.20, -.26, 1.05)], -1: [(-.40, -.06, .92), (-.34, -.20, 1.10), (-.20, -.26, 1.05)]}, 'torta'); C = Cam((0, (0, -4.0, 1.62), (0, .1, 1.03), 82, (0, .1, 1.1)))
    def pose(t): C(t); k = vai(t, .10, .28, 0, 1); cab(v, 6 + 14 * k, 0, 0); v['cabeca'].location = (0, -.02 - .07 * k, 1.10 - .02 * k); rosto(v, 0, -1, .30 - .30 * k); [setattr(b, 'rotation_euler', (R(8 * k), 0, R(s * 6 * k))) for s, b in v['bracos'].items()]
    return pose


@cena('29', 41.38)
def c29():
    sala(None, (0, 1.0, 2.6)); v = vo((0, .55, .02), 0, (0, 0), (0, 0, 0), {1: [(.36, .0, .66), (.34, -.06, .5), (.33, -.1, .4)], -1: [(-.36, .0, .66), (-.34, -.06, .5), (-.33, -.1, .4)]}, 'reta'); b = braco_luva(); b.scale = (1.15,) * 3; b2 = braco_luva(); b2.scale = (1.15,) * 3; C = Cam((0, (0, -3.8, 1.42), (0, .2, 1.10), 62, (0, .1, 1.1)))
    def pose(t):
        C(t); k, q = cai(t, .08, .34), cai(t, .55, .30); b.location = (.36, -.34, .20 + .95 * k); b.rotation_euler = (R(90), 0, R(0)); b2.location = (-.33, -.40, .20 + .92 * q + .02 * (t > .9) * SEN(t * 40) * (t < 1.1)); b2.rotation_euler = (R(90), 0, R(180)); cab(v, 4, 0, 0); rosto(v, 0, -.05, pisca(t, (.95,), .34 + .10 * (t > .9)))
    return pose


@cena('30', 43.17)
def c30():
    sala(None); mesa(.55, 0, 2.6, 1.4); toalha((0, -.10, .555), .60); lp = lupa((0, -.75, 1.36), .52); lp.children[1].hide_render = False; dv = prato('lente', (0, -.70, 1.36), .50, .02, massa('#DDF4EA', digital=0, mancha=.01), rot=(90, 0, 0), chanfro=.004); BC = [bacteria((0, 0, 0), 1.15, c, semente=i + 1) for i, c in enumerate(('#7CC75B', '#F2668B', '#7CC75B', '#F4B92E', '#7CC75B'))]; cocozinho((.0, -.25, .575), 1.6); C = Cam((0, (0, -4.4, 1.62), (0, -.2, 1.14), 70, (0, -.8, 1.35)))
    P = [(-.22, .20), (.20, .22), (0, .0), (-.24, -.20), (.22, -.19)]
    def pose(t):
        C(t); k = cai(t, .02, .35); z0 = 1.36 - .9 * (1 - k); lp.location.z = z0; dv.location.z = z0; lp.rotation_euler = (0, R(3 * SEN(t * 3)), 0)
        for i, (o, (x, z_)) in enumerate(zip(BC, P)): f = t * 9 + i * 1.3; o.location = (x + .03 * SEN(f * .7), -.80, z0 + z_ + .045 * abs(SEN(f))); o.rotation_euler = (0, R(18 * SEN(f)), 0); s = 1.15 * cai(t, .25 + i * .09, .28); o.scale = (max(.001, s),) * 3
    return pose


@cena('31', 45.28)
def c31():
    sala(None, (-.55, .95, 2.42)); T = na_parede(-.18, 1.42, 0, e=1.9, palp=.12); J = juninho((.92, .30, .02), -52, (-.7, .2), (0, 0, 0), {1: [(.33, .02, .84), (.34, -.04, .68), (.33, -.1, .58)], -1: [(-.36, -.18, 1.06), (-.33, -.42, 1.20), (-.28, -.60, 1.30)]}, 'feliz', .20); pl = vazio('plaquinha', (-.02, 1.16, 1.86)); prato('plq', (0, 0, 0), .20, .035, massa('#D8343B', digital=0), pl, rot=(90, 0, 0), chanfro=.01); tijolo('plt', (0, -.024, 0), (.27, .02, .065), massa('#FFFFFF', digital=0), .004, pai=pl, torto=0, cortes=0); pn = braco_vo()
    C = Cam((0, (.14, -4.0, 1.45), (.14, .8, 1.36), 60, (0, .9, 1.4)))
    def pose(t):
        C(t); k = vai(t, .05, .45, 0, 1) - .8 * vai(t, .55, .68, 0, 1); J['raiz'].location.x = 1.02 - .34 * k; encara(T, 0, 0, vai(t, .1, .2, 0, -14)); rosto(T, .8, 0, .02 if t < .6 else .3); rosto(J, -.7, .2, .20 if t < .55 else 0); [boca(J, 'feliz' if t < .55 else 'triste')]
        q = cai(t, .22, .25); pl.scale = (max(.001, q),) * 3; pl.location = (.26, 1.14, 1.62); acena(T, 1, 0, 0, 40 * q); s = min(1, max(0, (t - .42) / .14)); pn.location = (.30 - .02 * (t > .56), -.10, 2.75 - 1.05 * s + .10 * max(0, t - .60)); pn.rotation_euler = (R(-62), 0, R(180)); esconde(pn, t < .40)
    return pose


@cena('32', 46.56)
def c32():
    sala(None); mesa(.70, .1, 2.6, 1.5); toalha((0, -.05, .705), .60); b = braco_luva(); b.scale = (1.5,) * 3; pp = vazio('papel', (0, 0, 0)); bolha('pap', [((0, 0, 0), (.16, .12, .055)), ((.07, .05, .02), (.09, .07, .05)), ((-.08, -.03, .025), (.09, .07, .045))], massa('#FFFFFF', digital=.3), .014, 3, pp, mao=.022); B = bolhas(26, (0, -.05, .74), .055, (.42, .26, .06)); sb = tijolo('sabaob', (.62, .12, .755), (.30, .20, .11), massa('#F78DA8', digital=0, brilho=.8), .045, (0, 0, 18)); sp = vazio('rolo', (-.66, .34, .70)); prato('rlp', (0, 0, .15), .13, .30, massa('#FFFFFF', digital=.2), sp); prato('rlt', (0, 0, .302), .045, .006, massa('#A9623F', digital=0), sp, chanfro=.001); cc = cocozinho((0, -.10, .72), 2.0)
    C = Cam((0, (0, -2.9, 2.05), (0, .0, .82), 60, (0, -.1, .8)))
    def pose(t):
        C(t); x, y = .24 * SEN(t * 13), .07 * CO(t * 13); b.location = (x + .10, y - .16, .84); b.rotation_euler = (R(-22), 0, R(30)); pp.location = (x, y - .02, .77); esconde(cc, t > .30)
        for o, a, c, z_, f, q in B: k = cai(t, .35 + f * .75, .3); o.location = (a, c, z_ + .25 * max(0, t - .9) * f); o.scale = (max(.001, k * q),) * 3
    return pose


@cena('33', 48.11)
def c33():
    cozinha_ = dentro_de_casa(True, (0, 1.95), None, azulejo=(.70, 1.30)); g = pia(); b = g['bico']; F = fio(b, (b[0], b[1], PZ - .1), .034); D = respingo(12, (0, 1.05, PZ + .30), .40, .018); ms = [braco_luva() for _ in range(2)]; PEL = massa('#DDA27C', sss=.2); B = bolhas(22, (0, .92, PZ + .24), .045, (.20, .12, .14))
    for m in ms:
        m.scale = (1.05,) * 3
        for o in m.children_recursive:
            if o.name.startswith(('mao', 'antebraco')): o.data.materials[0] = PEL
            if o.name.startswith(('luva', 'manga')): o.hide_render = True
    C = Cam((0, (0, -2.4, 1.72), (0, 1.0, 1.02), 74, (0, .95, 1.0)))
    def pose(t):
        C(t); corre(F, t); espirra(D, t % .45, 0, PZ + .1); f = SEN(t * 17)
        for m, s in zip(ms, (1, -1)): m.location = (s * (.07 + .015 * f), .86 + s * .05 * f, PZ + .28 + s * .02 * f); m.rotation_euler = (R(-16), R(s * 62), R(s * 26))
        for o, a, c, z_, f_, q in B: k = cai(t, f_ * .4, .25); o.location = (a + .02 * f, c, z_); o.scale = (max(.001, k * q * (1 + .12 * SEN(t * 9 + f_ * 6))),) * 3
    return pose


@cena('34', 49.22)
def c34():
    sala(None); L = apelido('RECIBO', 1.94, -.10, .37); mesa(.52, -.1, 2.3, .8); mq = vazio('maqui', (.30, -.15, .52)); tijolo('mqb', (0, 0, .16), (.56, .42, .32), massa('#12A5A0', brilho=.5), .06, pai=mq); tijolo('mqf', (0, -.03, .33), (.36, .06, .03), massa('#1B1524', digital=0), .006, pai=mq, torto=0); [bola('mqk', (-.15 + .10 * (k % 4), -.215, .20 - .08 * (k // 4)), (.030, .018, .024), massa(('#FFF6E4', '#F4B92E', '#F2668B')[k % 3], digital=0), mq, seg=12) for k in range(8)]
    pa = tijolo('fitap', (.30, -.18, 1.1), (.32, .012, .80), massa('#FFFDF5', digital=.1), .004, torto=.003); ZZ = [tijolo('fital', (.30, -.19, 0), (.23 - .05 * (k % 2), .006, .016), massa('#2A2431', digital=0), .002, torto=0, cortes=0) for k in range(8)]; T = lagartixa((-.42, -.05, .52), (0, 0, 16), pose='pe', e=1.35, palp=.30, maos={1: [(.150, -.050, .340), (.205, -.120, .330)], -1: [(-.130, -.020, .320), (-.150, -.050, .250)]}); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.12), 70, (0, -.1, .9)))
    def pose(t):
        C(t); cair(L, t, .46, .035); k = min(1, t / .95); h = .06 + .78 * k; pa.scale = (1, 1, h / .80); pa.location = (.30, -.18, .85 + h / 2); [(setattr(o, 'location', (.30 + .004 * (-1) ** i, -.19, .85 + h - .08 - .085 * i)), setattr(o, 'hide_render', h - .08 - .085 * i < .04)) for i, o in enumerate(ZZ)]; encara(T, 0, 0, 0); rosto(T, .4 if t < .6 else 0, .3 if t < .6 else 0, pisca(t, (.6,), .30)); acena(T, 1, 0, 14 * abs(SEN(t * 12)), 0); mq.location.z = .52 + forca(t, 70, .006) * (t < .95)
    return pose


@cena('35', 50.46)
def c35():
    dentro_de_casa(True); pa = vazio('nota', (0, -.2, 1.10)); tijolo('ntp', (0, 0, 0), (1.12, .02, 1.75), massa('#FFFDF5', digital=.3), .008, pai=pa, torto=.006); [prato('ntz', (-.52 + k * .116, 0, -.875), .058, .02, massa('#FFFDF5', digital=.3), pa, rot=(90, 0, 0), chanfro=.002, seg=4) for k in range(10)]; TX = massa('#2A2431', digital=0); VM = massa('#D8343B', digital=0)
    letras('JANTA', (0, -.02, .66), .21, VM, FONTE, (90, 0, 0), .010, pa); [tijolo('ntt', (-.48 + k * .096, -.012, .50), (.055, .008, .016), TX, .002, pai=pa, torto=0, cortes=0) for k in range(11)]; Ls = []
    for i, (a, z_) in enumerate((('BARATA', .30), ('ARANHA', .0), ('MOSCA', -.30))): Ls.append(letras(a, (-.12, -.02, z_), .145, TX, FONTE, (90, 0, 0), .006, pa))
    ic = [barata((.40, -.02, .30), (90, 180, 0), .85, pa), aranha((.40, -.05, .0), (90, 180, 0), .55, pa)['raiz'], mariposa((.40, -.05, -.30), 1.1, '#CFE3F2', pa)['raiz']]; ic[2].rotation_euler = (R(90), R(180), 0); [tijolo('ntt', (-.48 + k * .096, -.012, -.47), (.055, .008, .016), TX, .002, pai=pa, torto=0, cortes=0) for k in range(11)]; ls = letras('R$ 0,00', (0, -.02, -.64), .19, VM, FONTE, (90, 0, 0), .010, pa); C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.10), 78, (0, -.2, 1.1)))
    def pose(t):
        C(t); pa.location.z = 1.10 + .9 * (1 - cai(t, -.08, .32)); pa.rotation_euler = (R(-3), 0, R(3 * SEN(t * 4)))
        for i, (a, b) in enumerate(zip(Ls, ic)): k = cai(t, .12 + i * .17, .2); a.scale = (max(.001, k),) * 3; b.scale = (max(.001, k * (.85, .55, 1.1)[i]),) * 3
        ls.scale = (max(.001, cai(t, .66, .25)),) * 3
    return pose


# ---------- 51 a 64 s: o estômago, a barata e a demissão ----------
def lag_mini(loc, vira=0, e=1.0, **k): T = lagartixa(loc, (0, 0, vira), pose='pe', e=e, **k); return T
def copia(T, loc, vira=0):
    """Cópia leve da lagartixa inteira (mesma massinha, outro lugar). Devolve raiz e nomes principais."""
    mapa = {}
    for o in [T['raiz'], *T['raiz'].children_recursive]:
        q = o.copy(); bpy.context.scene.collection.objects.link(q); mapa[o] = q
    for o, q in mapa.items():
        if o.parent in mapa: q.parent = mapa[o.parent]; q.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    r = mapa[T['raiz']]; r.location = loc; r.rotation_euler = (0, 0, R(vira)); N = {k: ({a: mapa[b] for a, b in v.items()} if isinstance(v, dict) else [mapa[b] for b in v] if isinstance(v, list) else mapa.get(v) if v is not None else None) for k, v in T.items() if k != 'giro'}
    for a, b in zip(N['olhos'], N['palp']): PARES.append((a, b))
    return N


@cena('36', 51.57)
def c36():
    sala(None); T = lag_mini((0, .10, .30), 0, 2.3, rabo=False, palp=.10, maos={1: [(.140, .0, .330), (.165, -.030, .250)], -1: [(-.140, .0, .330), (-.165, -.030, .250)]}); rx = vazio('raiox', (0, -.42, .86)); AZ = emissao('#17305E', .35); tijolo('rxt', (0, 0, 0), (.80, .03, .80), AZ, .02, pai=rx, torto=0); CR = massa('#FFF6E4', brilho=.6); [tijolo('rxm', p, t_, CR, .02, pai=rx) for p, t_ in (((0, 0, .43), (.98, .10, .09)), ((0, 0, -.43), (.98, .10, .09)), ((.45, 0, 0), (.09, .10, .9)), ((-.45, 0, 0), (.09, .10, .9)))]
    [rolinho('rxa', [(s * .50, 0, -.2), (s * .60, 0, .0), (s * .50, 0, .2)], .025, massa('#D8343B', digital=0), rx) for s in (1, -1)]; ES = emissao('#9FE3FF', .9); rolinho('rxe', [(-.06, -.02, .40), (-.05, -.02, .26), (-.20, -.02, .16), (-.26, -.02, -.06), (-.12, -.02, -.24), (.12, -.02, -.22), (.24, -.02, -.06), (.22, -.02, .08), (.05, -.02, .10), (.0, -.02, .26), (.02, -.02, .40)], .016, ES, rx)
    B1 = [barata((x, -.03, z_), (90, r, 0), .62, rx) for x, z_, r in ((-.12, -.02, 150), (.08, -.10, 40), (.0, .03, 260))]; A1 = aranha((-.03, -.05, -.15), (90, 0, 0), .34, rx)
    for o in [o for b in B1 for o in b.children_recursive]:
        if o.name.startswith(('bacorpo', 'bacab', 'baant', 'bapata')): o.data.materials[0] = ES
    C = Cam((0, (0, -4.4, 1.25), (0, 0, 1.12), 76, (0, -.3, 1.1)))
    def pose(t):
        C(t); k = cai(t, .10, .40); rx.location.z = 2.6 - 1.74 * k; [setattr(b, 'rotation_euler', (R(90), R(r + 26 * SEN(t * 9 + i)), 0)) for i, (b, r) in enumerate(zip(B1, (150, 40, 260)))]; anda_ar(A1, t, 14, 16); encara(T, 14 * vai(t, .6, .75, 0, 1), 0, 0); rosto(T, 0, -.8 * vai(t, .6, .7, 0, 1), pisca(t, (.6, 1.3), .08))
    return pose


@cena('37', 53.28)
def c37():
    sala(None); T = lag_mini((0, .1, .02), 0, 1.45, palp=.24, rabo=False); N = [T] + [copia(T, (x, y, .02)) for x, y in ((-.50, .35), (.50, .35), (-.27, .95), (.27, .95), (-.80, 1.05), (.80, 1.05))]; CO_ = ('#2FA84F', '#FFD42E', '#2D5FC4'); [prato('bandeir', (-1.35 + k * .27, 1.36 - .02 * (k % 2), 1.93 - .10 * SEN(M.pi * k / 10)), .13, .012, massa(CO_[k % 3], digital=0), rot=(90, 180, 0), r2=.13, chanfro=.001, seg=3) for k in range(11)]
    rolinho('cordab', [(-1.7, 1.37, 2.05), (0, 1.36, 1.94), (1.7, 1.37, 2.05)], .010, massa('#FFFFFF', digital=0)); bd = vazio('bandeira', (0, -.45, .62)); tijolo('bdv', (0, 0, 0), (.92, .02, .62), massa('#2FA84F', digital=.3), .006, pai=bd, torto=.004); lz = prato('bdl', (0, -.014, 0), .27, .012, massa('#FFD42E', digital=0), bd, rot=(90, 0, 0), chanfro=.002, seg=4); lz.scale = (1.42, 1, 1); prato('bda', (0, -.026, 0), .130, .010, massa('#2D5FC4', digital=0), bd, rot=(90, 0, 0), chanfro=.002)
    C = Cam((0, (0, -5.2, 1.55), (0, .2, .98), 68, (0, .1, .7)))
    def pose(t):
        C(t); k = cai(t, .35, .35); bd.location = (0, -.45, -.5 + .80 * k); bd.rotation_euler = (R(-6), 0, R(3 * SEN(t * 5)))
        for i, n in enumerate(N): n['raiz'].location.z = .02 + pulo((t + i * .07) % .5, .0, .26, .07); rosto(n, .5 * SEN(t * 3 + i), 0, pisca(t, (.3 + i * .17,), .22))
    return pose


@cena('38', 54.99)
def c38():
    sala(None); BP = vazio('bucho', (0, -.1, .75)); RS = massa('#F2838F'); rolinho('bcp', [(CO(R(a)) * .62, .10, SI(R(a)) * .60) for a in range(120, 421, 20)], .085, RS, BP); rolinho('bce', [(-.31, .10, .52), (-.24, .10, .72), (-.26, .10, .95)], .070, RS, BP); rolinho('bcd', [(.31, .10, .52), (.10, .10, .60), (.02, .10, .95)], .070, RS, BP); prato('bcf', (0, .16, 0), .60, .04, massa('#B8475A', digital=.4), BP, rot=(90, 0, 0)); rd = random.Random(9); BR_ = []
    for i in range(20): r = i // 5; x = (-.34 + .17 * (i % 5)) * (1 - .12 * abs(r - 1.2)) + rd.uniform(-.02, .02); BR_.append((barata((0, 0, 0), (90, 0, 0), .98, None, i % 2 == 0), x + rd.uniform(-.03, .03), .36 + .21 * r + rd.uniform(-.03, .03), rd.uniform(-85, 85)))
    ol = [olho('oz%d' % s, (s * .22, -.02, .98), .11, None, (0, -.6)) for s in ()]; C = Cam((0, (0, -5.0, 1.25), (0, 0, 1.02), 76, (0, -.2, .8)))
    def pose(t):
        C(t); amassa(BP, t, 1.10, .08, .35)
        for i, (o, x, z_, r) in enumerate(BR_): t0 = .02 + i * .052; q = max(0, t0 + .25 - t); o.location = (x * min(1, 1.2 - q * 2) if q else x, -.12 - .02 * (i % 3), z_ + 7 * q * q + 2 * q); o.rotation_euler = (R(90), R(r + 400 * q + 10 * SEN(t * 13 + i)), 0); esconde(o, t < t0 - .1)
    return pose


@cena('39', 56.83)
def c39():
    sala(None); T = lag_mini((0, 0, .02), 0, .92, palp=.30, rabo=False, maos={1: [(.120, -.020, .420), (.150, -.040, .560)], -1: [(-.120, -.010, .310), (-.135, -.040, .240)]}); T2 = lag_mini((0, 0, .02), 0, .92, palp=.44, rabo=False, boca='reta', maos={1: [(.120, -.010, .310), (.135, -.040, .240)], -1: [(-.120, -.010, .310), (-.135, -.040, .240)]})
    for s in (1, -1):
        for k in (0, 1): rolinho('pernaar', [(s * (.030 + .03 * k), -.158, -.030), (s * (.075 + .04 * k), -.215, -.012 + .02 * k), (s * (.110 + .05 * k), -.215, -.085)], .0085, massa('#8E5630', digital=0), T['cabeca'], raios=[1.2, 1, .5])
    G = [(x, y) for y in (.95, .35, -.30) for x in (-.50, 0, .50)]; SIM = {0, 4, 5, 6}; N = []; a, b = T, T2; ua = ub = True
    for i, (x, y) in enumerate(G):
        z_ = .02 + (1.06 if y > .9 else .52 if y > 0 else 0)
        if i in SIM: n = T if ua else copia(T, (x, y, z_)); ua = False
        else: n = T2 if ub else copia(T2, (x, y, z_)); ub = False
        n['raiz'].location = (x, y, z_); N.append((n, z_, i in SIM))
    tijolo('degrau', (0, .38, .26), (2.4, .56, .52), massa('#12A5A0'), .03); tijolo('degrau', (0, .98, .53), (2.4, .60, 1.06), massa('#0E8E8A'), .03); C = Cam((0, (0, -5.4, 1.75), (0, .2, .98), 74, (0, 0, .8)))
    def pose(t):
        C(t)
        for i, (n, z_, s) in enumerate(N): k = cai(t, .28 + .06 * i, .3) if s else 0; n['raiz'].location.z = z_ + (pulo(t, .28 + .06 * i, .28, .10) if s else 0); rosto(n, (.0 if s else .7 * (1 if i % 3 == 0 else -1)), 0, .10 if s else .46); s and acena(n, 1, 0, R(1) * 0 + 130 * (1 - min(1, k)), 0)
    return pose


@cena('40', 58.98)
def c40():
    sala((-.60, 2.28), (.62, .95, 2.42)); J = juninho((0, .20, .02), 0, (0, 0), (0, 0, 0), {1: [(.40, -.02, 1.06), (.42, -.06, 1.26), (.24, -.06, 1.30)], -1: [(-.40, -.02, 1.06), (-.42, -.06, 1.26), (-.24, -.06, 1.30)]}, 'reta', .98); T = na_parede(-.52, 1.55, 0, e=1.0, rabo=False, palp=.4); C = Cam((0, (0, -3.7, 1.35), (0, .1, 1.18), 80, (0, .0, 1.2)))
    nt = [letras(x, (0, 0, 0), .20, massa('#FFE27A', digital=0), FONTE, (88, 0, 0), .014) for x in ('LÁ', 'LÁ', 'LÁ')]
    def pose(t):
        C(t); cab(J, -6, 0, 22 * SEN(t * 9)); boca(J, 'feliz' if int(t * 8) % 2 else 'reta'); J['raiz'].rotation_euler = (0, R(4 * SEN(t * 9)), 0); encara(T, 0, 0, 0)
        for i, o in enumerate(nt): u = (t * .9 + i / 3) % 1; o.location = ((-.62, .60, .10)[i] + .06 * SEN(u * 8), -.30, 1.45 + .75 * u); s = max(.001, SEN(u * M.pi)); o.scale = (s,) * 3
    return pose


def copo_parede(e=1.0):
    """Copo de boca para a parede: aro, parede fina (aros claros) e fundo, para ver quem está dentro."""
    g = vazio('copop', (0, 0, 0), esc=e); V = liso('#BFE9F7', .06, coat=1); rolinho('cpa', [(CO(a) * .52, 0, SI(a) * .52) for a in [k * M.tau / 24 for k in range(24)]], .040, V, g, fechado=True); rolinho('cpb', [(CO(a) * .42, -.62, SI(a) * .42) for a in [k * M.tau / 24 for k in range(24)]], .036, V, g, fechado=True)
    for k in range(10): a = k * M.tau / 10; rolinho('cpl', [(CO(a) * .52, 0, SI(a) * .52), (CO(a) * .47, -.31, SI(a) * .47), (CO(a) * .42, -.62, SI(a) * .42)], .011, V, g)
    return g


@cena('41', 60.49)
def c41():
    sala(None); T = na_parede(0, 1.36, 0, e=1.5, rabo=False, palp=0); g = copo_parede(1.25); po = poeira([(-.5, 1.2), (.5, 1.2), (0, 1.15)]); C = Cam((0, (.35, -3.3, 1.55), (0, 1.3, 1.36), 86, (0, 1.2, 1.4)))
    def pose(t): C(t); k = min(1, t / .30) ** 2; g.location = (.5 * (1 - k), 1.46 - 2.0 * (1 - k), 1.34 + .4 * (1 - k)); amassa(g, t, .30, .06, .3, 1.25); x = forca(t, 26, .10) * (t > .34) * (t < .7); anda_l(T, x, 1.36, 0); encara(T, 0, 0, 0); rosto(T, vai(t, .5, .6, .7, -.7), 0, 0 if t < .7 else .3); fala(T, 'aberta' if t < .3 else 'triste'); sobe_po(po, t, .30, 1.2, 1.3, .4)
    return pose


@cena('42', 61.32)
def c42():
    sala(None); T = na_parede(0, 1.36, 0, e=1.5, rabo=False, palp=.36, boca='triste'); g = copo_parede(1.25); g.location = (0, 1.46, 1.34); pp = tijolo('papelao', (0, 1.462, 1.34), (1.62, .018, 1.62), massa('#FFF1C9', digital=.3), .006, torto=.003); C = Cam((0, (.35, -3.3, 1.55), (0, 1.3, 1.36), 86, (0, 1.2, 1.4))); [setattr(o, 'hide_render', False) for o in ()]
    lt = [tijolo('listrap', (0, 0, 0), (1.3, .006, .025), massa('#7FB2E5', digital=0), .002, pai=pp, loc=None) if False else None for _ in range(1)]
    def pose(t):
        C(t); k = vai(t, .15, .55, 0, 1); pp.location.x = 1.9 * (1 - k); b = pulo(t, .15, .45, 1); anda_l(T, 0, 1.36 + .05 * b, 0, 1.450 - .02 * k); [acena(T, s, 0, 0, s * 26 * abs(SEN(t * 26)) * (b > 0)) for s in (1, -1)]; encara(T, 0, 0, 0); rosto(T, .8 if t < .5 else 0, -.5 if t < .5 else 0, .10 if t < .55 else .44); y = -.55 * vai(t, .66, .9, 0, 1); g.location.y = 1.46 + y; pp.location.y = 1.462 + y; T['raiz'].location.y += y
    return pose


@cena('43', 62.24)
def c43():
    quintal(True, roupa=False, cob=False); pt = vazio('portao', (0, 1.40, 0)); tijolo('ptv', (0, 0, .95), (.92, .06, 1.90), emissao('#FFD98A', .75), .01, pai=pt, torto=0, cortes=0); [tijolo('ptm', p, t_, massa('#FFF6E4'), .02, pai=pt) for p, t_ in (((-.50, -.02, .95), (.10, .14, 2.0)), ((.50, -.02, .95), (.10, .14, 2.0)), ((0, -.02, 1.95), (1.10, .14, .10)))]; J = juninho((0, 1.05, .02), 0, (0, 0), (0, 0, 0), {1: [(.32, -.18, .92), (.30, -.42, .96), (.26, -.60, 1.02)], -1: [(-.33, .0, .84), (-.34, -.06, .68), (-.33, -.1, .58)]}, 'feliz', .40); T = lagartixa((0, 0, 1), pose='pe', e=1.35, rabo=False, palp=0, boca='aberta', maos={1: [(.150, -.02, .44), (.21, -.05, .54)], -1: [(-.150, -.02, .44), (-.21, -.05, .54)]}); ml = vazio('mala', (0, 0, 0)); tijolo('mlb', (0, 0, 0), (.30, .13, .22), massa('#8E4F33'), .035, pai=ml); rolinho('mla', [(-.06, 0, .11), (0, 0, .17), (.06, 0, .11)], .014, massa('#5B3B3A', digital=0), ml)
    C = Cam((0, (0, -4.6, 1.30), (0, .3, .98), 72, (0, .0, .9)))
    def pose(t): C(t); u = min(1, t / .62); T['raiz'].location = (.10 * SEN(u * 3), .55 - 1.35 * u, .55 + 1.75 * u * (1.10 - u)); T['raiz'].rotation_euler = (R(-330 * u), 0, R(16 * u)); T['cabeca'].rotation_euler = (0, 0, 0); [acena(T, s, 0, s * 30 * SEN(t * 40), 0) for s in (1, -1)]; ml.location = (.42 * u + .1, .45 - 1.0 * u, .75 + 1.6 * u * (1.05 - u)); ml.rotation_euler = (R(200 * u), R(120 * u), 0); cab(J, 4, 0, 0)
    return pose


@cena('44', 63.08)
def c44():
    rua_noite(); muro(1.1, .9); L = apelido('DEMISSÃO', 1.92, -.10, .272); T = lagartixa((0, -.25, .02), (0, 0, 0), pose='pe', e=1.85, rabo=False, palp=.46, boca='triste', maos={1: [(.150, -.060, .290), (.105, -.150, .235)], -1: [(-.150, -.060, .290), (-.105, -.150, .235)]}); cx = vazio('caixa', (0, -.62, .43)); PP = massa('#C9935A', digital=.5); [tijolo('cxl', p, t_, PP, .012, pai=cx) for p, t_ in (((0, -.15, 0), (.50, .025, .26)), ((0, .15, 0), (.50, .025, .26)), ((.25, 0, 0), (.025, .30, .26)), ((-.25, 0, 0), (.025, .30, .26)), ((0, 0, -.12), (.50, .30, .025)))]; prato('cxv', (-.13, 0, .12), .055, .10, massa('#D8673F'), cx, r2=.07); [rolinho('cxf', [(-.13, 0, .16), (-.13 + .05 * s, 0, .26), (-.13 + .09 * s, -.02, .31)], .018, massa('#3E8E4A', digital=0), cx, raios=[.8, 1.1, .2]) for s in (-1, 0, 1)]; tijolo('cxp', (.11, -.04, .16), (.17, .02, .21), massa('#FFFFFF', digital=0), .006, (-10, 0, -8), cx, torto=0); silhueta(cx, .32, '#F79A70', (.11, -.060, .17))
    CH = particulas(46, liso('#A9D8F5', .1), (.007, .007, .050), ((-1.4, 1.4), (-1.6, .8), (0, 0)), 4); C = Cam((0, (0, -5.3, 1.40), (0, 0, 1.08), 68, (0, -.4, .8)))
    def pose(t): C(t); cair(L, t, .44, .035); chuva(CH, t, 5.5, -.25); encara(T, 10, 0, 4 * SEN(t * 3)); rosto(T, 0, -.5, pisca(t, (.8,), .46)); T['raiz'].location.z = .02 - .02 * abs(SEN(t * 4))
    return pose


# ---------- 64 a 84 s: a casa sem vigia e a aranha ----------
def penumbra(f=.55):
    """Luz mais baixa no cômodo (sem canto preto): céu e sol pela metade."""
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .95 * f
    for o in bpy.context.scene.objects:
        if o.type == 'LIGHT' and o.name.startswith('sol'): o.data.energy *= f
        elif o.type == 'LIGHT' and o.name.startswith('area'): o.data.energy *= f


@cena('45', 64.39)
def c45():
    sala((-.50, 2.18)); penumbra(.62); cd = vazio('cadeira', (.12, .55, .02), rot=(0, 0, -14)); MD = massa('#A9623F'); [tijolo('cdp', (x, y, .22), (.06, .06, .44), MD, .012, pai=cd) for x in (-.22, .22) for y in (-.20, .20)]; tijolo('cda', (0, 0, .46), (.54, .50, .07), massa('#D8343B'), .03, pai=cd); [tijolo('cde', (x, .22, .78), (.06, .06, .62), MD, .012, pai=cd) for x in (-.22, .22)]; tijolo('cdt', (0, .22, 1.00), (.52, .05, .20), MD, .02, pai=cd); q = quepe(cd, (0, -.02, .50), e=2.0)
    cr = vazio('cracha0', (.24, .72, 1.02)); cp = letras('VAGO', (0, 1.36, 1.42), .22, massa('#FFF6E4', digital=0), FONTE, (90, 0, 0), .02) if False else None; ln = vazio('lanterna', (-.40, .10, .05), rot=(0, 90, 24)); prato('lna', (0, 0, 0), .05, .28, massa('#2A2431', digital=0), ln); prato('lnb', (0, 0, .17), .075, .08, massa('#F4B92E', digital=0), ln, r2=.055); tijolo('teia', (0, 0, -5), (.1, .1, .1), MD, .01); po = folhas_ = particulas(5, massa('#C98544', digital=0), (.045, .012, .030), ((0, 0), (-.5, .3), (.1, .45)), 7)
    lu = area((-.5, 1.3, 2.3), (.15, .3, .3), .5, 26, '#cfe0ff'); lu.name = 'luzjan'; C = Cam((0, (0, -4.8, 1.25), (0, .4, 1.02), 72, (0, .5, .8)))
    def pose(t): C(t); folhas(po, t, 1.0, 3.2); q.rotation_euler = (R(-8), 0, R(3 * SEN(t * 2)))
    return pose


@cena('46', 66.79)
def c46():
    sala(None); penumbra(.66); cama((.0, .30, .02)); g = vazio('cg', (0, .3, .02)); J = juninho((0, .60, -.52), 0, (0, 0), (-20, 0, 8), palp=.97, boca='feliz'); edredom(g); A = aranha((.0, 1.44, 2.75), (0, 0, 0), 2.0); A['raiz'].rotation_euler = (R(90), 0, 0); Z = zzz((0, 0, 0), 3, .15); area((0, -2.6, 2.6), (0, 1.4, 1.8), .8, 34, '#cfe0ff'); C = Cam((0, (0, -5.2, 1.70), (0, .4, 1.36), 66, (0, 1.0, 1.6)))
    def pose(t): C(t); z_ = 3.05 - .98 * min(1, t / 1.9); A['raiz'].location = (.05 * SEN(t * 4), 1.44, z_); anda_ar(A, t, 14, 13); cab(J, -20 + 2 * SEN(t * 3), 0, 8); sobe_z(Z, t, (.34, .0, .92))
    return pose


@cena('47', 69.08)
def c47():
    sala(None, (0, 1.05, 2.62), forca_=80); penumbra(.75); v = vo((0, .35, .02), 0, (0, 0), (0, 0, 0), 'cintura', 'reta', sol=True); lt = v['sol']; [setattr(o, 'hide_render', True) for o in lt]; o2 = braco_vo(); C = Cam((0, (0, -3.9, .95), (0, .3, 1.02), 78, (0, .2, 1.1)), (1.15, (0, -2.4, 1.22), (0, .3, 1.16), 72, (0, .1, 1.15)))
    def pose(t):
        C(t); esconde(o2, True); k = vai(t, 1.38, 1.52, 0, 1); [setattr(o, 'hide_render', t < 1.46) for o in lt]; v['raiz'].location = (0, .75 - .40 * min(1, t / .8), .02); anda_vo(v, t, 13, 20 if t < .8 else 0); cab(v, 10 - 12 * vai(t, 1.15, 1.45, 0, 1), 0, 0); rosto(v, 0, 0, .44)
    return pose


@cena('48', 71.22)
def c48():
    quintal(True, roupa=False, cob=False); fr = vazio('vao', (0, 1.42, 0)); tijolo('vaol', (0, .02, .95), (1.02, .05, 1.92), emissao('#FFD27A', 1.0), .01, pai=fr, torto=0, cortes=0); CR = massa('#FFF6E4'); [tijolo('vaom', p, t_, CR, .02, pai=fr) for p, t_ in (((-.56, -.04, .97), (.11, .16, 2.05)), ((.56, -.04, .97), (.11, .16, 2.05)), ((0, -.04, 1.99), (1.23, .16, .11)))]; dr = vazio('portaf', (-.50, 1.36, 0)); tijolo('drf', (.50, -.03, .95), (.98, .05, 1.88), massa('#12A5A0'), .02, pai=dr); bola('drm', (.88, -.08, .92), .04, ouro(), dr)
    v = vo((.0, 1.05, .02), 0, (0, -.4), (6, 0, 0), {1: [(.36, .02, .66), (.34, -.04, .5), (.33, -.08, .4)], -1: [(-.40, .04, .86), (-.52, -.02, .92), (-.60, -.04, .96)]}, 'reta', sol=True); v['raiz'].scale = (.95,) * 3; T = lagartixa((0, -1.25, .02), (0, 0, 180), pose='pe', e=1.15, rabo=False, maos={1: [(.140, -.0, .330), (.095, -.04, .255)], -1: [(-.140, .0, .330), (-.095, -.04, .255)]}); T2 = lagartixa((0, -.95, .02), (0, 0, 0), pose='pe', e=1.35, rabo=False, palp=.34, maos={1: [(.150, .0, .330), (.095, -.050, .250)], -1: [(-.150, .0, .330), (-.095, -.050, .250)]}); lz = area((0, .9, 1.5), (0, -1.2, .4), .8, 60, '#FFC766'); lz.name = 'luzporta'
    C = Cam((0, (0, -5.6, 1.05), (0, .4, 1.05), 72, (0, 0, .9)))
    def pose(t):
        C(t); a = -112 * vai(t, .05, .55, 0, 1); dr.rotation_euler = (0, 0, R(a)); lz.data.energy = 6 + 70 * vai(t, .05, .5, 0, 1); esconde(v, t < .10); esconde(T, True); q = vai(t, .95, 1.15, 0, 1); T2['raiz'].rotation_euler = (0, 0, R(180 * (1 - q))); T2['raiz'].location = (0, -.95, .02); encara(T2, 0, 0, 0, (SEN(R(180 * (1 - q))) , -CO(R(180 * (1 - q))) - 1e-4, 0)); rosto(T2, 0, 0, .42); cab(v, 8, 0, 0)
    return pose


@cena('49', 72.97)
def c49():
    limpar(); PARES.clear(); dentro_de_casa(False, cor_='#D7ECF2', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC']); T = lag_mini((0, 0, .02), 0, .84, palp=.22, rabo=False); N = [T]; P = [(x, y) for y in (.05, .52, 1.0) for x in (-.54, -.18, .18, .54)]
    for i, (x, y) in enumerate(P):
        z_ = .02 + (0, .46, .92)[i // 4]
        if i == 0: T['raiz'].location = (x, y, z_)
        else: N.append(copia(T, (x, y, z_)))
    tijolo('degrau', (0, .56, .23), (2.5, .46, .46), massa('#8FC9D6'), .02); tijolo('degrau', (0, 1.04, .46), (2.5, .50, .92), massa('#7ABBCB'), .02); LT = letreiro('12', (0, .2, 2.06), .50, FONTE, (86, 0, 0))[1]; F = [vazio('beq', (s * .50, -.75, .02)) for s in (1, -1)]
    for f, c in zip(F, ('#F2668B', '#7CC75B')): prato('bqb', (0, 0, .11), .17, .22, massa(c, digital=0, brilho=.9), f, r2=.075, chanfro=.02); prato('bqg', (0, 0, .28), .055, .16, liso('#DFF5FB', .05, coat=1), f); [bola('bqo', (.04 * (j - 1), -.02, .42 + .09 * j), .030 + .008 * j, massa(c, digital=0, brilho=.9), f, seg=12) for j in range(3)]
    C = Cam((0, (0, -5.4, 1.55), (0, .3, .98), 72, (0, .1, .8)))
    def pose(t):
        C(t)
        for i, n in enumerate(N): z0 = .02 + (0, .46, .92)[i // 4]; q = max(0, .06 + .04 * i + .2 - t); n['raiz'].location.z = z0 + 6 * q * q + 3 * q; rosto(n, 0, 0, pisca(t, (.7,), .24)); esconde(n, t < .04 * i)
        cair(LT, t, .92, .08, 1.0)
    return pose


@cena('50', 74.32)
def c50():
    limpar(); PARES.clear(); dentro_de_casa(False, cor_='#D7ECF2', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC']); A = aranha((.47, -.30, .17), (0, 0, -66), 1.45); T = lagartixa((-.50, -.22, .02), (0, 0, 70), pose='plana', e=1.5, rabo=False, palp=.44, boca='reta', cabeca=(-8, 0, -14)); T2 = lagartixa((0, .15, .02), (0, 0, 0), pose='plana', e=2.1, rabo=False, palp=.46, boca='reta', cabeca=(-14, 0, 0)); fn = particulas(4, massa('#C98544', digital=0), (.05, .05, .05), ((0, 0), (-1.0, -.4), (.08, .16)), 3); C = Cam((0, (.03, -4.6, .85), (.03, -.2, .40), 52, (0, -.4, .3)), (.80, (0, -2.6, .50), (0, 0, .42), 88, (0, -.3, .4)))
    def pose(t): C(t); anda_ar(A, t, 7, 7); A['raiz'].location.z = .17 + .012 * SEN(t * 7); esconde(A, t >= .80); esconde(T, t >= .80); esconde(T2, t < .80); rosto(T, .7, 0, .46); rosto(T2, 0, 0, .46 if t < 1.05 else .56); [setattr(q, 'rotation_euler', (0, 0, R(5 * SEN(t * 6)))) for X in (T, T2) for q in X['bracos'].values()]; folhas(fn, t, 1.6, 3.2)
    return pose


@cena('51', 75.60)
def c51():
    limpar(); PARES.clear(); dentro_de_casa(False, cor_='#D7ECF2', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC']); T = lag_mini((0, 0, .02), 0, .84, palp=.60, rabo=False, maos={1: [(.120, -.050, .270), (.055, -.120, .205)], -1: [(-.120, -.050, .270), (-.055, -.120, .205)]}); PA = vazio('pernocas', (0, 0, 0), T['cabeca'])
    for s in (1, -1):
        for k in (0, 1): rolinho('pernaar', [(s * (.030 + .03 * k), -.158, -.030), (s * (.085 + .04 * k), -.225, -.005 + .02 * k), (s * (.125 + .05 * k), -.225, -.095)], .0100, massa('#7A4424', digital=0), PA, raios=[1.2, 1, .5])
    T['pern'] = PA; N = [T]; P = [(x, y) for y in (.05, .52, 1.0) for x in (-.54, -.18, .18, .54)]
    for i, (x, y) in enumerate(P):
        z_ = .02 + (0, .46, .92)[i // 4]
        if i == 0: T['raiz'].location = (x, y, z_)
        else: N.append(copia(T, (x, y, z_)))
    tijolo('degrau', (0, .56, .23), (2.5, .46, .46), massa('#8FC9D6'), .02); tijolo('degrau', (0, 1.04, .46), (2.5, .50, .92), massa('#7ABBCB'), .02); C = Cam((0, (0, -5.0, 1.55), (0, .3, .92), 74, (0, .1, .7)))
    def pose(t):
        C(t)
        for i, n in enumerate(N): b = SEN(t * 19 + i * .5); n['cabeca'].rotation_euler = (R(4 + 5 * b), 0, 0); n['pern'].scale = (1, max(.02, 1 - .95 * vai(t, .72, .95, 0, 1)), 1); esconde(n['pern'], t > .92); rosto(n, 0, 0, .40 if t < .95 else .74); n['raiz'].scale = (.84, .84, .84 * (1 + .03 * b * (t < .9)))
    return pose


# ---------- 76 a 84 s: a caçada e o adicional ----------
def lab(): limpar(); PARES.clear(); dentro_de_casa(False, cor_='#D7ECF2', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC'])


@cena('52', 76.91)
def c52():
    sala((-.60, 2.28)); A = aranha((0, -.25, .16), (0, 0, 0), 1.5); T = lagartixa((0, 0, .02), pose='plana', e=1.15, rabo=False, palp=.10, cabeca=(-10, 0, 0)); po = poeira([(-.5, -.4), (.5, -.4), (.4, .2), (-.4, .2)]); C = Cam((0, (0, -3.0, 2.9), (0, -.25, .22), 60, (0, -.3, .3)))
    def pose(t): C(t); a = -2.2 - t * 9.5; r = .52; T['raiz'].location = (r * CO(a), -.25 + r * .95 * SI(a), .02); T['raiz'].rotation_euler = (0, 0, a - M.pi + R(12)); corre_l(T, t, 46, 34); T['cabeca'].rotation_euler = (R(-6), 0, R(-30)); rosto(T, -.6, 0, .06); A['raiz'].rotation_euler = (0, 0, a * .82 + 1.9); anda_ar(A, t, 24, 14); [sobe_po([p], (t + i * .2) % .8, 0, .9, .04, .4) for i, p in enumerate(po)]
    return pose


@cena('53', 77.75)
def c53():
    sala((-.60, 2.28)); A = aranha((.12, -.30, .20), (0, 0, 62), 2.0); T = lagartixa((-.78, -.10, .02), (0, 0, 78), pose='plana', e=1.75, rabo=False, palp=.10, cabeca=(-6, 0, 0)); st = [rolinho('estalo', [(0, 0, .14), (0, 0, .30)], .022, massa('#FFFFFF', digital=0), loc=(-.14, -.62, .52), rot=(0, a, 0), raios=[.4, 1]) for a in (-80, -40, 0, 40, 80)]; C = Cam((0, (-.10, -4.2, .95), (-.10, -.2, .54), 54, (0, -.4, .3)))
    def pose(t):
        C(t); k = min(1, max(0, (t - .36) / .20)) ** 2; T['raiz'].location = (-.92 + .30 * k, -.22 - .06 * k, .02 + .10 * SEN(k * M.pi)); T['cabeca'].rotation_euler = (R(-6 - 18 * SEN(k * M.pi)), 0, 0); fala(T, 'aberta' if .28 < t < .56 else 'reta'); rosto(T, .4, 0, .04 if t < .55 else .52); [setattr(q, 'rotation_euler', (0, 0, R(s * 22 * k))) for s, q in T['bracos'].items()]
        x = forca(t, 60, .018) * (t > .56); A['raiz'].location = (.16 + x, -.30, .20 + .05 * abs(SEN(t * 26)) * (t > .56)); anda_ar(A, t, 34 if t > .56 else 6, 22 if t > .56 else 6)
        for o in st: o.hide_render = not .54 < t < .78; o.scale = (1, 1, .6 + 2.6 * max(0, t - .54))
    return pose


@cena('54', 79.27)
def c54():
    dentro_de_casa(True, cor_='#8E8FE8'); A = aranha((0, .15, .62), (22, 0, 0), 5.2); D = gota(None, (0, 0, 0), .040); ol = [o for o in A['raiz'].children if o.name.startswith('arolho')]; T = lagartixa((0, -1.05, .02), pose='pe', e=.8, rabo=False, palp=0, boca='triste', maos={1: [(.120, -.050, .420), (.060, -.120, .430)], -1: [(-.120, -.050, .420), (-.060, -.120, .430)]}); area((0, -2.8, 2.4), (0, .1, .9), 1.2, 60, '#ffe2c4'); C = Cam((0, (0, -4.0, 1.05), (0, 0, .92), 68, (0, -.4, .9)))
    qs = [o for o in A['raiz'].children if o.name.startswith('arqui')]
    def pose(t):
        C(t); k = vai(t, 0, 1.4, 0, 1); A['raiz'].location = (0, .15 - .28 * k, .62 + .03 * SEN(t * 5)); [setattr(q, 'rotation_euler', (0, R((1 if i else -1) * 6 * abs(SEN(t * 9))), 0)) for i, q in enumerate(qs)]; anda_ar(A, t, 5, 5); bpy.context.view_layer.update(); w = A['raiz'].matrix_world @ Vector((.012, -.118, .016)); u = (t % .9) / .9; q = min(1, u * 2.2); D.location = (w.x, w.y, w.z - .03 - (0 if u < .5 else 3.2 * (u - .5) ** 2)); D.scale = (max(.001, q),) * 3
        T['raiz'].location.x = forca(t, 48, .012); encara(T, 0, 0, 0); rosto(T, 0, .8, 0)
    return pose


@cena('55', 81.19)
def c55():
    sala(None); L = apelido('ADICIONAL DE|PERICULOSIDADE', 1.94, -.10, .180); T = lag_mini((-.10, -.10, .02), 6, 1.95, rabo=False, palp=.34, maos={1: [(.150, -.060, .330), (.195, -.150, .335)], -1: [(-.140, .010, .300), (-.075, -.050, .250)]}); NT = []
    for i in range(7): g = vazio('cedula', (0, 0, 0)); tijolo('cdl', (0, 0, 0), (.30, .012, .15), massa('#5FB86A', digital=.2), .006, pai=g, torto=.003); prato('cdc', (0, -.008, 0), .045, .006, massa('#D9F2C9', digital=0), g, rot=(90, 0, 0), chanfro=.001); NT.append((g, (.36 + .05 * CO(i * 2.1), -.42 - .02 * i, .80 + .035 * i), i))
    cp = vazio('capacete', (0, .0, .085), T['cabeca'], (-6, 0, 0)); esconde(T['quepe']); bolha('cpc', [((0, 0, .045), (.112, .110, .070))], massa('#FFC91F', digital=0, brilho=.85), .008, 6, cp, mao=0); prato('cpb', (0, -.012, .010), .132, .018, massa('#FFC91F', digital=0, brilho=.85), cp, chanfro=.006); rolinho('cpf', [(0, -.105, .040), (0, -.02, .122), (0, .09, .070)], .014, massa('#F2A800', digital=0), cp)
    C = Cam((0, (0, -5.2, 1.40), (0, 0, 1.12), 66, (0, -.3, .9)))
    def pose(t):
        C(t); cair(L, t, .56, .022)
        for g, p, i in NT: q = max(0, .10 + i * .14 + .22 - t); g.location = (p[0] + .3 * q, p[1], p[2] + 9 * q * q + 2 * q); g.rotation_euler = (R(-14), R(200 * q + 7 * CO(i * 2.4)), 0); esconde(g, q > .30)
        encara(T, 0, 0, vai(t, .0, .2, 0, 12) - vai(t, 1.5, 1.7, 0, 12)); rosto(T, .6 if t < 1.6 else 0, -.2 if t < 1.6 else 0, pisca(t, (.7, 1.7), .34 if t < 1.6 else .12)); fala(T, 'feliz')
    return pose


# ---------- 84 a 96 s: Curitiba ----------
def araucaria(loc, e=1.0):
    g = vazio('arauc', loc, esc=e); rolinho('art', [(0, 0, 0), (.01, 0, .8), (0, 0, 1.62)], .055, massa('#6B4632'), g, raios=[1.3, 1, .7]); rd = random.Random(int(loc[0] * 10) + 7)
    for k in range(9): a = k * M.tau / 9; r = rd.uniform(.44, .56); rolinho('arg', [(0, 0, 1.46), (CO(a) * r * .5, SI(a) * r * .5, 1.42), (CO(a) * r, SI(a) * r, 1.62)], .022, massa('#6B4632'), g); bolha('arc', [((CO(a) * r, SI(a) * r, 1.68), (.135, .135, .085))], massa('#2F7A4A', digital=1.2), .018, 4, g, mao=.014)
    bolha('arc', [((0, 0, 1.76), (.20, .20, .10))], massa('#3B8F58', digital=1.2), .018, 4, g, mao=.014); return g
def cidade_fria():
    limpar(); PARES.clear(); ceu('#dfeaf6', '#9db9d8', 1.0); s = sol((44, 6, -30), 2.2, '#e8f0ff', 9); area((-2, -3.2, 2.4), (0, 0, .7), 2.4, 55, '#fff1e2'); import pecas; bpy.context.view_layer.update(); pecas.SOL_DIR = s.matrix_world.to_3x3() @ Vector((0, 0, -1)); tijolo('chaof', (0, 1.5, -.05), (12, 9, .10), massa('#EEF4F8', digital=.6), .02, cortes=16, torto=.02)
def estufa(loc, e=1.0):
    """Estufa de vidro de três cúpulas (cartão-postal), em massinha."""
    g = vazio('estufa', loc, esc=e); W_, V = massa('#FFFFFF', digital=0), liso('#BFE6EE', .10, coat=.8)
    for x, y, r, h in ((-.52, .06, .30, .42), (.52, .06, .30, .42), (0, 0, .40, .62)):
        prato('esb', (x, y, h / 2), r, h, V, g, chanfro=.004); bolha('esc', [((x, y, h), (r, r, r * .95))], V, .016, 4, g, mao=0); rolinho('esr', [(x + CO(a) * r, y + SI(a) * r, h) for a in [k * M.tau / 20 for k in range(20)]], .014, W_, g, fechado=True)
        for k in range(10): a = k * M.tau / 10; rolinho('esv', [(x + CO(a) * r * 1.01, y + SI(a) * r * 1.01, 0), (x + CO(a) * r * 1.01, y + SI(a) * r * 1.01, h), (x + CO(a) * r * .74, y + SI(a) * r * .74, h + r * .68), (x, y, h + r * .98)], .010, W_, g)
    return g


@cena('56', 83.61)
def c56():
    cidade_fria(); estufa((0, 1.6, 0), 1.25); [araucaria((x, y, 0), e) for x, y, e in ((-1.05, 2.4, 1.25), (1.10, 2.7, 1.35), (-.95, .8, .80), (.98, .9, .72))]; L = letreiro('CURITIBA', (0, -.10, 2.06), .27, FONTE, (84, 0, 0))[1]; NV = particulas(60, massa('#FFFFFF', digital=0), .014, ((-1.4, 1.4), (-1.6, 1.4), (0, 0)), 3); C = Cam((0, (0, -5.2, 1.30), (0, 0, 1.12), 62, (0, .8, .9)))
    def pose(t): C(t); cair(L, t, .02, .035); chuva(NV, t, .9, -.3)
    return pose


@cena('57', 84.57)
def c57():
    cidade_fria(); L = letreiro('2.500', (0, -.15, 1.44), .41, FONTE, (86, 0, 0))[1]; MS = letreiro('MAIS DE', (0, -.15, 1.98), .24, FONTE, (86, 0, 0))[1]; [araucaria((x, y, 0), e) for x, y, e in ((-1.05, 2.4, 1.25), (1.10, 2.7, 1.35))]; po = poeira([(-.5, -.3), (.5, -.3), (0, -.35)]); A = [aranha((x, y, .10), (0, 0, 0), e) for x, y, e in ((-.60, -.75, .9), (.10, -.95, 1.1), (.62, -.60, .85), (-.25, -.35, .8), (.35, -.30, .75))]; C = Cam((0, (0, -5.2, 1.55), (0, 0, 1.00), 66, (0, -.3, .9)))
    def pose(t):
        C(t); cair(MS, t, .0, .03); cair(L, t, .40, .11, 1.6); sobe_po(po, t, .75, 1.2, 1.05)
        for i, a in enumerate(A): k = vai(t, .10 * i, .10 * i + .8, 1, 0); s = (-1, 1, 1, -1, 1)[i]; b = ((-.60, -.75), (.10, -.95), (.62, -.60), (-.25, -.35), (.35, -.30))[i]; a['raiz'].location = (b[0] + s * 1.4 * k + .10 * SEN(t * 3 + i), b[1], .10); a['raiz'].rotation_euler = (0, 0, R(-s * 80 * (k > .02) + 14 * SEN(t * 4 + i))); anda_ar(a, t + i, 22, 15)
    return pose


@cena('58', 86.08)
def c58():
    dentro_de_casa(False, (-.60, 2.30), cor_='#F2DDB0'); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 20, '#fff0dc'); b = bota((-.12, -.10, .02), 2.0, '#7A5A46', vira=38); A = aranha((0, 0, 0), (0, 0, 0), 1.35); J = [vazio('perna', (.62, -.05, 2.6))]; pf = vazio('pedesc', (.0, 0, 0)); PEL = massa('#DDA27C', sss=.2); rolinho('pfc', [(0, 0, 0), (0, .02, .6), (0, .05, 1.8)], .085, PEL, pf); bolha('pfp', [((0, 0, .02), (.085, .090, .075)), ((0, -.04, 0), (0, -.20, -.035), .078, .068), *[((d, -.22, -.03), (d * 1.1, -.285, -.045), .022, .020) for d in (-.055, -.02, .015, .045)]], PEL, .010, 6, pf); rolinho('pfb', [(CO(a) * .14, .05 + SI(a) * .14, .86) for a in [k * M.tau / 14 for k in range(14)]], .06, massa('#3E3A5E'), pf, fechado=True)
    C = Cam((0, (0, -4.4, 1.55), (0, 0, .82), 64, (0, -.2, .7)))
    def pose(t):
        C(t); k = vai(t, .35, .95, 0, 1); A['raiz'].location = (-.10 - .02 * k, -.20 - .16 * k, .62 + .36 * k - .10 * vai(t, 1.1, 1.6, 0, 1)); A['raiz'].rotation_euler = (R(62 - 50 * k), 0, R(20)); anda_ar(A, t, 16, 12); esconde(A, t < .33); f = .10 * vai(t, 0, .35, 0, 1) - vai(t, .62, .85, 0, .75); pf.scale = (1.3,) * 3; pf.location = (-.06, -.10, 1.28 - f + .012 * SEN(t * 44) * (t > .6)); pf.rotation_euler = (R(16), 0, R(38))
    return pose


@cena('59', 88.06)
def c59():
    lab(); qd = vazio('lousa', (0, 1.30, 1.50)); tijolo('lsm', (0, .02, 0), (1.34, .06, 1.50), massa('#A9623F'), .03, pai=qd); tijolo('lsv', (0, -.015, 0), (1.22, .03, 1.38), massa('#2F7A5E', digital=.3), .010, pai=qd, torto=.003); GZ = massa('#F4FAF4', digital=0); mp = [(-.10, .52), (.02, .44), (.10, .48), (.16, .36), (.32, .30), (.45, .23), (.54, .12), (.53, .03), (.42, -.08), (.37, -.24), (.28, -.32), (.14, -.36), (.08, -.46), (-.03, -.60), (-.14, -.50), (-.05, -.36), (-.16, -.24), (-.18, -.10), (-.31, -.04), (-.46, .02), (-.58, .08), (-.46, .20), (-.42, .34), (-.28, .34), (-.22, .45)]; rolinho('mapa', [(x * .96, -.045, z_ * .98 + .05) for x, z_ in mp], .013, GZ, qd, fechado=True)
    [rolinho('mapax', [(.075 + s * .045, -.06, -.34 + .045), (.075 - s * .045, -.06, -.34 - .045)], .014, massa('#FFD25A', digital=0), qd) for s in (1, -1)]; sl = silhueta(qd, .62, '#F79A70', (.40, -.06, -.36)); sl.rotation_euler = (R(90), R(-24), 0); it = letras('?', (-.40, -.05, -.34), .32, massa('#FFD25A', digital=0), FONTE, (90, 0, 0), .010, qd)
    br = vazio('bracop', (0, 0, 0)); JL = massa('#FFFFFF', digital=.3); PEL = massa('#B97A56', sss=.2); bolha('bpm', [((0, -1.3, 0), (0, -.16, 0), .105, .080)], JL, .012, 6, br); bolha('bpp', [((0, -.02, 0), (.070, .075, .055)), *[((d, .02, .02), (d * .7, .085, -.012), .022, .019) for d in (-.045, -.015, .015, .045)], ((-.06, -.01, .02), (-.02, .06, .045), .021, .018)], PEL, .008, 5, br); rolinho('vareta', [(0, -.05, .02), (0, .35, .02), (0, .78, .02)], .013, massa('#5B3B3A', digital=0), br); bola('varp', (0, .79, .02), .022, massa('#D8343B', digital=0), br)
    C = Cam((0, (0, -3.8, 1.55), (0, 1.0, 1.42), 70, (0, 1.0, 1.4)))
    def pose(t):
        C(t); k = cai(t, .05, .35); tp = abs(SEN(t * 13)) * .05 * (.45 < t < 1.1 or t > 1.6); alvo = Vector((.05, 1.20, 1.15)).lerp(Vector((.36, 1.20, 1.12)), vai(t, 1.15, 1.45, 0, 1)); d = Vector((.55, 1.0, .62)).normalized(); br.location = tuple(alvo - d * (.80 + tp + 1.0 * (1 - k))); br.rotation_euler = d.to_track_quat('Y', 'Z').to_euler(); s = cai(t, 1.45, .3); sl.scale = (.62 * max(.001, s), .62 * max(.001, s), .28 * .62); it.scale = (max(.001, cai(t, .60, .3)),) * 3; it.rotation_euler = (R(90), R(9 * SEN(t * 6)), 0)
    return pose


@cena('60', 90.44)
def c60():
    cidade_fria(); tijolo('muroc', (0, 1.6, 1.4), (5, .2, 2.9), massa('#C9D3DE', digital=.9, escala=.6), .02, torto=.014, cortes=18); ps = poster((0, 1.46, 1.42), .98, 1.36, (0, 0, 0)); letras('PROCURA-SE', (0, -.018, .53), .150, massa('#8E2F26', digital=0), FONTE, (90, 0, 0), .006, ps); tijolo('psq', (0, -.012, .06), (.76, .010, .74), massa('#E3C78C', digital=.3), .004, pai=ps, torto=0); silhueta(ps, 1.12, '#9C4B3A', (0, -.028, .16)); letras('LAGARTIXA', (0, -.018, -.42), .150, massa('#3A2A26', digital=0), FONTE, (90, 0, 0), .006, ps); letras('PARA JÁ', (0, -.018, -.57), .085, massa('#3A2A26', digital=0), FONTE, (90, 0, 0), .003, ps)
    bo = vazio('capim', (0, 0, 0)); [rolinho('cpb', [(CO(a) * .16 * CO(b), SI(a) * .16, CO(a) * .16 * SI(b)) for a in [k * M.tau / 9 for k in range(9)]], .010, massa('#B98C4A', digital=0), bo, fechado=True) for b in [j * .45 for j in range(7)]]; C = Cam((0, (0, -3.9, 1.35), (0, 1.0, 1.14), 74, (0, 1.4, 1.3)))
    def pose(t): C(t); k = cai(t, .06, .3); ps.scale = (max(.001, k),) * 3; ps.rotation_euler = (0, R(-2 + 2.4 * SEN(t * 7)), 0); u = t / 1.35; bo.location = (1.1 - 2.2 * u, .55, .18 + .20 * abs(SEN(t * 8))); bo.rotation_euler = (0, R(-420 * u), 0)
    return pose


def gorro(cab_, e=1.0):
    g = vazio('gorro', (0, .010, .075), cab_, (-8, 0, 0), e); bolha('grb', [((0, 0, .055), (.108, .102, .085))], massa('#D8343B'), .009, 5, g, mao=.004); rolinho('grd', [(CO(a) * .104, SI(a) * .098, .014) for a in [k * M.tau / 18 for k in range(18)]], .028, massa('#FFFFFF'), g, fechado=True); bolha('grp', [((0, .01, .150), .034)], massa('#FFFFFF'), .008, 3, g, mao=.012); return g


@cena('61', 91.79)
def c61():
    cidade_fria(); araucaria((-.95, 1.8, 0), 1.05); araucaria((.92, 2.3, 0), 1.2); T = lag_mini((0, -.10, .02), 0, 2.15, rabo=False, palp=.30, boca='triste', chapeu=False, maos={1: [(.130, -.050, .310), (.040, -.125, .300)], -1: [(-.130, -.050, .300), (-.040, -.130, .275)]}); gorro(T['cabeca'], 1.05); CC = massa('#D8343B'); rolinho('cach', [(CO(a) * .078, SI(a) * .076 - .004, .425) for a in [k * M.tau / 14 for k in range(14)]], .032, CC, T['raiz'], fechado=True); fita('cachp', [(.055, -.085, .415), (.070, -.110, .32), (.066, -.108, .22)], .060, .022, CC, T['raiz'])
    GE = liso('#CFEFFF', .06, coat=1); [prato('pingo', (x, -.150 - .02 * (k % 2), -.062), .012, .085 + .03 * (k % 2), GE, T['cabeca'], r2=.001, rot=(180, 0, 0), chanfro=.001, seg=12) for k, x in enumerate((-.070, -.035, .0, .035, .070))]; NV = particulas(70, massa('#FFFFFF', digital=0), .017, ((-1.4, 1.4), (-1.6, 1.4), (0, 0)), 3); VA = [fumaca((0, 0, 0)) for _ in range(2)]; C = Cam((0, (0, -4.5, 1.30), (0, 0, .94), 66, (0, -.3, .9)))
    def pose(t):
        C(t); x = forca(t, 62, .020); T['raiz'].location = (x, -.10, .02); encara(T, 0, 3 * SEN(t * 55), 0); rosto(T, 0, 0, .34); chuva(NV, t, 1.6, -.6)
        for i, o in enumerate(VA): u = (t * 1.1 + i * .5) % 1; o.location = (.10 + .35 * u, -.62, .96 + .25 * u); o.scale = (max(.001, SEN(u * M.pi)) * .9,) * 3
    return pose


@cena('62', 93.22)
def c62():
    limpar(); PARES.clear(); luz(True); tijolo('ceuf', (0, 6.5, 2.4), (12, .1, 9), emissao('#33489E', .75), .01, torto=0, cortes=0); rd = random.Random(4); fc = prato('sinal', (.05, 6.0, 3.15), 1.02, .02, emissao('#FFF0B0', .9), rot=(90, 0, 0), chanfro=.001); sl = silhueta(None, 2.7, '#1E2A5C', (.05, 5.9, 3.38)); cn = tijolo('feixe', (0, 0, 0), (.01, .01, .01), emissao('#FFF0B0', .3), .001)
    bm = bpy.data.meshes.new('feixe'); bm.from_pydata([(-.62, 2.2, .55), (-.50, 2.2, .55), (1.02, 6.3, 2.75), (-.96, 6.3, 3.35)], [], [(0, 1, 2, 3)]); fx = bpy.data.objects.new('feixe', bm); bpy.context.scene.collection.objects.link(fx); bm.materials.append(emissao('#7F8FD6', .75)); fx.visible_shadow = False; cn.hide_render = True
    for i, x in enumerate((-1.25, -.85, -.42, .02, .45, .88, 1.28)): h = rd.uniform(.75, 1.55); tijolo('predio', (x, 2.6 + .3 * (i % 2), h / 2), (.40, .4, h), massa(('#5C6FC4', '#4A5BB0', '#6E7FD0')[i % 3], digital=.6), .02); [tijolo('janp', (x + dx, 2.38 + .3 * (i % 2), .22 + .22 * k), (.075, .02, .10), emissao('#FFD98A', .9), .006, torto=0, cortes=0) for k in range(int(h / .22) - 1) for dx in (-.10, .10) if rd.random() < .7]
    tijolo('chaof', (0, 2, -.05), (12, 9, .10), massa('#4A5BB0', digital=.6), .02); G = [juninho((-.42, .2, .02), 180, pose='x' and {1: [(.34, -.02, .84), (.36, -.04, .68), (.33, -.1, .58)], -1: [(-.36, -.10, 1.16), (-.38, -.20, 1.34), (-.36, -.28, 1.52)]}), vo((.38, .25, .02), 180, pose='normal')]; area((0, -2.6, 2.2), (0, .3, .9), 1.4, 30, '#ffd9b0'); C = Cam((0, (0, -4.4, 1.05), (0, 2.0, 1.50), 50, (0, 3.0, 1.8)))
    def pose(t): C(t); k = float(t > .22 and not .34 < t < .42); [setattr(o, 'hide_render', not k) for o in (fc, fx, *sl.children, sl) if o.type != 'EMPTY']; cab(G[0], -14 * vai(t, .3, .5, 0, 1), 0, 0); cab(G[1], -14 * vai(t, .35, .55, 0, 1), 0, 0)
    return pose


@cena('63', 94.66)
def c63():
    sala((-.60, 2.30), (0, .45, 2.55), forca_=120); J = juninho((0, .35, .02), 0, (0, 0), (0, 0, 0), {1: [(.33, -.06, 1.10), (.36, -.14, 1.32), (.30, -.18, 1.48)], -1: [(-.33, .02, .84), (-.34, -.04, .68), (-.33, -.1, .58)]}, 'reta', 0); V = vassoura(e=1.0); su = [gota(J['cabeca'], (s * .13, -.12, .13), .024) for s in (1, -1)]; po = poeira([(.4, -.2), (.7, -.2)]); C = Cam((0, (0, -4.6, 1.25), (0, .2, 1.02), 66, (0, .1, 1.1)))
    def pose(t):
        C(t); u = max(0, t - .55); q = min(1, u / .42); V.location = (.31 + .20 * q, .15 - .25 * q, 1.44 - 1.30 * q * q); V.rotation_euler = (R(-20 * (1 - q)), R(14 + 74 * q * q), 0); J['bracos'][1].rotation_euler = (0, R(100 * vai(t, .55, .85, 0, 1)), 0); rosto(J, vai(t, .25, .35, 0, .8) - vai(t, .75, .85, 0, 1.5), 0, pisca(t, (.5, 1.1), 0)); boca(J, 'reta' if t < .5 else 'triste'); sobe_po(po, t, .97, 1.2, .06)
        for i, o in enumerate(su): w = (t * 1.1 + i * .5) % 1; o.location = (0, 0, -.20 * w); o.scale = (min(1, w * 4) if w < .9 else .001,) * 3
    return pose


# ---------- 96 a 105 s: a luz da varanda e o escritório ----------
def varanda(acesa=True, lx=.12, lz=2.18, f=46, muro_=True):
    """Parede de fora da casa, de noite, com arandela. Devolve (lâmpada, luz, halo)."""
    limpar(); PARES.clear(); de_noite(True); caquinho(-2, 2, -2.9, 1.5, PAL['caco'], PAL['rejunte']); parede(-2.4, 2.4, 1.5); luz(True); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 30, '#ffcf9e')
    g = vazio('arand', (lx, 1.30, lz)); prato('arb', (0, .15, .06), .09, .05, massa('#2A2431', digital=0), g, rot=(90, 0, 0)); rolinho('ara', [(0, .14, .06), (0, .02, .16), (0, -.10, .13)], .020, massa('#2A2431', digital=0), g); prato('arc', (0, -.10, .075), .150, .11, massa('#12A5A0', brilho=.6), g, r2=.05, chanfro=.010); la = bola('arl', (0, -.10, -.005), .070, emissao('#FFE7A0', 2.2), g); ap = bola('arl', (0, -.10, -.005), .070, massa('#E8E2D0', digital=0, brilho=.8), g); l = area((lx, 1.18, lz - .05), (lx, 1.15, 0), .30, f, '#FFD089'); l.name = 'quente'
    def liga(k): la.hide_render = k < .5; ap.hide_render = k >= .5; l.data.energy = max(.01, f * k)
    liga(float(acesa)); return g, l, liga


@cena('64', 96.14)
def c64():
    g, l, liga = varanda(False, .30, 2.10, 60); v = vo((-.18, .72, .02), 22, (.6, .7), (-10, 0, 0), {1: [(.36, -.08, .98), (.34, -.18, 1.18), (.28, -.24, 1.34)], -1: [(-.34, -.02, .62), (-.34, -.06, .46), (-.33, -.10, .36)]}, 'reta'); co = rolinho('cordinha', [(0, 0, 0), (0, 0, -.25), (0, 0, -.52)], .008, massa('#FFF6E4', digital=0), loc=(.30, 1.16, 2.10)); pu = bola('pux', (.30, 1.16, 1.56), .028, ouro()); C = Cam((0, (0, -4.6, 1.35), (0, .6, 1.25), 66, (0, .7, 1.2)))
    def pose(t):
        C(t); k = pulo(t, .62, .28, .09); co.location.z = 2.10 - k; pu.location.z = 1.56 - k; v['bracos'][1].rotation_euler = (R(12 * k * 8), 0, 0); liga(float(t > .74 and not .84 < t < .90)); rosto(v, .5 if t < 1.0 else 0, .7 if t < 1.0 else 0, pisca(t, (.76, 1.5), .30)); cab(v, -10 + 10 * vai(t, 1.0, 1.2, 0, 1), 0, -20 * vai(t, 1.0, 1.2, 0, 1))
    return pose


@cena('65', 98.25)
def c65():
    g, l, liga = varanda(True, 0, 2.05, 38); g.scale = (1.5,) * 3; area((0, -2.4, 2.2), (0, 1.0, 2.0), 1.2, 40, '#ffe2b8'); MP = [mariposa((0, 0, 0), e, c) for e, c in ((1.5, '#E9D3A6'), (1.2, '#CFE3F2'), (1.7, '#F2C6CF'), (1.1, '#E9D3A6'), (1.35, '#D9CBEF'), (1.0, '#CFE3F2'), (1.25, '#F2C6CF'))]; C = Cam((0, (0, -3.6, 1.70), (0, 1.1, 1.92), 66, (0, 1.1, 2.0)))
    def pose(t):
        C(t)
        for i, m in enumerate(MP): a = t * (5.2 + .5 * (i % 3)) * (1 if i % 2 else -1) + i * .9; k = 1 - .82 * min(1, max(0, (t + .1 - i * .06) / .5)); r = .27 + .07 * (i % 4) + 1.5 * k * (k > .19); m['raiz'].location = (r * CO(a), 1.02 + .20 * SI(a), 2.02 + .30 * SI(a * .7 + i) - .04 * i); m['raiz'].scale = (1.35 * (1.5, 1.2, 1.7, 1.1, 1.35, 1.0, 1.25)[i],) * 3; m['raiz'].rotation_euler = (R(74), 0, R(34 * SEN(a))); bate(m, t + i)
    return pose


@cena('66', 99.60)
def c66():
    varanda(True, .34, 2.28, 40); T = na_parede(-.02, 1.28, 0, e=2.0, palp=.14); bolha('babador', [((0, -.050, -.165), (.098, .014, .092)), ((0, -.030, -.085), (.075, .016, .022))], massa('#FFFFFF', digital=.3), .008, 4, T['cabeca']); rolinho('babf', [(CO(a) * .090, -.062, -.168 + SI(a) * .084) for a in [M.pi + k * M.pi / 8 for k in range(9)]], .010, massa('#D8343B', digital=0), T['cabeca']); tl = []
    for s in (1, -1):
        g = vazio('talher', (0, 0, 0)); IX = liso('#C3CDD8', .2, .7); rolinho('tlc', [(0, 0, -.16), (0, 0, .02), (0, 0, .12)], .016, IX, g)
        if s > 0: [rolinho('tld', [(d, 0, .13), (d, 0, .20), (d, 0, .28)], .009, IX, g) for d in (-.030, 0, .030)]; rolinho('tlb_', [(-.030, 0, .14), (0, 0, .12), (.030, 0, .14)], .010, IX, g)
        else: bolha('tlf', [((0, 0, .14), (.010, 0, .28), .026, .012)], IX, .006, 4, g, mao=0)
        tl.append((g, s))
    Mp = mariposa((0, 0, 0), 1.6); C = Cam((0, (0, -3.8, 1.50), (0, 1.3, 1.42), 72, (0, 1.2, 1.3)))
    def pose(t):
        C(t); k = cai(t, .10, .4); anda_l(T, -.02, 2.6 - 1.24 * k if t < .5 else 1.36, 0); encara(T, 0, 0, 0); x = .30 * CO(t * 4.4); z_ = 1.92 + .10 * SEN(t * 7); Mp['raiz'].location = (x, 1.10, z_); Mp['raiz'].rotation_euler = (R(58), 0, R(20 * SEN(t * 5))); bate(Mp, t); rosto(T, x * 2.4, .9, pisca(t, (.55,), .10)); ondula(T['rabo'], t, 5, 8); b = .05 * abs(SEN(t * 12)) * (t > .7); bpy.context.view_layer.update()
        for g, s in tl: hm = next(o for o in T['bracos'][s].children if o.name.startswith('pata')).matrix_world.translation; g.location = (hm.x, hm.y - .07, hm.z + .06 + b); g.rotation_euler = (0, R(s * 10), 0)
        [setattr(q, 'rotation_euler', (0, 0, R(s * 18))) for s, q in T['bracos'].items()]
    return pose


@cena('67', 101.35)
def c67():
    varanda(True, .10, 2.30, 44); T = na_parede(-.08, 1.20, 180, e=1.75, palp=.10); Mp = mariposa((0, 0, 0), 1.7); lg = rolinho('linguona', [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .024, massa('#F0788A', brilho=.7), raios=[1, .9, 1.5]); C = Cam((0, (0, -4.0, 1.45), (0, 1.3, 1.52), 70, (0, 1.3, 1.5)))
    def pose(t):
        C(t); k = vai(t, .15, .55, 0, 1); anda_l(T, -.08, 1.06 + .18 * k, 180); corre_l(T, t, 26, 20, float(t < .55)); f = max(0, 1 - abs(t - .86) / .16); pr = t > .86; encara(T, 0, 0, 0); rosto(T, .3, .9 if t < 1.1 else 0, .06 if t < 1.1 else .62); fala(T, 'aberta' if .66 < t < 1.06 else 'feliz'); bpy.context.view_layer.update(); b = T['cabeca'].matrix_world @ Vector((0, -.170, -.035)); m0 = Vector((.26 + .06 * SEN(t * 8), 1.12, 2.02 + .05 * SEN(t * 11))); alvo = Vector((.27, 1.12, 2.02)); p = m0 if not pr else b.lerp(alvo, f); Mp['raiz'].location = p; Mp['raiz'].rotation_euler = (R(58), 0, R(30)); bate(Mp, t); esconde(Mp, pr and f <= .06)
        aponta(lg, tuple(b), tuple(alvo)); lg.scale = (1, 1, max(.001, (alvo - b).length * f)); lg.hide_render = f <= .03; T['cabeca'].scale = (1 + .05 * SEN(t * 22) * (1.05 < t < 1.7), 1, 1)
    return pose


@cena('68', 103.25)
def c68():
    varanda(True, 0, 2.62, 48); L = apelido('ESCRITÓRIO', 2.02, .05, .235); tijolo('escm', (0, -.10, .68), (1.35, .50, .07), massa('#A9623F'), .025); [tijolo('escp', (s * .58, -.10, .33), (.08, .40, .66), massa('#8E4F33'), .015) for s in (1, -1)]; T = lag_mini((0, .22, .42), 0, 1.45, rabo=False, palp=.30, maos={1: [(.140, -.080, .300), (.085, -.190, .235)], -1: [(-.140, -.080, .300), (-.085, -.190, .235)]}); nb = vazio('note', (0, -.16, .72)); tijolo('nbb', (0, 0, .012), (.44, .26, .022), massa('#8A93A6', digital=0, brilho=.7), .008, pai=nb, torto=0); tl = tijolo('nbt', (0, -.155, .15), (.46, .022, .28), massa('#8A93A6', digital=0, brilho=.7), .012, (10, 0, 0), nb, torto=0); silhueta(nb, .20, '#FFFFFF', (0, -.185, .17))
    xc = xicara((.46, -.16, .715), .9) if False else None; prato('cncf', (.44, -.18, .775), .065, .12, massa('#D8343B', digital=0, brilho=.7), r2=.072); rolinho('cnca', [(.505, -.18, .81), (.555, -.18, .78), (.505, -.18, .745)], .012, massa('#D8343B', digital=0, brilho=.7)); VA = [fumaca((0, 0, 0)) for _ in range(2)]; PL_ = [tijolo('papelm', (-.44, -.12, .725 + .014 * k), (.24, .30, .012), massa('#FFFDF5', digital=0), .003, (0, 0, 5 * SEN(k * 2)), torto=0, cortes=0) for k in range(7)]; Mp = mariposa((0, 0, 0), 1.2); C = Cam((0, (0, -5.0, 1.45), (0, .1, 1.22), 66, (0, -.1, .9)))
    def pose(t):
        C(t); cair(L, t, .46, .03); [setattr(q, 'rotation_euler', (R(9 * SEN(t * 34 + (0 if s == 1 else 2))), 0, 0)) for s, q in T['bracos'].items()]; encara(T, 6, 0, 0); rosto(T, 0, -.6 if t < .8 else 0, pisca(t, (.82,), .34)); Mp['raiz'].location = (.35 * CO(t * 5), .5, 2.45 + .08 * SEN(t * 8)); Mp['raiz'].rotation_euler = (R(58), 0, t * 5); bate(Mp, t)
        for i, o in enumerate(VA): u = (t * .9 + i * .5) % 1; o.location = (.44 + .03 * SEN(u * 6), -.18, .88 + .26 * u); o.scale = (max(.001, SEN(u * M.pi)) * .45,) * 3
    return pose


# ---------- 104 a 115 s: o Petisco também trabalha de noite ----------
def baixa(gt, k, x=0, z=0): gt['cabeca'].location = (x, -.035 - .15 * k, .475 - .13 * k + z); gt['cabeca'].rotation_euler = (R(30 * k), 0, 0)


@cena('69', 104.61)
def c69():
    sala((0, 2.30)); penumbra(.10); gt = gato((0, -.35, .02), 0, palp=.40); gt['raiz'].scale = (1.9,) * 3; OL = [bola('brilhog', (s * .064, -.150, .026), (.036, .010, .042), emissao('#FFE45C', 2.4), gt['cabeca'], seg=20) for s in (1, -1)] + [bola('brilhop', (s * .064, -.161, .026), (.009, .006, .032), massa('#120A08', digital=0), gt['cabeca'], seg=14) for s in (1, -1)]; lz = area((-.1, -2.9, 1.9), (0, -.3, .9), .7, 120, '#fff0d0'); L = [o for o in bpy.context.scene.objects if o.type == 'LIGHT' and o is not lz]; E0 = [(o, o.data.energy) for o in L]; C = Cam((0, (0, -4.4, 1.15), (0, -.2, .86), 66, (0, -.6, .9)))
    def pose(t):
        C(t); k = float(t > .52); lz.data.energy = .01 + 95 * k; [setattr(o.data, 'energy', e * (1 + 5.5 * k)) for o, e in E0]; pc = .02 + .98 * (1 - pulo(t, .20, .16, 1)); [setattr(o, 'scale', (o.scale[0], o.scale[1], (.042 if i < 2 else .032) * pc)) for i, o in enumerate(OL)]; [setattr(o, 'hide_render', k > 0) for o in OL]; cab(gt, 10 - 10 * vai(t, .55, .8, 0, 1), 0, 6 * SEN(t * 3)); rosto(gt, 0, 0, .02 if t < .52 else .44); rabo_gt(gt, t); orelhas_g(gt, 0)
    return pose
def rabo_gt(gt, t, v=5, a=7): gt['rabo'].rotation_euler = (0, 0, R(a * SEN(t * v)))
def pas_gato(gt, t, v=13, a=24, on=1):
    for (s, k), q in gt['pernas'].items(): q.rotation_euler = (R(on * a * SEN(t * v + (0 if (s == 1) == (k == 'f') else M.pi))), 0, 0)


@cena('70', 106.11)
def c70():
    sala((-.62, 2.30)); penumbra(.80); T = lag_mini((.42, -.30, .02), 62, 1.55, rabo=False, palp=.24, maos={1: [(.140, -.0, .330), (.095, -.04, .255)], -1: [(-.120, -.080, .330), (-.090, -.190, .330)]}); ln = vazio('lanterna', (0, 0, 0)); prato('lna', (0, 0, .06), .024, .15, massa('#2A2431', digital=0), ln); prato('lnb', (0, 0, .15), .040, .045, massa('#F4B92E', digital=0), ln, r2=.030); gt = gato((-1.2, .30, .02), 78, palp=.50, pose='empe'); gt['raiz'].scale = (1.45,) * 3; q = quepe(gt['cabeca'], (0, .010, .132), e=1.35)
    fx = prato('fachol', (.95, -.15, .026), .30, .004, emissao('#FFF0B0', .9), chanfro=.001); fx.visible_shadow = False; C = Cam((0, (.10, -4.6, 1.25), (.10, 0, .86), 54, (0, -.1, .8)))
    def pose(t):
        C(t); x = -1.10 + .78 * min(1, t / 1.05); gt['raiz'].location = (x, .32, .02 - .03 * abs(SEN(t * 7))); pas_gato(gt, t, 7, 20, float(t < 1.05)); cab(gt, 8, 0, 0); rosto(gt, .5, -.2, .50 if t < 1.2 else .30); bpy.context.view_layer.update(); hm = next(o for o in T['bracos'][-1].children if o.name.startswith('pata')).matrix_world.translation; d = Vector((.9, -.25, -.35)); aponta(ln, tuple(hm), tuple(hm + d)); k = vai(t, 1.05, 1.25, 0, 1); T['cabeca'].rotation_euler = (0, R(3 * SEN(t * 5)), R(-54 * k)); rosto(T, .9 * k, 0, .24 * (1 - k)); fala(T, 'feliz' if k < .5 else 'triste'); T['raiz'].location.z = .02 + pulo(t, 1.12, .22, .10); fx.location.x = .95 + .10 * SEN(t * 3)
    return pose


@cena('71', 107.86)
def c71():
    sala(None); mesa(.62, .0, 2.4, 1.0); prato('pratao', (0, -.22, .640), .44, .035, massa('#FFFFFF', digital=.2, brilho=.7), r2=.50); [bolha('alface', [((CO(a) * .28, -.22 + SI(a) * .24, .675), (.15, .13, .030))], massa(('#7CC75B', '#8FD46B')[i % 2], digital=1.0), .014, 4, mao=.022) for i, a in enumerate([k * M.tau / 7 for k in range(7)])]; T = lag_mini((0, -.24, .69), 0, .82, rabo=False, palp=.0, boca='triste', maos={1: [(.120, -.050, .420), (.060, -.120, .430)], -1: [(-.120, -.050, .420), (-.060, -.120, .430)]}); gt = gato((0, .52, .80), 0, palp=.46, mira=(0, -.6)); gt['raiz'].scale = (1.75,) * 3; guardanapo(gt['raiz']); li = bolha('lingua', [((0, -.150, -.062), (0, -.190, -.082), .018, .017)], massa('#F0788A', brilho=.6), .005, 4, gt['cabeca'], mao=0); TL = []
    for s in (1, -1): g = vazio('talher', (s * .56, -.28, .82)); IX = liso('#C3CDD8', .2, .7); rolinho('tlc', [(0, 0, -.16), (0, 0, .02), (0, 0, .12)], .018, IX, g); [rolinho('tld', [(d, 0, .11), (d, 0, .20), (d, 0, .28)], .011, IX, g) for d in (-.034, 0, .034)] if s > 0 else bolha('tlf', [((0, 0, .14), (.010, 0, .28), .030, .014)], IX, .006, 4, g, mao=0); PT = massa('#FBF3E6'); bola('patal', (0, 0, -.06), (.075, .070, .065), PT, g); TL.append((g, s))
    C = Cam((0, (0, -4.4, 1.55), (0, 0, 1.20), 64, (0, -.2, 1.0)))
    def pose(t):
        C(t); [setattr(g, 'location', (s * .52, -.28, .82 + .08 * abs(SEN(t * 9 + (0 if s > 0 else .0))))) for g, s in TL]; T['raiz'].location.x = forca(t, 52, .012); encara(T, 0, 0, 0); rosto(T, .7 * SEN(t * 5), .5, 0); baixa(gt, .28 + .25 * vai(t, .5, 1.2, 0, 1)); s = max(.05, SEN(t * 8)); li.scale = (1, .55 + .45 * s, .55 + .45 * s); li.hide_render = s < .12; rosto(gt, 0, -.75, .46)
    return pose


@cena('72', 109.41)
def c72():
    dentro_de_casa(True, cor_='#F2B8C6'); area((.4, -3.0, 1.9), (0, .1, .9), 1.5, 40, '#fff0dc'); g = vazio('figado', (0, 0, .92)); FG = massa('#B5413A', brilho=.5); bolha('fig', [((-.26, 0, .04), (.40, .24, .34)), ((.16, 0, .12), (.36, .20, .24)), ((.46, 0, .20), (.18, .14, .13)), ((-.34, 0, -.22), (.26, .20, .16))], FG, .015, 9, g); T = dict(raiz=g, cabeca=g, olhos=[], palp=[])
    for s in (1, -1): ex = (-.10 + s * .13, -.225, .12); T['olhos'].append(olho('ofg%d' % s, ex, .080, g, iris='#3B2418', pupila=.6)); T['palp'].append(palpebra('pfg%d' % s, ex, .080, FG, g, .2, s * 14)); PARES.append((T['olhos'][-1], T['palp'][-1]))
    rolinho('figb', [(-.20, -.235, -.075), (-.10, -.250, -.040), (.0, -.235, -.075)], .015, massa('#5A1712', digital=0), g); VS = massa('#FFE27A', digital=0, brilho=.7); w = vazio('verme', (.30, -.10, .22), g); J = []; p = w
    for i in range(6): q = vazio('gomo', (0, 0, 0 if i == 0 else .070), p); bola('gmv', (0, 0, .03), (.062, .062, .052), VS, q, seg=20); J.append(q); p = q
    hd = vazio('vcab', (0, 0, .095), p); bola('vc', (0, 0, 0), (.088, .082, .080), VS, hd); [(bola('vo_', (s * .034, -.066, .020), .030, massa('#FFFFFF', digital=0, brilho=.9), hd, seg=16), bola('vp_', (s * .034, -.092, .020), .015, massa('#120A08', digital=0, brilho=.9), hd, seg=12)) for s in (1, -1)]; rolinho('vb', [(-.030, -.078, -.022), (0, -.086, -.036), (.030, -.078, -.022)], .007, massa('#8E5630', digital=0), hd); br = vazio('vbr', (.055, 0, .02), J[4]); rolinho('vbr', [(0, 0, 0), (.08, -.01, .05), (.13, -.02, .13)], .018, VS, br, raios=[1, .9, 1.4]); mala = vazio('mala', (.47, -.16, .30), g); tijolo('mlb', (0, 0, 0), (.20, .12, .15), massa('#2D7FC1'), .025, pai=mala); rolinho('mla', [(-.04, 0, .075), (0, 0, .115), (.04, 0, .075)], .010, massa('#2A2431', digital=0), mala)
    C = Cam((0, (0, -4.6, 1.25), (0, 0, 1.12), 62, (0, -.2, 1.0)))
    def pose(t):
        C(t); k = cai(t, .30, .38); w.scale = (1, 1, max(.001, k)); w.location.z = .22 - .05 * (1 - k); [setattr(q, 'rotation_euler', (0, R(9 * SEN(t * 6 - i * .7)), 0)) for i, q in enumerate(J)]; br.rotation_euler = (0, R(-26 + 34 * SEN(t * 15)), 0); g.scale = (1 + .02 * SEN(t * 7), 1, 1 - .02 * SEN(t * 7)); rosto(T, .9 if t > .5 else 0, .4 if t > .5 else 0, pisca(t, (.35, 1.2), .22)); mala.scale = (max(.001, cai(t, .62, .3)),) * 3
    return pose


@cena('73', 111.28)
def c73():
    limpar(); PARES.clear(); de_noite(True); caquinho(-2, 2, -2.9, 1.5, PAL['caco'], PAL['rejunte']); parede(-2.4, 2.4, 1.5); luz(True); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 34, '#ffcf9e'); CR = massa('#FFF6E4'); tijolo('jnl', (0, 1.46, 1.32), (1.10, .04, .98), emissao('#FFD27A', .75), .01, torto=0, cortes=0); [tijolo('jnm', p, t_, CR, .02) for p, t_ in (((0, 1.38, 1.85), (1.30, .16, .10)), ((0, 1.34, .79), (1.38, .26, .10)), ((-.60, 1.38, 1.32), (.10, .16, 1.10)), ((.60, 1.38, 1.32), (.10, .16, 1.10)))]
    gt = gato((0, 1.40, .72), 0, palp=.46); gt['raiz'].scale = (1.45,) * 3; [setattr(o, 'scale', (1, .55, 1)) for o in ()]; vd = [tijolo('vidro', (x, 1.02, 1.32), (.020, .02, 1.0), CR, .006) for x in (0,)]; [setattr(o, 'hide_render', True) for o in vd]; rs = [rolinho('reflexo', [(x, 1.0, 1.05), (x + .20, 1.0, 1.42)], .016, emissao('#FFFFFF', .8), raios=[.4, 1.2]) for x in (-.46, -.36)]; T = na_parede(.30, .40, 90, e=1.35, palp=.10); T['raiz'].location = (.10, 1.488, .42); Mp = mariposa((0, 0, 0), 1.2); C = Cam((0, (0, -4.4, 1.35), (0, 1.2, 1.12), 62, (0, 1.1, 1.2)))
    def pose(t):
        C(t); corre_l(T, t, 24, 20); T['raiz'].location.x = -.55 + .55 * min(1, t / 1.5); encara(T, 0, 0, 0); rosto(T, .6 if t < 1.3 else 0, 0, pisca(t, (1.35,), .08)); baixa(gt, .10, 0, 0); a = T['raiz'].location.x; rosto(gt, a * 1.2, -.8, pisca(t, (.8,), .50)); cab(gt, 14, 0, 12 * a); orelhas_g(gt, .5 + .5 * SEN(t * 3) * .3); Mp['raiz'].location = (.62 + .06 * SEN(t * 6), 1.1, 2.12 + .05 * SEN(t * 9)); Mp['raiz'].rotation_euler = (R(58), 0, R(-20)); bate(Mp, t)
    return pose


@cena('74', 113.27)
def c74():
    sala(None, (.62, .9, 2.50)); L = apelido('TROCA DE|SETOR', 1.98, -.10, .295); g = vazio('sofa', (0, .38, .02)); SF = massa('#12A5A0'); bolha('sfa', [((-.52, 0, .28), (.52, 0, .28), .24, .24)], SF, .016, 6, g); bolha('sfe', [((-.55, .24, .62), (.55, .24, .62), .24, .24)], SF, .016, 6, g); [bolha('sfb', [((s * .72, -.12, .40), (s * .72, .20, .44), .16, .17)], SF, .014, 6, g) for s in (1, -1)]; [bolha('almof', [((s * .40, -.02, .60), (.18, .10, .16))], massa(c), .012, 5, g) for s, c in ((1, '#F4B92E'), (-1, '#F2668B'))]
    gt = gato((0, .22, .50), 0, palp=.52); gt['raiz'].scale = (1.30,) * 3; q = quepe(gt['cabeca'], (0, .010, .132), e=1.35); br = vazio('controle', (.26, -.12, .56), None, (60, 0, -10)); tijolo('ctr', (0, 0, 0), (.09, .035, .26), massa('#2A2431', digital=0), .015, pai=br); [bola('ctb', ((-.022, .022)[k % 2], -.020, .08 - .04 * (k // 2)), (.012, .006, .012), massa(('#D8343B', '#7CC75B', '#F4B92E', '#FFFFFF')[k % 4], digital=0), br, seg=10) for k in range(8)]; C = Cam((0, (0, -5.0, 1.35), (0, .1, 1.12), 64, (0, 0, .9)))
    tv = area((0, -2.4, .8), (0, .2, .9), .8, 30, '#9fd4ff')
    def pose(t): C(t); cair(L, t, .54, .035); tv.data.energy = 26 + 14 * SEN(t * 17) * SEN(t * 5); cab(gt, 4, 0, 0); rosto(gt, 0, -.1, pisca(t, (.7,), .55)); rabo_gt(gt, t); br.rotation_euler = (R(60 - 8 * abs(SEN(t * 10)) * (t < .5)), 0, R(-10))
    return pose


# ---------- 115 a 126 s: o rabo novo e a poupança ----------
def costas(T, giro=150): T['raiz'].rotation_euler = (0, 0, R(giro))


@cena('75', 115.06)
def c75():
    sala((-.60, 2.32)); T = lag_mini((0, .0, .02), 152, 2.2, rabo=False, palp=.10, maos={1: [(.130, -.040, .330), (.120, -.130, .370)], -1: [(-.130, .02, .320), (-.120, .06, .240)]}); T['toco'].scale = (1.12, 1.12, 1.12); [rolinho('curativo', [(-.036 * CO(R(g)), .092, .087 - .036 * SI(R(g))), (0, .106, .087), (.036 * CO(R(g)), .092, .087 + .036 * SI(R(g)))], .0125, massa('#FFF4DC', digital=0), T['raiz']) for g in (45, -45)]; st = [rolinho('interro', [(0, 0, 0), (0, 0, .10)], .018, massa('#FFD25A', digital=0), loc=(0, 0, 0), raios=[.4, 1]) for _ in range(5)]; C = Cam((0, (0, -4.2, 1.15), (0, 0, .82), 66, (0, 0, .8)))
    def pose(t):
        C(t); T['raiz'].rotation_euler = (0, 0, R(158 + 8 * SEN(t * 14))); T['cabeca'].rotation_euler = (R(16), 0, R(-94)); rosto(T, -.8, -.6, 0); fala(T, 'aberta' if t > .25 else 'reta'); bpy.context.view_layer.update(); w = T['raiz'].matrix_world @ Vector((0, .085, .085))
        for i, o in enumerate(st): a = -165 + 32 * i; o.location = (w.x + SI(R(a)) * .19, w.y - .10, w.z + CO(R(a)) * .19); o.rotation_euler = (0, R(a), 0); o.scale = (1, 1, .7 + .5 * abs(SEN(t * 12)))
    return pose


@cena('76', 115.86)
def c76():
    sala((-.60, 2.32)); T = lag_mini((.20, .0, .02), 122, 1.95, rabo=False, palp=.10, maos={1: [(.130, -.040, .330), (.150, -.090, .420)], -1: [(-.130, .02, .320), (-.150, -.05, .420)]}); rz, J = cauda(T['raiz'], (0, .070, .085), (4, 0, 0), n=8, r0=.056, comp=.046, nova=True); po = poeira([(.3, -.3), (.5, -.2)]); BR = [[tijolo('brl', (0, 0, 0), (.12, .010, .022), emissao('#FFFFFF', 1.4), .004, (0, r_, 0), torto=0, cortes=0) for r_ in (0, 90)] for _ in range(3)]; C = Cam((0, (0, -4.3, 1.15), (.06, 0, .80), 62, (0, 0, .8)))
    def pose(t):
        C(t); k = cai(t, .28, .75); rz.scale = (max(.001, .55 + .45 * k) if t > .2 else .001, max(.001, k), max(.001, .55 + .45 * k) if t > .2 else .001); ondula(J, t, 9, 7, .6, 0, 17); T['cabeca'].rotation_euler = (R(8), 0, R(-78)); rosto(T, -.6, -.3, .02); fala(T, 'aberta' if .25 < t < .9 else 'feliz'); T['raiz'].location.z = .02 + pulo(t, .95, .28, .09); [esconde(o) for o in (T['toco'],) if t > .3]; bpy.context.view_layer.update()
        for i, b in enumerate(BR): w = J[2 + 2 * i].matrix_world.translation; s = max(0, SEN(M.pi * min(1, max(0, (t - .8 - i * .16) / .4)))); [(setattr(q, 'location', (w.x + .06, w.y - .16, w.z + .13)), setattr(q, 'scale', (max(.001, s),) * 3), setattr(q, 'hide_render', s < .05)) for q in b]
    return pose


@cena('77', 117.41)
def c77():
    sala(None); P = []
    for x in (-.30, .30):
        g = vazio('chapa', (x, -.1, 1.02)); tijolo('chm', (0, .01, 0), (.56, .05, 1.62), massa('#FFF6E4'), .03, pai=g); tijolo('cht', (0, -.02, 0), (.48, .03, 1.54), emissao('#17305E', .38), .015, pai=g, torto=0, cortes=0); P.append(g)
    OS, CT = emissao('#DDF4FF', 1.0), emissao('#FFB46B', .85); a, b = P; [rolinho('rxr', [(d, -.045, .72), (d * .75, -.045, 0), (0, -.045, -.70)], .010, emissao('#4F86C9', .7), q) for q in P for d in (-.19, .19)]
    for i in range(11): z_ = .60 - .118 * i; r = .115 * (1 - i * .070); bola('vert', (0, -.05, z_), (r * .55, .020, .040), OS, a, seg=16); [rolinho('vertp', [(0, -.05, z_), (s * r, -.05, z_ + .022)], .012, OS, a, raios=[1, .5]) for s in (1, -1)]
    bolha('tubo', [((0, -.05, .66), (0, -.05, -.58), .075, .020)], CT, .010, 5, b, mao=0); vs = certo((-.30, -.24, .30), .62) if False else None; C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.02), 70, (0, -.2, 1.0)))
    def pose(t): C(t); k = cai(t, .12, .30); b.location.z = 1.02 + 2.0 * (1 - k); a.location.z = 1.02 + .02 * SEN(t * 4); a.rotation_euler = (0, R(-2), 0); b.rotation_euler = (0, R(2 + 3 * SEN(t * 9) * (1 - min(1, t))), 0)
    return pose


@cena('78', 118.53)
def c78():
    """Cofre em forma de rabo: a gordura guardada em saquinhos."""
    sala(None); g = vazio('rabao', (0, .10, .10)); A, B = pele(), massa(FAIXA, digital=0); N_ = 13; [bola('gr', (.0 + .62 * max(0, i / 12 - .55) ** 1.5 * 1.9, 0, .20 + .130 * i - .30 * max(0, i / 12 - .60) ** 1.5), (.40 * (1 - .86 * (i / 12) ** 1.25), .34 * (1 - .86 * (i / 12) ** 1.25), .108 * (1 - .30 * i / 12)), (A, B)[i % 2], g) for i in range(N_)]; pt = vazio('portac', (-.30, -.40, .55), g); IX = liso('#B9C3CE', .22, .6); prato('pcm', (.30, .02, 0), .345, .05, IX, g, rot=(90, 0, 0)).location = (0, -.36, .55); ft = prato('pcf', (0, -.392, .55), .29, .02, massa('#5A2A1E', digital=0), g, rot=(90, 0, 0)); SC = [bolha('gord', [((0, 0, 0), (.095, .05, .080)), ((0, 0, .075), (.030, .025, .03))], massa('#FFE9A8', brilho=.6), .010, 5, g) for _ in range(6)]; PS = [(-.13, .43), (.0, .40), (.13, .43), (-.07, .55), (.07, .55), (.0, .67)]
    prato('pcd', (.30, 0, 0), .31, .06, IX, pt, rot=(90, 0, 0)); [rolinho('pcv', [(.30, -.05, 0), (.30 + CO(a) * .13, -.06, SI(a) * .13)], .016, ouro(), pt) for a in [k * M.tau / 5 for k in range(5)]]; prato('pcv', (.30, -.055, 0), .05, .03, ouro(), pt, rot=(90, 0, 0)); T = lag_mini((.62, -.62, .02), -24, .95, rabo=False, palp=.26, maos={1: [(.140, -.0, .330), (.095, -.04, .255)], -1: [(-.130, -.030, .420), (-.120, -.040, .540)]}); C = Cam((0, (0, -5.0, 1.30), (.04, 0, .98), 66, (0, -.2, .9)))
    def pose(t):
        C(t); a = -118 * (1 - vai(t, 1.15, 1.42, 0, 1)); pt.rotation_euler = (0, 0, R(a)); g.scale = (1 + .03 * pulo(t, 1.40, .25, 1),) * 3
        for i, (o, (x, z_)) in enumerate(zip(SC, PS)): q = max(0, .08 + .13 * i + .22 - t); o.location = (x + .9 * q, -.43 - 2.2 * q, z_ + 5 * q * q + 1.5 * q); o.rotation_euler = (0, R(300 * q), 0); esconde(o, q > .30)
        encara(T, 0, 0, 10); rosto(T, -.7 if t < 1.4 else 0, .3 if t < 1.4 else 0, pisca(t, (.9,), .24))
    return pose


@cena('79', 120.28)
def c79():
    sala(None); g = vazio('gela', (.28, .75, .02)); M_ = massa('#F6A9BC', digital=.3, brilho=.7); BR_ = massa('#EAF6FB', digital=0); tijolo('glc', (0, .10, .80), (.92, .50, 1.56), M_, .07, pai=g); tijolo('gli', (0, -.158, .80), (.78, .02, 1.40), emissao('#DDF4FF', .85), .02, pai=g, torto=0, cortes=0); [tijolo('glp', (0, -.19, z_), (.76, .08, .022), BR_, .006, pai=g, torto=0, cortes=0) for z_ in (.52, .84, 1.16)]; pt = tijolo('glporta', (-.94, -.42, .80), (.07, .84, 1.54), M_, .03, pai=g); lp = vazio('limao', (.10, -.21, .895), g); bolha('lim', [((0, 0, 0), (.060, .045, .040))], massa('#A9D04E', digital=.4), .007, 4, lp); [rolinho('teia', [(-.38, -.18, 1.50 - .09 * k), (-.38 + .06 * k, -.18, 1.50 - .05 * k), (-.38 + .09 * k, -.18, 1.50)], .004, massa('#FFFFFF', digital=0), g) for k in (1, 2, 3)]
    T = lag_mini((-.18, -.45, .02), 0, 1.95, palp=.30, boca='triste', maos={1: [(.130, -.040, .300), (.150, .02, .220)], -1: [(-.110, -.090, .250), (-.030, -.130, .235)]}); rz = T['raborz']; sc = bolha('gord', [((0, 0, 0), (.080, .05, .070)), ((0, 0, .065), (.026, .022, .026))], massa('#FFE9A8', brilho=.6), .009, 5); C = Cam((0, (0, -4.8, 1.25), (0, .1, .98), 66, (0, -.2, .9)))
    def pose(t):
        C(t); rz.location = (.070, .055, .10); rz.rotation_euler = (R(6), 0, R(-62)); [setattr(q, 'rotation_euler', (R(9), 0, R(5 * SEN(t * 6 - i * .5)))) for i, q in enumerate(T['rabo'])]; f = 1 - .30 * vai(t, .5, .9, 0, 1); rz.scale = (f, 1, f); encara(T, 12 * vai(t, .3, .5, 0, 1) * (t < 1.05), 0, 0); k = vai(t, .55, 1.0, 0, 1); bpy.context.view_layer.update(); a = T['rabo'][3].matrix_world.translation; b = T['cabeca'].matrix_world @ Vector((0, -.19, -.04)); p = a.lerp(b, k); sc.location = (p.x, p.y - .10 - .1 * SEN(k * M.pi), p.z + .25 * SEN(k * M.pi)); esconde(sc, t < .45 or t > 1.02); fala(T, 'triste' if t < .7 else 'aberta' if t < 1.05 else 'feliz'); rosto(T, .5 if t < .45 else 0, 0, .32 if t < 1.05 else .60); T['cabeca'].scale = (1 + .05 * SEN(t * 24) * (t > 1.05), 1, 1)
    return pose


def cofrinho(loc, e=1.0):
    """Cofre de porquinho, só que é um rabo de lagartixa enrolado com moedas."""
    g = vazio('cofrinho', loc, esc=e); A, B = pele(), massa(FAIXA, digital=0); [bola('cfg', (-.24 + .115 * i, 0, .20 + .012 * i * i * .4), (.16 * (1 - .085 * i), .15 * (1 - .085 * i), .165 * (1 - .085 * i)), (A, B)[i % 2], g) for i in range(7)]; [prato('cfp', (x, y, .035), .040, .07, B, g) for x in (-.24, .02) for y in (-.08, .08)]; tijolo('cff', (-.10, 0, .372), (.14, .035, .012), massa('#2A1B18', digital=0), .004, pai=g, torto=0, cortes=0); return g


@cena('80', 121.83)
def c80():
    sala((-.62, 2.30)); mesa(.62, -.25, 2.2, .8); cf = cofrinho((.18, -.35, .62), 1.15); J = juninho((-.46, .62, .02), 36, (.6, -.2), (6, 0, 0), JUN_V, 'feliz', .10); V = vassoura(e=1.12); rd = random.Random(6); OU = ouro(); MO = []
    for i in range(30): m_ = prato('moeda', (0, 0, 0), .058, .018, OU, chanfro=.005); MO.append((m_, rd.uniform(-1.3, 1.3), rd.uniform(-1.5, .2), rd.uniform(1.6, 3.6), rd.uniform(-900, 900)))
    CC = [bola('caco', (0, 0, 0), (rd.uniform(.05, .10), .03, rd.uniform(.05, .09)), pele() if i % 2 else massa(FAIXA, digital=0), seg=10) for i in range(9)]; CV = [(rd.uniform(-1.2, 1.2), rd.uniform(-1.2, .1), rd.uniform(.8, 2.2)) for _ in CC]; po = poeira([(-.1, -.5), (.4, -.5), (.2, -.2)]); C = Cam((0, (.05, -4.7, 1.45), (.05, 0, 1.08), 56, (0, -.2, 1.0)))
    def pose(t):
        C(t); H = .62; k = min(1, max(0, t / H)) ** 2.4; b = pulo(t, H, .3, .06); a0, a1 = Vector((-.55, -.10, 2.55)), Vector((.16, -.42, .98)); al = a0.lerp(a1, k); al.z += b; J['raiz'].rotation_euler = (R(-4 + 10 * k), 0, R(36)); segura(J, V, tuple(al)); u = t - H; esconde(cf, u >= 0); cf.location.x = .18 + forca(t, 50, .008) * (.25 < t < H)
        for m_, vx, vy, vz, w in MO: m_.hide_render = u < 0; q = max(0, u); z_ = .85 + vz * q - 4.2 * q * q; pis = .66 if abs(.18 + vx * q) < 1.05 and -.62 < -.35 + vy * q < .12 else .03; m_.location = (.18 + vx * min(q, 1.1), -.35 + vy * min(q, 1.1), max(pis, z_)); m_.rotation_euler = (R(w * q * .6), R(w * q), 0) if z_ > pis else (0, 0, 0)
        for o, (vx, vy, vz) in zip(CC, CV): o.hide_render = u < 0; q = max(0, u); o.location = (.18 + vx * min(q, .9), -.35 + vy * min(q, .9), max(.05 if abs(vx * q) > 1 else .66, .85 + vz * q - 4.2 * q * q)); o.rotation_euler = (q * 5, q * 7, 0)
        sobe_po(po, t, H, 1.6, .70, .5); rosto(J, .5, -.3 if t < 1.0 else -.1, .10 if t < H else 0); boca(J, 'feliz' if t < 1.0 else 'triste')
    return pose


@cena('81', 124.10)
def c81():
    sala(None); L = apelido('FUNDO DE|GARANTIA', 1.98, -.10, .282); T = lag_mini((0, -.20, .02), 0, 1.75, rabo=False, palp=.40, boca='triste', maos={1: [(.140, -.060, .280), (.075, -.165, .230)], -1: [(-.140, -.060, .280), (-.075, -.165, .230)]}); OU = ouro(); rd = random.Random(8); [prato('moeda', (rd.uniform(-.72, .72), rd.uniform(-.75, .25), .034 + .018 * (i % 3)), .058, .018, OU, rot=(rd.uniform(-9, 9), rd.uniform(-9, 9), 0), chanfro=.005) for i in range(40)]; cd = vazio('carteira', (0, -.52, .40), None, (-12, 0, 0)); tijolo('cdc', (0, 0, 0), (.30, .035, .38), massa('#2D5FC4', digital=.3), .010, pai=cd); letras('CARTEIRA', (0, -.020, .10), .052, massa('#FFE27A', digital=0), FONTE, (90, 0, 0), .003, cd); letras('DA JUREMA', (0, -.020, .035), .042, massa('#FFE27A', digital=0), FONTE, (90, 0, 0), .003, cd); silhueta(cd, .19, '#FFE27A', (0, -.028, -.07)); mo = prato('moedac', (0, 0, 0), .058, .018, OU, chanfro=.005); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.12), 64, (0, -.3, .9)))
    def pose(t): C(t); cair(L, t, .63, .030); encara(T, 14 * (t < 1.1), 0, 0); rosto(T, 0, -.5 if t < 1.1 else 0, pisca(t, (.7, 1.15), .40)); q = max(0, .55 - t); mo.location = (.03, -.58, 1.02 + 7 * q * q) if q > 0 else (.03 + .5 * (t - .55), -.62, max(.05, 1.02 + 1.0 * (t - .55) - 4.5 * (t - .55) ** 2)); mo.rotation_euler = (R(90 + 500 * t), 0, 0); T['cabeca'].location.z = .500 - .02 * pulo(t, .53, .18, 1)
    return pose


# ---------- 126 a 136 s: a moral, a pergunta e a volta para a vassourada ----------
@cena('82', 125.96)
def c82():
    sala(None, (0, 1.05, 2.72), forca_=80); g = vazio('quadrao', (0, 1.40, 1.46)); OU = ouro(); tijolo('qdt', (0, .02, 0), (.98, .04, 1.18), massa('#7A2E4A', digital=.3), .01, pai=g); [bolha('qdm', [(a, b, .060, .060)], OU, .014, 6, g, mao=.004) for a, b in (((-.52, 0, -.62), (-.52, 0, .62)), ((.52, 0, -.62), (.52, 0, .62)), ((-.52, 0, .62), (.52, 0, .62)), ((-.52, 0, -.62), (.52, 0, -.62)))]; [bola('qdb', (s * .52, -.02, z_), .10, OU, g) for s in (1, -1) for z_ in (.62, -.62)]; tijolo('qdp', (0, -.07, -.76), (.74, .03, .15), OU, .012, pai=g); letras('FUNCIONÁRIA', (0, -.09, -.735), .072, massa('#5A3A10', digital=0), FONTE, (90, 0, 0), .003, g); letras('DO MÊS', (0, -.09, -.800), .058, massa('#5A3A10', digital=0), FONTE, (90, 0, 0), .003, g)
    T = lag_mini((0, 1.30, .92), 0, 1.75, rabo=False, palp=.24, maos={1: [(.120, -.050, .270), (.055, -.120, .235)], -1: [(-.140, .010, .320), (-.150, .02, .240)]}); T['raiz'].scale = (1.75, 1.0, 1.75); [esconde(q) for q in T['pernas'].values()]; [fumaca((s * .50, .9, .30), .01) for s in ()]; v = vo((-.42, -.05, -.42), 200, pose='normal'); J = juninho((.42, -.05, -.42), 160); C = Cam((0, (0, -5.0, 1.10), (0, .8, 1.32), 62, (0, 1.2, 1.4)), (1.0, (0, -3.0, 1.40), (0, 1.2, 1.44), 72, (0, 1.2, 1.4)))
    def pose(t): C(t); g.rotation_euler = (0, R(2.2 * SEN(t * 5) * max(0, 1 - t)), 0); [esconde(q, t >= 1.0) for q in (v, J)]; cab(v, -14, 0, 8); cab(J, -14, 0, -8); piscada = pulo(t, 1.45, .35, 1); rosto(T, 0, 0, .24); piscar(T['palp'][0], .24 + .74 * piscada)
    return pose


@cena('83', 128.07)
def c83():
    sala(None); T = na_parede(-.10, 1.25, 180, e=1.75, palp=.16); rd = random.Random(2); BB = [(mariposa((0, 0, 0), .9, '#CFE3F2')['raiz'] if i % 2 else barata((0, 0, 0), (90, 0, rd.uniform(0, 360)), .85), x, z_) for i, (x, z_) in enumerate(((-.52, 1.72), (-.22, 1.98), (.12, 1.86), (.44, 2.0), (.55, 1.60)))]; [setattr(o, 'rotation_euler', (R(90), 0, 0)) for i, (o, _, _) in enumerate(BB) if i % 2]; lg = rolinho('linguona', [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .024, massa('#F0788A', brilho=.7), raios=[1, .9, 1.5]); av = [bolha('avent', [((0, .02, .008), (.080, .13, .060))], massa('#FFFFFF', digital=.3), .010, 4, T['raiz']) for _ in ()]; BR = [[tijolo('brl', (0, 0, 0), (.16, .010, .028), emissao('#FFFFFF', 1.4), .004, (0, r_, 0), torto=0, cortes=0) for r_ in (0, 90)] for _ in BB]; C = Cam((0, (0, -4.2, 1.50), (0, 1.3, 1.52), 64, (0, 1.3, 1.5)))
    def pose(t):
        C(t); n = len(BB); per = .26; i = int(t / per); u = (t % per) / per; f = SEN(M.pi * u) if i < n else 0; x = -.12 + .16 * SEN(t * 4); anda_l(T, x, 1.22, 180 + 10 * SEN(t * 4)); corre_l(T, t, 24, 14); encara(T, 0, 0, 0); fala(T, 'aberta' if f > .1 else 'feliz'); bpy.context.view_layer.update(); b = T['cabeca'].matrix_world @ Vector((0, -.170, -.035)); al = Vector((BB[min(i, n - 1)][1], 1.40, BB[min(i, n - 1)][2])); rosto(T, (al.x - x) * 1.4 if i < n else 0, .9 if i < n else 0, .06 if i < n else .30); aponta(lg, tuple(b), tuple(al)); lg.scale = (1, 1, max(.001, (al - b).length * f)); lg.hide_render = f <= .05
        for k, (o, bx, bz) in enumerate(BB): peg = t > (k + .5) * per; o.location = tuple(b.lerp(al, f)) if peg and k == i else (bx, 1.44, bz); esconde(o, peg and k != i); w = (t - (k + .5) * per) / .35; s = SEN(M.pi * w) if 0 < w < 1 else 0; [(setattr(q, 'location', (bx, 1.36, bz)), setattr(q, 'scale', (max(.001, s),) * 3), setattr(q, 'hide_render', s < .05)) for q in BR[k]]
    return pose


@cena('84', 129.67)
def c84():
    sala((-.62, 2.32), (.60, .9, 2.42)); T = lag_mini((0, -.35, .02), 0, 2.4, rabo=False, palp=.10, maos={1: [(.120, -.060, .340), (.090, -.180, .360)], -1: [(-.140, .0, .330), (-.095, -.04, .255)]}); C = Cam((0, (0, -3.7, 1.30), (0, -.2, 1.12), 68, (0, -.6, 1.2)))
    def pose(t): C(t); k = cai(t, .0, .25); T['raiz'].location = (0, .1 - .45 * k, .02); acena(T, 1, -10 * abs(SEN(t * 11)), 0, 0); encara(T, 0, 7 * vai(t, .3, .5, 0, 1), 0); rosto(T, 0, 0, pisca(t, (.5,), .08)); fala(T, 'aberta' if int(t * 9) % 2 else 'feliz')
    return pose


@cena('85', 130.66)
def c85():
    sala((-.62, 2.32), (.60, .9, 2.42)); T = lag_mini((0, -.10, .02), 0, 2.1, rabo=False, palp=.16, maos={1: [(.130, -.060, .330), (.100, -.130, .330)], -1: [(-.130, -.060, .330), (-.100, -.130, .330)]}); cr = crache(None, (0, -.62, .84), 1.45); FT = vazio('foto', (0, -.030, .020), cr, esc=.60); T3 = _mini_rosto(FT); it = letras('?', (0, -.040, .040), .25, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .010, cr); C = Cam((0, (0, -4.4, 1.14), (0, 0, .82), 66, (0, -.6, 1.0)), (1.15, (0, -3.2, .98), (0, 0, .62), 60, (0, -.62, .9)))   # crachá inteiro acima da legenda
    NM = [o for o in cr.children_recursive if o.type == 'FONT' or 'letra' in o.name.lower()]
    def pose(t):
        C(t); k = cai(t, .05, .35); cr.location.z = .84 - 1.2 * (1 - k); cr.rotation_euler = (R(-4), R(3 * SEN(t * 5)), 0); s = cai(t, 1.30, .3) * (1 + .08 * SEN(t * 10)); it.scale = (max(.001, s),) * 3; esconde(FT, t > 1.28); encara(T, 0, 0, 0); rosto(T, 0, -.4 if t < .8 else 0, pisca(t, (.8, 1.7), .16))
    return pose
def _mini_rosto(pai):
    h = lagartixa((0, 0, -.52), pose='pe', e=1.0, rabo=False, palp=.14, pai=pai); h['raiz'].scale = (1, .30, 1)
    for o in h['raiz'].children:
        if o is not h['cabeca']:
            for q in (o, *o.children_recursive): q.hide_render = True; q['h0'] = 1
    return h


@cena('86', 133.05)
def c86():
    sala((-.62, 2.32)); penumbra(.72); T = na_parede(.32, 1.62, 0, e=1.35, palp=.62, boca='reta'); J = juninho((-1.2, .55, .02), 62, (.8, .6), (-8, 0, 0), JUN_V, 'feliz', .20); V = vassoura(e=1.12); Z = zzz((0, 0, 0), 3, .12); C = Cam((0, (-.02, -4.4, 1.40), (-.02, .9, 1.26), 62, (.2, 1.3, 1.4)))
    def pose(t):
        C(t); p = SEN(t * 7); x = -1.15 + .62 * min(1, t / 1.35); J['raiz'].location = (x, .60, .02 + .05 * abs(p)); J['raiz'].rotation_euler = (R(8), 0, R(58)); [setattr(q, 'rotation_euler', (R(24 * SEN(t * 7 + (0 if s == 1 else M.pi))), 0, 0)) for s, q in J['pernas'].items()]; segura(J, V, (x - .05, .05, 2.45)); encara(T, 0, 6 * SEN(t * 2), 0); rosto(T, -.8 if t > 1.15 else 0, 0, .66 if t < 1.1 else .04); rosto(J, .7, .5, .22); ondula(T['rabo'], t, 3, 7); sobe_z(Z, t, (.52, 1.0, 1.80)); [setattr(z_[0] if isinstance(z_, tuple) else z_, 'hide_render', t > 1.1) for z_ in Z]
    return pose


D87 = 134.68
@cena('87', D87)
def c87():
    """"Você já sabe o que falar…" = a mesma vassourada da cena 01, um instante antes. O quadro seguinte ao último deste plano é o primeiro do vídeo."""
    pose = _golpe(); d = round(FIM * FPS) / FPS - round(D87 * FPS) / FPS; return lambda t: pose(t - d)
