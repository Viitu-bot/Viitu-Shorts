"""vd063 "O raio te acha no chuveiro" em massinha — uma função por cena. Tempos ESTIMADOS até a voz ficar pronta (o dono ainda não liberou).
@cena(nome, começo no vídeo). Mapa: projetos/vd063_banho_temporal/direcao.md"""
from viitu_cara import *
from viitu_quadros import raio, luz_raio
from lagartixa import esconde, cresce, forca
from pecas_agua import dentro_de_casa, lados, fio, corre, poof, inox
from pecas_coelho import relogio_parede, estrela
from gato_agua import patinho

CENAS, FIM, INTEIRAS = [], 19.3, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- peças ----------
def tam(o, k):
    """Escala de bolinha sem perder o tamanho com que ela nasceu."""
    if 'e0' not in o: o['e0'] = list(o.scale)
    o.scale = [max(1e-4, e * k) for e in o['e0']]


class Raio:
    """Raio que treme: 3 desenhos que se revezam, desce de cima para baixo e acende a cena."""
    def __init__(s, pts, r=.04, galhos=2, luz_=None, f=24, sem=(3, 5, 8), **k):
        s.V = [raio(pts, r, q, galhos, **k) for q in sem]; s.f = f; s.l = luz_raio(luz_, 0) if luz_ else None
    def __call__(s, t, on, desce=1.0):
        k = int(t * 12 + .5) % len(s.V); on = bool(on and desce > .02)
        for i, g in enumerate(s.V):
            for o in g.children: o.hide_render = not (on and i == k); o.data.bevel_factor_end = max(.02, min(1, desce))
        if s.l: s.l.data.energy = s.f * (on * (.75 + .25 * (int(t * 12 + .5) % 2)) * (desce > .8))


def raiozinho(loc=(0, 0, 0), e=1.0, pai=None, mira=(0, 0), palp=.30):
    """O raio como personagem: malandro, de olho em você. Devolve dict (raiz, olhos, palp)."""
    from massinha import _obj
    g = vazio('raiozin', loc, pai, esc=e); AZ, BC = emissao('#2E9BFF', 1.2), emissao('#E6F8FF', 1.25); P = ((.00, .32), (.19, .32), (.10, .09), (.21, .09), (-.10, -.36), (-.02, -.05), (-.16, -.05)); c = Vector((.03, .02))
    for m, cresc, y, esp in ((AZ, 1.0, .0, .10), (BC, .80, -.035, .07)):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((c.x + (x - c.x) * cresc, y, c.y + (h - c.y) * cresc)) for x, h in P]); ex = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(q, 'co', q.co + Vector((0, esp, 0))) for q in ex['geom'] if isinstance(q, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new('rzp'); bm.to_mesh(me); bm.free(); o = _obj('rzp', me, m, g); b = o.modifiers.new('b', 'BEVEL'); b.width = .022; b.segments = 3; o.data.polygons.foreach_set('use_smooth', [False] * len(o.data.polygons))
    N = massa('#17151C', digital=0); PZ_ = massa('#9ADAFF', digital=0); T = dict(raiz=g, olhos=[], palp=[])
    for s in (1, -1):
        T['olhos'].append(olho('oz%d' % s, (.075 + s * .044, -.055, .185), .038, g, mira, iris='#17151C', pupila=.55)); T['palp'].append(palpebra('pz%d' % s, (.075 + s * .044, -.055, .185), (.038, .036, .043), PZ_, g, palp, s * 14)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        rolinho('sbz', [(.075 + s * .018, -.092, .232), (.075 + s * .050, -.090, .252), (.075 + s * .082, -.076, .262)], .011, N, g)
    rolinho('bcz', [(-.005, -.062, .075), (.035, -.076, .052), (.085, -.070, .072)], .010, N, g, raios=[.5, 1.1, .6]); return T


def banheiro(prat=True, cor_='#FFB59B'):
    dentro_de_casa(cor_=cor_, azulejo=(None, None)); lados(.02, 1.55)
    if prat:
        tijolo('prat', (.93, 1.36, 1.30), (.52, .24, .045), massa('#FFFFFF', digital=0, brilho=.8), .016)
        for x, h, c in ((.80, .26, '#2E8BD8'), (.98, .20, '#F2668B')): prato('xamp', (x, 1.33, 1.325 + h / 2), .062, h, massa(c, digital=0, brilho=.7), chanfro=.022); prato('xtp', (x, 1.33, 1.345 + h), .034, .045, massa('#FFFFFF', digital=0), chanfro=.01)
        patinho((1.10, 1.30, 1.33), .8)


def agua(n=4, z0=2.10, z1=1.72, y=.40, r=.013):
    X = [(-.10, 0), (-.055, -.05), (.055, -.05), (.10, 0), (0, -.075), (0, .06)][:n]; return [fio((x, y + d, z0), (x * 1.5, y - .04 + d, z1 - abs(x)), r, abre=1.6) for x, d in X]


def toalha_corpo(z, hexa='#FFFDF6'):
    M_ = massa(hexa, digital=.5, brilho=.15, escala=1.6); prato('toal', (0, 0, .56), .232, .36, M_, z, r2=.205, chanfro=.02); rolinho('toalb', [(math.cos(a) * .212, math.sin(a) * .196, .735) for a in [i * math.tau / 16 for i in range(16)]], .022, M_, z, fechado=True); rolinho('toalf', [(.06, -.215, .74), (.085, -.232, .60), (.075, -.240, .40)], .016, M_, z)


def susto_sobr(T, k): [setattr(o, 'location', (0, 0, .024 * k)) for o in T['sobr']]


def quadro_lua(x, z, hexa='#F4B92E', e=1.0, casa_=0):
    """Quadrinho de parede com a lua do canal (ou uma casinha)."""
    g = vazio('quadl', (x, 1.46, z), esc=e); tijolo('qm', (0, 0, 0), (.46, .05, .56), massa(hexa, digital=.3), .02, pai=g); tijolo('qt', (0, -.022, 0), (.36, .03, .46), massa('#232A55', digital=.3), .006, pai=g, torto=0); LU = massa('#FFF1B8', digital=0, brilho=.6); W_ = massa('#F4F6FF', digital=0)
    if casa_: tijolo('qc', (0, -.045, -.06), (.17, .02, .14), massa('#FF9E6E', digital=0), .01, pai=g, torto=0); rolinho('qr', [(-.12, -.05, .01), (0, -.05, .11), (.12, -.05, .01)], .016, massa('#C8543A', digital=0), g)
    else: rolinho('ql', [(-.03 + .085 * math.cos(R(a)), -.045, .04 + .085 * math.sin(R(a))) for a in (70, 110, 150, 190, 230, 270, 300)], .028, LU, g, raios=[.12, .6, 1, 1.15, 1, .6, .12])
    for a, b, r in ((.09, .15, .010), (-.12, .17, .008), (.11, .02, .007)): bola('qe', (a, -.042, b), r, W_, g, seg=10)
    return g


CIMA = {s: [(s * .32, -.04, 1.06), (s * .36, -.10, 1.30), (s * .30, -.13, 1.50)] for s in (1, -1)}
def esfrega(T, t, k, v=16):
    """k = 1: mãos na cabeça esfregando; 0 = braços para cima do susto."""
    for s, o in T['bracos'].items(): o.rotation_euler = (R(-4 * k), R(-s * (13 + 5 * SEN(t * v + (s > 0) * 1.6)) * k), 0)


# ---------- 01 e 11: o banho, o raio que desce (a última cena é o segundo anterior da primeira) ----------
def _box(t0):
    banheiro(); T = cara((-.02, .22, .02), 0, (.05, .75), (-13, 0, 4), CIMA, 'susto', .0, banho=True); chuveiro((0, .40, 2.14), e=1.30); A = agua(4)
    R1 = Raio([(1.02, .80, 3.22), (.62, .80, 3.05), (.46, .82, 2.86), (.10, .86, 2.61)], .056, 3, (.5, .7, 2.75), 26); R2 = Raio([(.05, .14, 2.10), (-.06, .06, 1.97), (.05, .02, 1.88)], .040, 3, (.05, 0, 2.02), 16, passo=.12)
    B = [bola('bolh', (0, 0, 0), .035 + .012 * (i % 3), liso('#DDF4FF', .05, coat=1), seg=20) for i in range(5)]; C = Cam((0, (0, -4.0, 1.42), (.03, .2, 1.80), 80, (0, .1, 1.5)))
    def pose(t):
        u = t - t0; C(t); [corre(v, t + i / 12) for i, v in enumerate(A)]; calmo = 1 - vai(u, -.42, -.22, 0, 1); esfrega(T, t, 1 - vai(u, -.20, .02, 0, 1))
        R1(t, u >= -.17, (u + .17) / .17); R2(t, u >= .0, 1); q = forca(t, 70, .010) * (u >= 0); T['raiz'].location = (-.02 + q, .22, .02 + pulo(u, .0, .26, .07))
        cab(T, -13 * (1 - calmo) + 3 * calmo, 7 * SEN(t * 7) * calmo, 4 * (1 - calmo) + 5 * SEN(t * 7) * calmo); rosto(T, .05, .75 * (1 - calmo), .95 if calmo > .5 else pisca(t, (.95,), .0)); fala(T, 'susto' if u > -.24 else 'rindo' if int(t * 5) % 2 else 'feliz'); susto_sobr(T, 1 - calmo)
        for i, o in enumerate(B): w = (t * .55 + i / 5) % 1; o.location = (-.62 + .31 * i + .05 * SEN(t * 5 + i), -.05, 1.35 + 1.0 * w); tam(o, min(1, w * 5)); o.hide_render = w > .93 or u >= .1
    return pose


@cena('01', 0)
def c01(): return _box(0)


@cena('02', 1.45)
def c02():
    """De cima, atrás do chuveiro: o raio espia e ele se esconde embaixo da bucha."""
    banheiro(False); T = cara((0, .10, -.30), 0, (0, 1), (-38, 0, 0), {s: [(s * .33, -.02, 1.10), (s * .32, -.10, 1.38), (s * .10, -.16, 1.66)] for s in (1, -1)}, 'susto', .0, banho=True); chuveiro((0, .40, 2.02), e=1.15)
    bu = bolha('bucha', [((0, 0, 0), (.23, .15, .075))], massa('#F9C92E', digital=1, escala=2.2), .012, 3, mao=.016); Z = raiozinho((0, 0, 0), .62, mira=(0, -1)); r2 = Raio([(-.12, .04, .20), (-.30, .04, .24), (-.52, .04, .12)], .030, 2, (0, -.1, 1.8), 13, passo=.13, pai=Z['raiz']); r3 = Raio([(.22, .04, .20), (.42, .04, .26), (.66, .04, .14)], .030, 2, None, sem=(11, 4, 6), passo=.13, pai=Z['raiz']); A = [fio((x, .36, 1.98), (x * 1.9, .20, 1.50), .012, abre=1.5) for x in (-.10, .10)]
    C = Cam((0, (.0, -2.55, 2.62), (0, .16, 1.56), 58, (0, 0, 1.6)))
    def pose(t):
        C(t); [corre(v, t + i / 12) for i, v in enumerate(A)]; k = cai(t, .06, .26); Z['raiz'].location = (.02, .06, 2.00 - .30 * k + .015 * SEN(t * 12)); Z['raiz'].rotation_euler = (R(-28), R(8 * SEN(t * 14)), 0); r2(t, t > .1); r3(t + .1, t > .16); h = cai(t, .20, .22); bu.location = (0, -.05, 1.44 - .02 * h); bu.rotation_euler = (R(18), R(3 * SEN(t * 40)), 0)
        T['raiz'].location = (forca(t, 74, .009), .10, -.30 - .10 * h); rosto(T, .1 * SEN(t * 9), .95, 0 if t < .7 else pisca(t, (.86,), 0)); susto_sobr(T, 1); cab(T, -38 + 8 * h, 0, 3 * SEN(t * 30))
    return pose


# ---------- 03: o poste do lado ----------
def rua(ceu_='#B9B4F0'):
    limpar(); PARES.clear(); s = bpy.context.scene; tijolo('fundor', (0, 3.4, 3.6), (9, .2, 8.4), massa(ceu_, digital=.6, escala=.5, mancha=.04), .02, torto=0, cortes=2); tijolo('grama', (0, .6, -.03), (6.4, 5.4, .06), massa('#7CC75B', digital=.7, escala=.8), .02, torto=.012, cortes=10); tijolo('calc', (0, -1.35, .0), (6.4, .55, .08), massa('#D9D2C6'), .02, torto=.006, cortes=8); tijolo('asf', (0, -2.4, -.01), (6.4, 1.5, .06), massa('#6E6A80'), .02, torto=.008, cortes=8); luz(False)


def poste(loc, e=1.0):
    g = vazio('poste', loc, esc=e); M = massa('#B9B2A6', digital=.6); prato('pst', (0, 0, 1.15), .075, 2.3, M, g, r2=.055, chanfro=.01); tijolo('crz', (0, 0, 2.10), (.80, .09, .09), massa('#8A5A3A'), .016, pai=g); [prato('iso', (x, 0, 2.19), .040, .10, massa('#3E8E7E', digital=0, brilho=.8), g, chanfro=.014) for x in (-.32, 0, .32)]; prato('trf', (.0, -.15, 1.78), .13, .30, massa('#8E99A8', digital=.2, brilho=.6), g, chanfro=.03); return g


def fio_rua(a, b, barriga=.16, r=.016, m=None): a, b = Vector(a), Vector(b); return rolinho('fior', [tuple(a.lerp(b, k / 8) - Vector((0, 0, barriga * 4 * (k / 8) * (1 - k / 8)))) for k in range(9)], r, m or massa('#2A2431', digital=0))
def no_fio(a, b, k, barriga=.16): a, b = Vector(a), Vector(b); return a.lerp(b, k) - Vector((0, 0, barriga * 4 * k * (1 - k)))


def nuvem_brava(loc, e=1.0):
    g = vazio('nuvb', loc, esc=e); M = massa('#6D6A94', digital=.4); bolha('nb', [((0, 0, 0), (.62, .26, .20)), ((-.30, 0, .13), .22), ((.02, 0, .22), .28), ((.34, 0, .12), .21)], M, .03, 5, g); return g


@cena('03', 2.55)
def c03():
    """A casa tem cara: respira aliviada porque o raio caiu no poste… e aí o azul entra pelo fio."""
    rua(); g = vazio('casa', (-.47, .6, 0)); PA = massa('#FF9E6E'); tijolo('cs', (0, 0, .62), (1.40, 1.0, 1.24), PA, .05, pai=g, torto=.012); T_ = massa('#C8543A')
    for i in range(5): [tijolo('tl', (s * (.15 + .165 * i), -.02, 1.80 - .115 * i), (.24, 1.24, .055), T_, .02, (0, s * 35, 0), g, torto=.006, semente=i) for s in (1, -1)]
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new(c) for c in ((-.70, -.49, 1.22), (.70, -.49, 1.22), (0, -.49, 1.74))]); me = bpy.data.meshes.new('oit'); bm.to_mesh(me); bm.free(); from massinha import _obj; _obj('oit', me, PA, g)
    O_ = [olho('ocs%d' % s, (s * .30, -.50, .86), .165, g, (0, 0), iris='#3B2418', pupila=.5) for s in (1, -1)]; Pp = [palpebra('pcs%d' % s, (s * .30, -.50, .86), (.165, .14, .187), PA, g, .3) for s in (1, -1)]; PARES.extend(zip(O_, Pp)); [tijolo('jan', (s * .30, -.50, .64), (.44, .10, .05), massa('#FFF6E4'), .014, pai=g) for s in (1, -1)]
    porta = tijolo('porta', (0, -.51, .27), (.36, .06, .50), massa('#2D7FC1'), .06, pai=g); boc = bolha('bocc', [((0, -.49, .26), (.15, .08, .19))], massa('#3A1114', digital=0), .012, 3, g, mao=0); bola('mac', (.11, -.555, .27), .024, inox(), g)
    poste((.78, .55, 0), 1.0); A, Bf = (.46, .55, 2.24), (.02, .10, 1.40); fio_rua(A, Bf); fio_rua((1.10, .55, 2.24), (3.0, .8, 2.5)); nuvem_brava((.42, 1.2, 3.30), 1.0); r1 = Raio([(.62, .75, 3.20), (.92, .60, 2.85), (.64, .50, 2.52), (.78, .45, 2.18)], .060, 3, (.75, -.3, 2.4), 60)
    Z = raiozinho(A, .55, mira=(-.6, 0)); lj = [luz_raio((-.47 + s * .26, -.35, .85), 0, .1) for s in (1, -1)]; po = poeira([(-.60, -.05), (-.34, -.05)]); C = Cam((0, (-.02, -7.4, 1.65), (-.02, .4, 1.62), 63, (0, .1, 1.2)))
    def pose(t):
        C(t); r1(t, .10 <= t < .52, (t - .10) / .10); al = vai(t, .55, .72, 0, 1) * (1 - vai(t, 1.28, 1.36, 0, 1)); k = vai(t, .72, 1.34, 0, 1); q = no_fio(A, Bf, k); Z['raiz'].location = (q.x, q.y - .06, q.z + .10 + .02 * SEN(t * 30)); esconde(Z, not .60 < t < 1.36); Z['raiz'].rotation_euler = (0, R(-14), 0)
        su = t > 1.36; [mirar(e, .7 * (t < .55), .7 * (t < .55) if t < .55 else 0) for e in O_]; [piscar(p, 0 if t < .55 or su else .62 * al) for p in Pp]; boc.hide_render = .55 <= t <= 1.36; porta.hide_render = not boc.hide_render; sobe_po(po, t, .66, 1.1, .30, .55); tr = forca(t, 80, .02) * su; g.location.x = -.47 + tr; w = .05 * SEN(max(0, t - .55) * 9) * al; g.scale = (.86 * (1 + w), .86, .86 * (1 - w))
        for l in lj: l.data.energy = 9 * su * (.6 + .4 * (int(t * 12) % 2))
    return pose


# ---------- 04 e 05: uma em cada seis ----------
def vela(loc, e=1.0, hexa='#FFF6E4', pai=None):
    g = vazio('vela', loc, pai, esc=e); prato('vlb', (0, 0, .02), .10, .04, massa('#E9B93A', digital=0, brilho=.7), g, chanfro=.014); prato('vlc', (0, 0, .20), .052, .34, massa(hexa, digital=.4, brilho=.5), g, chanfro=.016); rolinho('vlp', [(0, 0, .36), (0, 0, .385), (.003, 0, .40)], .006, massa('#2A2431', digital=0), g)
    f = vazio('chama', (0, 0, .39), g); bolha('ch', [((0, 0, .045), (.034, .030, .046)), ((0, 0, .085), (0, 0, .125), .020, .005)], emissao('#FF9A2E', 1.6), .006, 3, f, mao=0); bolha('ch2', [((0, -.022, .038), (.018, .014, .028))], emissao('#FFF3C4', 2.0), .005, 2, f, mao=0); return g, f


def _velas(perto):
    dentro_de_casa(cor_='#8C86D6', piso=False); tijolo('mesa', (0, .2, -.44), (4.4, 2.4, 1.6), massa('#C98A55', digital=.5), .03, torto=.004); area((0, -2.6, 2.4), (0, .2, .8), 1.4, 26, '#ffd9a0')
    ca = corte((.0, .62, .36), L=.92, H=.86, P=.62, hexa='#F47C6C', dentro='#FFE2B0'); V = [vela((0, .56, .46), 1.12)] + [vela((x, y, .36), .74) for x, y in ((-.70, .12), (-.40, -.16), (0, -.30), (.40, -.16), (.70, .12))]; lz = luz_raio((0, .30, 1.0), 0, .15); lz.data.color = (1, .72, .35)
    C = Cam((0, (0, -4.9, 1.95), (0, .2, .92), 64, (0, 0, .7))) if not perto else Cam((0, (0, -3.5, 1.10), (0, .5, .90), 84, (0, .5, .8)))
    return V, C, lz, ca


@cena('04', 4.45)
def c04():
    V, C, lz, _ = _velas(False); ordem = [1, 2, 3, 4, 5, 0]
    def pose(t):
        C(t)
        for i, k in enumerate(ordem): g, f = V[k]; q = cai(t, .08 + .20 * i, .20); f.scale = (max(.001, q),) * 2 + (max(.001, q * (1 + .14 * SEN(t * 26 + k * 2))),); esconde(f, q <= 0); f.rotation_euler = (0, R(5 * SEN(t * 13 + k)), 0); g.scale = (1.12 if k == 0 else .74,) * 3
        lz.data.energy = 6 * (t > 1.1)
    return pose


@cena('05', 6.05)
def c05():
    V, C, lz, _ = _velas(True)
    def pose(t):
        C(t)
        for k, (g, f) in enumerate(V): q = 1 if k == 0 else 1 - vai(t, .05 + .05 * k, .22 + .05 * k, 0, 1); f.scale = (max(.001, q * (1.25 if k == 0 else 1)),) * 2 + (max(.001, q * (1.25 if k == 0 else 1) * (1 + .16 * SEN(t * 26 + k * 2))),); esconde(f, q <= .02); f.rotation_euler = (0, R(6 * SEN(t * 13 + k)), 0)
        lz.data.energy = 6 + 5 * vai(t, .1, .4, 0, 1) + 1.2 * SEN(t * 26)
    return pose


# ---------- 06 e 07: a casa cortada ao meio, a carona no fio e no cano ----------
def casa_aberta():
    """Casa de boneca de 2 andares, cortada na frente. Quartos: banheiro em cima à direita."""
    g = vazio('casab', (.34, .5, 0)); L, H, P = .96, 1.22, .95; W_ = massa('#FF9E6E'); CH = massa('#C98A55')
    for i, (x, z, c) in enumerate(((-1, 0, '#FFE2A0'), (1, 0, '#BFE6C0'), (-1, 1, '#F7C4D6'), (1, 1, '#A8E0EA'))):
        cx, cz = x * L / 2, .10 + z * (H + .08); tijolo('fd', (cx, P / 2, cz + H / 2), (L, .06, H), massa(c, digital=.5), .01, pai=g, torto=.004); tijolo('ps', (cx, 0, cz - .03), (L, P, .07), CH, .01, pai=g, torto=.003)
        if x == 1 and z == 1: [tijolo('azb', (cx - .405 + .135 * a, P / 2 - .035, cz + .07 + .14 * b), (.128, .02, .132), massa('#F7FBFA', digital=0, brilho=.7), .006, pai=g, torto=0, cortes=0) for a in range(7) for b in range(4)]
    for x in (-L, 0, L): tijolo('pr', (x, 0, .06 + H + .04), (.075, P, 2 * H + .16), W_, .012, pai=g, torto=.004)
    tijolo('ft', (0, 0, 2 * H + .19), (2 * L + .16, P + .06, .08), W_, .014, pai=g); T_ = massa('#C8543A')
    for i in range(6): [tijolo('tl', (s * (.12 + .20 * i), -.02, 2 * H + .86 - .115 * i), (.27, P + .20, .06), T_, .02, (0, s * 30, 0), g, torto=.006, semente=i) for s in (1, -1)]
    # móveis: sofá e tevê, fogão, cama
    SO = massa('#2D7FC1'); bolha('sofa', [((-.68, .16, .24), (-.28, .16, .24), .13, .13), ((-.68, .30, .42), (-.28, .30, .42), .10, .10)], SO, .016, 5, g); [bolha('brs', [((x, .0, .33), (x, .22, .36), .07, .07)], SO, .014, 4, g) for x in (-.76, -.20)]
    tijolo('fog', (.70, .24, .36), (.34, .34, .50), massa('#F4F7FA', digital=0, brilho=.7), .03, pai=g); prato('pan', (.70, .22, .68), .11, .12, massa('#D8343B', digital=0, brilho=.7), g, chanfro=.02); tijolo('gel', (.28, .26, .52), (.34, .32, .84), massa('#F6A9BC', digital=0, brilho=.6), .05, pai=g)
    z2 = .10 + H + .08; tijolo('cam', (-.48, .12, z2 + .14), (.78, .56, .18), massa('#A9623F'), .03, pai=g); bolha('colc', [((-.48, .10, z2 + .27), (.37, .26, .07))], massa('#F4B92E'), .016, 5, g); bolha('trav', [((-.76, .12, z2 + .36), (.10, .17, .06))], massa('#FFFFFF', digital=0), .014, 4, g)
    for o in g.children:
        if o.name.startswith(('ps', 'pr', 'ft', 'tl')): o.visible_shadow = False
    for x in (-1, 1):
        for z in (.75, z2 + .75): q = luz_raio((.34 + x * L / 2, .10, z), 5, .3); q.data.color = (1, .90, .74)
    return g, z2


FIO_A, FIO_B = (-1.28, .45, 2.62), (-.86, .20, 2.38)
@cena('06', 7.35)
def c06():
    """O raio cai no poste, vira personagem e escorrega pelo fio de mala na mão."""
    rua('#C9C2F5'); g, z2 = casa_aberta(); poste((-1.16, .62, 0), 1.18); fio_rua((-.82, .60, 2.58), (-.60, .10, 2.42), .05, .020); nuvem_brava((-.80, 1.0, 4.10), 1.0)
    T = cara((.84, .55, z2 + .02), 0, (0, .2), (0, 0, 0), CIMA, 'rindo', .9, banho=True); T['raiz'].scale = (.56,) * 3; T['raiz'].location = (.82, .46, z2 + .01); chuveiro((.82, .56, z2 + 1.08), e=.58); A = [fio((.82 + x, .54, z2 + 1.05), (.82 + x * 1.6, .50, z2 + .90), .008, abre=1.5) for x in (-.05, 0, .05)]
    # caminho de luz: corre o fio e a parede
    cam_ = [(-.82, .10, 2.58), (-.72, .04, 2.48), (-.60, -.02, 2.42), (-.15, -.04, 2.45), (.34, -.04, 2.46), (.72, -.04, 2.52)]
    M_ = massa('#3A3347', digital=0); rolinho('eletr', [(x, y + .04, z) for x, y, z in cam_[2:]], .022, M_); r1 = Raio([(-.85, .75, 3.92), (-.98, .5, 3.45), (-.66, .3, 3.10), (-.82, .25, 2.68)], .075, 3, (-.9, -.6, 2.9), 50)
    Z = raiozinho((0, 0, 0), .78, mira=(.8, -.1)); mala = vazio('mala', (.25, -.04, -.12), Z['raiz']); tijolo('mlc', (0, 0, 0), (.20, .08, .15), massa('#8A4B32', digital=0, brilho=.5), .022, pai=mala, torto=0); rolinho('mla', [(-.04, 0, .075), (0, 0, .115), (.04, 0, .075)], .010, massa('#F4B92E', digital=0), mala)
    lz = luz_raio((0, 0, 0), 0, .1); C = Cam((0, (.0, -9.6, 2.25), (.0, .3, 2.06), 65, (0, .1, 1.8)))
    def pose(t):
        C(t); r1(t, .08 <= t < .50, (t - .08) / .12); k = vai(t, .52, 1.62, 0, 1); n = len(cam_) - 1; i = min(n - 1, int(k * n)); q = Vector(cam_[i]).lerp(Vector(cam_[i + 1]), k * n - i); Z['raiz'].location = (q.x, q.y - .14, q.z + .06 + .03 * abs(SEN(t * 22))); esconde(Z, t < .50); Z['raiz'].rotation_euler = (0, R(12 + 8 * SEN(t * 18)), 0); mala.rotation_euler = (0, R(-24 * SEN(t * 18)), 0); lz.location = (q.x, q.y - .35, q.z); lz.data.energy = 7 * (t >= .50)
        [corre(v, t + j / 12) for j, v in enumerate(A)]; esfrega(T, t, 1, 18); cab(T, 0, 9 * SEN(t * 8), 0); fala(T, 'rindo' if int(t * 5) % 2 else 'feliz')
    return pose


@cena('07', 9.15)
def c07():
    """Dentro da parede: um sobe pelo fio, outro pelo cano, e os dois miram o chuveiro."""
    limpar(); PARES.clear(); luz(False); tijolo('par', (0, 1.6, 1.9), (5.4, .2, 4.4), massa('#C8654A', digital=.6), .02, torto=.01, cortes=10); rd = random.Random(4)
    for j in range(17):
        for i in range(-1, 6): tijolo('tjp', (-1.36 + i * .56 + (j % 2) * .28, 1.47, .16 + j * .215), (.535, .10, .195), massa(('#D8734F', '#C8604A', '#E08A5E')[(i * 2 + j) % 3], digital=.6), .02, torto=.006, semente=i + j, cortes=2)
    PV = massa('#F4F7FA', digital=0, brilho=.7); FI = massa('#D8343B', digital=0, brilho=.6); X1, X2 = -.46, .46; cano = [(X2, 1.18, 0), (X2, 1.18, 1.2), (X2, 1.18, 2.3), (X2 - .10, 1.12, 2.62), (.10, 1.05, 2.70)]; fi_ = [(X1, 1.26, 0), (X1 + .03, 1.26, .8), (X1 - .03, 1.26, 1.6), (X1, 1.26, 2.36), (X1 + .12, 1.18, 2.74), (-.08, 1.05, 2.84)]
    rolinho('cano', cano, .085, PV); [prato('luva', (X2, 1.18, z), .105, .14, PV, chanfro=.02) for z in (.7, 1.7)]; rolinho('fio', fi_, .034, FI); [tijolo('grampo', (X1, 1.22, z), (.13, .10, .05), massa('#8E99A8', digital=0), .012) for z in (.55, 1.25, 1.95)]; chuveiro((0, .86, 2.52), e=1.25)
    Z1, Z2 = raiozinho((0, 0, 0), .95, mira=(.5, .8)), raiozinho((0, 0, 0), .95, mira=(-.5, .8)); l1, l2 = luz_raio((0, 0, 0), 0, .1), luz_raio((0, 0, 0), 0, .1); inch = bola('inch', (0, 0, 0), (.15, .13, .17), PV); A = [fio((x, .86, 2.48), (x * 1.5, .80, .2), .016, abre=1.3) for x in (-.09, -.03, .04, .09)]; C = Cam((0, (0, -4.7, 1.75), (0, 1.0, 1.90), 70, (0, 1.0, 1.7)))
    def pose(t):
        C(t); [corre(v, t + i / 12) for i, v in enumerate(A)]; k = vai(t, .0, .95, 0, 1); z = .75 + 1.42 * k; j = .03 * SEN(t * 34)
        Z1['raiz'].location = (X1 - .02 + j, .98, z); Z2['raiz'].location = (X2 + .02 - j, .92, z - .10); Z1['raiz'].rotation_euler = (0, R(8 * SEN(t * 20)), 0); Z2['raiz'].rotation_euler = (0, R(-8 * SEN(t * 20)), 0); inch.location = (X2, 1.16, z - .10); l1.location, l2.location = (X1, .70, z), (X2, .70, z - .1); l1.data.energy = l2.data.energy = 5 + 3 * (int(t * 12) % 2)
        f = vai(t, .92, 1.05, 0, 1); [mirar(e, .9 * f * s, .6) for Q, s in ((Z1, 1), (Z2, -1)) for e in Q['olhos']]
    return pose


# ---------- 08: banho embaixo de um fio ----------
@cena('08', 10.45)
def c08():
    banheiro(); T = cara((-.02, .22, .02), 0, (0, 0), (0, 0, 0), {1: [(.32, -.05, .90), (.36, -.16, 1.10), (.42, -.22, 1.36)], -1: [(-.32, -.05, .84), (-.38, -.20, .90), (-.52, -.24, .98)]}, 'reta', .10, banho=True); g = chuveiro((0, .40, 2.14), e=1.30); A = agua(4); F = [particulas(9, emissao('#FFE27A', 2.2), .012, ((-1, 1), (-1, 0), (-.2, 1)), s) for s in (3, 8)]; lz = luz_raio((.08, .3, 2.7), 0, .05)
    C = Cam((0, (.10, -1.55, 2.62), (.02, .60, 2.50), 78, (.07, .62, 2.57)), (1.42, (0, -4.0, 1.42), (.03, .2, 1.80), 80, (0, .1, 1.5)))
    def pose(t):
        C(t); [corre(v, t + i / 12) for i, v in enumerate(A)]
        for q, x, a in ((F[0], .072, .22), (F[1], -.072, .86)):
            for o, px, py, pz, f in q: u = t - a - f * .18; o.hide_render = not 0 < u < .30; o.location = (x + px * .95 * u, .62 + py * .3 * u, 2.57 + (pz * 2.0 * u - 3.2 * u * u)); tam(o, 1.4 - u * 3)
        lz.data.energy = 9 * (.22 < t < .40 or .86 < t < 1.02); s = vai(t, 1.95, 2.15, 0, 1); T['bracos'][1].rotation_euler = (0, R(5 * SEN(t * 9)), 0); cab(T, -10 * vai(t, 1.5, 1.6, 1, 0) + 4 * s, 9 * s, 0); rosto(T, 0, .8 * (1 - vai(t, 1.75, 1.85, 0, 1)), pisca(t, (2.0, 2.22), .14)); fala(T, 'reta' if t < 2.0 else 'feliz'); susto_sobr(T, s); T['raiz'].location.z = .02 + pulo(t, 1.95, .24, .03)
    return pose


# ---------- 09: meia hora ----------
@cena('09', 13.55)
def c09():
    """Meia volta do ponteiro; ele de toalha com o patinho, e o raio do lado de fora do vidro, morrendo de tédio."""
    dentro_de_casa(janela=(-.72, 2.10), cor_='#FFE2A0'); rel, ph, pm, Q = relogio_parede((.44, 1.40, 2.10), .86); PO = massa('#2D7FC1', digital=.6); bolha('polt', [((-.42, .50, .34), (.42, .50, .34), .22, .22), ((-.38, .86, .74), (.38, .86, .74), .20, .20), ((-.34, .86, 1.02), (.34, .86, 1.02), .16, .16)], PO, .022, 6); [bolha('polb', [((s * .60, .18, .52), (s * .60, .74, .56), .135, .135), ((s * .60, .22, .26), (s * .60, .70, .26), .13, .13)], PO, .02, 5) for s in (1, -1)]
    T = cara((0, .46, -.06), 0, (0, .5), (-4, 0, 0), {s: [(s * .31, -.08, .84), (s * .30, -.24, .80), (s * .09, -.33, .88)] for s in (1, -1)}, 'reta', .18, banho=True); toalha_corpo(T['raiz'], '#F2668B'); [setattr(o, 'rotation_euler', (R(-78), 0, R(s * 9))) for s, o in T['pernas'].items()]
    pt = patinho((0, -.40, .86), 1.75, T['raiz']); Z = raiozinho((-.72, 1.75, 2.05), .95, mira=(.4, -.6)); P_ = particulas(40, massa('#9ADAFF', digital=0, brilho=.7), .014, ((-1.4, 0), (1.9, 2.3), (1.4, 1.5)), 5); [setattr(q[0], 'scale', tuple(a * b for a, b in zip(q[0].scale, (.7, .7, 3.4)))) for q in P_]; ph.rotation_euler = (0, R(60), 0); lz = luz_raio((-.72, 1.7, 2.1), 5, .1)
    C = Cam((0, (0, -5.4, 1.42), (0, .4, 1.38), 66, (0, .1, 1.2)))
    def pose(t):
        C(t); k = vai(t, .15, 1.55, 0, 1); pm.rotation_euler = (0, R(180 * k), 0); [setattr(o, 'hide_render', i >= 6 or k * 6 < i + .5) for i, o in enumerate(Q)]; rel.scale = (.86 * (1 + .03 * (int(t * 12) % 3 == 0) * (k < 1)),) * 3; [setattr(o, 'hide_render', t > 1.45) for o, *_ in P_]; t < 1.45 and chuva(P_, t, 4.5, -.12, 1.3)
        cab(T, -4, 0, 0) if t < 1.6 else cab(T, 2, 6, 0); rosto(T, .55 if t < .6 else -.7 if t < 1.15 else 0, .8 if t < 1.15 else 0, pisca(t, (.6, 1.15), .22)); fala(T, 'reta' if t < 1.5 else 'feliz'); [setattr(o, 'rotation_euler', (R(-78), 0, R(s * (9 + 6 * SEN(t * 7 + s))))) for s, o in T['pernas'].items()]; pt.rotation_euler = (0, 0, R(10 * SEN(t * 6)))
        w = vai(t, 1.35, 1.75, 0, 1); Z['raiz'].location = (-.72 + .02 * SEN(t * 6), 1.75, 2.05 - .75 * w); [piscar(p, .30 + .35 * k) for p in Z['palp']]; [mirar(e, .4, -.7) for e in Z['olhos']]; Z['raiz'].rotation_euler = (0, R(16 * k), 0); lz.data.energy = 5 * (1 - w)
    return pose


# ---------- 10: sai correndo ou enxágua? ----------
@cena('10', 15.95)
def c10a():
    """Foge pelo corredor de toalha, espuma voando."""
    dentro_de_casa(cor_='#A8E0EA'); T = cara((0, .30, .02), -52, (-.6, .1), (0, 0, 0), {s: [(s * .30, -.12, .90), (s * .34, -.28, .98), (s * .26, -.34, 1.16)] for s in (1, -1)}, 'susto', .0, banho=True); toalha_corpo(T['raiz'], '#F2668B'); ESP = massa('#FFFFFF', digital=0, brilho=.7); P_ = particulas(22, ESP, .045, ((0, 1), (-.1, .5), (.1, 1.5)), 7); pg = [bolha('poca', [((0, 0, 0), (.17, .12, .012))], liso('#BDEBFF', .06, coat=1), .012, 3, loc=(1.3 - .34 * i, .15 + .12 * (i % 2), .03), mao=0) for i in range(7)]; po = poeira([(0, .2), (.2, .3)]); C = Cam((0, (0, -4.9, 1.15), (0, .3, .98), 60, (0, .2, 1)))
    qd = [quadro_lua(-.70, 1.78), quadro_lua(.72, 1.86, '#D8343B', 1.0, 1)]
    def pose(t):
        C(t); x = .78 - 1.75 * t; T['raiz'].location = (x, .30, .02 + .09 * abs(SEN(t * 19))); T['raiz'].rotation_euler = (R(7), R(-9), R(-52)); [setattr(o, 'rotation_euler', (R(46 * SEN(t * 19 + (s > 0) * M.pi)), 0, 0)) for s, o in T['pernas'].items()]; [setattr(o, 'rotation_euler', (R(26 * SEN(t * 19 + (s < 0) * M.pi)), 0, 0)) for s, o in T['bracos'].items()]; susto_sobr(T, 1); cab(T, -4, 0, 24 + 10 * SEN(t * 9))
        for o, a, y, z, f in P_: u = t - a * .8; X_ = .78 - 1.75 * a * .8; o.hide_render = not (0 < u < .8); o.location = (X_ + .25 + .5 * u, y, max(.05, z + .5 * u - 3.4 * u * u))
        for i, o in enumerate(pg): o.hide_render = x > 1.3 - .34 * i - .1
        sobe_po(po, t % .33, 0, 1.0, .05, .33); [setattr(o, 'location', (o.location.x + x + .35, o.location.y, o.location.z)) for o, *_ in po]
    return pose


@cena('10b', 16.98)
def c10b():
    """Enxágua no modo acelerado, de olho no chuveiro."""
    banheiro(); T = cara((-.02, .22, .02), 0, (0, 1), (-6, 0, 0), CIMA, 'reta', .5, banho=True); chuveiro((0, .40, 2.14), e=1.30); A = agua(6, r=.018); G = particulas(26, liso('#BDEBFF', .06, coat=1), .020, ((-1, 1), (-1, 0), (0, 1)), 9); C = Cam((0, (0, -4.0, 1.42), (.03, .2, 1.80), 80, (0, .1, 1.5)))
    def pose(t):
        C(t); [corre(v, t * 1.7 + i / 12) for i, v in enumerate(A)]; esfrega(T, t, 1, 44); T['raiz'].rotation_euler = (0, 0, R(26 * SEN(t * 15))); cab(T, -8, 8 * SEN(t * 30), 0); rosto(T, 0, .9, (.75, .1)); fala(T, 'reta')
        for o, x, y, z, f in G: u = (f + t * 2.4) % 1; o.location = (x * (.22 + .55 * u), .1 + y * .3, 1.66 + z * .25 + .35 * u - .95 * u * u); tam(o, 1 - .5 * u)
    return pose


@cena('11', 18.0)
def c11(): return _box(duracao('11'))
