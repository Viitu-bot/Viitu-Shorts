"""Opções para o teste "E se você…" (dono 31/12): 3 bonecos e 3 ideias. Uso: <python do blender> cinema3d/esevoce_opcoes.py <cena> <saida.png> [largura] [amostras]
cenas: elenco · chinelo · fusca · chuva"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from traco import *  # noqa: F401,F403
from traco import _fim, _tom  # noqa: F401
import random


# ---------- rosto ----------
def _lugar(rs, az, el, sobra=0.0):
    a, e = R(az), R(el); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    k = 1 / math.sqrt((d.x / rs[0]) ** 2 + (d.y / rs[1]) ** 2 + (d.z / rs[2]) ** 2)
    return d * (k + sobra)


def cola(cab, rs, az, el, tam, mat, rol=0, traco=0, sobra=0.0, fundo=.02):
    """Peça chata grudada na curva da cabeça."""
    M = Matrix.Rotation(R(az), 3, 'Z') @ Matrix.Rotation(R(-el), 3, 'X') @ Matrix.Rotation(R(rol), 3, 'Y')
    o = ovo(_lugar(rs, az, el, sobra), (tam[0], fundo, tam[1]), mat, traco, cab, seg=32); o.rotation_euler = M.to_euler(); return o


def risco(cab, rs, pts, r, mat, sobra=.004):
    return tubo([_lugar(rs, a, e, sobra) for a, e in pts], r, mat, 0, cab, n=20, seg=10)


def mancha(cab, rs, giro, alt, pts, mat, sobra=.004, aneis=5):
    """Forma desenhada (u, v em metros) colada na curva da cabeça."""
    cu = sum(p[0] for p in pts) / len(pts); cv = sum(p[1] for p in pts) / len(pts); bm = bmesh.new()
    P = lambda u, v: _lugar(rs, giro + math.degrees(u / rs[0]), alt + math.degrees(v / rs[2]), sobra)
    c = bm.verts.new(P(cu, cv)); ant = None
    for k in range(1, aneis + 1):
        f = k / aneis; an = [bm.verts.new(P(cu + (u - cu) * f, cv + (v - cv) * f)) for u, v in pts]
        for i in range(len(an)):
            j = (i + 1) % len(an)
            bm.faces.new((c, an[i], an[j]) if ant is None else (ant[i], an[i], an[j], ant[j]))
        ant = an
    return _fim('mancha', bm, mat, 0, cab, (0, 0, 0), (0, 0, 0))


def elipse(u, v, a, b, n=36, rol=0):
    r = R(rol); return [(u + a * math.cos(t) * math.cos(r) - b * math.sin(t) * math.sin(r), v + a * math.cos(t) * math.sin(r) + b * math.sin(t) * math.cos(r)) for t in (2 * math.pi * i / n for i in range(n))]


def rosto(cab, rs, olho='bola', humor='feliz', mira=(0, 0), tinta='#241a2e', sobr='#241a2e', dist=.150, alt=0.0, bochecha=None, s=1.0, giro=0, sob_alt=0, boca_y=-.150):
    """Rosto desenhado em cima da curva. Medidas em metros. mira = para onde a pupila vai (u, v)."""
    m, br, sb = aceso(tinta), aceso('#ffffff'), aceso(sobr); M = lambda pts, mat, so=.004: mancha(cab, rs, giro, 0, pts, mat, so)
    L = lambda pts, r, mat, so=.007: tubo([_lugar(rs, giro + math.degrees(u / rs[0]), math.degrees(v / rs[2]), so) for u, v in pts], r, mat, 0, cab, n=22, seg=10)
    for i in (-1, 1):
        u = i * dist; k = 1.16 if humor == 'susto' else 1
        if olho == 'bola':
            M(elipse(u, alt, .052 * s * k, .080 * s * k), m); M(elipse(u + .016 * s + mira[0] * .4, alt + .034 * s + mira[1] * .3, .019 * s, .025 * s), br, .009); M(elipse(u - .018 * s, alt - .036 * s, .010 * s, .012 * s), br, .009)
        else:
            M(elipse(u, alt, (.079 * k + .009) * s, (.092 * k + .009) * s), m); M(elipse(u, alt, .079 * s * k, .092 * s * k), br, .008)
            pu = .040 if humor != 'susto' else .030; x, y = u + mira[0], alt + mira[1]; M(elipse(x, y, pu * s, pu * 1.2 * s), m, .012); M(elipse(x + .013 * s, y + .018 * s, .013 * s, .016 * s), br, .016)
        h = alt + (.135 if olho == 'bola' else .140) * s + sob_alt
        q = {'feliz': (0, .022, 0), 'susto': (.030, .055, .015), 'bravo': (-.045, -.012, .022), 'epico': (-.030, -.002, .018), 'malandro': ((-.012, -.006, -.010) if i < 0 else (.018, .044, .026)), 'mastiga': (.004, .026, .004)}[humor]
        L([(u - i * .062 * s, h + q[0]), (u, h + q[1]), (u + i * .062 * s, h + q[2])], .0125 * s, sb)
        if bochecha: M(elipse(u + i * .070 * s, alt - .105 * s, .046 * s, .027 * s), cheio(bochecha, .5), .003)
    y = boca_y * s
    if humor == 'feliz':
        a, b = .088 * s, .078 * s; cima = [(-a + 2 * a * i / 14, y - .016 * s * (1 - (2 * i / 14 - 1) ** 2)) for i in range(15)]; baixo = [(a * math.cos(t), y - b * math.sin(t)) for t in (math.pi * i / 18 for i in range(1, 18))]
        M(cima + baixo, m); M([(u * .90, v - .004 * s) for u, v in cima] + [(.079 * s - .158 * s * i / 8, y - .026 * s) for i in range(9)], br, .008)
        M([(.044 * s * math.cos(t), y - .056 * s + (.018 if math.sin(t) > 0 else .015) * s * math.sin(t)) for t in (2 * math.pi * i / 24 for i in range(24))], aceso('#f0616b'), .008)
    elif humor == 'susto': M(elipse(0, y - .030 * s, .046 * s, .060 * s), m); M(elipse(0, y - .064 * s, .028 * s, .018 * s), aceso('#f0616b'), .008)
    elif humor == 'mastiga': L([(-.030 * s, y - .010), (0, y - .026), (.030 * s, y - .010)], .012 * s, m)
    elif humor == 'malandro': L([(-.055 * s, y - .012), (.010, y - .026), (.072 * s, y + .020)], .012 * s, m)
    elif humor == 'epico': L([(-.060 * s, y - .004), (0, y - .022), (.060 * s, y - .004)], .012 * s, m)
    elif humor == 'bravo': L([(-.055 * s, y - .030), (0, y - .004), (.055 * s, y - .030)], .012 * s, m)


# ---------- peças ----------
def chinelo(pai, loc=(0, 0, 0), rot=(0, 0, 0), sola='#ffffff', borda='#2f6fe4', tira='#2f6fe4', esc=1.0, alto=.036):
    n = nada(loc, rot, pai, 1); P = []
    for i in range(40):                      # contorno da sola: calcanhar estreito, frente larga
        a = 2 * math.pi * i / 40; y = math.cos(a); x = math.sin(a); L = .150 * esc
        w = (.058 + .017 * (-y)) * esc * (1 - .16 * math.exp(-((y - .15) / .35) ** 2)); P.append((x * w * (1 if abs(x) < 2 else 1), y * L))
    for k, (h, m) in enumerate(((.022, cheio(borda)), (.012, cheio(sola)))):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in P]); bm.normal_update(); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co.z += h * esc
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); ar = [e for e in bm.edges if e.calc_face_angle(0) > 1.0]; bmesh.ops.bevel(bm, geom=ar, offset=.004 * esc, segments=2, profile=.5, affect='EDGES')
        o = _peca('sola', bm, m, .011 * max(esc, .8) if k == 0 else 0, n); o.location = (0, 0, 0 if k == 0 else .022 * esc)
    z = .034 * esc; t = cheio(tira)
    for i in (-1, 1): tubo([(0, -.088 * esc, z), (i * .024 * esc, -.050 * esc, z + alto * esc), (i * .050 * esc, .020 * esc, z + alto * .56 * esc), (i * .056 * esc, .052 * esc, z - .008 * esc)], .0095 * esc, t, .007 * max(esc, .8), n, n=14, seg=10)
    return n


def _peca(nome, bm, mat, traco, pai):
    from traco import _fim
    return _fim(nome, bm, mat, traco, pai, (0, 0, 0), (0, 0, 0), liso=False)


def corpo(n, pele, camisa, short, maoE, maoD, peE=(-.115, 0, 0), peD=(.115, 0, 0), cotE=None, cotD=None, manga='comprida', chin=('#ffffff', '#2f6fe4'), gola=None, detalhe=None, tronco=(0, 0, 0)):
    """Corpo pequeno (cabeça grande): tronco, short, braços até a mão, pernas até o pé."""
    P, C, S = cheio(pele), cheio(camisa), cheio(short)
    funde([('ovo', (0, 0, .43), (.185, .140, .13)), ('ovo', (0, 0, .58), (.160, .125, .13)), ('ovo', (0, 0, .67), (.115, .100, .07))], C, .013, .016, 8, n)
    funde([('ovo', (0, 0, .36), (.180, .140, .085)), ('cap', (-.085, 0, .33), (-.105, 0, .235), .090, .088), ('cap', (.085, 0, .33), (.105, 0, .235), .090, .088)], S, .013, .016, 6, n)
    for i, pe in ((-1, peE), (1, peD)):
        p = Vector(pe); q = Vector((i * .100, 0, .26)); tubo([q, (q + p) / 2 + Vector((i * .008, -.015, .02)), p + Vector((0, .01, .065))], [.048, .046, .044], P, .012, n)
        funde([('ovo', p + Vector((0, -.035, .052)), (.066, .112, .040)), ('ovo', p + Vector((0, .02, .078)), (.048, .054, .050))], P, .010, .012, 5, n); chinelo(n, tuple(p + Vector((0, -.036, -.002))), (0, 0, 0), chin[0], chin[1], chin[1], 1.05, .074)
    for i, mao, cot in ((-1, maoE, cotE), (1, maoD, cotD)):
        o = Vector((i * .135, 0, .645)); m = Vector(mao); c = Vector(cot) if cot else (o + m) / 2 + Vector((i * .05, .02, -.03))
        if manga == 'comprida':
            f = m + (c - m).normalized() * .055; tubo([o, c, f], [.062, .058, .060], C, .012, n)
        else:
            tubo([o, c, m], [.044, .041, .038], P, .011, n); tubo([o, o.lerp(c, .55)], [.066, .074], C, .012, n)
        ovo(m, (.062, .058, .060), P, .011, n, seg=32); d = (m - c).normalized(); lado = Vector((-i * .045, -.034, .018)); ovo(m + lado, (.026, .026, .034), P, .009, n, seg=32)
    if gola: tubo([(.105 * math.cos(R(a)), .092 * math.sin(R(a)) - .004, .700) for a in range(0, 361, 30)], .020, cheio(gola), .008, n, n=40, seg=10, tampa=False)
    if detalhe == 'moletom':
        for i in (-1, 1): tubo([(i * .035, -.112, .665), (i * .040, -.150, .60), (i * .038, -.158, .545)], .0085, cheio('#ffffff'), .005, n, n=12, seg=8)
        funde([('ovo', (0, .055, .700), (.165, .115, .060)), ('ovo', (0, -.03, .690), (.130, .100, .040))], C, .012, .014, 6, n)
        tubo([(-.095, -.137, .47), (-.055, -.160, .405), (.055, -.160, .405), (.095, -.137, .47)], .006, cheio(TINTA, .3), 0, n, n=20, seg=8)


# ---------- os 3 bonecos ----------
def pao(loc=(0, 0, 0), vira=0, humor='feliz', cab=(0, 0, 0), mira=(0, 0), giro=0, fumaca=True, **k):
    """1 · Pãozinho: cabeça de pão de queijo."""
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.30, -.04, .42), maoD=(.30, -.04, .42)); a.update(k)
    corpo(n, '#f6c667', '#18a05a', '#24386e', chin=('#ffffff', '#ff7a1a'), detalhe='moletom', **a)
    c = nada((0, 0, 1.075), cab, n); rs = (.425, .390, .365)
    ovo((0, 0, 0), rs, tostado('#ffcb66', '#e08f2c', -.02, .30), .016, c, calombo=.045, sem=3.3)
    random.seed(4)
    for az, el, r in ((-66, 40, .050), (34, 50, .040), (2, 66, .055), (74, 18, .036), (-34, 56, .030), (-86, 2, .040), (62, -26, .028), (-58, -30, .026)): cola(c, rs, az, el, (r, r * .62), cheio('#c9762a', .4), rol=random.uniform(-40, 40), fundo=.010, sobra=.004)
    for i in range(3 if fumaca else 0): tubo([(-.16 + i * .16, -.02, .405), (-.13 + i * .16, -.04, .465), (-.17 + i * .16, -.03, .515), (-.14 + i * .16, -.04, .57)], [.012, .013, .011, .004], aceso('#ffffff', 1, .8), 0, c, n=14, seg=8)
    rosto(c, tuple(x * 1.02 for x in rs), 'bola', humor, mira, '#3a1f12', '#8a4a14', .150, .015, '#f08a5a', 1.12, giro, boca_y=-.120); return n


def tv(loc=(0, 0, 0), vira=0, humor='feliz', cab=(0, 0, 0), mira=(0, 0), giro=0, **k):
    """2 · Chuvisco: cabeça de TV de tubo com palha de aço na antena."""
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.30, -.04, .42), maoD=(.30, -.04, .42)); a.update(k)
    corpo(n, '#3c3550', '#ffc62e', '#3c3550', chin=('#ffffff', '#e5383b'), detalhe='moletom', **a)
    c = nada((0, 0, 1.060), cab, n); caixa((0, .02, 0), (.86, .56, .64), cheio('#e8503a'), .016, .105, c, seg=7)
    caixa((-.075, -.262, .008), (.610, .050, .520), cheio('#fff0d2'), .010, .085, c, seg=6); caixa((-.075, -.284, .008), (.530, .030, .440), aceso('#10424d'), .008, .080, c, seg=6)
    for z in (.15, .02): disco((.325, -.268, z), .045, .040, cheio('#fff0d2'), .009, c, (90, 0, 0)); tubo([(.325, -.293, z), (.325 + .02, -.293, z + .030)], .007, cheio(TINTA, .3), 0, c, n=4, seg=8)
    for z in (-.10, -.135, -.17): tubo([(.290, -.264, z), (.360, -.264, z)], .008, cheio('#a52f25', .35), 0, c, n=4, seg=8)
    disco((0, .03, .335), .085, .05, cheio('#3c3550'), .010, c)
    for i, h in ((-1, .40), (1, .46)):
        p1 = (i * .02, .03, .35); p2 = (i * .26, .03, .35 + h); tubo([p1, p2], .011, cheio('#cfd6e2', .5), .008, c, n=6, seg=10)
        ovo(p2, (.078, .070, .072), cheio('#9aa3b5', .42, 0, '#737c90', 5), .010, c, calombo=.16, sem=i * 2.2, seg=48)
        random.seed(5 + i)
        for q in range(7):
            u = Vector((random.uniform(-1, 1), random.uniform(-1, .2), random.uniform(-1, 1))).normalized(); b = Vector(p2) + u * .066; w = u.cross(Vector((0, 1, .3))).normalized() * .03
            tubo([b, b + u * .025 + w, b + u * .040 - w * .3], .0045, cheio('#737c90', .4), .003, c, n=8, seg=6)
    for i in (-1, 1): caixa((i * .27, .02, -.330), (.10, .20, .05), cheio('#3c3550'), .008, .02, c)
    # rosto desenhado na tela (chapado e aceso: barato de animar)
    L = aceso('#d9fff2', 1.15); y = -.305; x0 = -.075 + giro * .003; z0 = .045; e = 1.0
    for i in (-1, 1):
        x = x0 + i * .125 + mira[0] * .002
        if humor == 'susto': ovo((x, y, z0 + .015), (.060, .006, .076), L, 0, c, seg=32); ovo((x, y - .006, z0 + .010), (.022, .005, .028), aceso('#10424d'), 0, c, seg=32)
        elif humor == 'feliz': tubo([(x - .050, y, z0 - .010), (x, y, z0 + .055), (x + .050, y, z0 - .010)], .0165, L, 0, c, n=18, seg=10)
        else: ovo((x, y, z0), (.040, .006, .062), L, 0, c, seg=32)
        if humor in ('bravo', 'epico'): tubo([(x - i * .055, y, z0 + .085), (x + i * .055, y, z0 + .120)], .013, L, 0, c, n=6, seg=10)
        if humor == 'malandro': tubo([(x - .05, y, z0 + (.10 if i > 0 else .085)), (x + .05, y, z0 + (.125 if i > 0 else .085))], .012, L, 0, c, n=6, seg=10)
    zb = -.105
    if humor == 'susto': ovo((x0, y, zb - .005), (.045, .006, .050), L, 0, c, seg=32)
    elif humor in ('bravo',): tubo([(x0 - .07, y, zb - .02), (x0, y, zb + .015), (x0 + .07, y, zb - .02)], .013, L, 0, c, n=16, seg=10)
    else: tubo([(x0 - .085, y, zb + .025), (x0, y, zb - .030), (x0 + .085, y, zb + .025)], .0145, L, 0, c, n=18, seg=10)
    return n


def cria(loc=(0, 0, 0), vira=0, humor='feliz', cab=(0, 0, 0), mira=(0, 0), giro=0, **k):
    """3 · Garfinho: black power gigante com o pente garfo espetado."""
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.30, -.04, .42), maoD=(.30, -.04, .42)); a.update(k); pele = '#9a5b38'
    corpo(n, pele, '#ff6b3d', '#2456c8', manga='curta', chin=('#ffffff', '#18a05a'), gola='#fff0d2', **a)
    c = nada((0, 0, 1.000), cab, n); rs = (.315, .300, .300); ovo((0, 0, 0), rs, cheio(pele), .015, c)
    for i in (-1, 1): ovo((i * .315, .02, -.03), (.050, .036, .064), cheio(pele), .010, c, seg=32)
    cab_ = cheio('#3d2550', .40); random.seed(2); bs = [('ovo', (0, .10, .27), (.46, .34, .37))]
    for q in range(26):
        t = R(-28 + 236 * q / 25); bs.append(('ovo', (math.cos(t) * .455, .06 + random.uniform(-.04, .08), .27 + math.sin(t) * .365), .088 + random.uniform(-.012, .016)))
    for q in range(12):
        t = R(12 + 156 * q / 11); bs.append(('ovo', (math.cos(t) * .315, -.150, .125 + math.sin(t) * .175), .072))
    funde(bs, cab_, .016, .020, 5, c)
    for x, z, e in ((-.30, .40, .9), (-.13, .50, 1.1), (.06, .46, .9), (-.36, .20, .8), (-.02, .33, .7), (.20, .36, .8)):   # cachinhos desenhados
        y = -.235 if z < .42 else -.215; tubo([(x + .036 * e * math.cos(R(q)) * (1 - q / 900), y - .012, z + .036 * e * math.sin(R(q)) * (1 - q / 900)) for q in range(200, -61, -32)], .0075, cheio('#6d4a86', .5), 0, c, n=22, seg=8)
    g = nada((.330, -.120, .50), (8, 38, 0), c); am = cheio('#ffd23a', .5)       # pente garfo
    chapa([(-.075, 0), (.075, 0), (.085, .11), (.060, .165), (.025, .185), (-.025, .185), (-.060, .165), (-.085, .11)], .034, am, .011, g)
    disco((0, -.004, .105), .030, .040, cheio(TINTA, .3), 0, g, (90, 0, 0))
    for i in range(5): tubo([(-.062 + i * .031, .017, .01), (-.062 + i * .031, .017, -.17)], .0095, am, .007, g, n=4, seg=8)
    rosto(c, tuple(x * 1.006 for x in rs), 'branco', humor, mira, '#241a2e', '#3d2550', .112, .000, None, .86, giro, sob_alt=-.012, boca_y=-.150); cola(c, rs, giro, -13, (.026, .020), cheio('#7d4528', .4), fundo=.022); return n


# ---------- cenas ----------
def _fundo(hexa, chao):
    ceu(hexa, hexa, 1.0); w = bpy.context.scene.world; caixa((0, 6, -.05), (60, 30, .1), cheio(chao, .55), 0, 0)
    return w


def elenco():
    ceu('#ffffff', '#ffffff', .62); sol((46, 6, 30), 1.6)
    for i, h in enumerate(('#79cdf0', '#ffd56b', '#ff9a8b')):      # três painéis: fundo que sobe em curva, cada um de uma cor
        P = [(.95, y, z) for y, z in ((-9, 0), (1.2, 0), (1.6, .06), (1.9, .30), (2, .7), (2, 6))]; bm = bmesh.new(); L = [(bm.verts.new((-1.445 / 2 + (i - 1) * 1.445 - (2 if i == 0 else 0), y, z)), bm.verts.new((1.445 / 2 + (i - 1) * 1.445 + (2 if i == 2 else 0), y, z))) for _, y, z in P]
        for (a, b), (c, d) in zip(L, L[1:]): bm.faces.new((a, b, d, c))
        _fim('painel', bm, cheio(h, .62), 0, None, (0, 0, 0), (0, 0, 0))
    pao((-1.445, 0, 0), 6, 'feliz', (0, 0, 4), maoE=(-.47, -.20, .80), cotE=(-.34, -.04, .56), maoD=(.27, -.06, .40))
    tv((0, 0, 0), 0, 'malandro', (0, 3, 0), maoE=(-.29, -.05, .42), maoD=(.40, -.24, .66), cotD=(.32, -.02, .50))
    cria((1.445, 0, 0), -6, 'feliz', (0, -3, -4), maoE=(-.24, -.12, .46), cotE=(-.34, .02, .54), maoD=(.24, -.12, .46), cotD=(.34, .02, .54))
    camera((0, -11.5, 2.3), (0, 0, .92), 170)


# ---------- cenário brasileiro ----------
def ceu_(hexa='#6fc6f5', forca=.75): ceu(_tom(hexa), _tom(hexa), forca)


def nuvem(x, y, z, e=1.0):
    funde([('ovo', (-.55 * e, 0, 0), (.42 * e, .16 * e, .26 * e)), ('ovo', (0, 0, .14 * e), (.55 * e, .18 * e, .40 * e)), ('ovo', (.58 * e, 0, .02 * e), (.44 * e, .16 * e, .28 * e)), ('ovo', (0, 0, -.10 * e), (1.0 * e, .16 * e, .16 * e))], cheio('#ffffff', .72), 0, .05 * e, 6, None, (x, y, z))


def casa(x, y, larg, alt, parede, porta, janela, telha='#d9603b', lado=1, vira=0):
    n = nada((x, y, 0), (0, 0, vira)); caixa((0, .5, alt / 2), (larg, 1.0, alt), cheio(parede, .44), .018, .02, n); caixa((0, -.02, .09), (larg + .01, .06, .18), cheio('#8d8fa3', .4), .008, .01, n)
    caixa((0, .46, alt + .05), (larg + .22, 1.24, .10), cheio(telha, .42), .016, .03, n)
    for i in range(int(larg / .2) + 1): disco((-larg / 2 - .02 + i * .2 + .02, -.15, alt + .06), .085, .14, cheio(telha, .5), .010, n, (90, 0, 0), seg=20)
    px = -lado * larg * .24; caixa((px, -.02, .47), (.46, .06, .94), cheio('#ffffff', .5), .010, .015, n); caixa((px, -.055, .455), (.36, .05, .87), cheio(porta, .42), .010, .015, n); ovo((px + .12, -.10, .45), .026, cheio('#ffd23a', .6), .006, n, seg=20)
    jx = lado * larg * .22; caixa((jx, -.02, .74), (.58, .06, .52), cheio('#ffffff', .5), .010, .015, n); caixa((jx, -.050, .74), (.48, .05, .42), cheio(janela, .5), .008, .01, n)
    caixa((jx, -.082, .74), (.03, .03, .44), cheio('#ffffff', .5), .005, .004, n); caixa((jx, -.082, .74), (.50, .03, .03), cheio('#ffffff', .5), .005, .004, n); return n


def poste(x, y, h=3.0):
    disco((x, y, h / 2), .060, h, cheio('#a9a7b8', .42), .012, seg=20, r2=.045); caixa((x, y - .02, h - .22), (.92, .07, .07), cheio('#8a6a52', .42), .010, .01)
    for q in (-.38, -.15, .15, .38): disco((x + q, y - .02, h - .13), .030, .10, cheio('#f3efe6', .5), .006, seg=14)
    disco((x + .16, y - .06, h - .62), .12, .34, cheio('#8d8fa3', .42), .010, seg=24)


def fio(a, b, barriga=.16): tubo([a, tuple((p + q) / 2 - (barriga if k == 2 else 0) for k, (p, q) in enumerate(zip(a, b))), b], .0085, cheio(TINTA, .3), 0, n=24, seg=8)


def rua(calcada='#cfcbdc', asfalto='#6d6a86', y0=.75):
    caixa((0, 6 + y0, -.05), (40, 12, .16), cheio(calcada, .42), .012, .02); caixa((0, y0 - 6, -.09), (40, 12, .10), cheio(asfalto, .40), 0, 0)
    caixa((0, y0 - .06, -.02), (40, .13, .10), cheio('#ffffff', .45), .010, .015)
    for i in range(-6, 7): caixa((i * 1.5, y0 - 1.75, -.037), (.8, .10, .01), cheio('#ffffff', .5), 0, .002)


def figurante(loc, pele, cabelo, camisa, short, humor='susto', vira=0, tipo=0, giro=0, **k):
    """Gente do bairro: mesmo corpo, cabeça redonda simples."""
    n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.28, -.06, .42), maoD=(.28, -.06, .42), manga='curta', chin=('#ffffff', '#5b4b8a')); a.update(k); corpo(n, pele, camisa, short, **a)
    c = nada((0, 0, 1.0), (0, 0, 0), n); rs = (.300, .285, .290); ovo((0, 0, 0), rs, cheio(pele), .014, c); cb = cheio(cabelo, .42)
    for i in (-1, 1): ovo((i * .300, .02, -.02), (.044, .034, .060), cheio(pele), .009, c, seg=24)
    if tipo == 0: funde([('ovo', (0, .06, .11), (.325, .285, .235)), ('ovo', (.12, -.15, .22), (.17, .10, .08)), ('ovo', (-.12, -.15, .22), (.17, .10, .08))], cb, .012, .018, 6, c)
    elif tipo == 1: funde([('ovo', (0, .07, .09), (.330, .280, .26)), ('ovo', (0, .16, .36), (.13, .13, .12)), ('ovo', (0, -.14, .23), (.24, .10, .06))], cb, .012, .018, 6, c)      # coque
    elif tipo == 2:
        funde([('ovo', (0, .05, .13), (.318, .285, .20)), ('ovo', (0, -.05, .21), (.27, .24, .11))], cb, .012, .018, 6, c); funde([('ovo', (0, -.32, .150), (.20, .15, .022))], cb, .010, .012, 3, c)   # boné
    rosto(c, tuple(x * 1.006 for x in rs), 'branco', humor, (0, 0), '#241a2e', cabelo if tipo != 2 else '#3a2a20', .108, .0, None, .80, giro, sob_alt=-.010, boca_y=-.150); return n


def raios(centro, y, mat, n=14, r0=.0, r1=6, abre=.10, gira=0):
    for i in range(n):
        a = 2 * math.pi * i / n + gira; b = abre
        chapa([(centro[0] + r0 * math.cos(a - b), centro[1] + r0 * math.sin(a - b)), (centro[0] + r1 * math.cos(a - b), centro[1] + r1 * math.sin(a - b)), (centro[0] + r1 * math.cos(a + b), centro[1] + r1 * math.sin(a + b)), (centro[0] + r0 * math.cos(a + b), centro[1] + r0 * math.sin(a + b))], .005, mat, 0, None, (0, y, 0), canto=0).visible_shadow = False


# ---------- ideia 1 · E se você herdasse o chinelo da sua mãe? ----------
def cena_chinelo():
    ceu_('#ffc44d', .80); sol((52, 4, -28), 1.9); raios((.36, 2.05), 7.5, aceso('#ffe08a', 1.05), 16, .0, 12, .10, .1)
    rua('#e8c79a', '#8b6f8f', 1.0); casa(-2.35, 2.2, 1.9, 1.55, '#37b6a5', '#e5483a', '#8fdcf2'); casa(2.75, 2.2, 1.9, 1.35, '#ff7d6b', '#3557c4', '#8fdcf2', lado=-1)
    # muro com a turma espiando de medo
    caixa((-1.55, 1.25, .33), (1.75, .16, .66), cheio('#f4e3c8', .45), .014, .015); caixa((-1.55, 1.25, .69), (1.86, .24, .07), cheio('#d9603b', .42), .012, .015)
    figurante((-2.02, 1.62, .02), '#e8b08a', '#5a3422', '#7b61d1', '#33415e', tipo=0, giro=14, maoE=(-.18, -.30, .74), maoD=(.18, -.30, .74)); figurante((-1.20, 1.62, -.06), '#7d4a30', '#241a2e', '#f2b632', '#33415e', tipo=1, giro=16, maoE=(-.18, -.30, .78), maoD=(.18, -.30, .78))
    cria((.05, -.55, 0), 6, 'epico', (0, 0, 6), (.016, .020), maoE=(-.25, -.14, .47), cotE=(-.35, .02, .54), maoD=(.60, -.40, 1.00), cotD=(.44, -.10, .66), peE=(-.15, -.03, 0), peD=(.15, .02, 0))
    # o chinelo sagrado
    g = nada((.80, -.84, 1.38), (76, 16, 6)); chinelo(g, (0, 0, 0), (0, 0, 180), '#ffffff', '#1f6bea', '#1f6bea', 2.9, .040)
    for i in range(12):
        a = 2 * math.pi * i / 12 + .26; ex, ez = .40, .56; q0, q1 = 1.02, 1.26 if i % 2 else 1.18
        if math.cos(a) < -.3 and math.sin(a) < .55: continue        # não cobre o rosto nem o cabelo
        tubo([(.89 + ex * q0 * math.cos(a), -.60, 1.43 + ez * q0 * math.sin(a)), (.89 + ex * q1 * math.cos(a), -.60, 1.43 + ez * q1 * math.sin(a))], [.012, .022], aceso('#fffbe0', 1.1), .007, n=6, seg=10)
    camera((-.06, -8.2, 1.20), (-.06, 0, 1.02), 112)


# ---------- ideia 2 · E se cada ré no fusca do seu avô voltasse um ano? ----------
def carrinho(n, cor_='#35a7e0'):
    """Carro antigo redondo, sem marca. Frente para −x."""
    C, F = cheio(cor_, .42, .06), cheio('#f7f1df', .5)
    funde([('ovo', (0, 0, .56), (1.02, .47, .30)), ('ovo', (.72, 0, .58), (.52, .44, .31)), ('ovo', (-.72, 0, .54), (.50, .42, .28))], C, .018, .030, 8, n)
    funde([('ovo', (.06, 0, .92), (.62, .42, .42)), ('ovo', (.32, 0, .82), (.62, .42, .32))], C, .018, .028, 8, n)
    vid = cheio('#bfeaf7', .62); J = lambda pts: chapa(pts, .02, vid, .012, n, (0, -.440, 0), canto=.01)
    return C, F, J


def cena_fusca():
    ceu_('#7ed4f0', .78); sol((50, 6, 30), 1.8)
    rua('#a8d672', '#c9a06a', 1.15)
    for x, y, e in ((-3.4, 9, 2.4), (.4, 10, 2.8), (4.0, 9.4, 2.3)): ovo((x, y, 0), (e, 1.2, e * .62), cheio('#79b84f', .45), .02)
    disco((-3.0, 8.0, 1.05), 1.35, 2.1, cheio('#8a5a44', .42), .022, r2=.45); funde([('ovo', (-3.0, 7.6, 2.12), (.50, .5, .10)), ('ovo', (-3.25, 7.05, 1.85), (.13, .2, .34)), ('ovo', (-2.8, 7.05, 1.75), (.12, .2, .45))], cheio('#ff7a2a', .75), .014, .03, 5); nuvem(-3.0, 8.4, 2.75, .62); nuvem(3.2, 9, 3.0, .75)
    # dinossauro
    V, B = cheio('#5fbf4a', .42), cheio('#d8ec9a', .45)
    funde([('ovo', (2.35, 1.5, 1.0), (.62, .46, .80)), ('cap', (2.25, 1.4, 1.45), (1.72, 1.05, 2.02), .42, .30), ('ovo', (1.42, .82, 2.12), (.50, .34, .30)), ('ovo', (1.62, .90, 2.26), (.36, .32, .27)), ('cap', (2.75, 1.6, .75), (4.2, 1.9, .35), .42, .10)], V, .020, .035, 8)
    funde([('ovo', (1.36, .78, 1.88), (.40, .27, .13))], V, .018, .02, 5); funde([('ovo', (1.34, .74, 1.965), (.38, .26, .07))], cheio('#7a2432', .4), 0, .02, 3)
    for i in range(6): disco((1.05 + i * .115, .52 + (.03 if i in (0, 5) else 0) + (.10 if i == 0 else 0), 1.985), .036, .10, cheio('#ffffff', .6), .007, None, (180, 0, 0), r2=.004, canto=0, seg=14)
    for i, (x, y) in enumerate(((1.42, .60), (1.88, .70))):
        ovo((x, y - .02, 2.36), (.125, .10, .135), cheio('#ffffff', .7), .012, seg=32); ovo((x - .03, y - .115, 2.33), (.050, .03, .062), aceso('#241a2e'), 0, seg=24); ovo((x - .045, y - .145, 2.355), .016, aceso('#ffffff'), 0, seg=16)
    for x, z in ((1.12, 2.22), (1.22, 2.235)): ovo((x - .06, .50, z), .020, aceso('#2e5a28'), 0, seg=16)
    for i in range(7): t = i / 6; disco((2.02 + t * 1.5, 1.62 + .1 * t, 2.32 - 1.32 * t), .13, .26, cheio('#ff9d3c', .45), .011, None, (0, 38 + 14 * t, 0), r2=.01, canto=0, seg=16)
    for s_ in (-.16, .18): tubo([(1.92 + s_, 1.02, 1.32), (1.62 + s_, .74, 1.22), (1.50 + s_, .66, 1.36)], [.085, .070, .060], V, .013, n=14)
    # carro de lado, de ré para a direita
    n = nada((-.30, -.30, 0), (0, 0, 0)); C, F, J = carrinho(n)
    J([(-.50, .86), (-.02, .86), (-.02, 1.20), (-.22, 1.19), (-.36, 1.08)]); J([(.06, .86), (.58, .86), (.46, 1.08), (.28, 1.19), (.06, 1.20)])
    for x in (-.74, .74):
        funde([('ovo', (x, -.20, .43), (.40, .30, .27))], C, .016, .025, 6, n); disco((x, -.40, .27), .27, .22, cheio('#2c2740', .4), .014, n, (90, 0, 0)); disco((x, -.525, .27), .165, .04, F, .010, n, (90, 0, 0)); disco((x, -.55, .27), .075, .05, cheio('#c9ced9', .55, .15), .009, n, (90, 0, 0))
    tubo([(-.44, -.46, .28), (.44, -.46, .28)], .055, F, .012, n); tubo([(-1.22, -.36, .40), (-1.26, 0, .40), (-1.22, .3, .40)], .045, F, .012, n); tubo([(1.24, -.36, .40), (1.30, 0, .40), (1.24, .3, .40)], .045, F, .012, n)
    ovo((-1.02, -.33, .66), (.12, .12, .13), F, .012, n, seg=32); ovo((-1.09, -.38, .66), (.075, .08, .085), cheio('#fff6b0', .8), .008, n, seg=32); ovo((1.14, -.32, .66), (.07, .06, .10), cheio('#e5383b', .6), .010, n, seg=32)
    tubo([(-.05, -.462, .82), (.10, -.468, .82)], .016, cheio('#c9ced9', .55), .007, n, n=6)
    # motorista olhando para trás, com a cabeça para fora do teto aberto
    m = tv((.02, -.06, .74), 12, 'susto', (0, 7, 8), maoE=(-.44, -.26, .70), cotE=(-.40, -.02, .60), maoD=(.46, -.26, .64), cotD=(.42, -.02, .56)); m.scale = (.84,) * 3
    # fogo no rastro e número voltando
    for y, dx in ((.42, -.22), (-.66, 0)):          # rastro de fogo dos pneus: labareda de desenho, laranja por fora e amarela por dentro
        for k, (h, e, dy) in enumerate((('#ff7a1a', 1.0, 0), ('#ffd23a', .60, -.05))):
            P = [(-1.02, 0)]; N = 7
            for i in range(N): x = -1.02 - i * .24; a_ = (.40 - .042 * i) * e; P += [(x - .02, a_ * .52), (x - .17, a_ * (1.0 + .18 * (i % 2)))]
            P += [(-1.02 - N * .24 - .10, 0)]; chapa(P, .03, cheio(h, .8), .012 if k == 0 else 0, None, (dx, y + dy, .02), canto=0)
    for i, (x, z) in enumerate(((1.18, 1.02), (1.32, .86), (1.36, .66))): tubo([(x, -.5, z), (x + .20, -.5, z + .08 - .07 * i)], [.014, .022], aceso('#ffffff', 1), .007, n=5, seg=10)
    camera((.12, -9.2, 1.75), (.12, 0, 1.24), 112)


# ---------- ideia 3 · E se o tempo parasse toda vez que você morde um pastel? ----------
def pastel(pai, loc, rot, e=1.0, mordido=True):
    n = nada(loc, rot, pai, e); P = [(-.34, 0)] + [(-.34 + .68 * i / 20, .02 + .0) for i in range(1, 20)] + [(.34, 0)]
    base = [(-.32, -.17), (.32, -.17), (.345, -.14), (.345, .14), (.32, .17), (-.32, .17), (-.345, .14), (-.345, -.14)]
    if mordido: base = [(-.32, -.17), (.32, -.17), (.345, -.14), (.345, .14), (.32, .17), (-.06, .17), (-.09, .09), (-.17, .085), (-.19, .01), (-.27, 0), (-.29, -.075), (-.345, -.09), (-.345, -.14)]
    chapa(base, .05, cheio('#f0b04a', .46, 0, '#e09a35', 3), .014, n, (0, -.025, 0), canto=.012); funde([('ovo', (.06, 0, -.01), (.23, .085, .115))], cheio('#f5c062', .46, 0, '#dc9434', 4), 0, .012, 6, n)
    for i in range(12): x = -.30 + i * .055; tubo([(x, -.030, -.165), (x, -.030, -.125)], .006, cheio('#c47c28', .4), 0, n, n=3, seg=6)
    for i in range(5): z = -.10 + i * .055; tubo([(.335, -.030, z), (.300, -.030, z)], .006, cheio('#c47c28', .4), 0, n, n=3, seg=6)
    if mordido: funde([('ovo', (-.13, -.01, .045), (.075, .035, .035), (0, 45, 0)), ('ovo', (-.23, -.01, -.035), (.060, .035, .028), (0, 40, 0))], cheio('#fff1a8', .6), .007, .009, 4, n)
    return n


def cena_pastel():
    from traco import CLIMA
    CLIMA['frio'] = .90; ceu_('#7cc0ee', .85); sol((50, 6, 26), 1.7); rua('#cfcbdc', '#a9a4c0', 1.7); nuvem(-3.6, 9, 3.4, .8); nuvem(3.4, 9, 3.2, .9)
    # barraca da feira
    for x in (.95, 3.55): tubo([(x, 1.0, 0), (x, 1.0, 2.0)], .035, cheio('#c9ced9'), .010, n=4)
    for i in range(8): caixa((.98 + i * .36, .92, 2.05), (.36, 1.25, .06), cheio('#e5383b' if i % 2 else '#ffffff', .5), .012, .012, None, (16, 0, 0)); chapa([(-.18, 0), (.18, 0), (.18, -.13), (.09, -.20), (0, -.22), (-.09, -.20), (-.18, -.13)], .03, cheio('#e5383b' if i % 2 else '#ffffff', .5), .010, None, (.98 + i * .36, .29, 1.90))
    caixa((2.25, .80, .36), (2.7, .62, .72), cheio('#ffd23a'), .014, .02); caixa((2.25, .78, .745), (2.84, .74, .06), cheio('#ffffff', .5), .012, .015)
    disco((1.45, .72, .86), .25, .18, cheio('#5a5670'), .012, r2=.29); disco((1.45, .72, .955), .255, .01, cheio('#f2b632', .6), 0)
    figurante((2.16, 1.42, .10), '#e8b08a', '#5a3422', '#e5383b', '#33415e', 'feliz', -8, 1, -6, maoE=(-.36, -.42, .92), cotE=(-.36, -.10, .64), maoD=(.40, -.20, 1.02), cotD=(.42, 0, .70))
    for i, (x, z, r) in enumerate(((1.30, 1.10, .026), (1.44, 1.20, .034), (1.60, 1.12, .024), (1.56, 1.30, .020), (1.30, 1.28, .022))): ovo((x, .62, z), (r, r, r * 1.35), cheio('#f2b632', .7), .006, seg=20)
    pastel(None, (1.46, .52, 1.52), (0, -24, 0), .52, False)
    # gente travada no meio do movimento
    figurante((-1.98, 1.0, .02), '#e8b08a', '#8a4a2a', '#ff9d3c', '#5b4b8a', 'feliz', 16, 0, 6, maoE=(-.36, .02, .74), cotE=(-.34, .04, .56), maoD=(.40, -.10, .90), cotD=(.38, 0, .60), peE=(-.12, .02, 0), peD=(.26, -.42, .26))
    # bola, laranjas e pombo no ar
    ovo((-1.42, .10, .82), .15, cheio('#ffffff', .6), .012); [cola(nada((-1.42, .10, .82)), (.152,) * 3, a, e_, (.040, .040), cheio(TINTA, .3), fundo=.006) for a, e_ in ((0, 10), (52, -20), (-50, -10), (20, 62), (-24, 58), (8, -52))]
    for x, z in ((1.02, .34), (1.16, .60), (.96, .84), (1.20, 1.0)): ovo((x, .30, z), .072, cheio('#ff9d3c', .5), .010, seg=32); ovo((x + .02, .26, z + .068), (.020, .012, .010), cheio('#3ba55d'), .004, seg=12)
    b = nada((-.92, .9, 2.02), (0, -12, 0)); funde([('ovo', (0, 0, 0), (.20, .12, .11)), ('ovo', (-.18, 0, .10), (.085, .08, .08)), ('ovo', (.24, 0, .01), (.12, .07, .03))], cheio('#8d93ad', .5), .011, .014, 5, b)
    for s_ in (-1, 1): funde([('ovo', (.05, s_ * .10 - .02, .20), (.10, .03, .20), (0, 24, 0))], cheio('#a9afc6', .5), .010, .012, 4, b)
    ovo((-.215, -.075, .115), .018, aceso('#241a2e'), 0, b, seg=16); disco((-.275, 0, .085), .022, .07, cheio('#ff9d3c'), .005, b, (0, -90, 0), r2=.003, canto=0, seg=12)
    # o único que continua com cor
    CLIMA['frio'] = 0.0
    for k_, (r, al) in enumerate(((.98, .22), (.86, .30), (.75, .45))): disco((-.12, .12 - .02 * k_, 1.02), r, .004, aceso('#ffe58a', 1.05, al), 0, None, (90, 0, 0), canto=0, seg=96)
    p = pao((-.12, -.75, 0), 0, 'mastiga', (0, -4, 0), (.02, .02), fumaca=False, maoE=(-.38, -.30, .60), cotE=(-.34, -.02, .52), maoD=(.235, -.46, .80), cotD=(.36, -.10, .60), peE=(-.14, -.04, 0), peD=(.14, .02, 0))
    pastel(p, (.215, -.54, .925), (0, 18, -6), .86)
    for x, z, q in ((-.20, .80, .018), (-.25, .72, .013), (-.17, .71, .012)): ovo((-.12 + x, -1.32, z), (q, q, q * .8), cheio('#e09a35', .6), .004, seg=12)
    camera((.05, -8.6, 1.45), (.05, 0, 1.06), 116)


CENAS = {'elenco': elenco, 'chinelo': cena_chinelo, 'fusca': cena_fusca, 'pastel': cena_pastel}
if __name__ == '__main__':
    q, saida = sys.argv[1], os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; N = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    import time; t = time.time(); zerar(); CENAS[q](); t2 = time.time(); foto(saida, W, W * 9 // 16, N); print('montar', round(t2 - t, 1), 's · imagem', round(time.time() - t2, 1), 's')
