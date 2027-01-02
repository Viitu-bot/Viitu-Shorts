"""Motor de animação do traço seco (teste "E se", pastel). O boneco é remodelado a cada pose (como troca de peça em stop motion),
o tempo para com uma onda azul que sai de quem mordeu, e só quem mastiga guarda a cor. Cenas: pastel_cenas.py · filmagem: filmar_seco.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seco as sc, pastel_elenco as pe, cel as C, menino as m
from seco import *  # noqa: F401,F403
from cel import _elip
from traco import _fim, _tom, _m, zerar as _zera
from massinha import cor
from pastel_plano import DUR

sc.tipo('careca'); PELE_B = sc.TONS['pb'][0]; FPS = 12; cel0 = sc._cel0      # cel0 = cor exata (sem a paleta escura da feira)


# ---------- tempo ----------
def lin(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a) if b > a else float(t >= a)))
def suave(t, a, b): x = lin(t, a, b); return x * x * (3 - 2 * x)
def chega(t, a, b): x = lin(t, a, b); return 1 - (1 - x) ** 3                      # sai rápido e assenta
def mola(t, a, b, k=.18): x = lin(t, a, b); return 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3 + k * math.sin(math.pi * x) * (1 - x) * 2.2      # passa um pouco e volta
def mix(a, b, f): return a + (b - a) * f if isinstance(a, (int, float)) else tuple(p + (q - p) * f for p, q in zip(a, b))
def passo(t, n=2): return math.floor(t * FPS / n + 1e-6) * n / FPS                                    # segura a pose por n desenhos
def treme(t, amp, semente=0): rd = random.Random(int(t * FPS + 1e-6) * 7 + semente); return rd.uniform(-amp, amp)


# ---------- rosto: mais caras, no mesmo traço ----------
HUM = {'seco': dict(p=.44, i=.06, s=(.040, .040), a=(.05, .05), b='reta', m=(.004, -.004)), 'desconfia': dict(p=.46, i=.10, s=(.034, .066), a=(.12, .02), b='reta', m=(.026, -.006)),
       'mastiga': dict(p=.44, i=.02, s=(.040, .056), a=(.02, .06), b='mastiga', m=(.018, -.006)), 'mastiga2': dict(p=.46, i=.02, s=(.036, .052), a=(.02, .06), b='mastiga2', m=(.018, -.006)),
       'susto': dict(p=0, i=0, s=(.075, .075), a=(-.16, -.16), b='o', m=(0, 0)), 'grito': dict(p=0, i=0, s=(.078, .078), a=(-.20, -.20), b='aberta', m=(0, 0)), 'normal': dict(p=.20, i=0, s=(.040, .040), a=(-.06, -.06), b='sorriso', m=(0, 0)),
       'bocao': dict(p=.40, i=.02, s=(.062, .062), a=(-.05, -.05), b='bocao', m=(.0, -.016)), 'engole': dict(p=.62, i=0, s=(.046, .046), a=(-.06, -.06), b='reta', m=(0, -.02)), 'sorri': dict(p=.40, i=.06, s=(.034, .070), a=(.10, -.04), b='canto', m=(.022, -.002)),
       'triste': dict(p=.26, i=-.16, s=(.052, .052), a=(-.30, -.30), b='triste', m=(0, -.014), r=.034), 'dorme': dict(p=1, i=0, s=(.030, .030), a=(-.04, -.04), b='mastiga', m=(0, 0)), 'feliz': dict(p=-1, i=0, s=(.070, .070), a=(-.10, -.10), b='aberta', m=(0, 0)),
       'feliz_cheio': dict(p=-1, i=0, s=(.062, .062), a=(-.10, -.10), b='mastiga2', m=(0, 0)), 'guloso': dict(p=0, i=0, s=(.085, .085), a=(-.12, -.12), b='lingua', m=(0, -.004), r=.050, e=1.16), 'tonto': dict(p=0, i=0, s=(.080, .050), a=(-.24, .16), b='ondinha', m=(0, 0), espiral=1),
       'amarelo': dict(p=.10, i=0, s=(.070, .070), a=(-.22, -.22), b='dentes', m=(0, .006), r=.026), 'raiva': dict(p=.24, i=.26, s=(.010, .010), a=(.36, .36), b='aberta', m=(0, -.006), r=.026), 'bravo': dict(p=.30, i=.20, s=(.012, .012), a=(.30, .30), b='reta', m=(0, -.004), r=.028),
       'fala': dict(p=.20, i=.04, s=(.048, .048), a=(.06, .06), b='fala', m=(0, 0)), 'fala2': dict(p=.20, i=.04, s=(.052, .052), a=(.06, .06), b='reta', m=(0, 0)), 'chuta': dict(p=.22, i=.22, s=(.012, .012), a=(.30, .30), b='dentes', m=(0, 0), r=.028),
       'aperta': dict(p=1, i=0, s=(.012, .012), a=(.20, .20), b='ondinha', m=(0, 0)), 'emocao': dict(p=.10, i=-.10, s=(.066, .066), a=(-.28, -.28), b='sorriso', m=(0, .002), r=.044)}


def _boca(r, b, y, e=1.0):
    T = tinta(); D = tinta('#4a1428')
    if b == 'reta': sc._barra(r, .004, y, .030, .0042, -.02, T, .005)
    elif b == 'mastiga': r.fita([(-.034, y + .004), (-.010, y - .007), (.014, y + .001), (.036, y - .006)], .0044, T)
    elif b == 'mastiga2': r.fita([(-.028, y - .008), (-.006, y + .004), (.016, y - .007), (.032, y + .004)], .0044, T); r.fita([(.066, y + .030), (.092, y + .004), (.078, y - .026)], [.0016, .0040, .0016], T)
    elif b == 'ondinha': r.fita([(-.050, y), (-.030, y + .012), (-.010, y - .010), (.012, y + .010), (.032, y - .010), (.052, y + .004)], .0044, T)
    elif b == 'canto': r.fita([(-.026, y - .004), (.012, y - .006), (.044, y + .012)], [.0030, .0046, .0030], T); r.fita([(.040, y + .022), (.053, y + .006)], [.0014, .0030], T, n=8)
    elif b == 'triste': r.fita([(-.040, y - .014), (0, y + .008), (.040, y - .014)], [.0028, .0050, .0028], T)
    elif b == 'fala': P = _elip(.004, y - .006, .030, .020, 24); r.forma(P, D, .0035); r.fita(P + [P[0]], .0042, T, .005, n=40)
    elif b == 'lingua': r.fita([(-.050, y + .012), (0, y - .010), (.050, y + .012)], [.0028, .0052, .0028], T); P = [(.008 + .020 * math.cos(q), y - .008 + .034 * math.sin(q)) for q in (-math.pi * i / 12 for i in range(13))]; r.forma(P, aceso('#e8697a'), .0036); r.fita(P, .0036, T, .005, n=26)
    elif b == 'dentes':
        P = [(-.056 + .112 * i / 10, y + .016 - .006 * math.sin(math.pi * i / 10)) for i in range(11)] + [(.056 * math.cos(q), y + .014 - .036 * math.sin(q)) for q in (math.pi * i / 12 for i in range(1, 12))]
        r.forma(P, aceso('#ffffff'), .0036); r.fita(P + [P[0]], .0042, T, .006, n=56); r.fita([(-.048, y - .004), (0, y - .010), (.048, y - .004)], .0024, T, .006, n=12)
        for x in (-.026, 0, .026): r.fita([(x, y + .010), (x, y - .018)], .0020, T, .006, n=4)
    elif b == 'bocao':      # mordida: boca grande com dente em cima e língua
        P = _elip(.0, y - .012, .072 * e, .058 * e, 40); r.forma(P, D, .0035); r.forma([(x, max(z, y + .012)) for x, z in _elip(0, y - .012, .064 * e, .053 * e, 40)], aceso('#ffffff'), .005); r.forma([(x, min(z, y - .038)) for x, z in _elip(0, y - .012, .058 * e, .050 * e, 40)], aceso('#d9566a'), .005); r.fita(P + [P[0]], .0050, T, .0062, n=60)
    else: boca(r, b, v=y - .004, e=.95 if b != 'o' else 1.15)


def cara(r, humor, iris=IRIS_, pelo='#4a1f12', du=.098, v=-.036, olha=(0, 0)):
    q0 = {}
    if isinstance(humor, tuple): humor, q0 = humor
    K = {**HUM[humor], **q0}; T = tinta(); e = K.get('e', 1); w, h = .070 * e, .072 * e; du = du * (1 + (e - 1) * .55)
    for q, s in enumerate((-1, 1)):
        u = s * du
        if K['p'] >= 1: r.fita([(u - w * .95, v - .004), (u, v - .030), (u + w * .95, v - .004)], [.0050, .0080, .0050], T, .0078)
        elif K['p'] < 0: r.fita([(u - w * .85, v - .022), (u, v + .030), (u + w * .85, v - .022)], [.0060, .0092, .0060], T, .0078)
        elif K.get('espiral'):
            r.forma(_elip(u, v, w + .0085, h + .0085, 56), T, .0024); r.forma(_elip(u, v, w, h, 56), aceso(sc.CREME), .0038); g = K.get('gira', 0)
            r.fita([(u + s * (.004 + .054 * i / 26) * math.cos(g + i * .62), v + (.004 + .054 * i / 26) * math.sin(g + i * .62)) for i in range(27)], .0042, T, .006, n=110)
        else: sc.olho_seco(r, u, v, s, w, h, palp=K['p'], incl=K['i'], mira=(K['m'][0] + olha[0], K['m'][1] + olha[1]), iris=iris, raio=K.get('r', .036 if K['p'] else .024))
        sc._barra(r, s * (du + .004), v + h * (1 - 2 * max(0, min(.5, K['p']))) + K['s'][q], .058, .0125, -s * K['a'][q] * -1, tinta(pelo))
    if K.get('lagrima'):
        for s in (-1, 1): r.forma(_elip(s * du - s * .010, v - h * .86, .034, .012, 24), aceso('#bfe9ff'), .0068)
    if K.get('lagrima', 0) >= 2:      # choro de desenho: dois rios pela bochecha (o valor depois do 2 balança)
        g = K['lagrima'] * 2 * math.pi
        for s in (-1, 1):
            X = [s * (du + .004) + .006 * math.sin(g + i * 1.1) for i in range(9)]; Z = [v - h * .74 - .150 * i / 8 for i in range(9)]; L_ = [.013 + .008 * (i / 8) ** .7 for i in range(9)]
            P = [(x - l, z) for x, z, l in zip(X, Z, L_)] + [(X[-1] + L_[-1] * math.cos(q), Z[-1] - L_[-1] * .9 * math.sin(q)) for q in (math.pi * (1 - i / 8) for i in range(1, 8))] + [(x + l, z) for x, z, l in reversed(list(zip(X, Z, L_)))]
            r.forma(P, aceso('#7fd0f5'), .0074); r.fita(P + [P[0]], .0030, T, .0082, n=50)
    _boca(r, K['b'], v - .122, K.get('eb', 1.0))


sc.cara = cara
pe._expr = lambda r, humor, pele, iris, sob, *a, **k: cara(r, humor, '#5a3a28', escuro(sob, (.6, .55, .6)))      # o povo usa as mesmas caras
OLHO_HEROI = sc.IRIS_


# ---------- juntas ----------
def br(s, mao, polo=None, ombro=(.158, 0, 1.012), L=(.215, .235)):
    """Cotovelo para a mão chegar em `mao`. s = -1 braço da esquerda da tela, +1 da direita."""
    o = Vector((s * ombro[0], ombro[1], ombro[2])); q = Vector(mao); d = q - o; D = d.length; u = d.normalized(); a, b = L
    if D > (a + b) * .985: return tuple(o + d * (a / (a + b)))
    x = (a * a - b * b + D * D) / (2 * D); h = math.sqrt(max(0, a * a - x * x)); p = Vector(polo or (s * .7, .45, -.6)); p = (p - u * p.dot(u)).normalized(); return tuple(o + u * x + p * h)


def pn(s, pe_, polo=(0, -1, .12), quadril=(.086, 0, .600), L=(.222, .218), tz=(0, .034, .185)):
    q = Vector((s * quadril[0], quadril[1], quadril[2])); t = Vector(pe_) + Vector(tz); d = t - q; D = d.length; u = d.normalized(); a, b = L
    if D > (a + b) * .985: return tuple(q + d * (a / (a + b)))
    x = (a * a - b * b + D * D) / (2 * D); h = math.sqrt(max(0, a * a - x * x)); p = Vector(polo); p = (p - u * p.dot(u)).normalized(); return tuple(q + u * x + p * h)


def membros(maoE=None, maoD=None, peE=None, peD=None, poloE=None, poloD=None, **k):
    """Completa cotovelo e joelho sozinho."""
    if maoE: k['maoE'] = tuple(maoE); k.setdefault('cotE', br(-1, maoE, poloE))
    if maoD: k['maoD'] = tuple(maoD); k.setdefault('cotD', br(1, maoD, poloD))
    if peE: k['peE'] = tuple(peE); k.setdefault('joE', pn(-1, peE))
    if peD: k['peD'] = tuple(peD); k.setdefault('joD', pn(1, peD))
    return k


BOLSO_E = dict(maoE=(-.128, -.040, .570), cotE=(-.290, .060, .810), poseE='bolso'); BOLSO_D = dict(maoD=(.128, -.040, .570), cotD=(.290, .060, .810), poseD='bolso')


def anda(f, bracos=True, passada=.17, alto=.085):
    """Passo de caminhada; f = fase em voltas. Devolve pés, mãos e o sobe-e-desce do corpo."""
    k = {}; pit = {}
    for s, n, d in ((-1, 'E', 0), (1, 'D', .5)):
        a = 2 * math.pi * (f + d); y = -passada * math.cos(a); z = alto * max(0, math.sin(a)); k['pe' + n] = (s * .085, y, z); k['pitch' + n] = 22 * max(0, math.sin(a)) * (1 if math.cos(a) < .2 else -.6)
        if bracos: k['mao' + n] = (s * .225, passada * .95 * math.cos(a) - .03, .66 + .035 * abs(math.cos(a)))
    k = membros(**k); return k, .018 * abs(math.sin(2 * math.pi * f)) - .010


# ---------- pastel em 6 fases ----------
def pastel6(pai, loc, rot=(0, 0, 0), e=1.0, fase=0, papel=True, dedos=None, ponta=True, estica=1.0):
    """fase 0 inteiro · 1 uma mordida no canto · 2, 3, 4 cada vez menor · 5 só papel. ponta=False: falta o cantinho de cima, à direita."""
    n = nada(loc, rot, pai, e); M = cel0('#f6b84a', '#cf7a22', .10); w, h = .118, .170; K = tinta('#a85a18'); topo = {0: h, 1: h, 2: .078, 3: -.004, 4: -.074, 5: -h}[fase]
    def canto(cx, cy, a0, r=.022): return [(cx + r * math.cos(R(a0 + q)), cy + r * math.sin(R(a0 + q))) for q in range(0, 91, 18)]
    if fase < 5:
        P = canto(w - .022, -h + .022, -90)
        if fase <= 1: P += canto(w - .022, h - .022, 0) if ponta else [(w, h - .082), (w - .020, h - .066), (w - .026, h - .046), (w - .050, h - .040), (w - .058, h - .016), (w - .080, h - .010), (w - .086, h)]
        else: P += [(w, topo + .022)]
        if fase == 1:
            for cx, cy, r_, a0, a1 in ((.022 if ponta else .008, h + .004, .052 if ponta else .038, 10, -136), (-.074, h - .040, .056, -14, -171)): P += [(cx + r_ * math.cos(R(q)), cy + r_ * math.sin(R(q))) for q in range(a0, a1, -18)]
        elif fase >= 2:
            for cx, dz in ((.066, .010), (-.004, .0), (-.076, .012)): P += [(cx + .046 * math.cos(R(q)), topo + dz + .030 - .036 * math.sin(R(-q)) * 1.0) for q in range(-18, -163, -18)]
            P += [(-w, topo + .030)]
        P = [p for p in P if p[1] <= h + .001 and p[0] >= -w - .001]
        if fase == 0: P += canto(-w + .022, h - .022, 90)
        P += canto(-w + .022, -h + .022, 180); chapa(P, .030, M, 0, n, (0, -.015, 0), canto=0); contorno_fio([(x, -.010, z) for x, z in P], .0066, tinta(), n)
        zc = min(-.030, topo - .10); funde([('ovo', (.006, 0, zc), (.080, .044, max(.045, min(.110, zc + h))))] + ([('ovo', (.030, 0, .060 if fase == 1 else .050), (.052, .036, .060))] if fase <= 1 else []), M, TR * .5, .008, 5, n); B = cel0('#ffd27a', '#e39a3a')
        for x, z, r_ in ((.030, -.080, .016), (-.024, -.030, .013), (.044, .020, .012), (-.030, -.105, .011), (.012, .052, .010)):
            if z < topo - .045: ovo((x, -.040, z), (r_, .010, r_ * .9), B, 0, n, seg=20)
        for i in range(9):
            z = -.140 + i * .034
            if z < topo - (.02 if ponta or fase > 1 else .10): tubo([(w - .004, -.018, z), (w - .024, -.019, z)], .0030, K, 0, n, n=3, seg=6)
        for i in range(6): x = -.086 + i * .035; tubo([(x, -.018, -h + .004), (x, -.019, -h + .024)], .0030, K, 0, n, n=3, seg=6)
        q = cel0('#fff0a6', '#e8c65a')
        if fase == 1: funde([('cap', (-.090, 0, .068), (.030, 0, .110), .018, .020), ('ovo', (-.050, -.004, .078), (.034, .022, .022)), ('cap', (-.082, -.004, .062), (-.086, -.006, .062 - .042 * estica), .012, .009)], q, TR * .5, .006, 3, n)
        elif fase >= 2: funde([('cap', (-.088, -.002, topo - .004), (.082, -.002, topo - .006), .015, .016), ('cap', (-.050, -.006, topo - .012), (-.052, -.012, topo - .012 - .036 * estica), .012, .009), ('cap', (.040, -.006, topo - .012), (.041, -.010, topo - .030), .011, .009)], q, TR * .5, .006, 3, n)
    if papel:
        T_ = [(-w - .012, -h - .014), (w + .014, -h - .014), (w + .020, -.030), (.040, -.062), (-.030, -.034), (-w - .016, -.066)]
        if fase == 5: T_ = [(-w - .006, -h - .014), (w + .008, -h - .014), (w + .024, -.020), (.070, .012), (.030, -.030), (-.024, .004), (-.070, -.036), (-w - .020, -.004)]
        elif fase == 4: T_ = [(-w - .012, -h - .014), (w + .014, -h - .014), (w + .018, -.112), (.040, -.128), (-.030, -.112), (-w - .016, -.126)]
        chapa(T_, .046 if fase < 5 else .026, cel0('#ffffff', '#cfc6dc'), TR * .8, n, (0, -.026, 0), canto=.004)
        if fase == 5: [ovo((x, -.032, z), (r_, .003, r_ * .8), aceso('#f1dcae'), 0, n, seg=20) for x, z, r_ in ((-.040, -.090, .030), (.046, -.120, .022), (.020, -.060, .015))]      # manchas de óleo no papel
    if dedos:
        D = cel0(dedos); funde([('ovo', (w + .022, .034, -.082), (.050, .040, .066)), ('cap', (w + .020, .040, -.110), (w + .036, .046, -.155), .036, .034)], D, TR * .8, .008, 5, n)
        for i in range(4): z = -.030 - i * .0305; L = (.052, .062, .060, .046)[i]; tubo([(w + .040, .010, z + .004), (w + .030, -.044, z + .002), (w - .012, -.062, z), (w - L, -.060, z - .004)], [.0165, .0170, .0165, .0150], D, TR * .75, n, n=14, seg=14)
    return n


def pontinha(pai, loc, rot=(0, 0, 0), e=1.0, meia=0):
    """O cantinho do pastel. meia = -1 ou 1: só metade dele."""
    n = nada(loc, rot, pai, e); M = cel0('#f6b84a', '#cf7a22', .10); P = [(.050, -.046), (.050, .034), (.042, .048), (.028, .050), (-.044, .050), (-.038, .030), (-.016, .026), (-.012, .004), (.012, -.002), (.018, -.026), (.034, -.030)]
    if meia: P = [(x, z) for x, z in P if (x - z) * meia >= -.004] + ([(-.004, .010)] if meia < 0 else [])
    chapa(P, .030, M, 0, n, (0, -.015, 0), canto=0); contorno_fio([(x, -.010, z) for x, z in P], .0058, tinta(), n); ovo((.018, -.016, .022), (.018, .014, .016), cel0('#ffd27a', '#e39a3a'), 0, n, seg=20)
    funde([('cap', (-.030, -.006, .036), (.026, -.006, -.018), .011, .012), ('cap', (.002, -.010, .006), (-.002, -.014, -.026), .010, .007)] if not meia else [('ovo', (.012 * meia, -.006, .006), (.022, .012, .016))], cel0('#fff0a6', '#e8c65a'), TR * .45, .005, 3, n)
    return n


# mão direita da tela segurando o pastel
def seg(mao=(.262, -.322, .985), gira=-18, e=.95, fase=1, ponta=True, **q):
    """Braço que segura + pastel na mão (vai em `com`)."""
    x, y, z = mao; return dict(maoD=tuple(mao), poseD='nada', pastel=dict(loc=(x - .177, y - .043, z + .095), rot=(0, gira, 0), e=e, fase=fase, ponta=ponta, **q))


# ---------- ator ----------
_id = [0]


def _arr(v): return round(v, 3) if isinstance(v, float) else tuple(_arr(x) for x in v) if isinstance(v, (tuple, list, Vector)) else {a: _arr(b) for a, b in v.items()} if isinstance(v, dict) else v


_mm = {}      # materiais do mundo que já azulam, divididos entre os atores do mundo


class Ator:
    def __init__(s, faz, mundo_=False, **base): s.mundo = mundo_; s.faz = faz; s.base = base; s.guarda = {}; s.no = nada((0, 0, 0), nome='ator'); s.atual = None

    def pose(s, loc=(0, 0, 0), vira=0, giro=(0, 0, 0), tomba=(0, 0, 0), esc=(1, 1, 1), some=False, **k):
        """loc/vira/tomba/esc mexem o boneco pronto; o resto (mãos, pés, humor, mira) modela uma pose nova."""
        k = _arr({**s.base, **k}); ch = repr(sorted(k.items(), key=lambda x: x[0])); s.no.location = loc; s.no.rotation_euler = [R(tomba[0]), R(tomba[1]), R(tomba[2] + vira)]; s.no.scale = esc if isinstance(esc, (tuple, list)) else (esc,) * 3
        if ch not in s.guarda:
            if s.mundo: velho = dict(_m); _m.clear(); _m.update({a: b for a, b in _mm.items()})
            k = dict(k); past = k.pop('pastel', None); com = k.pop('com', None); n = s.faz(**membros(**k)); n.parent = s.no; cab = _cab(n)
            if past: pastel6(n, dedos=PELE_B, **past)
            if com: com(n, cab)
            if s.mundo: _azula([b for a, b in _m.items() if a not in _mm]); _mm.update(_m); _m.clear(); _m.update(velho)
            _id[0] += 1; L = [o for o in n.children_recursive if o.type in ('MESH', 'CURVE')]
            for o in L: o['q'] = _id[0]
            s.guarda[ch] = (n, cab, L)
            if len(s.guarda) > 26:
                v = next(x for x in s.guarda if x != s.atual and x != ch); n0, _, L0 = s.guarda.pop(v)
                for o in [n0] + list(n0.children_recursive): d = o.data; bpy.data.objects.remove(o); (d and d.users == 0) and (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.curves).remove(d)
        for q, (n, cab, L) in s.guarda.items():
            v = q != ch or some
            for o in L: o.hide_render = v
        n, cab, L = s.guarda[ch]; cab.rotation_euler = [R(a) for a in giro]; s.atual = ch; return n, cab


def _cab(n): return next(c for c in n.children if c.type == 'EMPTY' and c.location.z > 1.2 and abs(c.location.x) < .001 and abs(c.location.y + .012) < .002)
def heroi_(**k): return heroi(**k)
def beto_(**k): return beto(**k)


def gente(cfg, cab, tipo_='curto', chapeu=None):
    def f(humor='normal', **k):
        n = pe.povo((0, 0, 0), 0, cfg, PELE_B, cab, tipo_, humor, **k)
        if chapeu: chapeu(n, _cab(n))
        return n
    return f


# ---------- o tempo para (onda azul) ----------
FORCA = .86


def _grupo():
    g = bpy.data.node_groups.get('CLIMA')
    if g: return g
    g = bpy.data.node_groups.new('CLIMA', 'ShaderNodeTree'); g.interface.new_socket('Cor', in_out='INPUT', socket_type='NodeSocketColor'); g.interface.new_socket('Cor', in_out='OUTPUT', socket_type='NodeSocketColor'); n, l = g.nodes, g.links
    i, o = n.new('NodeGroupInput'), n.new('NodeGroupOutput'); ge = n.new('ShaderNodeNewGeometry')
    def M(op, a, b, c=None, clamp=False):
        x = n.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
        for q, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[q].default_value = v
            else: l.new(v, x.inputs[q])
        return x.outputs[0]
    V = {}
    for q in ('dentro', 'fora', 'forca'): v = n.new('ShaderNodeValue'); v.name = q; v.outputs[0].default_value = 0; V[q] = v.outputs[0]
    ce = n.new('ShaderNodeCombineXYZ'); ce.name = 'centro'; di = n.new('ShaderNodeVectorMath'); di.operation = 'DISTANCE'; l.new(ge.outputs['Position'], di.inputs[0]); l.new(ce.outputs[0], di.inputs[1]); d = di.outputs['Value']
    f = M('MULTIPLY', M('MULTIPLY', M('LESS_THAN', d, V['fora']), M('GREATER_THAN', d, V['dentro'])), V['forca'])
    g1 = n.new('ShaderNodeGamma'); g1.inputs[1].default_value = 1 / 2.2; l.new(i.outputs[0], g1.inputs[0]); do = n.new('ShaderNodeVectorMath'); do.operation = 'DOT_PRODUCT'; do.inputs[1].default_value = (.30, .59, .11); l.new(g1.outputs[0], do.inputs[0])
    ma = n.new('ShaderNodeVectorMath'); ma.operation = 'MULTIPLY_ADD'; cx = n.new('ShaderNodeCombineXYZ'); [l.new(do.outputs['Value'], cx.inputs[q]) for q in range(3)]; l.new(cx.outputs[0], ma.inputs[0]); ma.inputs[1].default_value = (.50, .48, .34); ma.inputs[2].default_value = (.22, .40, .62)
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(f, mx.inputs[0]); l.new(g1.outputs[0], mx.inputs[6]); l.new(ma.outputs[0], mx.inputs[7]); g2 = n.new('ShaderNodeGamma'); g2.inputs[1].default_value = 2.2; l.new(mx.outputs[2], g2.inputs[0])
    # friso claro na borda da onda
    an = M('MULTIPLY', M('MAXIMUM', M('LESS_THAN', M('ABSOLUTE', M('SUBTRACT', d, V['fora']), 0), M('MULTIPLY', V['fora'], .035)), M('MULTIPLY', M('LESS_THAN', M('ABSOLUTE', M('SUBTRACT', d, V['dentro']), 0), M('MULTIPLY', V['dentro'], .035)), M('GREATER_THAN', V['dentro'], .01))), M('GREATER_THAN', V['forca'], .01))
    m2 = n.new('ShaderNodeMix'); m2.data_type = 'RGBA'; l.new(an, m2.inputs[0]); l.new(g2.outputs[0], m2.inputs[6]); m2.inputs[7].default_value = (1, 1, 1, 1); l.new(m2.outputs[2], o.inputs[0]); return g


def mundo():
    """Tudo o que foi modelado até aqui vira "mundo": azula quando o tempo para. O que vier depois guarda a cor."""
    _azula(list(_m.values())); _m.clear()


def _azula(L):
    g = _grupo()
    for mt in L:
        if mt.get('mundo') or not mt.use_nodes or mt.name.startswith('nanquim'): continue
        mt['mundo'] = 1; n, l = mt.node_tree.nodes, mt.node_tree.links
        for em in [x for x in n if x.type == 'EMISSION']:
            c = n.new('ShaderNodeGroup'); c.node_tree = g; s = em.inputs[0]
            if s.is_linked: l.new(s.links[0].from_socket, c.inputs[0])
            else: c.inputs[0].default_value = s.default_value
            l.new(c.outputs[0], s)


def frio(fora=0.0, dentro=0.0, centro=(0, -1.3, 1.3), forca=FORCA):
    """fora = raio até onde o azul chegou; dentro = raio até onde a cor já voltou."""
    n = _grupo().nodes; n['fora'].outputs[0].default_value = fora; n['dentro'].outputs[0].default_value = dentro; n['forca'].outputs[0].default_value = forca if fora > 0 else 0; c = n['centro']
    for q in range(3): c.inputs[q].default_value = centro[q]


def limpa_cena(): _mm.clear(); zerar(); C.PROJ[0] = True; C.ALC[0] = 1.6; CLIMA['frio'] = 0


def onda(t, a, d=.42): x = lin(t, a, a + d); return 0 if t < a else .25 + 28 * x ** 2.6 if x < 1 else 99      # raio da onda depois da mordida


# ---------- câmera e cenas ----------
def filma(loc, alvo, lente): return camera(loc, alvo, lente)


def ceu_placa(c1, c2=None, y=16.0):
    """Céu num painel (o fundo do mundo não azula sozinho)."""
    caixa((0, y, 6), (60, .1, 40), aceso(c1), 0, 0)
    if c2: caixa((0, y - .1, -4.2), (60, .1, 14), aceso(c2), 0, 0)
    ceu(_tom(c1), _tom(c1), 1.0)


CENAS = {}
def cena(nome, zoom=(1.0, 1.04)):
    def d(f): CENAS[nome] = (f, DUR[nome], zoom); return f
    return d
