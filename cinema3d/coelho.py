"""bv004 "O COELHO que rói tudo" — uma função por cena, no tempo exato da fala (projetos/bv004_coelho/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do lagartixa.py."""
from lagartixa import *
from pecas_coelho import *
from gato_agua import telefone, raios_luz, gira_raios, tique, pinga

CENAS, FIM, INTEIRAS = [], 120.69, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- jeitos ----------
def dia(jan=(-.62, 2.32), **k): return sala(jan, None, False, **k)
FIO = lambda: massa('#FDFBF7', digital=0, brilho=.6)
def cabo(pts, r=.021, pai=None, m=None): return rolinho('cabo', pts, r, m or FIO(), pai)
def so(t, L):
    """Mostra um objeto de cada vez: L = [(começo, [objetos])] em ordem."""
    k = max([i for i, (a, _) in enumerate(L) if t >= a], default=0)
    for i, (_, O) in enumerate(L): [esconde(o, i != k) for o in O]
def lascas(n=9, cores=('#FFF3D0',), tam=.018, semente=3): return particulas(n, [massa(c, digital=0) for c in cores], tam, ((-1, 1), (-1, 0), (0, 1)), semente)
def voa(P, t, c, forca_=1.0, v=2.2, liga=True):
    """Lascas saindo de c sem parar."""
    for o, x, y, z, f in P: u = (f + t * v) % 1; o.hide_render = not liga; o.location = (c[0] + x * .42 * u * forca_, c[1] - .05 + y * .30 * u * forca_, max(.03, c[2] + (.42 * z + .12) * u * forca_ - .75 * u * u * forca_)); o.rotation_euler = (t * 9 + f * 6, t * 7, 0)
def treme(t, v=50, a=1.0): return a * SEN(t * v)
def roer(T, t, v=30, a=5, base=8): b = abs(SEN(t * v / 2)); cab(T, base + a * b, 0, 0); [setattr(d.location, 'z', -.058 - .010 * b) for d in T['dentes']]


# ---------- 0 a 8 s: o terceiro carregador, a adoção, o nome ----------
def _corte(t0=.42):
    """Primeira cena e última (que é a mesma, só que antes): o Juninho liga o carregador e o coelho já está com o dente no fio."""
    dia(None); J = juninho((.50, .98, .02), 158, (0, 0), (10, 0, 0), {1: [(.30, -.12, .92), (.22, -.30, .92), (.10, -.38, .90)]}, 'reta', .14); T = coelho((-.16, .30, .02), 6, e=1.95, palp=.16)
    tomada((.18, 1.485, .60), e=1.1); carregador((.18, 1.38, .60), e=1.05); ce, tela = celular((-.34, -.62, .10), (-62, 0, 14), 1.35); pv, pr = pilha(ce, (0, -.024, .02), 1.0, 4, '#43C465'), pilha(ce, (0, -.024, .02), 1.0, 1); esconde(pr)
    P0, B, P1 = (.18, 1.34, .50), (-.13, -.085, .600), (-.44, -.42, .08)
    ch = cabo([P0, (.24, 1.10, .24), (.36, .50, .44), (.22, -.03, .610), B, (-.44, -.09, .56), (-.62, -.12, .22), P1]); a1 = cabo([P0, (.24, 1.10, .24), (.36, .55, .42), (.32, .02, .66), (.27, -.12, .82)]); a2 = cabo([P0, (.24, 1.10, .16), (.40, .60, .06), (.44, .10, .045), (.36, -.22, .045)]); b1 = cabo([(-.50, -.14, .80), (-.58, -.10, .50), (-.62, -.12, .20), P1]); b2 = cabo([(-.10, -.62, .045), (-.16, -.36, .045), (-.40, -.20, .05), P1])
    p1, p2 = ponta_roida((.27, -.12, .82), (10, -10, 0), 1.3), ponta_roida((.36, -.22, .045), (90, 0, 20), 1.3); q1, q2 = ponta_roida((-.50, -.14, .80), (0, 10, 0), 1.3), ponta_roida((-.10, -.62, .045), (90, 0, 30), 1.3); E_ = estrela((-.13, -.26, .60), .30); F_ = lascas(12, ('#FFD23C', '#FF8A3D'), .020)
    C = Cam((0, (.06, -3.95, 1.02), (.06, .3, .90), 62, (-.1, 0, .8)))
    def pose(t):
        u = t - t0; C(t); so(u, [(-9, [ch]), (0, [a1, b1, p1, q1]), (.17, [a2, b2, p2, q2])]); k = vai(u, -.34, -.12, 0, 1) - vai(u, -.10, 0, 0, 1); f = max(0, 1 - max(0, u) / .4)
        T['cabeca'].location = (0, -.055, .385 + (.040 * k if u < 0 else 0)); cab(T, 10 - 20 * k + (4 * f * SEN(u * 40) if u > 0 else 0), 0, vai(u, .35, .5, 0, -6)); rosto(T, vai(u, -1.3, -1.2, .8, 0) if u < -.5 else vai(u, .55, .65, 0, .75), .55 * (u < -.5), 0 if -.12 < u < .55 else .16)
        E_.scale = (max(.001, .27 * (1 - abs(u - .06) / .16)),) * 3; esconde(E_, not 0 <= u < .2); E_.rotation_euler = (0, u * 3, 0); voa(F_, u, (-.13, -.10, .60), 1.4, 1.9, 0 <= u < .5); T['capac'].location.z = .086 + pulo(u, 0, .36, .10); orelha(T, vai(u, -.2, 0, 0, 26) - vai(u, .3, .45, 0, 26), 0, 0)
        esconde(pv, u >= 0); esconde(pr, u < 0); tela.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .75 if u < 0 else .12
        s = cai(u, .16, .22); J['raiz'].rotation_euler = (0, 0, R(158 - 140 * s)); cab(J, 10 * (1 - s) + 12 * s, 0, treme(u, 50, 2) * (u > .4)); rosto(J, -.5 * s, -.7 * s, .14 if u < .2 else 0); boca(J, 'reta' if u < .2 else 'triste')
    return pose


@cena('01', 0)
def c01(): return _corte()


@cena('02', 1.84)
def c02():
    dia(None); T = coelho((0, .62, .02), 0, pose='pe', e=1.75, maos={s: [(s * .150, -.02, .46), (s * .165, -.03, .56)] for s in (1, -1)}); MD = massa('#A9623F'); G = []
    for i, (x, n) in enumerate(((-.60, 'SEG'), (0, 'TER'), (.60, 'QUA'))):
        g = vazio('placa', (x, 1.44, 1.92)); prato('plq', (0, 0, 0), .245, .05, MD, g, rot=(90, 0, 0), chanfro=.016); c = carregador((0, -.10, .02), (0, 0, 0), .95, g); cabo([(0, -.10, -.07), (.02, -.12, -.16), (-.03, -.14, -.24), (.02, -.14, -.31)], .017, g); ponta_roida((.02, -.14, -.31), (180, 0, 0), 1.0, g); letras(n, (0, -.045, .285), .17, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .014, g); G.append(g)
    C = Cam((0, (0, -4.7, 1.45), (0, .8, 1.34), 64, (0, .7, 1.2)))
    def pose(t):
        C(t)
        for i, g in enumerate(G): k = cai(t, .06 + .30 * i, .22); g.scale = (max(.001, 1.6 - .6 * k if k > 0 else 0),) * 3; esconde(g, k <= 0); g.rotation_euler = (0, R(10 * max(0, 1 - (t - .06 - .3 * i) * 3) * SEN(t * 30)), 0)
        h = pulo(t, .72, .30, .16) + pulo(t, 1.10, .28, .10); T['raiz'].location.z = .02 + h; [setattr(q, 'rotation_euler', (0, R(s * 10 * SEN(t * 16)), 0)) for s, q in T['bracos'].items()]; cab(T, -8, 5 * SEN(t * 8), 0); rosto(T, 0, .2, pisca(t, (.55, 1.4), .12)); orelha(T, 0, 6 * SEN(t * 12))
    return pose


@cena('03', 3.67)
def c03():
    dia((-.66, 2.36)); J = juninho((0, .78, .02), 0, (0, -.7), (14, 0, 0), {s: [(s * .36, -.06, .86), (s * .42, -.22, .98)] for s in (1, -1)}, 'feliz', .06); g, _ = caixa((0, -.05, .02), .92, .66, .56, aberta=False, buracos=False, hexa='#12A5A0'); tp = tampa(g); lacinho(tp, (0, -.10, .06), '#E8453C', 2.3); [tijolo('fitav', (0, sy * .34, .28), (.11, .02, .56), massa('#E8453C', digital=0), .004, pai=g, torto=0) for sy in (-1,)]
    T = coelho((0, -.05, -.60), 0, pose='pe', e=1.45, maos={s: [(s * .150, -.02, .46), (s * .170, -.03, .56)] for s in (1, -1)}); H = [coracao((0, 0, 0), .8) for _ in range(5)]; C = Cam((0, (0, -4.7, 1.35), (0, .2, 1.08), 60, (0, 0, .9)))
    def pose(t):
        C(t); a = 1.12; tr = treme(t, 34, 2.2) * (.35 < t < a); g.rotation_euler = (0, R(tr), 0); u = max(0, t - a); tp.location = (.9 * u, .1 + .5 * u, .56 + 4.2 * u - 5.2 * u * u); tp.rotation_euler = (0, R(300 * u), 0); k = cai(t, a, .34); T['raiz'].location.z = -.62 + .82 * k; esconde(T, t < a - .01); cab(T, -4, 0, 6 * SEN(t * 9)); rosto(T, 0, 0, pisca(t, (1.6,), .06))
        J['raiz'].location.z = .02 + pulo(t, a + .05, .3, .10); cab(J, 14 - 12 * k, 0, 0); rosto(J, 0, -.7 + .4 * k, .06 if t > a else .16)
        for i, h in enumerate(H): v = max(0, t - a - .06 * i); h.location = ((i - 2) * .30 * (1 + .3 * v), -.10, 1.15 + 1.1 * v + .12 * (i % 2)); s = .8 * min(1, v * 6); h.scale = (max(.001, s),) * 3; h.hide_render = v <= 0; [setattr(o, 'hide_render', v <= 0) for o in h.children_recursive]
    return pose


@cena('04', 5.56)
def c04():
    dia(None); L = apelido('ALICATE', 1.98, -.10, .345); T = coelho((-.36, -.18, .02), 10, pose='pe', e=1.75, boca='aberta'); g, H = alicate((.44, -.20, .62), 1.35, rot=(0, 0, -8)); C = Cam((0, (0, -5.2, 1.40), (0, 0, 1.12), 68, (0, -.2, .9)))
    def pose(t):
        C(t); cair(L, t, 1.34, .035); f = abs(SEN(t * 9.5)); [setattr(q, 'rotation_euler', (0, R(s * 15 * f), 0)) for q, s in zip(H, (1, -1))]; g.location.z = .64 + .03 * abs(SEN(t * 9.5)); cab(T, -7 * f, 0, 8); T['bocas']['aberta'].scale = (1, 1, .35 + .75 * f); rosto(T, vai(t, .5, .6, .7, 0), 0, pisca(t, (.55, 1.5), .12)); T['raiz'].location.z = .02 + .03 * f; orelha(T, 8 * f)
    return pose


# ---------- 8 a 18 s: a gaiola e a rebelião ----------
@cena('05', 7.81)
def c05():
    dia((-.70, 2.34)); J = juninho((.10, .52, .02), 0, (0, -.6), (12, 0, 0), {s: [(s * .34, -.14, .88), (s * .22, -.30, .92), (s * (.05), -.36, .95 + .03 * s)] for s in (1, -1)}, 'feliz', .16); g, pv, _ = gaiola((0, -.42, .02), e=1.12); T = coelho((.02, -.42, .14), 0, e=1.12, palp=.02); po = poeira([(-.4, -.95), (.4, -.95)]); C = Cam((0, (0, -4.9, 1.15), (0, 0, .98), 64, (0, -.6, .6)))
    def pose(t):
        C(t); k = vai(t, .32, .58, 0, 1); pv.rotation_euler = (0, 0, R(-112 * (1 - k) + (5 * SEN((t - .58) * 40) * max(0, 1 - (t - .58) * 4) if t > .58 else 0))); q = max(0, 1 - abs(t - .60) * 6) if t >= .58 else 0; g.location.x = .03 * SEN(t * 60) * q; T['raiz'].location.z = .14 + pulo(t, .58, .30, .10); orelha(T, vai(t, .5, .6, 0, 34)); cab(T, 0, 0, vai(t, .8, .95, 0, -14) + vai(t, 1.4, 1.55, 0, 28)); rosto(T, vai(t, .8, .9, 0, -.6) + vai(t, 1.4, 1.5, 0, 1.2), .3, pisca(t, (1.1,), .02)); sobe_po(po, t, .58, 1.4, .10)
        [setattr(o, 'rotation_euler', (R(9 * SEN(t * 18) * s * (t > 1.0)), 0, 0)) for s, o in J['bracos'].items()]; J['raiz'].location.z = .02 + pulo(t, .62, .3, .07); rosto(J, 0, -.7, pisca(t, (.9,), .16))
    return pose


@cena('06', 10.04)
def c06():
    sala((.30, 2.16), None, True); lu = next(o for o in bpy.context.scene.objects if o.name.startswith('lua')); g, pv, BF = gaiola((0, -.30, .02), 1.0, .78, .90, 1.32, porta=False, n=7); T = coelho((0, -.44, .15), 0, e=1.42, palp=.30); F_ = lascas(8, ('#C9D4E0', '#FFFFFF'), .012); area((0, -2.8, 1.0), (0, 0, .6), 1.0, 26, '#ffe2c0'); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.10), 62, (0, -.6, .7)))
    def pose(t): C(t); lu.location.x = -.30 + .85 * t; T['raiz'].location.y = -.52; roer(T, t, 40, 7, 6); rosto(T, 0, .1, .34); g.rotation_euler = (0, R(treme(t, 46, .5)), 0); voa(F_, t, (0, -.92, .55), .9, 2.6); orelha(T, 14 + 6 * abs(SEN(t * 20)))
    return pose


@cena('07', 11.45)
def c07():
    sala((-.72, 2.12), None, True); cama(); g = vazio('cg', (0, .3, .02)); J = juninho((0, .60, -.52), 0, (0, 0), (-16, 0, 0), palp=.0, boca='triste'); edredom(g); tv = [bolha('trav', [((s * .33, .42, .66), (s * .30, .30, .92), .11, .10)], massa('#FFFFFF', digital=.3), .014, 6, g) for s in (1, -1)]; N_ = [letras('NHEC', (0, 0, 0), .19, massa('#FFD23C', digital=0), FONTE, (84, 0, 0), .016) for _ in range(4)]; C = Cam((0, (0, -5.2, 1.72), (0, .2, 1.22), 62, (0, .2, .9)))
    def pose(t):
        C(t); cab(J, -16, treme(t, 44, 1.6), 0); rosto(J, .5 * SEN(t * 24), 0, 0); [setattr(q, 'rotation_euler', (0, R(s * 5 * SEN(t * 22)), 0)) for q, s in zip(tv, (1, -1))]
        for i, o in enumerate(N_): x, z = ((-.62, 1.52), (.60, 1.62), (-.50, 2.02), (.62, 2.12))[i]; k = cai(t, .05 + .22 * i, .2); o.location = (x, -.05, z); o.scale = (max(.001, k * (1 + .08 * SEN(t * 30 + i))),) * 3; o.hide_render = k <= 0; o.rotation_euler = (R(84), R((-10, 12, 8, -9)[i] + 4 * SEN(t * 30 + i)), 0)
    return pose


@cena('08', 12.65)
def c08():
    sala(None, None, True); T = coelho((0, .35, -.34), 0, e=3.0, palp=.22); A = liso('#B9C4D2', .25, .7); [rolinho('grade', [(x, -.36, -.4), (x, -.36, 1), (x, -.36, 2.6)], .034, A) for x in (-.80, -.46, .46, .80)]; [rolinho('grade', [(-1.4, -.36, zz), (0, -.36, zz), (1.4, -.36, zz)], .034, A) for zz in (.500, 1.95)]; F_ = lascas(9, ('#C9D4E0', '#FFFFFF'), .016); C = Cam((0, (0, -4.0, 1.10), (0, .2, 1.02), 66, (0, 0, .9)))
    def pose(t): C(t); T['raiz'].location.y = .31; roer(T, t, 38, 6, 4); T['cabeca'].rotation_euler[1] = R(vai(t, .6, .9, 0, 7)); rosto(T, vai(t, .55, .65, 0, .7) - vai(t, 1.1, 1.2, 0, 1.4), .1, (.26, .14)); voa(F_, t, (0, -.42, .50), 1.1, 2.4); orelha(T, 10)
    return pose


@cena('09', 14.33)
def c09():
    sala(None, None, True); [risquinhos((-.70 + .35 * (k % 5), 1.485, 2.10 - .30 * (k // 5)), 5, e=1.35) for k in range(9)]; T = coelho((0, .10, .02), 0, pose='pe', e=1.7, palp=.42, boca='reta', maos={s: [(s * .150, -.03, .31), (s * .115, -.13, .30)] for s in (1, -1)}); FU = [fumaca((0, 0, 0)) for _ in range(6)]; bl = bola('bolinha', (0, 0, 0), .055, massa('#E8453C', digital=0, brilho=.6)); A = liso('#B9C4D2', .25, .7); [rolinho('grade', [(x, -.95, -.3), (x, -.95, 1.2), (x, -.95, 2.9)], .020, A) for x in (-.72, -.24, .24, .72)]; C = Cam((0, (0, -5.0, 1.38), (0, .2, 1.20), 62, (0, 0, .9)))
    def pose(t):
        C(t); a = t < .82; b = vai(t, .82, 1.05, 0, 1)
        for i, o in enumerate(FU): u = (t * 2.6 + i / 6) % 1; s = 1 if i % 2 else -1; o.location = (s * (.30 + .34 * u), .0, 1.02 + .10 * u); o.scale = (max(.001, SEN(u * M.pi)) * 1.1 * a,) * 3; [setattr(c, 'hide_render', not a) for c in o.children]
        cab(T, 6 if a else 6 + 16 * b, 0, treme(t, 46, 5) * a); rosto(T, 0, -.1, .40 if a else .58); fala_c(T, 'reta' if a else 'triste'); orelha(T, 24 if a else 0, 0 if a else 26 * b, 0 if a else 74 * b); T['raiz'].rotation_euler = (0, 0, 0); T['raiz'].location.z = .02 + .02 * abs(SEN(t * 24)) * a
        q = (t * 1.35) % 1; bl.hide_render = t < .95; bl.location = (.42 + .10 * SEN(q * M.pi), -.25, .08 + .85 * SEN(q * M.pi)); T['bracos'][1].rotation_euler = (R(-34 * (q < .2) * (t > .95)), 0, 0)
    return pose


@cena('10', 16.58)
def c10():
    sala(None, None, True); L = apelido('REBELIÃO', 2.02, -.10, .295); g, pv, BF = gaiola((0, -.20, .02), 1.0, .70, 1.18, 1.12, porta=False, n=7); T = coelho((0, -.24, .14), 0, pose='pe', e=1.32, boca='aberta', palp=.30, maos={1: [(.150, -.10, .40), (.080, -.20, .42)], -1: [(-.150, -.06, .42), (-.170, -.10, .54)]}); cn = caneca(T['bracos'][1], tuple(T['bracos'][1]['mao']), (90, 0, -30), .9); R_ = [prato('rolo', (0, 0, 0), .075, .12, massa('#FFFDF5', digital=0), chanfro=.01) for _ in range(4)]; [prato('rolof', (0, 0, 0), .026, .125, massa('#B58A5C', digital=0), o, chanfro=.002) for o in R_]; em = emissao('#FF3B2F', .9); si = prato('sirene', (0, -.2, 1.47), .10, .14, em, r2=.075, chanfro=.03); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.14), 66, (0, -.5, .8)))
    def pose(t):
        C(t); cair(L, t, .46, .03); f = SEN(t * 26); T['bracos'][1].rotation_euler = (0, 0, R(26 * f)); T['bracos'][-1].rotation_euler = (R(24 * SEN(t * 18)), 0, 0); cab(T, -6, 5 * f, 0); T['raiz'].location.z = .14 + .05 * abs(SEN(t * 13)); rosto(T, 0, 0, .34); g.rotation_euler = (0, R(1.2 * SEN(t * 40)), 0); si.hide_render = int(t * 8) % 2 == 1; orelha(T, 10 + 12 * abs(f))
        for i, o in enumerate(R_): u = (t * .9 + i * .27) % 1; s = 1 if i % 2 else -1; o.location = (s * (.15 + .85 * u), -.35 - .2 * (i % 3), .9 + 1.6 * u - 2.1 * u * u); o.rotation_euler = (t * 7 + i, t * 9, 0)
    return pose


# ---------- 18 a 30 s: a cadeira, o dente que cresce, a morsa ----------
@cena('11', 17.99)
def c11():
    dia((.60, 2.34)); tijolo('banq', (-.20, -.30, .17), (1.24, .95, .32), massa('#A9623F'), .04); g, pv, BF = gaiola((-.20, -.30, .34), e=1.02); T = coelho((-.18, -.30, .45), 0, e=1.02, palp=.30, boca='triste'); v = vo((.62, .16, .02), -34, (-.6, -.6), (8, 0, -10), {-1: [(-.34, -.18, .72), (-.40, -.36, .74), (-.42, -.50, .75)], 1: [(.38, .02, .62), (.36, -.08, .50), (.27, -.14, .50)]}, 'reta'); C = Cam((0, (.12, -5.0, 1.30), (.12, 0, 1.0), 60, (0, -.3, .9)))
    def pose(t):
        C(t); anda_vo(v, t, 14, 22 * (t < .55)); v['raiz'].location.x = vai(t, 0, .55, 1.15, .62); k = vai(t, .95, 1.32, 0, 1); pv.rotation_euler = (0, 0, R(-118 * k)); v['bracos'][-1].rotation_euler = (0, 0, R(-16 * k + 6 * vai(t, .6, .8, 0, 1))); cab(v, 8, 0, -10); rosto(v, -.7, -.6, pisca(t, (.7,), .36)); boca_ = 'feliz' if t > 1.3 else 'triste'; fala_c(T, boca_); rosto(T, vai(t, .5, .6, 0, .7), .3, .34 if t < 1.25 else 0); orelha(T, 0, 26 * (1 - k), 70 * (1 - k)); T['raiz'].location.z = .45 + pulo(t, 1.34, .3, .10)
    return pose


@cena('12', 19.80)
def c12():
    dia((.62, 2.34)); g, pv, _ = gaiola((-.72, .72, .02), e=.86); pv.rotation_euler = (0, 0, R(-118)); cd, pr = cadeira((.52, .10, .02), (0, 0, 24), e=1.35); T = coelho((-.7, -.35, .02), 78, e=1.45); po = poeira([(-.5, -.5), (-.1, -.5)]); C = Cam((0, (0, -5.2, 1.18), (0, 0, .90), 62, (0, -.3, .5)))
    def pose(t):
        C(t); n = 3.2; f = min(t * n, 3.98); u = f % 1; x = -1.05 + (int(f) + min(1, u / .8)) * .27; u_, i = pulinho(T, min(t, 1.24), n, .26, .02, 1.45); T['raiz'].location.x = x; T['raiz'].location.y = -.38; T['raiz'].rotation_euler = (0, 0, R(vai(t, 1.1, 1.25, 80, 62))); orelha(T, 40 * SEN(M.pi * min(1, u_ / .8)) if t < 1.24 else 0); rosto(T, 0, 0, .06); [setattr(q, 'rotation_euler', (R(-46 * SEN(M.pi * min(1, u_ / .8)) * (t < 1.24)), 0, 0)) for q in T['bracos'].values()]; sobe_po(po, t, .30, 1.0, .05, .3)
    return pose


@cena('13', 21.25)
def c13():
    dia(None); g = vazio('gc', (.30, .0, .02)); cd, pr = cadeira((0, 0, 0), (0, 0, 0), e=1.55); cd.parent = g; pt = gato((.0, -.02, .78), 0, (0, 0), palp=.97); pt['raiz'].parent = g; T = coelho((-.66, -.42, .02), 66, e=1.65); F_ = lascas(14, ('#E8C48A', '#2D7FC1'), .024); C = Cam((0, (0, -5.0, 1.15), (0, 0, .98), 62, (-.1, -.3, .6)))
    def pose(t):
        C(t); a = t < .46; roer(T, t, 44, 8, 14) if a else cab(T, -14, 0, 0); voa(F_, t, (-.10, -.38, .34), 1.2, 3.0, a); k = cai(t, .46, .30) if t > .46 else 0; g.location = (.30, 0, .02); cd.rotation_euler = (R(4 * k), R(-13 * k), 0); cd.location.z = 0; pt['raiz'].rotation_euler = (0, R(-13 * k), 0); pt['raiz'].location = (-.18 * k, -.02 - .10 * k, .78 - .03 * k); rosto(pt, -.6 * k, -.6 * k, .97 if t < .44 else 0); orelhas_g(pt, k); rosto(T, .2, .7 if not a else 0, .10 if a else 0); orelha(T, 10 if a else 34)
    return pose


@cena('14', 22.17)
def c14():
    dia(None); T = coelho((0, .10, -.10), 0, e=2.75, palp=.10); C = Cam((0, (0, -4.6, 1.12), (0, .1, 1.02), 62, (0, -.3, .9)))
    def pose(t):
        C(t); k = 1 + .45 * cai(t, .35, .22) + .45 * cai(t, .95, .22) + .55 * cai(t, 1.55, .25); dentao(T, k); b = [pulo(t, a, .22, 1) for a in (.35, .95, 1.55)]; cab(T, 4 - 5 * sum(b), 0, 0); [mirar(e, s * (-.55) * (t > .5), -.8 * (t > .5)) for e, s in zip(T['olhos'], (1, -1))]; [piscar(p, pisca(t, (.42, 1.02, 1.62), .06)) for p in T['palp']]; fala_c(T, 'feliz' if t < .95 else 'reta' if t < 1.55 else 'triste'); orelha(T, 20 * sum(b), 0, 0)
    return pose


@cena('15', 24.61)
def c15():
    dia(None); T = coelho((-.10, .55, -1.02), 0, e=5.2, palp=.30); g = regua((.56, -.50, .30), 1.35, 8, e=1.0, w=.30); L = apelido('1 CM', 2.10, -.45, .36); L2 = apelido('POR MÊS', .32, -.95, .20, 0, 84) if False else []; C = Cam((0, (0, -4.6, 1.15), (0, 0, 1.12), 62, (0, -.3, .9)))
    def pose(t):
        C(t); cair(L, t, .0, .04); k = 1 + .55 * vai(t, .55, 1.0, 0, 1); dentao(T, k); g.location.x = .60 + 1.2 * (1 - cai(t, 0, .22)); rosto(T, .55, -.55, .30); cab(T, 2, 0, 0)
    return pose


@cena('16', 26.09)
def c16():
    dia((-.62, 2.36)); T = coelho((0, 0, .02), 0, pose='pe', e=1.5, palp=.05, boca='reta', maos={s: [(s * .160, -.02, .36), (s * .215, -.03, .30)] for s in (1, -1)}); po = poeira([(-.25, -.45), (.25, -.45)]); J = juninho((.72, .82, .02), -24, (-.4, 0), (0, 0, 0), None, 'reta', .10); C = Cam((0, (0, -5.3, 1.42), (0, 0, 1.18), 62, (0, -.2, 1.0)))
    def pose(t):
        C(t); q = cai(t, 1.02, .40); h = .95 * q; k = (.70 + h) / (.070 * 1.5) if t > 1.02 else 1 + 1.2 * vai(t, .3, .9, 0, 1); [setattr(d, 'scale', (1 + .5 * min(1, h * 2), 1.4 if h else 1, k)) for d in T['dentes']]; T['raiz'].location.z = .02 + h; T['raiz'].rotation_euler = (0, R(4 * SEN(t * 9) * q), 0); sg = SEN(t * 22) * q; [setattr(p, 'rotation_euler', (R(28 * sg * s), 0, 0)) for s, p in T['pernas'].items()]; [setattr(p, 'rotation_euler', (0, R(-s * (40 * q + 20 * sg)), 0)) for s, p in T['bracos'].items()]
        [mirar(e, s * -.3, -.85) for e, s in zip(T['olhos'], (1, -1))]; [piscar(p, .22 if t < 1.0 else 0) for p in T['palp']]; fala_c(T, 'reta' if t < 1.02 else 'triste'); sobe_po(po, t, 1.05, 1.2, .06); rosto(J, -.6, vai(t, 1.05, 1.2, -.5, .5), .10 if t < 1 else 0); cab(J, vai(t, 1.05, 1.25, 8, -12), 0, 0); orelha(T, 30 * q * (t < 1.4))
    return pose


@cena('17', 28.13)
def c17():
    limpar(); PARES.clear(); ceu('#dff3ff', '#7cc4f0', 1.05); sol((44, 6, -24), 2.6, '#fff3df', 8); area((-1.6, -3, 2.4), (0, 0, .8), 2.0, 40, '#ffffff'); GL, AG = massa('#F4FBFF', digital=.2, brilho=.6), liso('#4FB4E8', .10, coat=1); tijolo('mar', (0, 3, -.10), (16, 14, .10), AG, .01, torto=.02, cortes=20); prato('gelo', (0, .05, .03), 1.05, .16, GL, r2=.98, chanfro=.04); [prato('geloz', (x, y, .0), r, .10, GL, chanfro=.03) for x, y, r in ((-1.5, 1.6, .5), (1.4, 2.2, .7), (.2, 3.6, .6))]; [bolha('iceb', [((x, y, .2), (s, s * .8, s * 1.3)), ((x + s * .6, y, .1), (s * .7, s * .6, s * .8))], GL, .05, 3) for x, y, s in ((-1.7, 5, .9), (1.9, 6, 1.2))]
    L = apelido('MORSA', 2.02, -.10, .38); T = coelho((0, -.05, .10), 0, e=1.95, palp=.42, boca='reta', chapeu=True); [bolha('bigod', [((s * .012, -.158, -.046), (s * .105, -.146, -.080), .026, .014)], massa('#8A5A38'), .008, 3, T['cabeca']) for s in (1, -1)]; P = [pinguim((s * .78, .35, .10), -s * 24, .95) for s in (1, -1)]; C = Cam((0, (0, -5.1, 1.35), (0, 0, 1.12), 64, (0, -.2, .9))); [setattr(d, 'location', (s * .034, -.150, -.064)) for d, s in zip(T['dentes'], (1, -1))]
    def pose(t):
        C(t); cair(L, t, .60, .04); [setattr(d, 'scale', (1.05, 1.2, 3.1)) for d in T['dentes']]; [setattr(d, 'rotation_euler', (R(4), R(-s * 6), 0)) for d, s in zip(T['dentes'], (1, -1))]; cab(T, -8 - 5 * abs(SEN(t * 5)), 5 * SEN(t * 5), 0); rosto(T, 0, 0, .46); orelha(T, 70); [setattr(p['raiz'], 'location', (p['raiz'].location.x, .35, .10 + .06 * abs(SEN(t * 9 + i)))) for i, p in enumerate(P)]; [setattr(a, 'rotation_euler', (0, R((1 if j else -1) * -30 * abs(SEN(t * 16))), 0)) for p in P for j, a in enumerate(p['asas'])]
    return pose
