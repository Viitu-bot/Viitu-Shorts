"""Piloto "Por que o CARAMELO não entra na casinha?" — uma função por cena, no tempo exato da fala (projetos/bv001_caramelo/palavras.json).
CENAS = (nome, começo no vídeo, função). A duração é até o começo da próxima."""
from anim_teste import *
from pecas import *

M = math; SEN = math.sin


class Cam:
    """Câmera com cortes dentro da mesma cena: [(segundo, onde fica, para onde olha, lente, foco)]. Parada entre os cortes (rende e é stop-motion)."""
    def __init__(s, *c, f=2.8): s.c = c; a = c[0]; s.o = camera(a[1], a[2], a[3], a[4], f)
    def __call__(s, t):
        a = ([c for c in s.c if c[0] <= t + 1e-6] or s.c[:1])[-1]; s.o.location = a[1]; olhar(s.o, a[2]); s.o.data.lens = a[3]; s.o.data.dof.focus_distance = (Vector(a[4]) - Vector(a[1])).length


def cab(T, x=0, y=0, z=0): T['cabeca'].rotation_euler = (R(x), R(y), R(z))
def vai(t, a, b, x, y): return rampa(t, a, b, x, y)
def pulo(t, a, d, h): u = (t - a) / d; return h * SEN(M.pi * u) if 0 < u < 1 else 0
def amassa(o, t, a, forca=.22, d=.45, e=1.0):
    """Achata na batida e volta com balanço."""
    k = 1 - cai(t, a, d) if t >= a else 0; o.scale = (e * (1 + forca * .5 * k), e * (1 + forca * .5 * k), e * (1 - forca * k))
def filho(T, nome): return next(o for o in T['raiz'].children_recursive if o.name.split('.')[0] == nome)
def respira(T, t, v=2.2, a=.035): c = filho(T, 'corpo'); c.scale = (1, 1, 1 + a * SEN(t * v))
def rabo(T, t, v=9, a=16): T['rabo'].rotation_euler = (0, 0, R(a * SEN(t * v)))
def some(T, s):
    for e in T['olhos']: e['oculto'] = int(s)
    for o in T['raiz'].children_recursive: o.hide_render = s or (o.name.split('.')[0] == 'boca' and o['oculta']) if o.name.split('.')[0] == 'boca' else s
def guarda_boca(T):
    for o in T['bocas'].values(): o['oculta'] = o.hide_render
def poeira(pts): return [(fumaca((0, 0, 0)), x, y) for x, y in pts]
def sobe_po(P, t, a, e=1.4, z=.08, d=.5):
    for i, (o, x, y) in enumerate(P): u = min(1, max(0, (t - a) / d)); o.location = (x + (-.22 if i % 2 == 0 else .22) * u, y - .12 * u, z + .10 * u); o.scale = (max(.001, SEN(u * M.pi)) * e,) * 3
def anda_vo(T, t, v=11, a=24):
    for s, q in T['pernas'].items(): q.rotation_euler[0] = R(a * SEN(t * v + (0 if s == 1 else M.pi)))
def casa(loc, rot=0, nome='BISCOITO', **k): return casinha(loc, rot, nome, FONTE, **k)
FRENTE = {1: [(.27, -.16, .72), (.24, -.36, .66), (.17, -.50, .62)], -1: [(-.27, -.16, .72), (-.24, -.36, .66), (-.17, -.50, .62)]}
def na_porta(g, e=.78, y=-.46, **k):
    """Caramelo deitado dentro da casinha, com a cara para fora da porta."""
    c = caramelo((k.pop('x', 0), y, .10), pose='deitado', **k); c['raiz'].parent = g; c['raiz'].scale = (e,) * 3; filho(c, 'rabo').hide_render = True; return c
def zzz(loc, n=3, tam=.16):
    L = [letras('Z', loc, tam * (1 + i * .25), massa('#FFFFFF', digital=0), FONTE, (84, 0, 0), .014) for i in range(n)]
    for o in L: o.visible_shadow = False      # sem isto a sombra do Z vira mancha na cara
    return L
def sobe_z(L, t, loc, v=.55, alt=.75):
    for i, o in enumerate(L): u = (t * v + i / len(L)) % 1; o.location = (loc[0] + .10 * SEN(u * 6) + .22 * u, loc[1], loc[2] + alt * u); s = max(.001, min(1, 3.2 * SEN(u * M.pi))); o.scale = (s,) * 3; o.rotation_euler = (R(84), R(14 * SEN(u * 9)), 0)


def c04():
    quintal(True); casa((.42, .62, .02), -16, olhos=True); tapete((-.42, -.62, .02), 6); lata((1.15, .4, .02), 'espada', '#4FB0E5')
    d = caramelo((1.0, -.25, .03), pose='empe', palp=(.45, .40), boca='triste'); C = Cam((0, (0, -6.0, 1.5), (0, 0, .80), 66, (0, -.3, .5)))
    def pose(t):
        C(t); x = vai(t, -.4, 1.5, 1.35, -.40); d['raiz'].location = (x, -.42, .03 + .012 * abs(SEN(t * 11))); d['raiz'].rotation_euler[2] = R(-90); andar(d, t * 11, 26 if t < 1.5 else 5)
        cab(d, 4, 0, vai(t, .3, .55, 10, -34) + vai(t, .85, 1.0, 0, 40)); rosto(d, vai(t, .3, .4, 0, -.7), 0, (.5, .45)); rabo(d, t, 8, 8)      # olha a casinha de lado e passa reto
    return pose


def c05():
    quintal(True, roupa=False); g = casa((0, .55, .02), 0, olhos=True); oz = [o for o in bpy.context.scene.objects if o.name.startswith('oz')]; e0 = {o.name: o.scale[2] for o in oz}
    C = Cam((0, (-.12, -2.5, .62), (0, .1, .50), 58, (0, .1, .4)))
    def pose(t):
        C(t); a = 0.03 if t < .28 else .05 if .72 < t < .84 else 1
        for o in oz: o.scale[2] = e0[o.name] * a * (1 if t < .5 else 1.25)
    return pose


def c06():
    quintal(True); casa((.55, .85, .02), -16, olhos=True); tapete((-.02, -.45, .02), 4); d = caramelo((-.05, -.42, .06), vira=10, pose='deitado', palp=(.97, .97), boca='feliz', cabeca=(-4, 0, 6)); Z = zzz((0, 0, 0)); lata((-1.0, .7, .02), 'mj', '#F2668B')
    C = Cam((0, (-.10, -5.4, 1.75), (.0, 0, .58), 72, (0, -.7, .4)))
    def pose(t): C(t); respira(d, t, 4, .05); rabo(d, t, 5, 9); cab(d, -4 + 2.5 * SEN(t * 4), 0, 6); sobe_z(Z, t, (.12, -.75, .62))
    return pose


def solzao(loc, r=.42):
    g = vazio('solzao', loc); A, L = emissao('#FFC43A', .62), emissao('#FF9A2E', .55); bola('sg', (0, 0, 0), (r, r * .5, r), A, g); ra = vazio('raios', (0, .05, 0), g)
    for k in range(12): a = k * M.tau / 12; prato('rai', (M.cos(a) * r * 1.28, 0, SEN(a) * r * 1.28), r * .15, r * .36, L, ra, r2=.004, rot=(0, 90 - M.degrees(a), 0), chanfro=.004, seg=16)
    ol = [olho('os%d' % s, (s * r * .34, -r * .44, r * .16), r * .19, g, (0, -.6)) for s in (-1, 1)]; pp = [palpebra('ps', (s * r * .34, -r * .44, r * .16), r * .19, massa('#FFB52E', digital=0), g, .5, s * 14) for s in (-1, 1)]
    for a, b in zip(ol, pp): PARES.append((a, b))
    rolinho('bs', [(-r * .34, -r * .50, -r * .18), (0, -r * .56, -r * .36), (r * .34, -r * .50, -r * .18)], r * .045, massa('#8A2E1C', digital=0), g); return g, ra


def c09():
    quintal(roupa=False); g = casa((.02, .40, .02), 0, olhos=True); s, ra = solzao((0, .30, 3.4)); lata((-.98, .5, .02), 'espada', '#4FB0E5'); L = [o for o in bpy.context.scene.objects if o.name.startswith('folha')]
    po = [gota(g, (x, -.48, z), .030) for x, z in ((-.30, .60), (.28, .66), (.02, .72))]; oz = [o for o in bpy.context.scene.objects if o.name.startswith('oz')]
    C = Cam((0, (0, -5.4, 1.25), (0, 0, .98), 62, (0, -.1, .7)))
    def pose(t):
        C(t); k = cai(t, .05, .42); s.location.z = 3.6 - 1.93 * k; ra.rotation_euler = (0, R(t * 60), 0); amassa(g, t, .32, .20, .5)
        for i, o in enumerate(po): u = (t * .9 + i * .37) % 1; o.location = (0, 0, -.30 * u); o.scale = (min(1, u * 4) if .3 < t and u < .92 else .001,) * 3
        for o in oz: o.scale[2] = .032 * (1 if t < .4 or t > .5 else .1)
    return pose


def c10():
    quintal(roupa=False); arvore((.98, .75, .02), 1.0); g = casa((-.30, .20, .02), 0, olhos=False); gm = gamba((0, -.30, .30), 0, .3); gm['raiz'].parent = g; gm['raiz'].scale = (.8,) * 3
    v = vo((-1.25, .20, .02), 90, (0, -.1), (6, 0, 0), FRENTE, 'torta'); P = poeira(((-.2, 0), (-.3, .1))); C = Cam((0, (-.14, -7.2, 1.7), (-.14, 0, 1.02), 63, (0, 0, .7)))
    def pose(t):
        C(t); x = vai(t, .10, .75, -.34, .06) + vai(t, .85, 1.6, 0, .42); an = (.1 < t < .75) or (.85 < t < 1.6); g.location.x = x; g.rotation_euler[1] = R(2.5 * SEN(t * 22) * an)
        v['raiz'].location.x = x - .93; v['raiz'].rotation_euler = (R(0), R(9), R(90)); anda_vo(v, t, 13, 22 * an); cab(v, 6 + 3 * SEN(t * 13) * an)
        cab(gm, 0, 0, vai(t, .2, .35, 0, -34) + vai(t, 1.1, 1.25, 0, 60)); sobe_po(P, (t * 1.0) % .8, .05, 1.0 if an else .001)
        for o, x_, y_ in P: o.location.x += x - .45
    return pose


def c11():
    quintal(roupa=False); g = casa((.05, .35, .02), -66); lx = .53; esc_ = massa('#4A1E22', digital=0, brilho=.1, sss=0); tijolo('vao', (lx - .012, 0, .52), (.03, .34, .24), esc_, .01, pai=g, cortes=0)
    for k in range(3): tijolo('ripav', (lx + .006, 0, .455 + k * .065), (.03, .34, .022), massa('#FFF6E4', digital=0), .006, (0, 28, 0), g, cortes=0)
    pl = tijolo('tampa', (lx + .016, 0, .52), (.045, .38, .28), massa('#F47C6C'), .016, pai=g); m = braco_vo((0, 0, 0)); F = [fumaca((0, 0, 0)) for _ in range(5)]; LA = massa('#FF8A3C', digital=0, brilho=.3)
    for f in F:
        for c in f.children: c.data.materials[0] = LA
    n = Vector((M.cos(R(-66)), SEN(R(-66)), 0)); w = Vector((.05, .35, .54)) + n * lx; C = Cam((0, (.75, -3.9, 1.15), (.12, 0, .58), 66, w), (1.5, (-.25, -4.6, 1.0), (.10, 0, .66), 62, w))
    def pose(t):
        C(t); d = vai(t, -.1, .38, 1.1, .17) + vai(t, .62, .95, 0, 1.6); m.location = w + n * d + Vector((0, 0, .02)); m.rotation_euler = (R(-6), 0, R(24))
        u = max(0, t - .46); pl.location = (lx + .016 + min(.42, u * 1.3), 0, max(.06, .52 - 3.4 * u * u)); pl.rotation_euler = (0, R(min(90, u * 260)), 0)
        for i, f in enumerate(F): q = ((t - .8) * .95 + i / 5) % 1; f.location = w + n * (.1 + q * .85) + Vector((0, 0, q * q * .8)); f.scale = (max(.001, SEN(q * M.pi)) * 1.5 if t > .8 + 0 * i else .001,) * 3
    return pose


def c13():
    quintal(); casa((-.12, .55, .02), 0, None); p = pinguim((-.12, .3, .10), 0, 1.0); d = caramelo((.62, -.35, .02), vira=-34, mira=(-.5, -.2), palp=(.1, .1), boca='feliz'); lata((-1.0, .45, .02), 'espada', '#4FB0E5')
    L = apelido('AR DA|VÓ', 1.92, .05, .40); C = Cam((0, (.02, -6.0, 1.4), (.02, 0, 1.02), 63, (0, -.4, .6)))
    def pose(t):
        C(t); y = vai(t, .05, .75, .25, -.52); p['raiz'].location = (-.14, y, .02 + .07 * (y > -.02) + .025 * abs(SEN(t * 15)) * (t < .75)); p['raiz'].rotation_euler = (0, R(7 * SEN(t * 15) * (t < .75)), R(vai(t, 1.45, 1.6, 0, 28)))
        for i, a in enumerate(p['asas']): a.rotation_euler = (0, R((1 if i == 0 else -1) * (20 + 26 * abs(SEN(t * 12)) * (t > .75))), 0)
        cair(L, t, .55, .05); cab(d, 0, vai(t, .5, .7, 0, 10), -4); rosto(d, vai(t, 1.5, 1.6, -.6, -.1), vai(t, 1.5, 1.6, -.4, 0), pisca(t, (.4, 1.55), .08)); rabo(d, t, 14, 14)
    return pose


GELO = '#BFE9FF'
def c14():
    quintal(True); casa((.52, .75, .02), -14); g = vazio('gelo', (0, -.3, .032)); prato('pg', (0, 0, 0), 2.35, .016, liso(GELO, .08, coat=1), g, chanfro=.004, seg=64); d = caramelo((.42, -.45, .03), vira=-28, pose='deitado', palp=(.9, .9), boca='reta')
    p = pinguim((0, 0, 0), 0, 1.0); C = Cam((0, (.05, -5.6, 1.7), (.05, 0, .72), 66, (0, -.4, .4))); LI = lata((-1.05, .6, .02), 'mj', '#F2668B')
    def pose(t):
        C(t); k = vai(t, .0, .75, .02, 1); g.scale = (k, k, 1); x = 1.6 - 2.5 * max(0, t - .55) / 1.0; p['raiz'].location = (x, -.98 + .1 * t, .17); p['raiz'].rotation_euler = (R(80), 0, R(-90 + 14 * SEN(t * 5)))
        a = t > .7; d['raiz'].location.x = .42 + .012 * SEN(t * 75) * a; rosto(d, vai(t, .75, .9, 0, -.5), -.2, vai(t, .62, .7, .95, .02)); boca(d, 'triste' if a else 'reta'); cab(d, vai(t, .62, .72, 4, -10), 0, vai(t, .8, 1.3, 20, -34))
    return pose


def c15():
    quintal(True, roupa=False); prato('pg', (0, -.3, .032), 2.35, .016, liso(GELO, .08, coat=1), chanfro=.004, seg=64); casa((.60, .95, .02), -14); d = caramelo((0, -.25, .045), vira=8, pose='deitado', palp=(.05, .05), boca='triste'); h = d['cabeca']
    pi = prato('pingo', (0, -.325, -.10), .004, .14, liso('#CDEFFF', .05, coat=1), h, r2=.022, chanfro=.003, seg=16); A = [massa('#FFFFFF', digital=0), massa('#8FD0F5', digital=0)]
    F = particulas(34, A, .02, ((-.75, .75), (-.75, .1), (.05, .05)), 3); C = Cam((0, (.12, -4.2, .92), (0, 0, .44), 74, (0, -.5, .35))); N = bola('friob', (0, -.318, -.012), (.053, .039, .039), massa('#7FB6E8', digital=0), h)
    def pose(t):
        C(t); s = SEN(t * 80); d['raiz'].location.x = .012 * s; cab(d, -5 + (vai(t, .3, .4, 0, -8)), 3 * SEN(t * 61), 0); pi.scale = (1, 1, max(.02, vai(t, .5, 1.6, .02, 1))); pi.location.z = -.045 - .07 * pi.scale[2]
        N.hide_render = t < .45; rosto(d, 0, vai(t, 1.2, 1.35, -.5, 0), pisca(t, (.3, 1.3), .02 if t > .3 else .45))
        for o, x, y, z, f in F: u = (f + t * .75) % 1; o.location = (x + .05 * SEN(u * 9 + f * 20), y, .05 + .85 * u); o.scale = (.022 * min(1, 4 * SEN(u * M.pi)) + .0005,) * 3
    return pose


def c16():
    quintal(); G = vazio('forca', (0, 0, .02)); v = vo((-.10, .20, 0), 0, (0, .5), (-12, 0, 0), 'alto', 'feliz'); g = casa((-.10, .20, 1.54), 0, 'BISCOITO'); v['raiz'].parent = G; g.parent = G; gm = gamba((0, -.36, .30), 0, .1); gm['raiz'].parent = g; gm['raiz'].scale = (.8,) * 3
    d = caramelo((.62, -.45, .02), vira=-26, mira=(-.4, .8), cabeca=(-20, 0, 0), palp=(.02, .02), boca='triste'); P = poeira(((-.35, .1), (.2, .1))); C = Cam((0, (0, -7.6, 1.75), (0, 0, 1.22), 60, (0, 0, 1)))
    def pose(t):
        C(t); k = cai(t, .22, .55); a = .60 + .40 * k; G.scale = (1 + .22 * (1 - a), 1 + .22 * (1 - a), a); sobe_po(P, t, .2); treme = 1.2 * SEN(t * 46) * (t > .9); g.rotation_euler[1] = R(treme); G.location.x = .006 * SEN(t * 46) * (t > .9)
        cab(gm, vai(t, .6, .7, 0, 22), 0, vai(t, 1.3, 1.45, 0, -30)); cab(d, vai(t, .1, .5, 4, -26), vai(t, 1.4, 1.5, 0, 9), 0); cab(v, -10, 4 * SEN(t * 9), 0)
        for s, q in v['pernas'].items(): q.rotation_euler[0] = R(6 * SEN(t * 23 + s))
    return pose


def c17():
    quintal(); B = tijolinhos((-.36, .36), (.32, .88), 2, .02); g = casa((0, .60, 3), 0); gm = gamba((0, -.36, .30), 0, .2); gm['raiz'].parent = g; gm['raiz'].scale = (.8,) * 3; P = poeira(((-.6, .2), (.6, .2), (-.3, .1), (.3, .1))); lata((-1.05, .3, .02), 'espada', '#4FB0E5')
    p = pinguim((0, 0, 0), 0, .72); L = apelido('PISO|SUSPENSO', 1.96, -.05, .32); d = caramelo((.76, -.30, .02), vira=-30, mira=(-.5, -.2), palp=(.1, .1)); d['raiz'].scale = (.9,) * 3
    C = Cam((0, (0, -6.6, 1.5), (0, 0, 1.0), 60, (0, .2, .6)), (1.5, (.06, -5.6, .66), (.06, 0, .92), 58, (0, .1, .5)))
    def pose(t):
        C(t)
        for i, b in enumerate(B): k = cai(t, .02 + i * .11, .3); b.location.z = .02 + 1.9 * (1 - min(1, k)); b.hide_render = k <= 0
        q = min(1, max(0, (t - .55) / .22)); g.location.z = .245 + 2.4 * (1 - q * q); amassa(g, t, .77, .22, .5); g.hide_render = False; gm['raiz'].location.z = .30 + pulo(t, .8, .3, .10); sobe_po(P, t, .77, 1.5, .1)
        x = -1.5 + 1.9 * max(0, t - 1.85); p['raiz'].location = (x, .12, .15); p['raiz'].rotation_euler = (R(82), 0, R(90)); cair(L, t, 1.98, .04); cab(gm, vai(t, 2.1, 2.2, 0, 22), 0, vai(t, 1.95, 2.2, 0, -30) + vai(t, 2.3, 2.9, 0, 62))
        cab(d, 0, 0, vai(t, .0, .1, 0, -4)); rosto(d, -.5, vai(t, .7, .8, .5, -.2), pisca(t, (.8, 2.4), .1)); rabo(d, t, 10, 12)
    return pose


def c19():
    quintal(roupa=False, cob=False); g, P = mansao((.08, .62, .02)); J = juninho((-.72, -.35, .02), 24, (.5, .3), (-6, 0, 10), {1: [(.34, -.06, 1.12), (.40, -.12, 1.30), (.38, -.18, 1.46)]}); ma = J['bracos'][1]
    mt = vazio('martelo', (.20, -.18, .46), ma); rolinho('cabo', [(0, 0, -.06), (0, 0, .10), (0, 0, .22)], .018, massa('#8A5A3C'), mt); prato('mt', (0, 0, .24), .05, .16, massa('#6C7A86', brilho=.7), mt, rot=(90, 0, 0), chanfro=.012)
    d = caramelo((.62, -.72, .02), vira=-10, mira=(-.2, .5), palp=(.5, .45), boca='reta'); d['raiz'].scale = (.85,) * 3; PO = [poeira(((-.9 + i * .1, .1), (.95 - i * .1, .1))) for i in range(4)]
    X = vazio('xis', (.08, -.62, 1.35)); VM = massa('#E0242C', digital=.3, brilho=.6); [rolinho('x', [(-s * .52, 0, .62), (0, 0, 0), (s * .52, 0, -.62)], .12, VM, X) for s in (1, -1)]; T0 = (.55, 1.0, 1.42, 1.82)
    C = Cam((0, (0, -8.0, 1.7), (0, 0, 1.34), 62, (0, .2, 1.0)))
    def pose(t):
        C(t)
        for i, p in enumerate(P):
            q = min(1, max(0, (t - T0[i] + .2) / .2)); p.location.z = p['z0'] + 3 * (1 - q * q); amassa(p, t, T0[i], .24, .42)
            for o in p.children_recursive: o.hide_render = q <= 0
            sobe_po(PO[i], t, T0[i], 1.5, .1 + p['z0'])
        ma.rotation_euler = (R(-20 + 34 * SEN(t * 15) * (t < 2.0)), 0, 0); J['raiz'].location.z = .02 + abs(.10 * SEN(t * 11)) * (2.0 < t < 2.7); cab(J, -6, 0, 10 + 8 * SEN(t * 9) * (t < 2.7) + vai(t, 2.85, 2.95, 0, -30)); boca(J, 'feliz' if t < 2.85 else 'triste')
        rosto(J, .5, .4 if t < 2.85 else 0, pisca(t, (1.0, 2.1), .12 if t < 2.85 else .02)); k = cai(t, 2.72, .3); X.scale = (max(.001, 2.2 - 1.2 * min(1, k)) if k > 0 else .001, 1, max(.001, 2.2 - 1.2 * min(1, k)) if k > 0 else .001)
        for o in X.children: o.hide_render = k <= 0
        cab(d, vai(t, .4, .6, 0, -16) + vai(t, 2.7, 2.8, 0, 18), 0, vai(t, 2.75, 2.9, 0, 8)); rosto(d, vai(t, 2.7, 2.8, -.2, 0), vai(t, 2.7, 2.8, .7, 0), pisca(t, (.5, 1.42, 2.95), .5))
    return pose


def c21():
    quintal(True); corte((0, .25, .02), 1.42, .62, .85); d = caramelo((.22, .02, .11), -82, pose='deitado', palp=(.97, .97), boca='feliz', cabeca=(-4, 0, 18)); d['raiz'].scale = (.86,) * 3; bpy.data.lights['dentro'].energy = 4; Q = bpy.data.lights.new('quente', 'POINT'); Q.color = (1, .48, .16); Q.shadow_soft_size = .3; qo = bpy.data.objects.new('quente', Q); bpy.context.scene.collection.objects.link(qo); qo.location = (.05, -.12, .82)
    LA = [massa('#FF9A3C', digital=0), massa('#FFC25A', digital=0)]; O = [rolinho('onda', [(SEN(k * 1.3) * .035, 0, k * .055) for k in range(7)], .017, LA[i % 2], raios=[.2, .8, 1, 1, 1, .8, .2]) for i in range(5)]; p = pinguim((-1.02, -.35, .02), 30, .9)
    C = Cam((0, (0, -5.6, 1.25), (0, 0, .72), 62, (0, -.1, .5)), (1.75, (-.35, -4.2, .95), (-.16, 0, .56), 72, (-.1, -.1, .4)))
    def pose(t):
        C(t); Q.energy = 3 + 3 * round(min(4, max(0, (t - .3) * 5))); respira(d, t, 4, .06); cab(d, -4 + 2 * SEN(t * 4), 0, 18)
        for i, o in enumerate(O): u = (t * .7 + i / 5) % 1; o.location = (-.10 + i * .13, -.05, .42 + .42 * u); o.scale = (1, 1, 1) if .12 < u < .9 and t > .5 else (.001,) * 3; o.hide_render = not (.12 < u < .9 and t > .5)
        for i, a in enumerate(p['asas']): a.rotation_euler = (0, R((1 if i == 0 else -1) * (30 + 30 * abs(SEN(t * 13)))), 0)
    return pose


def c22():
    limpar(); PARES.clear(); caquinho(-3.4, 3.4, -4.5, 2.6, ['#DCEBFA', '#8FB4DA', '#6E97C6', '#F4F9FF'], '#C8D8EA', .42); tijolo('ph', (0, 2.7, 3.2), (8, .2, 6.6), massa('#A9C8EA', escala=.4)); tijolo('rh', (0, 2.58, .22), (8, .1, .4), massa('#F4F9FF'), .03)
    ceu('#dbe9ff', '#8fb2ee', .85); sol((40, 5, 24), 1.9, '#d6e4ff', 8); area((0, -3.4, 3), (0, 0, .6), 2.4, 60, '#e4eeff'); bpy.context.view_layer.update()
    for x in (-1.35, 1.35):
        prato('co', (x, 1.6, 2.2), .22, 4.4, massa('#F4F9FF', escala=.6), chanfro=.03); prato('cb', (x, 1.6, .12), .33, .24, massa('#F4F9FF'), chanfro=.04)
        for zz in (1.1, 2.4): bolha('gl', [((x + .02, 1.40, zz), .06), ((x + .02, 1.38, zz), (x + .02, 1.38, zz - .30), .05, .008)], liso('#CDEFFF', .06, coat=1), .01, 3)
    l = vazio('lustre', (0, .8, 3.75)); rolinho('cc', [(0, 0, 0), (0, 0, .5), (0, 0, 1.2)], .02, massa('#F4B92E'), l); rolinho('ar', [(M.cos(a) * .55, SEN(a) * .3, 0) for a in [k * M.tau / 10 for k in range(10)]], .035, massa('#F4B92E', brilho=.7), l, fechado=True)
    for k in range(8): a = k * M.tau / 8; bola('vl', (M.cos(a) * .55, SEN(a) * .3, .10), (.045, .045, .09), emissao('#FFF3C4', .9), l)
    for k in range(9): prato('ping', (-.56 + k * .14, -.05, -.14 - .05 * (k % 3)), .003, .16 + .10 * (k % 3), liso('#CDEFFF', .05, coat=1), l, r2=.022, seg=12, chanfro=.002)
    tapete((0, -.2, .02), 0); d = caramelo((0, -.15, .06), 10, pose='deitado', palp=(.05, .05), boca='triste'); B = [fumaca((0, 0, 0)) for _ in range(3)]; C = Cam((0, (0, -9.4, 2.3), (0, 0, 1.62), 60, (0, -.3, .5)), (1.25, (.1, -5.0, .95), (0, 0, .62), 66, (0, -.4, .4)))
    F = particulas(26, massa('#FFFFFF', digital=0), .022, ((-1.4, 1.4), (-1, 1), (0, 0)), 4)
    def pose(t):
        C(t); d['raiz'].location.x = .012 * SEN(t * 78); l.rotation_euler = (0, R(3 * SEN(t * 2.5)), 0); cab(d, vai(t, 0, .8, -14, -4), 0, vai(t, .1, .9, 26, -22)); rosto(d, vai(t, .1, .9, .6, -.5) if t < 1.3 else 0, .2 if t < 1.3 else 0, pisca(t, (.9, 1.9), .04))
        for i, o in enumerate(B): u = (t * .9 + i / 3) % 1; o.location = (-.05 - .30 * u, -.65 - .1 * u, .36 + .30 * u); o.scale = (max(.001, SEN(u * M.pi)) * .8,) * 3
        for o, x, y, z, f in F: u = (f + t * .30) % 1; o.location = (x + .06 * SEN(u * 12 + f * 9), y, 3.6 * (1 - u) + .05)
    return pose


def c23():
    quintal(); d = caramelo((.10, -.15, .02), 90, pose='empe', palp=(.3, .3), mira=(0, 0)); AM = massa('#F4D22E', digital=0, brilho=.6); f = vazio('fita', (-.52, -.42, .42)); tj = tijolo('fm', (.5, 0, 0), (1, .02, .13), AM, .006, pai=f, cortes=0, torto=0)
    for k in range(11): tijolo('mk', (.045 + k * .091, -.013, .03 if k % 2 else .02), (.012, .008, .06 if k % 2 else .085), massa(ESC, digital=0), .003, pai=f, cortes=0, torto=0)
    J = juninho((-1.0, -.25, .02), 60, (.4, -.5), (8, 0, 0), {1: [(.27, -.12, .78), (.22, -.28, .60), (.16, -.40, .48)], -1: [(-.27, -.12, .78), (-.22, -.28, .60), (-.16, -.40, .48)]}); C = Cam((0, (-.20, -6.2, 1.35), (-.20, 0, .92), 56, (0, -.3, .6)))
    def pose(t): C(t); k = cai(t, .12, .4); f.scale = (max(.01, 1.12 * k), 1, 1); cab(d, 0, 0, vai(t, .35, .5, 0, -70)); rosto(d, 0, 0, pisca(t, (.55,), .25)); rabo(d, t, 16, 14); cab(J, 8, 0, 6 * SEN(t * 8))
    return pose


def entra_roda_deita(noite, ta, tb, tc, tz):
    """Casinha em corte: entra pela esquerda (ta), dá uma volta (tb→tc), deita (tz)."""
    quintal(noite, roupa=not noite); g = corte((.12, .30, .02), 1.62, .82, 1.0, aberta=True); e = caramelo((-1.5, .24, .11), pose='empe', palp=(.25, .25), boca='feliz'); d = caramelo((.32, .10, .11), -80, pose='deitado', palp=(.1, .1), boca='feliz')
    for q in (e, d): q['raiz'].scale = (.80,) * 3
    guarda_boca(e); guarda_boca(d); C = Cam((0, (.02, -5.5, 1.25), (.02, 0, .76), 64, (0, 0, .5)))
    if noite: lp = bpy.data.lights.new('abajur', 'POINT'); lp.color = (1, .62, .28); lp.energy = 5; lp.shadow_soft_size = .3; lo = bpy.data.objects.new('abajur', lp); bpy.context.scene.collection.objects.link(lo); lo.location = (.1, -.15, 1.05)
    else: lata((-1.12, .75, .02), 'espada', '#4FB0E5')
    def pose(t):
        C(t); some(e, t >= tz); some(d, t < tz); x = vai(t, ta - .55, ta + .45, -1.35, .12); gi = vai(t, tb, tc, 0, 360); mv = x < .11 or 0 < gi < 360
        e['raiz'].location = (x, .22, vai(t, ta - .1, ta + .1, .02, .11) + .012 * abs(SEN(t * 13)) * mv); e['raiz'].rotation_euler[2] = R(90 + gi); andar(e, t * 13, 24 if mv else 0); rabo(e, t, 14, 16); cab(e, 4, 0, 14 * (0 < gi < 360)); rosto(e, 0, 0, .25)
        amassa(d['raiz'], t, tz, .28, .5, .80); rosto(d, 0, 0, vai(t, tz + .45, tz + .8, .12, .97)); cab(d, vai(t, tz, tz + .3, -12, -2), 0, 22); respira(d, t, 4, .04); rabo(d, t, 10, 12)
    return pose


def c24(): return entra_roda_deita(False, .35, .85, 1.62, 1.72)


def c25():
    quintal(); g = casa((0, .55, .02), 0); d = na_porta(g, palp=(.35, .35), boca='feliz'); tapete((0, -.42, .015), 0).scale = (.95, .62, .8); lata((-.72, .10, .02), 'espada', '#4FB0E5'); lata((.74, .10, .02), 'mj', '#F2668B'); gm = gamba((.0, .22, 1.30), -10, .5); gm['raiz'].scale = (.7,) * 3
    prato('mesa', (1.02, -.35, .30), .16, .03, massa('#FFF6E4'), chanfro=.01); prato('mesap', (1.02, -.35, .16), .025, .28, massa('#FFF6E4')); L = apelido('QUITINETE', 1.86, -.05, .36); prato('xic', (1.02, -.35, .36), .05, .08, massa('#D8343B', digital=0, brilho=.6), r2=.06)
    C = Cam((0, (0, -6.2, 1.45), (0, 0, .98), 62, (0, -.1, .5)))
    def pose(t): C(t); cair(L, t, .50, .045); cab(d, -4, 0, vai(t, .2, .4, -22, 8)); rosto(d, vai(t, .2, .35, -.6, 0), 0, pisca(t, (.3, 1.2), .3)); gm['raiz'].location.z = 1.20 + .19 * cai(t, .1, .4); cab(gm, 0, 0, 14 * SEN(t * 5))
    return pose



def guarda_chuva(pai=None, loc=(0, 0, 0), e=1.0, hexa='#D8343B'):
    g = vazio('gchuva', loc, pai, esc=e); m = massa(hexa, digital=.4); bolha('gc', [((0, 0, .10), (.28, .28, .10))], m, .014, 5, g); [bola('gcb', (M.cos(a) * .24, SEN(a) * .24, .055), (.05, .05, .035), massa('#FFF6E4'), g, seg=14) for a in [k * M.tau / 9 for k in range(9)]]
    rolinho('cabog', [(0, 0, .20), (0, 0, 0), (0, 0, -.22)], .012, massa('#8A5A3C'), g); return g


def c26():
    RO = quintal(xf=1.9); g, dr = casa_porta_corre((.05, .62, .02)); d = caramelo((-.52, -.35, .02), vira=22, palp=(.3, .3), boca='reta'); F = particulas(12, [massa(c, digital=0) for c in ('#5DB565', '#E9A25B', '#D9683F')], (.07, .035, .012), ((0, 0), (-.9, .3), (.25, 1.9)), 6)
    cal = next(o for o in RO if o.name.startswith('calcola')); p0 = cal.location.copy(); C = Cam((0, (0, -6.6, 1.6), (0, 0, 1.12), 60, (0, -.1, .7)), (.95, (-.10, -5.0, 1.05), (-.10, 0, .66), 64, (0, -.3, .6)))
    def pose(t):
        C(t); folhas(F, t, 3.4, 3.8)
        for i, o in enumerate(RO[1:]): o.rotation_euler = (0, R(-32 + 9 * SEN(t * 15 + i)), 0)
        u = min(1, max(0, (t - .30) / .55)); a = p0; b = Vector((-.55, -.60, 1.20)); q = a.lerp(b, u * u * (3 - 2 * u)); q.z += .28 * SEN(M.pi * u); cal.location = q; cal.rotation_euler = (R(-16 * u), R(-24 * (1 - u) + 300 * u * (u < 1)), R(16 * u)); cal.scale = (1 - .18 * u,) * 3
        cab(d, 0, 0, 4 + (7 * SEN(t * 16) if .85 < t < 1.3 else 0)); rosto(d, vai(t, 1.5, 1.6, 0, .8), 0, vai(t, .85, .95, .1, .5)); d['raiz'].rotation_euler[1] = R(-3 + 2 * SEN(t * 9))
        for o in d['sobr']: o.hide_render = False
    return pose


def c27():
    quintal(roupa=False); ceu('#a9c0dc', '#7f9fc9', .85); g = casa((0, -1.45, .02), 180, None); lata((.95, 1.0, .02), 'espada', '#4FB0E5')
    for o in bpy.context.scene.objects:
        if o.name.startswith('fundo'): o.hide_render = True
    area((-.30, -2.2, .95), (0, -1.1, .35), .5, 15, '#ffd2a0'); CO = massa('#5B9BD5'); b = vazio('cama', (.15, -1.32, .125)); b_x = 0; bolha('almof', [((0, 0, .045), (.24, .15, .055)), ((-.12, .02, .06), (.12, .13, .05)), ((.12, 0, .055), (.12, .13, .05))], CO, .011, 6, b, mao=.012); [fita('fx', [(x, -.15, .055), (x, 0, .112), (x, .15, .055)], .035, .012, massa('#FFF6E4', digital=0), b) for x in (-.10, .10)]
    gm = gamba((-.17, -1.10, .29), 200, .2); gm['raiz'].scale = (.70,) * 3; gu = guarda_chuva(None, (-.15, -1.12, .60), .52); b_ = 0; AG = massa('#7CC4F2', digital=0, brilho=.7); P = particulas(80, AG, (.011, .011, .075), ((-1.0, 1.0), (-.7, .9), (-.2, 0)), 2); E = particulas(16, AG, (.008, .008, .040), ((-.02, .32), (-1.0, -.85), (0, 0)), 5); S_ = [bola('esp', (0, 0, 0), .013, AG, seg=10) for _ in range(10)]
    cam = camera((.0, -2.12, .40), (.0, 0, .42), 33, (0, -.9, .4), 4.5)
    def pose(t):
        chuva(P, t, 5.5, -.12, 2.8)
        for o, x, y, z, f in E: u = (f + t * 2.6) % 1; o.location = (x + .02 * u, y - .50 * u, .62 - .47 * u); o.rotation_euler = (R(-46), 0, 0)
        for i, o in enumerate(S_): u = (t * 2.6 + i * .31) % 1; a = i * 2.4; o.location = (.15 + M.cos(a) * .16 * u + .1 * SEN(i * 5), -1.32 + SEN(a) * .10 * u, .20 + .12 * SEN(M.pi * u)); o.scale = (.013 * (1 - u * .6),) * 3
        cab(gm, vai(t, .2, .35, 0, 14), 0, vai(t, .75, .95, 0, -140)); gu.rotation_euler = (0, R(4 * SEN(t * 12)), 0); b.scale = (1 + .02 * SEN(t * 20), 1, 1 - .05 * abs(SEN(t * 20)))
        for e in gm['olhos']: e.scale = (1, 1, .08 if abs(t - 1.35) < .06 else 1)
    return pose


def c28():
    quintal(); g, dr = casa_porta_corre((.02, .42, .02)); m = braco_vo((0, 0, 0)); d = caramelo((-.64, -.35, .02), vira=26, palp=(.1, .1)); F = particulas(8, [massa(c, digital=0) for c in ('#5DB565', '#E9A25B', '#D9683F')], (.07, .035, .012), ((0, 0), (-.9, .1), (.25, 1.9)), 9); C = Cam((0, (-.04, -5.3, 1.15), (-.04, 0, .76), 59, (0, 0, .5)))
    def pose(t):
        C(t); folhas(F, t, 3.0, 3.8); x = vai(t, .42, .72, 0, -.13) + vai(t, .82, 1.08, 0, -.10); dr.location.x = x; e = vai(t, -.1, .36, 0, 1) - vai(t, 1.18, 1.5, 0, 1); m.location = (.40 + x, -.32 - 1.7 * (1 - e), .42); m.rotation_euler = (R(-4), 0, R(38)); g.rotation_euler[1] = R(1.2 * SEN(t * 40) * (.42 < t < 1.08))
        rosto(d, vai(t, .4, 1.1, .8, .5), 0, pisca(t, (.3, 1.3), .12)); cab(d, 0, 0, vai(t, .4, 1.1, 14, 4))
    return pose


def c29():
    quintal(roupa=False, cob=False); g = vazio('planta', (0, .10, .02)); MC, FR = massa('#F47C6C'), massa(PAL['friso']); tijolo('chao', (0, 0, .03), (1.50, 1.12, .06), massa('#A9683E'), .015, pai=g); H = .44
    tijolo('w', (0, .54, .06 + H / 2), (1.50, .07, H), MC, .015, pai=g)
    for s in (-1, 1): tijolo('w', (s * .72, 0, .06 + H / 2), (.07, 1.12, H), MC, .015, pai=g)
    tijolo('w', (.24, -.54, .06 + H / 2), (1.02, .07, H), MC, .015, pai=g)
    for x in (-.66, -.30): tijolo('bt', (x, -.54, .06 + H / 2), (.07, .11, H), FR, .015, pai=g)
    d = caramelo((.40, .02, .09), vira=-14, pose='deitado', palp=(.95, .95), boca='feliz'); d['raiz'].scale = (.74,) * 3; F = particulas(11, [massa(c, digital=0) for c in ('#5DB565', '#E9A25B', '#D9683F', '#8FD0F5')], (.075, .04, .014), ((0, 0), (-.05, .05), (.16, .34)), 7); C = Cam((0, (0, -3.3, 5.9), (0, -.12, .10), 72, (0, 0, .3)), f=5.6); Z = zzz((0, 0, 0), 2, .13)
    def pose(t):
        C(t); respira(d, t, 4, .06); cab(d, -4 + 2 * SEN(t * 4), 0, 4)
        for i, (o, x, y, z, f) in enumerate(F):      # entra pela porta do canto, bate no fundo, roda e sai
            u = (f + t * .85) % 1
            if u < .42: k = u / .42; p = (-.48 + x + y * 2, -1.9 + 2.15 * k)
            elif u < .70: a = (u - .42) / .28 * M.pi; p = (-.44 - .10 * M.cos(a) * -1 + y, .25 + .14 * SEN(a))
            else: k = (u - .70) / .30; p = (-.40 + y - .6 * k * k, .25 - 2.1 * k)
            o.location = (p[0], p[1], z); o.rotation_euler = (t * 5 + i, t * 4 + i, t * 8 + i)
        for i, o in enumerate(Z): u = (t * .55 + i / 2) % 1; o.location = (.44 + .18 * u, -.30 + .12 * u, .55 + .5 * u); s = max(.001, SEN(u * M.pi) * 1.3); o.scale = (min(1, s),) * 3; o.rotation_euler = (R(30), 0, R(10 * SEN(t * 5 + i)))
    return pose


def c30():
    quintal(roupa=False); g, dr = casa_porta_corre((0, .45, .02)); dr.location.x = -.23; d = na_porta(g, .74, -.44, x=-.23, palp=(.3, .3), boca='feliz'); L = apelido('CANTINHO|DO VENTO', 1.90, -.05, .33); F = particulas(9, [massa(c, digital=0) for c in ('#5DB565', '#E9A25B', '#D9683F')], (.07, .035, .012), ((0, 0), (-1.0, -.2), (.3, 1.6)), 9); p = pinguim((0, 0, 0), 0, .8); gu = guarda_chuva(p['raiz'], (.17, -.05, .55), .95, '#F4B92E'); C = Cam((0, (0, -6.0, 1.35), (0, 0, 1.0), 62, (0, -.1, .5)))
    def pose(t):
        C(t); folhas(F, t, 3.6, 3.8); cair(L, t, .52, .04); x = 1.5 - 3.4 * vai(t, .1, 1.75, 0, 1); p['raiz'].location = (x, -.75, .28 + .16 * SEN(t * 5)); p['raiz'].rotation_euler = (0, R(-22 + 10 * SEN(t * 9)), R(-30))
        for i, a in enumerate(p['asas']): a.rotation_euler = (0, R((1 if i == 0 else -1) * (60 + 30 * SEN(t * 20))), 0)
        rosto(d, .7 * max(-1, min(1, x)), .1, pisca(t, (.9,), .15)); cab(d, -4, 0, 16 * max(-1, min(1, x)))
    return pose


def cobertor(pai, hexa='#5B9BD5'):
    b = bolha('cobertor', [((0, .07, .80), (.255, .22, .23)), ((0, .10, .62), (0, .16, .16), .25, .33), ((.18, -.02, .52), (.24, -.02, .12), .10, .10), ((-.18, -.02, .52), (-.24, -.02, .12), .10, .10)], massa(hexa), .016, 8, pai, mao=.018)
    return b


def c31():
    quintal(roupa=False); casa((.62, .85, .02), -14); d = caramelo((0, -.25, .02), vira=6, palp=(.55, .55), boca='triste', sobr=(-8, 8)); cobertor(d['raiz']); AG = liso('#9ED8F7', .06, coat=1); po = prato('poca', (0, -.25, .030), 1, .012, AG, chanfro=.004, seg=48); G = particulas(16, AG, (.016, .016, .026), ((-.34, .34), (-.50, -.20), (0, 0)), 8); t_ = [gota(d['cabeca'], (0, -.33, -.05), .02)]
    C = Cam((0, (.05, -4.6, 1.05), (.03, 0, .64), 66, (0, -.5, .6)))
    def pose(t):
        C(t); k = .42 + .25 * t; po.scale = (k, k * .75, 1)
        for o, x, y, z, f in G: u = (f + t * 1.5) % 1; o.location = (x, y, .55 * (1 - u * u) + .02); o.hide_render = u > .95
        u = (t * 1.4) % 1; t_[0].location = (0, 0, -.5 * u * u); t_[0].scale = (1 if u < .9 else .001,) * 3; treme = 1.4 * SEN(t * 58) * (t > .5); cab(d, 4, treme, 0); rosto(d, 0, vai(t, .3, .45, -.4, 0), pisca(t, (.4, 1.0), .5))
    return pose


def c32a():
    quintal(roupa=False); casa((.55, .95, .02), -14); b = vazio('dobrado', (0, -.30, .03)); [tijolo('cb', (0, 0, .055 + k * .10), (.62 - k * .02, .42, .10), massa(c), .045, (0, 0, (k % 2 * 2 - 1) * 3), b, torto=.02) for k, c in enumerate(('#5B9BD5', '#FFF6E4', '#5B9BD5'))]
    AG = liso('#9ED8F7', .06, coat=1); m = braco_vo((0, 0, 0)); po = prato('poca', (0, -.30, .030), 1, .012, AG, chanfro=.004, seg=48); J = [bola('jato', (0, 0, 0), .03, AG, seg=12) for _ in range(26)]; d = caramelo((-.62, .35, .02), vira=30, palp=(.02, .02), boca='triste', mira=(.4, -.6)); d['raiz'].scale = (.85,) * 3; C = Cam((0, (.05, -4.0, 1.25), (.02, 0, .46), 66, (0, -.4, .3)))
    def pose(t):
        C(t); ap = vai(t, .10, .32, 0, 1) - vai(t, .62, .76, 0, 1) + vai(t, .80, .98, 0, 1); b.scale = (1 + .12 * ap, 1 + .12 * ap, 1 - .52 * ap); m.location = (.06, -.36, .44 - .17 * ap); m.rotation_euler = (R(-34), 0, R(22)); k = .30 + .42 * vai(t, .1, 1.4, 0, 1); po.scale = (k * 1.25, k * .85, 1)
        for i, o in enumerate(J):
            on = .84 if i % 2 else .14; u = (t - on - (i % 5) * .035) / .46; o.hide_render = not 0 < u < 1; a = i * 2.399; r = .26 + (.36 + .2 * (i % 3) / 2) * u; o.location = (M.cos(a) * r * 1.15, -.30 + SEN(a) * r * .8, .13 + 1.1 * u * (1 - u) * (1 + .3 * (i % 4)) + .02); o.scale = (.03 * (1.1 - .7 * max(0, min(1, u))),) * 3
    return pose


def c32b():
    quintal(roupa=False); casa((.55, .95, .02), -14, olhos=True); AG = liso('#8FD2F5', .06, coat=1); prato('poca', (0, -.35, .034), 1.28, .02, AG, chanfro=.006, seg=64).scale = (1, .72, 1); d = caramelo((.0, -.15, -.02), vira=6, pose='deitado', palp=(.5, .5), boca='triste'); p = pinguim((0, 0, 0), 0, .85); bo = rolinho('boia', [(M.cos(a) * .15, SEN(a) * .14, .20) for a in [k * M.tau / 10 for k in range(10)]], .055, massa('#F2668B', digital=0, brilho=.6), p['raiz'], fechado=True)
    AN = [rolinho('anel', [(M.cos(a), SEN(a) * .72, 0) for a in [k * M.tau / 14 for k in range(14)]], .014, massa('#E3F6FF', digital=0), None, fechado=True) for _ in range(2)]; C = Cam((0, (.05, -4.4, 1.35), (.02, 0, .46), 66, (0, -.6, .3)))
    def pose(t):
        C(t); a = -.4 - 2.1 * t; p['raiz'].location = (M.cos(a) * .46, -.42 + SEN(a) * .42, -.04 + .02 * SEN(t * 9)); p['raiz'].rotation_euler = (0, R(6 * SEN(t * 9)), a - M.pi * .0)
        for i, o in enumerate(AN): u = (t * .8 + i / 2) % 1; o.location = (0, -.35, .046); o.scale = (.35 + .85 * u, .35 + .85 * u, max(.05, 1 - u))
        x = M.cos(a); rosto(d, .7 * x, -.2, pisca(t, (.55,), .45)); cab(d, 0, 0, 14 * x); d['raiz'].location.z = -.02 + .008 * SEN(t * 6)
    return pose


def c33():
    quintal(); g = corte((.10, .30, .02), 1.62, .78, 1.0); V = [massa(c, digital=0) for c in ('#5DB565', '#4FA45A', '#77C46C')]; x0, x1 = .78, -.68; mt = tijolo('grama', (-.5, 0, 0), (1, .86, .035), V[1], .008, torto=0, cortes=0); mt.location = (0, 0, 0); mg = vazio('gramag', (.10 + x0, .22, .135)); mt.parent = mg; mt.location = (-.5, 0, 0)
    rl = vazio('rolo', (0, .22, .25)); prato('rol', (0, 0, 0), .13, .86, V[1], rl, rot=(90, 0, 0), chanfro=.01); rolinho('esp', [(M.cos(a) * (.02 + a * .011), -.44, SEN(a) * (.02 + a * .011)) for a in [k * .6 for k in range(16)]], .010, V[2], rl); rd = random.Random(3); T = []
    for k in range(230): x = rd.uniform(x1 + .02, x0 - .02); y = rd.uniform(-.40, .40); h = rd.uniform(.05, .085); q = rolinho('fio', [(0, 0, 0), (rd.uniform(-.01, .01), 0, h * .6), (rd.uniform(-.022, .022), rd.uniform(-.01, .01), h)], .011, V[k % 3], None, raios=[1, .9, .2]); q.location = (.10 + x, .22 + y, .145); T.append((q, .10 + x))
    d = caramelo((-.94, -.42, .02), vira=44, palp=(.1, .1)); d['raiz'].scale = (.9,) * 3; F = [fumaca((0, 0, 0)) for _ in range(3)]; C = Cam((0, (-.08, -5.8, 1.45), (-.08, 0, .78), 58, (0, 0, .4)))
    def pose(t):
        C(t); k = vai(t, .15, 1.45, .06, 1); w = (x0 - x1) * k; mg.scale = (w, 1, 1); xr = .10 + x0 - w; rl.location = (xr, .22, .15 + .13 * (1.0 - .72 * k)); rl.rotation_euler = (0, -k * 9, 0); s = 1.0 - .72 * k; rl.scale = (s, 1, s)
        for q, x in T: q.hide_render = x < xr + .01
        for i, f in enumerate(F): u = (max(0, t - 1.7) * 1.1 + i / 3) % 1; f.location = (-.25 + i * .36, .1, .28 + .42 * u); f.scale = (max(.001, SEN(u * M.pi)) * (.9 if t > 1.7 else .001),) * 3
        rosto(d, .5, vai(t, .2, 1.4, -.1, -.3), pisca(t, (.6,), .1)); rabo(d, t, 13, 14)
    return pose


def grama(loc, L, P_, n=150, pai=None):
    V = [massa(c, digital=0) for c in ('#5DB565', '#4FA45A', '#77C46C')]; g = vazio('gr', loc, pai); tijolo('grama', (0, 0, .015), (L, P_, .035), V[1], .012, pai=g, torto=.004); rd = random.Random(3)
    for k in range(n): h = rd.uniform(.05, .085); rolinho('fio', [(0, 0, 0), (rd.uniform(-.01, .01), 0, h * .6), (rd.uniform(-.022, .022), rd.uniform(-.01, .01), h)], .011, V[k % 3], g, raios=[1, .9, .2], loc=(rd.uniform(-L / 2 + .02, L / 2 - .02), rd.uniform(-P_ / 2 + .02, P_ / 2 - .02), .028))
    return g


def c34():
    quintal(roupa=False); casa((.55, .95, .02), -14); grama((.27, -.35, .025), .72, .66, 140); gm = gamba((-.26, -.50, .30), 40, .2); gm['raiz'].scale = (1.12,) * 3; VD = massa('#A9C93A', digital=0, sss=.2); F = [fumaca((0, 0, 0)) for _ in range(5)]
    for f in F:
        for c in f.children: c.data.materials[0] = VD
    MO = [bola('mosca', (0, 0, 0), .018, massa('#120A08', digital=0), seg=8) for _ in range(3)]; C = Cam((0, (.0, -3.9, .95), (.02, 0, .46), 66, (-.1, -.5, .3)))
    def pose(t):
        C(t); q = vai(t, 1.0, 1.22, 0, 1); gm['raiz'].rotation_euler = (R(-88 * q), 0, R(40 - 30 * q)); gm['raiz'].location = (-.26 - .04 * q, -.50 + .02 * q, .30 - .16 * q + .10 * SEN(M.pi * q)); cab(gm, vai(t, .1, .25, 0, 10) + 5 * SEN(t * 30) * (.25 < t < .75) + vai(t, .78, .86, 0, -28), 0, 0)
        for e in gm['olhos']: e.scale = (1, 1, 1 if t < .78 else 1.3 if t < 1.05 else .08)
        for i, f in enumerate(F): u = (t * .75 + i / 5) % 1; f.location = (-.02 + i * .14 + .05 * SEN(u * 9 + i), -.30, .16 + .75 * u); f.scale = (max(.001, SEN(u * M.pi)) * 1.0,) * 3
        for i, o in enumerate(MO): a = t * (9 + i) + i * 2; o.location = (.2 + .36 * M.cos(a), -.35 + .15 * SEN(a), .55 + .14 * SEN(a * 1.7 + i))
    return pose


def c35():
    quintal(roupa=False); g = corte((.02, .35, .02), 1.62, .72, 1.0); grama((.02, .27, .12), 1.48, .84, 210); d = caramelo((.20, .10, .155), -78, pose='deitado', palp=(.95, .95), boca='feliz'); d['raiz'].scale = (.82,) * 3; p = pinguim((-.66, -.80, .02), 22, .95); gr = bolha('grav', [((-.045, -.115, .285), (.042, .02, .03)), ((.045, -.115, .285), (.042, .02, .03)), ((0, -.12, .285), .018)], massa('#D8343B', digital=0), .006, 3, p['raiz'])
    b = vazio('band', (.20, -.10, .30), p['raiz']); prato('bd', (0, 0, 0), .15, .018, liso('#D9DEE6', .18, .8), b, chanfro=.006); osso((0, 0, .07), .95, '#E9A25B', b); L = apelido('CAMA|DE HOTEL', 1.88, -.05, .35); C = Cam((0, (0, -6.0, 1.35), (0, 0, .98), 62, (0, -.1, .5)))
    def pose(t):
        C(t); respira(d, t, 4, .05); cair(L, t, .55, .045); p['raiz'].rotation_euler = (0, R(3 * SEN(t * 7)), R(22)); p['asas'][1].rotation_euler = (0, R(-95), 0); b.location.z = .30 + .012 * SEN(t * 7); rosto(d, 0, 0, vai(t, 1.1, 1.2, .97, .35) if t < 1.6 else vai(t, 1.6, 1.7, .35, .97)); cab(d, -4 + 3 * SEN(t * 4), 0, 22); rabo(d, t, 9, 10)
    return pose


def c36():
    quintal(); g, dr = casa_porta_corre((.52, .55, .02), -30); dr.location.x = -.0; d = caramelo((-.52, -.20, .02), 90, pose='empe', palp=(.3, .3), boca='reta'); C = Cam((0, (-.02, -5.6, 1.3), (-.02, 0, .82), 64, (0, -.2, .7)), (.62, (-.12, -3.7, .95), (-.04, -.1, .74), 76, (0, -.2, .75)), (1.62, (-.02, -5.6, 1.3), (-.02, 0, .82), 64, (0, -.2, .7))); lata((-1.08, .8, .02), 'espada', '#4FB0E5')
    def pose(t):
        C(t); a = vai(t, .0, .45, -.75, -.46); f = 1.2 * SEN(t * 42) * (.6 < t < 1.45); go = t > 1.62; u = max(0, t - 1.85); x = a - 1.9 * u; d['raiz'].location = (x, -.20, .02 + .012 * abs(SEN(t * 14)) * (t < .45 or u > 0)); d['raiz'].rotation_euler[2] = R(90 + vai(t, 1.62, 1.85, 0, 180)); andar(d, t * 14, 24 if t < .45 or u > 0 else 0)
        cab(d, 12 + 3 * f, 0, vai(t, .1, .4, -10, 12) if not go else 0); filho(d, 'nariz').location = (0, .004 * f, .010 * f); rosto(d, .2, 0, pisca(t, (.35,), .35) if t < 1.25 else (.62, .60)); boca(d, 'reta' if t < 1.25 else 'triste'); rabo(d, t, 8, 10 if t < 1.2 else 2)
    return pose


def c38():
    quintal(); casa((.66, .90, .02), -14); d = caramelo((-.08, -.35, .02), vira=6, palp=(.4, .4), boca='triste'); h = d['cabeca']; CO = massa('#F47C6C', digital=0, brilho=.85); bola('tn', (0, -.322, -.010), (.058, .042, .044), CO, h); bolha('tp', [((.012, -.345, -.03), (.014, -.340, -.062), .013, .010), ((.014, -.340, -.066), .014)], CO, .005, 3, h, mao=0); bola('tm', (.10, -.245, -.03), (.034, .02, .028), CO, h)
    lt = prato('latat', (.44, -.55, .14), .12, .22, liso('#C9D3DB', .25, .8), chanfro=.012); prato('tinta', (.44, -.55, .252), .108, .01, CO); bolha('esc', [((.36, -.60, .24), (.37, -.66, .10), .022, .016)], CO, .006, 3); rolinho('pinc', [(.40, -.55, .24), (.52, -.60, .40), (.60, -.63, .52)], .018, massa('#8A5A3C'))
    AP = [rolinho('apara', [(M.cos(a) * .045, a * .010, SEN(a) * .045) for a in [k * .7 for k in range(14)]], .010, massa('#E9B67A', digital=0), None) for _ in range(6)]; G = [bola('pingt', (0, 0, 0), .02, CO, seg=10) for _ in range(9)]; C = Cam((0, (-.02, -3.9, 1.12), (.04, 0, .74), 70, (0, -.65, .75)))
    def pose(t):
        C(t); q = vai(t, .85, 1.18, 0, -20) + vai(t, 1.22, 1.30, 0, 38) - vai(t, 1.42, 1.62, 0, 18); cab(d, q, 0, vai(t, .15, .3, 0, -8) + vai(t, .5, .65, 0, 8)); rosto(d, 0, vai(t, .1, .2, 0, -.9) + vai(t, .5, .6, 0, .9), .97 if .95 < t < 1.42 else pisca(t, (.45, 1.75), .42)); filho(d, 'nariz').location = (0, 0, .008 * SEN(t * 44) * (.6 < t < 1.2))
        for i, o in enumerate(G): u = (t - 1.26) / .5; o.hide_render = not 0 < u < 1; a = -1.1 + i * .28; o.location = (-.08 + SEN(a) * .9 * u, -.75 - .7 * u, .72 + .55 * u - 1.1 * u * u); o.scale = (.026 * (1.1 - .5 * max(0, min(1, u))),) * 3
        for i, o in enumerate(AP): k = cai(t, .95 + i * .05, .35); o.location = (-.62 + (i % 3) * .16 + .05 * (i // 3), -.55 - .14 * (i // 3), .08 + 1.6 * (1 - min(1, k))); o.rotation_euler = (R(20 * i), R(50 * i + 200 * (1 - min(1, k))), R(70 * i)); o.hide_render = k <= 0
    return pose


def c39():
    quintal(); g = casa((.12, .50, .02), 0, 'GAMBÁ'); gm = gamba((0, -.62, .29), 0, .35); gm['raiz'].parent = g; gm['raiz'].scale = (1.0,) * 3; to = bolha('toca', [((0, .0, .11), (.115, .11, .05)), ((0, .02, .15), (.06, .06, .035))], massa('#F2668B'), .008, 4, gm['cabeca']); tapete((.12, -.40, .012), 0).scale = (.8, .5, .7); lata((.95, .10, .02), 'mj', '#F2668B')
    d = caramelo((-.72, -.45, .02), vira=62, palp=(.02, .02), boca='triste'); C = Cam((0, (0, -5.2, 1.2), (0, 0, .78), 62, (0, -.1, .5)), (1.15, (.10, -3.9, .72), (.02, 0, .56), 68, (.1, -.2, .4)))
    def pose(t):
        C(t); k = cai(t, .22, .45); gm['raiz'].location = (0, -.10 - .50 * min(1, k), .30 - .02 * min(1, k)); amassa(gm['raiz'], t, .45, .14, .4); cab(gm, 0, 0, vai(t, .65, .8, 0, -46) + vai(t, 1.3, 1.45, 0, 46))
        for e in gm['olhos']: e.scale = (1, 1, .08 if abs(t - 1.75) < .06 or abs(t - .62) < .05 else 1)
        cab(d, vai(t, .45, .55, 0, -10), 0, vai(t, .45, .6, 8, 0) + vai(t, 1.55, 1.75, 0, -62)); rosto(d, vai(t, 1.55, 1.7, .5, 0), 0, vai(t, 1.8, 1.95, .02, .5)); d['raiz'].location.x = -.62 - vai(t, .48, .6, 0, .12)
    return pose


def c40():
    quintal(); g, dr = casa_porta_corre((.22, .50, .02)); dr.location.x = -.23; d = caramelo((-.66, -.42, .02), vira=40, palp=(.05, .05), boca='feliz'); m = braco_vo((0, 0, 0)); pa = pano((0, 0, 0), e=.92); mo = [bola('mosca', (0, 0, 0), .014, massa('#120A08', digital=0), seg=8) for _ in range(2)]; C = Cam((0, (0, -5.2, 1.2), (0, 0, .78), 60, (0, -.4, .6)), (1.42, (-.28, -4.2, .85), (-.14, 0, .56), 62, (0, -.1, .4)))
    def pose(t):
        C(t); e = vai(t, -.1, .4, 0, 1); f = vai(t, 1.15, 1.75, 0, 1); s = vai(t, 2.0, 2.35, 0, 1); b = .06 * SEN(t * 13) * (.4 < t < 1.15); P0 = Vector((.40, -.95 - .9 * (1 - e), 1.02 + b)); P1 = Vector((.02, -.34, .34)); mm = P0.lerp(P1, f) + Vector((.25 * s, -1.6 * s, .12 * s)); m.location = mm; m.rotation_euler = (R(-8), 0, R(12 + 14 * f))
        sol_ = t > 1.95; q = Vector((-.01, -.05, .12)) if t > 2.1 else (P1 + Vector((-.02, .16, -.22))).lerp(Vector((-.01, -.05, .12)), max(0, (t - 1.95) / .15)) if sol_ else mm + Vector((-.02, .16, -.20)); pa.location = q; pa.rotation_euler = (R(10 * SEN(t * 13) * (not sol_)), 0, R(8))
        for i, o in enumerate(mo): a = t * 10 + i * 3; o.location = q + Vector((.18 * M.cos(a), .1 * SEN(a), .24 + .05 * SEN(a * 2)))
        dx = max(-1, min(1, (q.x + .8) * .9 - .4)); cab(d, vai(t, 1.2, 1.7, -8, 10), 0, -20 + 34 * dx * 0 + vai(t, 1.15, 1.7, 0, 10)); rosto(d, .5, vai(t, 1.2, 1.7, .5, -.5), pisca(t, (.5, 1.9), .04)); rabo(d, t, 17, 18)
    return pose


def c41():
    quintal(roupa=False); g, dr = casa_porta_corre((0, .50, .02)); dr.location.x = -.0; d = na_porta(g, .76, -.44, palp=(.2, .2), boca='feliz'); pa = pano((-.0, -.36, .02), e=1.0); L = apelido('COMPROVANTE|DE RESIDÊNCIA', 1.88, -.05, .225); lata((.95, .30, .02), 'espada', '#4FB0E5'); gm = gamba((-.80, -.35, .27), 40, .3); C = Cam((0, (0, -5.6, 1.25), (0, 0, .98), 63, (0, -.1, .5)))
    def pose(t):
        C(t); cair(L, t, .52, .032); cab(d, vai(t, .1, .5, -14, 6), 3 * SEN(t * 6), 0); rosto(d, vai(t, 1.4, 1.5, 0, -.6), vai(t, .2, .4, .2, -.4) + vai(t, 1.4, 1.5, 0, .3), .95 if .55 < t < 1.3 else pisca(t, (1.9,), .2)); cab(gm, vai(t, .9, 1.05, 0, 12), 0, vai(t, 1.3, 1.5, 0, -70))
        for e in gm['olhos']: e.scale = (1, 1, .08 if abs(t - 1.8) < .06 else 1)
    return pose



def c42a():
    quintal(); g = corte((1.05, .55, .02), 1.62, .80, 1.0, aberta=True); d = caramelo((-.12, -.05, .02), 90, pose='empe', palp=(.55, .55), boca='triste'); J = juninho((-.92, -.05, .02), 90, (.2, -.1), (6, 0, 0), {1: [(.25, -.18, .86), (.20, -.36, .74), (.14, -.50, .66)], -1: [(-.25, -.18, .86), (-.20, -.36, .74), (-.14, -.50, .66)]}, 'reta', .5); P = poeira(((.05, -.25), (.25, -.15), (-.75, -.3)))
    C = Cam((0, (-.12, -5.6, 1.3), (-.12, 0, .86), 62, (0, -.2, .7)))
    def pose(t):
        C(t); k = .10 * vai(t, .2, .5, 0, 1) + .10 * vai(t, .7, 1.0, 0, 1) + .08 * vai(t, 1.15, 1.4, 0, 1); f = SEN(t * 60) * .006; d['raiz'].location = (-.12 + k + f, -.05, .02); J['raiz'].location = (-.88 + k, -.05, .02); J['raiz'].rotation_euler = (R(0), R(13), R(90))
        for (s, q_), q in d['pernas'].items(): q.rotation_euler[0] = R(-26 if q_ == 'f' else -20)          # patas travadas
        for s, q in J['pernas'].items(): q.rotation_euler[0] = R(-6 + 26 * SEN(t * 17 + (0 if s == 1 else M.pi)))
        cab(d, 0, 0, vai(t, .1, .3, 0, -78)); rosto(d, 0, 0, pisca(t, (.8,), .56)); d['raiz'].rotation_euler = (R(-4), 0, R(90)); sobe_po(P, (t * 1.6) % .8, .05, .9, .06); cab(J, 6 + 4 * SEN(t * 34), 0, 0)
    return pose


def c42b():
    quintal(roupa=False); g = casa((0, .45, .02), 0); d = na_porta(g, .76, -.10, palp=(.5, .5), boca='triste', sobr=(-10, 10)); M_ = massa('#8E9BA6', brilho=.8, digital=0); B = [rolinho('grade', [(x, 0, 0), (x, 0, .3), (x, 0, .62)], .020, M_, g, loc=(0, -.47, .08)) for x in (-.15, -.05, .05, .15)]; h = tijolo('trava', (0, -.48, .36), (.46, .035, .05), M_, .01, pai=g, torto=0)
    ca = vazio('cade', (.0, -.53, .30), g); tijolo('cd', (0, 0, 0), (.11, .05, .10), massa('#F4B92E', brilho=.7), .02, pai=ca); rolinho('cdr', [(-.032, 0, .05), (-.03, 0, .10), (0, 0, .125), (.03, 0, .10), (.032, 0, .05)], .012, M_, ca); q = bpy.data.lights.new('cela', 'POINT'); q.energy = 2; q.color = (1, .86, .7); o_ = bpy.data.objects.new('cela', q); bpy.context.scene.collection.objects.link(o_); o_.parent = g; o_.location = (0, -.46, .56)
    gm = gamba((.55, -.28, .27), -30, .2); C = Cam((0, (.0, -4.3, .92), (.05, 0, .56), 66, (0, -.1, .4)))
    def pose(t):
        C(t)
        for i, b in enumerate(B): k = cai(t, .22 + i * .07, .26); b.location.z = .08 + 1.6 * (1 - min(1, k)); b.hide_render = k <= .02
        k = cai(t, .62, .28); h.location.z = .36 + 1.4 * (1 - min(1, k)); h.hide_render = k <= .02; k = cai(t, .80, .3); ca.location.z = .30 + 1.2 * (1 - min(1, k)); ca.rotation_euler = (0, R(16 * SEN(t * 13) * max(0, 1 - max(0, t - .95) / .7)), 0)
        for o in ca.children: o.hide_render = k <= .02
        cab(d, 2, 0, vai(t, .3, .5, 16, 0)); rosto(d, vai(t, .3, .45, .4, 0), vai(t, 1.0, 1.15, .3, 0), pisca(t, (.55, 1.3), .5)); cab(gm, 0, 0, vai(t, .5, .65, -40, 0) + vai(t, 1.2, 1.35, 0, 24))
    return pose


def c43a():
    quintal(roupa=False); g, dr = casa_porta_corre((.32, .50, .02)); dr.location.x = -.23; d = caramelo((-.52, -.35, .02), vira=34, palp=(.02, .02), boca='feliz'); os_ = osso((0, 0, 0), 1.15); C = Cam((0, (.0, -4.9, 1.2), (.0, 0, .74), 62, (0, -.2, .5)))
    def pose(t):
        C(t); u = min(1, max(0, (t - .05) / .62)); p = Vector((-1.0, -1.2, .7)).lerp(Vector((.09, -.02, .16)), u); p.z += .85 * SEN(M.pi * u); os_.location = p; os_.rotation_euler = (R(30), R(620 * u), R(20)); x = max(-1, min(1, (p.x + .5) * 1.4)); cab(d, vai(t, 0, .35, 0, -20) + vai(t, .4, .66, 0, 26), 0, vai(t, 0, .6, -50, 6)); rosto(d, x, vai(t, .3, .6, .8, -.3), .02); rabo(d, t, 18, 20)
    return pose


def c43b():
    quintal(); g = corte((.22, .30, .02), 1.55, .82, 1.0, aberta=True); e = caramelo((-1.5, .24, .11), pose='empe', palp=(.2, .2), boca='feliz'); e['raiz'].scale = (.80,) * 3; o0 = osso((.42, .16, .15), 1.0); o1 = osso((0, -.315, -.115), .95, pai=e['cabeca']); C = Cam((0, (-.05, -5.7, 1.3), (-.05, 0, .78), 62, (0, 0, .5)))
    def pose(t):
        C(t); a = vai(t, -.35, .55, -1.3, .04); v = vai(t, .85, 1.08, 0, 180); b = vai(t, 1.05, 1.62, 0, .72); w = vai(t, 1.66, 1.86, 0, 180); z = vai(t, 1.84, 2.4, 0, .72); x = a - b + z; an = t < .55 or t > .85; e['raiz'].location = (x, .20, vai(x, -.75, -.60, .02, .11) + .014 * abs(SEN(t * 15)) * an); e['raiz'].rotation_euler[2] = R(90 + v + w); andar(e, t * 16, 28 * an); rabo(e, t, 18, 20)
        tem = t > .74; o0.location.z = .15; [setattr(o, 'hide_render', tem) for o in o0.children]; [setattr(o, 'hide_render', not tem) for o in o1.children]; cab(e, vai(t, .45, .68, 2, 34) - vai(t, .74, .88, 0, 34), 0, 0); rosto(e, 0, 0, .2)
    return pose


def c44():
    quintal(); g = corte((0, .10, .20), 1.42, .74, .85); RO = []; PR = massa('#3A2F3D', digital=0)
    for x in (-.46, .46):
        for y in (-.44, .44): w = vazio('roda', (x, y, -.02), g); prato('pn', (0, 0, 0), .17, .10, PR, w, rot=(90, 0, 0), chanfro=.03); prato('ca', (0, -.055 if y < 0 else .055, 0), .085, .02, massa('#F4B92E', digital=0), w, rot=(90, 0, 0)); [tijolo('ra', (0, -.068 if y < 0 else .068, 0), (.15, .012, .025), massa('#FFF6E4', digital=0), .005, (0, a, 0), w, cortes=0, torto=0) for a in (0, 90)]; RO.append(w)
    d = caramelo((.16, .02, .10), 48, palp=(.02, .02), boca='feliz'); d['raiz'].parent = g; d['raiz'].scale = (.74,) * 3; li = lingua(d['cabeca']); vo_ = vazio('vol', (.40, -.24, .40), g, (62, 0, 48)); rolinho('vol', [(M.cos(a) * .13, SEN(a) * .13, 0) for a in [k * M.tau / 12 for k in range(12)]], .022, PR, vo_, fechado=True); [tijolo('vr', (0, 0, 0), (.24, .025, .018), PR, .006, (0, 0, a), vo_, cortes=0, torto=0) for a in (0, 90)]
    gm = gamba((-.32, -.05, .33), 40, .02); gm['raiz'].parent = g; gm['raiz'].scale = (.95,) * 3; L = apelido('TEST DRIVE', 1.92, -.05, .34); P = [fumaca((0, 0, 0)) for _ in range(3)]; C = Cam((0, (0, -6.0, 1.35), (0, 0, 1.0), 61, (0, -.1, .5)))
    def pose(t):
        C(t); x = -1.9 + 1.92 * cai(t, -.05, .75); g.location = (x, .10, .21 + .012 * SEN(t * 52)); g.rotation_euler = (0, R(-5 * vai(t, .2, .55, 0, 1) + 5 * vai(t, .55, .85, 0, 1) + .8 * SEN(t * 47)), 0); [setattr(w, 'rotation_euler', (0, x * 5.5, 0)) for w in RO]; cair(L, t, .50, .04)
        vo_.rotation_euler = (R(62), 0, R(48)); vo_.rotation_euler.rotate_axis('Z', R(28 * SEN(t * 9))); cab(d, -4, 0, 6 * SEN(t * 9)); rosto(d, vai(t, 1.1, 1.2, .3, -.3), 0, .02); li.rotation_euler = (R(8 * SEN(t * 24)), 0, 0); cab(gm, -8, 0, 8 * SEN(t * 21))
        for i, f in enumerate(P): u = (t * 1.6 + i / 3) % 1; f.location = (x - .82 - .3 * u, -.2, .22 + .3 * u); f.scale = (max(.001, SEN(u * M.pi)) * .8,) * 3
    return pose


def c45():
    quintal(roupa=False); arvore((.98, .85, .02), 1.0); tijolinhos((-.36, .36), (.02, .58), 2, .02); g, dr = casa_porta_corre((0, .30, .245)); dr.location.x = -.23; pa = pano((-.23, -.46, .10), e=.8, pai=g); v = vo((-1.02, .35, .02), 24, (.5, -.2), (6, 0, 4), boca='feliz'); d = caramelo((.66, -.45, .02), -24, palp=(.4, .4))
    K = [certo(c, e) for c, e in (((.78, -.30, 1.62), 1.25), ((.40, -.24, .22), .72), ((.32, -.30, .62), .80), ((-.02, -.72, .30), .62))]; T = (.98, 1.68, 2.30, 3.02); C = Cam((0, (-.05, -7.2, 1.6), (-.05, 0, 1.05), 60, (0, 0, .7)), (.82, (.50, -4.6, 1.6), (.62, 0, 1.40), 58, (.78, 0, 1.5)), (1.60, (.10, -3.6, .45), (.14, 0, .36), 66, (.2, -.1, .3)), (2.24, (.0, -3.9, .82), (.05, 0, .72), 66, (0, -.1, .7)), (2.94, (-.20, -3.3, .72), (-.14, 0, .48), 66, (-.2, -.2, .4)))
    def pose(t):
        C(t)
        for o, a, e in zip(K, T, (1.25, .72, .80, .62)): k = cai(t, a, .30); o.scale = (max(.001, e * (2.0 - min(1, k)) if k > 0 else .001),) * 3; o.rotation_euler = (0, R(40 * (1 - min(1, k))), 0); [setattr(q, 'hide_render', k <= 0) for q in o.children]
        d['raiz'].location.x = .66 if t < .82 else 1.9; cab(v, 6 + 8 * SEN(t * 12) * (t < .8), 0, 4); rosto(d, -.5, 0, pisca(t, (.5,), .4)); cab(d, 0, 0, vai(t, .1, .4, 14, -14))
    return pose


def c46(): return entra_roda_deita(True, .28, 1.0, 1.72, 1.85)


ESPIA = 1.08      # cena 47 sem letreiro FIM (dono 26/12: "fim" faz a pessoa passar o dedo): no escuro ele abre um olho só


def c47():
    r = cozinha(True, (-.12, 1.32), None); em = [m for m in bpy.data.materials if m.name.startswith('em')]; q = next(m for m in em if abs(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value - .85) < .001); g = corte((.10, .72, .02), .9, .5, .7); g.hide_render = True
    for o in list(g.children_recursive): o.hide_render = True; o['nunca'] = 1
    gc = casa((.42, .70, .02), -8); dg = na_porta(gc, .78, -.46, palp=(.97, .97), boca='feliz', cabeca=(-4, 0, 0)); v = r['vo']; C = Cam((0, (-.10, -5.2, 1.5), (-.10, 0, 1.14), 62, (0, 1.6, 1.3)), (ESPIA, (.22, -2.55, .74), (.40, .20, .46), 78, (.40, .1, .5))); fio = rolinho('cordao', [(.16, 1.80, 1.72), (.16, 1.80, 1.55), (.16, 1.80, 1.40)], .008, massa('#FFF6E4', digital=0)); bola('cordb', (.16, 1.80, 1.38), .022, massa('#D8343B', digital=0))
    def pose(t):
        C(t); on = t < .80; q.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .85 if on else .02; r['luzj'].energy = 14 if on else .25; cab(v, 14 - vai(t, .3, .5, 0, 10), 0, vai(t, .3, .6, 6, 24)); rosto(v, vai(t, .3, .5, 0, .8), vai(t, .3, .5, -.5, .2), pisca(t, (.66,), .42)); fio.location.z = -.05 * SEN(M.pi * min(1, max(0, (t - .66) / .28))); rosto(dg, vai(t, 1.50, 1.60, -.7, .5), 0, (.97, vai(t, ESPIA + .14, ESPIA + .24, .97, .30)))
    return pose


def c48():
    quintal(True, roupa=False, cob=False); casa((.30, .85, .02), -14, olhos=True); tapete((-.02, -.50, .02), 0); d = caramelo((-.05, -.42, .06), vira=4, pose='deitado', palp=(.95, .95), boca='reta'); gr = vazio('relog', (0, 0, 0)); C = Cam((0, (0, -3.6, 4.4), (0, -.10, .30), 62, (0, -.6, .4)), (1.05, (.06, -3.5, .95), (.02, 0, .50), 72, (0, -.7, .4)), f=4)
    def pose(t): C(t); respira(d, t, 4, .04); rosto(d, vai(t, 1.55, 1.7, 0, .5), 0, vai(t, .55, .62, .95, .02) if t < 2 else .1); cab(d, vai(t, .5, .65, 4, -10), 0, 0); d['orelhas'][0].rotation_euler[1] = R(-14 + 14 * SEN(t * 22) * (.8 < t < 1.2)); rabo(d, t, 5, 8)
    return pose


def c49():
    quintal(True); casa((.66, .85, .02), -16); tapete((.46, -.10, .02), 0); d = caramelo((.44, -.05, .06), -12, pose='deitado', palp=(.35, .35), boca='feliz'); d['raiz'].scale = (.85,) * 3
    J = juninho((-.36, -.55, .02), 14, (.3, -.2), (0, 0, 0), {1: [(.34, -.02, 1.06), (.30, -.06, 1.24), (.17, -.07, 1.36)], -1: [(-.34, -.02, 1.06), (-.30, -.06, 1.24), (-.17, -.07, 1.36)]}, 'triste', .1); C = Cam((0, (.05, -5.6, 1.45), (.05, 0, .92), 62, (0, -.5, .9)), (1.15, (-.10, -3.6, 1.42), (-.18, 0, 1.06), 70, (-.3, -.7, 1.2)))
    def pose(t):
        C(t); f = SEN(t * 13); cab(J, vai(t, .1, .3, 0, 16) if t < 1.15 else 2, 0, 20 * SEN(t * 10) * (.25 < t < 1.1) + (vai(t, 1.5, 1.7, 0, 30) if t > 1.15 else 0)); rosto(J, .3 if t < 1.5 else vai(t, 1.5, 1.6, .1, .8), 0, .6 if .3 < t < 1.1 else pisca(t, (1.9, 2.5), .22)); J['raiz'].location.z = .02 + .012 * f * (t < 1.1)
        for i, s in enumerate(J['sobr']): s.location.z = .012 if t > 1.2 else 0
        rosto(d, -.4, .2, pisca(t, (.6, 2.0), .3)); rabo(d, t, 14, 16); cab(d, 0, 0, -8 + 6 * SEN(t * 4))
    return pose


def c50():
    quintal(True, roupa=False); casa((-.60, .95, .02), 14); tapete((0, -.32, .02), 0); d = caramelo((0, -.25, .06), 0, pose='deitado', palp=(.3, .3), boca='reta'); q = bpy.data.lights.new('longe', 'AREA'); q.size = .6; q.color = (1, .66, .30); q.energy = 0; o = bpy.data.objects.new('longe', q); bpy.context.scene.collection.objects.link(o); o.location = (1.5, -1.5, .9); olhar(o, (0, -.5, .4)); C = Cam((0, (.05, -3.4, .85), (.02, 0, .52), 72, (0, -.7, .4)))
    def pose(t): C(t); q.energy = 34 * round(3 * vai(t, .35, .7, 0, 1)) / 3; rosto(d, vai(t, .42, .55, -.05, .95), vai(t, .42, .55, 0, .15), pisca(t, (.35, 1.2), .22)); cab(d, vai(t, .8, 1.05, 0, -8), 0, vai(t, .75, 1.05, 0, 30)); boca(d, 'reta' if t < 1.05 else 'feliz'); d['orelhas'][0].rotation_euler[1] = R(-14 + 10 * SEN(t * 22) * (.7 < t < 1.1))
    return pose


def c51():
    quintal(True, roupa=False, cob=False); PM = massa('#7F8AB8'); g = casa((0, -1.45, .02), 180, None)
    for o in bpy.context.scene.objects:
        if o.name.startswith('fundo'): o.hide_render = True
    for k in range(5):
        for i in range(-3, 4): tijolo('bloco', (i * .46 + (k % 2) * .23, .35, .13 + k * .225), (.44, .16, .21), massa(('#8792C4', '#7B86B8', '#929DCC')[(i + k) % 3]), .02, semente=i + k, torto=.01)
    area((-.30, -2.2, .95), (0, -1.1, .35), .5, 12, '#ffd2a0'); ca = vazio('caracol', (.5, .20, .60)); bola('cas', (0, 0, .05), (.075, .06, .075), massa('#E9A25B'), ca); rolinho('cesp', [(M.cos(a) * a * .011, -.062, .05 + SEN(a) * a * .011) for a in [k * .7 for k in range(9)]], .008, massa('#8A5A3C', digital=0), ca); bolha('ccor', [((.10, 0, 0), (-.12, 0, -.01), .026, .014), ((-.10, 0, .04), .030)], massa('#C9D98A'), .008, 4, ca); [rolinho('cant', [(-.11, s * .012, .06), (-.12, s * .02, .09), (-.13, s * .022, .12)], .006, massa('#C9D98A', digital=0), ca) for s in (-1, 1)]
    d = caramelo((-.17, -1.36, .11), 190, pose='deitado', palp=(.4, .4)); d['raiz'].scale = (.62,) * 3; cam = camera((.10, -2.16, .46), (.02, 0, .44), 34, (0, .2, .5), 4.5)
    def pose(t): ca.location.x = .24 - .16 * t; ca.scale = (1 + .10 * SEN(t * 9), 1, 1); cab(d, 0, 0, 0 + 3 * SEN(t * 3)); d['orelhas'][0].rotation_euler[1] = R(-14 + 8 * SEN(t * 16) * (t > 1))
    return pose


def c52():
    r = cozinha(True, (-.12, 1.42), 1.22, False); gate(-1.62, 1.38); tapete((-.10, -.55, .02), 0); d = caramelo((-.10, -.60, .05), 178, palp=(.2, .2)); v = vo((1.10, 1.78, .06), -16, (-.2, -.2), (6, 0, 0), {1: [(.33, -.04, .66), (.28, -.18, .60), (.20, -.26, .64)], -1: [(-.33, -.04, .66), (-.28, -.18, .60), (-.20, -.26, .64)]}, 'feliz'); lb = bpy.data.lights.new('fv', 'AREA'); lb.size = .8; lb.energy = 16; lb.color = (1, .82, .6); lo = bpy.data.objects.new('fv', lb); bpy.context.scene.collection.objects.link(lo); lo.location = (.9, .3, 1.7); olhar(lo, (1.1, 1.8, 1.0))
    pn = vazio('pan', (0, -.34, .62), v['raiz']); prato('pn', (0, 0, 0), .15, .13, massa('#D8343B', digital=0, brilho=.7), pn, chanfro=.02); co = rolinho('colher', [(.05, 0, .02), (.09, -.01, .14), (.14, -.02, .26)], .014, massa('#8A5A3C', digital=0), pn); F = [fumaca((0, 0, 0)) for _ in range(2)]; gm = gamba((-.30, 1.72, 1.33), 10, .2)
    C = Cam((0, (-.10, -5.4, 1.35), (-.10, 0, 1.0), 50, (0, -.5, .8)), (1.15, (-1.40, -3.4, 1.05), (-1.62, 1.4, .92), 50, (-1.6, 1.4, .9)), (1.95, (-.12, -2.6, 1.42), (-.12, 1.4, 1.34), 68, (0, 1.5, 1.4)), (2.6, (.90, -2.9, 1.10), (1.14, 1.5, .96), 62, (1.1, 1.6, 1)))
    def pose(t):
        C(t); cab(d, 0, 0, vai(t, .2, .5, 30, 0) + vai(t, .6, .9, 0, -32)); d['orelhas'][0].rotation_euler[1] = R(-14 + 8 * SEN(t * 18) * (t < 1)); rabo(d, t, 12, 18); cab(gm, 0, 0, 16 * SEN(t * 7)); co.rotation_euler = (0, 0, t * 9); cab(v, 8 + 3 * SEN(t * 9), 0, vai(t, 3.1, 3.3, 0, -10)); rosto(v, vai(t, 3.1, 3.2, 0, -.5), vai(t, 3.1, 3.2, -.6, -.1), pisca(t, (3.0,), .42))
        for i, f in enumerate(F): u = (t * .9 + i / 2) % 1; f.location = (.86 + .06 * i, 1.36, .80 + .40 * u); f.scale = (max(.001, SEN(u * M.pi)) * .8,) * 3
    return pose


def c53():
    r = cozinha(True, (-.62, 1.50), .62, False); v = vo((0, -.10, .02), 0, (.6, -.2), (4, 0, 14), boca='reta'); C = Cam((0, (.0, -3.6, 1.18), (.0, 0, 1.06), 72, (0, -.3, 1.1)), (1.30, (.0, -2.5, 1.16), (.0, 0, 1.10), 76, (0, -.3, 1.1))); q = bpy.data.lights.new('rosto', 'AREA'); q.size = .7; q.energy = 12; q.color = (1, .84, .62); o = bpy.data.objects.new('rosto', q); bpy.context.scene.collection.objects.link(o); o.location = (1.1, -1.5, 1.6); olhar(o, (0, -.2, 1.05))
    def pose(t):
        for l in v['sol']: l.hide_render = t < 1.30          # a sentença: óculos escuro vermelho no corte
        C(t); cab(v, vai(t, 1.3, 1.31, 4, 0) + vai(t, 1.95, 2.1, 0, 7), 0, vai(t, .7, .95, 16, -12) + (vai(t, 1.3, 1.31, 0, 12))); rosto(v, vai(t, .7, .85, .7, -.6) if t < 1.3 else 0, vai(t, 0, .1, -.2, -.1) if t < 1.3 else 0, pisca(t, (.72,), .42) if t < 1.3 else pisca(t, (2.02,), vai(t, 1.5, 1.7, .42, .56), .14))
    return pose


def c54():
    quintal(True); G = vazio('desfile', (0, .0, .02)); v = vo((0, 0, 0), 62, (0, .1), (2, 0, 0), 'alto', 'feliz', sol=True); g = casa((0, 0, 1.54), 0); v['raiz'].parent = G; g.parent = G; gm = gamba((0, -.36, .30), 0, .1); gm['raiz'].parent = g; gm['raiz'].scale = (.8,) * 3; d = caramelo((-1, -.05, .02), 90, pose='empe', palp=(.1, .1), boca='feliz'); d['raiz'].scale = (.9,) * 3; p = pinguim((-2, -.2, .02), 90, .95)
    C = Cam((0, (0, -7.6, 1.7), (0, 0, 1.18), 60, (0, 0, 1)))
    def pose(t):
        C(t); x = -.86 + .72 * t; f = t * 12; G.location = (x, 0, .02 + .025 * abs(SEN(f))); G.rotation_euler = (0, R(2.2 * SEN(f)), 0); anda_vo(v, t, 12, 26); d['raiz'].location = (x - .98, -.10, .02 + .012 * abs(SEN(f * 1.2))); andar(d, f * 1.2, 26); rabo(d, t, 16, 18); p['raiz'].location = (x - 1.80, -.22, .02 + .02 * abs(SEN(f))); p['raiz'].rotation_euler = (0, R(9 * SEN(f)), R(90)); cab(gm, 0, 0, vai(t, .9, 1.1, 20, -20) + 8 * SEN(t * 8)); cab(d, -6, 0, 0); rosto(d, .2, .3, .1)
    return pose


def c55():
    r = cozinha(True, (-.80, 1.50), .98, False); g = casa((.02, .74, 3), -4); gm = gamba((0, -.34, .30), 0, .1); gm['raiz'].parent = g; gm['raiz'].scale = (.8,) * 3; v = vo((-.86, .25, .02), 40, (.4, -.3), (6, 0, 0), boca='feliz'); P = poeira(((-.45, .2), (.5, .2), (-.1, .1), (.25, .1))); d = caramelo((.78, -.45, .02), -30, palp=(.02, .02), boca='feliz'); d['raiz'].scale = (.9,) * 3; C = Cam((0, (.05, -6.8, 1.6), (.05, 0, 1.04), 60, (0, .2, .8)))
    def pose(t):
        C(t); q = min(1, max(0, (t - .15) / .28)); g.location.z = .02 + 2.4 * (1 - q * q); amassa(g, t, .43, .20, .5); sobe_po(P, t, .43, 1.5, .1); gm['raiz'].location.z = .30 + pulo(t, .46, .3, .10); bt = SEN(t * 22) * (1.0 < t < 1.7); [setattr(b, 'rotation_euler', (0, 0, R(-s * 14 * bt))) for s, b in v['bracos'].items()]; cab(v, 6 + 5 * SEN(t * 11) * (t > 1.6), 0, 0); rosto(v, .4, -.3, pisca(t, (.45, 1.8), .42))
        cab(gm, 0, 0, vai(t, .9, 1.1, 0, -36) + vai(t, 1.4, 1.6, 0, 36)); rosto(d, -.6, vai(t, .1, .45, .8, 0), pisca(t, (.5,), .02)); rabo(d, t, 18, 20); cab(d, vai(t, .1, .45, -16, 0), 0, 0)
    return pose


def c56():
    r = cozinha(True, (-.80, 1.50), .98, False); g = casa((.02, .74, .02), -4); e = caramelo((1, 0, .02), -90, pose='empe', palp=(.02, .02), boca='feliz'); guarda_boca(e); d = na_porta(g, .78, -.50, palp=(.02, .02), boca='feliz'); guarda_boca(d); P = poeira(((-.2, .15), (.25, .15), (.0, .05), (-.35, .1))); gm = gamba((0, -.62, .6), 0, .02); gm['raiz'].parent = g; gm['raiz'].scale = (.78,) * 3; C = Cam((0, (.05, -5.6, 1.3), (.05, 0, .86), 60, (0, .1, .5)), (1.30, (.06, -3.9, .92), (.03, 0, .68), 64, (0, -.1, .5)))
    def pose(t):
        C(t); tz = .42; some(e, t >= tz); some(d, t < tz); filho(d, 'rabo').hide_render = True; x = 1.5 - 1.25 * min(1, t / tz); e['raiz'].location = (x, -.05 + .15 * min(1, t / tz), .02 + .05 * abs(SEN(t * 15))); andar(e, t * 22, 40); sobe_po(P, t, tz - .08, 1.7, .12); k = cai(t, tz, .4); d['raiz'].location.y = -.10 - .44 * k; amassa(d['raiz'], t, tz, .2, .45, .78)
        q = cai(t, 2.75, .42); gz = .33 + .37 * q; gm['raiz'].location = (0, -.60, gz); [setattr(o, 'hide_render', q <= .05) for o in gm['raiz'].children_recursive if o.type != 'EMPTY']; cab(gm, 0, 0, vai(t, 3.3, 3.45, 24, 0)); rosto(d, vai(t, .9, 1.0, 0, .5) - vai(t, 1.5, 1.6, 0, .5), vai(t, 2.80, 2.9, 0, .9) - vai(t, 3.35, 3.45, 0, .9), pisca(t, (1.1, 2.3, 3.4), .05)); cab(d, vai(t, 2.75, 2.85, -2, 5), vai(t, 1.6, 1.8, 0, 9) - vai(t, 2.6, 2.75, 0, 9), 0)
        for e_ in gm['olhos']: e_.scale = (1, 1, .08 if abs(t - 3.62) < .05 else 1)
    return pose


def c58():
    quintal(roupa=False); B = tijolinhos((-.36, .36), (.12, .68), 2, .02); g, dr = casa_porta_corre((-.10, .40, .245)); dr.location.x = -.23; tel = vazio('tel', (0, 0, 0), g); [setattr(o, 'parent', tel) for o in list(g.children) if o.name.split('.')[0] in ('zinco', 'cum')]; d = caramelo((.70, -.40, .02), -26, palp=(.35, .35), boca='reta'); d['raiz'].scale = (.95,) * 3
    X = [vazio('xis', c, esc=e) for c, e in (((-.10, -.30, 1.62), .55), ((-.10, -.40, .14), .42), ((-.33, -.42, .60), .42))]; VM = massa('#E0242C', digital=.3, brilho=.6)
    for x in X: [rolinho('x', [(-s * .42, 0, .42), (0, 0, 0), (s * .42, 0, -.42)], .12, VM, x) for s in (1, -1)]
    C = Cam((0, (.05, -5.8, 1.3), (.05, 0, .92), 61, (0, -.1, .7)))
    def pose(t):
        C(t); T = (1.30, 2.35, 3.10); a = cai(t, T[0] - .15, .4) * (t < 2.05); tel.location.z = .34 * a - 0; tel.rotation_euler = (0, R(7 * a), 0); b = pulo(t, T[1] - .1, .4, .16); g.location.z = .245 + b; g.rotation_euler[1] = R(5 * SEN(M.pi * 2 * min(1, max(0, (t - T[1] + .1) / .4)))); c = pulo(t, T[2] - .1, .4, .14); dr.location = (-.23, -.12 * (c > 0), c)
        for x, q, e, w in zip(X, T, (.55, .42, .42), (2.10, 3.02, 9)): k = cai(t, q + .12, .26); v_ = 0 < k and t < w; x.scale = (max(.001, e * (2 - min(1, k))) if v_ else .001,) * 3; [setattr(o, 'hide_render', not v_) for o in x.children]
        nao = SEN((t - T[0]) * 15) * 13 * any(q + .1 < t < q + .6 for q in T); cab(d, 0, 0, nao - 4); rosto(d, -.35, vai(t, 1.1, 1.3, 0, .7) - vai(t, 2.1, 2.3, 0, 1.0) + vai(t, 2.9, 3.1, 0, .4), pisca(t, (.6, 2.2), .32)); d['orelhas'][1].rotation_euler[1] = R(-nao * .9)
    return pose


def c59():
    quintal(True, roupa=False, cob=False, y0=-3.4); g = casa((-.42, .90, .02), -10); v = vo((.46, -1.75, .02), 0, (0, 0), (0, 0, 0), boca='reta'); d = caramelo((.52, .42, .03), 160, palp=(.2, .2)); d['raiz'].scale = (.9,) * 3; AM = massa('#FFD84A', digital=0, brilho=.6); n = 13; B = [bola('ponto', (0, 0, 0), .070, AM, seg=14) for _ in range(n)]; C = Cam((0, (0, -4.9, 6.6), (0, -.62, .10), 58, (0, -.6, .3)), f=5.6)
    def pose(t):
        C(t)
        for i, o in enumerate(B): u = i / (n - 1); k = cai(t, .04 + i * .042, .22); o.location = (-.42 + .70 * u + .22 * SEN(u * M.pi * 1.0), .34 - 1.70 * u, .09 + .25 * (1 - min(1, k))); o.scale = (max(.001, .072 * k),) * 3; o.hide_render = k <= 0
        cab(d, -8, 0, vai(t, .1, .6, 30, -30))
    return pose


def c60():
    r = cozinha(False, (-.82, 1.50), .95, False); v = vo((-.42, .10, .02), 12, (.2, -.5), (10, 0, 6), {1: [(.36, -.06, .64), (.40, -.22, .60), (.38, -.36, .66)], -1: [(-.40, .02, .66), (-.40, -.06, .54), (-.265, -.14, .53)]}, 'feliz'); J = juninho((.52, .15, .02), -14, (-.2, -.4), (6, 0, 0), {1: [(.27, -.01, .82), (.28, -.05, .66), (.27, -.10, .54)], -1: [(-.33, -.03, .90), (-.38, -.16, .86), (-.34, -.28, .92)]}); d = caramelo((.04, -.42, .02), 0, palp=(.6, .6), boca='feliz'); li = lingua(d['cabeca']); gm = gamba((-.55, -.70, .28), 14, .1); p = pinguim((.56, -.72, .02), -14, .95); C = Cam((0, (.02, -5.6, 1.35), (.02, 0, .90), 62, (0, -.4, .7)))
    def pose(t):
        C(t); f = SEN(t * 11); v['bracos'][1].rotation_euler = (R(5 * f), 0, R(6 * f)); cab(d, -4 + 2 * f, 5 * f, 0); rosto(d, 0, .1, vai(t, .1, .3, .3, .93) if t < 1.6 else vai(t, 1.6, 1.75, .93, .2)); rabo(d, t, 18, 20); cab(v, 10, 3 * SEN(t * 5), 6 - vai(t, 1.5, 1.7, 0, 10)); rosto(v, .2 - vai(t, 1.5, 1.6, 0, .2), -.5 + vai(t, 1.5, 1.6, 0, .5), pisca(t, (.7, 1.9), .42)); cab(J, 6 - 6 * (t > 1.6), 0, 0); rosto(J, -.2 * (t < 1.6), -.4 * (t < 1.6), pisca(t, (.9, 1.7), .15)); J['raiz'].location.z = .02 + .02 * abs(SEN(t * 8)); cab(gm, 0, 0, 12 * SEN(t * 5)); p['raiz'].rotation_euler = (0, R(6 * SEN(t * 8)), R(-14)); li.rotation_euler = (R(6 * SEN(t * 20)), 0, 0)
    return pose


def c61a():
    quintal(True, roupa=False, cob=False); d = caramelo((.05, -.10, .30), 6, pose='deitado', palp=(.96, .96), boca='reta'); prato('maca', (.05, .12, .17), .62, .20, massa('#FFF6E4', brilho=.6), chanfro=.05).scale = (1, .85, 1); h = d['cabeca']; CO = ('#F2668B', '#F4B92E', '#7CC75B', '#4FB0E5'); mq = vazio('maq', (.62, .55, .02)); tijolo('cx', (0, 0, .50), (.55, .36, 1.0), massa('#8FA6C9'), .04, pai=mq); tijolo('tela', (0, -.19, .70), (.42, .02, .34), massa('#123B2E', digital=0, brilho=.7), .02, pai=mq); onda = [bola('on', (0, 0, 0), .016, emissao('#7CFF9E', 1.0), mq, seg=8) for _ in range(20)]; [bola('bt', (-.14 + k * .14, -.19, .38), .035, massa(CO[k], digital=0), mq) for k in range(3)]
    for k, (x, z) in enumerate(((-.12, .20), (-.03, .245), (.06, .24), (.14, .19))): bola('el', (x, -.09, z), .026, massa(CO[k], digital=0, brilho=.7), h); rolinho('fio', [(.05 + x, -.18, .76 + z - .2), (.05 + x * .6 + .15, .05, 1.10 + .05 * k), (.42, .35, 1.16 + .03 * k), (.60, .50, 1.0)], .010, massa(CO[k], digital=0))
    p = pinguim((-.62, -.55, .02), 28, 1.15); pr = vazio('pranch', (.14, -.12, .24), p['raiz'], (20, 0, 0)); tijolo('pra', (0, 0, 0), (.16, .02, .20), massa('#C98544'), .01, pai=pr); tijolo('fol', (0, -.013, -.005), (.135, .008, .165), massa('#FFFDF5', digital=0), .004, pai=pr); [rolinho('oc', [(s * .036 + M.cos(a) * .026, -.112, .372 + SEN(a) * .026) for a in [k * M.tau / 8 for k in range(8)]], .005, massa(ESC, digital=0), p['raiz'], fechado=True) for s in (-1, 1)]
    C = Cam((0, (.0, -5.0, 1.35), (.0, 0, .76), 64, (0, -.3, .6)))
    def pose(t):
        C(t); respira(d, t, 4, .05)
        for i, o in enumerate(onda): x = i / 19; q = (x - t * .9) % 1; o.location = (-.17 + .34 * x, -.205, .70 + (.10 * SEN(q * 40) if q < .32 else .008 * SEN(i)))
        cab_ = 10 * SEN(t * 9); p['raiz'].rotation_euler = (0, R(4 * SEN(t * 7)), R(28 + cab_ * .3))
    return pose


def c61b():
    quintal(True, roupa=False, cob=False); L = apelido('SONO PESADO', 1.98, -.45, .235); [setattr(o, 'hide_render', False) for o in L]; A = vazio('bA', (-.44, .25, 0)); B = vazio('bB', (.46, .25, 0)); ba = tijolo('barra', (0, 0, 0), (.70, .60, 1), massa('#3FB56B'), .03, pai=A, torto=.004); bb = tijolo('barra', (0, 0, 0), (.70, .60, 1), massa('#E0563C'), .03, pai=B, torto=.004)
    d1 = caramelo((-.44, .16, .5), 8, pose='deitado', palp=(.97, .97), boca='feliz'); d2 = caramelo((.46, .16, .5), -8, pose='deitado', palp=(.02, .02), boca='triste'); m = braco_vo((0, 0, 0)); m.scale = (.8,) * 3; Z = zzz((0, 0, 0), 2, .15)
    for d in (d1, d2): d['raiz'].scale = (.66,) * 3; filho(d, 'rabo').hide_render = True
    l1 = letras('JUNTO', (-.44, -.085, .16), .155, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .012); l2 = letras('LONGE', (.46, -.085, .16), .155, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .012); C = Cam((0, (0, -6.0, 1.30), (0, 0, .68), 60, (0, 0, .9)))
    def pose(t):
        C(t); ha = .30 + .82 * cai(t, .55, .7); hb = .30 + .20 * cai(t, .25, .45); ba.scale = (1, 1, ha); ba.location.z = ha / 2; bb.scale = (1, 1, hb); bb.location.z = hb / 2; d1['raiz'].location.z = ha + .005; d2['raiz'].location = (.46 + .006 * SEN(t * 70), .16, hb + .005); respira(d1, t, 4, .06); f = SEN(t * 9); m.location = (-.47 + .05 * f, .16, ha + .44 + .01 * f); m.rotation_euler = (R(-28), 0, R(-34)); sobe_z(Z, t, (-.26, -.10, ha + .38), .6, .38)
        rosto(d2, vai(t, .9, 1.0, 0, -.7) + vai(t, 1.8, 1.9, 0, 1.4) - vai(t, 2.5, 2.6, 0, .7), .1, pisca(t, (.95, 1.85, 2.55), .02)); cab(d2, -4, 0, vai(t, .9, 1.05, 0, -22) + vai(t, 1.8, 1.95, 0, 44) - vai(t, 2.5, 2.65, 0, 22))
    return pose


def c62():
    quintal(True); casa((.62, .90, .02), -16, olhos=True); d = caramelo((-.02, -.25, .03), 4, pose='deitado', palp=(.96, .96), boca='reta'); h = d['cabeca']; CA = vazio('capac', (0, .0, .13), h); VM = massa('#4F7F4A', brilho=.55); bolha('cp', [((0, .02, .02), (.225, .215, .135))], VM, .010, 6, CA); bolha('cab_', [((0, .0, -.03), (.265, .255, .022))], VM, .009, 5, CA); bola('est', (0, -.20, .055), (.04, .02, .04), massa('#F4B92E', digital=0), CA)
    lt = vazio('lant', (.36, -.66, .09), None, (0, 0, 52)); prato('ltc', (0, .06, 0), .05, .26, massa('#D8343B', brilho=.6), lt, rot=(90, 0, 0), chanfro=.012); prato('ltb', (0, -.10, 0), .075, .08, massa('#FFF6E4', digital=0), lt, rot=(90, 0, 0), chanfro=.012); prato('ltl', (0, -.146, 0), .06, .012, emissao('#FFF3C4', 1.3), lt, rot=(90, 0, 0)); L = apelido('PLANTÃO', 1.74, -.05, .36); C = Cam((0, (.0, -4.6, 1.05), (.0, 0, .60), 72, (0, -.5, .4)), (2.02, (.0, -5.4, 1.25), (.0, 0, .92), 62, (0, -.4, .4)))
    def pose(t):
        C(t); respira(d, t, 4, .04); k = cai(t, 2.05, .3); CA.location.z = .13 + 1.3 * (1 - min(1, k)); [setattr(o, 'hide_render', k <= 0) for o in CA.children]; [setattr(o, 'hide_render', t < 2.2) for o in lt.children]; cair(L, t, 2.42, .04)
        ab = (vai(t, .55, .65, .96, .10), .96 if t < 1.25 else vai(t, 1.25, 1.33, .96, .10)); rosto(d, (vai(t, .7, .8, 0, -.8) + vai(t, 1.3, 1.4, 0, 1.6)) if t < 2.0 else .7 * (1 if int(t * 2.6) % 2 else -1), 0, ab if t < 2.0 else pisca(t, (2.1,), .12)); cab(d, vai(t, 1.2, 1.35, 4, -6), 0, vai(t, .75, .9, 0, -12) + vai(t, 1.35, 1.5, 0, 24) - vai(t, 1.95, 2.02, 0, 12)); o1 = d['orelhas'][0]; o1.rotation_euler[1] = R(-14 + 16 * SEN(t * 26) * (.3 < t < .6 or 1.0 < t < 1.25)); [setattr(q, 'hide_render', t > 2.02) for q in o1.children]; boca(d, 'reta' if t < 2.02 else 'triste')
    return pose


def coracao(loc, e, hexa='#E8344A'):
    g = vazio('coracao', loc, esc=e); bolha('co', [((-.055, 0, .04), (.075, .045, .07)), ((.055, 0, .04), (.075, .045, .07)), ((-.05, 0, .02), (0, 0, -.10), .055, .016), ((.05, 0, .02), (0, 0, -.10), .055, .016), ((0, 0, .0), (.07, .042, .06))], massa(hexa, brilho=.6), .010, 5, g); return g


def c64():
    quintal(); g, dr = casa_porta_corre((.30, .30, .02)); dr.location.x = -.23; d = caramelo((-.40, -.30, .02), 16, palp=(.95, .95), boca='feliz'); H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (-.02, -4.4, 1.15), (-.02, 0, .76), 66, (-.2, -.4, .7)))
    def pose(t):
        C(t); f = SEN(t * 9); cab(d, 0, 20 + 4 * f, 6); d['raiz'].rotation_euler = (0, R(5 + 1.2 * f), R(16)); rabo(d, t, 16, 18); respira(d, t, 6, .02)
        for i, o in enumerate(H): u = (t * .75 + i / 3) % 1; o.location = (-.42 + .26 * u + .06 * SEN(u * 8 + i), -.5, 1.02 + .62 * u); s = max(.001, SEN(u * M.pi)) * 1.15; o.scale = (s,) * 3
    return pose


def c65():
    quintal(roupa=False); casa((.66, .95, .02), -14); d = caramelo((0, -.35, .02), 0, palp=(.45, .45), boca='reta'); C = Cam((0, (.0, -3.2, 1.05), (.0, 0, .82), 80, (0, -.65, .85)))
    def pose(t): C(t); rosto(d, vai(t, .15, .25, .55, 0), 0, vai(t, .45, .7, .42, .0) if t < 1.05 else pisca(t, (1.15,), .0)); cab(d, vai(t, .5, .9, 4, -3), vai(t, .75, 1.0, 0, 15), vai(t, .15, .3, 16, 0)); rabo(d, t, 18, 22 * vai(t, .8, 1.0, 0, 1)); boca(d, 'reta' if t < .8 else 'feliz'); d['orelhas'][0].rotation_euler[1] = R(-14 + vai(t, .5, .9, 0, -14)); [setattr(s, 'location', (0, 0, vai(t, .5, .8, 0, .014))) for s in d['sobr']]
    return pose


def c66():
    quintal(); casa((.52, .95, .02), -14); tapete((0, -.42, .02), 0).scale = (1.25,) * 3; d = caramelo((-.06, -.42, .06), 12, pose='deitado', palp=(.96, .96), boca='feliz'); gm = gamba((-.62, -.62, .33), 20, 1); cab(gm, 26, 0, 0); gm['raiz'].scale = (1.05,) * 3; [setattr(e, 'scale', (1, 1, .08)) for e in gm['olhos']]; p = pinguim((.44, -.55, .06), -20, .95); [setattr(o, 'scale', (.013, .008, .003)) for o in p['raiz'].children_recursive if o.name.startswith('pol')]; [setattr(o, 'hide_render', True) for o in p['raiz'].children_recursive if o.name.startswith('pbl')]; Z = zzz((0, 0, 0), 4, .16); C = Cam((0, (-.04, -5.2, 1.45), (-.04, 0, .70), 58, (0, -.6, .4)))
    def pose(t):
        C(t); f = SEN(t * 4); respira(d, t, 4, .06); gm['raiz'].rotation_euler = (0, R(13 + 2.5 * f), R(20)); p['raiz'].rotation_euler = (0, R(-14 + 3 * f), R(-20)); cab(d, -4 + 2.5 * f, 0, 4); sobe_z(Z, t, (.02, -.75, .72), .5); a = t > 1.45; rosto(d, 0, 0, (.96, vai(t, 1.45, 1.55, .96, .25) if t < 2.05 else vai(t, 2.05, 2.15, .25, .96)))
    return pose


def c67a():
    quintal(True, roupa=False); NE = massa('#FFFFFF', digital=.3, sss=.3); g = casa((0, .50, .02), 0); d = na_porta(g, .76, -.42, palp=(.05, .05), boca='triste'); [bolha('nev', [((s * .10, y, 1.24), (s * .56, y, .90), .075, .085) for y in (-.42, -.2, .02, .24)], NE, .025, 6, g, mao=.02) for s in (-1, 1)]; bolha('nch', [((x, y, .03), (.60, .52, .11)) for x in (-1.2, -.5, .3, 1.1) for y in (-1.6, -.9, -.2)], NE, .04, 6, mao=.03); bolha('ncap', [((0, .03, .20), (.15, .14, .05)), ((0, .02, .25), (.07, .07, .04))], NE, .012, 4, d['cabeca']); F = particulas(70, NE, .024, ((-1.3, 1.3), (-1.8, .8), (0, 0)), 5); C = Cam((0, (0, -5.4, 1.2), (0, 0, .84), 63, (0, -.2, .5)))
    def pose(t):
        C(t)
        for o, x, y, z, f in F: u = (f + t * .42) % 1; o.location = (x + .10 * SEN(u * 10 + f * 9) - .25 * u, y, 2.9 * (1 - u))
        d['raiz'].location.x = .012 * SEN(t * 80); cab(d, -4, 3 * SEN(t * 66), 0); rosto(d, 0, .0, pisca(t, (.6, 1.3), .05))
    return pose


def c67b():
    quintal(True, roupa=False, cob=False); g = casa((.34, .70, .02), -10); d = caramelo((-.18, -.45, .03), 10, pose='deitado', palp=(.02, .02), boca='triste'); BU = []; CO = ('#FF5A6E', '#FFD23F', '#5FE08A', '#6EC8FF', '#FF8AE0'); PT = [(-.55, 2.0, 3.10, .05), (.60, 2.0, 3.25, .42), (.02, 2.0, 2.85, .80), (-.60, 2.0, 3.3, 1.25), (.55, 2.0, 2.95, 1.6)]
    for i, (x, y, z, a) in enumerate(PT):
        m1, m2 = emissao(CO[i], 1.0), emissao('#FFFFFF', 1.05); B = []
        for k in range(24): an = k * M.tau / 12; r = 1.0 if k < 12 else .55; B.append((bola('fogo', (x, y, z), .04, m1 if k < 12 else m2, seg=8), M.cos(an + (.26 if k >= 12 else 0)) * r, SEN(an + (.26 if k >= 12 else 0)) * r))
        BU.append((B, x, y, z, a))
    q = bpy.data.lights.new('clarao', 'AREA'); q.size = 2; q.energy = 0; o_ = bpy.data.objects.new('clarao', q); bpy.context.scene.collection.objects.link(o_); o_.location = (0, -1.5, 3.4); olhar(o_, (0, 0, .4)); C = Cam((0, (0, -6.6, 1.5), (0, 0, 1.50), 56, (0, .5, 1.4)), (1.05, (.0, -4.0, .95), (.0, 0, .50), 66, (-.1, -.7, .4)))
    def pose(t):
        C(t); q.energy = 0
        for i, (B, x, y, z, a) in enumerate(BU):
            u = (t - a) / .75; on = 0 < u < 1; k = 1 - (1 - max(0, min(1, u))) ** 3
            if 0 <= t - a < .2: q.energy = 130; q.color = cor(CO[i])[:3]
            for o, dx, dz in B: o.hide_render = not on; o.location = (x + dx * .74 * k, y, z + dz * .74 * k - .22 * u * u); o.scale = (.066 * (1.15 - max(0, min(1, u)) * .85),) * 3
        s = max((1 - (t - a) / .25 for *_, a in PT if 0 <= t - a < .25), default=0); d['raiz'].scale = (1 + .05 * s, 1, 1 - .16 * s); d['orelhas'][0].rotation_euler = (R(8), R(-66), 0); d['orelhas'][1].rotation_euler = (0, R(18), 0); d['raiz'].location.x = -.18 + .010 * SEN(t * 76); rosto(d, vai(t, 1.2, 1.3, -.5, .5), vai(t, 1.0, 1.1, .7, .1), .97 if s > .3 and t > 1.0 else .04); cab(d, 6, 0, vai(t, 1.2, 1.35, -14, 14))
    return pose


def c68():
    limpar(); PARES.clear(); de_noite(False); tijolo('pr', (0, 1.6, 1.8), (6, .2, 4.2), massa('#F6A9BC', escala=.5), torto=.01, cortes=8); tijolo('ro', (0, 1.48, .10), (6, .06, .2), massa('#FFF6E4')); tijolo('ch', (0, -.6, -.06), (6, 5, .12), massa('#C98A52', escala=.5), .01); [tijolo('tb', (0, -2.6 + k * .42, .002), (6, .012, .012), massa('#A56A38', digital=0), .002, cortes=0, torto=0) for k in range(10)]
    ceu('#ffe6cf', '#ffd2b0', .80); sol((44, 6, -30), 2.0, '#ffe2b8', 8); area((-1.8, -3, 2.6), (0, 0, .7), 2.2, 55, '#ffe8cc'); bpy.context.view_layer.update(); CB = massa('#8A5A3C'); tijolo('basec', (0, .45, .08), (1.62, 1.64, .20), massa('#6E4630'), .02); tijolo('cama', (0, .45, .28), (1.75, 1.75, .26), CB, .04); tijolo('colch', (0, .45, .50), (1.68, 1.70, .24), massa('#FFF6E4'), .08, torto=.012); tijolo('cabec', (0, 1.36, .85), (1.85, .10, .95), CB, .08); [bola('bolc', (s * .92, 1.36, 1.36), .09, massa('#F4B92E')) for s in (-1, 1)]
    CC = ('#D8343B', '#F4B92E', '#12A5A0', '#F2668B', '#7CC75B', '#6A5ACD'); [tijolo('ret', (-.63 + i * .42, -.23 + j * .36, .635 - (.0 if j else .01)), (.41, .35, .05), massa(CC[(i * 2 + j * 3) % 6]), .02, (0, 0, 0), torto=.006) for i in range(4) for j in range(3)]; [tijolo('fr', (-.63 + i * .42, -.425, .48), (.41, .05, .32), massa(CC[(i * 2 + 5) % 6]), .02) for i in range(4)]
    bolha('trav', [((-.50, 1.02, .72), (.30, .18, .11))], massa('#BFE6F2'), .02, 6, mao=.015); v = vo((-.62, 1.62, .66), 0, (0, 0), (0, 0, 0), boca='reta'); v['raiz'].rotation_euler = (R(62), 0, 0); v['raiz'].location = (-.58, 2.02, .36); d = caramelo((.16, .15, .66), 6, pose='deitado', palp=(.96, .96), boca='feliz'); gm = gamba((.62, .55, .90), -10, 1); [setattr(e, 'scale', (1, 1, .08)) for e in gm['olhos']]; Z = zzz((0, 0, 0), 3, .16); C = Cam((0, (.0, -5.2, 2.05), (.0, .2, .92), 60, (0, 0, .8)))
    ab = vazio('abj', (1.12, 1.2, 0)); prato('mesin', (0, 0, .30), .20, .60, CB, ab, chanfro=.02); prato('abp', (0, 0, .74), .03, .28, massa('#F4B92E'), ab); prato('abc', (0, 0, .96), .20, .24, emissao('#FFD48A', .9), ab, r2=.12, chanfro=.01)
    for o in v['raiz'].children_recursive:
        if o.name.split('.')[0] in ('sola', 'tira', 'pe', 'pernav'): o.hide_render = True
    def pose(t): C(t); respira(d, t, 4, .06); cab(d, -4 + 2.5 * SEN(t * 4), 0, 4); rabo(d, t, 9, 12); sobe_z(Z, t, (.28, -.2, 1.35), .55); rosto(v, vai(t, .4, .5, 0, .6), 0, pisca(t, (.35, 1.1), .42)); cab(v, -30, 0, vai(t, .4, .6, 0, 16)); gm['raiz'].location.z = .90 + .01 * SEN(t * 4)
    return pose


def c69():
    r = cozinha(False, (-.82, 1.50), .98, False); g = casa((.02, .74, .02), -4); d = na_porta(g, .78, -.50, palp=(.2, .2), boca='feliz'); gm = gamba((.0, .30, 1.36), 0, .1); gm['raiz'].scale = (.78,) * 3; v = vo((-.80, .30, .02), 26, (.3, -.4), (6, 0, 0), boca='feliz'); C = Cam((0, (.05, -6.4, 1.5), (.05, 0, 1.0), 60, (0, .1, .8)), (1.0, (.05, -4.5, 1.05), (.02, 0, .70), 60, (0, 0, .5)))
    def pose(t):
        C(t); rosto(d, vai(t, .6, .7, -.5, 0) if t < 1 else 0, 0, pisca(t, (.65, 1.5), .15)); cab(d, 0, vai(t, 1.2, 1.4, 0, 10), 0); cab(gm, 0, 0, 14 * SEN(t * 4)); cab(v, 6 + 6 * SEN(t * 9) * (t < 1), 0, 0); rosto(v, .3, -.4, pisca(t, (.4,), .42))
    return pose


def c70():
    """"porque..." = o mesmo quadro da cena 01, só que ANTES dela: a casinha ainda vem caindo do céu. O quadro seguinte ao último deste plano é o primeiro do vídeo."""
    pose, _ = plano_A(); return lambda t: pose(t - DUR0_70)


INTEIRAS = ('54', '61b')      # blocos crescendo mudam a sombra da parede toda: em pedaços fica emenda
CENAS = [('01', 0.0, plano_A), ('02', 2.10, plano_E), ('03', 3.40, plano_B), ('04', 5.10, c04), ('05', 6.85, c05), ('06', 8.05, c06), ('07', 10.05, plano_C), ('08', 12.45, plano_D), ('09', 15.05, c09), ('10', 16.6, c10), ('11', 18.6, c11),
         ('13', 21.4, c13), ('14', 23.55, c14), ('15', 25.35, c15), ('16', 27.55, c16), ('17', 29.65, c17), ('19', 33.0, c19), ('21', 36.5, c21), ('22', 39.8, c22), ('23', 42.1, c23), ('24', 43.2, c24), ('25', 46.2, c25), ('26', 47.8, c26), ('27', 50.2, c27),
         ('28', 52.1, c28), ('29', 53.7, c29), ('30', 56.8, c30), ('31', 58.6, c31), ('32a', 60.05, c32a), ('32b', 61.6, c32b), ('33', 63.0, c33), ('34', 65.7, c34), ('35', 67.6, c35), ('36', 69.6, c36), ('38', 72.1, c38), ('39', 74.2, c39), ('40', 76.6, c40), ('41', 79.4, c41), ('42a', 81.7, c42a), ('42b', 83.3, c42b), ('43a', 85.1, c43a), ('43b', 86.0, c43b), ('44', 88.3, c44), ('45', 90.0, c45), ('46', 94.1, c46), ('47', 96.7, c47),
         ('48', 98.7, c48), ('49', 101.0, c49), ('50', 104.1, c50), ('51', 105.8, c51), ('52', 107.8, c52), ('53', 111.6, c53), ('54', 114.0, c54), ('55', 116.35, c55), ('56', 118.6, c56), ('58', 122.6, c58), ('59', 126.35, c59), ('60', 127.5, c60), ('61a', 129.9, c61a), ('61b', 131.3, c61b),
         ('62', 134.5, c62), ('64', 137.8, c64), ('65', 139.3, c65), ('66', 141.0, c66), ('67a', 143.5, c67a), ('67b', 145.2, c67b), ('68', 147.4, c68), ('69', 149.1, c69), ('70', 151.334, c70)]
FIM = 152.08
from ritmo import novo, velho
INI0 = {c: round(t * FPS) / FPS for c, t, _ in CENAS}; DUR0_70 = round(FIM * FPS) / FPS - INI0['70']      # relógio da voz em que a cena foi animada
CENAS = [(c, novo(t), f) for c, t, f in CENAS]; FIM = novo(FIM)


def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
FIXA = {'01': (78, None, None), '70': (78, None, None), '02': (34.5, None, None), '03': (88, None, None), '07': (112, (-.35, -4.12, .95), (.10, .1, .52)), '08': (72, (-.10, -6.2, 3.0), (0, 0, .96))}      # câmera parada: o avanço é feito na montagem (só refaz o que mexe)


def montar(c):
    k = next(i for i, x in enumerate(CENAS) if x[0] == c); r = CENAS[k][2](); pose_ = r[0] if isinstance(r, tuple) else r; t0 = quadro_ini(k) / FPS
    pose = lambda t: pose_(max(0, velho(t0 + t) - INI0[c]))
    if c not in FIXA: return pose
    lente, loc, alvo = FIXA[c]
    def parada(t):
        pose(t); o = bpy.context.scene.camera; o.data.lens = lente
        if loc: o.location = loc; olhar(o, alvo)
    return parada
