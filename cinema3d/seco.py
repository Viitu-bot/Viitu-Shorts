"""Traço seco (referência do dono 31/12: canal O Cara Mais Inteligente do Mundo). Copiamos a LINGUAGEM, nunca o personagem deles:
olho meia-lua com pálpebra reta, sobrancelha em barra, boca de um risco, cabelo em facetas, sombra dura e fria, cena em pé e cheia; herói calmo × todo mundo de olho arregalado.
O menino continua o nosso: cabelo cacheado castanho-ruivo, olho verde, camisa preta aberta, regata branca, short preto e cano alto preto.
Uso: <python do blender> cinema3d/seco.py <cena> <saida.png> [largura] [amostras] · cenas: corpo rosto q1 q2 q3"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cel as C, menino as m, pastel_elenco as pe
from menino import *  # noqa: F401,F403
from cel import _elip
from traco import _fim, _tom, CLIMA

C.SOMBRA[0] = (.56, .46, .66); C.ALC[0] = 2.3
PELE, SOMB = '#dba066', '#9c5f56'
PELO = ['#a14a22', '#5f2620', '#7d3620']; TIPO = ['moreno']      # moreno · pb (preto e branco, só o olho tem cor) · careca (cabeça lisa, como o herói do TOI)
TONS = {'moreno': (PELE, SOMB, PELO[:]), 'pb': ('#fdf4e4', '#b7a9c4', ['#34333f', '#1f1e29', '#2a2933']), 'careca': ('#fdf4e4', '#b7a9c4', ['#34333f', '#1f1e29', '#2a2933'])}


def tipo(q):
    global PELE, SOMB
    TIPO[0] = q; PELE, SOMB, PELO[:] = TONS[q][0], TONS[q][1], TONS[q][2]
CREME, IRIS_ = '#fbf0dc', '#3fa35a'


def _barra(r, u, v, comp, gr, ang, mat, so=.006):
    c, s = math.cos(ang), math.sin(ang); P = [(-comp + 2 * comp * i / 10, gr) for i in range(11)] + [(comp - 2 * comp * i / 10, -gr) for i in range(11)]
    r.forma([(u + x * c - y * s, v + x * s + y * c) for x, y in P], mat, so, 3)


def olho_seco(r, u, v, lado, w=.070, h=.072, palp=.42, incl=.0, mira=(0, 0), iris=IRIS_, raio=.036, g=.0085):
    corte = lambda x: v + h * (1 - 2 * palp) + incl * lado * (x - u); cl = lambda P, f=0: [(x, min(y, corte(x) + f)) for x, y in P]; T = tinta()
    r.forma(cl(_elip(u, v, w + g, h + g, 56), g), T, .0024); r.forma(cl(_elip(u, v, w, h, 56)), aceso(CREME), .0038)
    iu, iv = u + mira[0], v + mira[1]; r.forma(cl(_elip(iu, iv, raio, raio, 32)), aceso(iris), .0052); r.forma(cl(_elip(iu, iv, raio * .52, raio * .52, 28)), T, .0064)
    if palp > .12: x0, x1 = u - w * 1.10, u + w * 1.10; _barra(r, u, corte(u) + g * .4, w * 1.13, g * .75, math.atan(incl * lado), T, .0078)


def cara(r, humor, iris=IRIS_, pelo='#4a1f12', du=.098, v=-.036, olha=(0, 0)):
    K = {'seco': dict(p=.44, i=.06, s=(.040, .040), a=(.05, .05), b='reta', m=(.004, -.004)), 'desconfia': dict(p=.46, i=.10, s=(.034, .066), a=(.12, .02), b='reta', m=(.026, -.006)), 'mastiga': dict(p=.44, i=.02, s=(.040, .056), a=(.02, .06), b='mastiga', m=(.018, -.006)),
         'susto': dict(p=0, i=0, s=(.075, .075), a=(-.16, -.16), b='o', m=(0, 0)), 'grito': dict(p=0, i=0, s=(.078, .078), a=(-.20, -.20), b='aberta', m=(0, 0)), 'normal': dict(p=.20, i=0, s=(.040, .040), a=(-.06, -.06), b='sorriso', m=(0, 0))}[humor]
    for q, s in enumerate((-1, 1)):
        olho_seco(r, s * du, v, s, palp=K['p'], incl=K['i'], mira=(K['m'][0] + olha[0], K['m'][1] + olha[1]), iris=iris, raio=.036 if K['p'] else .024)
        _barra(r, s * (du + .004), v + .072 * (1 - 2 * K['p']) + K['s'][q], .058, .0125, s * -K['a'][q] * -1, tinta(pelo))
    b = K['b']; y = v - .122
    if b == 'reta': _barra(r, .004, y, .030, .0042, -.02, tinta(), .005)
    elif b == 'mastiga': r.fita([(-.034, y + .004), (-.010, y - .007), (.014, y + .001), (.036, y - .006)], .0044, tinta())
    else: boca(r, b, v=y - .004, e=.95 if b != 'o' else 1.15)


def facetas(L, mat, pai, traco=TR * 1.2, sub=1, treme=.06, semente=3):
    """Cabelo talhado: bolas de poucas faces, sem alisar; o traço aparece onde um cacho passa na frente do outro."""
    rd = random.Random(semente)
    for (x, y, z), r in L:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub + 1 if r > .16 else sub, radius=1); q = r if isinstance(r, tuple) else (r, r, r); M = Euler((rd.uniform(0, 6), rd.uniform(0, 6), rd.uniform(0, 6))).to_matrix()
        for w in bm.verts: d = M @ w.co; k = 1 + rd.uniform(-treme, treme); w.co = Vector((d.x * q[0], d.y * q[1], d.z * q[2])) * k
        _fim('faceta', bm, mat, traco, pai, (x, y, z), (0, 0, 0), liso=False)


def cachos(c):
    H = cel(PELO[0], PELO[1], .22, False); funde([('ovo', (0, .055, .085), (.282, .246, .225)), ('ovo', (0, .15, -.02), (.232, .15, .18))], cel(PELO[2], PELO[1], .1, False), TR, .013, 4, c)
    L = []
    for x, z, r in ((-.268, .020, .072), (-.262, .125, .092), (-.205, .235, .102), (-.090, .305, .108), (.050, .325, .112), (.175, .270, .106), (.256, .160, .096), (.278, .045, .076)): L.append(((x, -.010, z), r))
    for x, z, r in ((-.190, .165, .084), (-.085, .212, .090), (.045, .228, .094), (.165, .176, .086)): L.append(((x, -.165 + abs(x) * .42, z), r))
    for x, y, z, r in ((-.16, .17, .25, .13), (.06, .19, .28, .14), (.20, .17, .16, .12), (-.23, .17, .10, .11), (0, .27, .10, .15)): L.append(((x, y, z), r))
    facetas(L, H, c); P = [(.050, -.225, .236), (.030, -.272, .212), (-.004, -.290, .186), (-.034, -.296, .160), (-.034, -.300, .132), (-.010, -.302, .122), (.008, -.302, .138)]
    tubo(P, [.030, .031, .028, .024, .020, .016, .010], H, TR * 1.1, c, n=36, seg=8)


def heroi(loc=(0, 0, 0), vira=0, humor='seco', giro=(0, 0, 0), olha=0, mira=(0, 0), **k):
    m.S['simples'] = True; m.PELE, m.SOMB = PELE, SOMB; n = nada(loc, (0, 0, vira)); a = dict(maoE=(-.235, -.10, .64), cotE=(-.275, .03, .83), maoD=(.235, -.10, .64), cotD=(.275, .03, .83), peE=(-.105, -.01, 0), peD=(.115, .02, 0)); a.update(k); corpo(n, **a); m.S['simples'] = False
    c = nada((0, -.012, 1.392), giro, n); pl = cel(PELE, SOMB, -.12, False); o = funde([('ovo', (0, .012, .010), (.280, .264, .254)), ('ovo', (0, -.020, -.070), (.244, .222, .176))], pl, TR * 1.15, .013, 14, c, nome='cabeca')
    if TIPO[0] != 'careca':
        for s in (-1, 1): ovo((s * .276, .020, -.052), (.036, .030, .052), pl, TR, c, (0, s * 12, 0), seg=24)
        cachos(c)
    r = Rosto(c, o, olha); cara(r, humor, IRIS_, pelo='#4a1f12' if TIPO[0] == 'moreno' else '#1f1e29', olha=mira); return n


ROUPA_BETO = dict(GOLA='#f0a45c', PANO='#d9792b', PANO_S='#9a4a24', PANO_L='#f0a45c', TACTEL='#3f6ea6', TACTEL_S='#2a4a78', TACTEL_L='#8fb4dc', LONA='#c8312f', LONA_S='#8a2226')


def beto(loc=(0, 0, 0), vira=0, humor='normal', **k):
    """O melhor amigo: o cabelo cacheado que o dono pediu, com roupa colorida e olho aberto (o contrário do herói liso e calmo)."""
    global IRIS_
    q, ir, v = TIPO[0], IRIS_, {c: getattr(m, c) for c in ROUPA_BETO}; tipo('pb'); IRIS_ = '#7a4a26'
    for c, x in ROUPA_BETO.items(): setattr(m, c, x)
    n = heroi(loc, vira, humor, **k); IRIS_ = ir; tipo(q)
    for c, x in v.items(): setattr(m, c, x)
    return n


def _povo(r, humor, pele, iris, sob, cilio=False, v=-.016, du=.098, cor_bo='#e8694f', sb=0): cara(r, {'feliz': HUMOR_POVO[0]}.get(humor, 'normal'), '#5a3a28', escuro(sob, (.6, .55, .6)))


HUMOR_POVO = ['susto']; pe._expr = _povo      # a feira inteira passa a ter o mesmo traço de rosto
_gente0 = pe.povo


def _gente(loc, vira, cfg, pele, *r, **k): return _gente0(loc, vira, cfg, pele if TIPO[0] == 'moreno' else TONS['pb'][0], *r, **k)      # no mundo neutro ninguém tem cor de pele: muda o cabelo e a roupa


pe.povo = _gente


def foto_pe(saida, W, N): foto(saida, W, W * 16 // 9, N)


def corpo_():
    fundo('#c9b79a'); n = heroi((0, 0, 0), 14, 'seco', (0, 0, 0), maoD=(.262, -.322, .985), cotD=(.335, -.06, .82), poseD='nada', **BOLSO); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); disco((0, .02, .001), .30, .002, aceso('#5d4a55', 1, .45), 0, canto=0); camera((.0, -6.4, 1.05), (0, 0, .90), 106)


def rosto(): fundo('#7c9c8c'); heroi((0, 0, 0), 16, 'desconfia', (0, 4, 0), **BOLSO); camera((.05, -4.2, 1.40), (.02, 0, 1.36), 150)


# cores da feira neste traço: mais fundas e quentes, para o branco da legenda e o rosto dele saltarem
CORES = {'#e9dfd0': '#c08a63', '#a59bb8': '#6d5470', '#ffd08a': '#d98f3f', '#8fd0c0': '#3b8c84', '#ff9d8a': '#c65b45', '#ffe39a': '#d9a63c', '#d9603b': '#8f3b2e', '#3557c4': '#2f4486', '#2b8a5a': '#23694c', '#6fb8d8': '#3f7ea6', '#ffcf4a': '#e0a02f', '#ffffff': '#fbf0dc', '#e5383b': '#c8312f', '#8d93ad': '#6f7596'}
_cel0 = pe.cel; pe.cel = lambda h, *a, **k: _cel0(CORES.get(h, h), *a, **k); _ceu0 = pe.ceu; pe.ceu = lambda a, b, f: _ceu0(_tom('#4a9ad6'), _tom('#4a9ad6'), f)


def bandeirinhas(frio, linhas):
    """Varal de festa: enche o alto da tela em pé."""
    CLIMA['frio'] = frio; K = ('#c8312f', '#e0a02f', '#2f6db0', '#fbf0dc', '#2f8f63')
    for q, (a, b, ba, N) in enumerate(linhas):
        a, b = Vector(a), Vector(b); F = lambda f: a.lerp(b, f) - Vector((0, 0, ba * 4 * f * (1 - f))); contorno_fio([tuple(F(i / 30)) for i in range(31)], .008, tinta(), None, False); d = (b - a).normalized()
        for i in range(N):
            c = F((i + .5) / N); w, h = .085, .20; chapa([(-w, 0), (w, 0), (w, -h), (0, -h * .68), (-w, -h)], .012, _cel0(K[(i + q) % 5]), TR * 1.1, None, tuple(c), (0, 0, 0), canto=.002)
    CLIMA['frio'] = 0


def cena(frio, humor, linhas): pe.FRIO[0] = frio; HUMOR_POVO[0] = humor; pe.feira(); bandeirinhas(frio, linhas)


PASTEL = dict(maoD=(.262, -.322, .985), cotD=(.335, -.06, .82), poseD='nada', **BOLSO)
VARAL = [((-3, 1.0, 3.05), (3.2, 1.0, 2.85), .30, 16), ((-3, 3.2, 3.5), (3.6, 3.2, 3.9), .35, 16)]


def q1():          # 1ª mordida: feira viva, em cor
    cena(0, 'normal', VARAL); n = heroi((-.12, -1.30, 0), 12, 'desconfia', (0, 0, 4), **PASTEL); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); camera((-1.02, -5.6, 1.25), (.22, -1.3, 1.20), 53)


def q2():          # tudo para, só ele tem cor, e ele pega o pastel que ficou no ar
    pe.NO_AR[0] = False; cena(.84, 'susto', VARAL); heroi((.50, .72, 0), 10, 'desconfia', (0, 0, 10), mira=(.004, .004), maoD=(.545, -.02, 1.345), cotD=(.385, -.05, 1.12), poseD='segura', eixoD=((.35, 0, 1), (0, -1, 0)), **BOLSO); CLIMA['frio'] = 0; pastel(None, (1.10, .80, 1.55), (0, -20, 0), .86, False, False); camera((.90, -4.6, 1.30), (.99, 0, 1.34), 57)


def q3():          # mastiga na cara do congelado
    C.ALC[0] = 1.0; cena(.84, 'susto', VARAL); n = heroi((-1.05, .10, 0), -4, 'mastiga', (0, 0, 14), **PASTEL); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE); camera((-.95, -3.4, 1.42), (-1.32, .10, 1.32), 54)


def dupla():       # "me dá a pontinha?" "depois."
    cena(0, 'normal', VARAL); n = heroi((-.42, -1.30, 0), 16, 'desconfia', (0, 0, 4), **PASTEL); pastel(n, (.085, -.365, 1.080), (0, -18, 0), .95, dedos=PELE)
    beto((.36, -1.18, 0), -24, 'normal', giro=(0, 6, -16), mira=(-.010, -.006), maoE=(-.250, -.30, 1.02), cotE=(-.330, -.06, .84), poseE='aberta'); camera((-.36, -5.6, 1.25), (-.02, -1.3, 1.24), 51)


from pastel_elenco import pastel  # noqa: E402
CENAS = dict(corpo=corpo_, rosto=rosto, q1=q1, q2=q2, q3=q3, dupla=dupla)
if __name__ == '__main__':
    import time
    q, saida = sys.argv[1].split(':')[0],  os.path.abspath(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 540; N = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    tipo((sys.argv[1] + ':careca').split(':')[1]); t = time.time(); zerar(); CENAS[q](); t2 = time.time(); foto_pe(saida, W, N); print(q, 'montar', round(t2 - t, 1), 's · imagem', round(time.time() - t2, 1), 's')
