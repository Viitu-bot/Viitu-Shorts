"""2ª leva de personagens para "E se o tempo parasse toda vez que você morde um pastel?" (dono 31/12: gostou da ideia, achou os 3 primeiros bonecos feios).
Uso: <python do blender> cinema3d/pastel_elenco.py <cena> <saida.png> [largura] [amostras]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cel import *  # noqa: F401,F403
from cel import _elip, _tom, PROJ


def _cabelo(partes, hexa, pai, voxel=.013, suave=5, traco=TR, sombra=None): return funde(partes, cel(hexa, sombra or escuro(hexa, (.62, .58, .74))), traco, voxel, suave, pai)


def _calota(c, hexa, z0=.045, folga=.016, frente=0.0, traco=TR, sombra=None, topo=.300):
    """Meia-esfera justa na cabeça (boné ou cabelo), com a borda subindo na testa. frente = quanto a borda sobe na frente."""
    bm = bmesh.new(); N, K = 56, 18; L = []; rx, ry, rz = .262 + folga, .258 + folga, topo - .040 + folga
    for k in range(K + 1):
        f = k / K; an = []
        for i in range(N):
            a = 2 * math.pi * i / N; fr = max(0, -math.sin(a)); e0 = math.asin(max(-1, min(1, (z0 + frente * fr ** 1.5 - .040) / rz))); e = e0 + (math.pi / 2 - e0) * f
            an.append(bm.verts.new((rx * math.cos(a) * math.cos(e), .020 + ry * math.sin(a) * math.cos(e), .040 + rz * math.sin(e))))
        L.append(an)
    for A, B in zip(L, L[1:]):
        for i in range(N): bm.faces.new((A[i], A[(i + 1) % N], B[(i + 1) % N], B[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return _fim('calota', bm, cel(hexa, sombra), traco, c, (0, 0, 0), (0, 0, 0))


from traco import _fim  # noqa: E402


# ---------- 1 · Tico: boné amarelo virado ----------
def tico(loc=(0, 0, 0), vira=0, humor='confiante', giro=(0, 0, 0), olha=0, **k):
    pele = '#c98552'; n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .66), cotE=(-.265, .03, .84), maoD=(.235, -.10, .66), cotD=(.265, .03, .84), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k)
    corpo(n, pele, dict(camisa='#ffffff', gola='#2f6bff', punho='#2f6bff', calca='#2b3a8c', barra='#ffffff', tenis='#ff4d3d', tenis2='#ffffff'), **a)
    for z in (.76, .85, .94): loft([(z, .170, .1225), (z + .034, .1745 if z > .9 else .171, .1225)], cel('#2f6bff'), 0, n, topo=False, base=False).scale = (1.012, 1.012, 1)
    c, o = cabeca(n, 1.385, pele, giro); orelhas(c, pele); r = Rosto(c, o, olha)
    cab = '#2a1a2e'
    b = [('ovo', (s * .238, .06, .015), (.040, .10, .060)) for s in (-1, 1)] + [('ovo', (s * .247, -.020 , -.004), (.022, .030, .050)) for s in (-1, 1)] + [('ovo', (0, .19, -.02), (.20, .10, .10))]; _cabelo(b, cab, c, .012, 4)
    Y, Y2 = '#ffc21a', '#e88a00'; Zb = .134; bo = _calota(c, Y, Zb, .020, 0, sombra=Y2, topo=.322)
    ab = nada((0, .02, 0), (0, 0, 40), c); funde([('ovo', (0, .345, .128), (.170, .150, .013), (-9, 0, 0)), ('ovo', (0, .250, .138), (.185, .06, .016), (-9, 0, 0))], cel(Y2, escuro(Y2), proj=False), TR, .009, 4, ab)       # aba para trás, meio de lado
    ovo((0, .02, .345), (.020, .020, .011), cel(Y, Y2), TR * .8, c, seg=24)
    r2 = Rosto(c, bo, olha); A = lambda k: [(k * .098 * math.cos(t), .176 + k * .082 * math.sin(t)) for t in (math.pi * i / 24 for i in range(25))]
    r2.forma(A(1.0), tinta('#3a2140'), .002); r2.fita(A(1.02)[::4], .0036, tinta(), .006); r2.fita(A(1.24)[::4], .0022, tinta(Y2), .005)
    e0 = math.asin((Zb - .040) / (.322 - .040 + .020)); X, Yy = .283 * math.cos(e0), .279 * math.cos(e0)
    tubo([(X * math.cos(R(w)), .020 + Yy * math.sin(R(w)), Zb + .002) for w in range(0, 361, 15)], .0062, cel(Y, Y2, proj=False), TR * .8, c, n=72, seg=10, tampa=False)
    r2.fita([(-.120, .166), (0, .164), (.120, .166)], [.010, .011, .010], cel(Y, Y2, proj=False), .008); r2.fita([(-.120, .179), (0, .177), (.120, .179)], .0026, tinta(), .010); r2.fita([(-.120, .153), (0, .151), (.120, .153)], .0026, tinta(), .010)
    for x in (.036, .056, .076): r2.forma(_elip(x, .165, .0042, .0042, 12), tinta(Y2), .013, 2)          # furinhos do ajuste
    for s in (-1, 1): r2.fita([(s * .060, .318), (s * .150, .285), (s * .208, .225), (s * .236, .160)], [.0008, .0024, .0026, .0010], tinta(Y2), .004)
    r.fita([(-.240, .112), (-.12, .104), (0, .102), (.12, .104), (.240, .112)], [.012, .015, .016, .015, .012], tinta(escuro(pele, (.76, .60, .66))), .002, n=40)
    for x, z, e, g in ((-.046, .216, 1.0, -28), (.040, .222, 1.05, 24), (-.006, .240, 1.25, -4), (-.030, .186, .95, -40), (.024, .188, 1.0, 20)): _cabelo([('ovo', (x, -.268, z), (.032 * e, .036, .042 * e), (0, g, 0))], cab, c, .009, 2, TR * .8)
    for s in (-1, 1): r2.fita([(s * .150, .300), (s * .205, .235), (s * .222, .165)], [.0008, .0028, .0008], tinta(Y2), .004)
    _expr(r, humor, pele, '#7a4524', cab, sb=-.020); return n


NO_AR = [True]       # o pastel que a pasteleira jogou para cima
FRIO = [.92]          # quanto a feira fica azul quando o tempo para (0 = cores normais)
BOLA = '#ffd95e'      # cor da bolha onde o tempo não parou


def _expr(r, humor, pele, iris, sob, cilio=False, v=-.016, du=.098, cor_bo='#e8694f', sb=0):
    H = {'confiante': dict(p=(.30, .30), i=.10, m=(.010, .002), s=(.018, .040), si=(.10, .22), b='sorriso'), 'mastiga': dict(p=(.34, .34), i=.0, m=(.014, .004), s=(.020, .034), si=(.0, .12), b='mastiga'), 'susto': dict(p=(.02, .02), i=0, m=(0, 0), s=(.062, .062), si=(.12, .12), b='o'), 'feliz': dict(p=(.14, .14), i=0, m=(0, .002), s=(.036, .036), si=(.10, .10), b='aberta'), 'tedio': dict(p=(.46, .46), i=.0, m=(.012, -.006), s=(.010, .010), si=(0, 0), b='reta')}[humor]
    for q, s in enumerate((-1, 1)):
        olho(r, s * du, v, s, pele, palp=H['p'][q], incl=H['i'], mira=H['m'], iris=iris, cilio=cilio); sobrancelha(r, s * (du + .004), v + .098 + sb + H['s'][q] * .6, s, incl=-H['si'][q] if s < 0 else -H['si'][q], mat=tinta(sob))
    nariz(r, pele); boca(r, H['b']); corado(r, cor_bo)


# ---------- 2 · Nina: dois coques e jardineira ----------
def nina(loc=(0, 0, 0), vira=0, humor='confiante', giro=(0, 0, 0), olha=0, **k):
    pele = '#8f5636'; n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .66), cotE=(-.265, .03, .84), maoD=(.235, -.10, .66), cotD=(.265, .03, .84), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k)
    corpo(n, pele, dict(camisa='#ff8fb8', gola='#ffffff', punho='#ffffff', calca='#2f7fd6', barra='#bfe0ff', tenis='#ffd23a', tenis2='#ffffff'), **a)
    J = cel('#2f7fd6'); loft([(.640, .184, .133), (.70, .180, .131), (.76, .171, .126), (.84, .170, .124), (.865, .171, .125)], J, TR * .8, n, base=False, topo=False)      # jardineira
    chapa([(-.098, .84), (.098, .84), (.086, 1.010), (-.086, 1.010)], .022, J, TR * .8, n, (0, -.142, 0), canto=.008); chapa([(-.050, .885), (.050, .885), (.050, .955), (-.050, .955)], .010, cel('#4b9bf0'), TR * .5, n, (0, -.153, 0), canto=.004)
    for s in (-1, 1): tubo([(s * .070, -.132, .995), (s * .088, -.112, 1.050), (s * .096, -.050, 1.092), (s * .090, .05, 1.085)], .0165, J, TR * .7, n, n=16, seg=12); ovo((s * .070, -.158, .985), (.015, .008, .015), cel('#ffd23a'), TR * .5, n, seg=20)
    c, o = cabeca(n, 1.385, pele, giro); orelhas(c, pele); r = Rosto(c, o, olha); cab = '#3b2030'; so = '#26132a'
    # cabelo puxado: calota com risca no meio e linha da testa em curva
    q = [('ovo', (0, .045, .075), (.272, .250, .232)), ('ovo', (0, .13, -.02), (.235, .17, .20))]; _cabelo(q, cab, c, .012, 6, sombra=so)
    r2 = Rosto(c, c.children[-1], olha); r2.fita([(0, .305), (.003, .24), (0, .168)], [.0012, .0045, .0050], tinta(so), .004)
    for s in (-1, 1):
        r2.fita([(s * .055, .215), (s * .130, .232), (s * .185, .285)], [.0008, .0030, .0008], tinta('#6b4057'), .004); r2.fita([(s * .085, .185), (s * .165, .200), (s * .215, .250)], [.0008, .0030, .0008], tinta('#6b4057'), .004)
        random.seed(3 + s); cx, cy, cz = s * .235, .040, .345; bs = [('ovo', (cx, cy, cz), (.128, .118, .122))]
        for i in range(34):
            d = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(); bs.append(('ovo', (cx + d.x * .118, cy + d.y * .106, cz + d.z * .112), .040 + random.uniform(-.006, .008)))
        _cabelo(bs, cab, c, .011, 2, sombra=so)
        for i, (dx, dz) in enumerate(((-.040, .050), (.034, .064), (-.060, -.010), (.010, .010), (.062, .004))): tubo([(cx + dx + .021 * math.cos(R(w)), cy - .150 + abs(dx) * .3 + abs(dz) * .25, cz + dz + .021 * math.sin(R(w))) for w in range(210, -31, -40)], .0042, tinta('#7a4c66'), 0, c, n=18, seg=8)
        tubo([(cx - s * .055 + .050 * math.cos(R(w)) * .75, cy + .062 * math.sin(R(w)), cz - .105 + s * .050 * math.cos(R(w)) * .6 * -1) for w in range(0, 361, 30)], .019, cel('#ff9d1f'), TR * .8, c, n=30, seg=12, tampa=False)
        tubo([(s * .272 + .026 * math.sin(R(w)) * .3, -.004 + .010 * math.sin(R(w)), -.128 + .030 * math.cos(R(w))) for w in range(0, 361, 24)], .0060, cel('#ffd23a'), TR * .5, c, n=30, seg=8, tampa=False)
    _expr(r, humor, pele, '#6d3b1e', '#2a1626', True, cor_bo='#d9513f'); return n


# ---------- 3 · Capivara com laranja na cabeça ----------
def capi(loc=(0, 0, 0), vira=0, humor='tedio', giro=(0, 0, 0), olha=0, **k):
    pelo, som = '#c08a55', '#8a5638'; n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.245, -.10, .66), cotE=(-.275, .03, .84), maoD=(.245, -.10, .66), cotD=(.275, .03, .84), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k)
    corpo(n, pelo, dict(camisa='#12a594', gola='#0b7c72', calca='#f4e3c4', barra='#ffffff', tenis='#ff6a4d', tenis2='#ffffff'), **a)
    c = nada((0, .015, 1.330), giro, n); mt = cel(pelo, som, -.02, False)
    o = funde([('ovo', (0, .070, .085), (.200, .225, .175)), ('ovo', (0, .06, -.06), (.215, .215, .170)), ('cx', (0, -.150, -.040), (.300, .340, .235)), ('ovo', (0, -.130, -.050), (.190, .225, .150)), ('cx', (0, -.250, -.035), (.270, .160, .190)), ('ovo', (0, -.02, .105), (.165, .200, .110)), ('ovo', (0, .050, -.190), (.140, .130, .110)), ('ovo', (0, -.030, -.030), (.224, .250, .178)), ('ovo', (0, .040, .030), (.216, .232, .170))], mt, TR, .013, 34, c)
    for s in (-1, 1): funde([('ovo', (s * .150, .140, .245), (.044, .026, .048), (0, s * 24, 0))], mt, TR * .9, .009, 3, c); ovo((s * .153, .116, .244), (.025, .012, .028), cel('#8a5638'), 0, c, (0, s * 24, 0), seg=24)
    r = Rosto(c, o, olha); T = tinta('#2a161c'); ink = tinta()
    r.forma([(-.108, .030), (-.080, .058), (-.030, .066), (.030, .066), (.080, .058), (.108, .030), (.100, -.004), (.060, -.022), (.022, -.030), (0, -.034), (-.022, -.030), (-.060, -.022), (-.100, -.004)], tinta('#9a6440'), .003)       # topo do focinho mais escuro
    for s in (-1, 1): r.fita([(s * .046, .036), (s * .074, .026), (s * .080, .004), (s * .066, -.006)], [.0030, .0105, .0095, .0030], T, .007)
    r.fita([(0, -.030), (.002, -.066)], [.0030, .0044], ink, .005, n=8); L_ = {'mastiga': (-.004, .014), 'confiante': (.018, .026)}.get(humor, (-.004, -.004))
    r.fita([(-.112, -.092 + L_[0]), (-.060, -.082), (0, -.066), (.060, -.082), (.112, -.092 + L_[1])], [.0016, .0058, .0062, .0058, .0016], ink, .005)
    for s in (-1, 1):
        for dx, dy in ((.098, -.030), (.118, -.046), (.092, -.052)): r.forma(_elip(s * dx, dy, .0052, .0052, 12), tinta('#7a4a32'), .004, 2)
        olho(r, s * .128, .128, s, pelo, w=.042, h=.046, palp={'tedio': .45, 'mastiga': .42, 'confiante': .36, 'susto': .05}.get(humor, .45), incl=-.05, mira=(.006, -.004), iris='#5d3418', branco='#fff6e6'); sobrancelha(r, s * .124, .196, s, .032, .0080, .006, -.06, tinta('#6b4028'))
        for q in range(3): r.fita([(s * (.176 + .008 * q), .040 - q * .040), (s * (.186 + .008 * q), .016 - q * .040)], [.0030, .0008], tinta(som), .003, n=6)          # pelinhos
    # laranja
    L = nada((0, .060, .345), (0, 6, 0), c); ovo((0, 0, 0), (.098, .098, .092), cel('#ff9a1f', '#e2640c'), TR, L); tubo([(0, 0, .086), (.004, 0, .112)], .0085, cel('#7a4a2a'), TR * .6, L, n=4, seg=10); funde([('ovo', (.044, 0, .112), (.042, .010, .018), (0, -16, 0))], cel('#3cb54a', '#1f8a44'), TR * .7, .006, 3, L)
    for dx, dz in ((-.030, .030), (.024, -.016), (-.012, -.030), (.040, .020)): ovo((dx, -.093 + (dx * dx + dz * dz) * 6, dz), (.0045, .003, .0045), tinta('#e2640c'), 0, L, seg=12)
    return n


CENAS = {}


def pastel(pai, loc, rot=(0, 0, 0), e=1.0, mordido=True, papel=True, dedos=None):
    """Pastel de feira: borda apertada de garfo, bolhas da fritura e o queijo esticando. Em pé: a mordida fica em cima, à esquerda."""
    n = nada(loc, rot, pai, e); M = cel('#f6b84a', '#cf7a22', .10); w, h = .118, .170; P = []
    def canto(cx, cy, a0, r=.022): return [(cx + r * math.cos(R(a0 + q)), cy + r * math.sin(R(a0 + q))) for q in range(0, 91, 18)]
    P = canto(w - .022, -h + .022, -90) + canto(w - .022, h - .022, 0)
    if mordido:
        for cx, cy, r_, a0, a1 in ((.022, h + .004, .052, 10, -136), (-.074, h - .040, .056, -14, -171)): P += [(cx + r_ * math.cos(R(q)), cy + r_ * math.sin(R(q))) for q in range(a0, a1, -18)]      # o dente entre as duas mordidas é rombudo (fino virava rachadura no rosto)
        P = [p for p in P if p[1] <= h + .001 and p[0] >= -w - .001]
    else: P += canto(-w + .022, h - .022, 90)
    P += canto(-w + .022, -h + .022, 180); chapa(P, .030, M, 0, n, (0, -.015, 0), canto=0); contorno_fio([(x, -.010, z) for x, z in P], .0066, tinta(), n)
    funde([('ovo', (.006, 0, -.030), (.080, .044, .110)), ('ovo', (.030, 0, .060), (.052, .036, .060))], M, TR * .5, .008, 5, n); B = cel('#ffd27a', '#e39a3a')
    for x, z, r_ in ((.030, -.080, .016), (-.024, -.030, .013), (.044, .020, .012), (-.030, -.105, .011), (.012, .052, .010)): ovo((x, -.040, z), (r_, .010, r_ * .9), B, 0, n, seg=20)
    K = tinta('#a85a18')
    for i in range(9): z = -.140 + i * .034; tubo([(w - .004, -.018, z), (w - .024, -.019, z)], .0030, K, 0, n, n=3, seg=6)
    for i in range(6): x = -.086 + i * .035; tubo([(x, -.018, -h + .004), (x, -.019, -h + .024)], .0030, K, 0, n, n=3, seg=6)
    if mordido: funde([('cap', (-.090, 0, .068), (.030, 0, .110), .018, .020), ('ovo', (-.050, -.004, .078), (.034, .022, .022)), ('cap', (-.082, -.004, .062), (-.086, -.006, .020), .012, .009)], cel('#fff0a6', '#e8c65a'), TR * .5, .006, 3, n)
    if papel: chapa([(-w - .012, -h - .014), (w + .014, -h - .014), (w + .020, -.030), (.040, -.062), (-.030, -.034), (-w - .016, -.066)], .046, cel('#ffffff'), TR * .8, n, (0, -.026, 0), canto=.004)
    if dedos:
        D = cel(dedos); funde([('ovo', (w + .022, .034, -.082), (.050, .040, .066)), ('cap', (w + .020, .040, -.110), (w + .036, .046, -.155), .036, .034)], D, TR * .8, .008, 5, n)
        for i in range(4): z = -.030 - i * .0305; L = (.052, .062, .060, .046)[i]; tubo([(w + .040, .010, z + .004), (w + .030, -.044, z + .002), (w - .012, -.062, z), (w - L, -.060, z - .004)], [.0165, .0170, .0165, .0150], D, TR * .75, n, n=14, seg=14)
    return n


def povo(loc, vira, cfg, pele, cab, tipo, humor, giro=(0, 0, 0), olha=0, **k):
    """Gente do bairro no mesmo traço. tipo: 'curto', 'coque', 'careca'."""
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .66), cotE=(-.265, .03, .84), maoD=(.235, -.10, .66), cotD=(.265, .03, .84), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k); corpo(n, pele, cfg, **a)
    c, o = cabeca(n, 1.385, pele, giro); orelhas(c, pele); r = Rosto(c, o, olha)
    if tipo == 'curto': _cabelo([('ovo', (0, .050, .110), (.276, .250, .205)), ('ovo', (.05, -.13, .235), (.19, .12, .075), (0, -10, 0)), ('ovo', (-.12, -.12, .215), (.13, .11, .070), (0, 20, 0)), ('ovo', (0, .15, -.02), (.23, .14, .18))], cab, c, .013, 6)
    elif tipo == 'coque': _cabelo([('ovo', (0, .045, .085), (.274, .250, .222)), ('ovo', (0, .15, -.02), (.23, .15, .18)), ('ovo', (0, .10, .350), (.110, .110, .100))], cab, c, .013, 6); _calota(c, '#ffffff', .150, .030, 0, topo=.310)
    elif tipo == 'careca':
        for s in (-1, 1): _cabelo([('ovo', (s * .245, .06, -.005), (.040, .12, .075)), ('ovo', (s * .12, .20, -.02), (.14, .08, .09))], cab, c, .012, 4)
    _expr(r, humor, pele, '#6d3b1e', cab, tipo == 'coque')
    if tipo == 'careca': r.fita([(-.092, -.128), (-.045, -.108), (0, -.118), (.045, -.108), (.092, -.128)], [.004, .017, .014, .017, .004], cel(cab, escuro(cab)), .009)
    return n


def feira():
    """Rua de feira congelada: tudo em azul, tudo parado no ar."""
    from traco import CLIMA
    CLIMA['frio'] = FRIO[0]; ceu(_tom('#8fd8f7'), _tom('#8fd8f7'), 1.0)
    caixa((0, 6.9, -.05), (40, 12, .16), cel('#e9dfd0'), TR, .02); ru = caixa((0, -5.1, -.09), (40, 12, .10), cel('#a59bb8'), 0, 0); ru.data.polygons.foreach_set('use_smooth', [False] * len(ru.data.polygons))
    for x, w, h, c1, c2 in ((-4.0, 2.2, 2.5, '#ffd08a', '#e5483a'), (-1.7, 2.3, 3.1, '#8fd0c0', '#3557c4'), (.75, 2.4, 2.6, '#ff9d8a', '#2b8a5a'), (3.2, 2.3, 3.2, '#ffe39a', '#e5483a')):          # casinhas ao fundo
        caixa((x, 6.2, h / 2), (w, 1, h), cel(c1), TR * 1.6, .02); caixa((x, 6.1, h + .06), (w + .16, 1.3, .12), cel('#d9603b'), TR * 1.6, .02)
        for q in (-.55, .55): caixa((x + q, 5.68, h - .75), (.52, .06, .62), cel('#ffffff'), TR * 1.3, .01); caixa((x + q, 5.64, h - .75), (.42, .06, .52), cel('#6fb8d8'), TR, .01)
        caixa((x, 5.68, .62), (.62, .08, 1.24), cel(c2), TR * 1.4, .01)
    for x, y, e in ((-3.2, 9, .9), (2.6, 9, 1.1)): funde([('ovo', (x - .5 * e, y, 3.9), (.42 * e, .2, .24 * e)), ('ovo', (x, y, 4.05), (.52 * e, .2, .38 * e)), ('ovo', (x + .55 * e, y, 3.92), (.44 * e, .2, .26 * e))], aceso('#ffffff'), 0, .04, 5)
    def barraca(x, y, c1, larg=1.7):
        for s in (-1, 1): tubo([(x + s * larg * .48, y - .35, 0), (x + s * larg * .48, y - .35, 1.92)], .026, cel('#c9ced9'), TR, n=4, seg=12)
        N = 6; w = larg / N
        for i in range(N):
            m = cel(c1 if i % 2 else '#ffffff'); px = x - larg / 2 + w * (i + .5); caixa((px, y + .02, 2.02), (w, 1.05, .05), m, TR, .008, None, (20, 0, 0)); chapa([(-w / 2, 0), (w / 2, 0), (w / 2, -.12), (w / 4, -.185), (0, -.20), (-w / 4, -.185), (-w / 2, -.12)], .025, m, TR, None, (px, y - .50, 1.845), canto=.004)
        caixa((x, y - .22, .38), (larg, .50, .76), cel('#ffcf4a'), TR, .015); caixa((x, y - .24, .785), (larg + .12, .62, .05), cel('#ffffff'), TR, .012)
    barraca(1.62, 1.55, '#e5383b'); barraca(-3.05, 2.6, '#2b8a5a', 1.6)
    # pasteleira virando a fritura, com pastel e óleo no ar
    disco((1.28, 1.24, .90), .20, .18, cel('#5a5670'), TR, r2=.235); disco((1.28, 1.24, .990), .205, .012, cel('#f2b632'), 0)
    PROJ[0] = False
    povo((1.86, 1.85, .10), -14, dict(camisa='#ffffff', calca='#33415e', gola='#e5383b'), '#c98552', '#4a2a22', 'coque', 'feliz', (0, 4, 4), maoE=(-.42, -.34, 1.02), cotE=(-.34, -.02, .84), poseE='segura', maoD=(.24, -.10, .80), cotD=(.30, .06, .88))
    PROJ[0] = True
    tubo([(1.36, 1.45, 1.10), (1.20, 1.30, 1.16)], .012, cel('#8d8fa3'), TR * .7, n=4, seg=10); disco((1.13, 1.26, 1.19), .085, .012, cel('#c9ced9'), TR * .8, None, (60, 0, 20))
    if NO_AR[0]: pastel(None, (1.10, 1.20, 1.52), (0, -34, 0), .80, False, False)
    for x, z, q in ((1.02, 1.24, .020), (1.22, 1.32, .026), (1.36, 1.22, .017), (.94, 1.40, .015), (1.32, 1.46, .014), (1.40, 1.36, .020)): ovo((x, 1.16, z), (q, q, q * 1.35), cel('#ffcf4a'), TR * .6, seg=20)
    # moleque no chute, bola parada
    povo((-1.86, 1.55, .03), 20, dict(camisa='#ff9d3c', gola='#ffffff', punho='#ffffff', calca='#33415e', tenis='#e5383b'), '#8f5636', '#2a1a2e', 'curto', 'feliz', (0, -6, 0), maoE=(-.42, .02, 1.02), cotE=(-.32, .05, .90), poseE='aberta', maoD=(.38, -.02, .74), cotD=(.30, .06, .86), poseD='aberta', eixoD=((1, 0, -.1), (0, -1, 0)), peE=(-.08, .04, 0), peD=(.33, -.36, .34), joD=(.17, -.26, .46), pitchD=34)
    b = nada((-1.34, .92, .74), (12, 20, 8)); ovo((0, 0, 0), .135, cel('#ffffff'), TR, b)
    for az, el in ((0, 6), (58, -12), (-58, -8), (28, 58), (-34, 56), (0, -56)): a_, e_ = R(az), R(el); d = Vector((math.sin(a_) * math.cos(e_), -math.cos(a_) * math.cos(e_), math.sin(e_))); o = ovo(d * .132, (.040, .040, .008), tinta(), 0, b, seg=20); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    # pombo e laranjas paradas
    p = nada((-1.02, 1.6, 2.10), (0, -10, 0)); funde([('ovo', (0, 0, 0), (.17, .10, .095)), ('ovo', (-.155, 0, .085), (.072, .068, .068)), ('ovo', (.20, 0, .01), (.11, .06, .024))], cel('#8d93ad'), TR, .010, 5, p)
    for s in (-1, 1): funde([('ovo', (.05, s * .09 - .02, .17), (.075, .022, .165), (0, 26, 0))], cel('#b3b8cf'), TR, .009, 4, p)
    ovo((-.190, -.062, .098), .013, tinta(), 0, p, seg=16); disco((-.235, 0, .072), .018, .06, cel('#ff9d3c'), TR * .6, p, (0, -90, 0), r2=.003, canto=0, seg=12)
    for x, y, z in ((.96, .95, .34), (1.10, .90, .62), (.94, .92, .90), (1.16, .95, .16)): ovo((x, y, z), .066, cel('#ff9d3c'), TR * .9, seg=32); ovo((x + .012, y - .02, z + .064), (.018, .012, .009), cel('#3ba55d'), TR * .4, seg=12)
    CLIMA['frio'] = 0


def _heroi(quem, **k):
    ceu_ = feira(); p = dict(loc=(-.12, -1.90, 0), vira=6, humor='mastiga', maoE=(-.128, -.040, .570), cotE=(-.290, .060, .810), poseE='bolso', maoD=(.262, -.322, .985), cotD=(.330, -.06, .82), poseD='nada', peE=(-.115, -.03, 0), peD=(.125, .02, 0)); p.update(k); n = quem(**p)
    for i, (r_, al) in enumerate(((.80, .28), (.745, .40), (.69, 1))): disco((-.12, -1.10 - .01 * i, 1.24), r_, .003, aceso(('#ffffff', '#ffffff', BOLA)[i], 1, al), 0, None, (90, 0, 0), canto=0, seg=120)
    return n


def cena_tico(PELE='#c98552'): n = _heroi(tico, giro=(0, -4, 8)); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); _cam()
def cena_nina(PELE='#8f5636'): n = _heroi(nina, giro=(0, -4, 8)); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); _cam()
def cena_capi(): n = _heroi(capi, giro=(0, -3, -16), maoD=(.208, -.448, .965), cotD=(.330, -.10, .82)); pastel(n, (.030, -.490, 1.060), (0, -18, 0), .95, dedos='#c08a55'); _cam()


def _cam(): camera((-.05, -7.6, 1.30), (-.05, 0, 1.10), 122)


CENAS.update(tico=cena_tico, nina=cena_nina, capi=cena_capi)


def elenco(so=None):
    ceu('#ffffff', '#ffffff', 1.0)
    for i, h in enumerate(('#8fd8f7', '#ffe08a', '#ffb3a1')): chapa([(-.74 + (i - 1) * 1.48 - (2 if i == 0 else 0), -1), (.74 + (i - 1) * 1.48 + (2 if i == 2 else 0), -1), (.74 + (i - 1) * 1.48 + (2 if i == 2 else 0), 4), (-.74 + (i - 1) * 1.48 - (2 if i == 0 else 0), 4)], .01, aceso(h), 0, None, (0, 1.2, 0), canto=0)
    for x in (-1.30, 0, 1.30): disco((x, .02, .001), .30, .002, aceso('#5a4a7a', 1, .30), 0, canto=0)
    bol = dict(maoE=(-.128, -.040, .570), cotE=(-.290, .060, .810), poseE='bolso')
    tico((-1.30, 0, 0), 12, 'confiante', (0, 3, 6), 0, maoD=(.375, -.22, 1.14), cotD=(.31, -.03, .87), poseD='aberta', eixoD=((.12, 0, 1), (0, -1, 0)), peE=(-.12, -.03, 0), peD=(.12, .02, 0), **bol)
    nina((0, 0, 0), 0, 'feliz', (0, -4, 0), 0, maoD=(.128, -.040, .570), cotD=(.290, .060, .810), poseD='bolso', maoE=(-.415, -.16, 1.06), cotE=(-.325, .0, .84), poseE='aberta', eixoE=((-.14, 0, 1), (0, -1, 0)), peE=(-.10, .02, 0), peD=(.13, -.03, 0))
    capi((1.30, 0, 0), -26, 'tedio', (0, 0, -4), 0, maoD=(.128, -.040, .570), cotD=(.290, .060, .810), poseD='bolso', **bol)
    camera((0, -8.6, 1.10), (0, 0, .85), 141)


CENAS['elenco'] = elenco
if __name__ == '__main__':
    import time
    q, saida = sys.argv[1], os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; N = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    t = time.time(); zerar(); CENAS[q](); t2 = time.time(); foto(saida, W, W * 9 // 16, N); print('montar', round(t2 - t, 1), 's · imagem', round(time.time() - t2, 1), 's')
