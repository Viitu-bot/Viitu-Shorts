"""Personagem pedido pelo dono em 31/12: moreno claro, olhos verdes, cabelo meio cacheado meio crespo castanho-ruivo, regata branca, camisa preta aberta por cima, cinto, short de tactel preto e tênis de lona preto de cano alto (sem marca).
Uso: <python do blender> cinema3d/menino.py <cena> <saida.png> [largura] [amostras] · cenas: folha · rosto · pastel"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cel import *  # noqa: F401,F403
from cel import _elip, _tom, PROJ
from traco import _fim
import pastel_elenco as pe

PELE = '#cf9560'; SOMB = '#a5633e'; IRIS = '#43b463'; RUIVO, RUIVO_S, RUIVO_L = '#a84e22', '#6e2a17', '#dd8147'
TACTEL, TACTEL_S, TACTEL_L = '#2f313d', '#1f202a', '#6c728c'; PANO, PANO_S, PANO_L = '#3a3b47', '#272731', '#777b90'       # preto que ainda deixa ver o traço
GOLA = '#454654'; COURO, COURO_S = '#8a4b26', '#5c2d18'; LONA, LONA_S = '#33343f', '#20202a'


S = {'simples': False}      # heroi.py liga: tira costura, bolso, botão, ilhós, cinto e dobrinha (regra da forma simples)


def cano_alto(pai, p, vira=0, pitch=0):
    """Tênis de lona de cano alto: bico e sola de borracha branca, friso, ilhós e cadarço."""
    n = nada(p, (pitch, 0, vira), pai); B = cel('#ffffff'); L = cel(LONA, LONA_S); C = []
    for i in range(40):
        a = 2 * math.pi * i / 40; y = math.cos(a); C.append((math.sin(a) * (.055 + .011 * (-y) - .007 * math.exp(-((y - .1) / .4) ** 2)), .124 * y - .034))
    def placa(h, k, m, z, tr):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * k, (y + .034) * k - .034, 0)) for x, y in C]); bm.normal_update(); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co.z += h
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > 1], offset=.005, segments=2, profile=.5, affect='EDGES'); return _fim('sola', bm, m, tr, n, (0, 0, z), (0, 0, 0))
    placa(.040, 1.0, B, 0, TR); placa(.006, 1.014, cel('#20202a'), .026, 0)
    funde([('ovo', (0, -.080, .056), (.052, .062, .034)), ('ovo', (0, -.025, .074), (.050, .070, .046)), ('ovo', (0, .038, .085), (.049, .048, .058)), ('cap', (0, .030, .11), (0, .040, .205), .049, .047)], L, TR * .9, .0085, 6, n)
    funde([('ovo', (0, -.112, .050), (.0515, .046, .033))], B, TR * .8, .007, 4, n)                         # biqueira
    tubo([(.049 * math.cos(R(w)), .040 + .048 * math.sin(R(w)), .212 - .008 * math.sin(R(w))) for w in range(0, 361, 24)], .0085, L, TR * .7, n, n=36, seg=10, tampa=False)
    if S['simples']:
        for i in range(3): z = .118 + i * .036; y = (-.052, -.022, -.012)[i]; tubo([(-.027, y + .006, z), (0, y - .007, z), (.027, y + .006, z)], .0080, B, TR * .4, n, n=8, seg=8)
        return n
    for i in range(5):
        z = .100 + i * .024; y = (-.062, -.038, -.022, -.013, -.008)[i]; y2 = (-.040, -.022, -.014, -.008, -.004)[i]
        for s in (-1, 1): tubo([(-s * .021, y, z - .010), (0, y - .006, z), (s * .021, y2, z + .013)], .0050, B, TR * .38, n, n=8, seg=8); ovo((s * .025, y + .004, z - .006), (.0055, .0045, .0055), cel('#e9edf5'), TR * .3, n, seg=16)
    for s in (-1, 1): tubo([(0, -.014, .214), (s * .026, -.026, .222), (s * .036, -.022, .206), (s * .012, -.018, .208)], .0045, B, TR * .38, n, n=14, seg=8); tubo([(s * .004, -.018, .210), (s * .018, -.030, .186), (s * .022, -.028, .168)], .0042, B, TR * .38, n, n=10, seg=8)
    return n


def corpo(n, maoE, maoD, cotE, cotD, peE, peD, poseE='relax', poseD='relax', eixoE=None, eixoD=None, joE=None, joD=None, viraE=-14, viraD=14, pitchE=0, pitchD=0):
    P = cel(PELE, SOMB, .10, not S['simples']); PT = cel(PELE, SOMB, .02, False); J = cel(TACTEL, TACTEL_S)
    # pele: tronco, ombro e braço numa peça só (sem emenda)
    Q = [('ovo', (0, 0, .955), (.150, .098, .135)), ('ovo', (0, 0, .82), (.142, .098, .13)), ('ovo', (0, .004, 1.035), (.128, .080, .052)), ('cap', (0, .008, 1.05), (0, 0, 1.20), .062, .056)]; M = []
    for s, m_, c_ in ((-1, maoE, cotE), (1, maoD, cotD)):
        o = Vector((s * .158, 0, 1.012)); m, c = Vector(m_), Vector(c_); k = ((o - c).normalized() + (m - c).normalized()) * .016; c2 = c + k; Q += [('ovo', o, (.052, .052, .054)), ('cap', o, o.lerp(c2, .5), .049, .042), ('cap', o.lerp(c2, .5), c2, .042, .037), ('cap', c2, c2.lerp(m, .45), .038, .038), ('cap', c2.lerp(m, .45), m, .038, .030)]; M.append((s, m, c))
    funde(Q, PT, TR, .0095, 7, n, nome='pele'); ovo((0, .002, 1.135), (.0655, .0655, .078), cel(SOMB, SOMB, -2, False), 0, n)
    for s, m, c, in M:
        po, ex = (poseE, eixoE) if s < 0 else (poseD, eixoD)
        if po == 'nada': continue
        if po == 'bolso': S['simples'] or tubo([(s * .092, -.128, .628), (s * .134, -.112, .612), (s * .176, -.062, .632)], .0056, tinta(), 0, n, n=14, seg=8); continue
        cima, fr = ex or ((m - c).normalized(), (0, -1, 0)); mao(n, tuple(m), cima, fr, P, lado=-s if fr[1] < 0 else s, pose=po, e=1.12)
    # regata: corpo + alças, com cava e decote desenhados
    W = cel('#ffffff', '#b9b4d6', .16, False); t = loft([(.640, .160, .114), (.680, .170, .121), (.74, .166, .119), (.83, .162, .117), (.905, .1645, .1165), (.928, .1640, .1160)], W, TR, n, base=False, topo=False, suave=6)
    pel = bpy.data.objects[[x.name for x in n.children if x.name.startswith('pele')][-1]]; r = Rosto(n, pel); B2 = BVHTree.FromPolygons([v.co.copy() for v in t.data.vertices], [tuple(p.vertices) for p in t.data.polygons if p.material_index == 0])
    dentro = lambda k: (.066 * min(1, (max(0, k) / .42) ** .55), .955 + .112 * k); fora = lambda k: (.160 - .046 * math.sin(math.pi / 2 * min(1, k * 1.25)), .925 + .140 * k); N = 16
    def Z(u, v): h = r.t.ray_cast(Vector((u, -3, v)), Vector((0, 1, 0))); y = (h[0].y if h[0] else -.03); g = B2.ray_cast(Vector((u, -3, v)), Vector((0, 1, 0))); y = min(y - .007, g[0].y - .0005 if g[0] else 9); return Vector((u, y, v))
    def OMB(u, g): o = Vector((u, .004, .990)); d = Vector((0, -math.cos(R(g)), math.sin(R(g)))); h = r.t.ray_cast(o + d, -d); return (h[0] if h[0] else o + d * .06) + d * .0085
    for s in (-1, 1):
        bm = bmesh.new(); L = []
        for i in range(N + 1):
            k = i / N; a, b = dentro(k), fora(k); a = (a[0] - .001, a[1]); L.append([bm.verts.new(Z(s * (a[0] + (b[0] - a[0]) * q / 8), a[1] + (b[1] - a[1]) * q / 8)) for q in range(9)])
        a, b = dentro(1), fora(1); g0 = 52
        for i in range(1, 9): L.append([bm.verts.new(OMB(s * (a[0] + (b[0] - a[0]) * q / 8), g0 + (150 - g0) * i / 8)) for q in range(9)])
        L.insert(0, [bm.verts.new(Z(s * (.160 * q / 8), .912)) for q in range(9)])
        for A, B in zip(L, L[1:]):
            for q in range(8): bm.faces.new((A[q], A[q + 1], B[q + 1], B[q]))
        bm.normal_update()
        if sum(f.normal.y for f in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        _fim('alca', bm, cel('#ffffff', '#b9b4d6', -.9, False), 0, n, (0, 0, 0), (0, 0, 0)); T = tinta()
        contorno_fio([tuple(Z(s * dentro(i / 24)[0], dentro(i / 24)[1]) + Vector((0, -.002, 0))) for i in range(25)], .0040, T, n, False); contorno_fio([tuple(Z(s * fora(i / 24)[0], fora(i / 24)[1]) + Vector((0, -.002, 0))) for i in range(25)], .0040, T, n, False)
        if not S['simples']: contorno_fio([tuple(Z(s * (dentro(i / 24)[0] + .010 * min(1, i / 8)), dentro(i / 24)[1] - .012 * (1 - i / 30)) + Vector((0, -.002, 0))) for i in range(25)], .0014, tinta('#b9b4d6'), n, False)
        contorno_fio([(s * .1640 * math.cos(R(g)), -.1160 * math.sin(R(g)), .926) for g in range(14, -61, -6)], .0040, T, n, False)      # cava embaixo do braço
        for u in (a[0], b[0]): contorno_fio([tuple(OMB(s * u, g0 + (150 - g0) * i / 10) + Vector((0, -.001, .001))) for i in range(11)], .0040, T, n, False)
        contorno_fio([tuple(OMB(s * (a[0] + (b[0] - a[0]) * q / 6), 88) + Vector((0, .004, .002))) for q in range(7)], .0046, T, n, False)
    for a, b, c in () if S['simples'] else (((-.098, .752), (-.060, .735), (-.028, .742)), ((.106, .790), (.070, .764), (.050, .768)), ((-.110, .845), (-.080, .835), (-.066, .842))): contorno_fio([tuple(Z(u, v) + Vector((0, -.002, 0))) for u, v in (a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .003), b, ((c[0] + b[0]) / 2, (c[1] + b[1]) / 2 - .002), c)], .0022, tinta('#9a94c2'), n, False)          # dobrinhas do pano
    # short de tactel: solto, sem barra dobrada, vivo branco na lateral e brilho do tecido
    loft([(.560, .118, .092), (.595, .164, .116), (.640, .171, .122), (.668, .168, .120)], J, TR, n); LL = tinta(TACTEL_L)
    for s, pe_, jo, vi, pt in ((-1, peE, joE, viraE, pitchE), (1, peD, joD, viraD, pitchD)):
        p = Vector(pe_); q = Vector((s * .086, 0, .600)); j = Vector(jo) if jo else (q + p) / 2 + Vector((s * .012, -.028, .055)); tz = p + Vector((0, .034, .185)); b = q.lerp(j, .86) + Vector((s * .012, 0, 0)); d = (q - b).normalized()
        tubo([j.lerp(q, .4), j, tz + Vector((0, 0, .075)), tz + Vector((0, 0, .03)), tz], [.052, .046, .041, .035, .030], P, TR, n, n=26); R0, R1 = .088, .108; tubo([q + Vector((0, 0, .01)), q.lerp(b, .5), b], [R0, .097, R1], J, TR, n, n=18, tampa=False)
        def na(k, w, f=.002): u = R(w); e = Vector((math.cos(u), math.sin(u), 0)); e = (e - d * e.dot(d)).normalized(); return tuple(q.lerp(b, k) + e * (R0 + (.097 - R0) * min(1, k * 2) + (R1 - .097) * max(0, k * 2 - 1) + f))
        fr = -90 + s * 52; S['simples'] or contorno_fio([na(k / 12, fr + s * 6 * k / 12, .001) for k in range(1, 13)], .0062, cel('#ffffff', '#b9b4d6', .16, False), n, False)
        if S['simples']: cano_alto(n, tuple(p), vi, pt); continue
        contorno_fio([na(.88, w, .0005) for w in range(200, 345, 8)], .0016, LL, n, False)                                # costura da barra
        for (k0, w0), (k1, w1), g in (((.34, -90 + s * 14), (.80, -90 + s * 20), .0046), ((.52, -90 + s * 28), (.76, -90 + s * 31), .0030)): tubo([na(k0 + (k1 - k0) * i / 8, w0 + (w1 - w0) * i / 8, .0002) for i in range(9)], [.0004] + [g] * 3 + [g * .8] * 4 + [.0004], tinta('#4d5167'), 0, n, n=18, seg=8)
        contorno_fio([(s * .078, -.121, .650), (s * .096, -.123, .622), (s * .128, -.116, .598), (s * .165, -.082, .592)], .0026, LL, n, False)
        cano_alto(n, tuple(p), vi, pt)
    contorno_fio([(0, -.122, .650), (0, -.121, .600), (0, -.104, .560)], .0030, tinta(), n, False)
    if S['simples']:       # barra branca da regata aparece entre a camisa e o short: separa os dois pretos
        loft([(.612, .178, .130), (.640, .174, .127), (.670, .166, .120), (.70, .160, .114)], W, TR, n, topo=False, base=False); S.get('fechada') or camisa_aberta(n, M, r, Z); return
    # cinto com fivela
    loft([(.655, .1745, .1255), (.662, .1765, .1275), (.692, .1765, .1275), (.699, .1745, .1255)], cel(COURO, COURO_S), TR, n, topo=False, base=False)
    for x in (-.060, .060): caixa((x, -.118 if abs(x) > .1 else -.124, .677), (.017, .020, .058), J, TR * .6, .004, n, (0, 0, x * 190 if abs(x) > .1 else x * 60))
    camisa_aberta(n, M, r, Z)
    F, Fs = '#f4c542', '#b9831c'; m = cel(F, Fs); caixa((0, -.131, .677), (.060, .012, .054), m, TR * .8, .006, n); caixa((0, -.1365, .677), (.040, .006, .034), cel(COURO, COURO_S), TR * .5, .004, n); caixa((-.004, -.141, .677), (.034, .006, .008), m, TR * .4, .003, n)


def camisa_aberta(n, M, r, Z):
    """Camisa preta de botão, manga curta, usada aberta por cima da regata."""
    C = cel(PANO, PANO_S, .16, False); LL = tinta(PANO_L); T = tinta(); K = [(.668, .210, .160, .100) if S['simples'] else (.648, .190, .142, .098), (.70, .200, .153, .094) if S['simples'] else (.70, .188, .141, .092), (.78, .184, .138, .086), (.88, .184, .136, .080), (.96, .190, .134, .076), (1.02, .192, .126, .076), (1.066, .176, .112, .076), (1.092, .128, .094, .072), (1.108, .090, .081, .064)]
    A = []
    for i in range((len(K) - 1) * 4 + 1):
        u = i / 4; a = min(int(u), len(K) - 2); f = u - a; A.append([K[a][q] + (K[a + 1][q] - K[a][q]) * f for q in range(4)])
    bm = bmesh.new(); L = []; N = 44
    for z, rx, ry, w in A:
        f0 = math.degrees(math.asin(w / rx)); L.append([bm.verts.new((rx * math.sin(R(f0 + (360 - 2 * f0) * i / N)), .004 - ry * math.cos(R(f0 + (360 - 2 * f0) * i / N)), z)) for i in range(N + 1)])
    for X, Y in zip(L, L[1:]):
        for i in range(N): bm.faces.new((X[i], X[i + 1], Y[i + 1], Y[i]))
    bm.faces.ensure_lookup_table(); bm.normal_update(); f = bm.faces[0]
    if f.normal.dot(f.calc_center_median() - Vector((0, 0, f.calc_center_median().z))) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    E = [[tuple(l[k].co) for l in L] for k in (0, N)]; H = [tuple(v.co) for v in L[0]]; H2 = [tuple(v.co + Vector((0, 0, .012))) for v in L[0]]; o = _fim('camisa', bm, C, TR, n, (0, 0, 0), (0, 0, 0)); g = Rosto(n, o)
    for e in E: contorno_fio(e, .0046, T, n, False)
    contorno_fio(H, .0046, T, n, False); S['simples'] or contorno_fio([(x * 1.012, y * 1.012, z) for x, y, z in H2], .0015, LL, n, False)
    for s, m, c in M:       # mangas
        o_ = Vector((s * .158, 0, 1.012)); f = o_.lerp(c, .66); a = o_ - Vector((s * .040, 0, -.002)); tubo([a, o_.lerp(f, .35) + Vector((s * .004, 0, .002)), f], [.071, .074, .080], C, TR, n, n=16, tampa=False); d = (o_ - f).normalized(); x = d.cross(Vector((0, 1, 0))).normalized(); y = x.cross(d)
        for k, rr, q, mt in ((0, .0802, .0044, T), (.014, .0798, .0015, LL))[:1 if S['simples'] else 2]: contorno_fio([tuple(f + d * k + (x * math.cos(R(w)) + y * math.sin(R(w))) * rr) for w in range(0, 360, 12)], q, mt, n)
    for s in (-1, 1):       # gola e costura da frente
        G = [(s * x, z) for x, z in ((.070, 1.100), (.092, 1.098), (.132, 1.046), (.120, 1.004), (.083, 1.020), (.078, 1.056))]; g.forma(G, cel(GOLA, PANO_S, -.9, False), .009); W = []
        for (x0, z0), (x1, z1) in zip(G, G[1:] + G[:1]):
            for i in range(6): u, v = x0 + (x1 - x0) * i / 6, z0 + (z1 - z0) * i / 6; h = g.t.ray_cast(Vector((u, -3, v)), Vector((0, 1, 0))); W.append((u, (h[0].y if h[0] else -.10) - .011, v))
        contorno_fio(W, .0042, T, n)
        if S['simples']: continue
        contorno_fio([(x + s * .013, y + .001, z) for x, y, z in E[0 if s * E[0][0][0] > 0 else 1][:24]], .0015, LL, n, False)
        if s > 0:
            for q in (3, 9, 15, 21): x, y, z = E[0 if E[0][0][0] > 0 else 1][q]; ovo((x + .007, y - .003, z), (.0052, .0035, .0052), cel('#c9ccd8'), 0, n, seg=14)


def cabelo(c):
    """Meio cacheado, meio crespo: volume redondo e curto por baixo, molinhas soltas por cima caindo do topo para os lados."""
    H = cel(RUIVO, RUIVO_S, -.12, False); B = cel(RUIVO_S, '#431509', .02, False); random.seed(7); C = Vector((0, .045, .120)); RX, RY, RZ = .268, .240, .238
    funde([('ovo', (0, .045, .115), (.270, .240, .238)), ('ovo', (0, .15, -.03), (.228, .145, .18)), ('ovo', (-.232, .045, .03), (.040, .10, .10)), ('ovo', (.232, .045, .03), (.040, .10, .10))], B, TR, .012, 5, c)
    def P(az, el, k): a, b = R(az), R(el); return C + Vector((math.sin(a) * math.cos(b) * RX * k, -math.cos(a) * math.cos(b) * RY * k, math.sin(b) * RZ * k))
    def mola(az, e0, e1, h, r, voltas, daz=0, k0=1.03, k1=1.12, brilho=False):
        N = int(voltas * 10) + 1; g = random.choice((-1, 1)); f0 = random.uniform(0, 360); L = []
        for q in range(N):
            u = q / (N - 1); az_ = az + daz * u; el = e0 + (e1 - e0) * u; k = k0 + (k1 - k0) * math.sin(math.pi / 2 * u); p = P(az_, el, k); n = (p - C).normalized(); tg = P(az_ + daz * .02, el + (e1 - e0) * .02, k) - p; tg = tg.normalized(); s = tg.cross(n).normalized(); f = R(f0 + g * 360 * voltas * u); m = .55 + .45 * min(1, u * 4, (1 - u) * 4 + .25)
            L.append(p + (n * math.cos(f) + s * math.sin(f)) * h * m)
        tubo(L, [r * .8] + [r] * (N - 2) + [r * .55], H, TR * .62, c, n=N * 3, seg=10)
        if brilho:      # risquinho claro na volta que está virada para fora
            for v in range(int(voltas)):
                m = [q for q in range(N) if abs(((f0 + g * 360 * voltas * q / (N - 1)) + 180) % 360 - 180) < 50 and v <= voltas * q / (N - 1) < v + 1]
                m = [q for q in m if q - m[0] == m.index(q)]
                if len(m) > 2: tubo([L[q] + (L[q] - C).normalized() * r * .93 + Vector((-.003, -.003, .005)) for q in m], [.0006] + [.0034] * (len(m) - 2) + [.0006], tinta(RUIVO_L), 0, c, n=10, seg=6)
    J = lambda a: random.uniform(-a, a)
    for i in range(11):
        az = -180 + 360 * i / 11 + J(5)
        if abs(az) > 98: mola(az, 2 + J(4), -34 + J(5), .024, .0165, 2.6, J(8))
    for i in range(15): az = -180 + 360 * (i + .5) / 15 + J(4); (abs(az) > 66) and mola(az, 30 + J(4), -8 + J(5), .025, .0170, 2.6, J(9), 1.03, 1.17)
    for i in range(13): az = -180 + 360 * i / 13 + J(5); mola(az, 58 + J(4), 24 + J(4), .026, .0175, 2.4, J(12), 1.04, 1.20, i % 2 == 0)
    for i in range(8): az = -180 + 360 * (i + .5) / 8 + J(8); mola(az, 84, 52 + J(4), .026, .0175, 2.2, J(24), 1.05, 1.22, i % 2 == 0)
    for az, e1, daz in ((-58, 0, -6), (-38, 10, 5), (-19, 5, -5), (0, 11, 6), (19, 6, 4), (38, 11, -5), (57, 1, 6)): mola(az, 46 + J(3), e1 + 5, .025, .0170, 2.5, daz, 1.10, 1.31, az in (-38, 0, 38))          # franja


def menino(loc=(0, 0, 0), vira=0, humor='confiante', giro=(0, 0, 0), olha=0, **k):
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .64), cotE=(-.275, .03, .83), maoD=(.235, -.10, .64), cotD=(.275, .03, .83), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k); corpo(n, **a)
    c, o = cabeca(n, 1.385, PELE, giro); orelhas(c, PELE); r = Rosto(c, o, olha); r.fita([(-.206, .200), (-.180, .176), (-.10, .174), (0, .178), (.10, .174), (.180, .176), (.206, .200)], [.010, .026, .028, .028, .028, .026, .010], tinta(SOMB), .002, n=40); cabelo(c)
    pe._expr(r, humor, PELE, IRIS, '#5a2415', sb=-.014, cor_bo='#e2603f'); return n


# ---------- cenas ----------
BOLSO = dict(maoE=(-.122, -.026, .580), cotE=(-.300, .055, .800), poseE='bolso')


def fundo(h='#ffd66b'): ceu('#ffffff', '#ffffff', 1.0); chapa([(-6, -3), (6, -3), (6, 6), (-6, 6)], .01, aceso(h), 0, None, (0, 2.2, 0), canto=0)


def folha():
    fundo(); [disco((x, .02, .001), .30, .002, aceso('#7a4a2a', 1, .32), 0, canto=0) for x in (-.60, .66)]
    menino((-.60, 0, 0), 8, 'confiante', (0, 4, 4), 0, maoD=(.385, -.20, 1.14), cotD=(.335, -.02, .86), poseD='aberta', eixoD=((.12, 0, 1), (0, -1, 0)), peE=(-.12, -.03, 0), peD=(.12, .02, 0), **BOLSO)
    menino((.66, 0, 0), -30, 'feliz', (0, -3, 8), 0, maoE=(-.122, -.026, .580), cotE=(-.300, .055, .800), maoD=(.122, -.026, .580), cotD=(.300, .055, .800), poseE='bolso', poseD='bolso', peE=(-.105, -.05, 0), peD=(.115, .03, 0))
    camera((0, -8.6, 1.10), (0, 0, .87), 158)


def rosto_():
    fundo('#8fd8f7')
    for x, h, g in ((-.78, 'confiante', (0, 4, 10)), (0, 'susto', (0, 0, 0)), (.78, 'feliz', (0, -5, -10))): menino((x, 0, 0), 0, h, g)
    camera((0, -7, 1.44), (0, 0, 1.37), 182)


def zoom():
    fundo(); menino((-.44, 0, 0), 8, 'confiante', (0, 4, 4), 0, maoD=(.385, -.20, 1.14), cotD=(.335, -.02, .86), poseD='aberta', eixoD=((.12, 0, 1), (0, -1, 0)), **BOLSO); menino((.44, 0, 0), -30, 'feliz', (0, -3, 8), 0, **BOLSO, maoD=(.122, -.026, .580), cotD=(.300, .055, .800), poseD='bolso')
    camera((0, -7, 1.05), (0, 0, 1.18), 215)


def pastel_():
    from traco import CLIMA
    n = pe._heroi(menino, giro=(0, -4, 8), maoD=(.262, -.322, .985), cotD=(.335, -.06, .82), poseD='nada', **BOLSO); pe.pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); pe._cam()


CENAS = {'folha': folha, 'rosto': rosto_, 'pastel': pastel_, 'zoom': zoom}
if __name__ == '__main__':
    import time
    q, saida = sys.argv[1], os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; N = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    t = time.time(); zerar(); CENAS[q](); t2 = time.time(); foto(saida, W, W * 9 // 16, N); print('montar', round(t2 - t, 1), 's · imagem', round(time.time() - t2, 1), 's')
