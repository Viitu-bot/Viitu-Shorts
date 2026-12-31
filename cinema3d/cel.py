"""Kit de personagem "cel": sombra recortada de desenho animado, corpo de adolescente, mão com dedos, rosto desenhado (dono 31/12: os 3 primeiros bonecos eram "tudo feio").
Formas básicas em traco.py. Uso: cinema3d/pastel_elenco.py"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from traco import *  # noqa: F401,F403
from traco import _fim, _tom, _m
from mathutils.bvhtree import BVHTree

LUZ = Vector((-.50, -.62, .72)).normalized()      # de onde vem o sol (à esquerda, na frente, do alto)
TR = .0105                                          # grossura do traço


def _rgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def _hex(c): return '#' + ''.join(f'{max(0, min(255, round(x * 255))):02x}' for x in c)
SOMBRA = [(.70, .62, .80)]      # cor que escurece a sombra (seco.py usa uma mais funda e fria)
ALC = [1.2]                      # até onde a sombra de um objeto alcança, em metros


def escuro(h, k=None):
    k = k or SOMBRA[0]; return _hex([a * b for a, b in zip(_rgb(h), k)])
def claro(h, k=.35): return _hex([a + (1 - a) * k for a in _rgb(h)])


PROJ = [True]      # PROJ[0] = False desliga a sombra que um objeto faz no outro


def cel(hexa, sombra=None, corte=.16, proj=True):
    """Duas cores e só: clara no sol, escura na sombra (a própria e a que os outros fazem nela), com borda recortada."""
    proj = proj and PROJ[0]; s = _tom(sombra or escuro(hexa)); b = _tom(hexa); k = ('cel', b, s, corte, proj)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('cel_' + hexa); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); g = n.new('ShaderNodeNewGeometry')
    dt = n.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = LUZ; l.new(g.outputs['Normal'], dt.inputs[0])
    st = n.new('ShaderNodeMapRange'); st.inputs['From Min'].default_value = corte - .012; st.inputs['From Max'].default_value = corte + .012; l.new(dt.outputs['Value'], st.inputs['Value']); f = st.outputs[0]
    if proj:
        rc = n.new('ShaderNodeRaycast'); ad = n.new('ShaderNodeVectorMath'); ad.inputs[1].default_value = LUZ * .085; l.new(g.outputs['Position'], ad.inputs[0]); l.new(ad.outputs[0], rc.inputs['Position']); rc.inputs['Direction'].default_value = LUZ; rc.inputs['Length'].default_value = ALC[0]
        iv = n.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; l.new(rc.outputs['Is Hit'], iv.inputs[1])
        mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(f, mu.inputs[0]); l.new(iv.outputs[0], mu.inputs[1]); f = mu.outputs[0]
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = cor(s); mx.inputs[7].default_value = cor(b); l.new(f, mx.inputs[0]); l.new(mx.outputs[2], em.inputs[0]); l.new(em.outputs[0], out.inputs[0]); _m[k] = m
    return m


def tinta(hexa=TINTA): return aceso(hexa)


# ---------- formas de roupa ----------
def loft(aneis, mat, traco=TR, pai=None, seg=40, quad=2.4, topo=True, base=True, nome='loft', suave=4):
    """Empilha anéis (z, rx, ry[, cx, cy]) numa peça lisa: camiseta, moletom, boné. quad > 2 deixa mais quadradinho."""
    A = [(*a, 0, 0)[:5] if len(a) == 3 else a for a in aneis]; T = []
    n = (len(A) - 1) * suave
    for i in range(n + 1):
        t = i / suave; j = min(int(t), len(A) - 2); f = t - j; g = lambda q: A[max(0, min(len(A) - 1, q))]; a, b, c, d = g(j - 1), g(j), g(j + 1), g(j + 2)
        T.append([.5 * (2 * b[q] + (c[q] - a[q]) * f + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * f * f + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * f ** 3) for q in range(5)])
    bm = bmesh.new(); L = []
    for z, rx, ry, cx, cy in T:
        L.append([bm.verts.new((cx + rx * math.copysign(abs(math.cos(a)) ** (2 / quad), math.cos(a)), cy + ry * math.copysign(abs(math.sin(a)) ** (2 / quad), math.sin(a)), z)) for a in (2 * math.pi * i / seg for i in range(seg))])
    for P, Q in zip(L, L[1:]):
        for i in range(seg): bm.faces.new((P[i], P[(i + 1) % seg], Q[(i + 1) % seg], Q[i]))
    if base: bm.faces.new(L[0][::-1])
    if topo: bm.faces.new(L[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return _fim(nome, bm, mat, traco, pai, (0, 0, 0), (0, 0, 0))


def _base(p, frente, cima):
    """Matriz com z = cima e −y = frente."""
    z = Vector(cima).normalized(); y = -Vector(frente); y = (y - z * y.dot(z)).normalized(); x = y.cross(z)
    M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = Vector(p); return M


def mao(pai, p, cima, frente, mat, lado=1, pose='relax', e=1.0):
    """Mão de desenho: palma, 4 dedos e polegar. cima = para onde os dedos apontam; frente = para onde a palma olha. lado = +1 polegar em +x."""
    n = nada((0, 0, 0), (0, 0, 0), pai, 1); n.matrix_local = _base(p, frente, cima) @ Matrix.Scale(e, 4); t = TR * .72
    ovo((0, 0, .046), (.047, .027, .050), mat, t, n, seg=32)
    C = {'relax': (.030, .062, .9), 'aberta': (-.004, .075, 0), 'segura': (.052, .030, 1), 'punho': (.040, .010, 1)}[pose]
    for i in range(4):
        x = lado * (.033 - .0225 * i); L = (1.0, 1.08, 1.0, .82)[i]; ab = (.18, .05, -.06, -.20)[i] if pose == 'aberta' else 0; z0 = .080 - .004 * abs(i - 1.4)
        a = Vector((x, 0, z0)); b = Vector((x + lado * ab * .05, -C[0] * .55, z0 + C[1] * .60 * L)); c = Vector((x + lado * ab * .10, -C[0] * (1.25 if C[2] else 1), z0 + (C[1] * L if not C[2] else C[1] * .55 * L)))
        tubo([a, b, c], [.0138, .0140, .0128], mat, t, n, n=10, seg=14)
    q = {'relax': [(.036, -.004, .026), (.058, -.020, .046), (.056, -.034, .070)], 'aberta': [(.036, 0, .022), (.070, -.004, .042), (.086, -.008, .066)], 'segura': [(.036, -.004, .026), (.050, -.036, .044), (.030, -.056, .058)], 'punho': [(.036, -.012, .030), (.030, -.038, .052), (.004, -.044, .060)]}[pose]
    tubo([(lado * x, y, z) for x, y, z in q], [.0165, .0160, .0140], mat, t, n, n=10, seg=14); return n


def tenis(pai, p, vira=0, cor1='#ffffff', cor2='#e5383b', sola='#ffffff', pitch=0):
    n = nada(p, (pitch, 0, vira), pai); C = []
    for i in range(36):
        a = 2 * math.pi * i / 36; y = math.cos(a); C.append((math.sin(a) * (.054 + .010 * (-y) - .006 * math.exp(-((y - .1) / .4) ** 2)), .118 * y - .030))
    def placa(h, k, m, z, tr):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * k, (y + .03) * k - .03, 0)) for x, y in C]); bm.normal_update(); ex = bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]: v.co.z += h
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > 1], offset=.006, segments=2, profile=.5, affect='EDGES'); o = _fim('sola', bm, m, tr, n, (0, 0, z), (0, 0, 0)); return o
    placa(.034, 1.0, cel(sola), 0, TR); placa(.007, 1.012, cel(cor2), .012, 0)
    funde([('ovo', (0, -.088, .050), (.052, .055, .034)), ('ovo', (0, -.030, .066), (.050, .070, .046)), ('ovo', (0, .040, .082), (.047, .044, .062)), ('ovo', (0, .034, .118), (.044, .042, .030))], cel(cor1), TR * .9, .0085, 5, n)
    funde([('ovo', (0, -.106, .046), (.046, .036, .028))], cel(sola), TR * .7, .008, 3, n)
    for i in range(3): tubo([(-.024, -.052 + i * .022, .099 + i * .012), (0, -.058 + i * .022, .107 + i * .012), (.024, -.052 + i * .022, .099 + i * .012)], .0055, cel(cor2), TR * .4, n, n=8, seg=8)
    for s in (-1, 1): tubo([(s * .049, .018, .062), (s * .056, -.010, .058), (s * .053, -.042, .078)], .0072, cel(cor2), 0, n, n=10, seg=8)
    return n


# ---------- rosto desenhado (projetado de frente na cabeça) ----------
class Rosto:
    """Desenha em cima da cabeça pronta. u = direita da tela, v = para cima, em metros, a partir do centro da cabeça."""
    def __init__(s, cab, obj, giro=0, sobe=0):
        me = obj.data; s.cab = nada((0, 0, 0), (0, 0, 0), cab); M = Matrix.Rotation(R(giro), 4, 'Z') @ Matrix.Rotation(R(sobe), 4, 'X'); s.M = M; I = M.inverted(); L = obj.matrix_basis
        s.t = BVHTree.FromPolygons([I @ (L @ v.co) for v in me.vertices], [tuple(p.vertices) for p in me.polygons if p.material_index == 0])

    def P(s, u, v, so=.003):
        h = s.t.ray_cast(Vector((u, -3, v)), Vector((0, 1, 0)))
        if h[0] is None: h = s.t.find_nearest(Vector((u, -.2, v)))
        return s.M @ (h[0] + Vector((0, -so, 0)) + h[1] * so * .5)

    def forma(s, pts, mat, so=.003, aneis=6):
        cu = sum(p[0] for p in pts) / len(pts); cv = sum(p[1] for p in pts) / len(pts); bm = bmesh.new(); c = bm.verts.new(s.P(cu, cv, so)); ant = None
        for k in range(1, aneis + 1):
            f = k / aneis; an = [bm.verts.new(s.P(cu + (u - cu) * f, cv + (v - cv) * f, so)) for u, v in pts]
            for i in range(len(an)):
                j = (i + 1) % len(an); bm.faces.new((c, an[i], an[j]) if ant is None else (ant[i], an[i], an[j], ant[j]))
            ant = an
        return _fim('desenho', bm, mat, 0, s.cab, (0, 0, 0), (0, 0, 0))

    def fita(s, pts, larg, mat, so=.004, n=24):
        """Traço de pincel: afina nas pontas. larg = [grossura em cada ponto]"""
        P = [(u, v, 0) for u, v in pts]; w = larg if isinstance(larg, (list, tuple)) else [larg] * len(P)
        def cr(A, t):
            i = min(int(t), len(A) - 2); f = t - i; g = lambda j: Vector(A[max(0, min(len(A) - 1, j))]) if hasattr(A[0], '__len__') else A[max(0, min(len(A) - 1, j))]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
            return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
        Q = [cr(P, (len(P) - 1) * i / n) for i in range(n + 1)]; W = [max(.0006, cr(w, (len(w) - 1) * i / n)) for i in range(n + 1)]; bm = bmesh.new(); L = []
        for i, q in enumerate(Q):
            d = (Q[min(i + 1, n)] - Q[max(i - 1, 0)]).normalized(); no = Vector((-d.y, d.x, 0)); L.append([bm.verts.new(s.P(q.x + no.x * W[i] * k, q.y + no.y * W[i] * k, so)) for k in (-1, -.33, .33, 1)])
        for A, B in zip(L, L[1:]):
            for k in range(3): bm.faces.new((A[k], A[k + 1], B[k + 1], B[k]))
        for q, w_ in ((Q[0], W[0]), (Q[-1], W[-1])):         # pontas redondas
            c = bm.verts.new(s.P(q.x, q.y, so)); an = [bm.verts.new(s.P(q.x + w_ * math.cos(a), q.y + w_ * math.sin(a), so)) for a in (2 * math.pi * i / 14 for i in range(14))]
            for i in range(14): bm.faces.new((c, an[i], an[(i + 1) % 14]))
        return _fim('fita', bm, mat, 0, s.cab, (0, 0, 0), (0, 0, 0))


def _elip(u, v, a, b, n=40): return [(u + a * math.cos(t), v + b * math.sin(t)) for t in (2 * math.pi * i / n for i in range(n))]


def olho(r, u, v, lado, pele, w=.056, h=.072, palp=.30, incl=0.0, mira=(0, 0), iris='#7a4524', cilio=False, branco='#ffffff', baixo=0.0, pupila=.80):
    """palp = quanto a pálpebra fecha (0 arregalado · .5 com sono). incl > 0 = bravo/confiante. lado −1 esquerda, +1 direita."""
    corte = lambda x: v + h * (1 - 2 * palp) + incl * lado * (x - u); chao = v - h * (1 - 2 * baixo)
    cl = lambda P: [(x, max(chao, min(y, corte(x)))) for x, y in P]; T = tinta()
    r.forma(cl(_elip(u, v, w, h)), aceso(branco), .0030)
    iu, iv = u + mira[0], v + mira[1] - h * .04; ia, ib = w * .72, h * pupila; r.forma(cl(_elip(iu, iv, ia, ib)), T, .0045); r.forma(cl(_elip(iu, iv - ib * .30, ia * .72, ib * .56)), aceso(iris), .0058); r.forma(cl(_elip(iu, iv + ib * .02, ia * .50, ib * .46)), T, .0070)
    hx = iu - ia * .34; hy = min(iv + ib * .42, corte(hx) - h * .24); r.forma(_elip(hx, hy, w * .20, h * .18, 20), aceso('#ffffff'), .0085); r.forma(_elip(iu + ia * .36, iv - ib * .46, w * .09, h * .08, 16), aceso('#ffffff'), .0085)
    # linha da pálpebra, grossa, passando um pouco do olho
    q = lambda x: v + h * math.sqrt(max(0, 1 - ((x - u) / w) ** 2)); top = lambda x: min(q(x), corte(x)); X = [u + w * k for k in (-1.0, -.72, -.30, .15, .60, .92, 1.0)]; Y = [top(x) for x in X]
    e0, e1 = (X[0], max(Y[0], v - h * .1)), (X[-1], max(Y[-1], v - h * .1)); pts = [e0] + [(x, y) for x, y in zip(X[1:-1], Y[1:-1])] + [e1]
    fora = (u + lado * w * (1.26 if cilio else 1.12), (e1 if lado > 0 else e0)[1] + (.012 if cilio else -.006)); pts = pts + [fora] if lado > 0 else [fora] + pts; g = [.0035] + [.0085] * (len(pts) - 2) + [.0035]; r.fita(pts, g, T, .0095)
    if cilio: r.fita([(u + lado * w * .92, v + h * .30), (u + lado * w * 1.34, v + h * .62)], [.0070, .0012], T, .0095, n=10)
    r.fita([(u - w * .50, chao + h * .10 if baixo else v - h * .985), (u, v - h * 1.04 if not baixo else chao - .002), (u + w * .50, chao + h * .10 if baixo else v - h * .985)], [.0010, .0036, .0010], aceso(escuro(pele, (.58, .46, .52))), .0065, n=12)


def sobrancelha(r, u, v, lado, comp=.060, gr=.0125, sobe=.012, incl=0.0, mat=None):
    P = [(-1, -.2), (-.35, .75), (.35, .85), (1, -.25)]; r.fita([(u + x * comp, v + y * sobe + incl * lado * x * comp) for x, y in P], ([.45, 1, .95, .30] if lado > 0 else [.30, .95, 1, .45]).__class__(gr * k for k in (([.95, 1, .72, .25]) if lado > 0 else ([.25, .72, 1, .95]))), mat or tinta(), .0060)


def boca(r, tipo, v=-.158, u=0.0, e=1.0):
    T = tinta()
    if tipo == 'sorriso': r.fita([(u - .052 * e, v + .006), (u - .010 * e, v - .010), (u + .040 * e, v + .004), (u + .062 * e, v + .026)], [.0025, .0062, .0058, .0020], T); r.fita([(u + .056 * e, v + .034), (u + .070 * e, v + .020)], [.0015, .0036], T, n=8)
    elif tipo == 'reta': r.fita([(u - .040 * e, v), (u, v - .003), (u + .040 * e, v + .002)], [.0025, .0058, .0025], T)
    elif tipo == 'aberta':
        cima = [(u - .058 * e + .116 * e * i / 14, v + .012 - .010 * math.sin(math.pi * i / 14)) for i in range(15)]; baixo = [(u + .058 * e * math.cos(t), v + .012 - .068 * e * math.sin(t)) for t in (math.pi * i / 18 for i in range(1, 18))]
        r.forma(cima + baixo, tinta('#5c1530'), .0035); r.forma([(x, y - .001) for x, y in cima] + [(u + .050 * e - .100 * e * i / 8, v - .010) for i in range(9)], aceso('#ffffff'), .005); r.forma([(u + .034 * e * math.cos(t), v - .044 * e + .013 * math.sin(t)) for t in (2 * math.pi * i / 24 for i in range(24))], aceso('#ff6f7d'), .005)
        r.fita(cima[::2], [.0030] + [.0060] * 6 + [.0030], T, .006); r.fita([baixo[0]] + baixo[2:-2:3] + [baixo[-1]], [.0030, .0050, .0055, .0055, .0050, .0030][:len([baixo[0]] + baixo[2:-2:3] + [baixo[-1]])], T, .006)
    elif tipo == 'mastiga': r.fita([(u - .030 * e, v), (u - .008 * e, v - .009), (u + .012 * e, v - .002), (u + .030 * e, v - .008)], [.0025, .0056, .0056, .0025], T)
    elif tipo == 'o': r.forma(_elip(u, v - .012, .024 * e, .032 * e), tinta('#5c1530'), .0035); r.fita(_elip(u, v - .012, .024 * e, .032 * e, 16) + [(u + .024 * e, v - .012)], .0045, T, .005, n=40)


# ---------- corpo ----------
def corpo(n, pele, cfg, maoE, maoD, cotE, cotD, peE, peD, joE=None, joD=None, poseE='relax', poseD='relax', eixoE=None, eixoD=None, viraE=-14, viraD=14, pitchE=0, pitchD=0, inclina=0):
    """Corpo de adolescente: ~3 cabeças de altura. Mãos e pés em metros no espaço do boneco (chão z = 0)."""
    P = cel(pele); t = nada((0, 0, 0), (0, 0, 0), n)
    # pernas, meia e tênis
    for s, pe, jo, vi, pt in ((-1, peE, joE, viraE, pitchE), (1, peD, joD, viraD, pitchD)):
        pe = Vector(pe); q = Vector((s * .084, 0, .62)); j = Vector(jo) if jo else (q + pe) / 2 + Vector((s * .012, -.030, .03)); tz = pe + Vector((0, .032, .125)); calca = cel(cfg['calca'])
        if cfg.get('longa'): tubo([q, j, tz + Vector((0, .004, .012))], [.092, .080, .078], calca, TR, n, n=22)
        else:
            b = q.lerp(j, .92); tubo([j.lerp(q, .5), j, tz.lerp(j, .45), tz], [.052, .047, .046, .036], P, TR, n, n=22); b = b + Vector((s * .006, 0, 0)); tubo([q + Vector((s * .004, 0, 0)), q.lerp(b, .5), b], [.084, .088, .092], calca, TR, n, n=16, tampa=False)
            tubo([b + (q - b).normalized() * .020, b + (q - b).normalized() * .004], [.0925, .0930], cel(cfg.get('barra', claro(cfg['calca'], .25))), 0, n, n=4, tampa=False)
        if not cfg.get('longa'): tubo([tz - Vector((0, 0, .02)), tz + (j - tz).normalized() * .075], [.041, .043], cel(cfg.get('meia', '#ffffff')), TR, n, n=8)
        tenis(n, tuple(pe), vi, cfg.get('tenis', '#ffffff'), cfg.get('tenis2', '#e5383b'), pitch=pt)
    loft([(.565, .120, .092), (.600, .160, .112), (.680, .160, .116), (.720, .150, .108)], cel(cfg['calca']), TR, t)
    # tronco
    C = cel(cfg['camisa']); h = .655 if not cfg.get('curta') else .70
    loft([(h, .178, .128), (h + .03, .176, .127), (.78, .163, .118), (.90, .168, .118), (.99, .176, .116), (1.045, .164, .104), (1.085, .124, .086), (1.112, .080, .070), (1.120, .070, .066)], C, TR, t)
    tubo([(0, .006, 1.06), (0, .000, 1.20)], .058, P, TR * .8, t, n=6)
    tubo([(.080 * math.cos(R(a)), .076 * math.sin(R(a)) + .002, 1.114 - .018 * (math.sin(R(a)) < 0) * abs(math.sin(R(a)))) for a in range(0, 361, 24)], .0125, cel(cfg.get('gola', escuro(cfg['camisa']))), TR * .6, t, n=44, seg=10, tampa=False)
    # braços
    for s, m_, c_, po, ex in ((-1, maoE, cotE, poseE, eixoE), (1, maoD, cotD, poseD, eixoD)):
        o = Vector((s * .136, 0, 1.030)); m = Vector(m_); c = Vector(c_); d = (m - c).normalized(); c = c + ((o - c).normalized() + (m - c).normalized()) * .030; ca, cb = c.lerp(o, .26) - ((o - c).normalized() + (m - c).normalized()) * .004, c.lerp(m, .26) - ((o - c).normalized() + (m - c).normalized()) * .004
        if cfg.get('manga') == 'comprida': tubo([o - Vector((s * .02, 0, 0)), o.lerp(c, .5) + Vector((s * .006, 0, 0)), ca, c, cb, c.lerp(m, .86)], [.062, .061, .058, .057, .057, .053], C, TR, n, n=34); tubo([c.lerp(m, .80), c.lerp(m, .93)], [.051, .050], cel(escuro(cfg['camisa'], (.86, .84, .92))), TR * .8, n, n=6)
        else:
            tubo([o.lerp(c, .34), o.lerp(c, .6), ca, c, cb, c.lerp(m, .6), m], [.038, .040, .039, .038, .038, .037, .031], P, TR, n, n=36); f = o.lerp(c, .62); tubo([o - Vector((s * .045, 0, -.008)), o.lerp(f, .45) + Vector((s * .004, 0, .002)), f], [.050, .063, .073], C, TR, n, n=14, tampa=False)
            if cfg.get('punho'): e = (o - f).normalized(); tubo([f + e * .016, f + e * .002], [.0735, .0745], cel(cfg['punho']), 0, n, n=4, tampa=False)
        if po == 'nada': continue
        if po == 'bolso':          # mão dentro do bolso: o pano cobre a mão, com a boca do bolso desenhada
            tubo([(s * .098, -.124, .640), (s * .136, -.106, .628), (s * .172, -.060, .640)], .0056, tinta(), 0, n, n=14, seg=8); continue
        cima, fr = ex or (d, (0, -1, 0)); mao(n, tuple(m), cima, fr, P if not cfg.get('luva') else cel(cfg['luva']), lado=-s if fr[1] < 0 else s, pose=po, e=1.12)
    return t


def contorno_fio(pts, r, mat, pai, fecha=True):
    """Traço que segue uma linha quebrada sem torcer nos cantos."""
    cu = bpy.data.curves.new('fio', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.materials.append(mat); s = cu.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = fecha
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    o = bpy.data.objects.new('fio', cu); bpy.context.scene.collection.objects.link(o); o.parent = pai; return o


def cabeca(n, z, pele, giro=(0, 0, 0), y=-.012):
    c = nada((0, y, z), giro, n); o = funde([('ovo', (0, .020, .040), (.262, .258, .250)), ('ovo', (0, -.030, -.075), (.226, .205, .175)), ('ovo', (0, -.050, -.150), (.130, .130, .100))], cel(pele, escuro(pele, (.76, .60, .66)), -.06, False), TR, .013, 14, c, nome='cabeca')
    return c, o


def orelhas(c, pele, y=.015, z=-.040):
    for s in (-1, 1):
        ovo((s * .262, y, z), (.036, .030, .056), cel(pele, escuro(pele, (.76, .60, .66))), TR * .9, c, (0, s * 12, 0), seg=24); tubo([(s * .272, y - .030, z + .026), (s * .286, y - .028, z + .004), (s * .270, y - .031, z - .018)], .0042, tinta(escuro(pele, (.52, .40, .46))), 0, c, n=10, seg=6)


def nariz(r, pele, v=-.078): r.fita([(-.006, v + .020), (.013, v - .002), (.004, v - .012), (-.010, v - .010)], [.0008, .0040, .0044, .0008], tinta(escuro(pele, (.50, .36, .42))), .005)


def corado(r, hexa, v=-.112, u=.150):
    for s in (-1, 1):
        for k in range(3): r.fita([(s * u + (k - 1) * .017 - .005, v - .012), (s * u + (k - 1) * .017 + .005, v + .012)], [.0014, .0034, .0014][:2], aceso(hexa), .0045, n=6)


def quadro(saida, W=1280, H=720, amostras=10):
    foto(saida, W, H, amostras); return saida
