"""Peças do bv008 "O relatório do gato": o caderninho, as páginas rabiscadas, o sofá, o carimbo, o controle, o cofre, a armadilha, o farol e o barquinho."""
from pecas_agua import *
from pecas_peixe import vidro
from pecas_galinha import placa

CO, SE = math.cos, math.sin
TINTA = '#2B2733'
def _circ(cx, cz, rx, rz, n=18, y=0, a0=0, a1=math.tau): return [(cx + rx * CO(a0 + (a1 - a0) * k / n), y, cz + rz * SE(a0 + (a1 - a0) * k / n)) for k in range(n + (1 if a1 - a0 < math.tau - .01 else 0))]


# ---------- sala ----------
def sofa(loc=(0, 0, 0), e=1.0, hexa='#7A5BD0', larg=1.7, alm=True):
    """Sofá gordinho com vão embaixo (é onde o gato guarda as coisas)."""
    g = vazio('sofa', loc, esc=e); m, m2 = massa(hexa), massa('#F4B92E'); L = larg / 2
    tijolo('sfb', (0, 0, .27), (larg, .74, .16), m, .06, pai=g); tijolo('sfe', (0, .32, .62), (larg, .20, .66), m, .09, pai=g)
    for s in (1, -1): tijolo('sfa', (s * (L - .02), -.02, .46), (.20, .80, .36), m, .09, pai=g); prato('sfr', (s * (L - .02), -.425, .60), .098, .03, massa(hexa, digital=.3, brilho=.6), g, rot=(90, 0, 0)); bolha('sfc', [((s * .24, -.05, .40), (s * .52, -.05, .40), .115, .115), ((s * .38, -.18, .38), (.24, .17, .09)), ((s * .38, .06, .38), (.24, .17, .09))], massa(hexa, brilho=.5), .018, 5, g, mao=.008)
    [prato('sfp', (sx * (L - .12), y, .095), .040, .19, massa('#8A5A3C', digital=0), g, r2=.030) for sx in (1, -1) for y in (-.26, .24)]
    if alm: bolha('sfl', [((L - .34, .10, .62), (.17, .09, .16))], m2, .014, 5, g, mao=.008)
    return g


# ---------- o caderninho ----------
def pata_tinta(loc=(0, 0, 0), e=1.0, hexa=TINTA, pai=None, rot=(0, 0, 0), fundo=.010):
    """Marca de pata, virada para -Y."""
    g = vazio('patat', loc, pai, rot, e); m = massa(hexa, digital=0, brilho=.6); bolha('ptm', [((0, 0, -.030), (.052, fundo, .038)), ((.030, 0, -.046), (.028, fundo, .024)), ((-.030, 0, -.046), (.028, fundo, .024))], m, .007, 4, g, mao=0)
    [bola('ptd', (x, 0, z), (.021, fundo, .027), m, g, seg=14, rot=(0, r, 0)) for x, z, r in ((-.066, .018, -22), (-.024, .052, -6), (.024, .052, 6), (.066, .018, 22))]; return g
def espiral(pai, x0, x1, z, y=0, n=9, r=.026):
    m = inox(); [rolinho('esp', [(x0 + (x1 - x0) * k / (n - 1), y + r * CO(a), z + r * SE(a)) for a in [q * math.tau / 10 for q in range(10)]], .0065, m, pai, fechado=True) for k in range(n)]
def caderno(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, hexa='#D8343B', txt='RELATÓRIO'):
    """Fechado, de capa para -Y: .44 de largura, .58 de altura."""
    g = vazio('caderno', loc, pai, rot, e); tijolo('cdm', (0, .012, 0), (.42, .036, .56), massa('#FFFDF5', digital=0), .006, pai=g, torto=0); m = massa(hexa, digital=.5, brilho=.6); tijolo('cdc', (0, -.014, 0), (.44, .018, .58), m, .012, pai=g, torto=0); tijolo('cdt', (0, .038, 0), (.44, .014, .58), m, .012, pai=g, torto=0)
    tijolo('cde', (0, -.026, .125), (.37, .010, .135), massa('#FFF6E4', digital=0), .012, pai=g, torto=0, cortes=0); letras(txt, (0, -.032, .125), .078 if len(txt) > 7 else .10, massa(TINTA, digital=0), FONTE, (90, 0, 0), .008, g); pata_tinta((0, -.030, -.100), 1.35, '#FFF6E4', g); espiral(g, -.18, .18, .292, .012, 8); return g
def lapis(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, hexa='#F4B92E'):
    """Lápis em pé: ponta embaixo, na origem."""
    g = vazio('lapis', loc, pai, rot, e); prato('lpp', (0, 0, .012), .004, .024, massa(TINTA, digital=0), g, r2=.010, chanfro=0); prato('lpm', (0, 0, .044), .010, .042, massa('#EAD3B6', digital=0), g, r2=.026, chanfro=0); prato('lpc', (0, 0, .215), .026, .30, massa(hexa, digital=0, brilho=.7), g, chanfro=.003, seg=6); prato('lpf', (0, 0, .378), .027, .030, inox(), g); prato('lpb', (0, 0, .410), .025, .04, massa('#F2668B', digital=0), g, chanfro=.010); return g
def folhao(titulo='PÁGINA 1', loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None, linhas=True):
    """Página aberta, grande, de frente para -Y: 1.30 × 1.72, centro na origem. Os desenhos entram como filhos, em y = -.03."""
    g = vazio('folhao', loc, pai, rot, e); tijolo('fob', (0, .034, 0), (1.36, .03, 1.78), massa('#D8343B', digital=.5), .03, pai=g, torto=0); tijolo('fop', (0, 0, 0), (1.30, .03, 1.72), massa('#FFFBEF', digital=.15, mancha=.02), .012, pai=g, torto=0)
    if linhas: [tijolo('fol', (0, -.0155, .56 - .125 * k), (1.26, .004, .007), massa('#A9CFEA', digital=0), 0, pai=g, torto=0, cortes=0) for k in range(11)]; tijolo('fom', (-.50, -.0160, -.02), (.008, .004, 1.66), massa('#F29AA8', digital=0), 0, pai=g, torto=0, cortes=0)
    espiral(g, -.56, .56, .875, .010, 13, .036)
    if titulo: letras(titulo, (0, -.020, .66), .150, massa('#2D5FA8', digital=0), FONTE, (90, 0, 0), .012, g)
    return g


# ---------- rabiscos (desenhados pelo gato, tortinhos) ----------
def risco(pts, pai, r=.012, hexa=TINTA, fechado=False): return rolinho('rab', [(x, -.030, z) for x, z in pts], r, massa(hexa, digital=0, brilho=.3), pai, fechado=fechado)
def r_gata(pai, x=0, z=0, e=1.0, vo_=True):
    """A vó desenhada como gata: orelha, óculos, bigode, corpo de palito e rabo."""
    g = vazio('rgata', (x, 0, z), pai, esc=e); risco([(a, c) for a, _, c in _circ(0, .20, .17, .15)], g, fechado=True)
    for s in (1, -1): risco([(s * .15, .27), (s * .15, .42), (s * .055, .345)], g); [risco([(s * .10, .165 + d), (s * .26, .165 + d * 2.4)], g, .007) for d in (-.02, .02)]
    if vo_: [risco([(s * .070 + a, c) for a, _, c in _circ(0, .225, .055, .045, 10)], g, .010, '#B8203A', True) for s in (1, -1)]; risco([(-.016, .230), (.016, .230)], g, .009, '#B8203A')
    else: [risco([(s * .065, .245), (s * .065, .205)], g, .013) for s in (1, -1)]
    risco([(-.06, .125), (0, .105), (.06, .125)], g, .010, '#E0243C'); risco([(0, .05), (0, -.28)], g, .016, '#8FBF2F' if vo_ else TINTA)
    for s in (1, -1): risco([(0, -.04), (s * .20, -.14)], g); risco([(0, -.28), (s * .13, -.50)], g)
    risco([(0, -.27), (.22, -.30), (.33, -.16), (.28, -.02)], g, .013); return g
def r_gatinho(pai, x=0, z=0, e=1.0, hexa=TINTA):
    """O próprio Petisco: cabeça, orelhas, corpo e rabo para cima."""
    g = vazio('rgat', (x, 0, z), pai, esc=e); risco([(a, c) for a, _, c in _circ(-.10, .12, .10, .085, 12)], g, .012, hexa, True); [risco([(-.10 + s * .085, .16), (-.10 + s * .085, .25), (-.10 + s * .03, .20)], g, .012, hexa) for s in (1, -1)]; [risco([(-.10 + s * .035, .145), (-.10 + s * .035, .120)], g, .012, hexa) for s in (1, -1)]
    risco([(0, .08), (.20, .06), (.22, -.14)], g, .012, hexa); risco([(.04, .06), (.04, -.14)], g, .012, hexa); risco([(.20, .06), (.27, .20), (.23, .34)], g, .012, hexa); return g
def r_olho(pai, x=0, z=0, e=1.0):
    """Um olho fechando: devolve (vazio, aberto, meio, fechado) para trocar no tempo."""
    g = vazio('rolho', (x, 0, z), pai, esc=e); A, B_, C_ = (vazio('ro%d' % i, (0, 0, 0), g) for i in range(3)); arco = lambda k: [(-.34 + .68 * i / 12, k * SE(math.pi * i / 12)) for i in range(13)]
    risco(arco(.20), A, .018); risco(arco(-.17), A, .018); risco([(a, c) for a, _, c in _circ(0, .01, .055, .13, 12)], A, .020, '#8A9A2E', True); risco(arco(.05), B_, .018); risco(arco(-.17), B_, .018); risco([(a, c) for a, _, c in _circ(0, -.05, .05, .07, 12)], B_, .020, '#8A9A2E', True); risco(arco(-.16), C_, .020)
    for G in (A, B_, C_):
        for i in (2, 4, 6, 8, 10): px, pz = arco(-.16)[i] if G is C_ else arco(.20 if G is A else .05)[i]; d = (i - 6) * .016; risco([(px, pz), (px + d, pz + (-.10 if G is C_ else .10))], G, .012)
    return g, A, B_, C_
def r_casa(pai, x=0, z=0, e=1.0):
    g = vazio('rcasa', (x, 0, z), pai, esc=e); risco([(-.40, -.45), (-.40, .08), (.40, .08), (.40, -.45)], g, .016, '#2D5FA8', True); risco([(-.50, .06), (0, .46), (.50, .06)], g, .018, '#E0243C'); return g


# ---------- piadas ----------
def carimbo(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None):
    """Carimbo de pata: cabo em cima, borracha embaixo (origem na borracha)."""
    g = vazio('carimbo', loc, pai, rot, e); prato('cbb', (0, 0, .025), .115, .05, massa('#7A5BD0', digital=0), g, chanfro=.010); prato('cbm', (0, 0, .085), .120, .07, massa('#A9623F'), g, r2=.095, chanfro=.018); rolinho('cbc', [(0, 0, .11), (0, 0, .22), (0, 0, .30)], .036, massa('#A9623F'), g, raios=[1.0, .8, 1.0]); bola('cbt', (0, 0, .345), (.062, .062, .058), massa('#A9623F', brilho=.6), g); return g
def controle(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None):
    """Controle remoto de abrir geladeira. Devolve (vazio, botões)."""
    g = vazio('controle', loc, pai, rot, e); tijolo('ctb', (0, 0, 0), (.24, .07, .62), massa('#2B2733', digital=.2, brilho=.6), .05, pai=g, torto=0); B = []
    for i, (x, z, c) in enumerate(((0, .22, '#E0243C'), (-.055, .11, '#F4B92E'), (.055, .11, '#12A5A0'), (-.055, .02, '#F2668B'), (.055, .02, '#5B9BD5'), (-.055, -.07, '#7CC75B'), (.055, -.07, '#F28C28'))): B.append(bola('ctq', (x, -.040, z), (.034, .020, .030), massa(c, digital=0, brilho=.8), g, seg=16))
    tijolo('cte', (0, -.036, -.20), (.18, .010, .085), massa('#FFF6E4', digital=0), .010, pai=g, torto=0, cortes=0); letras('MIAU', (0, -.042, -.20), .062, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .008, g); return g, B
def cofre(loc=(0, 0, 0), e=1.0, pai=None):
    """Cofre de banco. Devolve (vazio, porta que gira no eixo Z, roda que gira no Y)."""
    g = vazio('cofre', loc, pai, esc=e); m, m2 = massa('#4C6E8A', digital=.4, brilho=.6), massa('#6C93B2', digital=.3, brilho=.6)
    for x, z, w, h in ((0, .035, .84, .07), (0, .805, .84, .07), (-.385, .42, .07, .84), (.385, .42, .07, .84)): tijolo('cfb', (x, 0, z), (w, .56, h), m, .02, pai=g, torto=0)
    tijolo('cff', (0, .25, .42), (.80, .05, .80), massa('#2F465C', digital=.3), .01, pai=g, torto=0); P = vazio('cfporta', (-.36, -.28, .42), g); tijolo('cfp', (.36, 0, 0), (.72, .07, .72), m2, .03, pai=P, torto=0); [bola('cfr', (.36 + a * .29, -.040, b * .29), (.026, .018, .026), ouro(), P, seg=12) for a in (-1, 1) for b in (-1, 1)]
    W = vazio('cfroda', (.36, -.075, 0), P); rolinho('cfv', _circ(0, 0, .135, .135, 20), .020, ouro(), W, fechado=True); [rolinho('cfx', [(-.13 * CO(a), 0, -.13 * SE(a)), (.13 * CO(a), 0, .13 * SE(a))], .013, ouro(), W) for a in (0, math.pi / 3, 2 * math.pi / 3)]; bola('cfm', (0, -.01, 0), (.042, .030, .042), ouro(), W)
    [prato('cfs', (x, y, -.03), .05, .07, massa('#2F465C', digital=0), g) for x in (-.32, .32) for y in (-.2, .2)]; return g, P, W
def ratoeira(loc=(0, 0, 0), e=1.0, vira=0, pai=None):
    """Armadilha de desenho: tábua, mola e o arco que fecha. Devolve (vazio, arco que gira no X)."""
    g = vazio('ratoeira', loc, pai, (0, 0, vira), e); tijolo('rtb', (0, 0, .03), (.62, .90, .06), massa('#C98544'), .02, pai=g); m = inox(); rolinho('rtm', [(-.24 + .48 * k / 40, .035 * CO(k * 1.4), .095 + .035 * SE(k * 1.4)) for k in range(41)], .011, m, g)
    A = vazio('rtarco', (0, 0, .09), g); rolinho('rta', [(-.25, 0, 0), (-.25, -.36, 0), (.25, -.36, 0), (.25, 0, 0)], .015, m, A); return g, A
def chapeu_padeiro(cab_, z=.13, e=1.0, y=.02):
    g = vazio('padeiro', (0, y, z), cab_, (-6, 0, 0), e); m = massa('#FFFFFF', digital=.4); prato('pdf', (0, 0, .035), .098, .085, m, g, r2=.104, chanfro=.008); bolha('pdt', [((.055 * CO(a), .055 * SE(a), .125), (.072, .072, .060)) for a in [k * math.tau / 6 for k in range(6)]] + [((0, 0, .145), (.085, .085, .058))], m, .010, 5, g, mao=.004); return g
def pao_frances(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    g = vazio('pao', loc, pai, rot, e); m = massa('#E0A050', brilho=.5); bolha('paoc', [((-.070, 0, .045), (.070, 0, .045), .058, .058), ((0, 0, .050), (.085, .062, .058))], m, .009, 5, g, mao=.005); rolinho('paor', [(-.085, -.010, .100), (0, .010, .112), (.085, -.006, .100)], .010, massa('#FBE3B8', digital=0), g, raios=[.3, 1, .3]); return g
def farol(loc=(0, 0, 0), e=1.0):
    """Farol listrado sem a cabeça: quem fica lá em cima é a vó. Topo em z = 1.52 (× e). Devolve (vazio, facho)."""
    g = vazio('farol', loc, esc=e); r = lambda z: .40 - .115 * z; n = 5; h = 1.36 / n
    for i in range(n): z = h * (i + .5); prato('frl', (0, 0, z), r(z - h / 2), h, massa('#E0243C' if i % 2 == 0 else '#FFF6E4', digital=.6), g, r2=r(z + h / 2), chanfro=.006)
    prato('frv', (0, 0, 1.40), .36, .07, massa('#2B2733', digital=0), g, chanfro=.02); [rolinho('frg', [(.33 * CO(a), .33 * SE(a), 1.42), (.33 * CO(a), .33 * SE(a), 1.62)], .010, massa('#2B2733', digital=0), g) for a in [k * math.tau / 14 for k in range(14)]]; rolinho('frh', [(.33 * CO(k * math.tau / 24), .33 * SE(k * math.tau / 24), 1.62) for k in range(24)], .014, massa('#2B2733', digital=0), g, fechado=True)
    prato('frd', (0, -.352, .30), .10, .03, massa('#8A5A3C', digital=0), g, rot=(90, 0, 0)); bolha('frp', [((x, y, .02), (rx, ry, .12)) for x, y, rx, ry in ((0, -.05, .56, .40), (-.40, -.10, .22, .20), (.42, -.06, .24, .20))], massa('#8A8F9C', digital=.8), .025, 4, g, mao=.03); return g
def barquinho(loc=(0, 0, 0), e=1.0, vira=0, pai=None, hexa='#FFFBEF'):
    """Barquinho de papel (sem vela na frente, para o bicho caber dentro)."""
    g = vazio('barco', loc, pai, (0, 0, vira), e); m = massa(hexa, digital=.3); me = bpy.data.meshes.new('bqm'); V = [(-.20, -.13, 0), (.20, -.13, 0), (.20, .13, 0), (-.20, .13, 0), (-.30, -.17, .20), (.30, -.17, .20), (.30, .17, .20), (-.30, .17, .20), (-.46, 0, .25), (.46, 0, .25), (-.24, 0, .02), (.24, 0, .02)]
    F = [(0, 1, 2, 3), (0, 1, 5, 4), (2, 3, 7, 6), (0, 4, 8, 10), (3, 10, 8, 7), (1, 11, 9, 5), (2, 6, 9, 11), (0, 10, 3), (1, 2, 11)]; me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('bq', me); bpy.context.collection.objects.link(o); o.parent = g; o.data.materials.append(m); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .022; b = o.modifiers.new('b', 'BEVEL'); b.width = .006; b.segments = 2; return g
def chupeta(loc=(0, 0, 0), e=1.0, rot=(0, 0, 0), pai=None):
    g = vazio('chupeta', loc, pai, rot, e); m = massa('#F2668B', digital=0, brilho=.7); bolha('cpp', [((-.05, 0, 0), (.075, .022, .062)), ((.05, 0, 0), (.075, .022, .062))], m, .008, 4, g, mao=0); bolha('cpb', [((0, .03, 0), (0, .07, 0), .022, .026), ((0, .105, 0), (.042, .046, .042))], massa('#F6D9A8', digital=0, brilho=.7), .006, 4, g, mao=0); rolinho('cpa', _circ(0, -.055, .052, .052, 16, -.030), .011, massa('#FFFFFF', digital=0), g, fechado=True); return g
def filhotinho(loc=(0, 0, 0), vira=0, e=.62, **k):
    """Filhote de gato: o mesmo desenho, menor e mais cabeçudo."""
    T = gato(loc, vira, **k); T['raiz'].scale = (e,) * 3; T['cabeca'].scale = (1.30,) * 3; T['cabeca'].location.z += .045; return T
def bebe(loc=(0, 0, 0), vira=0, e=1.0):
    """Bebê de gente: cabeção, um cachinho, chupeta e macacão."""
    z = vazio('bebe', loc, rot=(0, 0, vira), esc=e); P, R_ = massa('#E9A57C', sss=.2), massa('#7EC8F2'); bolha('bbc', [((0, 0, .17), (.150, .135, .150)), ((0, 0, .27), (.110, .10, .08))], R_, .012, 6, z, mao=.006); T = dict(raiz=z, olhos=[], palp=[], bracos={})
    for s in (1, -1): bolha('bbp', [((s * .10, -.06, .08), (s * .16, -.20, .055), .062, .050), ((s * .165, -.225, .075), (.046, .032, .058))], R_, .010, 5, z, mao=.004); o = T['bracos'][s] = vazio('bbo', (s * .115, -.02, .27), z); bolha('bbm', [((0, 0, 0), (s * .10, -.07, .02), .042, .036), ((s * .125, -.085, .028), (.036, .034, .034))], P, .008, 5, o, mao=0)
    h = T['cabeca'] = vazio('cabeca', (0, -.015, .46), z); bolha('bbr', [((0, 0, .01), (.185, .170, .165)), ((.075, -.05, -.055), (.085, .085, .068)), ((-.075, -.05, -.055), (.085, .085, .068))], P, .010, 8, h, mao=.004)
    for s in (1, -1): x = (s * .068, -.140, .020); T['olhos'].append(olho('ob%d' % s, x, .040, h, (0, 0), iris='#3B2418', pupila=.66)); T['palp'].append(palpebra('pb%d' % s, x, (.040, .037, .045), P, h, .10, s * 4)); PARES.append((T['olhos'][-1], T['palp'][-1])); bola('bbx', (s * .122, -.120, -.050), (.032, .016, .024), massa('#EE8A7E', digital=0), h, rot=(0, 0, s * 30)); bola('bbe', (s * .182, .01, .0), (.026, .030, .040), P, h, seg=14)
    bola('bbn', (0, -.172, -.022), (.018, .016, .014), P, h, seg=14); rolinho('bbk', [(0, -.02, .165), (.03, -.05, .215), (.0, -.08, .225), (-.02, -.06, .200)], .014, massa('#4A332C', digital=0), h, raios=[1.2, 1, .8, .3]); T['chupeta'] = chupeta((0, -.195, -.075), .62, (0, 0, 0), h); return T


# ---------- jeitos do gato ----------
def pinta_gato(T, c1='#F0A04B', c2='#C9702A'):
    """Outro gato: troca o marrom e o preto do Petisco por outra cor."""
    a, b = massa('#6B4A3C'), massa('#2A1B18', brilho=.5); q = {a.name: massa(c1), b.name: massa(c2, brilho=.5), massa('#3A2A26', digital=0).name: massa(c2, digital=0)}
    for o in T['raiz'].children_recursive:
        if o.type in ('MESH', 'CURVE'):
            for i, m in enumerate(o.data.materials):
                if m and m.name in q: o.data.materials[i] = q[m.name]
    for p in T['palp']: p.data.materials.clear(); p.data.materials.append(massa(c1, digital=0, escala=.12, mancha=.02, calombo=0))
    return T
def bocao_g(T):
    """Boca aberta do gato (escala 0 = fechada)."""
    g = vazio('bocao', (0, -.140, -.062), T['cabeca']); bola('bcf', (0, 0, -.020), (.040, .026, .040), massa('#7A1F2B', digital=0), g, seg=20); bola('bcl', (0, -.018, -.040), (.024, .014, .018), massa('#F0788A', digital=0, brilho=.6), g, seg=16)
    for s in (1, -1): prato('bcd', (s * .020, -.022, .006), .0045, .020, massa('#FFFFFF', digital=0), g, r2=.0005, rot=(180, 0, 0), chanfro=0, seg=10)
    return g
def bracinho(T, s, meio, fim, r=.036):
    """Bracinho branco levantado do gato sentado. Devolve o ombro (gira)."""
    o = vazio('bracog', (s * .085, -.060, .290), T['raiz']); d = lambda p: (p[0] - s * .085, p[1] + .060, p[2] - .290); m = massa('#FBF3E6'); rolinho('bga', [(0, 0, 0), d(meio), d(fim)], r, m, o, raios=[1.2, 1.05, .95]); f = d(fim); bolha('bgm', [((f[0], f[1], f[2]), (.050, .046, .046))], m, .008, 5, o, mao=0); [rolinho('bgd', [(f[0] + k, f[1] - .046, f[2] + .020), (f[0] + k, f[1] - .050, f[2])], .0045, massa('#6B4A3C', digital=0), o) for k in (-.016, .016)]; return o
def barrigudo(x, y, z, e=1.0, lado=1):
    """Petisco de barriga para cima, cabeça à esquerda (lado=1) virada para quem assiste."""
    T = gato((x, y, z), 0, pose='empe'); r = T['raiz']; r.rotation_euler = Matrix(((0, lado, 0), (1, 0, 0), (0, 0, -1))).to_euler() if lado == 1 else Matrix(((0, -1, 0), (-1, 0, 0), (0, 0, -1))).to_euler(); r.scale = (e,) * 3; r.location = (x, y, z + .425 * e)
    h = T['cabeca']; h.parent = None; h.location = (x - lado * .36 * e, y - .03, z + .150 * e); h.rotation_euler = (math.radians(4), math.radians(-62 * lado), 0); h.scale = (e,) * 3; T['lado'] = lado; return T
def patas_ar(T, t, v=6, a=12): andar(T, t * v, a); T['rabo'].rotation_euler = (0, 0, math.radians(10 * SE(t * 4)))


# ---------- móveis e cenário ----------
def quadro_det(loc=(0, 1.40, 2.02), e=1.0):
    """Quadro de investigação do Petisco: a vó no centro, pistas em volta, barbante vermelho."""
    g = vazio('quadet', loc, esc=e); tijolo('qda', (0, .02, 0), (1.92, .05, 1.16), massa('#8A5A3C'), .03, pai=g); tijolo('qdc', (0, -.01, 0), (1.80, .04, 1.04), massa('#D9A566', digital=.8), .01, pai=g, torto=0); P = []
    def papel(x, z, w, h, giro, faz):
        q = vazio('pap', (x, -.045, z), g, (0, giro, 0)); tijolo('pap', (0, 0, 0), (w, .012, h), massa('#FFFBEF', digital=0), .004, pai=q, torto=0, cortes=0); faz(q); bola('pin', (0, -.022, h / 2 - .035), (.022, .018, .022), massa('#E0243C', digital=0, brilho=.8), q, seg=14); P.append((x, z + h / 2 - .035)); return q
    papel(0, .06, .46, .62, -2, lambda q: r_gata(q, -.02, .02, .50)); papel(-.64, .24, .40, .38, 6, lambda q: r_gatinho(q, -.04, -.04, .62)); papel(.64, .26, .40, .38, -7, lambda q: pata_tinta((0, -.012, -.02), 1.35, '#7A5BD0', q)); papel(-.62, -.26, .40, .38, -5, lambda q: letras('?', (0, -.010, -.03), .30, massa('#2D5FA8', digital=0), FONTE, (90, 0, 0), .010, q)); papel(.62, -.24, .40, .38, 5, lambda q: r_casa(q, 0, -.03, .32))
    [rolinho('fiov', [(P[0][0], -.075, P[0][1]), ((P[0][0] + p[0]) / 2, -.075, (P[0][1] + p[1]) / 2 - .02), (p[0], -.075, p[1])], .0075, massa('#E0243C', digital=0), g) for p in P[1:]]; return g
def luminaria(loc=(0, 0, 0), e=1.0, vira=0, acesa=True, forca_=10):
    g = vazio('lumi', loc, rot=(0, 0, vira), esc=e); m = massa('#12A5A0', digital=0, brilho=.7); prato('lma', (0, 0, .02), .10, .04, m, g, chanfro=.012); rolinho('lmb', [(0, 0, .03), (-.10, 0, .24), (.02, 0, .44)], .014, inox(), g); q = vazio('lmc', (.05, 0, .46), g, (0, -38, 0)); prato('lmd', (0, 0, -.03), .115, .15, m, q, r2=.045, chanfro=.010); bola('lme', (0, 0, -.095), .052, emissao('#FFE7A0', 2.0 if acesa else .5), q, seg=16); return g
def banheira(loc=(0, 0, 0), e=1.0):
    g = vazio('banheira', loc, esc=e); m = massa('#FFFFFF', digital=.2, brilho=.8); bolha('bhc', [((-.36, 0, .34), (.36, 0, .34), .29, .29), ((-.36, 0, .24), (.36, 0, .24), .24, .24)], m, .020, 6, g, mao=.004); rolinho('bhb', [(.40 * (1 if CO(a) > 0 else -1) + .30 * CO(a), .30 * SE(a), .56) for a in [k * math.tau / 28 + .01 for k in range(28)]], .042, m, g, fechado=True); [bola('bhp', (x, y, .045), (.06, .06, .055), ouro(), g, seg=16) for x in (-.42, .42) for y in (-.14, .14)]; return g
def espumao(loc=(0, 0, 0), e=1.0, semente=3, larg=.62, alt=.16):
    g = vazio('espu', loc, esc=e); rd = random.Random(semente); m = massa('#FFFFFF', digital=.1, sss=.3, brilho=.5); bolha('epm', [((rd.uniform(-larg, larg), rd.uniform(-.18, .10), rd.uniform(0, alt)), rd.uniform(.09, .15)) for _ in range(30)], m, .022, 4, g, mao=0); [bola('epb', (rd.uniform(-larg, larg), -.26, rd.uniform(.02, alt + .10)), rd.uniform(.025, .05), vidro('#CFEFFF', .30, .9), g, seg=16) for _ in range(9)]; return g
def geladeira_abre(loc=(0, 0, 0), e=1.0):
    """Geladeira rosa que abre. Devolve (vazio, porta)."""
    g = vazio('gelad', loc, esc=e); M_, B_ = massa('#F6A9BC', digital=.3, brilho=.7), massa('#FFFFFF', digital=0, brilho=.7)
    for x, z, w, h in ((-.335, .78, .05, 1.50), (.335, .78, .05, 1.50), (0, 1.52, .72, .06), (0, .05, .72, .08)): tijolo('gla', (x, 0, z), (w, .56, h), M_, .02, pai=g, torto=0)
    tijolo('glf', (0, .25, .78), (.66, .05, 1.46), emissao('#FFF3C4', .85), .004, pai=g, torto=0, cortes=0); [tijolo('glp', (0, .02, z), (.64, .46, .022), massa('#DDF3FA', digital=0, brilho=.8), .004, pai=g, torto=0, cortes=0) for z in (.42, .78, 1.12)]
    sache((-.16, -.05, 1.14), .85, pai=g); sache((.14, -.02, 1.14), .85, pai=g); bolha('glq', [((-.14, 0, .85), (.13, .11, .06)), ((-.10, 0, .88), (.09, .10, .06))], massa('#F9C92E'), .010, 4, g); prato('gll', (.16, 0, .90), .070, .22, massa('#FFFFFF', digital=0), g, chanfro=.012); prato('glt', (.16, 0, 1.025), .040, .035, massa('#2D7FC1', digital=0), g); bolha('glx', [((-.14, -.02, .50), (.10, -.02, .50), .065, .045), ((.14, -.02, .50), (.22, -.02, .50), .015, .055)], massa('#5B9BD5', brilho=.8), .009, 5, g); bola('gly', (-.12, -.080, .515), .014, massa(TINTA, digital=0), g, seg=10); [bola('glo', (x, 0, .16), (.085, .085, .085), massa(c), g) for x, c in ((-.18, '#E0243C'), (.0, '#7CC75B'), (.18, '#F28C28'))]
    P = vazio('glporta', (-.36, -.28, .78), g); tijolo('gld', (.36, -.035, 0), (.72, .07, 1.54), M_, .035, pai=P, torto=0); tijolo('glh', (.64, -.085, .10), (.035, .04, .34), inox(), .012, pai=P, cortes=0); [bola('ima', (x, -.075, z), (.034, .016, .034), massa(c, digital=0), P, seg=12) for x, z, c in ((.20, .50, '#F4B92E'), (.32, .38, '#7CC75B'), (.18, -.10, '#2D7FC1'))]; return g, P
def presente(loc=(0, 0, 0), e=1.0, pai=None):
    """Caixa de presente aberta com laço na tampa. Devolve (vazio, tampa)."""
    g = vazio('presente', loc, pai, esc=e); m, f = massa('#5B9BD5'), massa('#F4B92E', digital=0, brilho=.7)
    for x, y, w, p in ((0, -.20, .50, .03), (0, .20, .50, .03), (-.235, 0, .03, .42), (.235, 0, .03, .42)): tijolo('prc', (x, y, .15), (w, p, .30), m, .010, pai=g, torto=0)
    tijolo('prf', (0, 0, .02), (.48, .40, .03), m, .006, pai=g, torto=0); tijolo('prx', (0, -.222, .15), (.08, .012, .30), f, .004, pai=g, torto=0, cortes=0); T_ = vazio('prtampa', (0, 0, .33), g); tijolo('prt', (0, 0, .02), (.56, .48, .07), m, .016, pai=T_, torto=0); tijolo('prs', (0, 0, .058), (.08, .485, .012), f, .004, pai=T_, torto=0, cortes=0); [bolha('prl', [((s * .02, 0, .08), (s * .13, 0, .14), .022, .055)], f, .008, 3, T_, mao=0) for s in (1, -1)]; bola('prn', (0, 0, .09), .036, f, T_, seg=14); return g, T_
def moldura_foto(loc, e=1.0, hexa='#F4B92E', fundo_='#BFE6F2', nome=None):
    g = vazio('moldf', loc, esc=e); tijolo('mfa', (0, .01, 0), (.62, .05, .74), massa(hexa, brilho=.6), .035, pai=g); tijolo('mfb', (0, -.022, 0), (.48, .02, .60), massa(fundo_, digital=.2), .008, pai=g, torto=0)
    if nome: placa(nome, (0, -.045, -.42), .085, .40, .13, '#FFF6E4', '#8A1E1E', pai=g)
    return g
