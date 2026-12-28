"""bv005 "A GALINHA que come ovo" — uma função por cena, no tempo exato da fala (projetos/bv005_galinha/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do coelho.py."""
from lagartixa import *
from pecas_galinha import *
from pecas_galinha import _pe
from gato_agua import telefone, raios_luz, gira_raios, tique, pinga
from coelho import so, lascas, voa, treme

CENAS, FIM, INTEIRAS = [], 100.32, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- jeitos ----------
def dia_g(jan=(-.62, 2.32), **k): return galinheiro(False, jan, **k)
def noite_g(jan=(-.62, 2.32), **k):
    W = galinheiro(True, jan, **k); area((0, -2.8, 1.0), (0, 0, .6), 1.0, 22, '#ffe2c0'); return W
def fila(n, xs, y=.55, z=.02, e=1.15, cores=('ruiva', 'preta', 'mel', 'cinza'), **k): return [galinha((xs[i], y, z), 0, cor_=AMIGAS[cores[i % 4]], colar=None, e=e, leve=True, **k) for i in range(n)]
def penas(n=9, cor_='#FFFAF0', semente=4): return particulas(n, [massa(cor_, digital=0)], (.012, .012, .034), ((-1, 1), (-1, 0), (0, 1)), semente)
def olha(T, x=0, z=0, palp=None): rosto(T, x, z, palp)
def ovo_no(x, y, z, e=.9, **k): return ovo((x, y, z), e, (-8, 6, 0), **k)
def filho(T, nome): return next(o for o in T['raiz'].children_recursive if o.name.split('.')[0] == nome)
def abana(T, t, v=9, a=16): T['rabo'].rotation_euler = (0, 0, R(a * SEN(t * v)))
def respira(T, t, v=2.2, a=.035): filho(T, 'corpo').scale = (1, 1, 1 + a * SEN(t * v))
def estica(o, k, e=1.0): o.scale = (e * (1 + .5 * k), e * (1 + .5 * k), e * (1 - k))


# ---------- 0 a 11 s: a ladra, o inocente ----------
def _ladra(volta=0):
    """Primeira cena e última (a mesma, um instante antes): a Cocada mascarada puxa o ovo para baixo dela.
    volta = quantos segundos antes do começo do vídeo a cena está."""
    dia_g((-.60, 2.34)); ninho((0, .16, .02), 1.42, teto=False); T = galinha((0, .10, .30), 0, pose='ninho', e=1.62, palp=.10); mk = mascara_ladra(T); o, _ = ovo((0, -.36, .46), 1.30); fd = [particulas(1, massa(PALHA[k % 4], digital=0), (.010, .010, .05), ((0, 0), (0, 0), (0, 0)), k)[0] for k in range(8)]
    C = Cam((0, (0, -3.55, 1.20), (0, 0, .84), 62, (0, -.3, .8)))
    def pose(t):
        u = t - volta; C(t); k = vai(u, .92, 1.16, 0, 1); ab = vai(u, -.62, -.34, 0, 1)          # a asa abraça o ovo antes de o vídeo começar
        mk.location.z = vai(u, -.95, -.72, .20, 0); esconde(mk, u < -.95)
        o.location = (0, -.36 + .30 * k, .46 + .06 * SEN(M.pi * min(1, max(0, u - .60) / .3)) - .10 * k); o.rotation_euler = (R(-8), R(6 + 5 * SEN(u * 12) * (0 < u < .9)), 0); esconde(o, k >= 1)
        for s in (1, -1): w = ab * (1 - k); T['asas'][s].rotation_euler = (R(-82 * w), R(-s * 6 * (1 - w)), R(-s * 58 * w)); T['asas'][s].location = (s * (.168 - .010 * w), -.030 - .165 * w, .285 - .015 * w)
        lado = (-.75 if u < .30 else .75 if u < .62 else 0) if u > .02 else 0; cab(T, 8 * (u < .62) - 6 * k, 0, 16 * lado); rosto(T, lado, -.15 if u < .02 else 0, (.34 if .02 < u < .62 else .10) if u < 1.24 else .52)
        q = max(0, u - 1.0); T['raiz'].location.z = .30 + .05 * SEN(M.pi * min(1, max(0, u - .92) / .26)); T['raiz'].scale = (1.62 * (1 + .05 * SEN(M.pi * min(1, q / .2))), 1.62 * (1 + .05 * SEN(M.pi * min(1, q / .2))), 1.62 * (1 - .08 * SEN(M.pi * min(1, q / .2))))
        for i, (p, *_) in enumerate(fd): a = (i - 3.5) * .42; p.hide_render = not 0 < q < .5; p.location = (SEN(a) * (.30 + 1.0 * q), -.42, .44 + .9 * q - 2.4 * q * q + .05 * (i % 2)); p.rotation_euler = (q * 9 + i, q * 7, i)
    return pose


@cena('01', 0)
def c01(): return _ladra()


@cena('02', 1.68)
def c02():
    dia_g((.62, 2.34)); ninho((0, .16, .02), 1.42, teto=False); T = galinha((0, .10, .30), 0, pose='ninho', e=1.62, palp=.98, cabeca=(12, 10, 0)); a_ = aureola(T['cabeca'], (0, .02, .30), 1.15); o, _ = ovo((.20, -.40, .36), .98, (0, 74, 0)); Z = zzz((0, 0, 0), 3, .15); C = Cam((0, (0, -4.0, 1.18), (0, 0, .92), 62, (0, -.3, .8)))
    def pose(t):
        C(t); ac = 1.12 < t; r = SEN(t * 5); T['raiz'].scale = (1.62 * (1 + .012 * r), 1.62, 1.62 * (1 - .016 * r)); cab(T, 12 - 8 * ac, 10 * (not ac), -4 * ac); T['palp'] and [piscar(p, .98 if not ac else (.98 if i else .22)) for i, p in enumerate(T['palp'])]; [mirar(e, 0, .1) for e in T['olhos']]
        a_.location.z = .30 + .012 * SEN(t * 6); a_.rotation_euler = (R(-14), R(6 * SEN(t * 4)), 0); sobe_z(Z, t, (.34, -.2, 1.46), .6, .55); [setattr(q, 'hide_render', ac) for q in Z]
        o.location.x = .20 + vai(t, 1.34, 1.60, 0, -.16); o.location.y = -.40 + vai(t, 1.34, 1.60, 0, .30); T['asas'][1].rotation_euler = (R(-50 * vai(t, 1.16, 1.34, 0, 1)), R(-12), R(-30 * vai(t, 1.16, 1.34, 0, 1)))
    return pose


def _parede_fila():
    """Parede de reconhecimento de suspeito: riscas de altura e números."""
    limpar(); PARES.clear(); dentro_de_casa(False, None, None, cor_='#C9D6E8', azulejo=None if False else (None, None)); [q.__setattr__('hide_render', True) for q in bpy.context.scene.objects if q.name.split('.')[0] in ('barrado', 'friso')]; N_ = massa('#5B6B84', digital=0)
    for k in range(9): z_ = .30 + k * .28; tijolo('risc', (0, 1.488, z_), (4.6, .012, .016 if k % 2 else .030), N_, .003, torto=0, cortes=0); k % 2 == 0 and letras(str(60 + k * 15), (-.80, 1.47, z_ + .03), .13, N_, FONTE, (90, 0, 0), .006)


@cena('03', 3.49)
def c03():
    _parede_fila(); T = caramelo((-.20, .30, .02), 0, palp=(.36, .36)); g = placa('SUSPEITO', (-.20, -.06, .44), .125, .66, .22, rot=(-8, 0, 0)); [rolinho('cor', [(-.20 + s * .30, -.05, .54), (-.20 + s * .17, .10, .80)], .010, massa('#8A5A3C', digital=0)) for s in (1, -1)]
    J = juninho((1.2, .10, .02), -40, (-.7, -.4), (8, 0, 0), {-1: [(-.36, -.10, .98), (-.42, -.34, 1.00), (-.40, -.54, .98)], 1: [(.34, .02, .84), (.36, -.02, .68), (.28, -.08, .60)]}, 'reta', .20); fl = area((0, -3.2, 1.4), (0, .2, .8), 1.2, 0, '#ffffff'); C = Cam((0, (.05, -5.0, 1.30), (.05, 0, 1.02), 62, (0, .1, .8)))
    def pose(t):
        C(t); k = cai(t, .10, .40); J['raiz'].location.x = 1.35 - .68 * min(1, max(0, k)); andar_j(J, t, 1 if t < .42 else 0); b = SEN(t * 22) * (t > .5); J['bracos'][-1].rotation_euler = (R(4 * b), 0, R(3 * b)); boca(J, 'triste' if int(t * 7) % 2 and .4 < t < 1.8 else 'reta')
        rosto(T, vai(t, .5, .62, 0, .75) - vai(t, 1.35, 1.45, 0, .75), 0, pisca(t, (.9, 1.9), .36)); cab(T, 0, 0, vai(t, .5, .62, 0, 12) - vai(t, 1.35, 1.45, 0, 12)); fl.data.energy = 100 * max(0, 1 - abs(t - 1.62) * 14); g.rotation_euler = (R(-8), R(2 * SEN(t * 5)), 0)
    return pose
def andar_j(J, t, on=1, v=15, a=24): [setattr(q, 'rotation_euler', (R(a * SEN(t * v + (0 if s == 1 else M.pi)) * on), 0, 0)) for s, q in J['pernas'].items()]


@cena('04', 5.76)
def c04():
    sala((-.70, 2.34), None, False); tijolo('quina', (1.62, .30, 1.9), (.2, 2.5, 3.8), massa('#F7CF86', digital=.8, escala=.6), .02, torto=.01); T = caramelo((.42, .50, .02), 156, palp=(.30, .30), boca='triste'); cp = prato('cone', (0, .02, .40), .125, .40, massa('#FFF6E4', digital=.3), T['cabeca'], r2=.012, chanfro=.004); prato('conea', (0, .02, .215), .150, .025, massa(CRISTA, digital=0), T['cabeca'], chanfro=.006); placa('DE CASTIGO', (-.48, 1.44, 1.36), .115, .74, .22, rot=(0, -4, 0), prego=True); C = Cam((0, (0, -4.6, 1.20), (.05, 0, .96), 62, (.3, .3, .7)))
    def pose(t): C(t); k = vai(t, .55, .85, 0, 1); cab(T, 10 - 10 * k, 0, -96 * k); rosto(T, -.55 * k, .1 * k, pisca(t, (1.25,), .30)); abana(T, t, 5, 5)
    return pose


@cena('05', 7.42)
def c05():
    dia_g((-.62, 2.34)); ninho((0, -.30, .02), 1.25, teto=False); L = fila(3, (-.62, 0, .62), .78, .60, 1.05); tijolo('prat', (0, .80, .30), (2.0, .60, .58), massa('#A9623F'), .03); J = juninho((0, .22, -.40), 0, (0, -.7), (22, 0, 0), {s: [(s * .36, -.10, .92), (s * .36, -.30, .90), (s * .22, -.44, .92)] for s in (1, -1)}, 'feliz', .10); [esconde(o) for o in J['pernas'].values()]; itr = letras('?', (0, -.42, 1.02), .46, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); fa = [rolinho('faltou', [(CO(a) * .10, -.52, .34 + SI(a) * .125), (CO(a + .28) * .10, -.52, .34 + SI(a + .28) * .125)], .009, massa('#FFFFFF', digital=0)) for a in [k * M.tau / 11 for k in range(11)]]; C = Cam((0, (0, -4.4, 1.35), (0, 0, .92), 62, (0, -.3, .7)))
    def pose(t):
        C(t); k = cai(t, .10, .32); J['raiz'].location.z = -1.5 + 1.34 * k; s = cai(t, 1.00, .24); cab(J, 24 - 26 * s, 0, treme(t, 46, 2) * (t > 1.2)); rosto(J, .4 * SEN(t * 12) * (t < 1), -.8 * (1 - s), .10 * (1 - s)); boca(J, 'reta' if t < 1 else 'triste')
        p = cai(t, 1.02, .28); itr.scale = (max(.001, p),) * 3; itr.location.z = 1.62 + .02 * SEN(t * 8); itr.location.x = .46; itr.hide_render = p <= 0; [setattr(o, 'hide_render', int(t * 6) % 2 == 1) for o in fa]
        for i, q in enumerate(L): cab(q, -6, 0, (-26, 0, 26)[i] * (t > 1.1) + 6 * SEN(t * 9 + i)); rosto(q, (-.7, 0, .7)[i] if t > 1.1 else 0, .5 * (t > 1.1), .16)
    return pose


@cena('06', 9.54)
def c06():
    quintal(False); T = caramelo((0, -.10, .02), 0, palp=(.36, .36)); L = apelido('INOCENTE', 1.92, -.30, .285); a_ = rolinho('aur', [(CO(a) * .15, SI(a) * .11, 0) for a in [k * M.tau / 20 for k in range(20)]], .016, emissao('#FFD84A', 1.1), T['cabeca'], fechado=True, loc=(0, .02, .40), rot=(-12, 0, 0)); C = Cam((0, (0, -4.8, 1.20), (0, 0, 1.06), 64, (0, -.2, .7)))
    def pose(t): C(t); cair(L, t, .46, .028); k = cai(t, .10, .3); a_.location.z = .40 + .5 * (1 - k); a_.hide_render = k <= 0; rosto(T, 0, .35 * (t < 1.0), pisca(t, (.62,), .36)); cab(T, -4, 5 * SEN(t * 3), 0); abana(T, t, 11, 16); respira(T, t)
    return pose


# ---------- 11 a 20 s: o acampamento, a gema no bico ----------
def barraca(loc, e=1.0, hexa='#F4B92E'):
    g = vazio('barraca', loc, esc=e); M_, M2 = massa(hexa, digital=.5), massa('#D8343B', digital=.4)
    for s in (1, -1): o = tijolo('brl', (s * .34, .15, .46), (.045, 1.0, 1.14), M_, .02, (0, -s * 36, 0), g)
    tijolo('brf', (0, .62, .30), (.9, .03, .60), massa('#C98A1C', digital=.4), .01, pai=g); rolinho('brc', [(0, -.40, .93), (0, .66, .93)], .030, M2, g); [bolha('brp', [((s * .13, -.36, .74), (s * .50, -.38, .06), .030, .085)], M2, .014, 4, g) for s in (1, -1)]; return g


@cena('07', 10.94)
def c07():
    noite_g((.60, 2.34)); barraca((0, .48, .02), 1.32); J = juninho((0, .20, -.62), 0, (0, 0), (0, 0, 0), {s: [(s * .34, -.14, .82), (s * .32, -.34, .74), (s * .20, -.42, .70)] for s in (1, -1)}, 'feliz', .16); [esconde(o) for o in J['pernas'].values()]; [esconde(filho(J, n)) for n in ('bermuda', 'quadril')]; bolha('saco', [((0, .02, .665), (.275, .250, .085)), ((0, .02, .74), (.235, .205, .05)), ((0, .45, .70), (.24, .42, .12))], massa('#3FB56B'), .014, 6, J['raiz'], mao=.012); L = [galinha((x, y, .02), v, cor_=c, colar=q, e=1.10, leve=True, palp=.42) for x, y, v, c, q in ((-.70, -.20, 120, AMIGAS['ruiva'], None), (.66, -.60, -128, AMIGAS['mel'], None), (-.62, -1.05, 140, BRANCO, '#F2668B'))]; C = Cam((0, (0, -4.9, 1.40), (0, 0, .86), 62, (0, 0, .8)))
    def pose(t):
        C(t); k = cai(t, .14, .36); J['raiz'].location.y = .60 - .55 * k; cab(J, 0, 6 * SEN(t * 8), 0); rosto(J, .6 * SEN(t * 7), -.2, pisca(t, (.9,), .14)); [setattr(q, 'rotation_euler', (R(10 * SEN(t * 9 + s)), 0, 0)) for s, q in J['bracos'].items()]
        for i, q in enumerate(L): cab(q, 0, 12 * SEN(t * 3 + i * 2) * (t > .5), 0); q['raiz'].location.z = .02 + pulo(t, .20 + .05 * i, .26, .12)
    return pose


@cena('08', 12.49)
def c08():
    noite_g(None); J = juninho((-.30, .15, .02), 26, (0, 0), (0, 0, 0), {-1: [(-.30, -.16, 1.10), (-.24, -.34, 1.26), (-.11, -.36, 1.30)], 1: [(.30, -.16, 1.10), (.24, -.34, 1.26), (.11, -.36, 1.30)]}, 'reta', 0); b = binoculo(J['cabeca'], (0, -.30, .045), (0, 0, 0), 1.30); g, f = lanterna((-.02, -.20, 1.62), (-6, 0, 26), 1.0, facho=0); T = galinha((.52, -.62, .62), -30, e=1.30, palp=.40); tijolo('poste', (.52, -.60, .31), (.36, .36, .60), massa('#A9623F'), .03); rolinho('fxt', [(-.30 + CO(a) * .19, .10 + SI(a) * .19, 1.50) for a in [k * M.tau / 16 for k in range(16)]], .014, massa(CRISTA, digital=0), fechado=True); C = Cam((0, (0, -4.3, 1.45), (.05, 0, 1.16), 62, (0, -.4, 1.2)))
    def pose(t): C(t); s = SEN(t * 5); cab(J, 0, 0, 7 * s * (t < .9)); boca(J, 'reta' if t < 1.0 else 'triste'); cab(T, vai(t, .85, 1.0, 0, 8), 0, 0); T['cabeca'].location.y = -.130 - .05 * vai(t, .85, 1.0, 0, 1); rosto(T, -.4, .1, pisca(t, (.5, 1.2), .40)); g.rotation_euler = (R(-6 + 5 * s), 0, R(26 + 5 * SEN(t * 4)))
    return pose


@cena('09', 14.0)
def c09():
    noite_g((-.62, 2.36)); tijolo('banq', (0, .55, .20), (1.9, .50, .38), massa('#A9623F'), .03); J = juninho((0, .32, .02), 0, (0, 0), (16, 12, 0), {s: [(s * .32, -.06, .80), (s * .24, -.24, .70), (s * .10, -.30, .68)] for s in (1, -1)}, 'aberta' if False else 'reta', 1.0); T = galinha((0, .02, .165), 0, pose='ninho', e=.98, pai=J['cabeca'], palp=.98); A = [galinha((s * .62, .42, .38), -s * 12, pose='ninho', cor_=AMIGAS[c], colar=None, e=1.15, leve=True, palp=.98, cabeca=(18, s * 8, 0)) for s, c in ((1, 'mel'), (-1, 'ruiva'))]; Z = zzz((0, 0, 0), 3, .17); ba = bola('bolhn', (0, -.23, -.02), .05, liso('#BFE8FF', .05, 0, 1), J['cabeca']); b = binoculo(loc=(.36, -.60, .09), rot=(0, 0, 30), e=1.1); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.06), 62, (0, 0, 1.0)))
    def pose(t): C(t); r = SEN(t * 5); cab(J, 16 + 2 * r, 10, 0); s = .035 + .030 * (r + 1) / 2; ba.scale = (s, s, s); ba.location = (.05, -.21 - s, -.03); sobe_z(Z, t, (.42, -.1, 1.55), .55, .60); cab(T, 14 + 3 * r, 0, 0); [cab(q, 18 + 3 * SEN(t * 5 + 1), 0, 0) for q in A]; k = t > 1.0; [piscar(p, .98 if not k or i else .30) for i, p in enumerate(T['palp'])]
    return pose


@cena('10', 15.59)
def c10():
    dia_g((-.66, 2.36)); tijolo('banq', (.42, -.15, .26), (.66, .60, .50), massa('#A9623F'), .03); T = galinha((.40, -.18, .51), -20, e=1.40, palp=.10); suja(T); v = vo((-.42, .22, .02), 28, (.5, -.1), (10, 0, 0), {1: [(.36, -.18, .80), (.32, -.40, .92), (.22, -.50, 1.00)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}, 'reta'); lp = lupa((.13, -.36, 1.20), .16, (0, 0, 24)); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.06), 62, (0, -.2, 1.1)))
    def pose(t):
        C(t); k = vai(t, .15, .45, 0, 1); v['raiz'].location.x = -.62 + .20 * k; cab(v, 10 + 4 * k, 0, 0); rosto(v, .5, -.1, pisca(t, (1.3,), .36)); lp.location.x = -.15 + .20 * k; cab(T, 0, 0, vai(t, .7, .85, 0, 46) - vai(t, 1.35, 1.5, 0, 46)); rosto(T, vai(t, .7, .85, 0, .8) - vai(t, 1.35, 1.5, 0, .8), .5 * (.8 < t < 1.4), pisca(t, (.4, 1.7), .10))
    return pose


@cena('11', 17.63)
def c11():
    dia_g(None); T = galinha((0, .10, -.62), 0, e=3.1, palp=.12); suja(T); go = [bolha('pingo', [((0, 0, 0), .030), ((0, 0, .02), (0, 0, .055), .020, .004)], massa(GEMA, digital=0, brilho=.95), .006, 3, None, mao=0) for _ in range(2)]; C = Cam((0, (0, -4.2, 1.30), (0, 0, 1.18), 64, (0, -.7, 1.3)))
    def pose(t):
        C(t)
        for i, o in enumerate(go): u = (t * 1.5 + i * .5) % 1; o.location = (-.085, -.88, 1.16 - .9 * u * u - .02); o.scale = (min(1, u * 5),) * 3
        l = -.8 if t < .5 else .8 if t < .95 else 0; cab(T, 0, 0, 8 * l); rosto(T, l, 0, .12 if t < .95 else 0); T['raiz'].location.x = .012 * treme(t, 50) * (t > .95)
    return pose


@cena('12', 19.01)
def c12():
    _parede_fila(); T = galinha((0, .05, .02), 0, e=1.72, palp=.30); suja(T); g = placa('Nº 0013', (0, -.42, .56), .135, .60, .21, '#2B2733', '#FFFFFF'); L = apelido('PROVA|DO CRIME', 1.98, -.30, .290); fl = area((0, -3.2, 1.4), (0, .2, .8), 1.2, 0, '#ffffff'); [T['asas'][s].__setattr__('rotation_euler', (R(-64), R(-s * 16), R(-s * 34))) for s in (1, -1)]; C = Cam((0, (0, -4.8, 1.25), (0, 0, 1.12), 62, (0, -.2, .8)))
    def pose(t): C(t); cair(L, t, .50, .022); fl.data.energy = 110 * max(0, 1 - abs(t - .32) * 12) + 110 * max(0, 1 - abs(t - 1.18) * 12); cab(T, 0, 0, 0 if t < .9 else 34 * vai(t, .9, 1.0, 0, 1)); rosto(T, 0, 0, pisca(t, (.36, 1.22), .34))
    return pose


# ---------- 20 a 31 s: como o vício começa ----------
def pintinho(loc=(0, 0, 0), vira=0, e=1.0, pai=None, palp=.05):
    """Pintinho amarelo saindo da casca."""
    P_ = feltro('#FFD84A'); z = vazio('pinto', loc, pai, (0, 0, vira), e); bolha('ptc', [((0, .01, .10), (.105, .105, .100))], P_, .008, 6, z, mao=.003); h = vazio('cabeca', (0, -.01, .215), z); bolha('pth', [((0, 0, .035), (.094, .090, .086)), ((0, .01, .125), (0, .02, .150), .014, .006)], P_, .007, 6, h, mao=0); T = dict(raiz=z, cabeca=h, olhos=[], palp=[], asas={})
    bolha('ptb', [((0, -.080, .020), (0, -.125, .012), .024, .007)], massa(BICO, digital=0, brilho=.6), .0045, 4, h, mao=0)
    for s in (1, -1):
        ex = (s * .042, -.068, .048); ol = olho('ol%d' % s, ex, .034, h, (0, 0), iris='#3A2216', pupila=.8); T['olhos'].append(ol); T['palp'].append(palpebra('pp%d' % s, ex, (.034, .032, .038), P_, h, palp, s * 4)); PARES.append((ol, T['palp'][-1])); q = T['asas'][s] = vazio('asa', (s * .096, 0, .13), z); bolha('pta', [((0, 0, 0), (s * .012, .02, -.06), .030, .016)], P_, .007, 4, q, mao=0)
    return T


@cena('13', 20.56)
def c13():
    dia_g((.62, 2.34)); palha((0, -.20, .02), (.78, .52), .20, 90, semente=3); P = pintinho((0, -.24, .26), 0, 2.35); cs = casca((0, -.24, .44), 2.9, (0, 0, 20), semente=4, corte=.004); tp = casca((0, 0, 0), 2.0, (180, 0, 0), P['cabeca'], semente=6, corte=-.010); tp.scale = (1.25,) * 3; tp.location = (0, .01, .062); T = galinha((.52, .72, .02), -18, e=1.55, mira=(-.5, -.5)); gf = vazio('garfo', (-.44, -.30, .98)); C = Cam((0, (0, -4.0, 1.20), (0, 0, .86), 62, (0, -.3, .8)))
    [rolinho('gf', [(x, 0, .10), (x, 0, .26)], .012, inox(), gf) for x in (-.04, 0, .04)]; rolinho('gf', [(-.045, 0, .10), (0, 0, .07), (.045, 0, .10)], .013, inox(), gf); rolinho('gf', [(0, 0, .07), (0, 0, -.22)], .016, inox(), gf); xs = xis((-.44, -.40, 1.12), .30, '#7A5BD0')
    def pose(t):
        C(t); k = cai(t, .06, .3); P['raiz'].location.z = .10 + .16 * k; n = SEN((t - .75) * 15) * (.75 < t < 1.75); cab(P, 0, 0, 20 * n); rosto(P, .5 * n, .2, pisca(t, (.5, 2.0), .05)); [setattr(q, 'rotation_euler', (0, R(-s * (26 + 26 * SEN(t * 18))), 0)) for s, q in P['asas'].items()]
        a = cai(t, .45, .26); gf.scale = (max(.001, a * 1.5),) * 3; esconde(gf, a <= 0); b = cai(t, 1.00, .22); xs.scale = (max(.001, b * .30),) * 3; esconde(xs, b <= 0); cab(T, 10, 0, -14 + 4 * SEN(t * 4)); rosto(T, -.5, -.5, pisca(t, (1.3,), .16))
    return pose


@cena('14', 22.78)
def c14():
    dia_g((-.62, 2.34)); ninho((0, .12, .02), 1.42, teto=False); a, _ = ovo((0, -.24, .43), 1.35); b, R1 = ovo((0, -.24, .43), 1.35, trinca=3); T = galinha((0, .22, .95), 0, e=1.45, palp=.10); E_ = estrela((0, -.46, .50), .34); C = Cam((0, (0, -4.1, 1.25), (0, 0, .92), 62, (0, -.3, .8)))
    def pose(t):
        C(t); q = min(1, max(0, (t - .18) / .42)); T['raiz'].location.z = .98 - .86 * q * q + pulo(t, .62, .20, .06); [setattr(p, 'rotation_euler', (R(-50 * (1 - q) * SEN(t * 26)), 0, 0)) for p in T['pernas'].values()]; [esconde(p, t > .52) for p in T['pernas'].values()]; [asa(T, s, 70 * (1 - q) + 20 * SEN(t * 30) * (t < .6)) for s in (1, -1)]; c = t >= .64; esconde(a, c); esconde(b, not c)
        a.scale = b.scale = (1.35 * (1 + .10 * max(0, 1 - abs(t - .66) * 9)), 1.35, 1.35 * (1 - .12 * max(0, 1 - abs(t - .66) * 9))); E_.scale = (max(.001, .40 * (1 - abs(t - .70) / .16)),) * 3; esconde(E_, abs(t - .70) > .15); cab(T, vai(t, .95, 1.1, 0, 24), 0, 0); rosto(T, 0, -.8 * (t > .9), .10 if t < .9 else 0); T['raiz'].location.y = .22; [setattr(o, 'hide_render', t < .64 + .06 * i) for i, o in enumerate(R1)]
    return pose


@cena('15', 24.50)
def c15():
    dia_g(None); T = galinha((0, .34, .02), 0, e=2.0, palp=.12); g = vazio('mesinha', (0, -.52, .30)); ovo_quebrado((0, 0, 0), 1.45, g); prato('prt', (0, 0, -.02), .34, .035, massa('#FFFFFF', digital=0, brilho=.8), g, r2=.24, chanfro=.01); prato('toc', (0, -.52, .13), .30, .28, massa('#A9623F'), chanfro=.03); H = [coracao((0, 0, 0), .6, '#F2668B') for _ in range(6)]; ES = [estrela((0, 0, 0), .11, '#FFD23C', 5) for _ in range(2)]; C = Cam((0, (0, -4.1, 1.42), (0, 0, .98), 60, (0, 0, 1.0)))
    def pose(t):
        C(t); k = bica(T, t, .08, .36, 62, .26); suja(T, t > .28); a = .62
        if t > .5: T['cabeca'].location = (0, -.130, .430); cab(T, -8 * vai(t, a, a + .1, 0, 1), 6 * SEN(t * 14) * (t > a), 0)
        rosto(T, 0, .4 * (t > a), .12 if t < a else 0); bate_asa(T, t, 34, 26, 26) if t > a else [asa(T, s, 0) for s in (1, -1)]; T['raiz'].location.z = .02 + .05 * abs(SEN(t * 16)) * (t > a)
        for i, h in enumerate(H): v = max(0, t - a - .06 * i); s = min(1, v * 6) * .75; h.location = ((i - 2.5) * .24 * (1 + .3 * v), -.1, 1.45 + .55 * v + .12 * (i % 2)); h.scale = (max(.001, s),) * 3; esconde(h, v <= 0)
        for e_, s in zip(ES, (1, -1)): e_.location = (s * .50, -.2, 1.32); u = cai(t, a, .2); e_.scale = (max(.001, .13 * u),) * 3; e_.rotation_euler = (0, t * 5 * s, 0); esconde(e_, u <= 0)
    return pose


@cena('16', 25.98)
def c16():
    dia_g((-.62, 2.36)); X = (-.46, 0, .46); T = [galinha((X[0], -.10, .02), 0, e=1.16, palp=.20), galinha((X[1], -.10, .02), 0, cor_=AMIGAS['ruiva'], colar=None, e=1.16, leve=True, palp=.20), galinha((X[2], -.10, .02), 0, cor_=AMIGAS['preta'], colar=None, e=1.16, leve=True, palp=.20)]; [suja(q, i == 0) for i, q in enumerate(T)]; OV = [ovo((x, -.62, .13), 1.0, trinca=2)[0] for x in X]; C = Cam((0, (0, -4.5, 1.15), (0, 0, .74), 62, (0, -.2, .7)))
    def pose(t):
        C(t)
        for i, q in enumerate(T):
            u = t - .22 * i; k = bica(q, u, .12, .26, 58, .22) + bica(q, u, .78, .26, 58, .22) if (.12 < u < .38 or .78 < u < 1.04) else bica(q, 0, 9); T_ = .42 < u < .72; [asa(q, s, 80 * T_ if s == 1 else 0) for s in (1, -1)]; q['raiz'].rotation_euler = (0, 0, R(10 * SEN(u * 9) * T_)); i and suja(q, u > .28); rosto(q, (-.75 if i and t < .1 + .22 * i else 0), 0, pisca(u, (.6,), .20)); q['raiz'].location.z = .02 + pulo(u, 1.08, .2, .08)
    return pose


def mesona(y=-.25, z=.52, l=1.9, hexa='#FFF6E4'): tijolo('mst', (0, y, z / 2), (l, .62, z - .02), massa('#D8343B', digital=.3), .02); tijolo('msf', (0, y - .02, z), (l + .06, .70, .035), massa(hexa, digital=.3), .012); [tijolo('msx', (x, y - .325, z / 2), (.09, .012, z - .06), massa(hexa, digital=0), .003, torto=0, cortes=0) for x in [(k - 4.5) * .20 for k in range(10)]]


@cena('17', 27.64)
def c17():
    dia_g((-.62, 2.40)); mesona(-.30, .50, 1.95); T = [galinha((x, .22, .30), -x * 16, cor_=c, colar=q, e=1.18, leve=c != BRANCO, palp=.22) for x, c, q in ((-.66, AMIGAS['ruiva'], None), (-.22, BRANCO, '#F2668B'), (.22, AMIGAS['preta'], None), (.66, AMIGAS['mel'], None))]; [suja(q) for q in T]; [guardanapo(q['tronco'], (0, -.215, .330), .9) for q in T if q is not T[1]]
    for x in (-.66, -.22, .22, .66): prato('prt', (x, -.42, .53), .165, .02, massa('#FFFFFF', digital=0, brilho=.8), r2=.12, chanfro=.006); gema((x, -.42, .545), .82)
    J = juninho((0, .98, .02), 0, (0, -.4), (0, 0, 0), {s: [(s * .34, -.06, .98), (s * .30, -.12, 1.18), (s * .17, -.16, 1.27)] for s in (1, -1)}, 'triste', 0); C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.02), 60, (0, 0, .9)))
    def pose(t):
        C(t); k = cai(t, .50, .3); J['raiz'].location.z = -1.3 + 1.42 * k; cab(J, 0, 0, treme(t, 40, 5) * (t > .8)); rosto(J, .5 * SEN(t * 14), -.5, 0)
        for i, q in enumerate(T): f = (t * 2.4 + i * .27) % 1; a = t > 1.55; bica(q, f * .5, 0, .30, 56, .20) if not a else bica(q, 0, 9); a and cab(q, -4, 0, (18, 8, -8, -18)[i] * 5 if i in (0, 3) else (30, -30)[i - 1]); rosto(q, 0, 0, .22 if not a else .04); bico(q, 18 * (int(t * 9 + i) % 2))
    return pose


def espeto(pai=None, loc=(0, 0, 0), rot=(0, 0, 0), e=1.0):
    g = vazio('espeto', loc, pai, rot, e); rolinho('esp', [(0, 0, -.22), (0, 0, .72)], .012, inox(), g); rolinho('esp', [(-.05, 0, -.10), (.05, 0, -.10)], .016, massa('#7A4A2A', digital=0), g); [ovo((0, 0, z_), .88, (0, 90, 0), g, c) for z_, c in ((.06, '#F6DFC4'), (.24, '#E9C39B'), (.42, '#FFF6E4'), (.60, '#F6DFC4'))]; return g


@cena('18', 30.09)
def c18():
    dia_g(None); L = apelido('RODÍZIO', 2.02, -.30, .335); T = galinha((-.12, -.05, .02), 8, e=1.72, palp=.20); suja(T); gravata = [bolha('grv', [((s * .012, 0, 0), (s * .060, 0, 0), .014, .034)], massa('#2A2431', digital=0), .006, 3, T['tronco'], loc=(0, -.262, .268), mao=0) for s in (1, -1)]; es = espeto(None, (.52, -.30, .60), (0, 10, 0), 1.15); A = [galinha((s * .74, .75, .02), -s * 24, cor_=AMIGAS[c], colar=None, e=1.15, leve=True, boca='aberta') for s, c in ((-1, 'ruiva'), (1, 'mel'))]; C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.12), 62, (0, -.2, .8)))
    def pose(t): C(t); cair(L, t, .62, .026); T['asas'][1].rotation_euler = (R(-40), R(-70 - 6 * SEN(t * 9)), 0); es.location = (.50 + .02 * SEN(t * 9), -.30, .58 + .03 * SEN(t * 9)); es.rotation_euler = (0, R(10 + 4 * SEN(t * 9)), R(t * 160)); cab(T, -4, 6 * SEN(t * 6), 0); rosto(T, .3, 0, pisca(t, (.55,), .20)); [(q['raiz'].__setattr__('location', Vector((q['raiz'].location.x, .75, .02 + .07 * abs(SEN(t * 13 + i))))), bate_asa(q, t + i, 26, 24, 30)) for i, q in enumerate(A)]
    return pose


# ---------- 31 a 43 s: o vizinho, o bico, o ovo de madeira ----------
def vizinho(loc, vira=0, **k): return gente('tio', loc, vira, **k)


@cena('19', 31.49)
def c19():
    quintal(False, roupa=False); T = galinha((-.36, -.30, .02), 26, e=1.50, palp=0, mira=(.6, .3)); V = vizinho((.72, .10, .02), -30, mira=(-.6, -.4), cabeca=(8, 0, 0), pose={-1: [(-.32, -.14, 1.00), (-.34, -.34, .90), (-.26, -.46, .86)], 1: [(.30, .02, .98), (.33, -.02, .84), (.24, -.10, .80)]}, boca='feliz', palp=.24); m_, f = marica((.29, -.44, .655), 1.25, (0, 0, -70)); LZ = [bpy.data.objects.new('lz', bpy.data.lights.new('lz', 'POINT'))]; bpy.context.scene.collection.objects.link(LZ[0]); LZ[0].location = (-.02, -.5, .92); LZ[0].data.color = (.45, .75, 1); LZ[0].data.shadow_soft_size = .1; C = Cam((0, (.10, -5.0, 1.40), (.10, 0, 1.08), 62, (0, -.3, 1.0)))
    def pose(t):
        C(t); lg_ = t > .62; esconde(f, not lg_); s = 1 + .22 * SEN(t * 60); f.scale = (.9, .62 * s, .9); LZ[0].data.energy = (16 + 5 * SEN(t * 50)) * lg_; k = vai(t, .60, .76, 0, 1); T['raiz'].location.x = -.42 - .12 * k; cab(T, -6 * k, 0, treme(t, 44, 6) * (t > .8)); rosto(T, .7, .2, 0 if t > .7 else .12)
        for s_ in (1, -1): T['asas'][s_].rotation_euler = (R(-118 * k), 0, R(-s_ * 44 * k)); T['asas'][s_].location.z = .285 + .13 * k
        cab(V, 6, 4 * SEN(t * 8), 0); rosto(V, -.6, -.3, pisca(t, (1.1,), .24)); m_.location.z = .655 + .01 * SEN(t * 30); T['raiz'].location.z = .02 + .012 * abs(SEN(t * 40)) * k
    return pose


@cena('20', 33.64)
def c20():
    quintal(False, roupa=False, xf=2.4); V = vizinho((.30, .05, .02), 74, mira=(0, .3), cabeca=(-8, 0, 0), pose={s: [(s * .30, -.14, 1.16), (s * .28, -.22, 1.36), (s * .24, -.24, 1.50)] for s in (1, -1)}, boca='triste', palp=0); v = vo((-.70, -.10, .02), 74, (0, .2), (-4, 0, 0), {1: [(.30, -.24, .80), (.22, -.40, .92), (.10, -.46, 1.00)], -1: [(-.30, -.24, .74), (-.20, -.42, .80), (-.02, -.48, .90)]}, 'torta'); V_ = vassoura(e=1.05); po = poeira([(-.7, -.2), (.2, -.1), (-.4, -.2)]); m_, f = marica((0, 0, 0), 1.1); esconde(f); C = Cam((0, (0, -5.4, 1.30), (0, 0, 1.02), 60, (0, 0, .9)))
    def pose(t):
        C(t); x = -.34 + .36 * t; V['raiz'].location.x = x + .50 + 1.5 * max(0, t - 1.02); v['raiz'].location.x = x - .22; andar_j(V, t, 1, 26, 44); anda_vo(v, t, 26, 40); V['raiz'].location.z = .02 + .08 * abs(SEN(t * 26)); v['raiz'].location.z = .02 + .06 * abs(SEN(t * 26 + 1)); b = SEN(t * 24); aponta(V_, (x + .14, -.20, .98), (x + .55, -.25, 1.62 + .30 * b), 20); [setattr(q, 'rotation_euler', (R(18 * SEN(t * 30 + s)), 0, R(10 * SEN(t * 26)))) for s, q in V['bracos'].items()]
        m_.location = (x + .72, -.5, max(.10, 1.0 + 1.2 * t - 3.2 * t * t)); m_.rotation_euler = (t * 7, t * 5, 0); [sobe_po([p], (t * 2.2 + i * .33) % 1, 0, 1.3, .06, .9) for i, p in enumerate(po)]; [setattr(q[0], 'location', Vector((x - .45 - .15 * i, -.1, q[0].location.z))) for i, q in enumerate(po)]
    return pose


@cena('21', 35.15)
def c21():
    """Bico por dentro: um raio-x de lado, com os nervos acesos."""
    limpar(); PARES.clear(); tijolo('fundo', (0, 1.6, 1.5), (6, .1, 6), massa('#2D6FB3', digital=.3), .01); luz(False); g = vazio('bx', (.16, 0, 1.12), esc=.86); P_ = feltro(BRANCO); B1 = massa(BICO, digital=0, brilho=.6); B2 = massa('#A8431A', digital=0, brilho=.4)
    bolha('bxc', [((.55, 0, .12), (.62, .30, .62)), ((.42, 0, -.62), (.46, .28, .50))], P_, .024, 9, g, mao=.01); bolha('bxb', [((.06, 0, .06), (-.72, 0, -.10), .30, .045)], B1, .020, 7, g, mao=0); bolha('bxb', [((.06, 0, -.20), (-.50, 0, -.30), .17, .040)], massa('#E07F16', digital=0, brilho=.6), .018, 6, g, mao=0); bolha('bxd', [((.05, -.16, .06), (-.62, -.10, -.09), .22, .030)], B2, .016, 6, g, mao=0).scale = (1, .92, 1); ol = olho('ol1', (.44, -.26, .32), .17, g, (-.8, -.3), iris='#4A2A1A', pupila=.7); pl = palpebra('pg1', (.44, -.26, .32), (.17, .16, .19), P_, g, .02); PARES.append((ol, pl)); [bola('bxw', (.06 - .02 * k, -.12, -.56 - .13 * k), (.11, .08, .13), massa(CRISTA, digital=.3, brilho=.5), g) for k in range(2)]
    em = [emissao('#FFE23C', 1.0), emissao('#FF5A3C', 1.0)]; N_ = []
    for k, (p, r) in enumerate((([(.40, -.33, .02), (.10, -.375, .06), (-.20, -.330, .02), (-.44, -.265, -.045), (-.60, -.215, -.085)], .017), ([(.10, -.375, .06), (-.06, -.355, .15), (-.24, -.320, .115)], .012), ([(-.02, -.370, .045), (-.16, -.345, -.075), (-.32, -.305, -.095)], .012), ([(-.20, -.335, .02), (-.34, -.300, .060), (-.46, -.262, .020)], .010), ([(-.44, -.270, -.045), (-.54, -.235, -.030), (-.62, -.205, -.055)], .009))): N_.append(rolinho('nervo', p, r, em[0], g, raios=[1.2] + [1] * (len(p) - 2) + [.5]))
    PU = [bola('pulso', (0, 0, 0), .034, em[1], g, seg=16) for _ in range(4)]; RA = [tijolo('raioz', (-.80 + .02 * k, -.2, -.10 + (k - 1) * .20), (.20, .03, .035), massa('#FFE23C', digital=0), .008, (0, (k - 1) * 28, 0), g, torto=0) for k in range(3)]; C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.08), 60, (0, -.3, 1.1))); TR = [(.40, -.35, .02), (.10, -.395, .06), (-.20, -.350, .02), (-.44, -.285, -.045), (-.60, -.235, -.085)]
    def pose(t):
        C(t); em[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .8 + .5 * (int(t * 8) % 2); g.location.x = .16 + .012 * treme(t, 60) * (t > .5)
        for i, o in enumerate(PU): u = 1 - (t * 1.6 + i / 4) % 1; a = u * 3.999; k = int(a); o.location = Vector(TR[k]).lerp(Vector(TR[k + 1]), a - k)
        [setattr(o, 'hide_render', int(t * 9) % 2 == 1) for o in RA]; piscar(pl, 0 if t > .4 else .1); mirar(ol, -.8, -.3)
    return pose


@cena('22', 36.91)
def c22():
    dia_g((-.64, 2.36)); ninho((.10, -.25, .02), 1.30, teto=False); v = vo((.05, .55, .02), 0, (0, -.6), (14, 0, 0), {1: [(.30, -.20, .84), (.24, -.44, .92), (.12, -.60, .98)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}, 'feliz'); o = ovo_madeira((0, 0, 0), 1.45); T = galinha((-.70, -.55, .02), 48, e=1.10, palp=.24, mira=(.6, .5)); br = raios_luz(-.20, .52, 9, .34); C = Cam((0, (0, -4.7, 1.45), (0, 0, .98), 60, (0, -.3, .8)))
    def pose(t):
        C(t); q = min(1, max(0, (t - .95) / .32)); o.location = (.20 - .10 * q, -.20 - .22 * q, .90 - .48 * q * q); o.rotation_euler = (R(-8), R(8 * SEN(t * 5) * (1 - q)), R(20)); v['bracos'][1].rotation_euler = (R(14 * vai(t, .8, 1.0, 0, 1)), 0, 0); k = vai(t, 1.30, 1.45, 0, 1) - vai(t, 2.2, 2.5, 0, 1); gira_raios(br, t, .10, -.30, .44, .55, k); cab(v, 14 + 5 * q, 0, -6 + 8 * SEN(t * 3)); rosto(v, 0, -.7, pisca(t, (.6, 1.9), .36)); cab(T, -8 * (t < 1), 0, 0); rosto(T, .6, .6 - .7 * q, pisca(t, (.4, 1.7), .24)); T['cabeca'].location.y = -.130 - .06 * q
    return pose


@cena('23', 39.60)
def c23():
    dia_g(None); o = ovo_madeira((0, -.62, .33), 2.05); palha((0, -.55, .02), (.60, .42), .15, 60, semente=5); T = galinha((0, .52, .02), 0, e=2.0, palp=.30); E_ = [estrela((0, 0, 0), .16) for _ in range(3)]; T2 = [letras(x, (0, 0, 0), .20, massa('#FFFFFF', digital=0), FONTE, (84, 0, 0), .016) for x in ('TOC', 'TOC')]; cu = bolha('band', [((-.030, 0, 0), (.030, 0, 0), .016, .016)], massa('#F0B48C', digital=.4), .005, 3, T['cabeca'], loc=(0, -.150, .030), rot=(-12, 0, 24), mao=0); C = Cam((0, (0, -4.4, 1.35), (0, 0, .95), 60, (0, -.3, .9)))
    def pose(t):
        C(t); k = max(bica(T, t, a, .26, 58, .22) if a < t < a + .26 else 0 for a in (.58, 1.04)); k or bica(T, 0, 9)
        for i, a in enumerate((.70, 1.16)): u = (t - a) / .34; E_[i].location = ((-.22, .24)[i], -.90, .70); E_[i].scale = (max(.001, .16 * SEN(M.pi * min(1, max(0, u)))),) * 3; esconde(E_[i], not 0 < u < 1); z_ = cai(t, a, .2) * (t < a + .55); T2[i].scale = (max(.001, z_),) * 3; T2[i].hide_render = z_ <= 0; T2[i].location = ((-.46, .46)[i], -.5, 1.22 + .10 * i); T2[i].rotation_euler = (R(84), R((-12, 12)[i]), 0)
        o.rotation_euler = (R(-6), R(7 * SEN((t - .7) * 40) * max(0, 1 - (t - .7) * 4) * (t > .7) + 9 * SEN((t - 1.16) * 40) * max(0, 1 - (t - 1.16) * 4) * (t > 1.16)), 0); esconde(E_[2]); f = t > 1.62; cu.hide_render = not f; f and cab(T, 0, 12 * vai(t, 1.62, 1.8, 0, 1), treme(t, 50, 3)); rosto(T, 0, -.5 if not f else 0, (.30, .30) if not f else (.55, .10)); bico(T, 16 if f else 0)
    return pose


@cena('24', 42.09)
def c24():
    dia_g(None); L = apelido('PEGADINHA', 2.02, -.30, .250); T = galinha((0, -.05, .02), 0, e=1.75, palp=.52, boca='aberta'); o = ovo_madeira((.44, -.52, .17), 1.35); J = juninho((-.60, .62, .02), 24, (.5, -.2), (6, 0, 0), {-1: [(-.30, -.16, .98), (-.26, -.34, 1.08), (-.16, -.42, 1.16)], 1: [(.30, -.16, .98), (.24, -.34, 1.08), (.04, -.44, 1.16)]}, 'feliz', .30); ES = [estrela((0, 0, 0), .075, '#FFD23C', 5) for _ in range(5)]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.08), 62, (0, -.2, .8)))
    def pose(t):
        C(t); cair(L, t, .46, .024); cab(T, 0, 12 * SEN(t * 5), 0); rosto(T, .5 * M.cos(t * 9), .5 * SEN(t * 9), (.52, .20)); [(setattr(e, 'location', (CO(t * 5 + i * 1.256) * .32, -.15 + SEN(t * 5 + i * 1.256) * .20, 1.50)), setattr(e, 'rotation_euler', (0, t * 4, 0))) for i, e in enumerate(ES)]; J['raiz'].location.z = .02 + .04 * abs(SEN(t * 14)); cab(J, 6 + 5 * SEN(t * 28), 0, 0); T['raiz'].rotation_euler = (0, R(3 * SEN(t * 5)), 0)
    return pose


# ---------- 43 a 55 s: a casca fina, o cálcio, a blindagem ----------
@cena('25', 43.38)
def c25():
    dia_g((-.62, 2.36)); tijolo('prat', (0, -.10, .42), (1.75, .62, .10), massa('#A9623F'), .03); [tijolo('pratp', (s * .74, -.10, .19), (.10, .50, .38), massa('#8A4E30'), .02) for s in (1, -1)]; O1, O2, R_ = [], [], []
    for i, x in enumerate((-.54, 0, .54)): palha((x, -.20, .47), (.25, .20), .08, 26, semente=i + 1); O1.append(ovo((x, -.24, .70), 1.42)[0]); b, r = ovo((x, -.24, .70), 1.42, trinca=3); O2.append(b); R_.append(r)
    T = [galinha((x, .72, .02), 0, cor_=c, colar=q, e=1.52, leve=c != BRANCO, palp=.16) for x, c, q in ((-.56, AMIGAS['mel'], None), (0, BRANCO, '#F2668B'), (.56, AMIGAS['cinza'], None))]; TC = [letras('CREC', (x, -.42, 1.40), .165, massa('#E8293B', digital=0, brilho=.6), FONTE, (84, 0, 0), .014) for x in (-.54, 0, .54)]; C = Cam((0, (0, -4.6, 1.40), (0, 0, .98), 62, (0, -.2, .9)))
    def pose(t):
        C(t)
        for i, a in enumerate((1.62, 2.02, 2.42)):
            c = t >= a; esconde(O1[i], c); esconde(O2[i], not c); [setattr(o, 'hide_render', not c or t < a + .05 * j) for j, o in enumerate(R_[i])]; u = max(0, 1 - abs(t - a - .06) * 7); O1[i].scale = O2[i].scale = (1.42 * (1 + .08 * u), 1.42, 1.42 * (1 - .10 * u)); k = cai(t, a, .2) * (t < a + .5); TC[i].scale = (max(.001, k),) * 3; TC[i].hide_render = k <= 0
            cab(T[i], vai(t, a, a + .1, 0, 22), 0, 0) if t > .8 else cab(T[i], -4, 6 * SEN(t * 11 + i), 0); rosto(T[i], 0, -.8 * (t > a) + .2 * (t < .8), 0 if t > a else .16); T[i]['raiz'].location.z = .02 + pulo(t, .06 + .06 * i, .28, .10) + pulo(t, a, .2, .05); bico(T[i], 20 * (t > a))
    return pose


@cena('26', 46.62)
def c26():
    """Ovo de papel de caderno: o ventinho amassa, o dedo atravessa."""
    dia_g((.62, 2.36)); J = juninho((-.46, .30, .02), 22, (.5, -.1), (6, 0, 0), {1: [(.32, -.14, .92), (.34, -.36, .98), (.30, -.52, 1.04)], -1: [(-.32, -.02, .86), (-.34, -.08, .72), (-.26, -.12, .64)]}, 'reta', .14); g = vazio('papel', (.12, -.52, 1.16)); o, _ = ovo((0, 0, 0), 2.2, (0, 0, 0), g, '#FFFFFF', .15); LZ = massa('#6FA8E8', digital=0); VM = massa('#F0788A', digital=0)
    for k in range(6): z_ = -.066 + k * .026; r = -_pe(0, z_)[1] + .0004; rolinho('linha', [(CO(a) * r, SI(a) * r, z_) for a in [q * M.tau / 24 for q in range(24)]], .0018, LZ, o, fechado=True)
    rolinho('linha', [_pe(-.036, z_) for z_ in (-.07, -.03, .01, .05, .075)], .0020, VM, o); fu = bola('furo', (.03, -.172, .03), (.040, .016, .046), massa('#3A2A24', digital=0), g); T = galinha((.56, -.10, .52), -34, e=1.30, palp=.20, boca='aberta'); tijolo('poste', (.56, -.08, .26), (.40, .40, .50), massa('#A9623F'), .03); SO = [rolinho('vento', [(0, 0, 0), (-.08, 0, .02), (-.18, 0, -.01)], .010, massa('#FFFFFF', digital=0), raios=[.4, 1, .3]) for _ in range(4)]; C = Cam((0, (.05, -4.5, 1.45), (.05, 0, 1.12), 62, (0, -.4, 1.1)))
    def pose(t):
        C(t); s = t > .25; w = .5 + .5 * SEN(t * 24); a = (1 - vai(t, 1.35, 1.45, 0, 1)) * s; g.scale = (1 - .30 * w * a, 1, 1 + .10 * w * a); g.rotation_euler = (0, R(-14 * w * a), R(16 * SEN(t * 17) * a)); fu.hide_render = t < 1.5; [setattr(q, 'location', (.40 - .34 * ((t * 3 + i * .25) % 1), -.55, 1.04 + .09 * i)) for i, q in enumerate(SO)]; [setattr(q, 'hide_render', not a or (t * 3 + i * .25) % 1 > .8) for i, q in enumerate(SO)]; bico(T, 26 if a else 6); cab(T, 0, 0, 0); T['cabeca'].location.y = -.130 - .04 * a; rosto(J, .5, -.2, 0 if t > .3 else .14); cab(J, 6, 0, treme(t, 34, 3) * (t > 1.5)); boca(J, 'reta' if t < 1.4 else 'triste'); rosto(T, -.4, 0, .34 if a else .10)
    return pose


@cena('27', 48.85)
def c27():
    """A casca é uma parede de tijolo de cálcio."""
    dia_g(None, tabua=('#8FC7F2', '#7FBAE8')); L = []; BR_ = [massa(c, digital=.3) for c in ('#FFF6E4', '#F6DFC4', '#FFFDF5')]; gm = bola('gemab', (0, .10, .98), (.30, .10, .28), massa(GEMA, digital=0, brilho=.9)); bolha('clar', [((0, .16, .98), (.50, .06, .62))], massa('#FFFFFF', digital=0, brilho=.8), .03, 3); n = 0
    for k in range(10):
        z_ = .28 + k * .148; ly = 1 - ((z_ - .98) / .80) ** 2; w = .62 * M.sqrt(max(0, ly)) * (1 - .10 * (z_ - .98)); m_ = max(1, round(w * 2 / .30))
        for i in range(m_): x = (i - (m_ - 1) / 2) * (w * 2 / m_); q = tijolo('tjc', (x, -.10, z_), (w * 2 / m_ - .014, .12, .134), BR_[(i + k) % 3], .018, semente=n); L.append((q, k, i)); n += 1
    cl = letras('CÁLCIO', (-.04, -.19, 1.24), .235, massa('#E8506A', digital=0, brilho=.6), FONTE, (90, 0, 0), .02); T = galinha((.44, -.62, .02), -28, e=1.15, palp=.16, mira=(-.4, .5)); capacete(T['cabeca'], (0, .010, .100), (-6, 0, 0), .86); C = Cam((0, (0, -4.7, 1.30), (0, 0, .98), 62, (0, -.1, 1.0)))
    def pose(t):
        C(t); N_ = len(L)
        for i, (q, k, j) in enumerate(L): a = .02 + .74 * i / N_; u = cai(t, a, .16); q.scale = (max(.001, u),) * 3; q.hide_render = u <= 0
        u = cai(t, .80, .24); cl.scale = (max(.001, u),) * 3; cl.hide_render = u <= 0; [asa(T, s, 40 + 36 * SEN(t * 26 + s) if s == -1 else 0) for s in (1, -1)]; cab(T, -12, 0, 8 * SEN(t * 9)); rosto(T, -.4, .5, .16)
    return pose


@cena('28', 50.29)
def c28():
    dia_g((-.64, 2.38)); tijolo('banc', (0, -.35, .34), (1.45, .58, .66), massa('#A9623F'), .04); v = vo((0, .32, .02), 0, (0, -.7), (14, 0, 0), {1: [(.34, -.10, .92), (.30, -.26, 1.08), (.16, -.38, 1.16)], -1: [(-.34, -.18, .78), (-.36, -.36, .78), (-.28, -.44, .76)]}, 'torta'); mt = martelo(v['bracos'][1], (-.10, -.40, .40), (0, -38, 0)); mt.scale = (1.35,) * 3; co = concha((-.02, -.45, .685), 1.35, (0, 0, 10)); fa = farelo((-.02, -.45, .67), 1.3); P_ = lascas(14, ('#F4EEF8', '#C9D0DC', '#FFFFFF'), .020); c2 = [concha((x, -.40, .69), .80, (0, 0, r)) for x, r in ((-.52, 40), (.50, -30))]; E_ = estrela((-.02, -.62, .86), .22); C = Cam((0, (0, -4.7, 1.55), (0, 0, 1.06), 60, (0, -.3, .9)))
    def pose(t):
        C(t); h = 0
        for a in (.42, .90, 1.38): h = max(h, max(0, 1 - abs(t - a) / .15))
        v['bracos'][1].rotation_euler = (R(62 * h - 14), 0, 0); n = sum(t >= a for a in (.42, .90, 1.38)); co.scale = (1.35 * (1 - .22 * n),) * 3; esconde(co, n >= 3); fa.scale = (max(.001, 1.3 * (.35 * n)),) * 3; esconde(fa, n == 0); voa(P_, t * 1.0, (-.02, -.45, .72), 1.0, 2.2, n > 0 and h < .6); esconde(E_, h < .5); E_.scale = (.24 * h,) * 3; cab(v, 14 + 5 * h, 0, 0); rosto(v, 0, -.7, .36 if h < .5 else .60)
    return pose


def potao(loc, txt, hexa, e=1.0):
    g = vazio('potao', loc, esc=e); prato('ptf', (0, 0, .10), .235, .20, massa(hexa, digital=.3, brilho=.6), g, r2=.265, chanfro=.025); prato('pti', (0, 0, .195), .235, .012, massa('#5A3A28', digital=0), g, chanfro=.002); letras(txt, (0, -.262, .050), .098, massa('#FFFFFF', digital=0), FONTE, (84, 0, 0), .012, g); return g


@cena('29', 52.44)
def c29():
    dia_g((.62, 2.36)); potao((-.37, -.72, .02), 'RAÇÃO', '#E8506A', 1.18); [grao((-.37 + CO(i * 2.4) * .19 * M.sqrt(i / 22), -.72 + SI(i * 2.4) * .19 * M.sqrt(i / 22), .275), giro=i * 40, e=1.1) for i in range(22)]; potao((.37, -.72, .02), 'CONCHA', '#2D7FC1', 1.18); farelo((.37, -.72, .245), 1.55); T = galinha((.34, -.02, .02), 0, e=1.55, palp=.20); T2 = galinha((-.38, .05, .02), 0, cor_=AMIGAS['ruiva'], colar=None, e=1.40, leve=True, palp=.20); C = Cam((0, (0, -4.8, 1.30), (0, 0, .82), 62, (0, -.4, .6)))
    def pose(t):
        C(t); f = (t * 2.3) % 1; bica(T, f * .5, .02, .34, 66, .26); u = (t * 2.3 + .5) % 1; bica(T2, u * .5, .02, .34, 66, .26); rosto(T, 0, -.3, pisca(t, (.7,), .20)); rosto(T2, .7 * (.5 < t < .9), -.3, .20)
    return pose


def capa_ovo(o, e=1.0):
    """Capacete de soldado em cima do ovo."""
    g = vazio('capm', (0, 0, .030), o, (0, 0, 0), e); M_ = massa('#6E8B4A', digital=.4); bolha('cmc', [((0, 0, .030), (.082, .082, .070)), ((0, 0, .012), (.096, .098, .012))], M_, .006, 4, g, mao=0); rolinho('cmf', [(-.080, -.02, 0), (-.060, -.055, -.055), (0, -.074, -.085), (.060, -.055, -.055), (.080, -.02, 0)], .006, massa('#3E4F2A', digital=0), g); return g


@cena('30', 53.71)
def c30():
    dia_g(None); L = apelido('BLINDAGEM', 2.04, -.30, .246); o, _ = ovo((0, -.30, .56), 3.0); capa_ovo(o); OL = [olho('ol%d' % s, (s * .030, -.076, .008), .022, o, (0, .3), pupila=.7) for s in (1, -1)]; [PARES.append((e, palpebra('pp', (s * .030, -.076, .008), (.022, .021, .025), massa('#F6DFC4'), o, .30, -s * 16))) for e, s in zip(OL, (1, -1))]; rolinho('bco', [(-.018, -.0835, -.034), (0, -.0835, -.030), (.018, -.0835, -.034)], .0028, massa('#5A3A28', digital=0), o); palha((0, -.25, .02), (.60, .44), .24, 70, semente=2); m_ = martelo(None, (.80, -.35, 1.05)); m_.scale = (2.3,) * 3; E_ = estrela((.20, -.62, 1.02), .30); C = Cam((0, (0, -4.7, 1.25), (0, 0, 1.06), 62, (0, -.5, .7)))
    def pose(t):
        C(t); cair(L, t, .42, .024); k = max(max(0, 1 - abs(t - a) / .13) for a in (.24, .98)); b = max((max(0, 1 - (t - a) * 3.4) * SEN((t - a) * 34) if t > a else 0) for a in (.24, .98)); m_.rotation_euler = (0, R(16 - 66 * k), 0); esconde(E_, k < .45); E_.scale = (.36 * k,) * 3; o.rotation_euler = (R(-4), R(-5 * b), 0); [mirar(e, .6 if t < .2 else 0, .2) for e in OL]
    return pose


# ---------- 55 a 71 s: um ninho só, o hotel, o carro-forte ----------
def bando(n=6):
    """Modelos leves de cada cor; copia(T, loc, vira) faz as outras sem peso."""
    return [galinha((9, 9, 0), 0, cor_=c, colar=None, e=1.0, leve=True, palp=.18, boca=b) for c, b in list(zip((AMIGAS['ruiva'], AMIGAS['mel'], AMIGAS['preta'], AMIGAS['cinza'], BRANCO), ('aberta', 'reta', 'aberta', 'reta', 'reta')))[:n]]


@cena('31', 55.08)
def c31():
    dia_g((-.62, 2.62)); ninho((0, .30, .02), 1.05, teto=False); B = bando(5); L = []
    for i, (x, y, z_, v, e) in enumerate(((-.17, .22, .22, 14, 1.0), (.17, .22, .22, -14, 1.0), (-.20, .30, .74, 20, .92), (.18, .30, .74, -16, .92), (0, .26, 1.22, 0, .92), (0, .28, 1.70, 0, .80), (-.66, -.25, .02, 58, 1.05), (.66, -.25, .02, -58, 1.05), (-.52, .75, .02, 40, 1.10))): q = copia(B[i % 4], (x, y, z_), v); q['raiz'].scale = (e,) * 3; L.append((q, z_, i, e, v))
    T = galinha((0, -.70, .02), 180, e=1.15, palp=.1); T['cabeca'].rotation_euler = (0, 0, 0); C = Cam((0, (0, -5.4, 1.45), (0, 0, 1.12), 60, (0, 0, .9)))
    def pose(t):
        C(t)
        for q, z_, i, e, v in L:
            a = .10 + .10 * i; u = min(1, max(0, (t - a) / .20)); q['raiz'].location.z = z_ + (1.1 * (1 - u * u) if i < 6 else pulo(t, a, .24, .16) + pulo(t, a + .5, .24, .12)); esconde(q, i < 6 and u <= 0); w = SEN(t * 13 + i * 1.7); q['raiz'].rotation_euler = (0, R(4 * w), R(v)); q['raiz'].scale = (e, e, e * (1 - .10 * max(0, 1 - abs(t - a - .24) * 9))); [asa(q, s, 34 + 30 * SEN(t * 24 + i)) for s in (1, -1)] if u >= 1 else None; i > 5 or [esconde(p) for p in q['pernas'].values()]
        cab(T, 0, 0, vai(t, 1.10, 1.28, 0, -150)); rosto(T, 0, .2, .10); asa(T, 1, 20); asa(T, -1, 20)
    return pose


@cena('32', 57.12)
def c32():
    dia_g((.62, 2.36)); o, _ = ovo((0, -.62, .13), 1.15); q_ = ovo_quebrado((0, -.62, .02), 1.10); FU = [fumaca((0, 0, 0), 1.0) for _ in range(13)]; B = bando(4); L = [copia(B[i], (0, 0, 0), 0) for i in range(4)]; [q['raiz'].__setattr__('scale', (1.05,) * 3) for q in L]; PE_ = penas(10, '#FFFAF0'); P2 = penas(8, AMIGAS['ruiva'], 9); T = galinha((0, .1, .55), 0, e=1.25, palp=0, boca='aberta'); C = Cam((0, (0, -4.8, 1.25), (0, 0, .90), 62, (0, -.4, .7)))
    def pose(t):
        C(t); f = t < 1.52
        for i, o_ in enumerate(FU): a = i * M.tau / 13 + t * 5; r = .30 + .16 * SEN(t * 13 + i * 2.3); s = (3.1 + .9 * SEN(t * 17 + i)) * (f or max(0, 1 - (t - 1.52) * 4)); o_.location = (CO(a) * r * 1.15, .05 - .10 * (i % 3), .78 + SEN(a) * r); o_.scale = (max(.001, s),) * 3
        for i, q in enumerate(L): k = int(t * 9 + i * 2.6); a = k * 2.4 + i * 1.6; r = .46 if f else .62; q['raiz'].location = (CO(a) * r, .20, .60 + SEN(a) * r * .6) if f else ((-.66, -.30, .34, .70)[i], .55, .02); q['raiz'].rotation_euler = (0, max(-1.15, min(1.15, SEN(a * 1.7) * 1.2)), 0) if f else (0, 0, R((24, 10, -10, -24)[i])); [asa(q, s, 60 * (k % 2)) for s in (1, -1)]; f or (cab(q, 14, 0, 0), rosto(q, 0, -.7, 0))
        voa(PE_, t, (0, -.3, .9), 1.7, 1.8, t < 1.9); voa(P2, t + .3, (0, -.3, .8), 1.8, 1.7, t < 1.9)
        q = min(1, max(0, (t - 1.50) / .20)); T['raiz'].location = (0, -.42 if not f else .1, (.95 - .93 * q * q) if not f else -3); cab(T, 30 * (t > 1.95), 0, 0); rosto(T, 0, -.9 * (t > 1.95), 0); [asa(T, s, 70 if t < 1.75 else 24) for s in (1, -1)]; c = t > 1.70; esconde(o, c); esconde(q_, not c); q_.scale = (1.1 * (1 + .2 * max(0, 1 - (t - 1.7) * 7) * c),) * 2 + (1.1,)
    return pose


@cena('33', 59.66)
def c33():
    dia_g((-.62, 2.46)); N0 = ninho((-.62, .55, .02), .92, hexa='#E8506A'); N1 = ninho((.28, .55, .02), .92, hexa='#F4B92E', semente=2); N2 = ninho((.28, .55, .66), .92, hexa='#7A5BD0', semente=3); T = galinha((-.62, .48, .10), 6, pose='ninho', e=.98, palp=.2); J = juninho((-.34, -.42, .02), 66, (.4, .3), (-4, 0, 0), {1: [(.32, -.16, 1.10), (.30, -.32, 1.24), (.22, -.44, 1.30)], -1: [(-.30, -.16, .84), (-.22, -.34, .82), (-.10, -.44, .84)]}, 'feliz', .22); mt = martelo(J['bracos'][1], (.045, -.50, .28), (70, 0, 0)); mt.scale = (1.15,) * 3; po = [(fumaca((0, 0, 0)), x, z_) for x, z_ in ((-.05, .1), (.62, .1), (-.05, .75), (.62, .75))]; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.02), 60, (0, .2, .9)))
    def pose(t):
        C(t)
        for N_, a, z_ in ((N1, .42, .02), (N2, .98, .66)): k = cai(t, a, .24); N_.scale = (.92 * max(.001, k),) * 3; esconde(N_, k <= 0)
        for i, (o, x, z_) in enumerate(po): a = .42 if i < 2 else .98; u = min(1, max(0, (t - a) / .4)); o.location = (x + (-.2 if i % 2 == 0 else .2) * u, .1, z_ + .1 * u); o.scale = (max(.001, 1.5 * SEN(u * M.pi)),) * 3
        b = abs(SEN(t * 11)); J['bracos'][1].rotation_euler = (R(-6 + 34 * b), 0, 0); cab(J, 4 * b, 0, 0); rosto(J, .5, 0, pisca(t, (.7,), .22)); cab(T, 0, 0, 34); rosto(T, .6, .2, pisca(t, (.5, 1.3), .2))
    return pose


@cena('34', 61.40)
def c34():
    """Três dedos medem a altura da palha."""
    dia_g(None); tijolo('fundn', (0, .40, .62), (2.4, .05, 1.25), massa('#B93A54', digital=.4), .012); tijolo('basn', (0, .02, .10), (2.4, .80, .20), massa('#E8506A', digital=.5), .014); [palha((x, -.02, .20), (.52, .36), .34, 90, semente=k + 2, cava=.2) for k, x in enumerate((-.62, .10, .74))]; bolha('plz', [((-.9, .05, .30), (.9, .05, .30), .17, .17)], massa(PALHA[1], digital=0), .02, 4, mao=.02); g = vazio('mao3', (-.30, -.60, .42)); PL = massa('#DDA27C', sss=.2)
    bolha('mao3', [((-.30, 0, 0), (.150, .085, .150)), ((-.30, 0, 0), (-.80, .05, .10), .095, .110), *[((-.22, -.01, z_), (.20, -.02, z_ * 1.02), .050, .043) for z_ in (-.095, 0, .095)], ((-.30, -.03, .10), (-.16, -.06, .20), .046, .036)], PL, .010, 6, g, mao=.004); [bola('unhj', (.205, -.052, z_), (.022, .018, .024), massa('#F4C9AE', digital=0, brilho=.6), g, seg=14) for z_ in (-.097, 0, .097)]; rolinho('manj', [(-.78, .05 + CO(a) * .13, .10 + SI(a) * .13) for a in [k * M.tau / 14 for k in range(14)]], .035, massa(CRISTA, digital=0), g, fechado=True)
    N_ = [letras(str(k + 1), (0, 0, 0), .145, massa('#E8293B', digital=0, brilho=.6), FONTE, (88, 0, 0), .016) for k in range(3)]; o, _ = ovo((.45, -.20, .66), 1.45, (0, 60, 0)); C = Cam((0, (0, -4.1, 1.05), (0, 0, .72), 62, (0, -.5, .5)))
    def pose(t):
        C(t); k = cai(t, .02, .24); g.location = (-1.4 + 1.16 * k, -.62, .43); [(setattr(n, 'location', (.10, -.72, .335 + .095 * i)), setattr(n, 'scale', (max(.001, .62 * cai(t, .30 + .20 * i, .18)),) * 3), setattr(n, 'hide_render', t < .30 + .20 * i)) for i, n in enumerate(N_)]; b = pulo(t, .98, .20, .07); o.location.z = .66 + b; o.rotation_euler = (0, R(60 + 20 * SEN(t * 5)), 0)
    return pose


@cena('35', 62.85)
def c35():
    dia_g(None); gx = vazio('hotel', (0, .45, .02)); NN = [ninho((x, 0, z_), .84, pai=gx, hexa=h, semente=k + 1) for k, (x, z_, h) in enumerate(((-.40, 0, '#E8506A'), (.40, 0, '#F4B92E'), (0, .60, '#7A5BD0')))]; H = [galinha((x, .36, z_ + .11), 0, pose='ninho', cor_=c, colar=q, e=.86, leve=c != BRANCO, palp=p) for x, z_, c, q, p in ((-.40, 0, AMIGAS['ruiva'], None, .98), (.40, 0, AMIGAS['mel'], None, .30), (0, .60, BRANCO, '#F2668B', .20))]; L = letreiro('HOTEL', (0, -.10, 1.72), .40, FONTE, (84, 0, 0))[1]; [bola('esth', ((k - 1) * .26, .0, 1.42 + .02), .01, massa(AMA, digital=0)) for k in range(0)]; ES = [estrela(((k - 1) * .24, -.10, 1.47), .062, '#FFD23C', 5) for k in range(3)]; tp = tijolo('tapete', (0, -.70, .012), (.62, 1.3, .022), massa('#C9242F', digital=.4), .008); pl = placa('LOTADO', (.46, -.62, .22), .095, .46, .17, rot=(-8, 0, -10)); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.04), 62, (0, .2, .8)))
    def pose(t):
        C(t); cair(L, t, .26, .035); [(setattr(e, 'scale', (max(.001, .085 * cai(t, .55 + .08 * i, .2)),) * 3), esconde(e, t < .55 + .08 * i)) for i, e in enumerate(ES)]; cab(H[0], 12 + 3 * SEN(t * 6), 0, 0); cab(H[1], 0, 0, 12 * SEN(t * 5)); T = H[2]; T['asas'][1].rotation_euler = (0, R(-96 - 26 * SEN(t * 20)), 0); cab(T, 0, 8 * SEN(t * 8), 0); rosto(T, 0, 0, pisca(t, (.6,), .2))
    return pose


@cena('36', 63.99)
def c36():
    dia_g(None, tabua=('#7A5BD0', '#6E50C4')); prato('ped', (0, -.55, .22), .26, .42, massa('#FFF6E4', digital=.3), r2=.21, chanfro=.03); palha((0, -.55, .43), (.25, .22), .07, 34, semente=4); o, _ = ovo((0, -.57, .66), 1.55, brilho=.85); br = raios_luz(1.10, 1.0, 14, 1.9, '#FFE27A'); T = galinha((0, .35, .02), 0, e=2.05, palp=0); ba = [bolha('baba', [((0, 0, 0), .024), ((0, 0, .02), (0, 0, .11), .017, .008)], liso('#BFE8FF', .05, 0, 1), .006, 3, T['cabeca'], loc=(s * .024, -.160, -.110), mao=0) for s in (1,)]; HE = [coracao((0, 0, 0), .001) for _ in range(2)]; C = Cam((0, (0, -4.4, 1.40), (0, 0, 1.00), 60, (0, -.1, 1.0)))
    def pose(t):
        C(t); gira_raios(br, t, 0, 1.10, 1.02, 1.9, vai(t, 0, .2, 0, 1), .8); o.location.z = .66 + .015 * SEN(t * 7); o.rotation_euler = (0, 0, t * 1.5); k = vai(t, .55, 1.2, 0, 1); T['cabeca'].location = (0, -.130 - .05 * k, .430 - .03 * k); cab(T, 10 * k, 5 * SEN(t * 3), 0); rosto(T, 0, -.65, 0 if not 1.5 < t < 1.6 else 1); [setattr(b, 'scale', (1, 1, .25 + 1.3 * vai(t, .8, 2.2, 0, 1))) for b in ba]; bico(T, 14 * k); [T['asas'][s].__setattr__('rotation_euler', (R(-60 * k), R(-s * 8), R(-s * (20 + 6 * SEN(t * 22)) * k))) for s in (1, -1)]
    return pose


@cena('37', 66.42)
def c37():
    """Três viagens: de manhã, ao meio-dia e de tarde (o sol anda na janela)."""
    dia_g(None); ninho((.30, .42, .02), 1.02, hexa='#E8506A'); v = vo((-.42, .05, .02), 40, (.4, -.4), (8, 0, 0), {1: [(.34, -.16, .74), (.32, -.38, .72), (.26, -.50, .72)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}, 'feliz'); ce, OV = cesta((.32, -.52, .30), 1.05, v['raiz'], n=7); so_ = vazio('sol', (0, 1.42, 2.0)); bola('sold', (0, 0, 0), (.16, .03, .16), emissao('#FFD23C', 1.0), so_); [tijolo('solr', (SEN(a) * .23, 0, CO(a) * .23), (.03, .02, .09), emissao('#FFB52E', 1.0), .008, (0, math.degrees(a), 0), so_, torto=0, cortes=0) for a in [k * M.tau / 10 for k in range(10)]]; N_ = [letras(str(k + 1) + 'x', (.36, -.30, 1.46), .62, massa(('#E8506A', '#F28A1C', '#7A5BD0')[k], digital=0, brilho=.6), FONTE, (86, 0, 0), .04) for k in range(3)]; o, _ = ovo((.42, .30, .24), .95); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.08), 60, (0, 0, .9)))
    def pose(t):
        C(t); a = min(2, max(0, int((t - .72) / .52))) if t > .72 else 0; u = (t - .72) / .52 - a if t > .72 else t / .72; X = (-.62, 0, .62); k = vai(u, 0, .45, 0, 1); x = X[a] if t < .72 or a == 0 else X[a - 1] + (X[a] - X[a - 1]) * k; so_.location = (x, 1.42, 2.36 - .34 * (x / .62) ** 2); so_.rotation_euler = (0, t * 2, 0)
        q = pulo(u, .05, .6, 1); v['raiz'].location.x = -.52 + .16 * q; anda_vo(v, t, 20, 20); v['raiz'].location.z = .02 + .03 * abs(SEN(t * 20)); cab(v, 8 + 6 * q, 0, 0); rosto(v, .5, -.5, .36); [esconde(p, i >= 2 + 2 * a + (u > .5) * 1) for i, p in enumerate(OV)]; esconde(o, u > .45); [(setattr(n, 'hide_render', i != a or t < .10), setattr(n, 'scale', (max(.001, cai(u, .10, .3)),) * 3)) for i, n in enumerate(N_)]
    return pose


@cena('38', 69.22)
def c38():
    quintal(False, roupa=False, cob=False, xf=2.4); L = apelido('CARRO-FORTE', 2.04, -.40, .228); g, R_ = carroforte((.16, .25, .02), 1.34); ce, OV = cesta((.30, -.05, .90), .80, g, alca=False); v = vo((-.46, -.50, .02), 0, (0, 0), (0, 0, 0), 'cintura', 'reta', sol=True); v['raiz'].scale = (.92,) * 3; T = [galinha((x, -.70, .02), a, cor_=c, colar=q, e=.95, leve=c != BRANCO, palp=.42) for x, a, c, q in ((.12, 4, BRANCO, '#F2668B'), (.62, -8, AMIGAS['preta'], None))]; oc = [oculos_sol(q['cabeca'], -.128, .066, .92) for q in T]; C = Cam((0, (0, -5.4, 1.30), (0, 0, 1.08), 62, (0, -.4, .8)))
    def pose(t):
        C(t); cair(L, t, .68, .02); k = 1 - (1 - min(1, t / .55)) ** 2; g.location.x = 2.5 - 2.34 * k; g.location.z = .02 + .008 * SEN(t * 50); [setattr(r, 'rotation_euler', (0, 7 * k, 0)) for r in R_]; cab(v, 0, 0, 14 * SEN(t * 3)); [cab(q, 0, 0, (20, -20)[i] * SEN(t * 4)) for i, q in enumerate(T)]; v['raiz'].location.z = .02
    return pose


# ---------- 71 a 84 s: a paz, o sumiço, a cobra ----------
@cena('39', 70.88)
def c39():
    dia_g((.66, 2.40)); g = vazio('cal', (-.34, 1.40, 1.72)); tijolo('clb', (0, 0, 0), (.98, .04, .92), massa('#FFFDF5', digital=.3), .012, pai=g); tijolo('clt', (0, -.012, .37), (.98, .05, .20), massa(CRISTA, digital=.3), .012, pai=g); letras('SEMANA', (0, -.045, .330), .105, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .010, g); V_ = []
    for k in range(7): x, z_ = (-.33 + .22 * (k % 4) + .11 * (k > 3), .10 - .30 * (k // 4)); tijolo('cld', (x, -.022, z_), (.19, .015, .24), massa('#6CC6B4', digital=0), .008, pai=g, torto=0, cortes=0); c_ = ovo((x, -.045, z_), .62, (0, 0, 0), g)[0]; c_.scale = (.8, .25, .8); V_.append(c_)
    mesona(-.35, .36, 1.7); BD = [ovo((x, y, .50), .92, (0, 0, i * 30), None, ('#F6DFC4', '#FFF6E4', '#E9C39B')[i % 3])[0] for i, (x, y) in enumerate([(a * .17, b) for b in (-.50, -.28) for a in (-3, -2, -1, 0, 1, 2, 3)])]; T = [galinha((x, .32, .02), -x * 14, cor_=c, colar=q, e=1.55, leve=c != BRANCO, palp=.16) for x, c, q in ((-.60, AMIGAS['ruiva'], None), (.02, BRANCO, '#F2668B'), (.62, AMIGAS['cinza'], None))]; C = Cam((0, (0, -5.2, 1.50), (0, 0, 1.12), 60, (0, 0, .9)))
    def pose(t):
        C(t); [(setattr(c, 'scale', (max(.001, .8 * cai(t, .55 + .15 * i, .18)), .25, max(.001, .8 * cai(t, .55 + .15 * i, .18)))), esconde(c, t < .55 + .15 * i)) for i, c in enumerate(V_)]; [(setattr(o, 'scale', (max(.001, .92 * cai(t, .55 + .07 * i, .18)),) * 3), esconde(o, t < .55 + .07 * i)) for i, o in enumerate(BD)]
        for i, q in enumerate(T): cab(q, -8, 6 * SEN(t * 4 + i), 0); rosto(q, 0, .1, pisca(t, (.5 + .3 * i, 1.8), .16)); q['raiz'].location.z = .02 + pulo(t, .06 + .06 * i, .3, .10) + pulo(t, 1.75 + .06 * i, .3, .10)
    return pose


@cena('40', 73.42)
def c40():
    sala((-.62, 2.34), None, False); J = juninho((-.22, .10, .02), 16, (.2, .6), (-10, 0, 0), {1: [(.32, -.18, .90), (.34, -.40, .92), (.32, -.54, .94)], -1: [(-.32, -.02, .86), (-.34, -.08, .72), (-.26, -.12, .64)]}, 'feliz', .14); ch = bolha('chef', [((0, .02, .30), (.17, .17, .13)), ((-.09, .02, .36), .10), ((.09, .02, .36), .10), ((0, .01, .255), (0, .01, .30), .135, .140)], massa('#FFFFFF', digital=.3), .012, 6, J['cabeca'], loc=(0, 0, .04), mao=.004); f = frigideira((0, 0, 0), (0, 0, 0), .95); om = omelete((0, 0, 0), .92); T = [galinha((x, y, .02), v, cor_=c, colar=q, e=1.10, leve=c != BRANCO, palp=0, boca='aberta', mira=m_) for x, y, v, c, q, m_ in ((.62, -.35, -36, BRANCO, '#F2668B', (-.4, .6)), (.70, .55, -36, AMIGAS['ruiva'], None, (-.5, .5)), (-.72, -.50, 34, AMIGAS['mel'], None, (.5, .6)))]; C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.08), 60, (0, -.3, 1.0)))
    def pose(t):
        C(t); q = J['raiz'].matrix_world @ Vector((.29, -.82, .97)); b = 14 * SEN(max(0, min(1, (t - .20) / .24)) * M.pi) + 10 * SEN(max(0, min(1, (t - 1.12) / .22)) * M.pi); f.location = q + Vector((0, 0, .04 * SEN(t * 7))); f.rotation_euler = (R(b), 0, R(16)); u = min(1, max(0, (t - .32) / .78)); om.location = (q.x, q.y, q.z + .045 + (2.9 * u * (1 - u)) * .92 + (0 if u else 0)); om.rotation_euler = (R(360 * u), 0, R(16)); J['bracos'][1].rotation_euler = (R(b * .8), 0, 0); rosto(J, .3, .8 * SEN(M.pi * u), .10); cab(J, -6 - 14 * SEN(M.pi * u), 0, 0)
        for i, p in enumerate(T): cab(p, -20 * SEN(M.pi * u), 0, treme(t, 40, 3) * (t > .9)); rosto(p, p and (-.4, -.5, .5)[i], .1 + .9 * SEN(M.pi * u), 0); [asa(p, s, 50 * (t > 1.0) + 16 * SEN(t * 30 + i) * (t > 1.0)) for s in (1, -1)]
    return pose


@cena('41', 75.28)
def c41():
    noite_g((-.62, 2.34)); ninho((-.12, -.12, .02), 1.20, teto=False, hexa='#E8506A'); o, _ = ovo((-.12, -.36, .38), 1.30); T = [galinha((x, .80, .52), 0, pose='ninho', cor_=c, colar=q, e=1.15, leve=c != BRANCO, palp=.98, cabeca=(14, 0, 0)) for x, c, q in ((-.62, AMIGAS['mel'], None), (0, BRANCO, '#F2668B'), (.62, AMIGAS['ruiva'], None))]; tijolo('pratl', (0, .85, .27), (2.1, .55, .50), massa('#8A4E30'), .03); SB = massa('#26304F', digital=0, brilho=.2); s_ = bolha('sombra', [((0, 0, 0), (.42, 0, .02), .075, .070), ((.42, 0, .02), (.85, 0, -.04), .070, .060), ((.85, 0, -.04), (1.4, 0, .02), .060, .045), ((-.05, 0, .01), (.13, .06, .085))], SB, .014, 6, mao=0); Z = zzz((0, 0, 0), 3, .15); lu = area((1.8, -2.4, 1.2), (0, 0, .4), .8, 30, '#bcd0ff'); q_ = letras('?!', (-.12, -.42, .56), .36, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.7, 1.35), (0, 0, .92), 62, (0, -.3, .6)))
    def pose(t):
        C(t); k = vai(t, .55, 1.10, 0, 1) - vai(t, 1.32, 1.62, 0, 1); s_.location = (1.35 - 1.12 * k, -.62, .50 + .02 * SEN(t * 13)); s_.rotation_euler = (0, R(-6 + 5 * SEN(t * 9)), 0); g_ = t > 1.18; esconde(o, g_); o.rotation_euler = (0, R(8 * SEN(t * 30) * (.95 < t < 1.18)), 0); [cab(q, 14 + 3 * SEN(t * 4 + i), 0, 0) for i, q in enumerate(T)]; sobe_z(Z, t, (.12, .5, 1.36), .5, .5); u = cai(t, 1.66, .22); q_.scale = (max(.001, u),) * 3; q_.hide_render = u <= 0; [piscar(p, .98 if t < 1.70 or i else .10) for i, p in enumerate(T[1]['palp'])]
    return pose


@cena('42', 77.54)
def c42():
    dia_g((-.62, 2.44)); tijolo('banq', (0, .18, .17), (2.0, .46, .32), massa('#A9623F'), .03); X = (-.62, -.21, .21, .62); T = [galinha((x, .10, .33), 0, cor_=c, colar=q, e=1.10, leve=c != BRANCO, palp=.12, boca='aberta') for x, c, q in zip(X, (AMIGAS['ruiva'], BRANCO, AMIGAS['preta'], AMIGAS['mel']), (None, '#F2668B', None, None))]; J = juninho((-.8, -.62, -.22), 152, (.3, 0), (0, 0, 0), {-1: [(-.32, -.18, .98), (-.30, -.40, 1.04), (-.24, -.54, 1.08)], 1: [(.32, -.02, .86), (.34, -.08, .72), (.26, -.12, .64)]}, 'reta', .16); lp = lupa((0, -.42, 1.06), .17); BZ = [estrela((x + .05, -.16, .84), .05, '#FFFFFF', 4) for x in X]; C = Cam((0, (0, -4.8, 1.35), (0, 0, .98), 62, (0, .1, .9)))
    def pose(t):
        C(t); u = min(1, t / .95); x = -.72 + 1.40 * u; J['raiz'].location.x = x - .34; esconde(J, True); lp.location = (x, -.42, .99 + .02 * SEN(t * 12)); lp.rotation_euler = (0, R(14), 0)
        for i, q in enumerate(T): d = abs(x - X[i]); cab(q, -10 * (d < .3), 0, 0); rosto(q, max(-1, min(1, (x - X[i]) * 1.4)), .1, .12); bico(q, 20 if d < .26 else 6); a = x > X[i]; k = max(0, SEN(M.pi * min(1, max(0, (x - X[i]) / .5)))); BZ[i].scale = (max(.001, .10 * k),) * 3; esconde(BZ[i], not k); BZ[i].rotation_euler = (0, t * 6, 0)
    return pose


@cena('43', 78.65)
def c43():
    dia_g((-.62, 2.44)); ninho((0, .02, .02), 1.42, teto=False, semente=7); v = vo((.0, .88, .02), 0, (0, -.7), (12, 0, 0), {s: [(s * .38, -.12, .72), (s * .44, -.26, .70), (s * .50, -.34, .78)] for s in (1, -1)}, 'reta'); T = [galinha((s * .74, -.42, .02), -s * 38, cor_=c, colar=q, e=1.15, leve=c != BRANCO, palp=.10, mira=(-s * .4, .3)) for s, c, q in ((-1, BRANCO, '#F2668B'), (1, AMIGAS['ruiva'], None))]; C = Cam((0, (0, -4.8, 1.50), (0, 0, .96), 60, (0, 0, .8)))
    def pose(t): C(t); k = vai(t, .30, .48, 0, 1); [asa(q, s, 54 * k + 5 * SEN(t * 16)) for q in T for s in (1, -1)]; [cab(q, 0, (12, -12)[i] * k, 0) for i, q in enumerate(T)]; [q['raiz'].__setattr__('scale', (1.15, 1.15, 1.15 * (1 + .04 * k))) for q in T]; cab(v, 12, 0, 10 * SEN(t * 5)); rosto(v, .5 * SEN(t * 5), -.7, pisca(t, (.8,), .36)); [setattr(q, 'rotation_euler', (0, R(-s * 7 * k), 0)) for s, q in v['bracos'].items()]
    return pose


def corpo_cobra(y=.0, z=.10, n=9, x0=-1.7, x1=1.7, a=.16, f=2.2): return [(x0 + (x1 - x0) * i / (n - 1), y + a * SEN(i / (n - 1) * M.tau * f), z) for i in range(n)]


@cena('44', 79.95)
def c44():
    """Só um pedaço comprido passa pela frente, com um calombo em forma de ovo. Sem cabeça."""
    noite_g((-.62, 2.36)); K = cobra(corpo_cobra(-.62, .13, 13, -3.4, 3.4, .10, 3.0), .115, mira=(0, 0)); esconde(K['cabeca']); [setattr(q, 'location', (q.location.x, q.location.y, q.location.z)) for q in K['raiz'].children]; ninho((0, .42, .02), 1.15, teto=False); T = [galinha((s * .62, .55, .02), -s * 20, cor_=c, colar=q, e=1.35, leve=c != BRANCO, palp=0, mira=(-s * .3, -.6)) for s, c, q in ((-1, BRANCO, '#F2668B'), (1, AMIGAS['mel'], None))]; C = Cam((0, (0, -4.7, 1.25), (0, 0, .84), 62, (0, -.4, .5)))
    def pose(t): C(t); K['raiz'].location.x = -.55 + .42 * t; calombo(K, .60 - .085 * t, 1.0 + .06 * SEN(t * 9)); [(cab(q, 10, 0, treme(t, 44, 3)), rosto(q, (.7, -.7)[i] * (1 - t / 1.4), -.8, 0), bico(q, 14)) for i, q in enumerate(T)]
    return pose


@cena('45', 82.42)
def c45():
    noite_g((-.66, 2.36)); K = cobra([(1.9, .75, .10), (1.5, .55, .10), (1.05, .75, .10), (.62, .62, .12), (.34, .60, .30), (.32, .55, .70), (.24, .42, 1.10), (.16, .20, 1.36)], .100, palp=.50, mira=(-.4, -.6)); T = galinha((-.18, -.45, .02), 0, e=1.75, palp=0); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.06), 62, (0, -.4, 1.0)))
    def pose(t): C(t); n = SEN(t * 17); cab(T, 0, 0, 22 * n * (t < .74)); rosto(T, .5 * n if t < .74 else .7, 0 if t < .74 else .9, 0); [T['asas'][s].__setattr__('rotation_euler', (R(-30), R(-s * (50 + 20 * n)), 0)) for s in (1, -1)]; k = vai(t, .30, .85, 0, 1); K['raiz'].location.z = -1.5 + 1.5 * k; lingua(K, t, 3.4); K['cabeca'].rotation_euler = (R(12), R(5 * SEN(t * 6)), R(-14)); bico(T, 20 * (t > .74))
    return pose


@cena('46', 83.41)
def c46():
    noite_g(None); K = cobra([(-1.2, 1.0, .1), (-.5, .9, .1), (.2, 1.0, .12), (.5, .85, .2), (.34, .70, .55), (.05, .45, .85), (0, .10, .98)], .215, palp=.36, mira=(0, 0), chapeu=False); C = Cam((0, (0, -4.0, 1.20), (0, 0, 1.08), 62, (0, -.3, 1.05))); fl = area((0, -3.0, 1.0), (0, 0, 1.0), 1.2, 60, '#fff0c0'); f_ = [tijolo('susto', (SEN(a) * .82, -.1, 1.10 + CO(a) * 1.10), (.045, .03, .24), massa(AMA, digital=0), .01, (0, math.degrees(a), 0), torto=0, cortes=0) for a in [k * M.tau / 12 for k in range(12)]]
    def pose(t): C(t); k = cai(t, 0, .20); K['raiz'].scale = (.55 + .45 * k,) * 3; K['raiz'].location.z = .12 * (1 - k); K['cabeca'].rotation_euler = (R(4), R(6 * SEN(t * 7)), 0); lingua(K, t + .1, 3.0); rosto(K, 0 if t < .7 else .6, 0, 0 if t < .30 else .40); [setattr(o, 'hide_render', t > .5 or int(t * 12) % 2 == 1) for o in f_]; fl.data.energy = 60
    return pose


# ---------- 84 a 95 s: o Biscoito, o bombeiro, a tela ----------
def enrolada(loc, e=1.0, r=.085, cab_=(0, -.16, .40), **k):
    """Cobra enrolada, cabeça em pé."""
    P_ = [(CO(a) * (.36 - .022 * i / 2), SI(a) * (.30 - .02 * i / 2), .075 + .0135 * i) for i, a in enumerate([j * M.tau / 9 for j in range(21)])]; return cobra(P_ + [(.10, .02, .36), (.02, -.04, .42), cab_], r, e=e, loc=loc, **k)


@cena('47', 84.66)
def c47():
    noite_g((-.62, 2.40)); T = caramelo((-.42, .15, .02), 66, palp=(.30, .30), pose='empe'); cp = prato('cone', (0, .02, .40), .125, .40, massa('#FFF6E4', digital=.3), T['cabeca'], r2=.012, chanfro=.004); prato('conea', (0, .02, .215), .150, .025, massa(CRISTA, digital=0), T['cabeca'], chanfro=.006); K = enrolada((.56, -.10, -.055), 1.0, palp=.10, mira=(-.7, .2)); calombo(K, .68, .92); ar = [tijolo('susto', (.13 + .03 * k, -.25, .86 + .16 * k), (.16, .03, .035), massa(AMA, digital=0), .008, (0, (1 - k) * 24, 0), torto=0, cortes=0) for k in range(3)]; area((-1.4, -2.4, 1.6), (.2, 0, .5), 1.0, 40, '#ffe7b0'); C = Cam((0, (0, -5.0, 1.25), (0, 0, .92), 62, (0, 0, .7)))
    def pose(t): C(t); k = pulo(t, .10, .26, .08) + pulo(t, .52, .26, .06); T['raiz'].location.z = .02 + k; abana(T, t, 16, 22); a = t > 1.05; cab(T, 4, 0, -58 * vai(t, 1.05, 1.25, 0, 1)); rosto(T, 0, 0, pisca(t, (1.6,), .34)); [setattr(o, 'hide_render', a or int(t * 9) % 2 == 1) for o in ar]; K['cabeca'].rotation_euler = (R(6), 0, R(-34)); lingua(K, t, 2.2); rosto(K, -.6, .2, .08 if t < 1 else .30)
    return pose


@cena('48', 86.73)
def c48():
    noite_g((.62, 2.40)); v = vo((-.46, .10, .02), 20, (.5, -.4), (6, 0, 0), {s: [(s * .36, -.10, .84), (s * .40, -.20, 1.00), (s * .34, -.24, 1.16)] for s in (1, -1)}, 'reta'); K = enrolada((.58, -.05, -.055), 1.0, palp=.44, mira=(-.7, .2)); calombo(K, .68, .92); fx = [tijolo('fxz', (-.10 + .19 * k, -.62, .025), (.13, .10, .02), massa(('#F4B92E', '#2A2431')[k % 2], digital=0), .006, (0, 0, 20), torto=0, cortes=0) for k in range(8)]; xm = xis((-.10, -.30, 1.42), .17); area((-1.4, -2.4, 1.6), (.2, 0, .5), 1.0, 34, '#ffe7b0'); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.00), 62, (0, 0, .8)))
    [setattr(o, 'hide_render', True) for o in fx]; esconde(xm)
    def pose(t): C(t); k = vai(t, .20, .50, 0, 1); v['raiz'].location.x = -.28 - .14 * k; [setattr(q, 'rotation_euler', (R(-8 * k), 0, R(4 * SEN(t * 9) * s))) for s, q in v['bracos'].items()]; cab(v, 6 - 8 * k, 0, 10 * SEN(t * 10) * (t > .55)); rosto(v, .6, -.4, pisca(t, (.9,), .30)); K['cabeca'].rotation_euler = (R(6), 0, R(-34 + 6 * SEN(t * 4))); lingua(K, t, 2.6); rosto(K, -.6, .3, .40)
    return pose


@cena('49', 88.28)
def c49():
    quintal(True, roupa=False, xf=2.2); area((0, -2.8, 1.2), (0, 0, .8), 1.2, 34, '#ffe2c0'); v = vo((-.42, .10, .02), 0, (0, 0), (0, 0, 6), {1: [(.36, -.06, .84), (.38, -.12, 1.04), (.265, -.09, 1.10)], -1: [(-.38, -.10, .72), (-.36, -.26, .66), (-.24, -.36, .68)]}, 'reta'); f = telefone((-.11, -.05, 1.14), (0, 8, 42), None, .60); J = juninho((.44, .42, .02), 0, (0, 0), (0, 0, 0), {s: [(s * .32, -.10, .86), (s * .28, -.26, .84), (s * .16, -.34, .86)] for s in (1, -1)}, 'triste', .02); T = galinha((.44, .02, .74), 0, pose='ninho', e=.95, palp=.02); A = [galinha((x, -.62, .02), vv, cor_=c, colar=None, e=1.0, leve=True, palp=.02) for x, vv, c in ((-.10, 10, AMIGAS['ruiva']), (.62, -10, AMIGAS['mel']))]; n_ = [letras(c, (-.18 + .24 * i, -.30, 1.86), .40, massa(('#E8506A', '#F4B92E', '#3FA9FF')[i], digital=0, brilho=.6), FONTE, (86, 0, 0), .03) for i, c in enumerate('193')]; C = Cam((0, (0, -5.2, 1.45), (0, 0, 1.14), 62, (0, 0, 1.0)))
    def pose(t):
        C(t); k = min(1, t / 1.0); x = 1.3 * (1 - k) ** 2; J['raiz'].location.x = .44 + x; T['raiz'].location.x = .44 + x; J['raiz'].location.z = .02 + .05 * abs(SEN(t * 18)) * (k < 1); T['raiz'].location.z = .74 + .05 * abs(SEN(t * 18)) * (k < 1); andar_j(J, t, k < 1, 18, 34); [(setattr(q['raiz'], 'location', Vector(((-.10, .62)[i] + x * 1.1, -.62, .02 + .08 * abs(SEN(t * 20 + i)) * (k < 1)))), bate_asa(q, t + i, 26, 26, 26) if k < 1 else [asa(q, s, 0) for s in (1, -1)], rosto(q, 0, 0, pisca(t, (1.5 + .2 * i,), .06))) for i, q in enumerate(A)]; rosto(J, 0, 0, pisca(t, (1.7,), .02)); cab(T, 0, 0, 10 * SEN(t * 6)); cab(v, 0, 0, 4 * SEN(t * 7)); rosto(v, .2, 0, pisca(t, (1.2, 2.1), .36)); [(setattr(o, 'scale', (max(.001, cai(t, 1.50 + .14 * i, .2)),) * 3), setattr(o, 'hide_render', t < 1.50 + .14 * i)) for i, o in enumerate(n_)]
    return pose


@cena('50', 90.83)
def c50():
    dia_g(None); fr = [prato('buraco', (x, 1.500, z_), r, .03, massa('#1E2A44', digital=0), rot=(90, 0, 0), chanfro=.004) for x, z_, r in ((-.42, 1.62, .20), (.40, 1.10, .17), (-.36, .92, .13))]; TL = []
    for (x, z_, r) in ((-.42, 1.62, .27), (.40, 1.10, .24), (-.36, .92, .19)):
        g = vazio('telag', (x, 1.462, z_)); m_ = liso('#D5DCE4', .3, .6); [rolinho('tlm', [(k * r / 5, 0, -r), (k * r / 5, 0, r)], .0052, m_, g) for k in range(-5, 6)]; [rolinho('tlm', [(-r, 0, k * r / 5), (r, 0, k * r / 5)], .0052, m_, g) for k in range(-5, 6)]; [tijolo('tlq', c, s_, massa('#A9623F', digital=.4), .008, pai=g, torto=0) for c, s_ in (((0, 0, r), (2 * r + .05, .03, .045)), ((0, 0, -r), (2 * r + .05, .03, .045)), ((r, 0, 0), (.045, .03, 2 * r)), ((-r, 0, 0), (.045, .03, 2 * r)))]; TL.append(g)
    v = vo((.05, .45, .02), 158, (0, .3), (-8, 0, 0), {1: [(.36, -.20, .96), (.32, -.34, 1.16), (.20, -.42, 1.26)], -1: [(-.34, -.16, .80), (-.30, -.34, .84), (-.20, -.44, .88)]}, 'reta'); mt = martelo(v['bracos'][1], (-.06, -.46, .50), (50, 0, 0)); T = [galinha((s * .66, -.55, .02), -s * 26 + 180, cor_=c, colar=q, e=1.15, leve=c != BRANCO) for s, c, q in ((-1, BRANCO, '#F2668B'), (1, AMIGAS['ruiva'], None))]; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.10), 62, (0, .9, 1.1)))
    def pose(t):
        C(t); A_ = (.55, 1.15, 1.75); [(setattr(g, 'scale', (max(.001, 1.5 - .5 * cai(t, a, .18) if t > a else 0),) * 3), esconde(g, t < a)) for g, a in zip(TL, A_)]; i = sum(t > a - .25 for a in A_); v['raiz'].location.x = (.05, -.02, .02, .0)[i]; v['raiz'].rotation_euler = (0, 0, R((158, 206, 150, 204)[i])); b = abs(SEN(t * 13)); v['bracos'][1].rotation_euler = (R(-10 + 30 * b), 0, 0); cab(v, -8, 0, 0); [cab(q, -14, 0, 8 * SEN(t * 5 + j)) for j, q in enumerate(T)]
    return pose


@cena('51', 93.58)
def c51():
    noite_g(None); L = apelido('PORTEIRO', 2.04, -.30, .292); tl = vazio('tl', (.44, -.05, 0)); m_ = liso('#E3E9F0', .3, .5); [rolinho('tlm', [(-.62 + k * .058, 0, .10), (-.62 + k * .058, 0, 1.52)], .0062, m_, tl) for k in range(0, 18)]; [rolinho('tlm', [(-.62, 0, .10 + k * .058), (.40, 0, .10 + k * .058)], .0062, m_, tl) for k in range(0, 25)]; [tijolo('tlq', c, s_, massa('#A9623F', digital=.4), .012, pai=tl) for c, s_ in (((-.11, 0, 1.55), (1.14, .06, .08)), ((-.11, 0, .07), (1.14, .06, .10)), ((-.65, 0, .80), (.08, .06, 1.52)))]
    K = cobra([(1.7, 1.2, .12), (1.1, 1.0, .12), (.5, 1.1, .12), (.15, .95, .25), (.30, .85, .62), (.36, .60, .88), (.36, .32, .92)], .150, palp=.20, mira=(-.4, -.3)); T = galinha((-.44, -.50, .02), 10, e=1.65, palp=.42); oculos_sol(T['cabeca'], -.128, .066, 1.0); [T['asas'][s].__setattr__('rotation_euler', (R(-92), 0, R(-s * 52))) for s in (1, -1)]; E_ = estrela((.36, -.16, 1.0), .16); C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.08), 62, (0, -.3, .9)))
    def pose(t): C(t); cair(L, t, .60, .022); k = max(max(0, 1 - abs(t - a) / .14) for a in (.24, .86)); K['raiz'].location.y = .12 * (1 - k) + .02; K['cabeca'].scale = (1 + .12 * k, 1 - .30 * k, 1 + .10 * k); E_.scale = (.18 * k,) * 3; esconde(E_, k < .4); tl.location.y = -.05 - .03 * k; rosto(K, -.4, -.2, .1 + .8 * k); cab(T, 0, 0, 30 * vai(t, .30, .48, 0, 1) - 30 * vai(t, .95, 1.1, 0, 1)); T['raiz'].location.z = .02
    return pose


# ---------- 95 a 100 s: a desculpa, a chamada, a emenda ----------
@cena('52', 94.87)
def c52():
    quintal(False); T = caramelo((-.36, .05, .02), 34, palp=(.40, .40)); J = juninho((.52, .22, -.24), -46, (-.4, .1), (4, 0, 0), {-1: [(-.32, -.16, .84), (-.26, -.40, .82), (-.14, -.52, .84)], 1: [(.32, -.16, .84), (.26, -.40, .82), (.14, -.52, .84)]}, 'triste', .10); b = vazio('bolo', (0, -.56, .92), J['raiz']); prato('blp', (0, 0, 0), .20, .02, massa('#FFFFFF', digital=0, brilho=.8), b, chanfro=.006); prato('blb', (0, 0, .07), .15, .12, massa('#E3A85A', digital=.3), b, chanfro=.03); [bola('gotach', (CO(a) * .09, SI(a) * .09 - .02, .135), (.018, .018, .012), massa('#F07A1E', digital=0), b, seg=12) for a in [k * M.tau / 7 for k in range(7)]]; osso((0, -.03, .20), .9, '#FFF6E4', b); [q.__setattr__('rotation_euler', (R(74), 0, 0)) for q in J['pernas'].values()]; pc = placa('FOI MAL', (.30, -.70, .17), .125, .56, .20, rot=(-10, 0, -8)); C = Cam((0, (0, -4.9, 1.25), (0, 0, .92), 62, (0, 0, .8)))
    def pose(t): C(t); k = vai(t, .80, 1.05, 0, 1); cab(T, -12 * k, 0, 62 * k * -1); rosto(T, .4 * (1 - k), 0, (.40, .40) if t < .8 else (.62, .62)); abana(T, t, 4, 4); cab(J, 6 + 4 * SEN(t * 6), 0, 0); rosto(J, -.4, 0, pisca(t, (.7, 1.6), .06)); J['bracos'][1].rotation_euler = J['bracos'][-1].rotation_euler = (0, 0, 0); b.location.z = .92 + .02 * SEN(t * 6); p = cai(t, 1.20, .24); pc.scale = (max(.001, p),) * 3; esconde(pc, p <= 0)
    return pose


@cena('53', 97.30)
def c53():
    quintal(False); T = caramelo((0, -.35, -.34), 0, palp=(.30, .30)); T['raiz'].scale = (1.75,) * 3; C = Cam((0, (0, -4.6, 1.20), (0, 0, 1.08), 62, (0, -.6, 1.0)))
    def pose(t): C(t); k = cai(t, .18, .20); cab(T, 0, 12 * vai(t, .12, .3, 0, 1), 0); rosto(T, 0, 0, (.44, .30 - .28 * k)); [setattr(o, 'location', Vector((o.location.x, o.location.y, .030 * k if i else 0))) for i, o in enumerate(T['sobr'])]; [setattr(o, 'rotation_euler', (R(8), R(-14 + 6 * SEN(t * 12)), 0)) for o in T['orelhas'][:1]]
    return pose


@cena('54', 98.24)
def c54():
    quintal(False); f = telefone((0, .10, .98), (-6, 0, 0), None, 2.5, '#F3F7FF'); BL = []
    for i, (x, z_, w, c, t_) in enumerate(((-.03, 1.46, .64, '#E8506A', 'PERDOAVA'), (.03, 1.15, .64, '#2D7FC1', 'NUNCA'), (-.03, .84, .64, '#3FB56B', 'DEPENDE'))): g = vazio('bal', (x, -.02, z_)); tijolo('blc', (0, 0, 0), (w, .03, .25), massa(c, digital=0, brilho=.5), .03, pai=g, torto=0); letras(t_, (0, -.022, 0), .122, massa('#FFFFFF', digital=0), FONTE, (90, 0, 0), .008, g); BL.append(g)
    T = galinha((-.60, -.50, .02), 24, e=1.30, palp=.14, mira=(.5, .2)); B = caramelo((.60, -.30, .02), -22, palp=(.36, .36)); B['raiz'].scale = (.86,) * 3; C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.00), 62, (0, -.2, .9)))
    def pose(t): C(t); [(setattr(g, 'scale', (max(.001, cai(t, .08 + .16 * i, .2)),) * 3), esconde(g, t < .08 + .16 * i)) for i, g in enumerate(BL)]; T['asas'][1].rotation_euler = (R(-30), R(-104 - 10 * SEN(t * 20)), 0); cab(T, 0, 6 * SEN(t * 8), 0); bico(T, 18 * (int(t * 8) % 2)); abana(B, t, 12, 14); rosto(B, -.4, .3, .36)
    return pose


@cena('55', 99.34)
def c55(): return _ladra(FIM - 99.34)
