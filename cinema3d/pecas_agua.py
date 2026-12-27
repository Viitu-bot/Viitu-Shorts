"""Peças do vídeo da pia (bv002): cozinha da vó por dentro, pia com água de massinha, louças, máquina de lavar, chafariz, sachê."""
from pecas import *

AGUA, AGUA2, FUNDO = '#6FCBF2', '#A9E3FA', '#4FB4E6'
SI, CO = math.sin, math.cos
def agua_m(): return liso(AGUA, .06, coat=1)
def agua_c(): return liso(AGUA2, .06, coat=1)
def inox(): return liso('#C3CDD8', .28, .55)
def ouro(): return liso('#E9B93A', .25, .7)


# ---------- lugar ----------
def dentro_de_casa(noite=False, janela=None, porta=None, cor_='#FFDFA0', azulejo=(None, None), y0=-2.9, xf=2.0, piso=True, chao=None):
    """Cômodo da vó: piso de caquinho, parede alta, janela com céu, porta aberta para o quintal."""
    limpar(); PARES.clear(); c_ = '#A9B4F5' if noite else cor_
    if piso: caquinho(-xf, xf, y0, 1.5, chao or ['#F3E4C8', '#D9683F', '#E9B65B', '#7FBFB6'], PAL['rejunte'])
    tijolo('parede', (0, 1.6, 1.9), (5.4, .2, 3.8), massa(c_, digital=.8, escala=.6, mancha=.05), .02, torto=.014, cortes=20)
    if azulejo[0] is not None:
        z0, z1 = azulejo; lados(z0, z1)
    else:
        tijolo('barrado', (0, 1.495, .42), (5.4, .03, .84), massa('#2C7FC4' if noite else '#1F8FA3', digital=.8, escala=.6, mancha=.05), .012, torto=.008, cortes=20); tijolo('friso', (0, 1.488, .86), (5.4, .045, .05), massa(PAL['friso']), .016, torto=.006, cortes=16)
    luz(noite)
    A = ('parede', 'azul', 'barrado', 'friso', 'junta', 'florz')
    if janela:
        jx, jz = janela; fura(A, (jx, 1.55, jz), (.92, .8, .74)); CR = massa('#FFF6E4')
        for (dx, dz, w, h) in ((0, .40, 1.04, .08), (0, -.40, 1.12, .09), (-.48, 0, .08, .8), (.48, 0, .08, .8), (0, 0, .035, .74), (0, .06, .88, .035)): tijolo('jan', (jx + dx, 1.46, jz + dz), (w, .14 if w > .05 and h > .05 else .05, h), CR, .016)
        if noite: bola('lua', (jx + .18, 3.0, jz + .22), (.13, .04, .13), emissao('#FFF3C4', .95))
        else: nuvem(jx - .15, 3.4, jz + .12, .55)
        for s in (-1, 1):
            for k in range(3): bolha('cortina', [((jx + s * (.44 - k * .085), 1.415 - .012 * (k % 2), jz + .30), (jx + s * (.47 - k * .055), 1.415, jz - .16), .050, .036)], massa(('#F2668B', '#F78DA8')[k % 2]), .013, 4)
        rolinho('varao', [(jx - .62, 1.40, jz + .43), (jx, 1.40, jz + .44), (jx + .62, 1.40, jz + .43)], .016, ouro())
    if porta is not None:
        fura(A, (porta, 1.55, .95), (.86, .8, 1.90)); CR = massa('#FFF6E4')
        for s in (-1, 1): tijolo('bat', (porta + s * .47, 1.46, .95), (.09, .16, 1.98), CR, .02)
        tijolo('bat', (porta, 1.46, 1.95), (1.03, .16, .10), CR, .02)
    return A


def lados(z0, z1, y=1.492, q=.24, x0=-2.0, x1=2.0):
    """Faixa de azulejo branco com florzinha."""
    tijolo('azul', (0, y, (z0 + z1) / 2), (5.4, .03, z1 - z0), massa('#F7FBFA', digital=.3, brilho=.7, mancha=.02), .008, torto=.004, cortes=16); J = massa('#BFD9DC', digital=0, brilho=.2); n = round((z1 - z0) / q)
    for k in range(1, n): tijolo('junta', (0, y - .014, z0 + k * (z1 - z0) / n), (5.4, .010, .012), J, .002, cortes=0, torto=0)
    m = int((x1 - x0) / q)
    for i in range(m + 1): tijolo('junta', (x0 + i * q, y - .014, (z0 + z1) / 2), (.012, .010, z1 - z0), J, .002, cortes=0, torto=0)
    for i in range(m):
        for k in range(n):
            if (i + 2 * k) % 4 == 0:
                cx, cz = x0 + (i + .5) * q, z0 + (k + .5) * (z1 - z0) / n
                for a in range(4): bola('florz', (cx + CO(a * math.pi / 2 + .78) * .036, y - .018, cz + SI(a * math.pi / 2 + .78) * .036), (.030, .008, .030), massa('#3C78C8', digital=0), seg=12)
                bola('florz', (cx, y - .024, cz), (.020, .008, .020), massa('#F4B92E', digital=0), seg=12)


PX, PZ = 0, .70          # meio da cuba e altura da bancada
def pia(x=0, larg=2.6, z=PZ, aberta=True, y=(.86, 1.49), cuba=(.76, .47), cy=1.16, cortina=True, solta=False):
    """Bancada com cuba de inox, cortininha florida e torneira dourada que passa por cima da cabeça do gato. Devolve o vazio da pia."""
    g = vazio('pia', (x, 0, 0)); T_ = massa('#EFE7DA', digital=.4, brilho=.7); a, b = cuba; y0, y1 = y; e = .09
    for s in (-1, 1): w = larg / 2 - a / 2; tijolo('tampo', (s * (a / 2 + w / 2), (y0 + y1) / 2, z - e / 2), (w, y1 - y0, e), T_, .022, pai=g, semente=s + 2)
    tijolo('tampo', (0, (y0 + cy - b / 2) / 2, z - e / 2), (a + .04, cy - b / 2 - y0, e), T_, .022, pai=g); tijolo('tampo', (0, (y1 + cy + b / 2) / 2, z - e / 2), (a + .04, y1 - cy - b / 2, e), T_, .016, pai=g)
    I = inox(); pf = .20; tijolo('cuba', (0, cy, z - pf), (a, b, .02), I, .004, pai=g, cortes=0, torto=0)
    for s in (-1, 1): tijolo('cuba', (s * a / 2, cy, z - pf / 2 + .005), (.02, b, pf), I, .004, pai=g, cortes=0, torto=0); tijolo('cuba', (0, cy + s * b / 2, z - pf / 2 + .005), (a, .02, pf), I, .004, pai=g, cortes=0, torto=0)
    rolinho('labio', [(-a / 2, cy - b / 2, 0), (-a / 2, cy - b / 2, 0), (a / 2, cy - b / 2, 0), (a / 2, cy - b / 2, 0), (a / 2, cy + b / 2, 0), (a / 2, cy + b / 2, 0), (-a / 2, cy + b / 2, 0), (-a / 2, cy + b / 2, 0)], .018, I, g, fechado=True, loc=(0, 0, z + .006))
    if cortina:
        for s in (-1, 1):
            w = larg / 2 - .42; tijolo('armario', (s * (.42 + w / 2), y0 + .30, (z - e) / 2 + .03), (w, .5, z - e - .06), massa('#3F83C9'), .02, pai=g); n = max(1, round(w / .46))
            for k in range(n): cx = s * (.42 + (k + .5) * w / n); tijolo('portinha', (cx, y0 + .045, (z - e) / 2 + .03), (w / n - .05, .03, z - e - .16), massa('#5B9BD5'), .016, pai=g); bola('puxador', (cx - s * (w / n * .32), y0 + .01, .44), .024, ouro(), g)
        rolinho('varalp', [(-.42, y0 + .04, z - e - .035), (0, y0 + .035, z - e - .04), (.42, y0 + .04, z - e - .035)], .010, ouro(), g); CT = [massa('#E8506A'), massa('#F2768C')]
        for k in range(9): bolha('cortinap', [((-.37 + k * .0925, y0 + .055 - .012 * (k % 2), z - e - .06), (-.37 + k * .0925 + .006 * SI(k * 2), y0 + .055, .07), .046, .056)], CT[k % 2], .014, 4, g)
        for k in range(12): bola('poap', (-.36 + (k * .155) % .74, y0 - .004, .14 + (k * .137) % .40), (.017, .010, .017), massa('#FFF6E4', digital=0), g, seg=10)
    TN = ouro(); ty = cy + b / 2 + .055
    prato('tbase', (0, ty, z + .03), .055, .06, TN, g, chanfro=.014); rolinho('tcano', [(0, ty, z + .04), (0, ty, z + .30), (0, ty, z + .62), (0, ty - .02, z + .80), (0, ty - .16, z + .855), (0, cy + .03, z + .82), (0, cy + .01, z + .72)], .034, TN, g); prato('tbico', (0, cy + .01, z + .715), .044, .06, TN, g, chanfro=.010)
    for s, c in ((-1, '#D8343B'), (1, '#2D7FC1')):
        prato('treg', (s * .20, ty, z + .05), .028, .10, TN, g, chanfro=.008); q = vazio('torn', (s * .20, ty, z + .115), g)
        for a_ in (0, 90): rolinho('tcruz', [(-.055, 0, 0), (0, 0, .004), (.055, 0, 0)], .017, TN, q, rot=(0, 0, a_ + 20))
        bola('tbot', (0, 0, .012), (.026, .026, .016), massa(c, digital=0, brilho=.7), q)
    g['bico'] = (x, cy + .01, z + .69); return g


def fio(p0, p1, r=.026, n=3, abre=1.35, pai=None):
    """Fio d'água de massinha: n versões tortas que se revezam (parece correr)."""
    V = []; rd = random.Random(7)
    for k in range(n):
        g = vazio('fio', (0, 0, 0), pai); m = 7; pts = [tuple(Vector(p0).lerp(Vector(p1), j / m) + Vector((rd.uniform(-1, 1) * .010, rd.uniform(-1, 1) * .008, 0)) * (0 < j)) for j in range(m + 1)]
        rolinho('fioa', pts, r, agua_m(), g, raios=[.95] + [rd.uniform(.80, 1.12) for _ in range(m - 1)] + [abre]); rolinho('fiob', [(x - r * .45, y - r * .62, z) for x, y, z in pts[1:-1]], r * .34, agua_c(), g, raios=[.3] + [rd.uniform(.6, 1.1) for _ in range(m - 3)] + [.3]); V.append(g)
    return V


def corre(V, t, liga=True):
    k = int(t * 12 + .5) % len(V)
    for i, g in enumerate(V):
        for o in g.children_recursive: o.hide_render = not (liga and i == k)


def molhado(gt, topo=.150, n=3):
    """Água caindo na cabeça do gato: capa em cima, fitas pela testa e bochecha. Presa na cabeça."""
    V = []; h = gt['cabeca']; rd = random.Random(4)
    for k in range(n):
        g = vazio('fio', (0, 0, 0), h); w = lambda a=.006: rd.uniform(-a, a)
        bolha('capa', [((0, .01, topo - .012), (.078 + w(), .070, .020)), ((0, .01, topo + .008), (.034, .034, .022))], agua_m(), .008, 4, g, mao=.006, semente=k)
        for s in (-1, 1):
            rolinho('fita', [(s * .045, -.050, topo - .008), (s * (.088 + w()), -.088, .090 + w()), (s * (.128 + w()), -.092, .020 + w()), (s * (.138 + w()), -.088, -.050), (s * (.120 + w()), -.092, -.115), (s * .112, -.090, -.175 - .02 * k)], .021, agua_m(), g, raios=[1.1, 1, .95, 1.1, .9, .35])
            rolinho('fita', [(s * .030, .050, topo - .008), (s * .115, .060, .100 + w()), (s * (.160 + w()), .050, .010), (s * .165, .045, -.10)], .020, agua_m(), g, raios=[1, 1, 1, .4])
        rolinho('fita', [(0, -.055, topo - .010), (w(), -.106, .108), (w(), -.128, .066 + w()), (w(), -.146, .030)], .015, agua_c(), g, raios=[1.1, 1, .9, .35]); V.append(g)
    return V


def respingo(n, centro, forca=1.0, r=.024, semente=2, cima=1.0):
    rd = random.Random(semente); L = []
    for i in range(n):
        a = math.tau * i / n + rd.uniform(-.2, .2); L.append((bola('part', (0, 0, -9), r * rd.uniform(.6, 1.25), agua_m() if i % 3 else agua_c(), seg=10), centro, a, forca * rd.uniform(.5, 1.0), cima * rd.uniform(1.2, 2.3)))
    return L


def espirra(L, t, t0, chao=None, g=6.0):
    for o, c, a, v, vz in L:
        u = t - t0; z = c[2] + vz * u - g / 2 * u * u; on = 0 <= u and z > (c[2] - .5 if chao is None else chao); o.hide_render = not on; o.location = (c[0] + CO(a) * v * u, c[1] + SI(a) * v * u * .7, z)


def onda(loc, r, n=2, pai=None):
    """Rodelas claras na água parada."""
    return [rolinho('onda', [(CO(a) * r * (.35 + .3 * k), SI(a) * r * (.35 + .3 * k), 0) for a in [j * math.tau / 14 for j in range(14)]], .0045 + r * .008, agua_c(), pai, fechado=True, loc=loc) for k in range(n)]


def mexe(L, t, v=1.6):
    for i, o in enumerate(L): u = (t * v + i / len(L)) % 1; o.scale = (.45 + .85 * u, .45 + .85 * u, max(.05, 1 - u))


# ---------- potes e louças ----------
def pote(loc, vira=0, e=1.0, nome='PETISCO', agua=True, pai=None):
    """O pote roxo de orelhinha com o nome do gato."""
    g = vazio('pote', loc, pai, (0, 0, vira), e); q = potinho((0, 0, 0), racao=False, vira=180); q.parent = g; L = []
    if agua: prato('aguap', (0, 0, .092), .100, .010, agua_m(), g, chanfro=.003); g['onda'] = 1
    n = len(nome or '')
    for i, c in enumerate(nome or ''):
        a = (i - (n - 1) / 2) * math.radians(14.5); L.append(letras(c, (SI(a) * .147, -CO(a) * .147, .040), .060, massa('#FFF6E4', digital=0), FONTE, (74, 0, math.degrees(a)), .0022, g))
    return g, L


def xicara(loc, e=1.0, vira=0, pai=None, pires=True, agua=True, corpo=True):
    """Xícara de visita: louça branca com flor rosa e filete dourado (funda)."""
    g = vazio('xicara', loc, pai, (0, 0, vira), e); L = massa('#FFFDF6', digital=0, brilho=.85, mancha=.01, calombo=.3); O = ouro()
    if pires: prato('pires', (0, 0, .012), .17, .022, L, g, r2=.21, chanfro=.008); rolinho('filp', [(CO(a) * .205, SI(a) * .205, .024) for a in [j * math.tau / 16 for j in range(16)]], .006, O, g, fechado=True)
    bm = bmesh.new(); N_ = 40; prof = [(.070, .024), (.105, .040), (.132, .090), (.145, .160), (.152, .235), (.140, .235), (.132, .160), (.118, .095), (.090, .056), (.0, .050)]; an = []
    for r, z in prof: an.append([bm.verts.new((CO(j * math.tau / N_) * r, SI(j * math.tau / N_) * r, z)) for j in range(N_)] if r else [bm.verts.new((0, 0, z))])
    for A, B in zip(an, an[1:]):
        for j in range(N_):
            if len(B) > 1: bm.faces.new((A[j], A[(j + 1) % N_], B[(j + 1) % N_], B[j]))
            else: bm.faces.new((A[j], A[(j + 1) % N_], B[0]))
    from massinha import _obj
    me = bpy.data.meshes.new('xic'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); _obj('xic', me, L, g)
    rolinho('filx', [(CO(a) * .147, SI(a) * .147, .238) for a in [j * math.tau / 16 for j in range(16)]], .0085, O, g, fechado=True); rolinho('asax', [(.140, 0, .195), (.205, 0, .205), (.228, 0, .145), (.190, 0, .085), (.125, 0, .080)], .015, L, g)
    for a0 in (-90, 30, 150):
        a = R(a0); c = Vector((CO(a) * .145, SI(a) * .145, .140)); t_ = Vector((-SI(a), CO(a), 0))
        for k in range(5): q = c + t_ * CO(k * math.tau / 5) * .026 + Vector((0, 0, SI(k * math.tau / 5) * .026)); bola('petala', tuple(q), .0175, massa('#F2668B', digital=0), g, seg=12)
        bola('petala', tuple(c * 1.03), .014, massa('#F4B92E', digital=0), g, seg=12)
        for s in (-1, 1): bola('folhax', tuple(c + t_ * s * .056 + Vector((0, 0, -.022))), (.020, .020, .011), massa('#4FA45A', digital=0), g, seg=12)
    if agua: prato('aguap', (0, 0, .200), .134, .010, agua_m(), g, chanfro=.003)
    return g


def travessa(loc, e=1.0, vira=0, agua=True, pai=None, cheia=0):
    """Travessa de louça larga e rasa, borda azul e peixinho pintado. agua = objeto solto para subir e descer."""
    g = vazio('travessa', loc, pai, (0, 0, vira), e); L = massa('#FFFDF6', digital=0, brilho=.85, mancha=.01, calombo=.3); AZ = massa('#2D7FC1', digital=0, brilho=.7)
    prato('tvb', (0, 0, .030), .270, .060, L, g, r2=.345, chanfro=.014); [rolinho('tvr', [(CO(a) * r, SI(a) * r, z) for a in [j * math.tau / 20 for j in range(20)]], w, m, g, fechado=True) for r, z, w, m in ((.340, .070, .022, L), (.352, .078, .010, AZ))]
    for k in range(10): a = k * math.tau / 10 + .16; bola('tvp', (CO(a) * .322, SI(a) * .322, .036), (.022, .022, .016), AZ, g, seg=12)
    a = prato('aguat', (0, 0, .072 + cheia), .318, .012, agua_m(), g, chanfro=.004, seg=64); a.hide_render = not agua; g['agua'] = a.name; return g


def tigela(loc, e=1.0, pai=None, hexa='#E8506A', graos=26):
    g = vazio('tigela', loc, pai, esc=e); m = massa(hexa, digital=0, brilho=.65); prato('tgb', (0, 0, .045), .155, .090, m, g, r2=.130, chanfro=.016); rolinho('tgr', [(CO(a) * .118, SI(a) * .118, .090) for a in [k * math.tau / 14 for k in range(14)]], .015, m, g, fechado=True); rd = random.Random(6); GR = massa('#A8703C', digital=0); GR2 = massa('#8E5A2C', digital=0)
    bolha('monte', [((0, 0, .080), (.112, .112, .050))], GR2, .012, 3, g)
    for k in range(graos): a = rd.uniform(0, math.tau); r = .100 * math.sqrt(rd.random()); grao((CO(a) * r, SI(a) * r, .128 - r * r * 3.2), g, rd.uniform(0, 180), GR if k % 2 else GR2)
    return g


def grao(loc, pai=None, giro=0, m=None, e=1.0):
    """Grão de ração em forma de peixinho/cruz."""
    m = m or massa('#A8703C', digital=0); g = vazio('grao', loc, pai, (0, 0, giro), e); prato('gr', (0, 0, 0), .024, .018, m, g, chanfro=.005, seg=16); prato('gr', (.026, 0, 0), .015, .016, m, g, chanfro=.004, seg=3, rot=(0, 0, 180)); return g


def tufo(loc, pai=None, e=1.0, m='#5A3C30', semente=1):
    """Bolinho de pelo."""
    g = vazio('tufop', loc, pai, esc=e); rd = random.Random(semente)
    for k in range(9): a = rd.uniform(0, 6.28); r = rd.uniform(.02, .05); rolinho('pelo', [(CO(a) * r, SI(a) * r, 0), (CO(a + 1.2) * r * 1.3, SI(a + 1.2) * r * 1.3, .012), (CO(a + 2.4) * r, SI(a + 2.4) * r, .016), (CO(a + 3.6) * r * 1.2, SI(a + 3.6) * r * 1.2, .004)], .0045, massa(m, digital=0), g)
    return g


# ---------- móveis e máquinas ----------
def cristaleira(loc, brilho=True):
    """Armário de louça com duas portas de vidro. Devolve (vazio, [porta esq, porta dir])."""
    g = vazio('cristaleira', loc); M = massa('#8A4B32'); M2 = massa('#A9623F'); W, H, P = 1.10, 1.75, .40
    tijolo('ct', (0, P / 2, H / 2), (W, .05, H), massa('#FFE9B8'), .01, pai=g)
    for s in (-1, 1): tijolo('ct', (s * W / 2, 0, H / 2), (.07, P, H), M, .02, pai=g)
    for z in (.04, H): tijolo('ct', (0, -.01, z), (W + .10, P + .06, .09), M, .025, pai=g)
    tijolo('ctg', (0, 0, .26), (W, P, .36), M, .02, pai=g); [tijolo('gav', (s * .26, -P / 2 - .01, .26), (.46, .03, .26), M2, .02, pai=g) for s in (-1, 1)]; [bola('puxador', (s * .26, -P / 2 - .04, .26), .024, ouro(), g) for s in (-1, 1)]
    for z in (.84, 1.26): tijolo('prat', (0, .02, z), (W - .08, P - .08, .035), M2, .01, pai=g)
    for z, L in ((.86, (-.32, .32)), (1.28, (-.34, 0, .34))):
        for k, x in enumerate(L):
            if (k + (z > 1)) % 2: jarro((x, .05, z), g, .62)
            else: prato('ptd', (x, .10, z + .15), .135, .02, massa(('#F7FBFA', '#CDE7F5', '#FADADD')[k % 3], digital=0, brilho=.8), g, rot=(78, 0, 0)); prato('ptd', (x, .085, z + .15), .075, .02, massa(('#2D7FC1', '#F4B92E', '#E8506A')[k % 3], digital=0, brilho=.8), g, rot=(78, 0, 0))
    tijolo('coroa', (0, -.02, H + .10), (W * .7, .20, .13), M, .05, pai=g); D = []
    for s in (-1, 1):
        q = vazio('portac', (s * W / 2, -P / 2 - .02, 0), g); D.append(q)
        for (dx, z, w, h) in ((-.26, 1.665, .52, .07), (-.26, .515, .52, .07), (-.035, 1.09, .07, 1.15), (-.485, 1.09, .07, 1.15)): tijolo('ctp', (s * dx, 0, z), (w, .045, h), M, .014, pai=q)
        bola('puxador', (-s * .485, -.04, 1.06), .024, ouro(), q)
    if brilho:
        l = bpy.data.lights.new('dentro', 'AREA'); l.size = .7; l.energy = 0; l.color = (1, .78, .36); o = bpy.data.objects.new('dentro', l); bpy.context.scene.collection.objects.link(o); o.parent = g; o.location = (0, -.10, 1.5); olhar(o, (loc[0], loc[1] - 2.0, .9)); g['luz'] = l.name
    return g, D


def jarro(loc, pai=None, e=1.0):
    g = vazio('jarro', loc, pai, esc=e); m = massa('#F2668B', digital=0, brilho=.8); bolha('jr', [((0, 0, .11), (.10, .10, .11)), ((0, 0, .18), (0, 0, .30), .06, .052), ((0, 0, .32), (.075, .075, .018))], m, .010, 5, g); rolinho('jas', [(.08, 0, .10), (.15, 0, .16), (.13, 0, .26), (.055, 0, .28)], .014, m, g); return g


def maquina(loc, rot=0):
    """Máquina de lavar de porta redonda. Devolve (vazio, tambor que gira)."""
    g = vazio('maquina', loc, rot=(0, 0, rot)); B_ = massa('#F4F7FA', digital=.3, brilho=.7); tijolo('mq', (0, 0, .47), (.82, .66, .94), B_, .06, pai=g); tijolo('mqp', (0, -.335, .85), (.76, .03, .13), massa('#C9D6E4', digital=0), .012, pai=g)
    prato('mqb', (.27, -.36, .85), .042, .05, massa('#2D7FC1', digital=0), g, rot=(90, 0, 0)); [bola('mql', (-.28 + k * .07, -.355, .85), .015, emissao(c, .9), g, seg=10) for k, c in enumerate(('#5CE07A', '#FFD23F', '#FF5A6E'))]
    rolinho('mqa', [(CO(a) * .255, -.35, .43 + SI(a) * .255) for a in [k * math.tau / 20 for k in range(20)]], .040, inox(), g, fechado=True); prato('mqf', (0, -.335, .43), .235, .02, massa('#3A5A7E', digital=0, brilho=.8), g, rot=(90, 0, 0)); t = vazio('tambor', (0, -.355, .43), g)
    for k, c in enumerate(('#F2668B', '#F4B92E', '#7CC75B', '#FFF6E4', '#E0563C')): a = k * math.tau / 5; bolha('roupam', [((CO(a) * .12, 0, SI(a) * .12), (.075, .022, .055)), ((CO(a + .5) * .15, 0, SI(a + .5) * .15), (.05, .018, .04))], massa(c), .010, 4, t, mao=.015, semente=k)
    for k in range(9): bola('bolhas', (CO(k * .7) * (.08 + .015 * k), -.012, SI(k * .7) * (.08 + .012 * k)), .020 + .004 * (k % 3), liso('#F4FCFF', .1, coat=1), t, seg=12)
    return g, t


def chafariz(loc, e=1.0, pai=None, n=3, topo=True):
    """Chafariz de praça de três andares. Devolve (vazio, versões da água)."""
    g = vazio('chafariz', loc, pai, esc=e); P_ = massa('#D9D2C6', digital=.8); P2 = massa('#C4BBAC'); prato('ch', (0, 0, .11), .78, .22, P_, g, r2=.86, chanfro=.03); rolinho('chr', [(CO(a) * .84, SI(a) * .84, .23) for a in [k * math.tau / 24 for k in range(24)]], .052, P2, g, fechado=True); prato('cha', (0, 0, .215), .79, .03, agua_m(), g)
    for z0, z1, r in ((.2, .72, .46), (.72, 1.12, .27)): bolha('chc', [((0, 0, z0), (0, 0, z1 - .06), .095, .070), ((0, 0, (z0 + z1) / 2), (.12, .12, .06))], P2, .014, 5, g); prato('ch', (0, 0, z1), r * .55, .12, P_, g, r2=r, chanfro=.02); rolinho('chr', [(CO(a) * r, SI(a) * r, z1 + .06) for a in [k * math.tau / 20 for k in range(20)]], .032, P2, g, fechado=True); prato('cha', (0, 0, z1 + .052), r - .02, .02, agua_m(), g)
    if topo: bolha('cht', [((0, 0, 1.12), (0, 0, 1.30), .055, .045), ((0, 0, 1.36), (.075, .075, .085))], P2, .012, 5, g)
    V = []
    for k in range(n):
        v = vazio('fio', (0, 0, 0), g); V.append(v); rd = random.Random(k)
        for r, zt, zb, r2, m in ((.27, 1.20, .78, .37, 9), (.46, .80, .24, .62, 12)):
            for j in range(m): a = (j + k * .33) * math.tau / m; q = rd.uniform(.94, 1.06); rolinho('fioa', [(CO(a) * r * .92, SI(a) * r * .92, zt), (CO(a) * r * 1.14 * q, SI(a) * r * 1.14 * q, zt + .01), (CO(a) * r2 * q, SI(a) * r2 * q, (zt + zb) / 2), (CO(a) * r2 * q * 1.04, SI(a) * r2 * q * 1.04, zb)], .022, agua_m() if j % 3 else agua_c(), v, raios=[.8, 1, 1.05, 1.4])
        for j in range(7): a = (j + k * .33) * math.tau / 7; rolinho('fioa', [(0, 0, 1.40), (CO(a) * .06, SI(a) * .06, 1.60), (CO(a) * .16, SI(a) * .16, 1.58), (CO(a) * .22, SI(a) * .22, 1.24)], .017, agua_c() if j % 2 else agua_m(), v, raios=[1, 1, 1, 1.3])
    return g, V


def sache(loc, e=1.0, rot=(0, 0, 0), pai=None):
    """Sachê de comida úmida com um peixe desenhado (sem marca)."""
    g = vazio('sache', loc, pai, rot, e); V_ = massa('#7CC75B', digital=.2, brilho=.75); bolha('scb', [((0, 0, .17), (.145, .052, .175)), ((0, 0, .05), (.135, .034, .05)), ((0, 0, .29), (.135, .032, .05))], V_, .010, 5, g)
    for z in (.0, .345): tijolo('scd', (0, 0, z), (.29, .014, .045), massa('#5BA63E', digital=0, brilho=.75), .005, pai=g, cortes=4)
    prato('scr', (0, -.046, .175), .095, .016, massa('#FFF6E4', digital=0), g, rot=(90, 0, 0), chanfro=.004); LA = massa('#F0701F', digital=0); bola('scp', (-.012, -.058, .175), (.052, .010, .030), LA, g, seg=20); prato('scp', (.048, -.058, .175), .030, .016, LA, g, seg=3, rot=(90, 0, 180), chanfro=.004); bola('scp', (-.034, -.067, .182), .007, massa(ESC, digital=0), g, seg=8); return g


def caixa_areia(loc, e=1.0, vira=0):
    g = vazio('caixaa', loc, rot=(0, 0, vira), esc=e); A_ = massa('#12A5A0', digital=.3, brilho=.6)
    tijolo('cxf', (0, 0, .03), (1.0, .74, .06), A_, .02, pai=g)
    for s in (-1, 1): tijolo('cxl', (s * .50, 0, .13), (.05, .78, .24), A_, .02, pai=g); tijolo('cxl', (0, s * .37, .13 if s > 0 else .10), (1.02, .05, .24 if s > 0 else .18), A_, .02, pai=g)
    bolha('areia', [((x, y, .10), (.20, .17, .06)) for x in (-.32, -.1, .12, .33) for y in (-.20, 0, .20)], massa('#E6D3B3', digital=0, brilho=.15), .022, 4, g, mao=.030); return g


def filtro(loc, pai=None, e=1.0):
    """Filtro de barro: toda cozinha de vó tem."""
    g = vazio('filtro', loc, pai, esc=e); M = massa('#C8603A', brilho=.3); prato('fb', (0, 0, .13), .125, .25, M, g, r2=.135, chanfro=.02); prato('fb', (0, 0, .36), .135, .20, M, g, r2=.125, chanfro=.02); rolinho('fbr', [(CO(a) * .137, SI(a) * .137, .258) for a in [k * math.tau / 14 for k in range(14)]], .014, M, g, fechado=True); prato('fbt', (0, 0, .475), .130, .03, M, g, chanfro=.01); bola('fbp', (0, 0, .505), .026, M, g); rolinho('fbtor', [(0, -.12, .07), (0, -.175, .07), (0, -.180, .045)], .014, massa('#2D7FC1', digital=0), g); return g


def geladeira(loc, pai=None):
    g = vazio('geladeira', loc, pai); M = massa('#F6A9BC', digital=.3, brilho=.7); tijolo('ge', (0, 0, .50), (.72, .60, 1.0), M, .07, pai=g); tijolo('ge', (0, 0, 1.29), (.72, .60, .54), M, .07, pai=g)
    for z, h in ((.78, .26), (1.22, .20)): tijolo('gep', (-.27, -.33, z), (.035, .04, h), inox(), .012, pai=g, cortes=0)
    for x, z, c in ((.12, 1.36, '#F4B92E'), (.22, 1.22, '#7CC75B'), (.02, .82, '#2D7FC1'), (.20, .74, '#E8344A')): bola('ima', (x, -.305, z), (.034, .016, .034), massa(c, digital=0), g, seg=12)
    return g


def lupa(loc, r=.24, rot=(0, 0, 0), pai=None):
    g = vazio('lupa', loc, pai, rot); rolinho('la', [(CO(a) * r, 0, SI(a) * r) for a in [k * math.tau / 20 for k in range(20)]], .030, massa('#D8343B', digital=0, brilho=.7), g, fechado=True); rolinho('lc', [(0, 0, -r - .02), (0, 0, -r - .16), (0, 0, -r - .34)], .038, massa('#5B3B3A', digital=0), g); return g


def oculos_sol(cab_, y=-.150, z=.030, e=1.0, hexa='#1A1520'):
    """Óculos escuro de chefão."""
    g = vazio('oculos', (0, y, z), cab_, esc=e); m = liso(hexa, .08, coat=1)
    for s in (-1, 1): bolha('oc', [((s * .062, 0, 0), (.054, .012, .040)), ((s * .070, 0, .018), (.052, .012, .022))], m, .006, 4, g, mao=0); rolinho('och', [(s * .108, .004, .022), (s * .150, .060, .026), (s * .160, .130, .022)], .007, m, g)
    rolinho('ocp', [(-.02, -.004, .014), (0, -.008, .020), (.02, -.004, .014)], .008, m, g); return g


def chapeu(cab_, z=.135, e=1.0, hexa='#2A2431', faixa='#D8343B', y=.02):
    g = vazio('chapeu', (0, y, z), cab_, (-6, 0, 0), e); M = massa(hexa, brilho=.3); prato('chb', (0, 0, 0), .200, .022, M, g, chanfro=.008).scale = (1, .92, 1); bolha('chc_', [((0, 0, .02), (0, 0, .10), .115, .100), ((0, 0, .125), (.092, .085, .030))], M, .010, 4, g); rolinho('chf', [(CO(a) * .118, SI(a) * .118, .030) for a in [k * math.tau / 14 for k in range(14)]], .015, massa(faixa, digital=0), g, fechado=True); return g


def coroa(cab_, z=.150, e=1.0, y=.02):
    g = vazio('coroa', (0, y, z), cab_, (-4, 0, 6), e); O = ouro(); rolinho('cor_', [(CO(a) * .085, SI(a) * .085, 0) for a in [k * math.tau / 14 for k in range(14)]], .018, O, g, fechado=True)
    for k in range(7): a = k * math.tau / 7 - math.pi / 2; bolha('corp', [((CO(a) * .085, SI(a) * .085, .01), (CO(a) * .096, SI(a) * .096, .078), .024, .008)], O, .006, 2, g, mao=0); bola('corj', (CO(a) * .098, SI(a) * .098, .088), .014, massa(('#E8344A', '#2D7FC1', '#7CC75B')[k % 3], digital=0, brilho=.8), g, seg=12)
    return g


def guardanapo(pai, loc=(0, -.165, .330), e=1.0):
    g = vazio('guard', loc, pai, (12, 0, 0), e); bolha('gn', [((0, 0, 0), (0, -.02, -.12), .060, .020), ((-.05, 0, .01), (.03, .02, .02)), ((.05, 0, .01), (.03, .02, .02))], massa('#FFFFFF', digital=0), .008, 4, g); return g


def ferradura(x, z, y=-.6, e=1.0): return vazio('nada', (x, y, z), esc=e)


def xis(loc, e=1.0, hexa='#E0242C'):
    g = vazio('xis', loc, esc=e); VM = massa(hexa, digital=.3, brilho=.6); [rolinho('x', [(-s * .42, 0, .42), (0, 0, 0), (s * .42, 0, -.42)], .12, VM, g) for s in (1, -1)]; return g


def poof(o, on):
    for q in (o, *o.children_recursive): q.hide_render = not on
