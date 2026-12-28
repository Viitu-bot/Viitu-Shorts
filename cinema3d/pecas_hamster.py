"""Peças do bv009 (o hamster que fugiu de novo): o Farofa, a gaiola de andares, a rodinha, o aquário cheio de papel com a toca por dentro, o vaso da samambaia.
Mesmo jeito do pecas_coelho.py: cada função monta a peça e devolve o que se mexe."""
from pecas_coelho import *
from pecas_peixe import vidro, lamina, moldura
from pecas_galinha import placa, _some

CARA, CARA2, BRANCO_H = '#E8A04E', '#C97A34', '#FFF6E8'
MAO_H = '#F4A9A0'


# ---------- o Farofa ----------
def gorro_preso(pai, loc=(0, .010, .122), e=1.0, rot=(-8, 0, 6)):
    """Gorrinho listrado de presidiário: a marca do Farofa."""
    g = vazio('gpreso', loc, pai, rot, e); P_, B_ = massa('#2B2733', digital=.3), massa('#FFFBEF', digital=.3)
    for k, (z, r) in enumerate(((0, .098), (.024, .096), (.048, .088), (.070, .074))): prato('gpz', (0, 0, z), r, .026, (P_, B_)[k % 2], g, r2=r * (.985 if k < 2 else .90), chanfro=.006)
    bola('gpt', (0, 0, .084), (.060, .060, .018), P_, g, seg=20); bola('gpp', (0, 0, .106), .022, B_, g, seg=16); return g
def hamster(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.10, boca='feliz', pose='pe', cor_=CARA, preso=True, maos=None, e=1.0, pai=None, cheia=0, mascara=None):
    """Bolota de bochecha. Focinho para -Y. 'pe' (em pé, mãozinhas) · 'quatro' (andando). cheia 0..1 = comida na bochecha."""
    P_, B_, RS = feltro(cor_), feltro(BRANCO_H), massa(MAO_H, digital=0, brilho=.5); z = vazio('hamster', loc, pai, (0, 0, vira), e); BR, PN = {}, {}
    if pose == 'pe':
        cp = bolha('hcorpo', [((0, .020, .190), (.168, .150, .170)), ((0, .005, .310), (.140, .125, .110))], P_, .0115, 8, z, mao=.007); hz = (0, -.030, .440); bolha('hbarr', [((0, -.055, .195), (.122, .098, .135)), ((0, -.050, .300), (.090, .088, .080))], B_, .0105, 8, z, mao=.005)
        for s in (1, -1):
            q = PN[s] = vazio('perna', (s * .080, -.040, .040), z); bolha('hpe', [((0, -.050, -.012), (.040, .075, .026)), *[((s * d, -.116, -.014), (.013, .024, .013)) for d in (-.022, 0, .022)]], RS, .0075, 4, q, mao=0)
            o0 = Vector((s * .118, -.040, .315)); pts = [Vector(a) for a in (maos or {}).get(s, [(s * .120, -.120, .270), (s * .052, -.165, .275)])]; o = BR[s] = vazio('ombro', o0, z); rel = [Vector((0, 0, 0))] + [a - o0 for a in pts]
            bolha('hbraco', [(a, b, .040 - .004 * i, .036 - .004 * i) for i, (a, b) in enumerate(zip(rel, rel[1:]))], P_, .0085, 5, o, mao=0); f = rel[-1]; bolha('hmao', [(f, (.030, .028, .026)), *[((f.x + d, f.y - .024, f.z - .006), (.010, .016, .010)) for d in (-.017, 0, .017)]], RS, .0065, 3, o, mao=0); o['mao'] = tuple(f)
        rb = (0, .172, .110)
    else:
        cp = bolha('hcorpo', [((0, .130, .165), (.150, .175, .150)), ((0, -.020, .170), (.130, .130, .125))], P_, .0115, 8, z, mao=.007); hz = (0, -.165, .235); bolha('hbarr', [((0, .080, .118), (.125, .185, .098))], B_, .0105, 6, z, mao=.005)
        for s in (1, -1):
            q = BR[s] = vazio('ombro', (s * .078, -.060, .090), z); bolha('hpata', [((0, 0, .010), (0, -.012, -.055), .036, .026)], P_, .009, 4, q, mao=0); bolha('hpatm', [((0, -.032, -.076), (.026, .036, .016))], RS, .0075, 3, q, mao=0)
            q = PN[s] = vazio('perna', (s * .096, .185, .090), z); bolha('hpata', [((0, 0, .010), (0, -.006, -.050), .046, .030)], P_, .009, 4, q, mao=0); bolha('hpatm', [((0, -.034, -.076), (.028, .050, .016))], RS, .0075, 3, q, mao=0)
        rb = (0, .305, .165)
    bola('hrabo', rb, (.022, .030, .022), RS, z, seg=16); h = vazio('cabeca', hz, z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bocas={}, bracos=BR, pernas=PN, corpo=cp, pose=pose, boch={})
    bolha('hcran', [((0, .010, .020), (.158, .138, .128)), ((0, -.030, -.030), (.130, .115, .090))], P_, .0100, 8, h, mao=.004); bolha('hfoc', [((0, -.095, -.044), (.082, .062, .054)), *[((s * .034, -.128, -.034), (.038, .030, .030)) for s in (1, -1)], ((0, -.090, .030), (.022, .050, .075))], B_, .0080, 6, h, mao=0)
    for s in (1, -1):
        b = T['boch'][s] = vazio('boch', (s * .108, -.062, -.052), h); bola('hbo', (0, 0, 0), (.068, .066, .062), B_, b, seg=28); bola('hbr', (s * .036, -.044, .010), (.020, .011, .016), massa('#F7A9A4', digital=0, mancha=0, calombo=0), b, rot=(0, 0, s * 42), seg=16)
        bolha('hor', [((s * .112, .020, .118), (.046, .018, .046))], P_, .008, 4, h, mao=0); bolha('horr', [((s * .112, .004, .116), (.028, .012, .028))], RS, .0065, 3, h, mao=0)
        ex = (s * .070, -.108, .032); ol = olho('oh%d' % s, ex, .044, h, mira, iris='#2A1812', pupila=.82); T['olhos'].append(ol); T['palp'].append(palpebra('ph%d' % s, ex, (.044, .042, .050), P_, h, palp, s * 6)); PARES.append((ol, T['palp'][-1]))
        rolinho('hsob', [(s * .036, -.122, .098), (s * .068, -.122, .112), (s * .104, -.100, .102)], .0085, massa(CARA2 if cor_ == CARA else '#5E6675', digital=0), h, raios=[1.1, 1.1, .5])
        for dz in (.010, -.006): rolinho('hbig', [(s * .056, -.142, -.030 + dz * .5), (s * .120, -.158, -.026 + dz * 2), (s * .168, -.140, -.034 + dz * 3.4)], .0024, liso('#E9DCCB', .4), h, raios=[1, .8, .3])
    bolha('hnar', [((0, -.158, -.014), (.018, .012, .012))], massa('#E77F86', digital=0, brilho=.7), .0045, 3, h, mao=0); [tijolo('hden', (s * .0095, -.140, -.076), (.018, .010, .028), massa('#FFFBEA', digital=0, brilho=.8), .004, pai=h, torto=0, cortes=0) for s in (1, -1)]
    ab = vazio('bocaaberta', (0, -.108, -.080), h); bola('hba', (0, 0, 0), (.036, .034, .030), massa('#7A2A34', digital=0), ab, seg=20); bola('hbl', (0, -.018, -.014), (.022, .018, .010), massa('#F0788A', digital=0, brilho=.6), ab, seg=16); T['bocas']['aberta'] = ab
    for k, v in {'feliz': [(-.050, -.142, -.050), (-.024, -.154, -.064), (0, -.157, -.050), (.024, -.154, -.064), (.050, -.142, -.050)], 'reta': [(-.034, -.148, -.062), (0, -.156, -.058), (.034, -.148, -.062)], 'triste': [(-.038, -.146, -.072), (0, -.156, -.056), (.038, -.146, -.072)]}.items(): T['bocas'][k] = rolinho('hboca', v, .0048, massa('#A8615C', digital=0), h)
    fala_c(T, boca); enche(T, cheia); T['gorro'] = gorro_preso(h) if preso else None
    if mascara: bolha('hmasc', [((0, -.030, .052), (.170, .122, .070))], massa(mascara, digital=.2, brilho=.6), .008, 5, h, mao=0) if 0 else [rolinho('hma', [(s * .070 + CO(a) * .058, -.140 + .016 * abs(CO(a)), .032 + SI(a) * .060) for a in [k * math.tau / 16 for k in range(16)]], .013, massa(mascara, digital=0, brilho=.6), h, fechado=True) for s in (1, -1)] + [fita('hmf', [(-.158, -.02, .060), (-.090, -.118, .088), (0, -.138, .092), (.090, -.118, .088), (.158, -.02, .060)], .030, .012, massa(mascara, digital=0, brilho=.6), h)]
    return T
def enche(T, k):
    """Bochecha: 0 vazia .. 1 entupida de comida (2 = exagero)."""
    for s, b in T['boch'].items(): b.scale = (1 + .62 * k, 1 + .42 * k, 1 + .52 * k); b.location = (s * (.108 + .030 * k), -.062, -.052 - .012 * k)
def corre_h(T, t, v=26, a=34, on=1):
    """Corridinha de quatro patas (ou passinho em pé)."""
    f = SI(t * v)
    for d, g in ((T['bracos'], 1), (T['pernas'], -1)):
        if T['pose'] == 'pe' and d is T['bracos']: continue
        for s, o in d.items(): o.rotation_euler = (R(a * f * s * g * on), 0, 0)
def cava_h(T, t, v=30, a=38):
    for s, o in T['bracos'].items(): o.rotation_euler = (R(-30 + a * SI(t * v + (0 if s > 0 else math.pi))), 0, 0)


# ---------- coisas ----------
def semente_g(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """Semente de girassol."""
    g = vazio('sem', loc, pai, rot, e); bolha('smc', [((0, 0, 0), (0, .036, .002), .020, .010)], massa('#3A3440', digital=0, brilho=.5), .006, 3, g, mao=0).scale = (1, 1, .6); [rolinho('sml', [(x, -.016, .0095), (x * .7, .010, .0105), (x * .3, .034, .006)], .0032, massa('#FFFBEF', digital=0), g) for x in (-.010, 0, .010)]; return g
def rodinha(loc=(0, 0, 0), r=.34, w=.26, e=1.0, pai=None, hexa='#12A5A0', furada=False, vira=90):
    """Rodinha: pista larga, fundo fechado, pé firme. vira=90 mostra de lado (ele corre para a direita). Devolve (grupo, roda que gira em Y local)."""
    g = vazio('rodg', loc, pai, (0, 0, vira - 90), e); W = vazio('roda', (0, 0, r + .07), g); m, m2 = massa(hexa, digital=.3, brilho=.6), massa('#FFF6E4', digital=.2)
    n = 40; [rolinho('rar', [(CO(a) * r, y, SI(a) * r) for a in [k * math.tau / n for k in range(n)]], .020, m, W, fechado=True) for y in (-w / 2, w / 2)]
    if furada: [rolinho('rba', [(CO(a) * r, -w / 2, SI(a) * r), (CO(a) * r, 0, SI(a) * r), (CO(a) * r, w / 2, SI(a) * r)], .009, m2, W) for a in [k * math.tau / 22 for k in range(22)]]
    else: [tijolo('rpi', (CO(a) * r, 0, SI(a) * r), (.016, w, r * .172), (m2, massa('#F6E3BE', digital=.2))[k % 2], .003, (0, -math.degrees(a), 0), W, torto=0, cortes=0) for k, a in enumerate([j * math.tau / 38 for j in range(38)])]
    prato('rfu', (0, w / 2 + .012, 0), r, .022, m2 if not furada else m, W, rot=(90, 0, 0), chanfro=.004) if not furada else [rolinho('rra', [(0, w / 2, 0), (CO(a) * r, w / 2, SI(a) * r)] if 0 else [(-CO(a) * r, w / 2, -SI(a) * r), (0, w / 2, 0), (CO(a) * r, w / 2, SI(a) * r)], .012, m, W) for a in (0, math.pi / 3, 2 * math.pi / 3)]
    [bola('rpt', (CO(a) * r * .55, w / 2 - .002, SI(a) * r * .55), (.045, .010, .045), m, W, seg=16) for a in [j * math.tau / 5 for j in range(5)]] if not furada else None
    M_ = massa('#F4B92E', digital=.2, brilho=.6); [rolinho('rpe', [(s * r * .62, w / 2 + .07, .02), (s * r * .30, w / 2 + .06, r * .62), (0, w / 2 + .05, r + .07)], .026, M_, g) for s in (1, -1)]; bola('reix', (0, w / 2 + .04, r + .07), (.045, .05, .045), M_, g, seg=18); rolinho('rpb', [(-r * .72, w / 2 + .07, .02), (0, w / 2 + .07, .02), (r * .72, w / 2 + .07, .02)], .024, M_, g); return g, W
def gaiola_torre(loc=(0, 0, 0), L=.95, P=.62, H=1.75, e=1.0, pai=None, hexa='#7A5BD0'):
    """Gaiola alta de três andares, com rampinha. Devolve (grupo, alturas dos andares)."""
    g = vazio('torre', loc, pai, esc=e); A = liso('#B9C4D2', .25, .7); B = massa(hexa, digital=.2, brilho=.6); Z = [.10, .10 + (H - .1) / 3, .10 + 2 * (H - .1) / 3]; tijolo('gab', (0, 0, .05), (L + .08, P + .08, .10), B, .03, pai=g); b = lambda x, y: rolinho('gar', [(x, y, .10), (x, y, H / 2), (x, y, H)], .0100, A, g)
    for i in range(9): x = -L / 2 + L * i / 8; b(x, P / 2); (b(x, -P / 2) if i in (0, 1, 7, 8) else None)
    for y in (-P / 6, P / 6): b(-L / 2, y); b(L / 2, y)
    for zz in (Z[1], Z[2], H): [rolinho('gah', [(-L / 2, y, zz), (0, y, zz), (L / 2, y, zz)], .0115, A, g) for y in (P / 2, -P / 2)]; [rolinho('gah', [(x, -P / 2, zz), (x, 0, zz), (x, P / 2, zz)], .0115, A, g) for x in (-L / 2, L / 2)]
    for k, zz in enumerate(Z[1:]): s = (-1, 1)[k]; tijolo('gan', (s * L * .17, .02, zz), (L * .62, P * .86, .035), massa(('#F4B92E', '#F2668B')[k], digital=.2), .012, pai=g, torto=0); d = Vector((s * -L * .42, .02, zz - (H - .1) / 3 + .03)); c = Vector((s * -L * .14, .02, zz)); m_ = (d + c) / 2; v = c - d; tijolo('gram', tuple(m_), (v.length, .16, .022), massa('#C98544'), .006, (0, -math.degrees(math.atan2(v.z, v.x)), 0), g, torto=0)
    tijolo('gto', (0, 0, H + .03), (L + .06, P + .06, .06), B, .025, pai=g); return g, Z
def rolo_papel(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, ponta=.22):
    g = vazio('rolo', loc, pai, rot, e); m = massa('#FFFDF7', digital=.5, sss=.3); prato('rlc', (0, 0, 0), .130, .24, m, g, rot=(0, 90, 0), chanfro=.02); prato('rlt', (0, 0, 0), .048, .246, massa('#B98A5A', digital=.2), g, rot=(0, 90, 0), chanfro=.002); [prato('rlv', (0, 0, 0), .020, .250, massa('#5E4632', digital=0), g, rot=(0, 90, 0), chanfro=0)]
    if ponta: fita('rlf', [(0, -.128, .02), (0, -.136, -.06), (0, -.140, -ponta)], .235, .010, m, g)
    return g
def papel_picado(loc=(0, 0, 0), r=(.30, .22), h=.10, n=40, pai=None, e=1.0, semente=1, cores=('#FFFDF7', '#FFF6E4', '#F3E6D2')):
    """Montinho fofo de papel rasgado."""
    g = vazio('papp', loc, pai, esc=e); rd = random.Random(semente); M_ = [massa(c, digital=.4, sss=.3) for c in cores]; bolha('ppb', [((0, 0, h * .35), (r[0] * .82, r[1] * .82, h * .62))], M_[0], .02, 6, g, mao=.02)
    for i in range(n): a, d = rd.uniform(0, math.tau), rd.uniform(.15, 1) ** .6; x, y = CO(a) * r[0] * d, SI(a) * r[1] * d; zz = h * (1 - d * d) * .9 + .015; q = rd.uniform(0, 180); fita('ppf', [(x - .035 * CO(q), y - .035 * SI(q), zz), (x, y, zz + rd.uniform(.012, .035)), (x + .035 * CO(q), y + .035 * SI(q), zz)], rd.uniform(.020, .034), .007, M_[i % 3], g)
    return g
def samambaia(loc=(0, 0, 0), e=1.0, pai=None, n=11, semente=2, hexa='#E07B45', cavada=False):
    """O vaso da vó. Devolve (grupo, folhas)."""
    g = vazio('vasog', loc, pai, esc=e); m = massa(hexa); prato('vsc', (0, 0, .17), .20, .32, m, g, r2=.27, chanfro=.02); prato('vsb', (0, 0, .345), .295, .07, m, g, chanfro=.02); bolha('vst', [((0, 0, .365), (.25, .25, .035))] + ([((.05, -.06, .39), (.10, .09, .05))] if cavada else []), massa('#6B4530', digital=1.2), .014, 6, g, mao=.014); rd = random.Random(semente); L = []; V_ = [massa(c) for c in ('#3FA45A', '#57B96A', '#2F8F4E')]
    for i in range(n):
        a = i * math.tau / n + rd.uniform(-.2, .2); l = rd.uniform(.34, .52); q = vazio('fronde', (CO(a) * .10, SI(a) * .10 + .02, .375), g, (0, 0, math.degrees(a))); al = rd.uniform(.22, .40); pts = [(l * u, 0, al * math.sin(u * math.pi * .78)) for u in (0, .25, .5, .75, 1)]; rolinho('frc', pts, .010, V_[2], q, raios=[1.2, 1, .9, .7, .4])
        for u in [k / 9 for k in range(1, 10)]: x, zz = l * u, al * math.sin(u * math.pi * .78); w = .10 * (1 - .62 * u); [bolha('frf', [((x, s * .008, zz), (x + .018, s * w, zz - .020), .017, .007)], V_[i % 2], .009, 2, q, mao=0) for s in (1, -1)]
        L.append(q)
    return g, L
def cartaz(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    """PROCURADO: a cara do Farofa no cartaz."""
    g = vazio('cartaz', loc, pai, rot, e); tijolo('ctp', (0, 0, 0), (.62, .020, .84), massa('#F6E3BE', digital=.4), .010, pai=g); letras('PROCURADO', (0, -.016, .310), .100, massa('#8A1E1E', digital=0), FONTE, (90, 0, 0), .010, g); letras('FAROFA', (0, -.016, -.330), .115, massa('#3A2418', digital=0), FONTE, (90, 0, 0), .010, g); C_ = massa(CARA, digital=0); B_ = massa(BRANCO_H, digital=0)
    prato('cta', (0, -.012, -.010), .185, .012, C_, g, rot=(90, 0, 0), chanfro=.004); [prato('cto', (s * .145, -.010, .140), .052, .012, C_, g, rot=(90, 0, 0), chanfro=.004) for s in (1, -1)]; [prato('ctb', (s * .080, -.020, -.075), .080, .012, B_, g, rot=(90, 0, 0), chanfro=.004) for s in (1, -1)]; [prato('cte', (s * .068, -.022, .030), .027, .012, massa('#2A1812', digital=0, brilho=.8), g, rot=(90, 0, 0), chanfro=.004) for s in (1, -1)]; bola('ctn', (0, -.030, -.045), (.018, .010, .013), massa('#E77F86', digital=0), g, seg=14); [tijolo('ctg', (0, -.012, .130 + .032 * k), (.24 - .03 * k, .014, .030), massa(('#2B2733', '#FFFBEF', '#2B2733')[k], digital=0), .004, pai=g, torto=0, cortes=0) for k in range(3)]; return g
def lupa(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    g = vazio('lupa', loc, pai, rot, e); rolinho('lpa', [(CO(a) * .13, 0, SI(a) * .13) for a in [k * math.tau / 24 for k in range(24)]], .020, massa('#F4B92E', digital=0, brilho=.7), g, fechado=True); lamina('lpv', (0, 0, 0), (.20, .006, .20), vidro('#E4F8FF', .10, .92), g); rolinho('lpc', [(.095, 0, -.095), (.16, 0, -.16), (.25, 0, -.25)], .028, massa('#7A3B22', digital=.2), g, raios=[.8, 1, 1.1]); return g


# ---------- o aquário de papel, com a toca por dentro ----------
SALAS = dict(quarto=(-.30, .30, .150, .105), despensa=(.30, .20, .150, .095))
TUNEL = [((.02, .74), (.02, .52)), ((.02, .52), (-.22, .34)), ((-.16, .31), (.20, .22))]
def _dentro(x, z, folga=0, tunel=TUNEL, salas=SALAS, r=.062):
    if any(((x - a) / (rx + folga)) ** 2 + ((z - b) / (rz + folga)) ** 2 < 1 for a, b, rx, rz in salas.values()): return True
    p = Vector((x, z))
    for a, b in tunel:
        a, b = Vector(a), Vector(b); d = b - a; u = max(0, min(1, (p - a).dot(d) / d.dot(d)))
        if (p - a - d * u).length < r + folga: return True
    return False
def terreno(loc=(0, 0, 0), L=1.50, P=.50, H=1.02, nivel=.64, e=1.0, pai=None, toca=True, tampa_=False, semente=3, hexa='#2C6FB8', luzes=True):
    """Aquário grande, cheio de papel picado até o nível. toca=True abre o corredor, o quarto e a despensa no corte. Devolve dict."""
    g = vazio('terr', loc, pai, esc=e); moldura(g, L, P, H, hexa); rd = random.Random(semente); y0 = -P / 2 + .03; tijolo('tefu', (0, .06, nivel / 2), (L - .04, P - .16, nivel - .05), massa('#C9A57C', digital=1.0), .02, pai=g)
    passo, partes = .062, []; i = 0
    for a in range(int((L - .05) / passo) + 1):
        for b in range(int(nivel / passo) + 1):
            x = -L / 2 + .04 + a * passo + rd.uniform(-.014, .014); zz = .035 + b * passo + rd.uniform(-.012, .012)
            if zz > nivel + .02 * math.sin(x * 7) or (toca and _dentro(x, zz, .030)): continue
            partes.append(((x, y0 + .055, zz), (rd.uniform(.040, .050), .060, rd.uniform(.036, .046))))
    bolha('tepa', partes, massa('#FFF8EA', digital=1.1, sss=.3), .015, 4, g, mao=.010); M_ = [massa(c, digital=.3, sss=.3) for c in ('#FFFDF7', '#F3E6D2', '#FFFFFF')]
    for k in range(150):
        x, zz = rd.uniform(-L / 2 + .05, L / 2 - .05), rd.uniform(.04, nivel - .01)
        if toca and _dentro(x, zz, .045): continue
        q = rd.uniform(0, math.pi); y = y0 - .008; fita('tefi', [(x - .034 * math.cos(q), y, zz - .034 * math.sin(q)), (x, y - .007, zz), (x + .034 * math.cos(q), y, zz + .034 * math.sin(q))], .020, .006, M_[k % 3], g)
    for k in range(60): x, y = rd.uniform(-L / 2 + .06, L / 2 - .06), rd.uniform(y0 + .02, P / 2 - .05); (None if toca and abs(x - .02) < .085 and y < 0 else fita('teft', [(x - .035, y, nivel + .012), (x, y + rd.uniform(-.02, .02), nivel + rd.uniform(.02, .045)), (x + .035, y, nivel + .010)], .026, .007, M_[k % 3], g))
    A = dict(raiz=g, L=L, P=P, H=H, nivel=nivel); A['frente'] = lamina('tev', (0, -P / 2 - .004, H / 2), (L - .03, .004, H - .03), vidro('#F2FBFE', .012, .985), g)
    if luzes: [lamina('teb', (x, -P / 2 - .012, H * .72), (w, .003, H * .36), vidro('#FFFFFF', .30, 1), g, (0, 24, 0)) for x, w in ((L * .34, .050), (L * .40, .018))]
    if tampa_: A['tampa'] = tampa_tela(g, (0, 0, H + .03), L, P)
    return A
def tampa_tela(pai=None, loc=(0, 0, 0), L=1.50, P=.50, hexa='#2C6FB8', rot=(0, 0, 0), e=1.0):
    g = vazio('tampat', loc, pai, rot, e); m = massa(hexa, digital=.2, brilho=.6); c = [(-L / 2, -P / 2, 0), (L / 2, -P / 2, 0), (L / 2, P / 2, 0), (-L / 2, P / 2, 0)]; [rolinho('ttm', [c[i], tuple((Vector(c[i]) + Vector(c[(i + 1) % 4])) / 2), c[(i + 1) % 4]], .026, m, g) for i in range(4)]; A = liso('#B9C4D2', .25, .7)
    [rolinho('ttx', [(-L / 2 + L * k / 14, -P / 2, 0), (-L / 2 + L * k / 14, 0, 0), (-L / 2 + L * k / 14, P / 2, 0)], .006, A, g) for k in range(1, 14)]; [rolinho('tty', [(-L / 2, -P / 2 + P * k / 5, 0), (0, -P / 2 + P * k / 5, 0), (L / 2, -P / 2 + P * k / 5, 0)], .006, A, g) for k in range(1, 5)]; return g
def caminha_h(loc=(0, 0, 0), e=1.0, pai=None, hexa='#7A5BD0'):
    """Cama de hotel em miniatura."""
    g = vazio('cama', loc, pai, esc=e); tijolo('cmb', (0, 0, .055), (.52, .36, .09), massa('#C98544'), .02, pai=g); tijolo('cmc', (-.25, 0, .16), (.05, .38, .28), massa('#A9623F'), .025, pai=g); bolha('cmm', [((.02, 0, .120), (.24, .165, .045))], massa('#FFFDF7', digital=.5, sss=.3), .012, 6, g, mao=.008); bolha('cmt', [((-.165, 0, .170), (.065, .125, .040))], massa('#FFFFFF', digital=.4, sss=.3), .010, 5, g, mao=.004); return g
