"""Peças do vídeo da lagartixa (bv003): a vigia da noite (duas poses), aranha-marrom, barata, mariposa, vassoura, vizinha, vírus e bactéria."""
from pecas_agua import *
from caramelo import Cam, cab, vai, pulo, amassa, filho, respira, some, poeira, sobe_po, anda_vo, zzz, sobe_z, coracao, FRENTE

from mathutils import Euler
PSG, FAIXA, CREME, AZQ = '#F79A70', '#9C4B3A', '#FFE9CF', '#24356E'
def pele(): return massa(PSG, digital=.6, escala=1.6, mancha=.05)


# ---------- a lagartixa ----------
def cauda(pai, loc, rot=(0, 0, 0), n=9, r0=.055, comp=.052, nova=False):
    """Rabo de gominhos listrados: cada gomo pendura no anterior, então dá para ondular, enrolar e soltar. Cresce para +Y."""
    raiz = vazio('rabo', loc, pai, rot); J, p = [], raiz; A, B = pele(), massa(FAIXA, digital=0)
    for i in range(n):
        q = vazio('gomo', (0, 0 if i == 0 else comp, 0), p); u = i / (n - 1); r = r0 * (1 - .78 * u ** 1.15) if not nova else r0 * (1 - .55 * u)
        bola('gm', (0, comp * .5, 0), (r, comp * .78, r * .86), (massa('#E9B9A6', digital=0) if nova else (A, B)[i % 2]), q, seg=24); J.append(q); p = q
    J[0]['raiz'] = 1; return raiz, J


def ondula(J, t, v=6, a=9, fase=.7, eixo=2, base=0):
    for i, q in enumerate(J): e = [0, 0, 0]; e[eixo] = R(base + a * SI(t * v - i * fase)); q.rotation_euler = e


def quepe(pai, loc=(0, .012, .086), rot=(-8, 0, 0), e=1.0):
    """Quepe de vigia noturno: a marca dela."""
    g = vazio('quepe', loc, pai, rot, e); AZ, PR, O = massa(AZQ, brilho=.45), liso('#15121C', .18, coat=.8), ouro()
    prato('qbanda', (0, 0, .018), .072, .042, massa('#182449', digital=0, brilho=.4), g, chanfro=.006); bolha('qtopo', [((0, .004, .058), (.098, .094, .026)), ((0, -.018, .066), (.088, .070, .026))], AZ, .008, 5, g, mao=.003)
    bolha('qaba', [((0, -.070, .002), (.064, .040, .009)), ((0, -.052, .008), (.066, .030, .010))], PR, .006, 4, g, mao=0); prato('qdist', (0, -.076, .046), .021, .010, O, g, rot=(80, 0, 0), chanfro=.003); bola('qest', (0, -.084, .047), (.009, .005, .009), O, g, seg=12)
    rolinho('qcord', [(-.062, -.040, .008), (0, -.076, .012), (.062, -.040, .008)], .0045, O, g); return g


def dedos(pai, c, dir_, e=1.0, lado=1, m=None):
    """Pata de lagartixa: palma e cinco dedos de ponta redonda."""
    g = vazio('pata', c, pai, dir_, e); m = m or pele(); P = [((0, 0, 0), (.026, .028, .012))]
    for a in (-78, -38, 0, 38, 78): x, y = SI(R(a)), -CO(R(a)); P += [((x * .012, y * .012, 0), (x * .062, y * .066, 0), .0095, .0080), ((x * .076, y * .080, 0), (.0175, .0175, .0085))]   # ponta menor e mais longe: grudada na vizinha, vira buraco na mão
    bolha('mao', P, m, .0050, 4, g, mao=0); return g


def _cabeca(z, loc, mira, cabeca, palp, boca, chapeu):
    PL, CR = pele(), massa(CREME, digital=0); h = vazio('cabeca', loc, z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bocas={})
    cr = bolha('lgcranio', [((0, .004, .004), (.128, .108, .074)), ((0, -.070, -.012), (.116, .092, .054)), ((0, -.128, -.022), (.078, .052, .036)), *[((s * .066, -.040, .034), (.052, .054, .042)) for s in (1, -1)]], PL, .0082, 8, h, mao=.004)
    mancha('lgqueixo', cr, lambda p: -.034 - p.z - .10 * max(0, p.y + .02), CR, h, .005)
    for x, y, r in ((0, .062, .020), (-.050, .040, .013), (.052, .036, .014), (.018, .020, .010)): mancha('lgpinta', cr, lambda p, x=x, y=y, r=r: (1 - math.hypot(p.x - x, p.y - y) / r) if p.z > 0 else -1, massa(FAIXA, digital=0), h, .004)
    for s in (1, -1):
        ex = (s * .080, -.066, .062); e = olho('ol%d' % s, ex, .062, h, mira, iris='#F2B01E', pupila=.80); next(c for c in e.children if '_q' in c.name).scale = (.0225, .019, .042); T['olhos'].append(e)
        T['palp'].append(palpebra('pl%d' % s, ex, (.063, .066, .069), PL, h, palp, s * 8)); PARES.append((e, T['palp'][-1]))
        bola('lgventa', (s * .024, -.176, -.010), (.0055, .004, .0045), massa('#6B2E26', digital=0), h, seg=10); bola('lgboch', (s * .094, -.112, -.030), (.022, .012, .015), massa('#F2776A', digital=0, mancha=0, calombo=0), h, rot=(0, 0, s * 38))
    BZ = {'feliz': [(-.108, -.092, -.014), (-.066, -.158, -.038), (0, -.184, -.042), (.066, -.158, -.038), (.108, -.092, -.014)], 'reta': [(-.100, -.106, -.036), (-.060, -.160, -.034), (0, -.182, -.032), (.060, -.160, -.034), (.100, -.106, -.036)], 'triste': [(-.096, -.110, -.050), (-.056, -.160, -.036), (0, -.182, -.030), (.056, -.160, -.036), (.096, -.110, -.050)]}
    for k, v in BZ.items(): T['bocas'][k] = rolinho('bocal', v, .0068, massa('#8A3B30', digital=0, brilho=.5), h); T['bocas'][k].hide_render = k != boca
    ab = vazio('bocaaberta', (0, -.140, -.040), h); bolha('bab', [((0, 0, 0), (.062, .040, .034))], massa('#5A1A20', digital=0), .006, 4, ab, mao=0); bola('blin', (0, -.022, -.012), (.038, .022, .014), massa('#F0788A', digital=0, brilho=.6), ab, seg=20); T['bocas']['aberta'] = ab
    for q in ab.children: q.hide_render = boca != 'aberta'
    T['quepe'] = quepe(h) if chapeu else None; return T


def fala(T, qual):
    """Troca a boca (inclui a aberta, que é um conjunto)."""
    for k, o in T['bocas'].items():
        if k == 'aberta': [setattr(q, 'hide_render', k != qual) for q in [o, *o.children]]
        else: o.hide_render = k != qual


def lagartixa(loc=(0, 0, 0), rot=(0, 0, 0), mira=(0, 0), cabeca=(0, 0, 0), palp=.16, boca='feliz', rabo=True, chapeu=True, e=1.0, pose='plana', maos=None, pai=None):
    """Focinho para -Y, costas para +Z. 'plana' = deitada na parede/teto/chão · 'pe' = em pé, como gente (barriga para -Y)."""
    PL, CR = pele(), massa(CREME, digital=0); z = vazio('lagartixa', loc, pai, rot, e); BR, PN = {}, {}
    if pose == 'plana':
        cp = bolha('lgcorpo', [((0, -.110, .066), (0, .170, .058), .062, .050), ((0, .030, .058), (.094, .150, .054)), ((0, -.150, .078), (.066, .075, .056))], PL, .0095, 8, z, mao=.005)
        for k, y in enumerate((-.080, -.005, .070, .145)): mancha('lgfaixa', cp, lambda p, y=y: min(.017 - abs(p.y - y - abs(p.x) * .35), p.z - .034), massa(FAIXA, digital=0), z, .005)
        mancha('lgbarriga', cp, lambda p: min(.034 - p.z, .070 - abs(p.x)), CR, z, .004)
        for s in (1, -1):
            for y, k, d in ((-.100, 'f', -1), (.140, 't', 1)):
                q = (BR if k == 'f' else PN)[s] = vazio('perna', (s * .062, y, .050), z); c = (s * .098, d * .030, .016); m = (s * .150, d * .098 - .004, -.036); bolha('lgperna', [((0, 0, 0), c, .032, .026), (c, m, .025, .018)], PL, .0075, 5, q, mao=0); dedos(q, m, (0, 0, s * (28 if k == 'f' else 62)))
        T = _cabeca(z, (0, -.205, .098), mira, cabeca, palp, boca, chapeu); rb = ((0, .195, .056), (0, 0, 0))
    else:
        cp = bolha('lgcorpo', [((0, .004, .185), (.098, .088, .115)), ((0, 0, .25), (0, 0, .42), .080, .056), ((0, -.010, .17), (.088, .085, .085))], PL, .0095, 8, z, mao=.005)
        mancha('lgbarriga', cp, lambda p: min(.060 - abs(p.x) - max(0, p.z - .30) * .30, -p.y * 2 - .02, (p.z - .10) * 1.2, (.40 - p.z) * 1.2), CR, z, .005)
        for s in (1, -1):
            q = PN[s] = vazio('perna', (s * .062, 0, .125), z); bolha('lgperna', [((0, 0, 0), (s * .048, -.030, -.035), .040, .032), ((s * .048, -.030, -.035), (s * .040, -.026, -.100), .030, .022)], PL, .0075, 5, q, mao=0); dedos(q, (s * .040, -.050, -.112), (0, 0, s * 14), 1.05)
            o0 = Vector((s * .058, 0, .380)); pts = [Vector(a) for a in (maos or {}).get(s, [(s * .130, -.020, .330), (s * .150, -.050, .250)])]; o = BR[s] = vazio('ombro', o0, z); rel = [Vector((0, 0, 0))] + [a - o0 for a in pts]
            bolha('lgbraco', [(a, b, .030 - .004 * i, .026 - .004 * i) for i, (a, b) in enumerate(zip(rel, rel[1:]))], PL, .0072, 5, o, mao=0); d = (rel[-1] - rel[-2]).normalized(); g = dedos(o, tuple(rel[-1] + d * .018), (0, 0, 0)); g.rotation_euler = d.to_track_quat('-Y', 'Z').to_euler()
        T = _cabeca(z, (0, -.010, .500), mira, cabeca, palp, boca, chapeu); rb = ((0, .070, .085), (-8, 0, 0)); bolha('lgpesc', [((0, 0, .40), (0, -.004, .485), .054, .056)], PL, .008, 4, z, mao=0)
    T.update(bracos=BR, pernas=PN, corpo=cp, toco=bolha('toco', [((rb[0][0], rb[0][1] - .010, rb[0][2]), (.040, .034, .036))], massa('#D9604C', digital=0), .006, 4, z, mao=0))
    T['raborz'], T['rabo'] = cauda(z, *rb); T['toco'].hide_render = rabo
    if not rabo: sem_rabo(T)
    return T


def sem_rabo(T, s=True):
    T['toco'].hide_render = not s
    for o in T['raborz'].children_recursive: o.hide_render = s


def na_parede(x, zz, giro=0, y=1.488, **k):
    """Colada na parede do fundo. giro 0 = cabeça para baixo · 180 = para cima · 90 = para a direita da tela."""
    k.setdefault('cabeca', (-78, 0, 0)); T = lagartixa(pose='plana', **k); T['raiz'].rotation_euler = (Matrix.Rotation(R(90), 3, 'X') @ Matrix.Rotation(R(giro), 3, 'Z')).to_euler(); T['raiz'].location = (x, y, zz); T['giro'] = giro; return T


def encara(T, x=0, y=0, z=0, dir_=(0, -1, 0)):
    """Rosto virado para quem assiste (coroa para cima), seja qual for a posição do corpo. x/y/z = inclinação extra em graus."""
    bpy.context.view_layer.update(); f = Vector(dir_).normalized(); up = Vector((0, 0, 1)); r_ = f.cross(up).normalized(); up = r_.cross(f); M_ = Matrix((-r_, -f, up)).transposed()      # colunas: X, Y, Z da cabeça no mundo
    if M_.determinant() < 0: M_ = Matrix((r_, -f, up)).transposed()
    p = T['cabeca'].parent.matrix_world.to_3x3().normalized(); T['cabeca'].rotation_euler = (p.inverted() @ M_ @ Euler((R(x), R(y), R(z))).to_matrix()).to_euler()


def corre_l(T, t, v=20, a=26, on=1):
    """Corrida de lagartixa: patas em diagonal, corpo serpenteando."""
    for s in (1, -1): T['bracos'][s].rotation_euler = (0, 0, R(on * a * SI(t * v + (0 if s == 1 else math.pi)))); T['pernas'][s].rotation_euler = (0, 0, R(on * a * SI(t * v + (math.pi if s == 1 else 0))))
    ondula(T['rabo'], t, v * .5, 10 * on + 4, .6)


def acena(T, s, x=0, y=0, z=0): T['bracos'][s].rotation_euler = (R(x), R(y), R(z))


# ---------- bichos do turno da noite ----------
def aranha(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, brava=True):
    """Aranha-marrom: corpo pequeno, violino desenhado nas costas, pernas finas e compridas. Cara para -Y, costas para +Z."""
    g = vazio('aranha', loc, pai, rot, e); M1, M2, P_ = massa('#9A5A34', brilho=.5), massa('#7A4224', brilho=.5), massa('#A9673C', digital=0, brilho=.5)
    bolha('arabd', [((0, .110, .085), (.075, .100, .070))], M1, .008, 5, g, mao=.004); cf = bolha('arcab', [((0, -.030, .078), (.066, .070, .046))], M2, .007, 5, g, mao=0)
    mancha('violino', cf, lambda p: max(1 - math.hypot((p.x) / .020, (p.y + .050) / .022), 1 - math.hypot(p.x / .0065, (p.y + .005) / .045)) if p.z > .085 else -1, massa('#3A1C10', digital=0), g, .004)
    for x, y, zz, r in ((-.026, -.088, .098, .021), (.026, -.088, .098, .021), (-.052, -.070, .096, .011), (.052, -.070, .096, .011)):
        bola('arolho', (x, y, zz), r, massa('#140A08', digital=0, brilho=.95), g, seg=18); bola('arluz', (x - r * .3, y - r * .82, zz + r * .35), r * .26, emissao('#FFFFFF', 1.3), g, seg=8)
    for s in (1, -1):
        rolinho('arqui', [(s * .016, -.088, .066), (s * .022, -.112, .046), (s * .012, -.116, .022)], .0105, M2, g, raios=[1.2, 1, .25])
        if brava: rolinho('arsob', [(s * .008, -.104, .112), (s * .046, -.092, .128)], .0065, massa('#3A1C10', digital=0), g)
    L = []
    for s in (1, -1):
        for k, a in enumerate((-58, -22, 18, 54)):
            q = vazio('arperna', (s * .045, -.050 + k * .022, .075), g); d = Vector((s * CO(R(a)), SI(R(a)), 0)); rolinho('arp', [(0, 0, 0), tuple(d * .13 + Vector((0, 0, .105))), tuple(d * .25 + Vector((0, 0, .040))), tuple(d * .345 + Vector((0, 0, -.070)))], .0125, P_, q, raios=[1.2, 1.05, .8, .45]); L.append((q, s, k))
    return dict(raiz=g, pernas=L)


def anda_ar(A, t, v=16, a=13):
    for q, s, k in A['pernas']: f = t * v + (k % 2) * math.pi + (0 if s == 1 else math.pi); q.rotation_euler = (0, R(-s * 7 * max(0, SI(f))), R(a * CO(f)))


def barata(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None, cara=True):
    g = vazio('barata', loc, pai, rot, e); M1, M2 = massa('#8A3F1E', digital=.2, brilho=.85), massa('#5E2812', digital=0, brilho=.8)
    bolha('bacorpo', [((0, .030, .042), (.070, .125, .036)), ((0, -.060, .044), (.066, .055, .036))], M1, .008, 5, g, mao=0); rolinho('barisca', [(0, -.020, .080), (0, .060, .080), (0, .140, .060)], .004, M2, g); bolha('bacab', [((0, -.110, .044), (.036, .030, .026))], M2, .006, 4, g, mao=0)
    for s in (1, -1):
        rolinho('baant', [(s * .014, -.130, .054), (s * .050, -.200, .105), (s * .105, -.250, .085)], .0045, M2, g, raios=[1.2, .9, .4])
        for k, y in enumerate((-.050, .015, .080)): rolinho('bapata', [(s * .050, y, .036), (s * .105, y + (k - 1) * .035, .046), (s * .140, y + (k - 1) * .070, .004)], .0070, M2, g, raios=[1.1, 1, .5])
        if cara: bola('baolho', (s * .020, -.128, .066), .019, liso('#FFFDF6', .2), g, seg=16); bola('bapup', (s * .020, -.144, .068), .0095, massa('#120A08', digital=0, brilho=.95), g, seg=12)
    return g


def mariposa(loc=(0, 0, 0), e=1.0, hexa='#E9D3A6', pai=None):
    g = vazio('mariposa', loc, pai, esc=e); bolha('mpcorpo', [((0, -.040, 0), (0, .050, 0), .021, .015), ((0, -.058, .004), (.020, .018, .018))], massa('#8A6A4A', digital=0), .006, 4, g, mao=0); A = []
    for s in (1, -1):
        q = vazio('mpasa', (s * .012, 0, .006), g); A.append((q, s)); bolha('mpa', [((s * .062, -.014, 0), (.060, .044, .006)), ((s * .046, .038, 0), (.040, .036, .006))], massa(hexa, digital=.4), .007, 3, q, mao=0); bola('mpp', (s * .072, -.016, .007), (.016, .014, .004), massa('#B5523A', digital=0), q, seg=12)
        bola('mpo', (s * .012, -.074, .010), .0095, massa('#120A08', digital=0, brilho=.95), g, seg=10); rolinho('mpant', [(s * .006, -.072, .014), (s * .026, -.104, .032)], .0032, massa('#8A6A4A', digital=0), g)
    return dict(raiz=g, asas=A)


def bate(Mp, t, v=46, a=48):
    for q, s in Mp['asas']: q.rotation_euler = (0, R(-s * a * SI(t * v)), 0)


def cocozinho(loc, e=1.0, pai=None):
    """Marrom com a pontinha branca: a marca registrada da lagartixa."""
    g = vazio('coco', loc, pai, (0, 0, 24), e); bolha('cc1', [((-.032, 0, .014), (.020, .004, .015), .013, .015)], massa('#4A2A1E', digital=0), .005, 4, g, mao=.002); bola('cc2', (.043, .006, .016), (.019, .016, .015), massa('#FFFDF6', digital=0), g, seg=16); return g


# ---------- objetos ----------
def vassoura(loc=(0, 0, 0), rot=(0, 0, 0), e=1.0, pai=None):
    """Vassoura de piaçava: a origem é a mão; as cerdas ficam lá em cima (+Z)."""
    g = vazio('vassoura', loc, pai, rot, e); rolinho('vcabo', [(0, 0, -.55), (0, 0, .1), (0, 0, .72)], .021, massa('#D8343B', digital=0, brilho=.6), g); bolha('vbase', [((-.10, 0, .74), (.10, 0, .74), .042, .042)], massa('#2D7FC1', digital=.3), .010, 5, g)
    PI = [massa(c, digital=0) for c in ('#E8B24A', '#D6992F', '#F2C566')]; rd = random.Random(4)
    for k in range(22): x = -.125 + .25 * (k % 11) / 10; y = -.022 if k < 11 else .022; rolinho('vpi', [(x, y, .755), (x * 1.18, y * 1.3, .86), (x * 1.42 + rd.uniform(-.012, .012), y * 1.6, .99 + rd.uniform(-.02, .02))], .0165, PI[k % 3], g, raios=[1, 1.05, .8])
    return g


def lustre(loc=(0, 0, 0), hexa='#F2668B', forca=90, fio_=1.2, pai=None):
    """Luminária pendurada: cúpula de massinha e lâmpada acesa. Devolve (vazio, luz, lâmpada)."""
    g = vazio('lumin', loc, pai); rolinho('lfio', [(0, 0, .16), (0, 0, .16 + fio_ * .5), (0, 0, .16 + fio_)], .011, massa('#5B3B3A', digital=0), g); prato('lcup', (0, 0, .085), .215, .17, massa(hexa, brilho=.5), g, r2=.070, chanfro=.012); bola('llamp', (0, 0, -.010), .070, emissao('#FFE7A0', 2.2), g)
    l = area((0, 0, -.06), (0, 0, -1), .34, forca, '#FFD089'); l.parent = g; l.name = 'quente'; return g, l


def cerca_luz(loc, r=.5, hexa='#FFE7A0', f=.5):
    """Halo de luz na parede (disco claro)."""
    return prato('halo', loc, r, .004, emissao(hexa, f), rot=(90, 0, 0), chanfro=.001)


def crache(pai, loc, e=1.0, nome='JUREMA', rot=(0, 0, 0), cargo='TURNO DA NOITE'):
    g = vazio('crache', loc, pai, rot, e); tijolo('crb', (0, 0, 0), (.46, .030, .62), massa('#FFFDF5', digital=.2, brilho=.6), .030, pai=g, torto=.002); tijolo('crt', (0, -.018, .235), (.46, .012, .13), massa(AZQ, digital=0, brilho=.5), .006, pai=g, torto=0, cortes=0); prato('crf', (0, -.008, .312), .030, .04, massa('#C3CDD8', digital=0), g, rot=(90, 0, 0), chanfro=.004)
    letras('VIGIA', (0, -.030, .235), .095, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .004, g); letras(nome, (0, -.024, -.150), .108, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .006, g); letras(cargo, (0, -.022, -.245), .050, massa(AZQ, digital=0), FONTE, (90, 0, 0), .003, g)
    tijolo('crq', (0, -.016, .040), (.26, .012, .25), massa('#9BD7F0', digital=0), .006, pai=g, torto=0, cortes=0); return g


def vizinha(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), palp=.10, celular=True):
    """A fofoqueira do muro: bobe no cabelo, robe lilás, batom e o celular na mão. Só da cintura para cima."""
    PELE, RO, BO, CB = massa('#E0A07C', sss=.2), massa('#B58AE0'), massa('#F2668B', digital=0, brilho=.6), massa('#5B2F22', brilho=.5); z = vazio('vizinha', loc, rot=(0, 0, vira)); BR = {}
    bolha('vzcorpo', [((0, 0, .10), (0, 0, .42), .225, .195), ((0, 0, .50), (.215, .130, .085))], RO, .014, 7, z, mao=.008); rolinho('vzgola', [(-.13, -.095, .555), (-.05, -.185, .40), (0, -.205, .30), (.05, -.185, .40), (.13, -.095, .555)], .030, massa('#D9BEF2'), z); bolha('vzpesc', [((0, 0, .52), (0, -.01, .66), .070, .064)], PELE, .010, 5, z)
    for s, pts in ((1, [(.36, -.10, .40), (.33, -.26, .56)]), (-1, [(-.36, -.10, .42), (-.25, -.30, .66)])):
        o = BR[s] = vazio('ombro', (s * .20, 0, .50), z); r_ = [Vector((0, 0, 0))] + [Vector(p) - Vector((s * .20, 0, .50)) for p in pts]; bolha('vzmanga', [(r_[0], r_[1] * .9, .080, .092)], RO, .011, 5, o); rolinho('vzbraco', [tuple(v) for v in r_], .040, PELE, o); m = r_[-1]; bolha('vzmao', [(m, (.048, .044, .050)), ((m[0], m[1] - .02, m[2] + .02), (m[0] - s * .01, m[1] - .055, m[2] + .085), .017, .014), ((m[0], m[1] - .02, m[2]), (m[0] - s * .055, m[1] - .045, m[2] + .02), .017, .014)], PELE, .006, 4, o)
        if s == 1 and celular: tijolo('vzcel', (m[0] - .02, m[1] - .055, m[2] + .06), (.10, .022, .19), massa('#2A2431', digital=0, brilho=.7), .012, (-14, 0, 8), o, torto=0)
    h = vazio('cabeca', (0, -.02, .80), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], bracos=BR, bocas={})
    bolha('vzrosto', [((0, 0, .02), (.165, .160, .185)), ((0, -.045, -.105), (.110, .105, .080))], PELE, .010, 9, h, mao=.005); bolha('vznariz', [((0, -.160, -.010), (0, -.200, -.030), .020, .030)], PELE, .006, 5, h); bolha('vzcab', [((0, .040, .090), (.178, .150, .140)), ((0, .090, -.02), (.160, .095, .130))], CB, .010, 6, h)
    for y, zz, n in ((-.075, .185, 3), (.010, .235, 3), (.095, .190, 3)):
        for k in range(n): x = (k - 1) * .108; prato('bobe', (x, y, zz - abs(k - 1) * .055), .046, .098, BO, h, rot=(0, 90, 0), chanfro=.010); rolinho('bobef', [(x - .048, y, zz - abs(k - 1) * .055 + .044), (x, y, zz - abs(k - 1) * .055 + .050), (x + .048, y, zz - abs(k - 1) * .055 + .044)], .008, CB, h)
    for s in (1, -1):
        ex = (s * .062, -.140, .035); T['olhos'].append(olho('oz_v%d' % s, ex, .046, h, mira, iris='#3B6A3A', pupila=.55)); T['palp'].append(palpebra('pz%d' % s, ex, (.046, .043, .052), massa('#7FC6D9', digital=0), h, palp, s * -6)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        rolinho('vzsob', [(s * .026, -.172, .110), (s * .066, -.168, .140), (s * .112, -.140, .112)], .0085, CB, h); bola('vzbri', (s * .170, -.02, -.075), .026, ouro(), h)
    T['bocas']['reta'] = rolinho('vzboca', [(-.052, -.160, -.100), (0, -.180, -.090), (.052, -.160, -.100)], .013, massa('#D8202E', digital=0, brilho=.8), h); T['bocas']['aberta'] = bolha('vzaberta', [((0, -.146, -.104), (.050, .026, .040))], massa('#8A1220', digital=0, brilho=.7), .006, 4, h, mao=0); T['bocas']['aberta'].hide_render = True
    return T


def virus(loc=(0, 0, 0), e=1.0, pai=None, palp=.45, hexa='#F2668B'):
    """O vírus da catapora: bolinha rosa de pontas, com cara de preguiça."""
    g = vazio('virus', loc, pai, esc=e); M_ = massa(hexa); bola('vibola', (0, 0, 0), .20, M_, g); N = 34; T = dict(raiz=g, cabeca=g, olhos=[], palp=[])
    for i in range(N):
        zz = 1 - 2 * (i + .5) / N; a = i * 2.39996; q = math.sqrt(1 - zz * zz); d = Vector((q * CO(a), q * SI(a), zz))
        if d.y < -.72: continue
        rolinho('viponta', [tuple(d * .18), tuple(d * .235), tuple(d * .262)], .014, massa('#C23A66', digital=0), g); bola('vicab', d * .268, .024, massa('#C23A66', digital=0), g, seg=12)
    for s in (1, -1): ex = (s * .068, -.166, .045); T['olhos'].append(olho('ovi%d' % s, ex, .045, g, iris='#3B2418', pupila=.6)); T['palp'].append(palpebra('pvi%d' % s, ex, .045, M_, g, palp, s * -10)); PARES.append((T['olhos'][-1], T['palp'][-1]))
    rolinho('viboca', [(-.050, -.186, -.050), (0, -.196, -.074), (.055, -.184, -.046)], .0095, massa('#7A1F3C', digital=0), g); return T


def bacteria(loc=(0, 0, 0), e=1.0, hexa='#7CC75B', rot=(0, 0, 0), pai=None, semente=1):
    g = vazio('bact', loc, pai, rot, e); M_ = massa(hexa, digital=0, brilho=.6); bolha('babastao', [((-.070, 0, 0), (.070, 0, 0), .052, .052)], M_, .008, 5, g, mao=.003); rd = random.Random(semente)
    for k in range(9): a = rd.uniform(0, 6.28); x = rd.uniform(-.09, .09); d = Vector((0, CO(a), SI(a))); rolinho('baflag', [(x, d.y * .045, d.z * .045), (x + .02, d.y * .085, d.z * .085), (x - .015, d.y * .115, d.z * .115), (x + .02, d.y * .145, d.z * .145)], .0060, massa('#4E9A34', digital=0), g, raios=[1, 1, .8, .4])
    for s in (1, -1): bola('bao', (s * .030, -.046, .016), .021, liso('#FFFDF6', .2), g, seg=16); bola('bap', (s * .030, -.064, .016), .011, massa('#120A08', digital=0, brilho=.95), g, seg=12); rolinho('bas', [(s * .012, -.060, .034), (s * .050, -.052, .050)], .0055, massa('#2F6A1C', digital=0), g)
    rolinho('babo', [(-.020, -.052, -.020), (0, -.053, -.010), (.020, -.052, -.020)], .0048, massa('#2F6A1C', digital=0), g); return g


def toalha(loc, r=.42, e=1.0):
    """Toalhinha de crochê: rodelas e bicos de linha."""
    g = vazio('toalha', loc, esc=e); L = massa('#FFFDF5', digital=0, mancha=.02); prato('tlc', (0, 0, .004), r * .30, .008, L, g, chanfro=.002)
    for q, n, h in ((.36, 14, .5), (.56, 20, .5), (.78, 26, .5)):
        rolinho('tlr', [(CO(a) * r * q, SI(a) * r * q, .008) for a in [k * math.tau / 24 for k in range(24)]], .009, L, g, fechado=True)
        for k in range(n): a = k * math.tau / n; rolinho('tlf', [(CO(a) * r * (q - .16), SI(a) * r * (q - .16), .006), (CO(a + .10) * r * (q - .06), SI(a + .10) * r * (q - .06), .010), (CO(a) * r * q, SI(a) * r * q, .006)], .0065, L, g)
    for k in range(18): a = k * math.tau / 18; b = (k + .5) * math.tau / 18; c = (k + 1) * math.tau / 18; rolinho('tlb', [(CO(a) * r * .80, SI(a) * r * .80, .007), (CO(b) * r * 1.02, SI(b) * r * 1.02, .009), (CO(c) * r * .80, SI(c) * r * .80, .007)], .010, L, g); bola('tlp', (CO(b) * r * .90, SI(b) * r * .90, .008), .015, L, g, seg=12)
    return g


def poster(loc, l=.62, h=.80, rot=(0, 0, 0), hexa='#F7E3B4', pai=None):
    g = vazio('poster', loc, pai, rot); tijolo('ppl', (0, 0, 0), (l, .016, h), massa(hexa, digital=.3), .006, pai=g, torto=.004)
    for s in (1, -1): bola('pprego', (s * (l / 2 - .045), -.016, h / 2 - .045), .016, massa('#D8343B', digital=0, brilho=.7), g, seg=14)
    return g


def silhueta(pai, e=1.0, hexa='#3A2A26', loc=(0, 0, 0)):
    """Contorno chato de lagartixa vista de cima (para cartaz e quadro), no plano XZ, cabeça para cima."""
    g = vazio('silh', loc, pai, (90, 0, 0), e); M_ = massa(hexa, digital=0, brilho=.2); P = [((0, .17, 0), (.075, .080, .012)), ((0, .10, 0), (0, -.08, 0), .036, .042), ((0, -.10, 0), (0, -.36, 0), .034, .008)]
    for s in (1, -1):
        for y, d in ((.060, 1), (-.080, -1)): c = (s * .085, y + d * .035, 0); f = (s * .125, y + d * .095, 0); P += [((s * .02, y, 0), c, .018, .015), (c, f, .015, .013), (f, (.030, .030, .012))]
    o = bolha('sl', P, M_, .0075, 4, g, mao=0); o.scale = (1, 1, .28); return g
