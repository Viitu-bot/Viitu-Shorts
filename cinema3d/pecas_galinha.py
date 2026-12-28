"""Peças do vídeo da galinha (bv005): a Cocada e as amigas, ovo (inteiro, trincado, de madeira), ninho, galinheiro, cobra, lanterna, binóculo."""
from pecas_coelho import *

BRANCO, CRISTA, BICO, GEMA = '#FFFAF0', '#E5383B', '#F28A1C', '#FFD21F'
AMIGAS = dict(ruiva='#C9713A', preta='#4A4152', mel='#E9B65B', cinza='#A9B4C2')


# ---------- a galinha ----------
def galinha(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.16, boca='reta', pose='pe', cor_=BRANCO, colar='#F2668B', e=1.0, pai=None, leve=False):
    """Galinha de cara de santa. Bico para -Y. 'pe' (com pernas) · 'ninho' (sentada, sem pernas). Asa é mão: asa(T, lado, abre).
    leve=True = menos detalhe, para as que ficam no fundo."""
    vx = .014 if leve else .0105; P_, V_, B_ = feltro(cor_), massa(CRISTA, digital=.3, brilho=.55), massa(BICO, digital=0, brilho=.65); z = vazio('galinha', loc, pai, (0, 0, vira), e); c = vazio('gntronco', (0, 0, .175 if pose == 'pe' else -.015), z); AS, PN = {}, {}
    cp = bolha('gncorpo', [((0, .060, .205), (.205, .235, .185)), ((0, -.065, .190), (.172, .165, .165)), ((0, -.100, .26), (0, -.128, .405), .128, .088)], P_, vx, 9, c, mao=.006)
    RB = vazio('gnrabo', (0, .225, .300), c, (16, 0, 0))
    for i in range(5):
        a = (i - 2) * 24; q = vazio('pena', (0, .008 * abs(i - 2), 0), RB, (0, a, 0)); o = bolha('gnpena', [((0, 0, -.04), (0, 0, .165 - .012 * abs(i - 2)), .036, .056)], P_ if i % 2 == 0 else feltro('#F3DCC2' if cor_ == BRANCO else cor_), vx, 5, q, mao=0); o.scale = (1, .45, 1)
    if pose == 'pe':
        for s in (1, -1):
            bolha('gncoxa', [((s * .078, .030, .085), (.070, .085, .080))], P_, vx, 5, c, mao=0); q = PN[s] = vazio('perna', (s * .078, .020, .055), c)
            rolinho('gncan', [(0, 0, 0), (s * .004, .006, -.110), (s * .006, 0, -.212)], .0165, B_, q)
            for a in (-34, 0, 34): rolinho('gndedo', [(s * .006, 0, -.208), (s * .006 + SI(R(a)) * .055, -CO(R(a)) * .055, -.205), (s * .006 + SI(R(a)) * .098, -CO(R(a)) * .098, -.216)], .0145, B_, q, raios=[1, 1, .55])
            rolinho('gndedo', [(s * .006, 0, -.208), (s * .006, .055, -.214)], .0135, B_, q, raios=[1, .55])
    for s in (1, -1):
        g = AS[s] = vazio('asa', (s * .168, -.030, .285), c, (0, s * -6, 0)); o = bolha('gnasa', [((0, .005, -.005), (0, .070, -.105), .060, .068), ((0, .070, -.095), (0, .185, -.095), .045, .020), ((0, .060, -.125), (0, .165, -.145), .042, .020), ((0, .040, -.145), (0, .125, -.190), .038, .020)], P_, vx, 5, g, mao=0); o.scale = (.52, 1, 1); o.location = (s * .012, 0, 0)
    if colar:
        MC = massa(colar, digital=0, brilho=.8)
        for i in range(17):
            a = i * math.tau / 17; bola('gnconta', (CO(a) * .124, -.112 + SI(a) * .122, .318 + .030 * SI(a)), .0185, MC, c, seg=14)
    h = vazio('cabeca', (0, -.130, .430), c, cabeca); T = dict(raiz=z, tronco=c, cabeca=h, olhos=[], palp=[], asas=AS, pernas=PN, corpo=cp, rabo=RB, bocas={})
    T['cranio'] = bolha('gncranio', [((0, .008, .050), (.118, .114, .112)), *[((s * .052, -.034, .010), (.062, .064, .054)) for s in (1, -1)]], P_, vx * .9, 8, h, mao=.003)
    T['crista'] = vazio('crista', (0, .000, .150), h)
    bolha('gncrista', [((x, y, zz), r) for x, y, zz, r in ((0, -.052, .008, .028), (.006, -.012, .034, .036), (-.004, .036, .038, .035), (.002, .078, .010, .028))] + [((0, -.05, -.012), (0, .08, -.012), .020, .020)], V_, .0075, 4, T['crista'], mao=0)
    bolha('gnbico', [((0, -.090, .022), (0, -.190, -.004), .040, .009), ((0, -.088, .012), (.046, .030, .022))], B_, .0055, 5, h, mao=0); qx = T['queixo'] = vazio('queixo', (0, -.088, -.004), h); bolha('gnbicob', [((0, -.004, -.008), (0, -.066, -.014), .028, .008)], massa('#E07F16', digital=0, brilho=.6), .0055, 4, qx, mao=0)
    for s in (1, -1): bolha('gnbarb', [((0, 0, 0), .017), ((0, -.002, -.032), (.020, .013, .026))], V_, .0065, 4, h, loc=(s * .021, -.106, -.040), mao=0)
    for s in (1, -1):
        bola('gnboch', (s * .086, -.068, -.004), (.022, .012, .016), massa('#F7B7B4', digital=0, mancha=0, calombo=0), h, rot=(0, 0, s * 46)); ex = (s * .058, -.084, .068)
        ol = olho('ol%d' % s, ex, .046, h, mira, iris='#4A2A1A', pupila=.72); T['olhos'].append(ol); T['palp'].append(palpebra('pg%d' % s, ex, (.046, .044, .052), P_, h, palp, s * 5)); PARES.append((ol, T['palp'][-1]))
    T['gema'] = vazio('gema', (0, 0, 0), h); MG = massa(GEMA, digital=0, brilho=.95)
    bolha('gngema', [((0, -.140, .026), (.036, .050, .012)), ((.024, -.160, .004), (.015, .020, .026)), ((-.026, -.148, -.010), (.013, .016, .034)), ((-.027, -.150, -.046), .013)], MG, .0045, 3, T['gema'], mao=0); bola('gngema', (.074, -.080, -.014), (.028, .012, .020), MG, T['gema'], rot=(0, 0, 40), seg=14); bola('gngema', (-.062, -.092, -.024), (.018, .010, .014), MG, T['gema'], rot=(0, 0, -36), seg=14)
    suja(T, 0); bico(T, 24 if boca == 'aberta' else 0); return T


def _some(o, on):
    for q in (o, *o.children_recursive): q.hide_render = bool(on)
def suja(T, on=1): _some(T['gema'], not on)
def bico(T, a=0): T['queixo'].rotation_euler = (R(a), 0, 0)
def asa(T, s, abre=0, frente=0, gira=0):
    """abre = levanta a asa para o lado (graus) · frente = traz para a frente."""
    T['asas'][s].rotation_euler = (R(-frente), R(-s * (6 + abre)), R(s * gira))
def bate_asa(T, t, v=30, a=40, base=30): [asa(T, s, base + a * SI(t * v), 0) for s in (1, -1)]
def anda_g(T, t, v=15, a=30, on=1):
    """Passo de galinha: perna alterna e a cabeça vai e volta."""
    for s, q in T['pernas'].items(): q.rotation_euler = (R(a * SI(t * v + (0 if s == 1 else math.pi)) * on), 0, 0)
    T['cabeca'].location = (0, -.130 - .035 * SI(t * v * 2) * on, .430)
def bica(T, t, a, d=.22, fundo=46, desce=.12):
    """Uma bicada para a frente e para baixo: devolve a força 0..1 (1 = bico na coisa)."""
    u = (t - a) / d; k = math.sin(math.pi * u) ** .7 if 0 < u < 1 else 0; T['cabeca'].rotation_euler = (R(fundo * k), 0, 0); T['cabeca'].location = (0, -.130 - .11 * k, .430 - desce * k); return k


# ---------- ovo ----------
def _pe(x, zz, r=.0775, k=.112):
    """Ponto na frente do ovo (casca) na altura zz."""
    rz = r * math.sqrt(max(0, 1 - ((zz + .008) / k) ** 2)); rz *= 1 - .9 * max(0, zz) * .9; return (x, -math.sqrt(max(0, rz * rz - x * x)) - .0015, zz)


def ovo(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, hexa='#F6DFC4', brilho=.45, trinca=0, cara=False):
    """Ovo de pé, com o meio na origem (~.23 de altura). trinca = 1..3 tamanho da rachadura. Devolve (vazio, [riscos])."""
    g = vazio('ovo', loc, pai, rot, e); bolha('ovc', [((0, 0, -.030), .078), ((0, 0, -.005), (.079, .079, .090)), ((0, 0, .030), (.062, .062, .082))], massa(hexa, digital=.15, brilho=brilho, mancha=.03), .0075, 8, g, mao=0); L = []
    if trinca:
        N_ = massa('#5A3A28', digital=0); rd = random.Random(4); C0 = (.004, .020)
        for k, (a, n) in enumerate(((78, 4), (200, 4), (318, 5), (20, 3), (258, 3))[:2 + trinca]):
            p = [C0]; ang = R(a)
            for j in range(n): ang2 = ang + R(42 if j % 2 else -42); p.append((p[-1][0] + CO(ang2) * .0185, p[-1][1] + SI(ang2) * .0185))
            L.append(rolinho('trinca', [_pe(max(-.06, min(.06, x)), zz) for x, zz in p], .0032, N_, g, raios=[1.2] + [1] * (len(p) - 2) + [.4]))
    return (g, L)


def ovo_madeira(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Ovo de madeira: veios em volta."""
    g, _ = ovo(loc, e, rot, pai, '#B4713A', .75); M_ = massa('#7E4A22', digital=0, brilho=.7)
    for zz in (-.066, -.036, -.006, .024, .052):
        r = -_pe(0, zz)[1] + .0002; rolinho('veio', [(CO(a) * r, SI(a) * r, zz + .006 * SI(a * 3 + zz * 60)) for a in [k * math.tau / 24 for k in range(24)]], .0028, M_, g, fechado=True)
    return g


def casca(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, hexa='#F6DFC4', semente=2, corte=.012):
    """Meia casca com a borda em dente de serra, boca para cima."""
    g = vazio('casca', loc, pai, rot, e); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=44, v_segments=30, radius=1); rd = random.Random(semente); alt = [rd.uniform(-.020, .024) for _ in range(12)]
    for v in bm.verts: v.co = Vector((v.co.x * .078, v.co.y * .078, v.co.z * .100))
    def lim(v): a = (math.atan2(v.co.y, v.co.x) / math.tau * 11) % 11; i = int(a); f = a - i; return corte + (alt[i] * (1 - f) + alt[(i + 1) % 11] * f)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > lim(v)], context='VERTS'); me = bpy.data.meshes.new('casca'); bm.to_mesh(me); bm.free()
    from massinha import _obj
    o = _obj('cascao', me, massa(hexa, digital=0, brilho=.45), g); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .007; s.offset = -1; return g


def gema(loc=(0, 0, 0), e=1.0, pai=None, clara=True, rot=(0, 0, 0)):
    """Gema redonda; com a clara espalhada embaixo."""
    g = vazio('gemag', loc, pai, rot, e)
    if clara: bolha('clara', [((0, 0, .006), (.150, .125, .012)), ((.110, .03, .006), (.080, .060, .011)), ((-.090, -.05, .006), (.085, .070, .011)), ((.02, -.10, .006), (.070, .060, .011))], massa('#FFFDF4', digital=0, brilho=.95), .008, 5, g, mao=0)
    bola('gemab', (0, 0, .030), (.062, .062, .046), massa(GEMA, digital=0, brilho=.95), g); return g


def ovo_quebrado(loc=(0, 0, 0), e=1.0, pai=None):
    g = vazio('ovoq', loc, pai, esc=e); gema((0, 0, 0), 1, g); casca((-.16, .05, .070), 1, (24, -38, 0), g); casca((.17, .06, .062), .92, (-20, 62, 30), g, semente=5); return g


# ---------- ninho e galinheiro ----------
PALHA = ('#F2C94C', '#E4B23A', '#F7DA7A', '#D9A033')
def palha(loc=(0, 0, 0), r=(.30, .24), h=.10, n=60, pai=None, e=1.0, semente=1, cava=.55):
    """Cama de palha: rosca fofa com canudinhos deitados, funda no meio."""
    g = vazio('palha', loc, pai, esc=e); M_ = [massa(c, digital=0, brilho=.3) for c in PALHA]; rx, ry = r; rd = random.Random(semente)
    bolha('plm', [((0, 0, h * .30), (rx * .92, ry * .92, h * .34))] + [((CO(a) * rx * .74, SI(a) * ry * .74, h * .55), (rx * .26, ry * .27, h * .55)) for a in [k * math.tau / 12 for k in range(12)]], M_[1], max(.010, rx * .045), 4, g, mao=rx * .05)
    for k in range(n):
        a = rd.uniform(0, math.tau); q = rd.uniform(cava, 1.02); p = Vector((CO(a) * rx * q, SI(a) * ry * q, h * (.72 + .42 * (1 - abs(q - .78) * 3)))); d = (Vector((-SI(a), CO(a), 0)) + Vector((rd.uniform(-.7, .7), rd.uniform(-.7, .7), rd.uniform(-.22, .42)))).normalized() * rd.uniform(.30, .62) * rx
        rolinho('plc', [tuple(p - d * .5), tuple(p + Vector((0, 0, .010))), tuple(p + d * .5)], .0085, M_[k % 4], g, raios=[.8, 1, .6])
    return g


def ninho(loc=(0, 0, 0), e=1.0, vira=0, pai=None, L=.78, P=.56, H=.62, hexa='#E8506A', fundo=True, cheio=True, semente=1, teto=True):
    """Caixote de ninho: tábuas, beirada baixa na frente, palha dentro. Origem no chão, no meio."""
    g = vazio('ninho', loc, pai, (0, 0, vira), e); M_, M2 = massa(hexa, digital=.5, brilho=.35), massa('#FFF1D6', digital=.4)
    for s in (1, -1): tijolo('nnl', (s * L / 2, 0, H / 2), (.045, P, H), M_, .012, pai=g)
    if fundo: tijolo('nnf', (0, P / 2 - .02, H / 2), (L, .04, H), massa('#B93A54', digital=.4), .010, pai=g)
    tijolo('nnc', (0, 0, .022), (L, P, .044), M_, .010, pai=g); tijolo('nnb', (0, -P / 2, .085), (L + .05, .045, .15), M2, .016, pai=g)
    if teto: tijolo('nnt', (0, -.02, H + .02), (L + .12, P + .10, .05), M2, .016, (4, 0, 0), g)
    if cheio: palha((0, 0, .045), (L * .455, P * .44), .115, 46, g, semente=semente)
    return g


def tela(x0, x1, z0, z1, y, q=.13, m=None, pai=None, r=.0062):
    """Tela de galinheiro (losangos) entre x0..x1 e z0..z1."""
    m = m or liso('#C9D2DC', .3, .6); L, H = x1 - x0, z1 - z0
    for d in (1, -1):
        k = -int(H / q) - 1
        while x0 + k * q < x1 + H:
            a = x0 + k * q if d == 1 else x1 - k * q; t0 = max(0, (x0 - a) / d if d == 1 else (a - x1)); t1 = min(H, (x1 - a) if d == 1 else (a - x0))
            if t1 - t0 > .02: rolinho('telaf', [(a + d * t0, y, z0 + t0), (a + d * (t0 + t1) / 2, y, z0 + (t0 + t1) / 2), (a + d * t1, y, z0 + t1)], r, m, pai)
            k += 1


def galinheiro(noite=False, jan=(-.55, 2.30), y0=-2.9, xf=2.0, poleiro=None, tabua=None):
    """Dentro do galinheiro da vó: tábua azul-água, chão de terra com palha, janela de tela. Mesma medida dos cômodos da casa."""
    limpar(); PARES.clear(); c1, c2 = tabua or (('#6F8FD8', '#6484CE') if noite else ('#86D3CB', '#77C7BF')); W = [massa(c, digital=.7, escala=.7, mancha=.06) for c in (c1, c2)]; CR = massa('#FFF1D6', digital=.5)
    tijolo('terra', (0, (y0 + 1.5) / 2, -.03), (xf * 2 + 1.2, 1.5 - y0, .06), massa('#B98BA0' if noite else '#E6B982', digital=1, escala=.6, mancha=.12), .02, torto=.012, cortes=24)
    n = 13; w = 5.2 / n
    for i in range(n):
        x = -2.6 + (i + .5) * w; tr = [(0, 3.8)]
        if jan and abs(x - jan[0]) < .46 + w * .48: tr = [(0, jan[1] - .36), (jan[1] + .36, 3.8)]
        for a, b in tr: tijolo('tabua', (x, 1.6, (a + b) / 2), (w - .012, .16, b - a), W[i % 2], .014, torto=.006, semente=i)
    tijolo('trava', (0, 1.50, .62), (5.2, .05, .13), CR, .016, torto=.008, cortes=16)
    luz(noite); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 34, '#ffcf9e')
    if jan:
        jx, jz = jan; tijolo('vao', (jx, 1.72, jz), (1.3, .02, 1.0), emissao('#3B55B8' if noite else '#9FDCFF', .85 if noite else .95), .004, torto=0)
        for dx, dz, a, b in ((0, .40, 1.10, .09), (0, -.40, 1.16, .10), (-.52, 0, .09, .86), (.52, 0, .09, .86)): tijolo('jan', (jx + dx, 1.48, jz + dz), (a, .12, b), CR, .016)
        tela(jx - .48, jx + .48, jz - .36, jz + .36, 1.50, .17)
        if noite: bola('lua', (jx + .20, 1.66, jz + .12), (.12, .02, .12), emissao('#FFF3C4', 1.0))
        else: bolha('nuv', [((jx - .12, 1.68, jz - .06), (.17, .02, .07)), ((jx + .02, 1.68, jz - .01), (.12, .02, .09))], emissao('#FFFFFF', .95), .014, 3)
    rd = random.Random(3); M_ = [massa(c, digital=0) for c in PALHA]
    for k in range(46): x, y, a = rd.uniform(-1.7, 1.7), rd.uniform(-1.7, 1.35), rd.uniform(0, math.pi); l = rd.uniform(.05, .11); rolinho('plch', [(x - CO(a) * l, y - SI(a) * l, .008), (x, y, .018), (x + CO(a) * l, y + SI(a) * l, .008)], .0085, M_[k % 4], raios=[.7, 1, .6])
    if poleiro: x, y, zz, l = poleiro; rolinho('pol', [(x - l / 2, y, zz), (x, y, zz - .01), (x + l / 2, y, zz)], .034, massa('#A9623F')); [rolinho('polp', [(x + s * (l / 2 - .06), y, 0), (x + s * (l / 2 - .06), y, zz)], .030, massa('#8A4E30')) for s in (1, -1)]
    return W


# ---------- a cobra ----------
def cobra(pts, r=.070, e=1.0, pai=None, loc=(0, 0, 0), vira=(0, 0, 0), palp=.42, hexa='#9BC53D', hexb='#3E6B35', chapeu=False, mira=(0, 0)):
    """Cobra de cara gulosa. pts = caminho do rabo até o pescoço. Cabeça solta no último ponto, olhando para -Y.
    Devolve dict; T['curva'](u) dá o ponto u (0 = rabo, 1 = pescoço) para o ovo andar por dentro."""
    z = vazio('cobra', loc, pai, esc=e); M_, M2, CL = massa(hexa, digital=.5, brilho=.55), massa(hexb, digital=.4, brilho=.5), massa('#F6EDB8', digital=0); V = [Vector(p) for p in pts]
    def cr(u):          # Catmull-Rom
        a = max(0, min(.99999, u)) * (len(V) - 1); i = int(a); f = a - i; p0, p1, p2, p3 = V[max(0, i - 1)], V[i], V[i + 1], V[min(len(V) - 1, i + 2)]
        return .5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    n = max(18, len(V) * 6); L = [cr(i / (n - 1)) for i in range(n)]; RA = [min(1, .16 + 1.5 * i / (n - 1)) * (1 - .18 * max(0, (i / (n - 1) - .85) / .15)) for i in range(n)]
    rolinho('cbcorpo', [tuple(p) for p in L], r, M_, z, raios=RA); m = max(5, int(n / 3.2))
    for i in range(1, m):          # selas escuras por cima
        u = i / m; p, q = cr(u), cr(min(1, u + .012)); d = (q - p).normalized(); k = RA[min(n - 1, int(u * (n - 1)))]; cima = (Vector((0, -.55, 1)) - d * d.dot(Vector((0, -.55, 1)))).normalized(); lado = d.cross(cima)
        rolinho('cbsela', [tuple(p + (cima * CO(a) + lado * SI(a)) * r * k * 1.00) for a in [R(w) for w in (-78, -48, -18, 18, 48, 78)]], r * k * .30, M2, z, raios=[.3, .9, 1.15, 1.15, .9, .3])
    h = vazio('cabeca', tuple(V[-1]), z, vira); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bocas={}, curva=cr, r=r); k = r / .070
    bolha('cbcab', [((0, 0, .012 * k), (.098 * k, .110 * k, .070 * k)), ((0, -.085 * k, -.008 * k), (.080 * k, .078 * k, .046 * k))], M_, .0085 * k, 7, h, mao=.002); bolha('cbqx', [((0, -.080 * k, -.034 * k), (.072 * k, .074 * k, .026 * k))], CL, .0075 * k, 5, h, mao=0)
    rolinho('cbboca', [(-.078 * k, -.075 * k, -.018 * k), (-.048 * k, -.142 * k, -.030 * k), (0, -.162 * k, -.026 * k), (.048 * k, -.142 * k, -.030 * k), (.078 * k, -.075 * k, -.018 * k)], .0055 * k, massa('#3A4A22', digital=0), h)
    for s in (1, -1):
        bola('cbnar', (s * .018 * k, -.158 * k, .010 * k), (.006 * k, .005 * k, .006 * k), massa('#3A4A22', digital=0), h, seg=10); ex = (s * .052 * k, -.062 * k, .056 * k)
        ol = olho('oz%d' % s, ex, .043 * k, h, mira, iris='#C9851A', pupila=.55); T['olhos'].append(ol); T['palp'].append(palpebra('pz%d' % s, ex, (.043 * k, .041 * k, .049 * k), M_, h, palp, s * 12)); PARES.append((ol, T['palp'][-1]))
    lg = T['lingua'] = vazio('lingua', (0, -.155 * k, -.026 * k), h); ML = massa('#E5383B', digital=0, brilho=.6); rolinho('cbl', [(0, 0, 0), (0, -.060 * k, -.004 * k)], .0062 * k, ML, lg); [rolinho('cbl', [(0, -.058 * k, -.004 * k), (s * .014 * k, -.086 * k, .002 * k), (s * .022 * k, -.104 * k, .010 * k)], .0052 * k, ML, lg, raios=[1, .9, .4]) for s in (1, -1)]
    if chapeu: T['chap'] = _chapeu_malandro(h, k)
    return T


def _chapeu_malandro(pai, k=1.0):
    g = vazio('chapm', (0, .010 * k, .080 * k), pai, (-10, 8, 0)); prato('cma', (0, 0, 0), .105 * k, .014 * k, massa('#FFF6E4', digital=0), g, chanfro=.006); prato('cmc', (0, 0, .040 * k), .064 * k, .070 * k, massa('#FFF6E4', digital=0), g, r2=.056 * k, chanfro=.014); prato('cmf', (0, 0, .018 * k), .067 * k, .020 * k, massa(CRISTA, digital=0), g, chanfro=.003); return g


def lingua(T, t, v=3.0): u = (t * v) % 1; s = SI(math.pi * min(1, u / .4)) if u < .4 else 0; T['lingua'].scale = (1, max(.02, s), 1); [setattr(o, 'hide_render', s < .05) for o in T['lingua'].children]
def calombo(T, u, e=1.0):
    """O ovo passando por dentro: bola maior que o corpo, na mesma cor. Cria na primeira vez."""
    if 'cal' not in T: T['cal'] = vazio('calv', (0, 0, 0), T['raiz']); bola('cbcal', (0, 0, 0), (T['r'] * 1.55, T['r'] * 1.55, T['r'] * 1.40), massa('#9BC53D', digital=.1, brilho=.6), T['cal']); [rolinho('cbsela', [(dx + .0, SI(a) * -T['r'] * 1.55 * c, CO(a) * T['r'] * 1.40 * c) for a in [R(w) for w in (-50, -20, 10, 40, 70)]], T['r'] * .20, massa('#3E6B35', digital=.4, brilho=.5), T['cal'], raios=[.3, .9, 1.15, .9, .3]) for dx, c in ((-T['r'] * .75, .87), (T['r'] * .75, .87))]
    T['cal'].location = T['curva'](u); T['cal'].scale = (max(.001, e),) * 3


# ---------- objetos ----------
def lanterna(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, facho=1.5, hexa='#F4B92E'):
    """Lanterna apontando para -Y local. Devolve (vazio, facho)."""
    g = vazio('lanterna', loc, pai, rot, e); M_ = massa(hexa, digital=0, brilho=.7); prato('ltc', (0, .11, 0), .036, .24, M_, g, rot=(90, 0, 0), chanfro=.008); prato('ltb', (0, -.045, 0), .066, .09, massa('#2A2431', digital=0, brilho=.6), g, r2=.044, rot=(90, 0, 0), chanfro=.008); prato('ltv', (0, -.093, 0), .056, .008, emissao('#FFF6C8', 1.6), g, rot=(90, 0, 0), chanfro=.002); tijolo('ltk', (0, .08, .038), (.022, .05, .014), massa(CRISTA, digital=0), .004, pai=g, torto=0); f = None
    if facho:
        m = bpy.data.materials.new('fachol'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o_ = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .90, .55, 1); em.inputs[1].default_value = 1.0; mx.inputs[0].default_value = .20; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0])
        f = prato('fachoo', (0, -.095 - facho / 2, 0), facho * .30, facho, m, g, r2=.055, rot=(90, 0, 0), chanfro=0); f.visible_shadow = False
    return g, f


def binoculo(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0):
    g = vazio('binoc', loc, pai, rot, e); N_ = massa('#2A2431', digital=0, brilho=.6)
    for s in (1, -1): prato('bnt', (s * .062, 0, 0), .058, .17, N_, g, r2=.040, rot=(90, 0, 0), chanfro=.010); prato('bna', (s * .062, -.082, 0), .060, .022, massa('#F4B92E', digital=0), g, rot=(90, 0, 0), chanfro=.004); prato('bnl', (s * .062, -.094, 0), .048, .006, liso('#5BC0E8', .05, .2, 1), g, rot=(90, 0, 0), chanfro=.002)
    tijolo('bnp', (0, .01, .01), (.07, .06, .035), N_, .010, pai=g, torto=0); return g


def mascara_ladra(T, hexa='#2B2733'):
    """Mascarazinha de ladra: faixa preta colada na cara, em volta dos olhos, com o nó atrás."""
    M_ = massa(hexa, digital=0, brilho=.35); g = vazio('masc', (0, 0, 0), T['cabeca'])
    f = lambda p: min(.070 - math.hypot((abs(p.x) - .056) * .92, (p.z - .066) * 1.10), -p.y + .02) if abs(p.x) > .030 else min(.036 - abs(p.z - .070), -p.y + .02)
    m_ = mancha('mscr', T['cranio'], lambda p: max(min(.070 - math.hypot((abs(p.x) - .056) * .92, (p.z - .066) * 1.10), -p.y + .02), min(.026 - abs(p.z - .072), .112 - p.y)), M_, g, .0065); m_.location = T['cranio'].location
    for s in (1, -1): bolha('mscn', [((s * .008, .118, .072), (s * .060, .150, .030), .012, .020)], M_, .006, 3, g, mao=0)
    return g


def aureola(pai, loc=(0, .01, .285), e=1.0): return rolinho('aur', [(CO(a) * .085 * e, SI(a) * .060 * e, 0) for a in [k * math.tau / 20 for k in range(20)]], .0095 * e, emissao('#FFD84A', 1.1), pai, fechado=True, loc=loc, rot=(-14, 0, 0))


def placa(txt, loc, tam=.12, larg=.6, alt=.2, hexa='#FFF1D6', tinta=CRISTA, rot=(0, 0, 0), pai=None, e=1.0, prego=False):
    """Plaquinha com letra. Virada para -Y."""
    g = vazio('placa', loc, pai, rot, e); tijolo('plt', (0, 0, 0), (larg, .035, alt), massa(hexa, digital=.4), .014, pai=g); ls = txt.split('|')
    for i, l in enumerate(ls): letras(l, (0, -.024, ((len(ls) - 1) / 2 - i) * tam * 1.12), tam, massa(tinta, digital=0, brilho=.5), FONTE, (90, 0, 0), .010, g)
    if prego: [rolinho('plf', [(s * larg * .36, 0, alt / 2), (0, .02, alt / 2 + .14)], .006, massa('#8A5A3C', digital=0), g) for s in (1, -1)]
    return g


def cesta(loc=(0, 0, 0), e=1.0, pai=None, n=7, alca=True, hexa='#C98544'):
    """Cesta de vime com ovos. Devolve (vazio, ovos)."""
    g = vazio('cesta', loc, pai, esc=e); M_ = massa(hexa, digital=.4); prato('csf', (0, 0, .10), .185, .19, M_, g, r2=.150, chanfro=.02); L = []
    for zz in (.045, .100, .155): rolinho('csa', [(CO(a) * (.158 + zz * .17), SI(a) * (.158 + zz * .17), zz + .006 * (k % 2)) for k, a in enumerate([k * math.tau / 28 for k in range(28)])], .0135, massa('#DDA160', digital=.3), g, fechado=True)
    rolinho('csb', [(CO(a) * .190, SI(a) * .190, .200) for a in [k * math.tau / 20 for k in range(20)]], .020, massa('#DDA160', digital=.3), g, fechado=True)
    if alca: rolinho('csl', [(-.185, 0, .20), (-.150, 0, .37), (0, 0, .45), (.150, 0, .37), (.185, 0, .20)], .017, M_, g)
    for i, (x, y) in enumerate(((0, -.07), (-.09, -.02), (.09, -.02), (-.05, .08), (.05, .08), (0, .0), (.0, .10))[:n]): L.append(ovo((x, y, .215 + (.055 if i == 5 else 0)), .78, (14 * (y > 0) - 10, x * 120, i * 40), g, ('#F6DFC4', '#FFF6E4', '#E9C39B')[i % 3])[0])
    return g, L


def concha(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Ostra aberta: tampa em leque em pé atrás (o lado de dentro, claro, virado para a câmera), metade de baixo deitada e a pérola no meio."""
    g = vazio('concha', loc, pai, rot, e); A = [math.radians(d) for d in (-66, -44, -22, 0, 22, 44, 66)]; CZ, CL = massa('#8E84B8', digital=.5, mancha=.08), massa('#F7EFFB', digital=0, brilho=.95)
    for n, giro, z_ in (('cot', (-16, 0, 0), .012), ('cob', (84, 0, 0), .020)):
        h = vazio(n, (0, .06, z_), g, giro); bolha(n, [((0, 0, 0), (SI(a) * .150, 0, CO(a) * .160), .020, .036) for a in A], CZ, .006, 5, h, mao=.004); bola(n + 'd', (0, -.026 if n == 'cot' else .026, .088), (.112, .010, .082), CL, h)
        [rolinho(n + 'r', [(SI(a) * .02, -.037 if n == 'cot' else .037, .02), (SI(a) * .105, -.036 if n == 'cot' else .036, .02 + CO(a) * .125)], .0035, massa('#D9CBE6', digital=0), h) for a in A[1:6]]
    bola('perola', (0, -.055, .075), .036, massa('#FFFFFF', digital=0, brilho=1), g); return g


def farelo(loc=(0, 0, 0), e=1.0, pai=None, n=34, cores=('#F4EEF8', '#C9D0DC', '#FFFFFF')):
    """Montinho moído (concha)."""
    g = vazio('farelo', loc, pai, esc=e); bolha('faM', [((0, 0, .02), (.13, .13, .055))], massa('#DDE2EC', digital=.6, escala=2), .010, 3, g, mao=.012); rd = random.Random(6); M_ = [massa(c, digital=0, brilho=.7) for c in cores]
    for k in range(n): a, q = rd.uniform(0, math.tau), math.sqrt(rd.uniform(0, 1)) * .125; tijolo('fap', (CO(a) * q, SI(a) * q, .070 - q * .30), (.026, .018, .012), M_[k % 3], .003, (rd.uniform(-40, 40), rd.uniform(-40, 40), rd.uniform(0, 180)), g, torto=0, cortes=0)
    return g


def marica(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Maçarico do vizinho. Devolve (vazio, chama)."""
    g = vazio('mcr', loc, pai, rot, e); prato('mcg', (0, 0, 0), .058, .22, massa('#2D7FC1', digital=0, brilho=.7), g, chanfro=.02); rolinho('mcc', [(0, 0, .11), (0, -.01, .17), (0, -.09, .205), (0, -.17, .205)], .018, inox(), g); prato('mcb', (0, -.19, .205), .026, .05, ouro(), g, rot=(90, 0, 0), chanfro=.004); f = vazio('chama', (0, -.215, .205), g)
    bolha('cha', [((0, 0, 0), (0, -.14, 0), .030, .006)], emissao('#3FA9FF', 1.5), .006, 3, f, mao=0); bolha('chb', [((0, -.02, 0), (0, -.24, 0), .040, .006)], emissao('#FF9A2E', 1.2), .007, 3, f, mao=0).scale = (.8, 1, .8); return g, f


def frigideira(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None):
    g = vazio('frig', loc, pai, rot, e); N_ = massa('#2A2431', digital=0, brilho=.6); prato('fgp', (0, 0, 0), .22, .05, N_, g, r2=.19, chanfro=.012); prato('fgd', (0, 0, .022), .195, .012, massa('#3E3847', digital=0), g, chanfro=.003); rolinho('fgc', [(0, .20, .01), (0, .34, .03), (0, .50, .05)], .022, massa(CRISTA, digital=0, brilho=.6), g); return g


def omelete(loc=(0, 0, 0), e=1.0, pai=None, rot=(0, 0, 0)):
    g = vazio('omel', loc, pai, rot, e); bolha('oma', [((0, .015, .025), (.165, .095, .032)), ((0, -.02, .050), (.158, .080, .026))], massa('#FFD04A', digital=.5, brilho=.5), .010, 5, g, mao=.010); rd = random.Random(2)
    for k in range(12): bola('omt', (rd.uniform(-.12, .12), rd.uniform(-.07, .03), .076), (.009, .009, .005), massa(('#5FB04A', '#E5383B')[k % 2], digital=0), g, seg=8)
    return g


def capacete_bombeiro(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0):
    """Capacete de bombeiro, aba comprida atrás e escudo dourado."""
    g = vazio('cbomb', loc, pai, rot, e); M_ = massa('#D8202E', digital=0, brilho=.8); bolha('cbc', [((0, 0, .02), (.215, .215, .135)), ((0, .02, -.005), (.270, .310, .018))], M_, .010, 5, g, mao=0); rolinho('cbk', [(0, -.21, .05), (0, -.12, .15), (0, .02, .175), (0, .18, .10)], .020, ouro(), g); bola('cbe', (0, -.215, .075), (.062, .018, .072), ouro(), g, seg=24); return g


def carroforte(loc=(0, 0, 0), e=1.0, vira=0):
    """Carro-forte de brinquedo, de lado: bico para -X. Devolve (vazio, rodas)."""
    g = vazio('cforte', loc, None, (0, 0, vira), e); M_, N_ = massa('#4E6E8E', digital=.4, brilho=.5), massa('#2A2431', digital=0); tijolo('cfb', (.20, 0, .52), (1.10, .62, .72), M_, .05, pai=g); tijolo('cfc', (-.55, 0, .42), (.50, .60, .52), M_, .06, pai=g); tijolo('cfv', (-.62, -.306, .52), (.24, .012, .20), liso('#9FDCFF', .06, .1, 1), .01, pai=g, torto=0); tijolo('cff', (.20, -.316, .50), (1.0, .012, .10), massa(AMA, digital=0), .006, pai=g, torto=0)
    for x in (-.25, .05, .35, .65): [bola('cfr', (x, -.312, zz), .014, inox(), g, seg=10) for zz in (.24, .80)]
    R_ = []
    for x in (-.52, .45): q = vazio('roda', (x, -.30, .17), g); prato('rdp', (0, 0, 0), .17, .12, N_, q, rot=(90, 0, 0), chanfro=.03); prato('rdc', (0, -.055, 0), .075, .03, inox(), q, rot=(90, 0, 0), chanfro=.006); [tijolo('rdr', (CO(a) * .045, -.074, SI(a) * .045), (.02, .01, .02), N_, .003, pai=q, torto=0, cortes=0) for a in (0, 2.09, 4.19)]; R_.append(q)
    tijolo('cfp', (.20, 0, .20), (1.5, .50, .08), N_, .02, pai=g); prato('cfs', (.0, 0, .92), .06, .07, emissao('#FF5A3C', 1.1), g, chanfro=.02); return g, R_
