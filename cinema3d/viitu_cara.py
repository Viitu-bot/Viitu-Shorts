"""O cara do logo do Viitu em massinha (teste 28/12, espera o "pode" do dono): cachos pretos, bigode e barba, moletom preto, corrente prateada de corda, lua com nuvem no peito.
python viitu_cara.py <saida.png> <corpo|rosto|banho> [larg alt amostras]"""
import sys, math, random; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from caramelo import *

PELE_V, CABELO = '#E0924F', '#1D1720'


def corda(V, mat, pai, r=.0115, giro=26):
    """Corrente de corda: duas cobrinhas trançadas em volta da linha do pescoço."""
    n = len(V)
    for f in (0, math.pi):
        pts = []
        for i in range(n):
            p, nn = V[i]; t = (V[(i + 1) % n][0] - V[i - 1][0]).normalized(); b = t.cross(nn).normalized(); a = f + giro * math.tau * i / n
            pts.append(tuple(p + nn * .008 + (nn * math.cos(a) + b * math.sin(a)) * r * .82))
        rolinho('corda', pts, r, mat, pai, fechado=True)


def nuvem_borda(o, x, z, e, pai, cor_dentro):
    """Nuvem do logo: contorno branco, dentro escura."""
    B_, D_ = massa('#F4F6FF', digital=0, brilho=.5), massa(cor_dentro, digital=0)
    for cx, cz, rx, rz in ((-.034, .002, .024, .019), (0, .014, .028, .026), (.034, .002, .022, .018), (0, -.008, .056, .014), (-.066, -.008, .018, .007), (.066, -.008, .018, .007)):
        for m, f, h_ in ((B_, .0060, .0010), (D_, 0, .0052)):
            p, n = frente(o, x + cx * e, z + cz * e)
            if p is None: continue
            k = bola('nuvb', tuple(p + n * h_), (rx * e + f, rz * e + f, .0062), m, pai, seg=20); lx = Vector((0, 0, 1)).cross(n).normalized(); k.rotation_euler = Matrix((lx, n.cross(lx), n)).transposed().to_euler()


def cara(loc=(0, 0, 0), vira=0, mira=(0, 0), cabeca=(0, 0, 0), pose=None, boca='feliz', palp=.16, banho=False, cor_=PELE_V):
    """boca = feliz | rindo | susto | reta. banho = sem moletom, de bermuda e com espuma (a corrente fica)."""
    pose = pose or {}; PE = massa(cor_, sss=.2); PR = massa('#2B2833'); PR2 = massa('#1D1B24', digital=0); N = massa(CABELO, digital=0, brilho=.5); BRA = massa('#FFF6E4', digital=0); PRATA = liso('#D5DCE6', .16, .85)
    z = vazio('viitu', loc, rot=(0, 0, vira)); PN, BR = {}, {}; perna = .40; ox = .185
    tro = bolha('tronco', [((0, 0, .80), (0, 0, .98), .172, .162), ((0, 0, 1.02), (.198, .118, .08)), ((0, 0, .72), (.205, .172, .10))], PE if banho else PR, .013, 8, z, mao=.01)
    JE = massa('#33466E'); BER = massa('#1E8FC4') if banho else JE
    if banho: bolha('quadril', [((0, 0, .60), (.178, .150, .10))], BER, .012, 6, z); rolinho('elastico', [(math.cos(a) * .186, math.sin(a) * .162, .670) for a in [i * math.tau / 16 for i in range(16)]], .014, BRA, z, fechado=True)
    else:
        prato('barra', (0, 0, .628), .200, .085, PR2, z, r2=.196, chanfro=.03); bolha('quadril', [((0, 0, .56), (.165, .13, .09))], JE, .012, 5, z)
        bolsa = [frente(tro, x, .755) for x in (-.09, 0, .09)]; bolha('canguru', [(tuple(bolsa[0][0]), tuple(bolsa[1][0]), .052, .055), (tuple(bolsa[1][0]), tuple(bolsa[2][0]), .055, .052)], PR, .010, 7, z, mao=.004).location = (0, .034, -.018)
        capuz = [(math.sin(a) * .150, .035 + math.cos(a) * .135, 1.115 + .030 * math.cos(a)) for a in [R(g) for g in (-122, -90, -60, -30, 0, 30, 60, 90, 122)]]; bolha('capuz', [(capuz[i], capuz[i + 1], .046 + .022 * math.cos(R(-122 + 30.5 * i)), .046 + .022 * math.cos(R(-122 + 30.5 * (i + 1)))) for i in range(8)] + [((0, .165, 1.06), (.115, .055, .085))], PR, .012, 6, z, mao=.008)
    pes = bolha('pescoco', [((0, 0, 1.02), (0, -.01, 1.17), .070, .062)], PE, .01, 5, z); bolha('calca', [((.085, 0, .54), (.105, 0, .40 if not banho else .31), .098, .100), ((-.085, 0, .54), (-.105, 0, .40 if not banho else .31), .098, .100)], BER, .013, 7, z)
    gol = None if banho else rolinho('gola', [tuple(p) for p, _ in volta([(tro, (0, 0, 0))], (0, 0, 1.088), .10, 36, .002)[::2]], .019, PR2, z, fechado=True)
    V = no_pescoco([tro, pes] + ([gol] if gol else []), 1.120, rx=.092, cai=.150); corda(V, PRATA, z)
    if not banho:
        for s in (1, -1):
            pts = [frente(tro, s * x, h_) for x, h_ in ((.098, 1.045), (.106, .985), (.108, .925))]; rolinho('cordao', [tuple(p + n * .010) for p, n in pts], .0085, PR2, z); p, n = pts[-1]; bola('ponta', tuple(p + n * .012 - Vector((0, 0, .014))), .0165, PR2, z)
        LU = massa('#FFF1B8', digital=0, brilho=.6); arco = [(-.014 + .040 * math.cos(R(g)), .888 + .040 * math.sin(R(g))) for g in (78, 112, 146, 180, 214, 248, 282)]; rolinho('lua', [tuple((lambda q: q[0] + q[1] * .004)(frente(tro, x, h_))) for x, h_ in arco], .0135, LU, z, raios=[.12, .62, 1.0, 1.15, 1.0, .62, .12])
        nuvem_borda(tro, -.052, .826, .72, z, '#2B2833'); nuvem_borda(tro, .062, .848, .80, z, '#2B2833')
        for x, h_, e in ((.030, .918, 1), (.066, .905, .7), (-.080, .885, .7), (.098, .895, .6)): p, n = frente(tro, x, h_); bola('estr', tuple(p + n * .002), (.0065 * e, .004, .0065 * e), massa('#F4F6FF', digital=0), z, seg=16)
    for s in (1, -1):
        px = .10; q = PN[s] = vazio('perna', (s * px, 0, perna), z)
        if banho:
            rolinho('canela', [(0, 0, .05), (s * .008, -.012, -perna * .38), (0, 0, .05 - perna)], .040, PE, q); bolha('joelho', [((s * .004, -.02, -perna * .34), (.046, .044, .044))], PE, .008, 4, q); bolha('pe', [((0, -.06, .045 - perna), (.054, .108, .036))], PE, .009, 5, q)
            for k in range(5): bola('dedo', (s * (-.030 + .015 * k), -.158 + .006 * abs(k - 1), .034 - perna), .0125 if k else .0165, PE, q, seg=16)
        else:
            bolha('calcap', [((0, 0, .06), (0, 0, .11 - perna), .092, .086)], JE, .012, 6, q); bolha('tenis', [((0, -.055, .058 - perna), (.062, .118, .046)), ((0, .015, .085 - perna), (.052, .060, .045))], massa('#F4F7FA', digital=0, brilho=.6), .009, 5, q)
            tijolo('sola', (0, -.055, .016 - perna), (.128, .262, .030), massa('#D8343B', digital=0), .012, pai=q, torto=0, cortes=2); [rolinho('cadarco', [(-.028, -.110 + .030 * k, .098 + .010 * k - perna), (.028, -.110 + .030 * k, .098 + .010 * k - perna)], .006, massa('#2E8BD8', digital=0), q) for k in range(3)]
        o0 = (s * ox, 0, 1.02); pts = pose.get(s, [(s * (ox + .10), -.01, .84), (s * (ox + .10), -.05, .68), (s * (ox + .08), -.10, .56)]); omb = BR[s] = vazio('ombro', o0, z); rel = [(0, 0, 0)] + [(a - o0[0], b - o0[1], c - o0[2]) for a, b, c in pts]; m = rel[-1]
        if banho: rolinho('braco', rel, .040, PE, omb, raios=[1.2] + [1] * (len(rel) - 2) + [.9]); bolha('ombrob', [((0, 0, 0), (.062, .060, .062))], PE, .009, 5, omb)
        else:
            rs = [.076, .060, .052, .050] + [.050] * 4; fim = Vector(rel[-2]).lerp(Vector(m), .55); seq = rel[:-1] + [tuple(fim)]; bolha('manga', [(seq[i], seq[i + 1], rs[i], rs[i + 1]) for i in range(len(seq) - 1)], PR, .011, 6, omb); v_ = (Vector(m) - Vector(rel[-2])).normalized(); bolha('punho', [(tuple(fim), tuple(fim + v_ * .022), .050, .050)], PR2, .009, 3, omb, mao=0)
            rolinho('pulso', [tuple(fim), m], .034, PE, omb)
        bolha('mao', [(m, (.054, .050, .056)), *[((m[0], m[1] - .02, m[2] + d), (m[0] - s * .012, m[1] - .078, m[2] + d * 1.3), .0175, .0145) for d in (-.026, 0, .026)], ((m[0] - s * .02, m[1], m[2] + .02), (m[0] - s * .05, m[1] - .03, m[2] + .06), .0175, .0145)], PE, .006, 4, omb)
    h = vazio('cabeca', (0, -.015, 1.30), z, cabeca); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], sobr=[], bracos=BR, pernas=PN, ri=[]); w = 1.06
    bolha('rosto', [((0, 0, .03), (.155 * w, .155, .175)), ((0, -.035, -.10), (.122 * w, .112, .098)), ((0, -.058, -.160), (.074 * w, .068, .046)), *[((s * .086, -.052, -.060), (.078, .090, .072)) for s in (1, -1)]], PE, .010, 9, h, mao=.005)
    for s in (1, -1):
        bolha('orelhao', [((s * .175 * w, .01, .0), (.030, .052, .068)), ((s * .202 * w, -.005, .01), (.018, .042, .054))], PE, .008, 5, h)
        T['olhos'].append(olho('oj%d' % s, (s * .060, -.139, .045), .046, h, mira, iris='#3B2418', pupila=.55)); T['palp'].append(palpebra('pj%d' % s, (s * .060, -.139, .045), (.046, .043, .052), PE, h, palp, s * 8)); PARES.append((T['olhos'][-1], T['palp'][-1]))
        T['sobr'].append(rolinho('sobrj', [(s * .024, -.176, .116), (s * .066, -.176, .134), (s * .114, -.144, .112)], .0185, N, h, raios=[.9, 1.15, .6]))
        r_ = rolinho('risoolho', [(s * .060 + .042 * math.cos(R(g)), -.182 + .010 * abs(math.cos(R(g))), .030 + .034 * math.sin(R(g))) for g in (0, 35, 70, 110, 145, 180)], .0095, N, h, raios=[.5, 1, 1.2, 1.2, 1, .5]); r_.hide_render = True; T['ri'].append(r_)
    bolha('narizj', [((0, -.166, -.012), (0, -.220, -.036), .023, .033)] + [((s * .026, -.198, -.046), (.022, .021, .018)) for s in (1, -1)], PE, .006, 5, h)
    # barba: faixa curta que desce da costeleta, contorna o queixo; bigode em arco emendado
    lado_ = lambda s: [(s * .166, -.028, .030), (s * .162, -.058, -.045), (s * .134, -.098, -.115), (s * .080, -.132, -.180), (0, -.146, -.203)]
    bolha('barba', [(lado_(s)[i], lado_(s)[i + 1], (.010, .015, .022, .025, .026)[i], (.010, .015, .022, .025, .026)[i + 1]) for s in (1, -1) for i in range(4)], N, .008, 4, h, mao=.004)
    bolha('bigode', [((s * .008, -.200, -.074), (s * .050, -.186, -.080), .0165, .0165) for s in (1, -1)] + [((s * .050, -.186, -.080), (s * .096, -.146, -.104), .0165, .0085) for s in (1, -1)], N, .006, 3, h, mao=.002)
    VE, ES = massa('#7A2E28', digital=0, brilho=.5), massa('#3A1114', digital=0, brilho=.3); DE, LI = massa('#FFFDF2', digital=0, brilho=.7), massa('#E8505F', digital=0, brilho=.6); T['bocas'] = {}
    T['bocas']['feliz'] = [rolinho('bocaj', [(-.058, -.158, -.112), (-.024, -.180, -.132), (.024, -.180, -.132), (.058, -.158, -.112)], .0115, VE, h, raios=[.6, 1.1, 1.1, .6])]; T['bocas']['reta'] = [rolinho('bocaj', [(-.040, -.170, -.126), (0, -.182, -.124), (.040, -.170, -.126)], .0105, VE, h)]
    T['bocas']['rindo'] = [bolha('bocar', [((0, -.150, -.122), (.074, .040, .030)), ((0, -.150, -.142), (.054, .038, .032))], ES, .006, 3, h, mao=0), bolha('dentes', [((-.048, -.184, -.110), (.048, -.184, -.110), .0125, .0125)], DE, .005, 3, h, mao=0), bolha('linguar', [((0, -.178, -.154), (.036, .018, .016))], LI, .005, 3, h, mao=0)]
    T['bocas']['susto'] = [bolha('bocas', [((0, -.152, -.134), (.034, .040, .042))], ES, .006, 3, h, mao=0), bolha('dentes', [((-.016, -.186, -.106), (.016, -.186, -.106), .0095, .0095)], DE, .004, 3, h, mao=0)]
    fala(T, boca)
    rd = random.Random(5); k = 0; c0 = (0, .03, .06); LO = [massa(c, digital=0, brilho=.6) for c in ('#1D1720', '#2A2230', '#17121A')]
    bolha('raizj', [((0, .052, .128), (.180, .150, .134)), ((0, .095, -.015), (.164, .096, .110))] + [((s * .164, -.004, .060), (s * .166, -.014, .010), .028, .016) for s in (1, -1)], N, .010, 6, h, mao=.006)
    for z_, n_, e_ in ((.306, 3, 0), (.292, 9, .3), (.264, 14, .1), (.230, 18, .4), (.194, 20, .0), (.158, 20, .5), (.122, 18, .2), (.086, 16, .3)):
        r_ = math.sqrt(max(0, 1 - ((z_ - .125) / .192) ** 2)); f_ = 1 if z_ > .17 else .90
        for i in range(n_):
            a = math.tau * (i + e_) / n_ + rd.uniform(-.09, .09); x, y = math.sin(a) * .192 * r_ * f_, .030 - math.cos(a) * .176 * r_ * f_; k += 1
            if z_ < .185 and y < -.030 and abs(x) < .170: continue
            cacho((x, y, z_), c0, rd.uniform(.030, .042) * f_, rd.uniform(.019, .025) * (1 if f_ == 1 else .72), rd.uniform(1.4, 1.9), rd.uniform(.0120, .0142) * (1 if f_ == 1 else .85), LO[k % 3], h, rd.uniform(0, 6.28), rd.uniform(-.5, .5), .25)
    for x in (-.150, -.112, -.074, -.036, .002, .040, .078, .116, .152): k += 1; cacho((x, -.118 + 2.6 * x * x, .196 + .012 * math.cos(x * 40)), (0, .05, .10), .032, .021, 1.5, .0132, LO[k % 3], h, rd.uniform(0, 6.28), rd.uniform(-.4, .4), .15)
    if banho:
        ESP = massa('#FFFFFF', digital=0, brilho=.7, mancha=.01, calombo=.4); rd = random.Random(3)
        bolha('espumac', [((rd.uniform(-.13, .13), rd.uniform(-.06, .15), .295 + rd.uniform(-.01, .070)), rd.uniform(.060, .082)) for _ in range(26)] + [((0, .02, .40), .055), ((.02, .01, .455), .034)], ESP, .011, 3, h, mao=.004); bolha('espumao', [((s * (.205 + rd.uniform(-.02, .02)), rd.uniform(-.05, .05), 1.075 + rd.uniform(-.02, .03)), rd.uniform(.026, .042)) for s in (1, -1) for _ in range(6)], ESP, .009, 3, z, mao=.003)
        bolha('espumat', [((x, frente(tro, x, h_)[0].y + .006, h_), r_) for x, h_, r_ in ((.09, .80, .036), (.128, .775, .028), (.07, .755, .030), (-.10, .855, .030), (-.125, .825, .036), (-.09, .800, .024), (.02, .730, .026))], ESP, .008, 3, z, mao=.003)
    return T


def fala(T, qual):
    for k, v in T['bocas'].items():
        for o in v: o.hide_render = k != qual


def rir(T, on=True):
    """Olho fechadinho do logo."""
    for o in T['ri']: o.hide_render = not on
    PARES[:] = [q for q in PARES if on is False or q[0] not in T['olhos']] + ([] if on else [q for q in zip(T['olhos'], T['palp']) if q not in PARES])
    for o in T['olhos'] + T['palp']:
        for q in (o, *o.children_recursive): q.hide_render = on


def chuveiro(loc, pai=None, e=1.0, vira=0):
    """Chuveiro elétrico brasileiro: corpo branco, crivo, cano na parede e os dois fios emendados com fita."""
    g = vazio('chuveiro', loc, pai, (0, 0, vira), e); B_ = massa('#F7F9FB', digital=0, brilho=.75, mancha=.01, calombo=.3); C_ = massa('#C6D0DB', digital=0, brilho=.6)
    prato('chc', (0, 0, .075), .115, .13, B_, g, r2=.080, chanfro=.03); prato('chf', (0, 0, -.004), .128, .034, C_, g, r2=.120, chanfro=.012); rolinho('cano', [(0, .02, .12), (0, .06, .185), (0, .22, .200), (0, .44, .200)], .026, B_, g); prato('canopla', (0, .425, .200), .055, .022, C_, g, rot=(90, 0, 0), chanfro=.008)
    tijolo('chave', (0, -.108, .085), (.070, .030, .028), massa('#D8343B', digital=0, brilho=.6), .008, pai=g, torto=0, cortes=0)
    for s, c in ((1, '#D8343B'), (-1, '#2E8BD8')): rolinho('fioel', [(s * .035, .055, .115), (s * .085, .10, .235), (s * .050, .20, .330), (s * .078, .34, .300), (s * .060, .44, .345)], .0105, massa(c, digital=0, brilho=.6), g); rolinho('fitaiso', [(s * .056, .175, .322), (s * .050, .20, .331), (s * .054, .235, .326)], .019, massa('#17151C', digital=0), g)
    prato('conduite', (0, .435, .345), .075, .02, C_, g, rot=(90, 0, 0), chanfro=.006); return g


if __name__ == '__main__':
    saida, quem = sys.argv[1:3]; W, H, N_ = map(int, sys.argv[3:6]) if len(sys.argv) > 5 else (720, 1280, 8)
    P = {1: [(.27, -.05, .82), (.29, -.20, .90), (.23, -.28, 1.06)], -1: [(-.31, .0, .84), (-.33, -.05, .68), (-.25, -.12, .60)]}
    if quem == 'banho':
        from pecas_agua import dentro_de_casa, lados
        dentro_de_casa(cor_='#9FE3E8', azulejo=(None, None)); lados(.02, 1.55)
        T = cara((.0, .30, .02), 0, (0, .55), (-10, 0, 3), {1: [(.30, -.02, 1.10), (.27, -.06, 1.34), (.17, -.08, 1.50)], -1: [(-.31, .0, .86), (-.33, -.10, .78), (-.20, -.20, .84)]}, 'susto', .02, banho=True); chuveiro((0, .62, 2.02), e=1.35); Cam((0, (0, -4.4, 1.35), (0, .2, 1.32), 74, (0, .1, 1.4)))(0)
    else:
        quintal(roupa=False, cob=False); T = cara((0, -.1, .02), 10, (.15, .02), (-2, 0, 4), P, 'rindo' if quem == 'rosto' else 'feliz')
        if quem == 'rosto': rir(T)
        Cam((0, (0, -3.6, 1.40), (0, 0, 1.20), 96, (0, -.2, 1.3)) if quem == 'rosto' else (0, (0, -6.6, 1.25), (0, 0, .84), 90, (0, -.2, 1.1)))(0)
    from anim_teste import rapido
    from personagens import acertar_brilhos
    rapido(); acertar_brilhos(); s = bpy.context.scene; s.cycles.use_adaptive_sampling = False; bpy.context.view_layer.update(); render(saida, W, H, N_, None, 0, 'Standard')
