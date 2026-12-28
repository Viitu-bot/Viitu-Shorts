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


# ---------- 30 a 49 s: os seguranças, o pão e o dentista ----------
@cena('18', 29.53)
def c18():
    dia((.64, 2.36)); T = coelho((-.20, -.05, .02), 6, e=1.95, palp=.10); J = juninho((.62, .42, .02), -40, (-.7, -.3), (16, 0, 0), {-1: [(-.32, -.16, .82), (-.30, -.34, .84), (-.20, -.46, .86)]}, 'aberta' if False else 'reta', .06); lt = vazio('lant', (0, 0, 0)); prato('ltc', (0, 0, .10), .036, .22, massa('#E8453C', digital=0, brilho=.6), lt, chanfro=.006); prato('ltb', (0, 0, .25), .040, .09, inox(), lt, r2=.066, chanfro=.006); prato('ltv', (0, 0, .297), .058, .012, emissao('#FFF3C4', 1.1), lt, chanfro=.002); C = Cam((0, (.10, -4.7, 1.20), (.10, 0, 1.02), 60, (0, -.3, .8)))
    def pose(t):
        C(t); n = 16 * SEN(t * 11) * (t > .30); cab(T, 2, 0, -8 + n * (t < 1.15)); rosto(T, .4 if t < .3 else 0, .1, pisca(t, (.25, 1.2), .10)); orelha(T, 0, 4 * SEN(t * 11)); aponta(lt, (.21, .17, .84), (.00, -.38, .60)); rosto(J, -.7, -.4, pisca(t, (.7,), .04)); cab(J, 16, 0, 4 * SEN(t * 5)); dentao(T, 1.25)
    return pose


def boca_dentro(oc=False):
    """Dentro da boca: dois dentões na frente (de costas para nós seriam porta) e os dois pequenos atrás."""
    limpar(); PARES.clear(); ceu('#ffb9b9', '#ff9aa0', .75); sol((46, 6, -20), 2.6, '#fff0dc', 7); area((0, -3.2, 1.6), (0, 0, .9), 1.8, 70, '#ffe7cf'); GE = massa('#F27F8E', digital=.35, brilho=.75); bolha('geng', [((x, .32 + .05 * abs(x), 2.32 + .05 * SEN(x * 7)), (.34, .42, .30)) for x in (-1.2, -.8, -.4, 0, .4, .8, 1.2)], GE, .030, 6); tijolo('fundo', (0, 1.6, 1.2), (6, .2, 5), massa('#B8344A', digital=.5, brilho=.6), .03); bolha('lingo', [((x, y, -.16 + .03 * SEN(x * 5 + y * 3)), (.38, .42, .20)) for x in (-1.0, -.5, 0, .5, 1.0) for y in (-.9, -.3, .3, .9)], massa('#F2778A', digital=.5, brilho=.8), .035, 6)
    G_ = [dentinho((s * .262, -.02, .74), .47, 1.42) for s in (1, -1)]; P_ = [dentinho((s * .40, .46, .60), .36, .70, cara=True, oculos=oc) for s in (1, -1)]; return G_, P_


@cena('19', 31.06)
def c19():
    G_, P_ = boca_dentro(); C = Cam((0, (0, -5.5, 1.15), (0, 0, 1.12), 62, (0, .2, 1.1)))
    def pose(t):
        C(t); q = vai(t, .55, .95, 0, 1); [setattr(g['raiz'], 'location', (s * .262, -.02, .74)) for g, s in zip(G_, (1, -1))]; [setattr(g['raiz'], 'rotation_euler', (0, 0, R(s * 0))) for g, s in zip(G_, (1, -1))]
        for i, (p, s) in enumerate(zip(P_, (1, -1))): k = cai(t, .90 + .22 * i, .34); w = pulo(t, 1.85 + .1 * i, .4, 1); p['raiz'].location = (s * (.28 + .30 * k - .06 * w), .40 - .34 * k, .62); p['raiz'].rotation_euler = (0, R(s * (18 * k - 10 * w)), 0); rosto(p, vai(t, 1.4, 1.5, -s * .5, 0), 0, pisca(t, (1.45, 2.1), .10))
    return pose


@cena('20', 33.79)
def c20():
    G_, P_ = boca_dentro(True); L = apelido('OS|SEGURANÇAS', 2.06, -.75, .205, 0, 84); PO = [prato('pbase', (s * .80, -.72, .09), .09, .05, ouro(), chanfro=.012) for s in (1, -1)]; [rolinho('pmast', [(s * .80, -.72, .08), (s * .80, -.72, .50)], .022, ouro()) for s in (1, -1)]; [bola('pbol', (s * .80, -.72, .54), .044, ouro()) for s in (1, -1)]; rolinho('pcorda', [(-.80, -.72, .48), (-.40, -.80, .30), (0, -.82, .25), (.40, -.80, .30), (.80, -.72, .48)], .030, massa('#D8202E', digital=.2)); C = Cam((0, (0, -5.7, 1.30), (0, 0, 1.22), 62, (0, -.1, 1.1)))
    for g in G_: g['raiz'].location.z = .70; g['raiz'].scale = (.95, 1, .80)
    def pose(t):
        C(t); cair(L, t, .64, .025)
        for i, (p, s) in enumerate(zip(P_, (1, -1))): p['raiz'].location = (s * .52, -.36, .10 + .03 * abs(SEN(t * 7 + i))); p['raiz'].scale = (1.35,) * 3; p['raiz'].rotation_euler = (0, 0, R(s * (-6 + 12 * SEN(t * 4)))); p['oculos'].location.z = .74 * .66 + vai(t, .05, .28, .5, 0)
    return pose


@cena('21', 35.43)
def c21():
    dia((-.66, 2.38)); mesa(.62, -.30, 2.1, .80); J = juninho((.16, .34, .02), -4, (-.2, -.7), (14, 0, 4), {1: [(.32, -.10, .84), (.30, -.30, .92), (.16, -.44, .96)], -1: [(-.34, -.16, .80), (-.36, -.32, .74), (-.30, -.44, .70)]}, 'feliz', .14); T = coelho((-.56, -.42, .62), 24, e=1.12, palp=.10); p = paozinho((0, 0, 0), 1.35); po = [estrela((.22, -.62, .74), .1) for _ in range(1)]; C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.12), 60, (0, -.4, .9)))
    def pose(t):
        C(t); f = t * 3.6; k = abs(SEN(f * M.pi * .5 * 1.0)) if t < 1.25 else 1; z_ = .74 + .30 * k; e_ = J['bracos'][1]; e_.rotation_euler = (R(-16 + 34 * (1 - k)), 0, 0)
        bpy.context.view_layer.update(); mw = J['bracos'][1].matrix_world @ (Vector((.16, -.44, .96)) - Vector(J['bracos'][1].location)) ; p.location = (mw.x + .02, mw.y - .10, max(.73, mw.z - .09)) if t < 1.45 else (vai(t, 1.45, 1.75, mw.x + .02, -.26), vai(t, 1.45, 1.75, mw.y - .10, -.66), vai(t, 1.45, 1.75, mw.z - .09, .75)); p.rotation_euler = (0, R(14 * k), R(12)); b = k < .22 and t < 1.25; esconde(po[0], not b); po[0].scale = (.16,) * 3; po[0].location = (p.location.x, -.72, .74)
        rosto(J, -.3, -.7, pisca(t, (.8,), .14)); rosto(T, .7, .2 if t < 1.5 else -.2, pisca(t, (.35, 1.1), .08)); cab(T, 0, 0, 10); orelha(T, 0, 10 * (1 - k)); T['raiz'].location.z = .62 + .04 * (1 - k) * (t < 1.25)
    return pose


@cena('22', 37.71)
def c22():
    dia(None); v = vo((.10, .25, .02), 0, (0, -.2), (0, 0, 0), {1: [(.36, -.10, .74), (.32, -.30, .84), (.20, -.42, .94)], -1: [(-.36, -.08, .74), (-.36, -.26, .72), (-.28, -.38, .70)]}, 'reta'); g = prancheta((.06, -.58, .74), 1.12); T = coelho((-.50, -.62, .02), 22, e=1.15, palp=.10); D = [paozinho((-.13, -.034, .13), .62, (0, 0, 0), g), vazio('d2', (-.13, -.036, -.05), g), vazio('d3', (-.13, -.034, -.21), g)]; M_ = massa('#C98544', digital=0); prato('bis', (0, 0, 0), .060, .022, M_, D[1], rot=(90, 0, 0), chanfro=.006); [bola('bisg', (CO(a) * .032, -.014, SI(a) * .032), .010, massa('#5B2F22', digital=0), D[1], seg=10) for a in (0, 1.3, 2.6, 3.9, 5.2)]; bolha('bala', [((0, 0, 0), .036), ((.030, 0, 0), (.072, 0, 0), .010, .026), ((-.030, 0, 0), (-.072, 0, 0), .010, .026)], massa('#F2668B', digital=0, brilho=.7), .006, 2, D[2], mao=0)
    X = [xis((0, 0, 0), .20) for _ in range(3)]; 
    for x_, z_ in zip(X, (.13, -.05, -.21)): x_.parent = g; x_.location = (.12, -.04, z_)
    C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.06), 60, (0, -.5, 1.0)))
    def pose(t):
        C(t); k = cai(t, .0, .26); g.location = (.10, -.58, .74 + .5 * (1 - k)); g.rotation_euler = (R(-6), R(3 * SEN(t * 4)), 0)
        for i, x_ in enumerate(X): q = cai(t, (.92, 1.62, 1.90)[i], .20); x_.scale = (max(.001, .20 * (1.6 - .6 * q) if q > 0 else 0),) * 3; esconde(x_, q <= 0)
        cab(v, 6, 0, 10 * SEN(t * 9) * (t > 1.4)); rosto(v, -.5, -.6, pisca(t, (.6, 2.0), .30)); rosto(T, .6, .8, .02 if t > .92 else .12); fala_c(T, 'feliz' if t < .95 else 'triste'); orelha(T, 0, 24 * vai(t, .95, 1.2, 0, 1), 60 * vai(t, .95, 1.2, 0, 1)); cab(T, -10, 0, 16)
    return pose


@cena('23', 40.75)
def c23():
    dia((-.72, 2.38)); T = coelho((0, .10, -.10), 0, e=2.6, palp=.40); K = [rolinho('capm', [(.02 * i, 0, 0), ((.10 + .05 * i) * s, -.10, .02 + .03 * i), ((.24 + .10 * i) * s, -.14, -.05 - .05 * i)], .012, massa(c, digital=0), raios=[1, 1, .3]) for i, (s, c) in enumerate(((1, '#8DBB3C'), (-1, '#A9C94E'), (1, '#D9C056'), (-1, '#8DBB3C')))]; g = vazio('capg', (0, 0, 0)); [setattr(o, 'parent', g) for o in K]; F_ = lascas(7, ('#A9C94E', '#D9C056'), .013); C = Cam((0, (0, -4.4, 1.12), (0, .1, 1.02), 62, (0, -.3, .9)))
    def pose(t):
        C(t); w = SEN(t * 17); s = 2.6; k = 1 - .55 * min(1, t / 2.2); g.location = (.04 * w, .10 - .055 * s - .150 * s, -.10 + .385 * s - .070 * s); g.scale = (s * .62 * k,) * 3; g.rotation_euler = (0, R(7 * w), 0); T['bocas']['feliz'].location = (.012 * w, 0, -.005 * abs(w)); [setattr(d, 'rotation_euler', (R(4), R(3 * w), 0)) for d in T['dentes']]; cab(T, 2 + 2 * w * w, 3 * w, 0); rosto(T, 0, .1, pisca(t, (1.5,), .52)); orelha(T, 0, 3 * w); voa(F_, t, (0, -.45, .62), .8, 1.6)
    return pose


@cena('24', 43.28)
def c24():
    dia((-.60, 2.42), porta_=None) if False else dia((-.62, 2.42)); F = [feno((x, y, z_), .46, .42, 26, 1.0, None, i) for i, (x, y, z_) in enumerate(((-.70, -.10, 0), (0, -.25, 0), (.70, -.10, 0), (-.40, .45, .22), (.42, .45, .22), (0, .30, .42)))]; v = vo((0, .55, .02), 0, (0, -.5), (8, 0, 0), {s: [(s * .36, -.10, .84), (s * .40, -.24, .98), (s * .36, -.34, 1.10)] for s in (1, -1)}, 'feliz'); J = juninho((-.60, .95, .02), 10, (.5, 0), (0, 0, 0), None, 'reta', .05); T = coelho((.52, -.62, .02), -24, e=1.2, palp=.0); CH = [capim((0, 0, 0), 4, .26, None, (0, 0, 0), 1, i) for i in range(9)]; C = Cam((0, (0, -5.2, 1.50), (0, 0, 1.10), 62, (0, -.3, .8)))
    def pose(t):
        C(t)
        for i, o in enumerate(F): k = cai(t, .10 + .17 * i, .34); z0 = (0, 0, 0, .22, .22, .42)[i]; o.location.z = z0 + 2.6 * (1 - k); o.scale = (1.05, 1.05, .55 + .5 * min(1, k)); esconde(o, t < .10 + .17 * i)
        h = .62 * vai(t, .2, 1.2, 0, 1); v['raiz'].location.z = .02 + .72 * h; J['raiz'].location.z = .02 - .0 * h; cab(v, 6, 0, 6 * SEN(t * 7)); rosto(v, .3, -.6, pisca(t, (1.0,), .30)); [setattr(q, 'rotation_euler', (R(-14 * abs(SEN(t * 9))), 0, 0)) for q in v['bracos'].values()]; rosto(J, .3, vai(t, .3, .5, 1, -.4), 0); rosto(T, -.4, .7, 0); T['raiz'].location.z = .02 + .10 * abs(SEN(t * 9)); orelha(T, 0, 6 * SEN(t * 9))
        for i, c in enumerate(CH): u = (t * .8 + i * .117) % 1; c.location = (-.9 + .225 * i, -.6 + .1 * (i % 3) if i not in (3, 4, 5) else 1.25, 2.7 - 2.7 * u); c.rotation_euler = (t * 4 + i, t * 3 + 2 * i, 0)
    return pose


@cena('25', 45.44)
def c25():
    dia((0, 2.30)); lu = next(o for o in bpy.context.scene.objects if o.name.startswith('nuvem')) if False else None; so_ = bola('solzin', (0, 3.4, 2.3), (.17, .05, .17), emissao('#FFD23C', 1.0)); F = [feno((x, y, 0), .50, h, 30, 1.0, None, i) for i, (x, y, h) in enumerate(((-.62, .10, .75), (.62, .10, .75), (0, .42, .95)))]; T = coelho((0, -.40, .02), 0, e=1.75, palp=.36); K = [capim((0, 0, 0), 5, .20, None, (0, 0, 0), 1, i) for i in range(2)]; J = juninho((.62, .62, .02), -12, (-.4, -.4), (0, 0, 0), None, 'reta', .06); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.10), 62, (0, -.4, .7)))
    def pose(t):
        C(t); so_.location.x = -.62 + .58 * t; w = SEN(t * 18); cab(T, 6 + 3 * abs(w), 3 * w, 0); rosto(T, 0, .0, .38); orelha(T, 0, 4 * w); T['bocas']['feliz'].location = (.012 * w, 0, 0)
        for i, (k, s) in enumerate(zip(K, (1, -1))): u = (t * 1.7 + .5 * i) % 1; k.location = (s * (.10 + .02 * w), -.40 - .20 * 1.75, .55); k.rotation_euler = (R(20), R(s * (70 + 20 * u)), 0); k.scale = (max(.05, 1.3 * (1 - u)),) * 3
        [setattr(o, 'scale', (1, 1, 1 - .26 * t / 2.4)) for o in F]; rosto(J, -.5, -.3, pisca(t, (.5, 1.4), .30)); cab(J, 4, 0, -6)
    return pose


@cena('26', 47.83)
def c26():
    dentro_de_casa(False, cor_='#A9D6EA', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC']); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 22, '#fff1df'); L = apelido('DENTISTA', 1.98, -.10, .27); cd = vazio('cadd', (-.22, .10, .02)); bolha('cdb', [((0, .02, .34), (.36, .30, .11)), ((0, .26, .46), (0, .40, 1.02), .24, .20)], massa('#12A5A0', digital=.3, brilho=.6), .018, 6, cd); prato('cdp', (0, .05, .14), .10, .26, inox(), cd); prato('cdq', (0, .05, .03), .32, .05, inox(), cd, chanfro=.015); T = coelho((-.22, -.02, .42), 6, e=1.28, palp=.04, boca='aberta'); bolha('babad', [((0, -.150, .235), (.085, .020, .070))], massa('#BFE3F5', digital=0), .008, 3, T['raiz'], mao=0)
    f = feno((0, 0, 0), .34, .80, 60, 1.0); g = vazio('drf', (.46, -.12, .02)); f.parent = g; h = vazio('drc', (0, -.24, .52), g); E = [olho('of%d' % s, (s * .085, 0, 0), .060, h, (0, 0), iris='#3F8F4F', pupila=.62) for s in (1, -1)]; EP = [palpebra('pf%d' % s, (s * .085, 0, 0), (.060, .056, .066), massa('#BFB04A', digital=0), h, .22, 0) for s in (1, -1)]; [PARES.append(p) for p in zip(E, EP)]; prato('esp', (0, -.06, .15), .075, .018, inox(), h, rot=(80, 0, 0), chanfro=.005); rolinho('tira', [(-.24, .05, .12), (-.12, -.03, .14), (0, -.05, .15), (.12, -.03, .14), (.24, .05, .12)], .014, massa('#FFFFFF', digital=0), h); bolha('masc', [((0, -.055, -.12), (.12, .040, .060))], massa('#BFE3F5', digital=0), .009, 3, h, mao=0); es = vazio('espel', (0, 0, 0)); rolinho('esc', [(0, 0, 0), (0, 0, .28)], .010, inox(), es); prato('esd', (0, 0, .31), .045, .012, inox(), es, rot=(70, 0, 0), chanfro=.003); C = Cam((0, (.04, -4.6, 1.35), (.04, 0, 1.08), 64, (0, -.2, .9)))
    def pose(t):
        C(t); cair(L, t, .54, .03); w = SEN(t * 15); aponta(es, (.26, -.38, .58), (.02 + .05 * w, -.34, .80 + .02 * w), 0); T_ = dict(olhos=E); [mirar(e, -.7, .1) for e in E]; g.rotation_euler = (0, R(-5 + 2 * w), 0); rosto(T, .2, .5, .0 if t > .3 else .14); cab(T, -14, 0, 0); orelha(T, 0, 20, 40); T['bocas']['aberta'].scale = (1, 1, 1.05)
    return pose


# ---------- 49 a 59 s: o fio é cipó, a armadura ----------
@cena('27', 49.12)
def c27():
    dia(None); F = feno((-.62, .50, 0), .46, .60, 40); T = coelho((-.10, .0, .02), 0, e=1.9, palp=.20); tomada((.50, 1.485, .62), e=1.1); carregador((.50, 1.38, .62), e=1.05); cabo([(.50, 1.34, .52), (.52, 1.1, .16), (.62, .5, .05), (.44, .05, .05), (.66, -.35, .05), (.30, -.72, .05), (.80, -1.0, .05)]); K = capim((0, 0, 0), 4, .17, T['cabeca'], (90, 20, 0), .8); K.location = (.03, -.150, -.066); C = Cam((0, (.10, -4.3, 1.15), (.10, 0, .98), 62, (0, -.3, .8)))
    def pose(t):
        C(t); a = vai(t, .85, 1.0, 0, 1); b = vai(t, 1.35, 1.5, 0, 1); w = SEN(t * 17) * (t < .85); T['bocas']['feliz'].location.x = .010 * w; esconde(K, t > .72); K.scale = (max(.05, .8 * (1 - t / .8)),) * 3; rosto(T, .85 * a, -.35 * b, vai(t, .85, 1.0, .40, .16) if t > .8 else .40); cab(T, 4 + 6 * b, 0, 22 * a); T['raiz'].rotation_euler = (0, 0, R(34 * b)); orelha(T, 0, 0, 0); orelha(T, 0, 0, 60 * a * (1 - b), -1); T['raiz'].location.x = -.10 + .20 * vai(t, 1.55, 1.95, 0, 1)
    return pose


@cena('28', 51.53)
def c28():
    limpar(); PARES.clear(); ceu('#e6f7b8', '#7fc86a', .95); sol((44, 6, -28), 3.0, '#fff2cf', 7); area((-1.6, -3, 2.4), (0, 0, 1.2), 2.0, 46, '#fff6df'); tijolo('chaom', (0, 2, -.05), (12, 10, .12), massa('#5FAF4F', digital=.6), .02, torto=.03, cortes=20); [arvore((x, y, 0), e) for x, y, e in ((-1.15, 1.8, 1.7), (1.25, 2.2, 1.8), (.1, 3.4, 1.9))]; [bolha('moita', [((x + dx, y, .16), (.24, .22, .24)) for dx in (-.2, 0, .2)], massa('#4FA45A', digital=.5), .025, 4) for x, y in ((-.95, .5), (1.0, .6), (.3, 1.4))]
    q = vazio('balanco', (0, .0, 3.35)); fio = rolinho('cabo', [(0, 0, .3), (0, 0, -.8), (0, 0, -1.9)], .024, FIO(), q); cg = carregador((0, 0, -2.0), (0, 0, 0), .95, q); cipo((0, -.02, -.1), (0, -.02, -1.0), 5, q); T = coelho((0, 0, -2.36), 0, pose='pe', e=1.35, boca='aberta', palp=.0, maos={1: [(.160, -.060, .480), (.235, -.110, .640)], -1: [(-.150, -.04, .44), (-.230, -.06, .50)]}, pai=q); T['raiz'].location = (-.30, .12, -2.62); bolha('tanga', [((0, -.02, .125), (.142, .135, .060))], massa('#C98544', digital=.4), .012, 3, T['raiz']); C = Cam((0, (0, -5.4, 1.55), (0, 0, 1.40), 62, (0, 0, 1.2)))
    def pose(t):
        C(t); a = 19 * SEN(-1.2 + t * 2.5) - 3; q.rotation_euler = (0, R(-a), 0); cab(T, -8, 0, 0); rosto(T, .4, .1, pisca(t, (.9,), .02)); orelha(T, 24, 0); [setattr(p, 'rotation_euler', (R(24 * SEN(t * 9 + s)), 0, 0)) for s, p in T['pernas'].items()]; T['bocas']['aberta'].scale = (1.1, 1, 1.2)
    return pose


@cena('29', 53.25)
def c29():
    dia(None); T = coelho((-.05, .05, .02), 0, e=1.95, palp=.10); tomada((.48, 1.485, .62), e=1.1); carregador((.48, 1.38, .62), e=1.05); cabo([(.48, 1.34, .52), (.52, 1.0, .20), (.50, .30, .34), (.24, -.18, .60), (-.08, -.335, .62), (-.40, -.20, .52), (-.66, .10, .12), (-.95, .3, .05)]); Z = [rolinho('raioz', [(0, 0, 0), (.10, 0, .10), (.05, 0, .13), (.17, 0, .26)], .020, emissao('#FFE14D', 1.3), raios=[.6, 1, 1, .2]) for _ in range(8)]; [setattr(o.data.splines[0], 'order_u', 2) for o in Z]; rd = random.Random(9); PF = [rolinho('arrep', [(0, 0, 0), (0, 0, .11)], .030, feltro(PELO), T['raiz'] if k < 12 else T['cabeca'], raios=[1, .1]) for k in range(22)]; v = vo((.72, .75, .02), -30, (-.6, -.3), (0, 0, 0), {1: [(.30, -.22, .84), (.20, -.36, .96), (.08, -.42, 1.06)], -1: [(-.30, -.22, .84), (-.22, -.36, .96), (-.06, -.42, 1.08)]}, 'torta')
    for k, o in enumerate(PF): a = rd.uniform(-1, 1) * 2.2; b = rd.uniform(-.2, 1); d = Vector((SEN(a) * CO(b), -abs(CO(a)) * .4 * CO(b), SEN(b))).normalized(); c = Vector((0, .10, .165)) if k < 12 else Vector((0, .01, .02)); r_ = .160 if k < 12 else .132; o.location = tuple(c + d * r_); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    C = Cam((0, (0, -4.2, 1.10), (0, 0, .98), 62, (0, -.3, .8)))
    def pose(t):
        C(t); z = .95 <= t < 1.38; k = t >= .95; [setattr(o, 'hide_render', not z or (int(t * 12) + i) % 3 == 0) for i, o in enumerate(Z)]
        for i, o in enumerate(Z): a = i * M.tau / 8 + int(t * 12) * .5; o.location = (-.08 + SEN(a) * .36, -.42, .66 + CO(a) * .30); o.rotation_euler = (0, a, 0)
        esconde(vazio, False) if False else None; [setattr(o, 'hide_render', not k) for o in PF]; cab(T, 10 - 8 * abs(SEN(t * 9)) if not k else -6 + treme(t, 70, 4) * z, treme(t, 60, 4) * z, 0); rosto(T, 0, 0, .10 if not k else 0); fala_c(T, 'feliz' if not k else 'triste'); orelha(T, 0, 22 * k + treme(t, 60, 6) * z); T['capac'].location.z = .086 + (pulo(t, .95, .45, .34)); T['capac'].rotation_euler = (R(-6), R(24 * pulo(t, .95, .45, 1)), 0); T['raiz'].location.y = .05 + .14 * vai(t, .95, 1.1, 0, 1); rosto(v, -.5, -.4, .30 if t < 1.0 else 0); cab(v, 0, 0, 0); v['raiz'].location.z = .02 + pulo(t, 1.0, .3, .10)
    return pose


@cena('30', 54.93)
def c30():
    dia((.62, 2.38)); v = vo((0, .22, .02), 0, (0, -.7), (14, 0, 0), {1: [(.36, -.14, .78), (.36, -.34, .82), (.26, -.48, .88)], -1: [(-.36, -.14, .78), (-.36, -.34, .82), (-.26, -.48, .88)]}, 'feliz'); VE = massa('#3FA64B', digital=.15, brilho=.7); FA = massa('#F4D23C', digital=0); g = vazio('mang', (0, -.60, .92)); pts = [(-.30, 0, 0), (-.10, 0, -.02), (.16, 0, 0), (.40, .02, .02), (.70, .06, -.10), (.86, .10, -.50), (.60, .10, -.86), (.10, .0, -.88), (-.40, -.05, -.88)]; rolinho('mgt', pts, .062, VE, g); rolinho('mgl', [(x, y - .060, z_ + .012) for x, y, z_ in pts], .010, FA, g); prato('mgb', (-.325, 0, 0), .078, .05, ouro(), g, rot=(0, 90, 0), chanfro=.012); prato('mgf', (-.352, 0, 0), .046, .01, massa('#12301A', digital=0), g, rot=(0, 90, 0), chanfro=.001); fz = vazio('fioz', (0, -.60, .92)); cabo([(-.34, 0, 0), (-.60, -.02, .02), (-.80, 0, -.20), (-1.2, .1, -.5)], .024, fz); T = coelho((-.60, -.55, .02), 20, e=1.05, palp=.34); C = Cam((0, (0, -4.7, 1.38), (0, 0, 1.10), 62, (0, -.6, .9)))
    def pose(t):
        C(t); u = (t * 2.2) % 1; fz.location.x = .16 * u; v['bracos'][-1].rotation_euler = (0, R(-10 * (1 - u)), R(12 * u)); rosto(v, -.2, -.7, pisca(t, (.9, 1.9), .34)); cab(v, 14, 0, -4); rosto(T, .5, .8, .34); cab(T, -8, 0, 10); g.rotation_euler = (0, R(1.5 * SEN(t * 14)), 0)
    return pose


@cena('31', 57.70)
def c31():
    dia(None); L = apelido('ARMADURA', 2.06, -.10, .262); VE = massa('#3FA64B', digital=.15, brilho=.7); ouro_ = ouro(); q = vazio('cavaleiro', (.44, -.10, .02)); pts = [(.30, .30, .03), (.10, .10, .04), (-.02, 0, .10), (0, 0, .40), (0, 0, .74)]; rolinho('mgt', pts, .075, VE, q); rolinho('mgl', [(x, y - .074, z_) for x, y, z_ in pts], .011, massa('#F4D23C', digital=0), q); el = elmo(q, (0, -.01, .92), 1.25); ec = escudo(q, (-.20, -.17, .46), 1.15); rolinho('brz', [(-.06, -.04, .52), (-.13, -.10, .50), (-.19, -.12, .48)], .030, VE, q); T = coelho((-.42, -.05, .02), 34, e=1.6, palp=.10); E_ = estrela((-.06, -.40, .62), .2, '#FFFFFF'); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.10), 64, (0, -.2, .8)))
    def pose(t):
        C(t); cair(L, t, .52, .03); k = pulo(t, .02, .30, 1) + pulo(t, .62, .30, 1); T['raiz'].location.x = -.44 + .14 * k; cab(T, 10 * k + (treme(t, 60, 5) if .20 < t < .5 or .80 < t < 1.15 else 0), 0, 0); b = (.15 < t < .30) or (.76 < t < .92); esconde(E_, not b); E_.scale = (.20,) * 3; ec.rotation_euler = (0, 0, R(-10 + 14 * b)); q.rotation_euler = (0, R(3 * b), 0); rosto(T, .4, .1, .10 if t < .95 else 0); fala_c(T, 'feliz' if t < .9 else 'triste'); el.location.z = .92 + .02 * SEN(t * 8); [setattr(d, 'rotation_euler', (R(4), R(treme(t, 70, 9) * (t > .8)), 0)) for d in T['dentes']]
    return pose


# ---------- 59 a 74 s: o tapete, a toca e a casa própria ----------
@cena('32', 59.22)
def c32():
    dia((-.62, 2.38)); VE = massa('#3FA64B', digital=.15, brilho=.7); mg = rolinho('mgt', [(-1.4, .2, .07), (-.8, -.1, .07), (-.3, .15, .07), (.0, .5, .07), (-.4, 1.0, .07), (-1.2, 1.1, .07)], .062, VE); tapete((.42, -.40, .03), 8); T = coelho((-.40, -.30, .02), 40, e=1.45, palp=.10); v = vo((.40, .85, .02), -6, (0, -.6), (10, 0, 0), {s: [(s * .34, -.08, .86), (s * .30, -.18, 1.04), (s * .20, -.22, 1.16)] for s in (1, -1)}, 'reta'); C = Cam((0, (0, -5.2, 1.38), (0, 0, 1.02), 62, (0, -.2, .7)))
    def pose(t):
        C(t); n = 2.6; q = min(max(0, t - .45) * n, 2.98); u = q % 1; f = SEN(M.pi * min(1, u / .8)) if t > .45 and q < 2.9 else 0; T['raiz'].location = (-.42 + (int(q) + min(1, u / .8)) * .235, -.30 - .10 * q / 3, .02 + .20 * f); T['raiz'].rotation_euler = (0, 0, R(vai(t, .3, .45, -20, 66) + vai(t, 1.55, 1.75, 0, -56))); orelha(T, 36 * f); cab(T, vai(t, 1.75, 1.95, 0, 24), 0, 0); rosto(T, 0, vai(t, 1.75, 1.9, 0, -.6), .10); rosto(v, 0, -.7, .30 if t < 1.6 else 0); cab(v, 10, 0, treme(t, 40, 2) * (t > 1.7)); v['raiz'].location.z = .02 + pulo(t, 1.62, .3, .10)
    return pose


@cena('33', 61.90)
def c33():
    dia(None); T = coelho((0, .20, .02), 0, pose='pe', e=2.05, palp=.36, boca='triste', maos={s: [(s * .165, -.05, .30), (s * .135, -.12, .20)] for s in (1, -1)}); tv = prato('telab', (0, -.17 * 1.0, .44), .30, .03, massa('#24356E', digital=0, brilho=.7), rot=(90, 0, 0), chanfro=.008); rolinho('telar', [(CO(a) * .305, -.185, .44 + SI(a) * .305) for a in [k * M.tau / 20 for k in range(20)]], .026, ouro(), fechado=True); CA = massa('#F4A3A8', digital=.2, brilho=.7); cn = [rolinho('cano', p, .066, CA) for p in ([(-.17, -.23, .66), (-.17, -.24, .52), (-.12, -.24, .42), (0, -.24, .40), (.12, -.24, .40), (.17, -.24, .33), (.17, -.23, .22)],)]; nv = vazio('novelo', (0, -.30, .41)); [rolinho('nvl', [(CO(a) * .115 * CO(b), SI(b) * .06 - .02, SI(a) * .115) for a in [j * M.tau / 12 for j in range(12)]], .020, massa(c, digital=0), nv, fechado=True, rot=(k * 27, k * 40, k * 35)) for k, (b, c) in enumerate(((0, '#D8343B'), (.3, '#F4B92E'), (.6, '#12A5A0'), (.1, '#FFF6E4'), (.4, '#D8343B'), (.7, '#F4B92E')))]; bola('nvm', (0, 0, 0), (.10, .055, .10), massa('#C9423A', digital=0), nv); FF = [rolinho('fiolã', [(0, 0, 0), (.01, 0, .05), (-.01, 0, .10)], .012, massa(c, digital=0)) for c in ('#D8343B', '#F4B92E', '#12A5A0', '#D8343B')]; C = Cam((0, (0, -4.4, 1.18), (0, 0, 1.02), 62, (0, -.2, .8)))
    def pose(t):
        C(t); k = min(1, vai(t, .05, .75, 0, 1)); nv.scale = (max(.05, .35 + .75 * k + .06 * SEN(t * 9)),) * 3; nv.rotation_euler = (0, t * .6, 0)
        for i, o in enumerate(FF): u = (t * 1.5 + i / 4) % 1; o.location = (-.17 + (.10 * max(0, u - .5)), -.33, .70 - .30 * u); o.hide_render = t > 1.25
        rosto(T, 0, -.7, .36); cab(T, 8, 0, 3 * SEN(t * 5)); orelha(T, 0, 20 * k, 60 * k); [setattr(q, 'rotation_euler', (R(6 * SEN(t * 8)), 0, 0)) for q in T['bracos'].values()]
    return pose


@cena('34', 63.98)
def c34():
    limpar(); PARES.clear(); ceu('#dff3ff', '#8fd0f5', 1.0); sol((42, 4, -24), 2.6, '#fff0d8', 7); area((0, -3.4, 1.6), (0, 0, .8), 2.0, 80, '#ffe4c4'); TE, TE2 = massa('#8A5A3C', digital=.6), massa('#5E3A28', digital=.4); tijolo('terra', (0, .90, .55), (5, .8, 2.2), TE2, .03, torto=.03, cortes=24); bolha('gramac', [((x, .55, 1.72 + .03 * SEN(x * 6)), (.26, .60, .12)) for x in [-1.8 + .3 * k for k in range(13)]], massa('#6BBF59', digital=.6), .030, 4); [flor_((x, .10, 1.80), c) for x, c in ((-.75, '#F2668B'), (.72, '#F4B92E'))] if 'flor_' in globals() else None; arvore((.85, 1.6, 1.5), .9)
    bolha('terraf', [((x, .30, z_), (.30, .26, .24)) for x in (-1.5, -1.1, -.7, -.3, .1, .5, .9, 1.3, 1.7) for z_ in (1.50, 1.28, .02, -.2)], TE, .035, 5); [bola('pedra', (x, .10, z_), (.07, .05, .055), massa('#B9A58F', digital=.3)) for x, z_ in ((-.6, 1.32), (.35, 1.45), (.8, 1.30), (-.2, .06), (.6, .02), (-.85, .08))]; osso((.40, .06, .08), 1.3); T = coelho((-.5, .12, .24), 70, pose='pe', e=1.25, palp=.12, maos={s: [(s * .10, -.12, .40), (s * .03, -.21, .42)] for s in (1, -1)}); pc = picareta(None, (0, 0, 0), 1.35); lm = prato('lampi', (0, -.150, .095), .034, .03, emissao('#FFF3C4', 1.2), T['cabeca'], rot=(90, 0, 0), chanfro=.006); pa = bolha('parede_', [((x, .10, z_), (.26, .22, .24)) for x in (.15, .45, .8, 1.1) for z_ in (.36, .66, .96)], TE, .035, 4); F_ = lascas(14, ('#8A5A3C', '#B07A52'), .030); C = Cam((0, (0, -5.0, 1.25), (0, 0, 1.08), 62, (0, 0, .7)))
    def pose(t):
        C(t); f = (t * 3.2) % 1; k = 1 - f if f < .35 else 0; a = -50 * (1 - max(0, (.35 - f) / .35)) if False else (-54 + 74 * min(1, f / .30) if f < .30 else 20 - 74 * (f - .30) / .70); x = -.55 + .16 * t; T['raiz'].location = (x, .0, .24); pa.location.x = .16 * t; pc.location = (x + .30, -.16, .84); pc.rotation_euler = (0, R(a + 40), 0); [setattr(q, 'rotation_euler', (R(-.35 * a), 0, 0)) for q in T['bracos'].values()]; voa(F_, t, (x + .62, -.10, .62), 1.3, 3.2); rosto(T, 0, 0, .12); cab(T, 6 * SEN(t * 20), 0, 0); orelha(T, 20 + 10 * SEN(t * 20)); lm.hide_render = False
    return pose


@cena('35', 66.18)
def c35():
    dia((.60, 2.38)); v = vo((.0, .52, .02), 0, (0, -.6), (10, 0, 0), {s: [(s * .38, -.12, .72), (s * .47, -.34, .66), (s * .44, -.52, .66)] for s in (1, -1)}, 'feliz'); g, B = caixa((0, -.35, 1.2), .84, .62, .56, buracos=False); T = coelho((-.72, -.72, .02), 40, e=1.0, palp=.06); po = poeira([(-.4, -.75), (.4, -.75)]); C = Cam((0, (0, -5.0, 1.42), (0, 0, 1.06), 62, (0, -.4, .8)))
    def pose(t):
        C(t); k = min(1, max(0, (t - .85) / .22)) ** 2; g.location.z = .50 - .48 * k + .03 * SEN(t * 9) * (t < .85); amassa(g, t, 1.07, .20, .35); [setattr(q, 'rotation_euler', (R(30 * vai(t, .95, 1.2, 0, 1)), 0, 0)) for q in v['bracos'].values()]; rosto(v, 0, vai(t, .9, 1.1, -.3, -.8), pisca(t, (.5, 1.6), .30)); rosto(T, .5, .6 - .4 * k, .02); T['raiz'].location.z = .02 + pulo(t, 1.08, .34, .16); cab(T, -8, 0, 0); orelha(T, 0, 14 * k); sobe_po(po, t, 1.05, 1.5, .06)
    return pose


@cena('36', 68.35)
def c36():
    dia(None); g, B = caixa((0, -.10, .02), 1.12, .80, .74, buracos=True); f = feno((0, 0, 0), .50, .40, 50, 1.0, g); v = None; TB = [o for o in g.children if o.name.startswith('tocab')]; E_ = [estrela((s * .27, -.62, .22), .2, '#FFD23C') for s in (-1, 1)]; T = coelho((0, 0, 0), 0, e=1.0, palp=.05, chapeu=True); T['raiz'].parent = g; C = Cam((0, (0, -4.6, 1.30), (0, 0, .92), 62, (0, -.5, .5)))
    def pose(t):
        C(t); k = cai(t, .0, .30); f.location = (0, 0, .34 + 1.7 * (1 - k)); f.scale = (1, .75, 1)
        for i, (b, r_) in enumerate(zip(B, TB)): t0 = .95 + .30 * i; on = t >= t0; b.hide_render = not on; r_.hide_render = not on; u = t - t0; esconde(E_[i], not 0 <= u < .17); E_[i].scale = (.26,) * 3
        q = cai(t, 1.32, .26); T['raiz'].location = (.27, -.34 - .10 * q, -.14); T['raiz'].scale = (.80,) * 3; esconde(T, t < 1.36); rosto(T, 0, 0, .05); cab(T, 0, 0, 8 * SEN(t * 9)); orelha(T, 60 * (1 - q) + 20)
    return pose


@cena('37', 70.20)
def c37():
    dia(None); g, B = caixa((0, -.05, .02), 1.10, .78, .70, aberta=False, buracos=False); PO = vazio('po', (-.24, -.40, .0), g); tijolo('por', (0, -.012, .24), (.30, .04, .48), massa('#D8343B', digital=.2), .012, pai=PO); bola('pom', (.10, -.045, .23), .020, ouro(), PO, seg=14); tijolo('pov', (0, -.036, .36), (.14, .012, .12), massa('#8FD0F5', digital=0, brilho=.8), .006, pai=PO, torto=0, cortes=0)
    JA = vazio('ja', (.26, -.40, .38), g); tijolo('jab', (0, -.012, 0), (.36, .04, .32), massa('#FFF6E4', digital=0), .012, pai=JA, torto=0); tijolo('jav', (0, -.026, 0), (.29, .03, .25), massa('#8FD0F5', digital=0, brilho=.8), .006, pai=JA, torto=0, cortes=0); [tijolo('jac', (a, -.044, b), (w, .012, h), massa('#FFF6E4', digital=0), .003, pai=JA, torto=0, cortes=0) for a, b, w, h in ((0, 0, .020, .25), (0, 0, .29, .020))]; tijolo('jaf', (0, -.075, -.19), (.36, .09, .07), massa('#A9623F', digital=0), .012, pai=JA, torto=0); [bola('jaff', (x, -.09, -.13), .040, massa(c, digital=0), JA, seg=14) for x, c in ((-.12, '#F2668B'), (0, '#F4B92E'), (.12, '#F2668B'))]
    PX_ = vazio('px', (.16, .02, .72), g); caixa((0, 0, 0), .62, .56, .40, 1.0, False, False, PX_); tijolo('pxj', (0, -.295, .22), (.20, .03, .18), massa('#8FD0F5', digital=0, brilho=.8), .008, pai=PX_, torto=0); tijolo('pxz', (0, -.05, .47), (.80, .74, .035), massa(PAL['zinco'], digital=.4, brilho=.7), .010, (6, 0, 0), PX_); rolinho('pxe', [(-.46, -.30, -.68), (-.46, -.30, -.1), (-.46, -.24, .02)], .018, massa('#A9623F', digital=0), PX_); an = vazio('ant', (.22, .05, .50), PX_); rolinho('ana', [(0, 0, 0), (0, 0, .20)], .012, inox(), an); prato('anp', (0, -.04, .22), .10, .02, inox(), an, r2=.11, rot=(60, 0, 0), chanfro=.004)
    T = coelho((-.66, -.55, .02), 30, pose='pe', e=.95, palp=.10, maos={1: [(.14, -.10, .42), (.10, -.18, .50)], -1: [(-.14, -.06, .34), (-.10, -.14, .30)]}); m_ = martelo(T['bracos'][1], tuple(T['bracos'][1]['mao']), (30, 0, 0)); po = poeira([(-.3, -.6), (.3, -.6), (.1, -.5)]); C = Cam((0, (-.08, -5.3, 1.45), (-.08, 0, .98), 62, (0, -.4, .7)))
    def pose(t):
        C(t)
        for o, t0 in ((PO, .42), (JA, .92), (PX_, 1.58)): k = cai(t, t0, .28); o.scale = (max(.001, k),) * 3; esconde(o, k <= 0)
        for i, t0 in enumerate((.42, .92, 1.58)): g.scale = (1, 1, 1)
        b = max(0, 1 - min([abs(t - x) for x in (.42, .92, 1.58)]) * 6); g.rotation_euler = (0, R(2.5 * b * SEN(t * 50)), 0); T['bracos'][1].rotation_euler = (R(-50 * abs(SEN(t * 14)) + 20), 0, 0); T['raiz'].location.x = -.66; rosto(T, .6, .2, pisca(t, (.7, 1.8), .10)); cab(T, 0, 0, 14); T['raiz'].location.z = .02 + .03 * abs(SEN(t * 14)); po_ = [x for x in (.42, .92, 1.58) if t >= x]; sobe_po(po, t, po_[-1] if po_ else 9, 1.2, .1 if len(po_) < 3 else .8, .4)
    return pose


@cena('38', 72.81)
def c38():
    quintal(False, roupa=False); L = apelido('CASA|PRÓPRIA', 2.14, -.20, .30, 0, 84); g, B = caixa((.16, .30, .02), 1.10, .78, .70, aberta=False, buracos=False); tijolo('por', (-.24, -.42, .24), (.30, .04, .48), massa('#D8343B', digital=.2), .012, pai=g); bola('pom', (-.14, -.45, .23), .020, ouro(), g, seg=14); tijolo('jab', (.26, -.41, .38), (.36, .04, .32), massa('#FFF6E4', digital=0), .012, pai=g, torto=0); tijolo('jav', (.26, -.43, .38), (.29, .03, .25), massa('#8FD0F5', digital=0, brilho=.8), .006, pai=g, torto=0, cortes=0); PX_ = vazio('px', (.12, .02, .72), g); caixa((0, 0, 0), .62, .56, .40, 1.0, False, False, PX_); tijolo('pxj', (0, -.295, .22), (.20, .03, .18), massa('#8FD0F5', digital=0, brilho=.8), .008, pai=PX_, torto=0); tijolo('pxz', (0, -.05, .47), (.80, .74, .035), massa(PAL['zinco'], digital=.4, brilho=.7), .010, (6, 0, 0), PX_)
    T = coelho((-.46, -.55, .02), 8, pose='pe', e=1.35, palp=.20, maos={1: [(.150, -.03, .46), (.170, -.05, .58)], -1: [(-.150, -.04, .34), (-.105, -.12, .33)]}); ch = vazio('chave', tuple(Vector(T['bracos'][1]['mao']) + Vector((0, -.045, .04))), T['bracos'][1], esc=1.3); rolinho('cha', [(CO(a) * .045, 0, .06 + SI(a) * .045) for a in [k * M.tau / 10 for k in range(10)]], .012, ouro(), ch, fechado=True); rolinho('chb', [(0, 0, .02), (0, 0, -.12)], .012, ouro(), ch); [tijolo('chd', (.022, 0, z_), (.034, .016, .018), ouro(), .004, pai=ch, torto=0, cortes=0) for z_ in (-.10, -.065)]; C = Cam((0, (0, -5.4, 1.42), (0, 0, 1.18), 62, (0, -.4, .9)))
    def pose(t): C(t); cair(L, t, .52, .025); T['bracos'][1].rotation_euler = (0, R(12 * SEN(t * 12)), 0); cab(T, -4, 4 * SEN(t * 6), 0); rosto(T, 0, 0, pisca(t, (.4, 1.1), .20)); T['raiz'].location.z = .02 + pulo(t, .55, .3, .10); orelha(T, 0, 4 * SEN(t * 12))
    return pose


# ---------- 74 a 86 s: a solidão, a Tesoura, o condomínio ----------
@cena('39', 74.42)
def c39():
    sala((0, 2.26), None, True); so_l = area((0, -1.6, 1.8), (0, 0, .5), .8, 30, '#ffd9a8'); mesa(.52, -.25, 1.7, .70); T = coelho((-.40, -.20, .50), 22, e=1.30, palp=.40, boca='triste'); LE = {}; p2 = [prato('pt', (x, -.32, .535), .17, .022, massa('#FFFDF5', digital=0, brilho=.7), r2=.20) for x in (-.08, .52)]; VL = rolinho('vela', [(.24, .02, .52), (.24, .02, .76)], .030, massa('#FFF3D0', digital=0)); FG = bolha('chama', [((0, 0, 0), .030), ((0, 0, .01), (0, 0, .075), .022, .004)], emissao('#FFB23C', 1.5), .006, 3, None, loc=(.24, .02, .80), mao=0); cd, _ = cadeira((.62, .20, .02), (0, 0, 0), e=1.0, hexa='#8B5CC2'); [capim((x, -.32, .55), 3, .10, None, (0, 0, 0), 1, i) for i, x in enumerate((-.08, .52))]; C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.15), 62, (0, -.3, .9)))
    def pose(t): C(t); rosto(T, vai(t, .5, .65, 0, .8), -.1, pisca(t, (.55, 1.3), .44)); cab(T, vai(t, 1.0, 1.3, 0, 12), 0, vai(t, .5, .65, 0, 14)); orelha(T, 0, 24, 40 + 46 * vai(t, .8, 1.2, 0, 1)); FG.scale = (1, 1, 1 + .22 * SEN(t * 17)); FG.rotation_euler = (0, R(6 * SEN(t * 13)), 0)
    return pose


@cena('40', 76.26)
def c40():
    dia(None); T = coelho((-.42, -.10, .02), 34, e=1.7, palp=.12); tijolo('espm', (.50, .28, .78), (.78, .06, 1.52), massa('#A9623F'), .04, (0, 0, -24)); tijolo('espv', (.485, .245, .78), (.66, .03, 1.38), massa('#BFE3F5', digital=0, brilho=.9), .02, (0, 0, -24), torto=0); E2 = coelho((.46, .22, .06), -34, e=1.30, palp=.12); C = Cam((0, (.09, -5.2, 1.30), (.09, 0, 1.0), 62, (0, -.1, .8)))
    def pose(t):
        C(t); a = 14 * SEN(t * 6.5); b = pulo(t, 1.25, .3, .12)
        for q, s in ((T, 1), (E2, -1)): cab(q, 0, s * a, 0); rosto(q, .3 * s, 0, pisca(t, (.55, 1.5), .12)); orelha(q, 0, 8 * SEN(t * 13)); fala_c(q, 'feliz')
        T['raiz'].location.z = .02 + b; E2['raiz'].location.z = .06 + b * .7
    return pose


@cena('41', 78.38)
def c41():
    dentro_de_casa(False, None, .0); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 34, '#ffcf9e'); RA = raios_luz(1.30, 1.05, 13, 1.7, '#FFF0B8'); T2 = coelho((0, .62, .02), 0, pose='pe', e=1.75, cor_='#C98A5C', chapeu=False, laco='#E8506A', palp=.30, maos={1: [(.150, -.04, .34), (.105, -.10, .27)], -1: [(-.160, -.03, .42), (-.120, -.08, .54)]}, peito='#F3D6B8'); T = coelho((-.62, -.78, .02), 150, e=1.2, palp=.0); H = [coracao((0, 0, 0), .7) for _ in range(4)]; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.10), 62, (0, .4, .9)))
    def pose(t):
        C(t); gira_raios(RA, t, 0, 1.22, 1.10, 1.9, 1.0, .8); k = cai(t, .05, .4); T2['raiz'].location = (0, 1.5 - .9 * k, .02); T2['raiz'].rotation_euler = (0, 0, R(12 * SEN(t * 5))); cab(T2, -6, 14 * SEN(t * 5.5), 0); rosto(T2, 0, 0, (pisca(t, (.75,), .30), pisca(t, (.75, .84), .30))); [setattr(u, 'rotation_euler', (0, R(-s * 20 + 18 * SEN(t * 5.5 + 1)), 0)) for g, u, s in T2['orelhas']]; T['raiz'].location.z = .02 + pulo(t, .45, .3, .16); orelha(T, 0, 0, 0); cab(T, -8, 0, 0)
        for i, h in enumerate(H): v = max(0, t - .45 - .12 * i); h.location = (-.62 + (-.12, .12, 0, .2)[i], -.90, .95 + .9 * v); s = .7 * min(1, v * 6); h.scale = (max(.001, s),) * 3; [setattr(o, 'hide_render', v <= 0) for o in h.children_recursive]
    return pose


@cena('42', 79.66)
def c42():
    dia((0, 2.42)); T = coelho((-.40, -.20, .02), 8, pose='pe', e=1.5, palp=.14, maos={s: [(s * .150, -.03, .33), (s * .105, -.13, .33)] for s in (1, -1)}); T2 = coelho((.40, -.20, .02), -8, pose='pe', e=1.5, cor_='#C98A5C', chapeu=False, laco='#E8506A', peito='#F3D6B8', palp=.20, maos={s: [(s * .150, -.03, .33), (s * .105, -.13, .33)] for s in (1, -1)}); D = []
    for q in (T, T2): g = vazio('dipl', (0, -.185, .335), q['raiz'], (-10, 0, 0)); tijolo('dpb', (0, 0, 0), (.27, .016, .19), massa('#FFF6DC', digital=0), .006, pai=g, torto=0); [tijolo('dpl', (0, -.010, z_), (w, .004, .012), massa('#C9A66B', digital=0), .001, pai=g, torto=0, cortes=0) for z_, w in ((.055, .18), (.028, .20), (.001, .20))]; c = certo((.055, -.016, -.045), .24); c.parent = g; fi = prato('dpf', (-.07, -.012, -.045), .026, .010, massa('#D8343B', digital=0), g, rot=(90, 0, 0), chanfro=.002); D.append((g, c))
    v = vo((0, .85, .02), 0, (0, -.6), (8, 0, 0), None if False else 'cintura', 'feliz'); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.06), 62, (0, -.4, .8)))
    def pose(t):
        C(t)
        for i, (g, c) in enumerate(D): k = cai(t, .22 + .22 * i, .24); c.scale = (max(.001, .24 * (1.8 - .8 * k) if k > 0 else 0),) * 3; esconde(c, k <= 0)
        for i, q in enumerate((T, T2)): q['raiz'].location.z = .02 + pulo(t, .22 + .22 * i, .26, .09); cab(q, 0, 0, (-14 if i else 14) * vai(t, .95, 1.1, 0, 1)); rosto(q, (-.6 if i else .6) * (t > .95), 0, pisca(t, (.7, 1.6), .14)); orelha(q, 0, 5 * SEN(t * 8 + i))
        rosto(v, 0, -.6, pisca(t, (1.0,), .32)); cab(v, 8, 0, 4 * SEN(t * 5))
    return pose


def clone(T, loc, vira=0, e=1.0):
    """Cópia barata (mesmas malhas) de um coelho, com os olhos do jeito que estão."""
    M_ = {}; g = vazio('clone', (0, 0, 0))
    def cp(o, pai):
        n = o.copy(); bpy.context.scene.collection.objects.link(n); n.parent = pai; n.matrix_parent_inverse = o.matrix_parent_inverse; M_[o.name] = n; [cp(q, n) for q in o.children]; return n
    r = cp(T['raiz'], g); g.location = loc; g.rotation_euler = (0, 0, R(vira)); g.scale = (e,) * 3; r.location = (0, 0, 0); r.rotation_euler = (0, 0, 0); r.scale = (1, 1, 1); return g


@cena('43', 81.94)
def c43():
    dia((-.62, 2.42)); B = [coelho((9, 0, 0), 0, cor_=c, chapeu=False, palp=.08, boca=b) for c, b in (('#FBF4EA', 'feliz'), ('#C98A5C', 'aberta'), ('#8E6E5A', 'feliz'), ('#F3D6B8', 'feliz'))]; bpy.context.view_layer.update(); acertar_brilhos() if 'acertar_brilhos' in globals() else None; rd = random.Random(11); L = []
    for j, (y, n, z_, e) in enumerate(((1.10, 5, .64, 1.0), (.62, 5, .34, 1.0), (.10, 5, .02, 1.05), (-.45, 4, .02, 1.1))):
        for i in range(n): x = (i - (n - 1) / 2) * (.42 if n == 5 else .46) + rd.uniform(-.05, .05); L.append((clone(B[(i + 2 * j) % 4], (x, y, z_), rd.uniform(-22, 22), e * rd.uniform(.82, 1.05)), z_, rd.uniform(0, 1), j))
    J = juninho((.05, 1.02, .62), 0, (0, 0), (0, 0, 0), {s: [(s * .30, -.02, .98), (s * .28, -.04, 1.20), (s * .16, -.04, 1.34)] for s in (1, -1)}, 'triste', .0); tijolo('pufe', (0, .62, .16), (2.4, .46, .30), massa('#F2668B'), .05); tijolo('pufe', (0, 1.12, .31), (2.4, .56, .60), massa('#F4B92E'), .05); C = Cam((0, (0, -5.2, 1.65), (0, 0, 1.10), 62, (0, 0, .7)))
    def pose(t):
        C(t)
        for i, (g, z_, f, j) in enumerate(L): t0 = .05 + .055 * ((i * 7) % len(L)); k = cai(t, t0, .26); u = (t * 2.6 + f) % 1; g.location.z = z_ + .13 * SEN(M.pi * u) * (t > t0 + .26); e_ = .95 * max(.001, k); g.scale = (e_, e_, e_ * (1 + .07 * SEN(M.pi * u))); esconde(g, k <= 0)
        cab(J, 0, 0, treme(t, 34, 6)); rosto(J, .5 * SEN(t * 17), -.4, 0); J['raiz'].location.z = .62
    return pose


@cena('44', 83.95)
def c44():
    quintal(False, roupa=False); L = apelido('CONDOMÍNIO', 2.12, -.30, .235, 0, 84); g, W_ = predio((-.30, .42, .02), (3, 3)); K = [coelho((x, y - .02, z_ - .36), 0, cor_='#FBF4EA' if i == 4 else ('#F3D6B8', '#C98A5C', '#8E6E5A')[(i + i // 3) % 3], chapeu=i == 4, e=.88, palp=.10 + .1 * (i % 3), pai=g) for i, (x, y, z_) in enumerate(W_)]; v = vo((.70, -.30, .02), -14, (-.3, 0), (0, 0, 0), 'cintura', 'reta', sol=True); qp = quepe(v['cabeca'], (0, .0, .235), (-6, 0, 0), 1.75); C = Cam((0, (.06, -5.6, 1.42), (.06, 0, 1.18), 62, (0, -.1, .9)))
    for q in K: [esconde(q[n]) for n in ('corpo', 'rabo')]; [esconde(p) for D_ in ('bracos', 'pernas') for p in q[D_].values()]
    def pose(t):
        C(t); cair(L, t, .60, .025)
        for i, q in enumerate(K): cab(q, 0, 7 * SEN(t * 7 + i * 1.7), 10 * SEN(t * 4 + i * 2.1)); orelha(q, 0, 5 * SEN(t * 9 + i)); rosto(q, .6 * SEN(t * 4 + i * 2.1), 0, None)
        cab(v, 0, 4 * SEN(t * 5), 0)
    return pose


# ---------- 86 a 107 s: a virada (o perigo era ele quieto) ----------
def _itens(k0, tempos):
    dia(None); I = []
    g = vazio('it0', (0, .10, 1.98)); carregador((-.30, 0, .02), (0, 0, 90), 1.35, g); cabo([(-.30, 0, -.10), (-.10, -.02, -.20), (.10, 0, .10), (.34, 0, -.08), (.50, 0, .06)], .028, g); I.append(g); g = vazio('it1', (0, .30, 1.50), rot=(62, 0, 0)); tp = tapete((0, 0, 0)); tp.parent = g; tp.scale = tuple(.74 * k for k in tp.scale); I.append(g); g = vazio('it2', (0, -.20, .06)); cd, _ = cadeira((0, 0, 0), (0, 0, -20), e=.72); cd.parent = g; T = coelho((0, -.02, .36), -10, e=.86, palp=1, pai=g); I.append(g)
    TQ = [tique((.62, -.25, z_), .95) for z_ in (1.98, 1.50, .56)]; C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.06), 62, (0, 0, 1.0)))
    def pose(t):
        C(t); cab(T, 0, 8 * SEN(t * 5), 0); rosto(T, 0, 0, .97); orelha(T, 0, 5 * SEN(t * 5))
        for i, (g, q) in enumerate(zip(I, TQ)): a = (-.08, .90, 1.80)[i]; esconde(g, t < a); s = 1 if t > a + .3 else max(.001, cai(t, a, .26)); a = tempos[i] - .10; g.scale = (s,) * 3; pinga(q, t, a, .95)
    return pose
@cena('45', 85.51)
def c45(): return _itens(0, (.56, 1.33, 2.34))


@cena('47', 88.77)
def c47():
    dia((-.62, 2.36)); J = juninho((0, -.05, .02), 0, (0, 0), (0, 0, 0), {s: [(s * .36, -.02, .94), (s * .38, -.05, 1.20), (s * .30, -.06, 1.40)] for s in (1, -1)}, 'feliz', .10); oculos_sol(J['cabeca'], -.185, .010, 1.15); CF = particulas(46, [massa(c, digital=0) for c in ('#D8343B', '#F4B92E', '#12A5A0', '#F2668B', '#7CC75B')], .026, ((-1, 1), (-.7, .6), (0, 1)), 5); C = Cam((0, (0, -5.0, 1.42), (0, 0, 1.10), 62, (0, 0, 1.0)))
    def pose(t):
        C(t); f = SEN(t * 13); J['raiz'].location = (.10 * SEN(t * 6.5), -.05, .02 + .09 * abs(f)); J['raiz'].rotation_euler = (0, R(7 * f), R(16 * SEN(t * 6.5))); cab(J, 0, -10 * f, 0); [setattr(q, 'rotation_euler', (R(18 * SEN(t * 13 + s)), R(s * 10 * f), 0)) for s, q in J['bracos'].items()]
        for o, x, y, z_, ph in CF: u = (ph + t * .62) % 1; o.location = (x + .08 * SEN(t * 6 + ph * 9), y, 2.7 - 2.7 * u); o.scale = (.026, .006, .026); o.rotation_euler = (t * 8 + ph * 9, t * 5, 0)
    return pose


@cena('48', 90.33)
def c48():
    dia((-.66, 2.36)); v = vo((.0, .10, .02), 0, (0, 0), (0, 0, 0), {1: [(.36, -.10, .84), (.34, -.26, 1.02), (.235, -.30, 1.13)], -1: [(-.36, -.02, .66), (-.38, -.06, .54), (-.27, -.14, .53)]}, 'reta'); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.06), 62, (0, -.1, 1.1)), (.62, (0, -2.9, 1.22), (0, 0, 1.10), 62, (0, -.1, 1.1)))
    def pose(t): C(t); cab(v, vai(t, .25, .45, 0, 9), 0, vai(t, .25, .45, 0, -12)); rosto(v, vai(t, .25, .4, 0, -.6), vai(t, .3, .45, 0, -.7), .36 if t < .62 else .12 if t < 1.05 else .30)
    return pose


@cena('49', 91.74)
def c49():
    dia(None); tg = vazio('tgf', (0, -.05, .02)); prato('tgb', (0, 0, .16), .50, .30, massa('#E8506A', digital=.2, brilho=.6), tg, r2=.60, chanfro=.03); f = feno((0, 0, .26), .56, .52, 70, 1.0, tg); letras('ALICATE', (0, -.575, .17), .17, massa('#FFFFFF', digital=0), FONTE, (100, 0, 0), .010, tg); ms = mariposa((.2, -.3, 1.2), .8); C = Cam((0, (0, -3.9, .95), (0, 0, .30), 62, (0, -.4, .5)))
    def pose(t): C(t); ms['raiz'].location = (.34 * SEN(t * 5), -.35, 1.16 + .08 * SEN(t * 9)); ms['raiz'].rotation_euler = (R(60), 0, R(20 * SEN(t * 5))); bate(ms, t)
    return pose


@cena('50', 92.67)
def c50():
    dia((.58, 2.36)); T = coelho((-.05, .30, .02), -14, e=1.55, palp=.62, boca='triste', chapeu=False); cp = capacete(None, (.52, -.30, .04), (0, 0, 30), 1.5); fd = fio_novo = cabo([(-1.1, -.55, .05), (-.7, -.75, .05), (-.35, -.50, .05), (.0, -.70, .05), (.3, -.9, .05), (.9, -.7, .05)], .024); C = Cam((0, (0, -4.9, 1.30), (0, 0, .96), 62, (0, .1, .7)))
    def pose(t): C(t); orelha(T, 0, 30, 88); cab(T, 14 + 1.5 * SEN(t * 2.6), 0, 0); rosto(T, 0, -.5, pisca(t, (1.1,), .62)); T['corpo'].scale = (1, 1, 1 + .015 * SEN(t * 2.6))
    return pose


@cena('51', 95.40)
def c51():
    dia(None, cor_='#FFCBA0'); g, H_, M_, Q = relogio_parede((0, 1.40, 1.62), 1.25); T = coelho((0, .10, .02), 0, e=1.25, palp=.60, boca='triste', chapeu=False); L8 = apelido('8 HORAS', 2.62, .6, .28, 0, 86) if False else []; C = Cam((0, (0, -4.9, 1.40), (0, .3, 1.16), 62, (0, .8, 1.2)))
    def pose(t):
        C(t); h = 8 * vai(t, .15, 1.50, 0, 1); H_.rotation_euler = (0, R(30 * h), 0); M_.rotation_euler = (0, R(360 * h), 0); [setattr(q, 'hide_render', h < k + .5) for k, q in enumerate(Q)]; orelha(T, 0, 30, 88); cab(T, 14, 0, 0); rosto(T, 0, -.5, pisca(t, (1.0,), .60)); g.rotation_euler = (0, R(treme(t, 50, 1.5) * (t > 1.5)), 0)
    return pose


@cena('52', 97.30)
def c52():
    dia((.62, 2.36)); v = vo((.10, -.05, .02), 6, (0, 0), (0, 0, 8), {1: [(.36, -.06, .84), (.38, -.12, 1.04), (.265, -.09, 1.10)], -1: [(-.32, -.14, .66), (-.28, -.32, .60), (-.14, -.40, .56)]}, 'torta'); f = telefone((.315, -.150, 1.14), (0, 8, 42), None, .60); T = coelho((-.13, -.46, .40), 10, e=.95, palp=.62, boca='triste', chapeu=False); C = Cam((0, (0, -4.4, 1.30), (0, 0, 1.02), 62, (0, -.3, .9)))
    def pose(t): C(t); cab(v, 4 + 3 * abs(SEN(t * 9)), 0, 8); rosto(v, .4 * SEN(t * 8), 0, pisca(t, (.8,), .06)); orelha(T, 0, 34, 88); cab(T, 14, 8, 0); rosto(T, 0, -.4, .62); v['raiz'].location.x = .10 + .02 * SEN(t * 9)
    return pose


@cena('53', 98.86)
def c53():
    limpar(); PARES.clear(); ceu('#ffb9b9', '#ff9aa0', .72); sol((46, 6, -20), 2.4, '#fff0dc', 7); area((0, -3.2, 1.9), (0, 0, 1.0), 1.8, 70, '#ffe7cf'); tijolo('fundo', (0, 1.4, 1.2), (6, .2, 5), massa('#E8707E', digital=.8, brilho=.6), .03, torto=.03, cortes=20); tijolo('chaoi', (0, 0, -.06), (6, 4, .12), massa('#D85C6C', digital=.6, brilho=.6), .02, torto=.03, cortes=20); [rolinho('tripa', [(-1.6, 1.15, z_), (-.8, 1.10, z_ + .10), (0, 1.15, z_ - .05), (.8, 1.10, z_ + .10), (1.6, 1.15, z_)], .15, massa('#F28E9A', digital=.6, brilho=.7)) for z_ in (1.85, 2.20, 2.55)]
    e1, R1 = esteira((0, .15, 1.15), 1.9); e2, R2 = esteira((0, -.35, .50), 1.9); B1 = [bolota((0, 0, 0), 1.1, None, i) for i in range(5)]; B2 = [bolota((0, 0, 0), 1.1, None, i + 9) for i in range(5)]; em = emissao('#3FD06A', 1.2); lz = bola('luzf', (0, .55, 1.84), .11, em); lv = bola('luzv', (0, .55, 1.84), .115, emissao('#FF3B2F', 1.3)); T = coelho((-.30, -.86, .0), 14, pose='pe', e=1.15, palp=.10); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.16), 62, (0, -.4, .9)))
    def pose(t):
        C(t); s = min(t, .95) + (.10 * (1 - (1 - min(1, (t - .95) / .3)) ** 2) if t > .95 else 0); lz.hide_render = t >= 1.0; lv.hide_render = t < 1.0 or int(t * 8) % 2 == 1
        for i, b in enumerate(B1): u = (i / 5 + s * .42) % 1; b.location = (-1.05 + 2.1 * u, .10, 1.29); b.rotation_euler = (0, u * 9, 0)
        for i, b in enumerate(B2): u = (i / 5 + s * .42) % 1; b.location = (1.05 - 2.1 * u, -.40, .64); b.rotation_euler = (0, -u * 9, 0)
        [setattr(q, 'rotation_euler', (0, s * 9, 0)) for q in R1]; [setattr(q, 'rotation_euler', (0, -s * 9, 0)) for q in R2]; tr = treme(t, 60, .010) * (.95 < t < 1.25); e1.location.x = tr; e2.location.x = -tr; cab(T, -8 if t < 1.05 else 0, 6 * SEN(t * 8) * (t < 1), 0 if t > 1.05 else 20); rosto(T, .5 * (t < 1.05), .4 * (t < 1.05), .14 if t < 1.05 else 0); fala_c(T, 'feliz' if t < 1.05 else 'triste'); orelha(T, 0, 28 * (t > 1.05), 60 * (t > 1.05)); T['raiz'].location.z = pulo(t, 1.02, .28, .12)
    return pose


@cena('54', 100.82)
def c54():
    dia(None); g = vazio('foto', (0, .25, 1.18)); tijolo('ftm', (0, .06, 0), (1.42, .08, 1.52), massa('#A9623F'), .05, pai=g); tijolo('ftt', (0, .01, 0), (1.22, .04, 1.32), massa('#8FD0C8', digital=.3), .01, pai=g, torto=0); T = coelho((0, -.12, -.70), 0, e=1.55, palp=.06, pai=g); c1 = cabo([(-.62, -.40, -.02), (-.30, -.42, -.24), (0, -.44, -.36), (.30, -.42, -.24), (.62, -.40, -.02)], .024, g); X = xis((0, -.62, .02), .80); X.parent = g; X.location = (0, -.62, .0); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.14), 62, (0, -.1, 1.1)))
    def pose(t): C(t); roer(T, t, 40, 6, 8); rosto(T, 0, 0, .08); k = cai(t, .55, .22); X.scale = (max(.001, .80 * (1.6 - .6 * k) if k > 0 else 0),) * 3; esconde(X, k <= 0); g.rotation_euler = (0, R(treme(t, 50, 2) * max(0, 1 - abs(t - .65) * 5)), 0); orelha(T, 10)
    return pose


@cena('55', 102.74)
def c55():
    dia(None, cor_='#C9D3E8'); T = coelho((0, .25, -.16), 0, e=2.7, palp=.66, boca='triste', chapeu=False); C = Cam((0, (0, -4.5, 1.12), (0, .1, .96), 62, (0, -.2, .9)))
    def pose(t): C(t); orelha(T, 0, 34, 88); cab(T, 10, 0, 0); rosto(T, 0, -.35, pisca(t, (.62,), .66))
    return pose


@cena('56', 103.92)
def c56():
    dia(None, cor_='#FFC2B0'); L = apelido('ALARME', 2.12, -.10, .37); g = vazio('sir', (0, -.05, .42)); prato('srb', (0, 0, .08), .44, .16, massa('#4A3A44', digital=.2), g, chanfro=.03); D_ = bolha('srd', [((0, 0, .20), (0, 0, .62), .34, .26), ((0, 0, .66), (.25, .25, .16))], massa('#F0382E', digital=0, brilho=.95), .014, 5, g, mao=0); tijolo('srm', (0, 0, -.18), (1.1, .60, .44), massa('#F4B92E', digital=.3), .04, pai=g); BR_ = [tijolo('facho', (0, -.30, .46), (.16, .03, 1.25), emissao('#FF6A4A', 1.0), .02, pai=g, torto=0, cortes=0) for _ in range(8)]; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.18), 62, (0, -.2, .9)))
    def pose(t):
        C(t); cair(L, t, .52, .03); on = int(t * 10) % 3 < 2; g.rotation_euler = (0, R(treme(t, 40, 3)), 0)
        for i, o in enumerate(BR_): a = i * M.tau / 8 + t * 2.4; o.location = (SEN(a) * .86, .30, .50 + CO(a) * .70); o.rotation_euler = (0, a, 0); o.scale = (1, 1, .42 if on else .28)
    return pose


# ---------- 105 a 121 s: a corrida, o estalo no escuro, a chamada ----------
@cena('57', 105.09)
def c57():
    rua_noite(); muro(.95, .95); v = vo((.10, -.30, .02), 62, (.0, .1), (0, 0, -30), {1: [(.26, -.22, .78), (.10, -.36, .74), (-.06, -.40, .74)], -1: [(-.28, -.20, .76), (-.18, -.34, .72), (-.04, -.40, .70)]}, 'torta'); T = coelho((0, 0, 0), 20, e=.80, palp=.55, boca='triste', chapeu=False); mt = bolha('manta', [((0, .02, .12), (.20, .17, .13)), ((0, -.02, .20), (.16, .13, .07))], massa('#5B9BD5', digital=.5), .014, 5, None); J = juninho((-.62, .15, .02), 66, (0, 0), (0, 0, -26), {s: [(s * .30, -.12, .90), (s * .30, -.26, 1.04), (s * .20, -.30, 1.16)] for s in (1, -1)}, 'triste', .0); [pantufa(q, (s * .125, .0, -.335), 1.15, '#F2668B') for s, q in v['pernas'].items()]
    for s, q in J['pernas'].items(): bpy.context.view_layer.update(); pantufa(q, (s * .085, -.02, -.30), 1.05, '#7CC75B')
    PC = [poeira([(-.1, -.3), (-.8, .1)])]; C = Cam((0, (0, -5.2, 1.32), (0, 0, 1.02), 62, (0, -.2, .9))); [setattr(o, 'visible_shadow', False) for o in bpy.context.scene.objects if o.name.startswith(('lua', 'est'))]; [setattr(o, 'hide_render', True) for q in (*v['pernas'].values(), *J['pernas'].values()) for o in q.children if o.name.split('.')[0] in ('sola', 'tira', 'tornoz', 'fivela', 'chin', 'chinelo', 'solan', 'tiran')]
    def pose(t):
        C(t); x = -.42 + .26 * t; v['raiz'].location = (x + .22, -.30, .02 + .07 * abs(SEN(t * 13))); J['raiz'].location = (x - .52, .15, .02 + .08 * abs(SEN(t * 13 + 1))); v['raiz'].rotation_euler = (R(4), 0, R(58)); anda_vo(v, t, 13, 34); [setattr(q, 'rotation_euler', (R(38 * SEN(t * 13 + 1 + (0 if s == 1 else M.pi))), 0, 0)) for s, q in J['pernas'].items()]; bpy.context.view_layer.update(); p = v['raiz'].matrix_world @ Vector((.0, -.42, .70)); mt.location = (p.x, p.y - .02, p.z - .04); T['raiz'].location = (p.x, p.y - .02, p.z + .02); T['raiz'].rotation_euler = (0, 0, R(24)); orelha(T, 30 + 10 * SEN(t * 13), 20, 50); rosto(T, 0, -.2, .55); rosto(v, .2, .1, .06); rosto(J, .3, 0, 0); cab(J, 0, 6 * SEN(t * 13), -26); sobe_po(PC[0], (t * 1.6) % 1, 0, 1.0, .05, .5)
    return pose


@cena('58', 106.85)
def c58():
    dentro_de_casa(False, cor_='#A9D6EA', azulejo=(.0, 1.3), chao=['#EAF4F6', '#CFE3E9', '#DDECEF', '#F7FBFC']); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 24, '#fff1df'); maca((0, -.20, .02), 1.5); T = coelho((0, -.22, .67), 0, e=1.35, palp=.05, chapeu=False); v = vo((-.52, .55, .02), 14, (.4, -.3), (6, 0, 0), {s: [(s * .30, -.18, .80), (s * .20, -.32, .92), (s * .05, -.36, 1.0)] for s in (1, -1)}, 'feliz'); J = juninho((.52, .55, .02), -14, (-.4, -.3), (6, 0, 0), {s: [(s * .34, -.06, .94), (s * .36, -.10, 1.18), (s * .28, -.12, 1.34)] for s in (1, -1)}, 'feliz', .06); K = capim((0, 0, 0), 5, .20, T['cabeca'], (100, 35, 0), .9); K.location = (.01, -.150, -.066); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.12), 62, (0, -.3, 1.0)))
    def pose(t): C(t); w = SEN(t * 18); T['bocas']['feliz'].location.x = .010 * w; cab(T, 2, 3 * w, 0); K.rotation_euler = (R(100), R(35 + 8 * w), 0); orelha(T, 0, 4 * w, 60 * (1 - cai(t, .05, .4))); rosto(T, 0, .1, .08); [setattr(q['raiz'].location, 'z', .02 + .07 * abs(SEN(t * 10 + i))) for i, q in enumerate((v, J))]
    return pose


def _quarto(luz_=False):
    """Quarto do Juninho de madrugada: cama de frente, tomada na parede, carregador no chão ao lado."""
    sala((-.70, 2.20), None, not luz_); cama(); g = vazio('cg', (0, .3, .02)); tomada((1.02, 1.485, .60), e=.9); return g


@cena('59', 107.84)
def c59():
    g = _quarto(); J = juninho((0, .60, -.52), 0, (0, 0), (-20, 0, 8), palp=.97, boca='feliz'); edredom(g); Z = zzz((.2, .2, 1.5)); lu = next(o for o in bpy.context.scene.objects if o.name.startswith('lua')); C = Cam((0, (0, -5.2, 1.72), (0, .2, 1.22), 62, (0, .2, .9)))
    def pose(t): C(t); sobe_z(Z, t, (.22, .10, 1.36), .6, .7); cab(J, -20 + 2 * SEN(t * 3), 0, 8); rosto(J, 0, 0, .97); g.scale = (1, 1, 1 + .02 * SEN(t * 3))
    return pose


@cena('60', 109.77)
def c60():
    limpar(); PARES.clear(); w = bpy.context.scene.world; ceu('#0c1030', '#070a20', .55); tijolo('pretof', (0, 2.2, 1.4), (7, .1, 6), massa('#141A3C', digital=.3), .01, torto=0, cortes=0); tijolo('pretoc', (0, 0, -.05), (7, 6, .08), massa('#1A2048', digital=.3), .01, torto=0, cortes=0); T = coelho((0, .20, .06), 0, e=2.0, palp=.02); l = area((0, -1.4, 1.7), (0, 0, .8), .5, 6, '#8fa8ff'); [setattr(o, 'hide_render', False) for o in T['raiz'].children_recursive if False]; E_ = estrela((0, -.42, .66), .3); lz = area((0, -.9, .7), (0, .2, .8), .3, 1, '#ffd98a'); ch = cabo([(-.9, .1, .10), (-.45, -.06, .52), (0, -.20, .67), (.45, -.06, .52), (.9, .1, .10)]); a1 = cabo([(-.9, .1, .10), (-.62, -.10, .40), (-.40, -.24, .92)]); a2 = cabo([(.9, .1, .10), (.62, -.10, .40), (.40, -.24, .92)]); C = Cam((0, (0, -4.2, 1.12), (0, .2, 1.0), 62, (0, 0, .9)))
    def pose(t):
        C(t); u = t - .16; so(u, [(-9, [ch]), (0, [a1, a2])]); f = max(0, 1 - max(0, u) / .5) if u >= 0 else 0; l.data.energy = 3 + 3 * (t > .0); lz.data.energy = max(.001, 60 * f * f); esconde(E_, not 0 <= u < .25); E_.scale = (max(.001, .25 * (1 - abs(u - .06) / .2)),) * 3; cab(T, 10 - 14 * vai(t, 0, .10, 0, 1) + 14 * vai(t, .12, .17, 0, 1), 0, 0); rosto(T, 0, 0, 0 if u < .5 else pisca(t, (.95,), .10)); orelha(T, 0, 6 * SEN(t * 20) * f); T['capac'].location.z = .086 + pulo(u, 0, .3, .08)
    return pose


@cena('61', 111.05)
def c61():
    g = _quarto(True); J = juninho((0, .56, -.40), 0, (0, 0), (-6, 0, 0), {s: [(s * .34, -.04, .98), (s * .34, -.06, 1.20), (s * .14, -.14, 1.27)] for s in (1, -1)}, 'feliz', .0); edredom(g); LG = [gota(J['cabeca'], (s * .10, -.170, -.05), .024) for s in (1, -1)]; H = [coracao((0, 0, 0), .6) for _ in range(4)]; C = Cam((0, (0, -4.7, 1.66), (0, .2, 1.18), 62, (0, .2, 1.0)))
    def pose(t):
        C(t); k = cai(t, .05, .30); J['raiz'].location.z = -.72 + .34 * k + .04 * abs(SEN(t * 9)) * (t > .4); cab(J, -4, 0, 5 * SEN(t * 9)); rosto(J, 0, 0, 0 if t < .9 else .10)
        for i, o in enumerate(LG): u = (t * 1.5 + .5 * i) % 1; o.location.z = -.05 - .14 * u; o.hide_render = t < .5
        for i, h in enumerate(H): v = max(0, t - .7 - .15 * i); h.location = ((-.55, .55, -.35, .40)[i], -.05, 1.35 + .7 * v); s = .7 * min(1, v * 6); h.scale = (max(.001, s),) * 3; [setattr(o, 'hide_render', v <= 0) for o in h.children_recursive]
    return pose


@cena('62', 112.95)
def c62():
    dia(None); J = juninho((.22, .20, .02), -8, (-.5, -.3), (8, 0, -6), {1: [(.28, -.20, .72), (.06, -.36, .66), (-.14, -.38, .66)], -1: [(-.34, -.10, .70), (-.36, -.28, .60), (-.22, -.40, .56)]}, 'feliz', .97); T = coelho((-.10, -.36, .46), 6, e=1.12, palp=.10); a1 = cabo([(-.05, 0, 0), (-.16, -.03, -.08), (-.22, .02, -.26), (-.16, .02, -.42)], .020, None); q = vazio('fb', (0, -.160, -.070), T['cabeca']); a1.parent = q; ponta_roida((-.16, .02, -.42), (180, 0, 0), .9, q); b1 = cabo([(.05, 0, 0), (.15, -.03, -.06), (.24, .0, -.18)], .020, q); carregador((.26, 0, -.27), (0, 14, 0), .75, q); H = [coracao((0, 0, 0), .7) for _ in range(5)]; C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.06), 62, (0, -.3, .9)))
    def pose(t):
        C(t); w = SEN(t * 8); J['raiz'].rotation_euler = (0, R(3 * w), R(-8)); T['raiz'].rotation_euler = (0, R(3 * w), R(6)); cab(J, 12, 0, -10); rosto(J, -.4, -.4, .97 if t < 1.2 else .10); rosto(T, 0, .1, pisca(t, (.7,), .10)); orelha(T, 0, 6 * w); cab(T, 0, 4 * w, 0)
        for i, h in enumerate(H): v = max(0, t - .1 - .18 * i); h.location = ((-.62, .62, -.45, .55, 0)[i], -.25, .95 + .75 * v + (.6 if i == 4 else 0)); s = .7 * min(1, v * 6); h.scale = (max(.001, s),) * 3; [setattr(o, 'hide_render', v <= 0) for o in h.children_recursive]
    return pose


@cena('63', 114.62)
def c63():
    dia((-.62, 2.38)); J = juninho((.18, .05, .02), -4, (0, 0), (-6, 0, 0), {1: [(.36, -.10, .84), (.36, -.26, 1.00), (.28, -.34, 1.14)], -1: [(-.30, -.14, .70), (-.18, -.26, .64), (-.02, -.30, .66)]}, 'feliz', .06); g = vazio('chm', (0, 0, 0)); carregador((0, 0, 0), (0, 0, 0), 1.0, g); cabo([(0, 0, -.08), (.03, 0, -.18), (-.03, 0, -.30), (.02, 0, -.42)], .020, g); ponta_roida((.02, 0, -.42), (180, 0, 0), 1.1, g); T = coelho((-.56, -.38, .02), 22, e=1.25, palp=.14); C = Cam((0, (0, -4.9, 1.38), (0, 0, 1.06), 62, (0, -.1, 1.0)))
    def pose(t):
        C(t); r_ = t > 1.0; f = abs(SEN(t * 14)); cab(J, -6 - 8 * f * r_, 0, 6 * SEN(t * 7) * r_); rosto(J, .5 if t < .9 else 0, .2 if t < .9 else 0, .10 if t < .9 else .97 if r_ else .10); J['raiz'].location.z = .02 + .03 * f * r_; bpy.context.view_layer.update(); p = J['raiz'].matrix_world @ Vector((.25, -.40, 1.20)); g.location = p; g.rotation_euler = (0, R(12 * SEN(t * 7)), 0); rosto(T, .5, .8, pisca(t, (.6, 1.7), .14)); cab(T, -8, 0, 12); orelha(T, 0, 5 * SEN(t * 9))
    return pose


@cena('64', 116.91)
def c64():
    dia((.62, 2.38)); v = vo((.0, -.15, .02), 0, (0, 0), (0, 0, 0), {1: [(.28, -.20, .84), (.20, -.42, .94), (.10, -.60, 1.0)], -1: [(-.36, -.02, .66), (-.38, -.06, .54), (-.27, -.14, .53)]}, 'feliz', sol=False); T = coelho((-.60, .10, .02), 14, e=1.35, palp=.10); C = Cam((0, (0, -4.2, 1.28), (0, 0, 1.06), 62, (0, -.4, 1.1)))
    def pose(t): C(t); k = cai(t, .10, .3) + .3 * pulo(t, .72, .3, 1); v['bracos'][1].rotation_euler = (R(-30 + 30 * k), 0, 0); cab(v, 0, 5 * SEN(t * 6), 0); rosto(v, 0, 0, (pisca(t, (.75, .84, .93), .32), .32)); v['raiz'].location.z = .02 + pulo(t, .72, .3, .05); rosto(T, 0, .1, pisca(t, (.5,), .10)); orelha(T, 0, 6 * SEN(t * 9)); cab(T, 0, 6 * SEN(t * 6), 0)
    return pose


@cena('65', 118.52)
def c65():
    dia(None); b = botao_insc((0, -.35, 1.24), 1.02); b2 = botao_insc((0, -.35, 1.24), 1.02, 'INSCRITO', '#6F6A78'); T = coelho((0, .10, .02), 0, pose='pe', e=1.62, palp=.10, maos={s: [(s * .160, -.10, .48), (s * .175, -.17, .56)] for s in (1, -1)}); E_ = estrela((.0, -.60, 1.10), .2); F_ = lascas(12, ('#E0242C', '#FFFFFF'), .022); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.10), 62, (0, -.3, 1.0)))
    def pose(t):
        C(t); t0 = .55; u = t - t0; esconde(b, u >= 0); esconde(b2, u < 0); T['raiz'].location.z = -.04 + .10 * abs(SEN(t * 9)) * (u > .2); cab(T, 8 - 12 * vai(t, .2, .45, 0, 1) + 12 * vai(t, .47, .55, 0, 1), 0, 0); esconde(E_, not 0 <= u < .2); E_.scale = (.24,) * 3; voa(F_, u, (0, -.50, 1.06), 1.5, 1.8, 0 <= u < .5); q = b2 if u >= 0 else b; q.scale = (1.02 * (1 + .10 * max(0, 1 - abs(u) * 5)),) * 3; q.rotation_euler = (0, R(treme(t, 50, 2) * (0 <= u < .25)), 0); rosto(T, 0, .5, .10); orelha(T, 0, 5 * SEN(t * 9))
    return pose


@cena('66', 119.60)
def c66():
    p = _corte(); d = 120.69 - 119.60; n = round(120.69 * FPS) - round(119.60 * FPS)
    def pose(t): p(t - n / FPS)      # o quadro seguinte ao último é exatamente o primeiro do vídeo
    return pose
