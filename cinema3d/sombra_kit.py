"""Peças novas do 2º vídeo do Fulano ("E se a sua sombra…", projetos/es003): a sombra chapada que se mexe sozinha, muro, quintal, quermesse, frango, ursos, bicicleta, pudim."""
from pastel_cenas import *
from sombra_plano import DUR

ROXO = '#5a3d5c'; PAR = .195      # cor e profundidade da sombra no muro
CENAS = {}
def cena(nome, zoom=(1.0, 1.04)):
    def d(f): CENAS[nome] = (f, DUR[nome], zoom); return f
    return d
def n0(h, s=None): return cel0(h, s, .16, False)      # não recebe a sombra dos outros: a única sombra que aparece é a da história
def quadra(x, z, H, y=-1.2, d=5.0, dx=0, dz=.08): return camera((x + dx, y - d, z + dz), (x, y, z), 35 * d / H)      # H = altura que cabe na tela, no plano y
def agrupa(f, *a, **k): velho = set(bpy.data.objects); f(*a, **k); n = nada((0, 0, 0)); [setattr(o, 'parent', n) for o in list(bpy.data.objects) if o not in velho and o != n and o.parent is None]; return n
def fala(t, a, b): return a < t < b and int(t * FPS / 2) % 2 == 0


def chapado(n, hexa=ROXO):
    M = aceso(hexa)
    for o in [n] + list(n.children_recursive):
        if o.type in ('MESH', 'CURVE'):
            for i in range(len(o.data.materials)): o.data.materials[i] = M


class Sombra:
    """Um boneco inteiro achatado no muro, de uma cor só. Vira, tomba e dobra como um ator normal."""
    def __init__(s, faz=heroi_, e=1.06, y=PAR, hexa=ROXO, **base): s.a = Ator(faz, **{'humor': 'seco', **base}); s.pai = nada((0, y, 0)); s.a.no.parent = s.pai; s.e = e; s.y = y; s.h = hexa; s.feito = set()
    def pose(s, x, z=.02, vira=0, esc=1.0, **k):
        s.pai.location = (x, s.y, z); s.pai.scale = (s.e * esc, .016, s.e * esc); n, c = s.a.pose((0, 0, 0), vira, **k)
        if n.name not in s.feito: chapado(n, s.h); s.feito.add(n.name)
        return n


class Liga:
    """A faixa no chão que liga o pé dele ao pé da sombra."""
    def __init__(s, hexa=ROXO, z=.002): bm = bmesh.new(); V = [bm.verts.new(p) for p in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))]; bm.faces.new(V); s.m = bpy.data.meshes.new('chao'); bm.to_mesh(s.m); s.m.materials.append(aceso(hexa)); s.o = bpy.data.objects.new('chao', s.m); bpy.context.scene.collection.objects.link(s.o); s.v = None; s.n = 0; s.z = z
    def vai(s, x, y, xs, w0=.15, w1=.14, ys=.205):
        P = [(x - w0, y, s.z), (x + w0, y, s.z), (xs + w1, ys, s.z), (xs - w1, ys, s.z)]; P = [tuple(round(a, 3) for a in p) for p in P]
        if P != s.v: [setattr(v, 'co', p) for v, p in zip(s.m.vertices, P)]; s.m.update(); s.n += 1; s.o['q'] = s.n; s.v = P


def risco(pts, r=.014, hexa=ROXO, pai=None): return contorno_fio(pts, r, aceso(hexa), pai, False)
def raios(c, r0, r1, angs, r=.014, y=PAR, hexa=ROXO): n = nada((c[0], y, c[1])); [risco([(r0 * math.cos(R(a)), 0, r0 * math.sin(R(a))), (r1 * math.cos(R(a)), 0, r1 * math.sin(R(a)))], r, hexa, n) for a in angs]; return n
def estrelinha(mat, e=.075, pai=None, traco=0): n = nada((0, 0, -9), (0, 0, 0), pai); chapa([(e * (1 if i % 2 == 0 else .44) * math.sin(math.pi * i / 5), e * (1 if i % 2 == 0 else .44) * math.cos(math.pi * i / 5)) for i in range(10)], .012, mat, traco, n, canto=0); return n


# ---------- poses ----------
CABECA = dict(maoE=(-.275, -.10, 1.43), maoD=(.275, -.10, 1.43), poseE='aberta', poseD='aberta', eixoE=((.42, 0, .9), (.9, -.3, -.42)), eixoD=((-.42, 0, .9), (-.9, -.3, -.42)), poloE=(-1, .1, .1), poloD=(1, .1, .1))      # mãos na cabeça
FESTA = dict(maoE=(-.34, -.10, 1.46), poseE='punho', maoD=(.34, -.10, 1.46), poseD='punho')
def corre(f, passada=.25, alto=.17): k, z = anda(f, True, passada, alto); k['maoE'] = (-.24, k['maoE'][1] * 1.0 - .10, .86 + .16 * (k['maoE'][1] < 0)); k['maoD'] = (.24, k['maoD'][1] * 1.0 - .10, .86 + .16 * (k['maoD'][1] < 0)); [k.pop(q, None) for q in ('cotE', 'cotD')]; return dict(k, poseE='punho', poseD='punho'), z


# ---------- cenários ----------
def ceu_(c='#4a9ad6'): caixa((0, 16, 8), (90, .1, 50), n0(c, c), 0, 0); ceu(c, c, 1.0)
def casinhas(L, y=5.2, tel='#8f3b2e', jan='#3f7ea6'):
    for x, h, c1 in L: caixa((x, y, h / 2), (1.9, 1, h), cr0(c1), TR * 1.4, .02); caixa((x, y - .1, h + .05), (2.05, 1.2, .10), cr0(tel, '#6b2c34'), TR * 1.3, .02); [caixa((x + q, y - .52, h - .62), (.42, .05, .46), aceso(jan), TR * 1.1, .01) for q in (-.42, .42)]


def muro(c='#f0b948', s_='#c98a3a', alt=2.45, faixa='#c8623a', chao='#b9a58f', L=9, casas=((-1.9, 4.1, '#c65b45'), (.3, 4.7, '#3b8c84'), (2.4, 4.2, '#5b7fb0')), varal=True, lajota=True):
    """Calçada com um muro liso no fundo: é a tela onde a sombra atua."""
    caixa((0, 4, -.06), (40, 22, .1), n0(chao, '#8f7f98'), 0, 0)
    if lajota: [caixa((i * .7, -1, -.008), (.014, 6, .003), aceso('#9d8b80'), 0, 0) for i in range(-int(L / 1.4), int(L / 1.4) + 1)]
    ceu_(); casinhas(casas); caixa((0, .30, alt / 2), (L, .16, alt), aceso(c), 0, 0); caixa((0, .26, alt + .06), (L + .2, .36, .14), n0('#8f3b2e', '#6b2c34'), TR, .02); caixa((0, .219, .12), (L, .006, .24), aceso(faixa), 0, 0)
    contorno_fio([(-L / 2, .214, .245), (L / 2, .214, .245)], .006, tinta(), None, False)
    if varal: bandeirinhas(0, [((-L / 3, .02, alt + .52), (L / 3, .02, alt + .42), .16, round(L * 1.9))])


def quintal():
    muro('#7fb59a', '#4f8a7c', 2.1, '#5f9c88', '#8fae5a', casas=((-1.7, 3.9, '#d98f3f'), (.6, 4.5, '#c65b45'), (2.6, 4.0, '#3b8c84')), varal=False, lajota=False); rd = random.Random(2)
    for i in range(26): x, y = rd.uniform(-2, 2), rd.uniform(-2.4, .1); chapa([(-.03, 0), (.0, .10), (.03, 0)], .006, n0('#5f8a3a'), 0, None, (x, y, -.01), canto=0)
    contorno_fio([(-3, .02, 2.28), (0, .02, 2.18), (3, .02, 2.28)], .010, tinta(), None, False)
    for x, c_, w, h in ((-1.05, '#fbf0dc', .20, .46), (-.45, '#c8312f', .17, .36), (.98, '#2f6db0', .22, .44)): chapa([(-w, 0), (w, 0), (w * .94, -h), (-w * .94, -h)], .012, n0(c_), TR, None, (x, .0, 2.20), (0, 2, 0), canto=.004); [caixa((x + q, -.01, 2.215), (.022, .03, .07), n0('#e0a02f'), TR * .6, .004) for q in (-w * .7, w * .7)]
    vaso((-.98, -.05, 0), .9); vaso((1.28, -.1, 0), 1.05)


def noite_(): return '#262a5e'
def barraca(x, y, w, c1, c2='#fbf0dc', alt=2.35, lona='#f3e2c0', nome=None, prof=.9):
    """Barraca de quermesse: toldo listrado, balcão e pano de fundo liso."""
    caixa((x, y + prof, alt / 2), (w, .06, alt), n0(lona, '#c9a98f'), TR, .01)
    for s in (-1, 1): tubo([(x + s * (w / 2 - .03), y, 0), (x + s * (w / 2 - .03), y, alt)], .030, n0('#8a5a34', '#5b3a2a'), TR, n=3, seg=12)
    k = round(w / .26)
    for i in range(k): a = x - w / 2 - .06 + (w + .12) * (i + .5) / k; h = (w + .12) / k / 2; M = n0(c1 if i % 2 == 0 else c2); caixa((a, y + prof / 2 - .15, alt + .18), (2 * h, prof + .5, .05), M, TR * .8, .004, None, (14, 0, 0)); chapa([(-h, .06), (h, .06), (h, -.16), (0, -.24), (-h, -.16)], .02, M, TR, None, (a, y - .42, alt + .02), canto=.003)
    if nome: caixa((x, y - .46, alt + .32), (.13 * len(nome) + .16, .04, .28), n0('#33284a'), TR, .02); letra(nome, .20, aceso('#ffe08a'), None, (x, y - .49, alt + .32))


def quermesse(fundo=True):
    c = noite_(); caixa((0, 4, -.06), (40, 22, .1), n0('#8a5a4a', '#5f4058'), 0, 0); caixa((0, 16, 8), (90, .1, 50), n0(c, c), 0, 0); ceu(c, c, 1.0); rd = random.Random(7)
    for i in range(34): ovo((rd.uniform(-5, 5), 15, rd.uniform(3.2, 11)), rd.uniform(.02, .05), aceso('#fff3c4'), 0, seg=12)
    disco((2.1, 14.5, 8.6), .62, .02, aceso('#fff3c4'), 0, None, (90, 0, 0))
    if fundo: casinhas(((-3.0, 2.9, '#4a3f78'), (-1.0, 3.5, '#3f4a86'), (1.0, 3.0, '#57407a'), (3.0, 3.7, '#3b4a80')), 7.2, '#332a58', '#ffcf6a')
    bandeirinhas(0, [((-3, 1.2, 3.5), (3.2, 1.2, 3.3), .30, 17), ((-3, 2.6, 4.2), (3.4, 2.6, 4.4), .30, 17), ((-3, -.3, 2.95), (3.0, -.3, 3.05), .22, 17)])
    for i in range(12): x = -2.2 + .4 * i; ovo((x, .6, 3.02 - .16 * math.sin(math.pi * ((i * .4) % 1))), .042, aceso('#ffe08a'), TR * .7, seg=20)


def campo2(altura=1.95, gente_=True):
    """O campinho visto de lado: muro baixo e a torcida olhando por cima."""
    muro('#f0b948', '#c98a3a', altura, '#2f6db0', '#c07f48', casas=((-2.0, 3.7, '#d98f3f'), (.1, 4.4, '#3b8c84'), (2.2, 3.9, '#c65b45')), varal=False, lajota=False); T_ = []
    for i in range(3): caixa((0, -2.2 + .9 * i, -.008), (30, .05, .002), aceso('#e6cda6'), 0, 0) if i == 0 else None
    bandeirinhas(0, [((-3, 1.9, altura + 1.25), (3.2, 1.9, altura + 1.1), .2, 17)])
    if gente_:
        for i, x in enumerate((-1.35, -.72, -.05, .62, 1.28)): a = Ator(TORCIDA[i]); T_.append((a, x)); a.pose((x, .85, altura - 1.02), 0, humor='grito', **(PULA if i % 2 == 0 else {}))
    return T_
def pula2(T_, t, humor='grito', altura=1.95, f=7):
    for i, (a, x) in enumerate(T_): a.pose((x, .85, altura - 1.02 + .13 * abs(math.sin(t * f + i * 1.3))), 0, (0, 0, 0), humor=humor, **(PULA if i % 2 == 0 and humor in ('grito', 'feliz') else {}))


# ---------- coisas ----------
def urso(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, c='#b8773a', s='#7c4a3a', claro_='#f0cf9a'):
    n = nada(loc, rot, pai, e); M = n0(c, s); funde([('ovo', (0, 0, .15), (.125, .100, .135)), ('ovo', (0, -.01, .36), (.135, .115, .120)), ('ovo', (-.105, .01, .460), (.050, .032, .050)), ('ovo', (.105, .01, .460), (.050, .032, .050)), ('ovo', (-.145, -.05, .20), (.055, .060, .080), (0, 30, 0)), ('ovo', (.145, -.05, .20), (.055, .060, .080), (0, -30, 0)), ('ovo', (-.085, -.10, .050), (.060, .085, .055)), ('ovo', (.085, -.10, .050), (.060, .085, .055))], M, TR, .012, 5, n); K = n0(claro_)
    ovo((0, -.100, .325), (.062, .040, .046), K, TR * .6, n, seg=24); ovo((0, -.138, .342), (.020, .012, .014), tinta(), 0, n, seg=14); [ovo((q * .052, -.112, .392), (.015, .010, .018), tinta(), 0, n, seg=14) for q in (-1, 1)]; ovo((0, -.088, .15), (.075, .030, .085), K, 0, n, seg=24); return n
CU = (('#c98a4a', '#8a5640'), ('#e88aa0', '#a85a86'), ('#7fb0dc', '#4f74b0'), ('#e0b34a', '#a87a3a'), ('#9a7ac8', '#65509a'), ('#7fc08a', '#4f8a7a'), ('#d96a4a', '#9a3f4a'), ('#fbf0dc', '#b9aecb'), ('#8a6a5a', '#5b4450'))


class Frango:
    """O frango: mesma cara de paisagem do herói."""
    def __init__(s, e=1.0, touca=False, calda=False):
        s.no = nada((0, 0, 0), esc=e); s.b = nada((0, 0, 0), (0, 0, 0), s.no); B = n0('#fffaf0', '#c3b4d2'); O = n0('#f0a02f', '#b86a2a'); V = n0('#d8322f', '#8f2436')
        funde([('ovo', (0, .05, .255), (.150, .195, .145)), ('ovo', (0, .215, .345), (.060, .085, .120), (-28, 0, 0)), ('ovo', (-.055, .225, .315), (.045, .070, .095), (-30, -14, 0)), ('ovo', (.055, .225, .315), (.045, .070, .095), (-30, 14, 0)), ('cap', (0, -.055, .30), (0, -.105, .44), .100, .078)], B, TR, .011, 5, s.b)
        s.pes = []
        for q in (-1, 1): p = nada((q * .062, .03, .13), (0, 0, 0), s.no); tubo([(0, 0, 0), (0, 0, -.118)], .011, O, TR * .7, p, n=3, seg=10); [tubo([(0, 0, -.118), (d, -.062, -.124)], [.011, .008], O, TR * .7, p, n=3, seg=8) for d in (-.036, 0, .036)]; s.pes.append(p)
        s.asas = []
        for q in (-1, 1): a = nada((q * .135, -.01, .315), (0, 0, 0), s.b); funde([('ovo', (q * .012, .060, -.045), (.028, .105, .070), (24, 0, 0)), ('ovo', (q * .012, .125, -.085), (.022, .055, .036), (30, 0, 0))], B, TR, .009, 4, a); s.asas.append((a, q))
        c = s.c = nada((0, -.110, .475), (0, 0, 0), s.b); ovo((0, 0, 0), (.088, .084, .086), B, TR, c, seg=32); [ovo((0, y, z), r_, V, TR * .9, c, seg=20) for y, z, r_ in ((-.052, .084, .030), (-.008, .104, .036), (.040, .088, .030))]
        funde([('cap', (0, -.072, -.004), (0, -.150, -.014), .030, .006)], O, TR * .9, .006, 2, c); ovo((0, -.084, -.052), (.017, .015, .032), V, TR * .8, c, seg=18)
        s.olho = {}
        for nome in ('seco', 'susto', 'fecha'):
            g = nada((0, 0, 0), (0, 0, 0), c)
            for q in (-1, 1):
                h = nada((q * .047, -.0735, .026), (0, 0, q * 26), g)
                if nome == 'fecha': contorno_fio([(-.026, -.008, .003), (0, -.010, -.008), (.026, -.008, .003)], .0052, tinta(), h, False); continue
                r_ = .034 if nome == 'seco' else .042; disco((0, 0, 0), r_ + .006, .006, tinta(), 0, h, (90, 0, 0), seg=28); disco((0, -.004, 0), r_, .006, aceso('#ffffff'), 0, h, (90, 0, 0), seg=28)
                if nome == 'seco': chapa([((r_ + .007) * math.cos(R(a)), (r_ + .007) * math.sin(R(a))) for a in range(8, 173, 11)], .004, B, 0, h, (0, -.010, 0), canto=0); caixa((0, -.0125, .005), (.086, .004, .009), tinta(), 0, 0, h)
                p = nada((0, -.009, -.008 if nome == 'seco' else 0), (0, 0, 0), h); disco((0, 0, 0), .015 if nome == 'seco' else .010, .004, tinta(), 0, p, (90, 0, 0), seg=18)
            s.olho[nome] = g
        if touca: T = n0('#2f6db0', '#22497c'); funde([('ovo', (0, .010, .075), (.088, .082, .050)), ('cap', (0, .02, .100), (.055, .05, .175), .050, .026), ('cap', (.055, .05, .175), (.115, .05, .130), .026, .014)], T, TR, .008, 4, c); ovo((.125, .045, .112), .026, n0('#fbf0dc'), TR, c, seg=20)
        if calda: K = aceso('#8a4a14'); [ovo(p, r_, K, TR * .5, c, seg=18) for p, r_ in (((0, -.146, -.006), (.018, .014, .010)), ((.030, -.094, -.022), (.018, .008, .012)), ((-.034, -.090, -.030), (.014, .008, .016)), ((0, -.088, -.088), (.012, .012, .016)))]
        s.L = {q: [o for o in g.children_recursive if o.type in ('MESH', 'CURVE')] for q, g in s.olho.items()}
    def pose(s, loc, vira=0, cab=(0, 0, 0), olho='seco', asa=0, tomba=(0, 0, 0), esc=(1, 1, 1), anda_=None, some=False):
        s.no.location = loc if not some else (0, 0, -9); s.no.rotation_euler = (R(tomba[0]), R(tomba[1]), R(tomba[2] + vira)); s.b.scale = esc; s.c.rotation_euler = [R(a) for a in cab]
        for a, q in s.asas: a.rotation_euler = (0, R(-q * asa), 0)
        for i, p in enumerate(s.pes): p.rotation_euler = (R(34 * math.sin(2 * math.pi * (anda_ + .5 * i))) if anda_ is not None else 0, 0, 0)
        for q, L in s.L.items():
            for o in L: o.hide_render = q != olho


def penas(n=9, sem=1):
    rd = random.Random(sem); L = [(chapa([(0, -.055), (.022, -.01), (.014, .045), (0, .065), (-.014, .045), (-.022, -.01)], .005, n0('#fffaf0', '#c3b4d2'), TR * .6, None, (0, 0, -9), canto=0), rd.uniform(-1, 1), rd.uniform(.3, 1), rd.uniform(0, 6)) for _ in range(n)]
    def f(t, c):
        for o, a, b, w in L: o.location = (c[0] + .62 * a * (1 - math.exp(-3.5 * t)) + .05 * math.sin(4 * t + w), c[1] - .15 * b, c[2] + .75 * b * (1 - math.exp(-4 * t)) - .38 * t * t * .9) if t > 0 else (0, 0, -9); o.rotation_euler = (.4 * math.sin(3 * t + w), w + t * 3 * a, .3)
    return f


def bici(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, c='#c8312f'):
    """Bicicleta de lado (anda para +x). Devolve o nó e as rodas."""
    n = nada(loc, rot, pai, e); K = n0('#2b2a3a', '#201e30'); V = n0(c); P = n0('#c9ced9'); Rd = []
    for x in (-.40, .40):
        r_ = nada((x, 0, .245), (0, 0, 0), n); tubo([(.225 * math.cos(R(a)), 0, .225 * math.sin(R(a))) for a in range(0, 361, 15)], .022, K, TR * .8, r_, n=60, seg=10, tampa=False); [contorno_fio([(.21 * math.cos(R(a)), 0, .21 * math.sin(R(a))), (-.21 * math.cos(R(a)), 0, -.21 * math.sin(R(a)))], .005, aceso('#c9ced9'), r_, False) for a in (0, 45, 90, 135)]; Rd.append(r_)
    for a, b in (((-.40, 0, .245), (-.06, 0, .22)), ((-.40, 0, .245), (-.14, 0, .60)), ((-.14, 0, .60), (-.06, 0, .22)), ((-.06, 0, .22), (.28, 0, .62)), ((-.14, 0, .58), (.27, 0, .66)), ((.27, 0, .74), (.40, 0, .245))): tubo([a, b], .019, V, TR * .8, n, n=3, seg=12)
    tubo([(-.14, 0, .60), (-.16, 0, .70)], .014, P, TR * .7, n, n=3, seg=10); ovo((-.17, 0, .72), (.105, .060, .030), K, TR * .8, n, seg=24); tubo([(.27, 0, .74), (.25, 0, .84), (.17, 0, .88)], .015, P, TR * .7, n, n=12, seg=10); tubo([(.19, -.20, .88), (.19, .20, .88)], .015, P, TR * .7, n, n=3, seg=10); disco((-.06, -.03, .22), .055, .02, P, TR * .7, n, (90, 0, 0)); tubo([(-.06, -.05, .22), (.03, -.05, .12)], .012, P, TR * .6, n, n=3, seg=8); caixa((.05, -.08, .11), (.09, .06, .02), K, TR * .6, .004, n)
    return n, Rd


def pudim(pai=None, loc=(0, 0, 0), e=1.0, comido=0, rot=(0, 0, 0)):
    """Pudim no prato. comido = 1: só a calda e a colher."""
    n = nada(loc, rot, pai, e); disco((0, 0, 0), .15, .022, n0('#9cc7d8', '#6a8fb8'), TR, n, r2=.20); K = n0('#8a4a14', '#5f2c1c')
    if not comido: disco((0, 0, .085), .135, .14, n0('#f6cf6a', '#d09a3a'), TR, n, r2=.105); disco((0, 0, .158), .108, .012, K, TR * .8, n); [tubo([(.104 * math.cos(R(a)), .104 * math.sin(R(a)), .158), (.118 * math.cos(R(a)), .118 * math.sin(R(a)), .158 - h)], [.018, .013], K, TR * .6, n, n=5, seg=10) for a, h in ((-120, .07), (-80, .10), (-45, .05), (10, .08), (190, .06))]
    else: [ovo((x, y, .014), (a, b, .006), K, 0, n, seg=24) for x, y, a, b in ((0, 0, .105, .080), (.07, -.05, .045, .032), (-.085, .03, .034, .028))]; ovo((-.040, -.030, .030), (.030, .026, .022), n0('#f6cf6a', '#d09a3a'), TR * .6, n, seg=18)
    return n
def colher(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0): n = nada(loc, rot, pai, e); M = n0('#dfe4ee', '#8d93ad'); ovo((0, 0, 0), (.032, .012, .044), M, TR * .7, n, seg=20); tubo([(0, 0, .040), (0, .01, .20)], [.008, .011], M, TR * .7, n, n=4, seg=10); return n
def flor(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0):
    n = nada(loc, rot, pai, e); tubo([(0, 0, 0), (.01, 0, .12), (0, 0, .24)], .011, n0('#2f8f63'), TR * .7, n, n=8, seg=10); [ovo((.055 * math.cos(R(a)), -.004, .28 + .055 * math.sin(R(a))), (.040, .018, .040), n0('#e8537a', '#a82f5c'), TR * .7, n, seg=18) for a in range(0, 360, 60)]; ovo((0, -.022, .28), (.030, .016, .030), n0('#ffd23f'), TR * .6, n, seg=18); return n
GOLEIRO = gente(dict(camisa='#2f8f63', gola='#fbf0dc', punho='#fbf0dc', calca='#33415e', tenis='#1f1e29', longa=True), '#3a2430', None, lambda n, c: (bone('#e0a02f', '#a8702a')(n, c), bigodao(c)))
