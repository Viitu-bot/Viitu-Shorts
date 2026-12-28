"""Peças do vídeo do coelho (bv004): o Alicate (duas poses), a Tesoura, gaiola, carregador, feno, caixa de papelão, cadeira."""
from pecas_lagartixa import *

PELO, ROSA, AMA = '#FBF4EA', '#F4A3A8', '#F9B526'
def feltro(c): return massa(c, digital=.35, brilho=.25, mancha=.03)


# ---------- o coelho ----------
def capacete(pai, loc=(0, .004, .086), rot=(-6, 0, 0), e=1.0, hexa=AMA):
    """Capacete de obra: a marca do Alicate. As orelhas saem por cima."""
    g = vazio('capac', loc, pai, rot, e); M_ = massa(hexa, digital=0, brilho=.75); bolha('cpcasco', [((0, .010, .030), (.138, .136, .092)), ((0, .010, .010), (.140, .138, .045))], M_, .0085, 5, g, mao=0)
    bolha('cpaba', [((0, -.110, .000), (.100, .062, .012)), ((0, .010, -.006), (.150, .148, .014))], M_, .0075, 4, g, mao=0); rolinho('cpcrista', [(0, -.128, .040), (0, -.085, .108), (0, .010, .136), (0, .105, .104), (0, .150, .035)], .016, M_, g, raios=[.7, 1, 1, 1, .7]); return g


def coelho(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.12, boca='feliz', pose='sentado', cor_=PELO, chapeu=True, maos=None, e=1.0, orelhas=(0, 0), laco=None, pai=None, peito=None):
    """Coelho de dentão. Focinho para -Y. 'sentado' (quatro patas, bolota) · 'pe' (em pé, como gente, com mãos)."""
    P_, RS, IV = feltro(cor_), massa(ROSA, digital=0), massa('#FFFBEA', digital=0, brilho=.75); z = vazio('coelho', loc, pai, (0, 0, vira), e); BR, PN = {}, {}
    if pose == 'sentado':
        cp = bolha('clcorpo', [((0, .110, .165), (.165, .175, .160)), ((0, .02, .19), (.130, .125, .135)), *[((s * .108, .075, .105), (.080, .120, .100)) for s in (1, -1)]], P_, .0115, 8, z, mao=.007); hz = (0, -.055, .385)
        for s in (1, -1):
            q = BR[s] = vazio('ombro', (s * .060, -.075, .215), z); bolha('clpata', [((0, 0, 0), (0, -.030, -.155), .046, .036), ((0, -.050, -.180), (.042, .058, .032))], P_, .009, 6, q, mao=0)
            q = PN[s] = vazio('perna', (s * .128, .050, .040), z); bolha('clpe', [((0, -.060, 0), (.046, .125, .036))], P_, .009, 6, q, mao=0)
        rb = (0, .285, .150)
    else:
        cp = bolha('clcorpo', [((0, .010, .185), (.135, .125, .130)), ((0, 0, .24), (0, 0, .42), .108, .072)], P_, .0105, 8, z, mao=.006); hz = (0, -.012, .525)
        for s in (1, -1):
            q = PN[s] = vazio('perna', (s * .070, 0, .110), z); bolha('clperna', [((0, 0, 0), (s * .010, -.010, -.060), .056, .046), ((s * .010, -.055, -.078), (.050, .118, .034))], P_, .009, 6, q, mao=0)
            o0 = Vector((s * .076, 0, .395)); pts = [Vector(a) for a in (maos or {}).get(s, [(s * .140, -.020, .330), (s * .140, -.070, .255)])]; o = BR[s] = vazio('ombro', o0, z); rel = [Vector((0, 0, 0))] + [a - o0 for a in pts]
            bolha('clbraco', [(a, b, .036 - .002 * i, .034 - .002 * i) for i, (a, b) in enumerate(zip(rel, rel[1:]))] + [(rel[-1], (.044, .044, .044))], P_, .0085, 5, o, mao=0); o['mao'] = tuple(rel[-1])
        rb = (0, .140, .145)
    if peito: mancha('clpeito', cp, lambda p: min(.075 - abs(p.x), -p.y * 2 - .04), feltro(peito), z, .005)
    rabo_ = bolha('clrabo', [((0, 0, 0), .058), *[((CO(a) * .036, .018, SI(a) * .036), .032) for a in [k * math.tau / 6 for k in range(6)]], ((0, .042, 0), .030)], feltro('#FFFFFF'), .008, 3, z, loc=rb, mao=.004)
    h = vazio('cabeca', hz, z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bocas={}, orelhas=[], bracos=BR, pernas=PN, corpo=cp, rabo=rabo_)
    cr = bolha('clcranio', [((0, .010, .030), (.142, .130, .126)), *[((s * .074, -.040, -.036), (.084, .086, .070)) for s in (1, -1)], ((0, -.060, -.010), (.090, .080, .070))], P_, .0095, 8, h, mao=.004)
    bolha('clfoc', [((s * .031, -.122, -.036), (.043, .036, .034)) for s in (1, -1)], feltro('#FFFFFF'), .0075, 5, h, mao=0); bolha('clnariz', [((0, -.158, -.012), (.022, .013, .013)), ((0, -.158, -.022), (.012, .011, .012))], massa('#EF7F8C', digital=0, brilho=.7), .0045, 4, h, mao=0)
    for s in (1, -1):
        for k, dz in enumerate((.014, -.002, -.018)): rolinho('clbigode', [(s * .060, -.142, -.036 + dz * .5), (s * .125, -.160, -.034 + dz * 1.8), (s * .185, -.148, -.046 + dz * 3)], .0026, liso('#D9C9B8', .4), h, raios=[1, .8, .3])
        bola('clboch', (s * .112, -.098, -.040), (.026, .014, .020), massa('#F7B7B4', digital=0, mancha=0, calombo=0), h, rot=(0, 0, s * 42))
        ex = (s * .072, -.106, .036); ol = olho('ol%d' % s, ex, .048, h, mira, iris='#4A2A1A', pupila=.74); T['olhos'].append(ol); T['palp'].append(palpebra('pc%d' % s, ex, (.048, .046, .054), P_, h, palp, s * 6)); PARES.append((ol, T['palp'][-1]))
        g = vazio('orelha', (s * .064, .030, .128), h, (orelhas[0], s * (12 + orelhas[1]), 0)); u = vazio('orponta', (s * .010, .004, .165), g)
        bolha('clor', [((0, 0, -.03), (s * .010, .004, .170), .034, .046)], P_, .008, 5, g, mao=0).scale = (1, .52, 1); bolha('clorr', [((0, -.030, .02), (s * .009, -.034, .165), .016, .028)], RS, .0065, 4, g, mao=0).scale = (1, .55, 1)
        bolha('clor', [((0, 0, -.004), (s * .006, 0, .105), .046, .028)], P_, .008, 5, u, mao=0).scale = (1, .52, 1); bolha('clorr', [((0, -.030, 0), (s * .005, -.026, .090), .028, .014)], RS, .0065, 4, u, mao=0).scale = (1, .55, 1); T['orelhas'].append((g, u, s))
    ab = vazio('bocaaberta', (0, -.092, -.086), h); bolha('clab', [((0, 0, 0), (.054, .040, .044))], massa('#7A2A34', digital=0), .006, 4, ab, mao=0); bola('cllin', (0, -.018, -.022), (.034, .024, .014), massa('#F0788A', digital=0, brilho=.6), ab, seg=20); T['bocas']['aberta'] = ab
    BZ = {'feliz': [(-.062, -.142, -.058), (-.030, -.156, -.076), (0, -.158, -.060), (.030, -.156, -.076), (.062, -.142, -.058)], 'triste': [(-.050, -.140, -.086), (-.022, -.150, -.070), (0, -.154, -.066), (.022, -.150, -.070), (.050, -.140, -.086)], 'reta': [(-.046, -.146, -.072), (0, -.156, -.068), (.046, -.146, -.072)]}
    for k, v in BZ.items(): T['bocas'][k] = rolinho('clboca', v, .0052, massa('#A8615C', digital=0), h)
    T['dentes'] = []
    for s in (1, -1): d = vazio('dente', (s * .0185, -.136, -.058), h, (4, 0, 0)); tijolo('cldente', (0, 0, -.034), (.0345, .017, .070), IV, .0070, pai=d, torto=0, cortes=0); T['dentes'].append(d)
    fala_c(T, boca); T['capac'] = capacete(h) if chapeu else None
    if laco: T['laco'] = lacinho(h, (.085, -.020, .150), laco)
    return T


def fala_c(T, qual):
    for k, o in T['bocas'].items():
        for q in ([o, *o.children] if k == 'aberta' else [o]): q.hide_render = k != qual


def lacinho(pai, loc, hexa='#E8506A', e=1.0):
    g = vazio('laco', loc, pai, (0, 0, 0), e); M_ = massa(hexa, digital=0, brilho=.6); bola('lcn', (0, -.018, 0), (.020, .018, .020), M_, g, seg=16)
    for s in (1, -1): bolha('lca', [((s * .012, 0, 0), (s * .066, 0, .012), .014, .036)], M_, .007, 3, g, mao=0).scale = (1, .55, 1)
    return g


def orelha(T, k=0, y=0, dobra=0, lado=None):
    """k = deita para trás (graus) · y = abre para os lados · dobra = ponta caída."""
    for g, u, s in T['orelhas']:
        if lado is None or s == lado: g.rotation_euler = (R(-k), R(s * (12 + y)), 0); u.rotation_euler = (R(-dobra), R(s * dobra * .35), 0)


def dentao(T, k): [setattr(d, 'scale', (1 + .12 * min(3, k - 1), 1, k)) for d in T['dentes']]


def rosto_c(T, t, mx=0, mz=0, palp=.12, roi=0, v=26):
    """Rosto + nariz mexendo; roi = 1 mastiga (dentes e queixo batem)."""
    rosto(T, mx, mz, palp); b = roi * abs(SI(t * v)); [setattr(d.location, 'z', -.058 - .012 * b) for d in T['dentes']]


def pulinho(T, t, v=3.0, h=.16, chao=.02, e=1.0):
    """Pulo de coelho: estica no ar, amassa no chão. Devolve a fase 0..1 e o nº do pulo."""
    u = (t * v) % 1; z_ = h * SI(math.pi * min(1, u / .8)) if u < .8 else 0; r = T['raiz']; r.location.z = chao + z_; k = SI(math.pi * min(1, u / .8)) if u < .8 else -SI(math.pi * (u - .8) / .2); r.scale = (e * (1 - .05 * k), e * (1 + .05 * k), e * (1 + .10 * k)); return u, int(t * v)


# ---------- objetos ----------
def tomada(loc, hexa='#FFFDF5', e=1.0, pai=None, rot=(0, 0, 0)):
    """Espelho de tomada na parede."""
    g = vazio('tomada', loc, pai, rot, e); tijolo('tmp', (0, 0, 0), (.20, .035, .28), massa(hexa, digital=0, brilho=.6), .016, pai=g, torto=0)
    for k in (-1, 0, 1): bola('tmf', (k * .045, -.020, .0 - .010 * (k == 0)), (.013, .008, .013), massa('#3A231C', digital=0), g, seg=12)
    return g


def carregador(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, hexa='#FFFFFF'):
    """O bloquinho do carregador com dois pinos e a saída do fio embaixo."""
    g = vazio('carreg', loc, pai, rot, e); tijolo('cgb', (0, 0, 0), (.15, .13, .19), massa(hexa, digital=0, brilho=.7), .028, pai=g, torto=0); tijolo('cgl', (0, -.067, .02), (.055, .006, .016), massa('#5B9BD5', digital=0), .003, pai=g, torto=0, cortes=0)
    for s in (1, -1): rolinho('cgp', [(s * .034, .06, .02), (s * .034, .125, .02)], .011, ouro(), g)
    return g


def ponta_roida(loc, rot=(0, 0, 0), e=1.0, pai=None):
    """Fio cortado: fiapinhos de cobre abertos. Cresce para +Z."""
    g = vazio('roida', loc, pai, rot, e)
    for k in range(6): a = k * math.tau / 6; rolinho('fiapo', [(0, 0, 0), (CO(a) * .012, SI(a) * .012, .035), (CO(a) * .036, SI(a) * .036, .068)], .0048, liso('#E08A3C', .25, .7), g, raios=[1, 1, .5])
    return g


def celular(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, cor_='#2A2431', tela='#7EC8F2'):
    """Celular de frente para -Y. Devolve (vazio, tela)."""
    g = vazio('celul', loc, pai, rot, e); tijolo('ceb', (0, 0, 0), (.19, .030, .36), massa(cor_, digital=0, brilho=.7), .022, pai=g, torto=0); t_ = tijolo('cet', (0, -.016, 0), (.165, .006, .325), emissao(tela, .75), .004, pai=g, torto=0, cortes=0); return g, t_


def pilha(pai, loc=(0, -.022, 0), e=1.0, cheia=1, hexa='#E8453C'):
    """Desenho de bateria na tela: contorno e a barrinha."""
    g = vazio('pilha', loc, pai, esc=e); W_ = massa('#FFFFFF', digital=0); rolinho('plc', [(-.050, 0, -.026), (.050, 0, -.026), (.050, 0, .026), (-.050, 0, .026)], .005, W_, g, fechado=True); tijolo('plb', (.066, 0, 0), (.010, .006, .022), W_, .002, pai=g, torto=0, cortes=0)
    for k in range(cheia): tijolo('plx', (-.030 + k * .026, 0, 0), (.020, .006, .034), massa(hexa, digital=0), .002, pai=g, torto=0, cortes=0)
    return g


def gaiola(loc=(0, 0, 0), L=.95, P=.75, H=.85, e=1.0, porta=True, n=9):
    """Gaiola de arame. Devolve (vazio, porta que abre, barras da frente)."""
    g = vazio('gaiola', loc, esc=e); A = liso('#B9C4D2', .25, .7); B = massa('#E8506A', digital=.2, brilho=.6); tijolo('gab', (0, 0, .05), (L + .08, P + .08, .10), B, .03, pai=g); BF = []; pv = vazio('gaporta', (-.20, -P / 2, .12), g)
    def barra(x, y, z0=.10, z1=H, pai=g): return rolinho('gar', [(x, y, z0), (x, y, (z0 + z1) / 2), (x, y, z1)], .0115, A, pai)
    for i in range(n):
        x = -L / 2 + L * i / (n - 1); barra(x, P / 2)
        if porta and abs(x) < .205: continue
        BF.append(barra(x, -P / 2))
    for i in range(1, 6): y = -P / 2 + P * i / 6; barra(-L / 2, y); barra(L / 2, y)
    for zz in (.30, H * .62, H):
        for y in (P / 2, -P / 2):
            if y < 0 and porta and zz < H: rolinho('gah', [(-L / 2, y, zz), (-.215, y, zz)], .0115, A, g); rolinho('gah', [(.215, y, zz), (L / 2, y, zz)], .0115, A, g)
            else: rolinho('gah', [(-L / 2, y, zz), (0, y, zz), (L / 2, y, zz)], .0115, A, g)
        for x in (-L / 2, L / 2): rolinho('gah', [(x, -P / 2, zz), (x, 0, zz), (x, P / 2, zz)], .0115, A, g)
    for i in range(1, 5): x = -L / 2 + L * i / 5; rolinho('gat', [(x, -P / 2, H), (x, 0, H + .02), (x, P / 2, H)], .0115, A, g)
    rolinho('gaalca', [(-.12, 0, H + .02), (-.10, 0, H + .12), (.10, 0, H + .12), (.12, 0, H + .02)], .018, B, g)
    if porta:
        Hp = H * .62 - .12; [rolinho('gap', [(x, 0, 0), (x, 0, Hp)], .0115, A, pv) for x in (0, .10, .20, .30, .40)]; [rolinho('gap', [(0, 0, zz), (.40, 0, zz)], .0135, A, pv) for zz in (0, Hp / 2, Hp)]; cd = vazio('cadeado', (.385, -.03, Hp / 2), pv); tijolo('cda', (0, 0, 0), (.085, .045, .080), ouro(), .014, pai=cd, torto=0); rolinho('cdb', [(-.026, 0, .035), (-.026, 0, .080), (.026, 0, .080), (.026, 0, .035)], .009, liso('#C3CDD8', .2, .8), cd)
    return g, pv, BF


def cadeira(loc=(0, 0, 0), rot=(0, 0, 0), hexa='#2D7FC1', e=1.0, roida=False):
    """Cadeira de cozinha. Origem no chão, no meio. Devolve (vazio, perna da frente à esquerda)."""
    g = vazio('cadeira', loc, rot=rot, esc=e); M_ = massa(hexa); tijolo('cdt', (0, 0, .46), (.52, .50, .07), M_, .025, pai=g); pr = None
    for sx in (1, -1):
        rolinho('cdc', [(sx * .21, .21, .46), (sx * .215, .235, .80), (sx * .21, .26, 1.08)], .030, M_, g)
        for sy in (1, -1): o = rolinho('cdp', [(sx * .20, sy * .19, .45), (sx * .21, sy * .20, .22), (sx * .22, sy * .21, 0)], .032, M_, g); pr = o if (sx, sy) == (-1, -1) else pr
    for zz in (.72, .88, 1.03): tijolo('cdr', (0, .235 + (zz - .72) * .07, zz), (.44, .032, .085), massa('#F4B92E'), .014, pai=g)
    return g, pr


def feno(loc=(0, 0, 0), r=.30, h=.22, n=60, e=1.0, pai=None, semente=1):
    """Monte de feno: miolo fofo e canudinhos espetados para todo lado."""
    g = vazio('feno', loc, pai, esc=e); M_ = [massa(c, digital=0) for c in ('#D9C056', '#BFB04A', '#E8D277', '#A9B24C')]; bolha('fnm', [((0, 0, h * .35), (r * .86, r * .80, h * .62)), *[((CO(a) * r * .5, SI(a) * r * .5, h * .22), (r * .42, r * .40, h * .40)) for a in [k * math.tau / 6 for k in range(6)]]], M_[1], max(.012, r * .045), 4, g, mao=r * .10); rd = random.Random(semente)
    for k in range(n):
        a, q = rd.uniform(0, math.tau), math.sqrt(rd.uniform(0, 1)); x, y = CO(a) * r * q * .92, SI(a) * r * q * .86; zz = h * (.95 * math.sqrt(max(0, 1 - q * q)) + .03); d = Vector((rd.uniform(-1, 1), rd.uniform(-1, .7), rd.uniform(-.1, .8))).normalized() * r * rd.uniform(.22, .42); p = Vector((x, y, zz)); c = p + d * .5 + Vector((0, 0, r * .04))
        rolinho('fnc', [tuple(p - d * .5), tuple(c), tuple(p + d * .9)], r * .020, M_[k % 4], g, raios=[1, 1, .6])
    return g


def capim(loc=(0, 0, 0), n=7, l=.34, pai=None, rot=(0, 0, 0), e=1.0, semente=2):
    """Punhadinho de capim comprido, saindo de um ponto para +Z."""
    g = vazio('capim', loc, pai, rot, e); rd = random.Random(semente); M_ = [massa(c, digital=0) for c in ('#8DBB3C', '#A9C94E', '#D9C056')]
    for k in range(n): a = rd.uniform(-.5, .5); b = rd.uniform(-.3, .3); q = l * rd.uniform(.7, 1.05); rolinho('cpf', [(a * .03, b * .03, 0), (a * .10, b * .08, q * .5), (a * .32, b * .2, q)], .0085, M_[k % 3], g, raios=[1, 1, .3])
    return g


def papelao(): return massa('#D8A76A', digital=.35, brilho=.15, escala=.8, mancha=.08)
def caixa(loc=(0, 0, 0), L=.90, P=.70, H=.62, e=1.0, aberta=True, buracos=True, pai=None, rot=(0, 0, 0), hexa=None):
    """Caixa de papelão. buracos = duas tocas redondas na frente. Devolve (vazio, [discos escuros])."""
    g = vazio('caixa', loc, pai, rot, e); M_ = massa(hexa, digital=.35, brilho=.15) if hexa else papelao(); FT = massa('#C08A4C', digital=.2); w = .030; B = []
    for x, y, a, b in ((0, -P / 2, L, w), (0, P / 2, L, w), (-L / 2, 0, w, P), (L / 2, 0, w, P)): tijolo('cxp', (x, y, H / 2), (a, b, H), M_, .008, pai=g, torto=.004)
    tijolo('cxf', (0, 0, .02), (L, P, .03), M_, .008, pai=g)
    if aberta:
        for s in (1, -1): q = vazio('aba', (s * L / 2, 0, H), g, (0, s * 118, 0)); tijolo('cxa', (0, 0, .12), (.022, P * .96, .24), M_, .008, pai=q); q = vazio('aba', (0, s * P / 2, H), g, (-s * 118, 0, 0)); tijolo('cxa', (0, 0, .12), (L * .96, .022, .24), M_, .008, pai=q)
    else: q = vazio('tampa', (0, 0, H), g); tijolo('cxt', (0, 0, 0), (L + .01, P + .01, .035), M_, .010, pai=q); tijolo('cxfita', (0, 0, .020), (.10, P + .03, .008), FT, .003, pai=q, torto=0)
    if buracos:
        for x in (-L * .24, L * .24): B.append(prato('toca', (x, -P / 2 - .004, .20), .165, .036, massa('#4A2C1C', digital=0, brilho=.1), g, rot=(90, 0, 0), chanfro=.004)); rolinho('tocab', [(x + CO(a) * .168, -P / 2 - .020, .20 + SI(a) * .168) for a in [k * math.tau / 16 for k in range(16)]], .013, FT, g, fechado=True)
    return g, B


def tampa(g): return next(o for o in g.children if o.name.startswith('tampa'))


def alicate(loc=(0, 0, 0), e=1.0, pai=None, rot=(0, 0, 0), hexa='#E8453C'):
    """Alicate de ferramenta em pé, boca para cima. Devolve (vazio, [metades]) — girar cada metade em Y abre a boca."""
    g = vazio('alic', loc, pai, rot, e); A, M_ = liso('#AEB9C6', .28, .7), massa(hexa, digital=.2, brilho=.6); H = []
    for s in (1, -1):
        q = vazio('alicm', (0, s * .012, 0), g); H.append(q); bolha('alb', [((s * .030, 0, .02), (s * .050, 0, .16), .042, .036), ((s * .050, 0, .16), (s * .018, 0, .30), .036, .022)], A, .008, 4, q, mao=0)
        for k in range(4): tijolo('ald', (s * .010, 0, .16 + k * .034), (.022, .050, .016), A, .004, pai=q, torto=0, cortes=0)
        rolinho('alc', [(-s * .025, 0, -.02), (-s * .105, 0, -.16), (-s * .090, 0, -.34), (-s * .050, 0, -.46)], .034, M_, q, raios=[.8, 1, 1.05, .9])
    prato('alp', (0, 0, 0), .045, .11, A, g, rot=(90, 0, 0), chanfro=.010); return g, H


def caneca(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, hexa='#C3CDD8'):
    g = vazio('caneca', loc, pai, rot, e); M_ = liso(hexa, .25, .5); prato('cnc', (0, 0, .06), .055, .13, M_, g, r2=.062, chanfro=.008); prato('cnf', (0, 0, .124), .050, .010, massa('#4A3A34', digital=0), g, chanfro=.002)
    rolinho('cna', [(.052, 0, .10), (.105, 0, .095), (.105, 0, .035), (.052, 0, .030)], .012, M_, g); return g


def regua(loc=(0, 0, 0), h=1.0, n=10, pai=None, rot=(0, 0, 0), e=1.0, w=.22):
    """Régua amarela em pé, de frente para quem assiste; n marcas."""
    g = vazio('regua', loc, pai, rot, e); tijolo('rgb', (0, 0, h / 2), (w, .030, h), massa('#F9C846', digital=0, brilho=.5), .010, pai=g, torto=0); P_ = massa('#3A231C', digital=0)
    for k in range(n * 2 + 1): l = w * (.55 if k % 2 == 0 else .30); tijolo('rgm', (-w / 2 + l / 2, -.017, h * (.04 + .92 * k / (n * 2))), (l, .006, .009 if k % 2 else .013), P_, .002, pai=g, torto=0, cortes=0)
    return g


def risquinhos(loc, n=4, pai=None, e=1.0, hexa='#FFFFFF'):
    """Conta de cadeia riscada na parede: quatro em pé e um atravessado."""
    g = vazio('risq', loc, pai, esc=e); M_ = massa(hexa, digital=0); [rolinho('rsq', [(-.06 + k * .04, 0, 0), (-.058 + k * .04, 0, .16)], .0075, M_, g) for k in range(min(4, n))]
    if n > 4: rolinho('rsq', [(-.09, -.004, .03), (.09, -.004, .13)], .0075, M_, g)
    return g


def estrela(loc=(0, 0, 0), e=1.0, hexa='#FFD23C', pontas=7, pai=None):
    """Estouro de desenho: estrela chata virada para quem assiste."""
    g = vazio('estr', loc, pai, esc=e); bm = bmesh.new(); V = []
    for z_, c in ((-.02, 1), (.02, .94)): V.append([bm.verts.new((CO(k * math.pi / pontas) * (1 if k % 2 == 0 else .52) * c, z_, SI(k * math.pi / pontas) * (1 if k % 2 == 0 else .52) * c)) for k in range(pontas * 2)])
    bm.faces.new(V[0]); bm.faces.new(V[1][::-1]); n = pontas * 2; [bm.faces.new((V[0][k], V[1][k], V[1][(k + 1) % n], V[0][(k + 1) % n])) for k in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('estr'); bm.to_mesh(me); bm.free()
    from massinha import _obj
    _obj('estrc', me, massa(hexa, digital=0, brilho=.5), g); return g


def dentinho(loc=(0, 0, 0), l=.44, h=.80, e=1.0, cara=False, oculos=False, pai=None):
    """Dente-personagem: placa de marfim arredondada; com cara quando é segurança. Devolve dict(raiz, olhos, palp)."""
    g = vazio('dentao', loc, pai, esc=e); IV = massa('#FFFBEA', digital=.12, brilho=.75); bolha('dtc', [*[((x_ * l, 0, h * z_), (l * r_, .11, h * .25)) for z_, r_ in ((.24, .31), (.37, .305), (.50, .30), (.63, .29), (.76, .28)) for x_ in (-.20, .20)], ((0, 0, h * .5), (l * .34, .12, h * .47))], IV, .014, 9, g, mao=.004); T = dict(raiz=g, olhos=[], palp=[])
    if cara:
        for s in (1, -1): ol = olho('ol%d' % s, (s * l * .21, -.115, h * .66), .052, g, (0, 0), iris='#2F6FB3', pupila=.62); pp = palpebra('pd%d' % s, (s * l * .21, -.115, h * .66), (.052, .048, .058), IV, g, .20, 0); T['olhos'].append(ol); T['palp'].append(pp); PARES.append((ol, pp))
        rolinho('dtb', [(-.05, -.128, h * .43), (0, -.134, h * .42), (.05, -.128, h * .43)], .009, massa('#A8615C', digital=0), g)
        for s in (1, -1): rolinho('dtbr', [(s * l * .46, 0, h * .42), (s * l * .66, -.05, h * .30), (s * l * .36, -.14, h * .30)], .030, IV, g)
        for s in (1, -1): bola('dtm', (s * l * .30, -.150, h * .30), .042, IV, g, seg=18)
    if oculos: T['oculos'] = oculos_sol(g, -.185, h * .66, 1.35); rolinho('dtf', [(l * .47, -.02, h * .62), (l * .54, -.02, h * .52), (l * .50, -.02, h * .40), (l * .55, -.02, h * .30), (l * .46, -.02, h * .20)], .008, massa('#3A231C', digital=0), g); bola('dtfo', (l * .46, -.04, h * .64), .030, massa('#3A231C', digital=0), g, seg=14)
    return T


def paozinho(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Pão francês com a pestana."""
    g = vazio('pao', loc, pai, rot, e); bolha('pnb', [((-.11, 0, 0), (.11, 0, 0), .080, .080), ((0, 0, .008), (.130, .092, .084))], massa('#D9923F', digital=.3, brilho=.45), .010, 6, g, mao=.004); bolha('pnp', [((-.115, -.006, .066), (.115, .010, .070), .022, .022), ((0, 0, .076), (.095, .022, .020))], massa('#F6D9A0', digital=0), .007, 4, g, mao=.004); return g


def prancheta(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Prancheta com a lista do que NÃO pode: três desenhos com risco."""
    g = vazio('pranch', loc, pai, rot, e); tijolo('pcb', (0, 0, 0), (.52, .030, .68), massa('#A9623F'), .025, pai=g, torto=0); tijolo('pcp', (0, -.020, -.02), (.45, .010, .58), massa('#FFFDF5', digital=0), .006, pai=g, torto=0); tijolo('pcg', (0, -.030, .315), (.20, .03, .07), inox(), .012, pai=g, torto=0); return g


def fardo(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, semente=1):
    """Fardo de feno amarrado."""
    g = vazio('fardo', loc, pai, rot, e); M_ = [massa(c, digital=0) for c in ('#D9C056', '#BFB04A', '#E8D277', '#A9B24C')]; bolha('fdb', [((x, y, z_), (.20, .17, .16)) for x in (-.20, 0, .20) for y in (-.09, .09) for z_ in (.17, .31)], M_[0], .020, 3, g, mao=.030); rd = random.Random(semente)
    for k in range(46):
        x, z_ = rd.uniform(-.36, .36), rd.uniform(.05, .44); f = rd.choice((0, 0, 1)); p = Vector((x, -.27, z_)) if f == 0 else Vector((x, rd.uniform(-.2, .2), .47)); d = Vector((rd.uniform(-1, 1), -.25 if f == 0 else rd.uniform(-.5, .5), rd.uniform(-.5, .5) if f == 0 else .3)).normalized() * rd.uniform(.06, .12); rolinho('fdc', [tuple(p - d), tuple(p + Vector((0, -.01, .01))), tuple(p + d)], .0065, M_[k % 4], g, raios=[1, 1, .5])
    for x in (-.19, .19): rolinho('fdf', [(x, CO(a) * .275, .24 + SI(a) * .255) for a in [k * math.tau / 14 for k in range(14)]], .012, massa('#D8343B', digital=0), g, fechado=True)
    return g


def cipo(p0, p1, n=7, pai=None, m='#4FA45A', r=.020):
    """Folhinhas ao longo de um fio."""
    a, b = Vector(p0), Vector(p1); F_ = []
    for k in range(n): p = a.lerp(b, (k + .5) / n); s = 1 if k % 2 else -1; F_.append(bolha('fcp', [((0, 0, 0), (s * .10, -.02, -.05), .010, .034), ((s * .10, -.02, -.05), (s * .16, -.02, -.09), .034, .006)], massa(m, digital=0), .009, 3, pai, loc=tuple(p), mao=0))
    return F_


def elmo(pai=None, loc=(0, 0, 0), e=1.0, rot=(0, 0, 0)):
    """Elmo de cavaleiro com penacho."""
    g = vazio('elmo', loc, pai, rot, e); A = liso('#C3CDD8', .22, .75); bolha('elb', [((0, 0, .02), (.150, .160, .170)), ((0, -.02, -.09), (.140, .150, .080))], A, .010, 5, g, mao=0); tijolo('elf', (0, -.158, .035), (.190, .030, .026), massa('#1A1520', digital=0), .008, pai=g, torto=0, cortes=0)
    for k in range(3): tijolo('elr', ((k - 1) * .045, -.160, -.060), (.014, .030, .060), massa('#1A1520', digital=0), .005, pai=g, torto=0, cortes=0)
    bolha('elp', [((0, .02, .18), (0, .10, .30), .030, .055), ((0, .10, .30), (0, .24, .26), .055, .030)], massa('#E8453C', digital=.4), .010, 3, g); rolinho('elg', [(CO(a) * .150, SI(a) * .160, -.135) for a in [k * math.tau / 16 for k in range(16)]], .016, ouro(), g, fechado=True); return g


def escudo(pai=None, loc=(0, 0, 0), e=1.0, rot=(0, 0, 0)):
    g = vazio('escudo', loc, pai, rot, e); bolha('ecb', [((0, 0, .04), (.17, .030, .15)), ((0, 0, -.06), (.13, .030, .14)), ((0, 0, -.16), (.05, .028, .07))], massa('#E8453C', digital=.2, brilho=.6), .010, 4, g, mao=0); o = rolinho('ecr', [(.045, -.034, .14), (-.050, -.036, .005), (.045, -.036, .005), (-.040, -.034, -.150)], .022, ouro(), g, raios=[1.2, 1.1, 1.1, .3]); o.data.splines[0].order_u = 2; return g


def picareta(pai=None, loc=(0, 0, 0), e=1.0, rot=(0, 0, 0)):
    g = vazio('picar', loc, pai, rot, e); rolinho('pic', [(0, 0, -.22), (0, 0, 0), (0, 0, .22)], .020, massa('#A9623F', digital=0), g); rolinho('pif', [(-.17, 0, .15), (-.08, 0, .215), (0, 0, .23), (.08, 0, .215), (.17, 0, .15)], .026, liso('#AEB9C6', .28, .7), g, raios=[.2, .9, 1.1, .9, .2]); return g


def relogio_parede(loc=(0, 0, 0), e=1.0, pai=None):
    """Relógio grande de parede, virado para -Y. Devolve (vazio, ponteiro das horas, ponteiro dos minutos, fatia vermelha por hora)."""
    g = vazio('relpar', loc, pai, esc=e); prato('rpb', (0, 0, 0), .56, .08, massa('#D8343B', brilho=.6), g, rot=(90, 0, 0), chanfro=.03); prato('rpf', (0, -.045, 0), .48, .02, massa('#FFFDF5', digital=0), g, rot=(90, 0, 0), chanfro=.006); P_ = massa('#3A231C', digital=0); VM = massa('#F28A7C', digital=0); Q = []
    for k in range(12): a = R(k * 30); tijolo('rpm', (SI(a) * .41, -.062, CO(a) * .41), (.026, .012, .075 if k % 3 == 0 else .042), P_, .004, (0, k * 30, 0), g, torto=0, cortes=0)
    for k in range(8):
        bm = bmesh.new(); c = bm.verts.new((0, 0, 0)); V = [bm.verts.new((SI(R(k * 30 + j * 6)) * .355, 0, CO(R(k * 30 + j * 6)) * .355)) for j in range(6)]; [bm.faces.new((c, V[j], V[j + 1])) for j in range(5)]; me = bpy.data.meshes.new('fatia'); bm.to_mesh(me); bm.free()
        from massinha import _obj
        o = _obj('fatia', me, VM, g); o.location = (0, -.058, 0); Q.append(o)
    H_, M_ = vazio('ph', (0, -.075, 0), g), vazio('pm', (0, -.088, 0), g); tijolo('phb', (0, 0, .115), (.040, .014, .25), P_, .008, pai=H_, torto=0, cortes=0); tijolo('pmb', (0, 0, .165), (.026, .012, .35), P_, .006, pai=M_, torto=0, cortes=0); bola('ppn', (0, -.095, 0), .034, ouro(), g, seg=16); return g, H_, M_, Q


def esteira(loc=(0, 0, 0), l=1.6, pai=None):
    """Esteira de fábrica (o intestino): borracha, roletes, e as bolotas de capim que andam."""
    g = vazio('esteira', loc, pai); tijolo('esb', (0, 0, 0), (l, .34, .09), massa('#4A3A44', digital=.2), .040, pai=g, torto=0); RL = []
    for k in range(6): x = -l / 2 + l * (k + .5) / 6; q = vazio('esr', (x, -.18, 0), g); prato('esrd', (0, 0, 0), .060, .03, inox(), q, rot=(90, 0, 0), chanfro=.006); tijolo('esrm', (0, -.018, .030), (.016, .010, .040), massa('#D8343B', digital=0), .003, pai=q, torto=0, cortes=0); RL.append(q)
    for s in (1, -1): tijolo('esp', (s * l * .38, 0, -.24), (.07, .22, .40), massa('#F4B92E', digital=.2), .014, pai=g)
    return g, RL


def bolota(loc=(0, 0, 0), e=1.0, pai=None, semente=1):
    g = vazio('bolota', loc, pai, esc=e); bolha('blt', [((0, 0, 0), (.085, .080, .080))], massa('#B9A03E', digital=.4), .012, 3, g, mao=.012); rd = random.Random(semente); [rolinho('bltc', [tuple(Vector((SI(a), -.5, CO(a))).normalized() * .080), tuple(Vector((SI(a + .5), -.6, CO(a + .5))).normalized() * .098)], .008, massa('#E8D277', digital=0), g) for a in [rd.uniform(0, 6.28) for _ in range(7)]]; return g


def capa_certo(loc, e=1.0, pai=None): g = certo(loc, e); g.parent = pai if pai else g.parent; return g


def predio(loc=(0, 0, 0), n=(3, 3), pai=None):
    """Condomínio de caixas de papelão. Devolve (vazio, [(x, y, z) das janelas])."""
    g = vazio('predio', loc, pai); J_ = []; CO_ = ('#D8A76A', '#E0B47C', '#C9955A', '#DDB083')
    for i in range(n[0]):
        for k in range(n[1]):
            x, z_ = (i - (n[0] - 1) / 2) * .52, .24 + k * .47; tijolo('pdc', (x, 0, z_), (.50, .50, .45), massa(CO_[(i + 2 * k) % 4], digital=.35, brilho=.15), .012, (0, (i * 3 + k * 5) % 5 - 2, 0), g, torto=.006); prato('pdj', (x, -.252, z_ - .01), .150, .02, massa('#4A2C1C', digital=0, brilho=.1), g, rot=(90, 0, 0), chanfro=.003); J_.append((x, -.20, z_)); tijolo('pdf', (x, -.254, z_ + .19), (.10, .01, .05), massa('#C08A4C', digital=0), .002, pai=g, torto=0, cortes=0)
    return g, J_


def pantufa(pai, loc, e=1.0, hexa='#F2668B', vira=0):
    """Pantufa fofa."""
    g = vazio('pantufa', loc, pai, (0, 0, vira), e); bolha('ptb', [((0, -.030, .035), (.075, .125, .050)), ((0, -.085, .055), (.066, .062, .050))], massa(hexa, digital=.5), .010, 4, g, mao=.004); tijolo('pts', (0, -.030, .008), (.150, .255, .022), massa('#FFF6E4', digital=0), .010, pai=g, torto=0); bola('ptp', (0, -.115, .105), .030, massa('#FFFFFF', digital=.4), g, seg=14); return g


def maca(loc=(0, 0, 0), l=1.5):
    """Mesa do veterinário."""
    g = vazio('maca', loc); tijolo('mct', (0, 0, .60), (l, .72, .07), inox(), .025, pai=g, torto=0); bolha('mcp', [((x, 0, .640), (.26, .32, .030)) for x in (-l * .3, -l * .1, l * .1, l * .3)], massa('#BFE3F5', digital=.3), .016, 4, g); prato('mcb', (0, 0, .30), .10, .56, inox(), g); prato('mcf', (0, 0, .04), .34, .06, inox(), g, chanfro=.02); return g


def botao_insc(loc=(0, 0, 0), e=1.0, txt='INSCREVA-SE', hexa='#E0242C'):
    g = vazio('btinsc', loc, esc=e); tijolo('bib', (0, 0, 0), (1.30, .16, .36), massa(hexa, digital=.15, brilho=.6), .075, pai=g, torto=0); letras(txt, (0, -.085, 0), .205, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .010, g); return g
