"""bv002 "O GATO tem pote e só bebe água na pia" — uma função por cena, no tempo exato da fala (projetos/bv002_gato_agua/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do caramelo.py."""
from anim_teste import *
from pecas_agua import *
from caramelo import Cam, cab, vai, pulo, amassa, filho, respira, rabo, some, poeira, sobe_po, anda_vo, zzz, sobe_z, coracao, FRENTE

M, SEN = math, math.sin
CENAS, FIM, INTEIRAS = [], 147.08, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- jeitos do gato ----------
def baixa(gt, k, x=0, z=0):
    """k = 0 cabeça no lugar … 1 = focinho na água."""
    em = bool(gt['pernas']); a, b = ((0, -.215, .500), (0, -.300, .270)) if em else ((0, -.035, .475), (0, -.225, .290)); gt['cabeca'].location = tuple(Vector(a).lerp(Vector(b), k)); gt['cabeca'].rotation_euler = (R(30 * k + x), 0, R(z))
def linguinha(gt): return bolha('lingua', [((0, -.150, -.062), (0, -.190, -.082), .018, .017)], massa('#F0788A', brilho=.6), .005, 4, gt['cabeca'], mao=0)
def lambe(o, t, v=16, liga=True): s = max(.05, SEN(t * v)) if liga else .05; o.scale = (1, .55 + .45 * s, .55 + .45 * s); o.hide_render = s < .12
def pas_gato(gt, t, v=13, a=24, on=1):
    andar(gt, t * v, a * on); gt['raiz'].rotation_euler[1] = R(1.6 * SEN(t * v) * on); gt['rabo'].rotation_euler = (0, R(7 * SEN(t * 5)), 0)
def rabo_g(gt, t, v=5, a=7): gt['rabo'].rotation_euler = (0, 0, R(a * SEN(t * v)))
def orelhas_g(gt, k): [setattr(o, 'rotation_euler', (R(6 + 10 * k), R(s * (15 + 52 * k)), R(s * -8))) for o, s in zip(gt['orelhas'], (1, -1))]      # k = 1: orelha de avião
def esconde(o, on=True):
    o = o['raiz'] if isinstance(o, dict) else o
    for q in (o, *o.children_recursive):
        if 'h0' not in q: q['h0'] = int(q.hide_render)
        q.hide_render = bool(on) or bool(q['h0'])
    for q in (o, *o.children_recursive):
        if q.name.startswith(('og', 'ov', 'oj', 'olho', 'oz')) and 'r' in q: q['oculto'] = int(bool(on))
def forca(t, v=60, a=.008): return a * SEN(t * v)


JAN = (0, 1.80)
def cozinha_pia(larg=2.6, noite=False, jan=JAN, extra=True, **k):
    dentro_de_casa(noite, jan, None, azulejo=(.70, 1.30), **k); g = pia(larg=larg)
    if extra: filtro((-.98, 1.22, PZ), e=1.05); lata((.98, 1.30, PZ), 'mj', '#F4B92E')
    return g


def gato_na_pia(e=.92, y=1.13, **k):
    gt = gato((0, y, PZ - .19), **k); gt['raiz'].scale = (e,) * 3; return gt


# ---------- 0 a 16 s: a pia, o pote, a água do dia ----------
ALTO01 = 1.05
def _pia01():
    """Primeira cena e última (que é a mesma, só que antes): o pote com nome vem caindo do céu."""
    g = cozinha_pia(); gt = gato_na_pia(vira=6, palp=.46, mira=(.5, 0)); W = molhado(gt); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .33), .030); p, L = pote((.60, 1.02, PZ), -10, 1.28); D = respingo(16, (.60, 1.02, PZ + .13), .62, .026); D2 = respingo(9, (0, 1.12, PZ + .38), .42, .016, 5, .55); O = onda((0, 0, .100), .10, 2, p)
    C = Cam((0, (.22, -3.7, 1.68), (.22, 1.0, .93), 90, (.15, 1.0, 1.0)))
    def pose(t):
        C(t); corre(F, t); corre(W, t + .08); q = max(0, .17 - t); p.location.z = PZ + 5.6 * q - 3 * q * q; a = 0 if t < .17 else 1 - cai(t, .17, .5); p.scale = (1.28 * (1 + .14 * a), 1.28 * (1 + .14 * a), 1.28 * (1 - .30 * a if t >= .17 else 1.08))
        espirra(D, t, .17, PZ); espirra(D2, t % .5, 0, PZ + .1); mexe(O, t, 2.2); gt['raiz'].location.z = PZ - .19 + pulo(t, .2, .3, .045)
        x = vai(t, .22, .32, -.1, .95) if t < .80 else vai(t, .80, .92, .95, -.15); rosto(gt, x, 0, pisca(t, (.20, .86), .46 if t < .9 else .56)); cab(gt, 6, 0, vai(t, .24, .40, -4, 22) if t < .8 else vai(t, .8, .95, 22, -6)); orelhas_g(gt, .45 + .5 * max(0, 1 - abs(t - .22) / .18)); rabo_g(gt, t)
    return pose


@cena('01', 0)
def c01(): return _pia01()


@cena('02', 1.38)
def c02():
    cozinha_pia(jan=None, extra=False); p, L = pote((0, .30, PZ + .02), 0, 1.9); O = onda((0, 0, .100), .10, 3, p); tijolo('mesa', (0, .25, PZ - .04), (2.2, .9, .10), massa('#A9623F'), .03); gt = [gota(None, (0, 0, 0), .040) for _ in range(2)]; m = braco_vo((0, 0, 0)); m.scale = (.80,) * 3
    pin = vazio('pincel', (-.02, .13, .02), m, (30, -28, -66)); rolinho('pcabo', [(0, 0, .30), (0, 0, .10), (0, 0, -.02)], .016, massa('#F4B92E', digital=0), pin); bolha('pponta', [((0, 0, -.03), (0, 0, -.11), .020, .007)], massa('#FFF6E4', digital=0), .005, 3, pin)
    C = Cam((0, (0, -3.0, 1.62), (0, .28, .86), 84, (0, .10, .86)))
    def pose(t):
        C(t); mexe(O, t, 1.7)
        for i, o in enumerate(gt): u = (t * 1.5 + i * .5) % 1; o.location = (.03 * i, .30, .92 + .62 * (1 - u * u)); o.hide_render = t > .72 or u > .96
        for i, o in enumerate(L): k = cai(t, .76 + i * .15, .20); o.hide_render = k <= 0; o.scale = (max(.001, k),) * 3
        j = min(6, max(0, (t - .76) / .15)); a = (j - 3) * R(14.5); on = t > .62; esconde(m, not on); m.location = (SEN(a) * .30 + .16 + .010 * SEN(t * 40), -.17 - M.cos(a) * .10 - .55 * vai(t, .62, .78, 1, 0) - .7 * vai(t, 1.86, 2.05, 0, 1), .90 + .020 * SEN(t * 30)); m.rotation_euler = (R(-10), R(6), R(66)); amassa(p, t, .76, .05, .3, 1.9)
    return pose


@cena('04', 3.46)
def c04():
    cozinha_pia(jan=(0, 1.86)); p, L = pote((-.10, -.10, .02), 0, 1.35); O = onda((0, 0, .100), .10, 2, p); a = gato((1, .5, .02), -90, palp=.44, pose='empe'); P = poeira(((.0, 0), (.25, .05)))
    C = Cam((0, (0, -5.4, 1.35), (0, .4, .88), 62, (0, .3, .5)))
    def pose(t):
        C(t); mexe(O, t, 1.3); x = vai(t, -.5, .88, 1.05, -.24); an = t < .84; J = .92
        if t < J: a['raiz'].location = (x, .42, .02); a['raiz'].rotation_euler = (0, 0, R(-90 if t < .74 else vai(t, .74, .84, -90, -165)))
        else: u = min(1, (t - J) / .26); a['raiz'].location = (-.24 + .24 * u, .42 + .62 * u, .02 + .62 * u + .55 * SEN(M.pi * min(1, u * .9))); a['raiz'].rotation_euler = (R(-34 + 60 * u), 0, R(-180))
        pas_gato(a, t, 15, 26, an) if an else andar(a, 1.2, 40 * (t > J)); s = vai(t, .15, .30, 0, 1) - vai(t, .62, .74, 0, 1); cab(a, 12 * s, 0, 62 * s); rosto(a, .5 * s, -.5 * s, .44 + .10 * s); sobe_po(P, t, J, 1.0)
        for o, x_, y_ in P: o.location.x -= .24; o.location.y += .42
        a['raiz'].scale = (1.08,) * 3
    return pose


@cena('05', 4.83)
def c05():
    g = cozinha_pia(extra=False); gt = gato_na_pia(palp=.95, cabeca=(-4, 0, 0)); W = molhado(gt); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .33), .040, abre=1.6); li = linguinha(gt); D = respingo(14, (0, 1.05, PZ + .40), .55, .016, 3, .6); D2 = respingo(14, (0, 1.05, PZ + .40), .55, .016, 9, .6)
    C = Cam((0, (.0, -2.6, 1.42), (0, 1.0, 1.07), 96, (0, .95, 1.0)), (1.28, (.10, -1.6, 1.12), (0, 1.0, 1.04), 100, (0, .95, 1.0)))
    def pose(t):
        C(t); corre(F, t); corre(W, t + .08); lambe(li, t, 17); espirra(D, t % .42, 0, PZ); espirra(D2, (t + .21) % .42, 0, PZ); f = SEN(t * 8.5); cab(gt, 2 + 3 * f, 3 * f, 0); orelhas_g(gt, .75 + .12 * f); rabo_g(gt, t)
        rosto(gt, 0, 0, (vai(t, 1.45, 1.55, .95, .40), .95 if t < 1.75 else vai(t, 1.75, 1.82, .95, .48)))      # abre um olho, depois o outro, e encara quem assiste
    return pose


@cena('06', 6.99)
def c06():
    dentro_de_casa(janela=(-.55, 1.85)); p, L = pote((0, -.75, .02), 0, 1.45); O = onda((0, 0, .100), .10, 2, p); v = vo((.0, .25, .02), 0, (0, -.5), (14, 0, 0), {1: [(.40, -.10, .66), (.42, -.24, .74), (.33, -.36, .86)], -1: [(-.36, -.10, .60), (-.32, -.26, .46), (-.24, -.36, .38)]}, 'reta')
    lp = lupa((0, 0, 0), .205); E = olho('oz', (0, .10, 0), .158, lp, (0, -.3), iris='#3B2418', pupila=.6); pp = palpebra('ozp', (0, .10, 0), (.158, .145, .176), massa(PELE_VO, sss=.2), lp, .15); PARES.append((E, pp)); prato('vid', (0, .20, 0), .20, .010, massa(PELE_VO, digital=0), lp, rot=(90, 0, 0)); C = Cam((0, (0, -4.2, .62), (0, 0, .83), 62, (0, -.4, 1.0)))
    def pose(t):
        C(t); mexe(O, t); k = cai(t, .10, .40); f = SEN(t * 3); v['raiz'].rotation_euler = (R(12 * min(1, k)), 0, 0); lp.location = (.085 - .02 * f, -.62, 1.10 - .40 * (1 - min(1, k)) + .01 * f); lp.rotation_euler = (0, R(-26), 0); x = .6 * SEN(t * 4.2); mirar(E, x, -.35); piscar(pp, pisca(t, (.55, 1.25), .16)); s = 1 + .16 * cai(t, 1.32, .3); E.scale = (s,) * 3; cab(v, 10, 0, 0); rosto(v, x, -.6, pisca(t, (.55, 1.25), .3))
    return pose


@cena('07', 8.78)
def c07():
    dentro_de_casa(); g = vazio('potao', (0, 0, .02)); m = massa('#B24BC4', digital=0, brilho=.65); prato('pbase', (0, 0, .10), .86, .20, m, g, r2=.80, chanfro=.03); rolinho('pborda', [(CO(a) * .74, SI(a) * .74, .24) for a in [k * M.tau / 24 for k in range(24)]], .095, m, g, fechado=True); prato('aguap', (0, 0, .235), .70, .02, agua_m(), g, chanfro=.004)
    for s in (1, -1): bolha('porelha', [((s * .50, .66, .20), (s * .62, .86, .24), .17, .05)], m, .02, 4, g, mao=0)
    P = [tufo((x, y, .262), g, e, semente=i) for i, (x, y, e) in enumerate(((-.28, .28, 2.6), (.30, .02, 2.0), (-.10, -.30, 2.2), (.12, .44, 1.7)))]; G = [grao((x, y, .262), g, gi, e=2.7) for x, y, gi in ((.18, .30, 20), (-.38, -.08, 80), (.36, -.30, 140), (-.05, .06, 200), (.05, -.48, 60), (-.44, .34, 10))]; O = onda((0, 0, .250), .55, 3, g)
    ba = vazio('barquinho', (.42, .30, .27), g); grao((0, 0, 0), ba, 0, e=3.4); rolinho('mastro', [(0, 0, 0), (0, 0, .10), (0, 0, .22)], .010, massa('#5B3B3A', digital=0), ba); tijolo('vela', (.045, 0, .15), (.09, .008, .11), massa('#FFFFFF', digital=0), .003, pai=ba)
    C = Cam((0, (0, -2.7, 3.0), (0, -.03, .22), 82, (0, 0, .25)))
    def pose(t):
        C(t); mexe(O, t, .8)
        for i, o in enumerate(P): k = cai(t, .02 + i * .10, .28); o.scale = (max(.001, (2.6, 2.0, 2.2, 1.7)[i] * k),) * 3; o.location.z = .262 + .010 * SEN(t * 5 + i); o.rotation_euler[2] = t * .7 + i
        for i, o in enumerate(G): k = cai(t, .80 + i * .07, .26); o.scale = (max(.001, 2.7 * k),) * 3; esconde(o, k <= 0); o.location.z = .262 + .5 * max(0, 1 - k) + .012 * SEN(t * 6 + i * 2); o.rotation_euler = (R(8 * SEN(t * 5 + i)), R(8 * SEN(t * 4 + i)), i + .3 * SEN(t * 2))
        k = cai(t, 1.12, .3); ba.scale = (max(.001, k),) * 3; ba.location = (.50 - .55 * max(0, t - 1.1), .12 + .03 * SEN(t * 4), .27); ba.rotation_euler = (0, R(9 * SEN(t * 7)), 0)
    return pose


def touca(cab_, z=.085):
    g = vazio('touca', (0, .012, z), cab_, (-10, 0, 0)); T1 = massa('#F2668B', digital=0, brilho=.7); bolha('tc', [((0, 0, .02), (.092, .088, .062))], T1, .008, 5, g, mao=.004); rolinho('tcb', [(CO(a) * (.088 + .006 * (k % 2)), SI(a) * (.084 + .006 * (k % 2)), -.012) for k, a in enumerate([j * M.tau / 18 for j in range(18)])], .013, massa('#FFF6E4', digital=0), g, fechado=True); [bola('tcp', (CO(a) * .062, SI(a) * .060 - .01, .055), .013, massa('#FFF6E4', digital=0), g, seg=10) for a in (3.6, 4.7, 5.8, .8, 2.4)]; return g
def patinho(loc, e=1.0, pai=None):
    g = vazio('patinho', loc, pai, esc=e); A_ = massa('#F9C92E', digital=0, brilho=.7); bolha('pt', [((0, .02, .04), (.055, .075, .042)), ((0, .09, .075), (.020, .03, .02)), ((0, -.035, .115), .040)], A_, .007, 5, g); bolha('ptb', [((0, -.075, .108), (.020, .018, .009))], massa('#F0701F', digital=0), .005, 3, g); [bola('pto', (s * .020, -.066, .128), .007, massa(ESC, digital=0, brilho=.9), g, seg=8) for s in (-1, 1)]; return g


@cena('08', 10.69)
def c08():
    dentro_de_casa(); p, L = pote((0, 0, .02), 0, 2.6); gm = gamba((0, .02, .40), 0, .1); gm['raiz'].scale = (1.35,) * 3; touca(gm['cabeca']); esconde(gm['rabo']); ES = liso('#FFFFFF', .25, coat=1); rd = random.Random(3); B = [bola('espuma', (CO(a) * r, SI(a) * r * .95, .30 + rd.uniform(0, .045)), rd.uniform(.035, .062), ES, seg=14) for a, r in ((rd.uniform(0, 6.28), rd.uniform(.12, .235)) for _ in range(46))]
    pt = patinho((.20, -.20, .30), 1.25); es = vazio('escova', (0, 0, 0)); rolinho('ec', [(-.02, 0, -.14), (0, 0, 0), (.02, 0, .16)], .018, massa('#C98544', digital=0), es); tijolo('eb', (.02, 0, .20), (.075, .06, .12), massa('#F4B92E', digital=0), .02, pai=es); BO = [bola('bolhas', (0, 0, -9), .03 + .008 * (i % 3), liso('#EAF8FF', .05, coat=1), seg=14) for i in range(7)]
    C = Cam((0, (0, -3.6, .95), (0, 0, .50), 78, (0, -.1, .45)))
    def pose(t):
        C(t); f = SEN(t * 13); gm['raiz'].location.x = .012 * f; cab(gm, -4 + 3 * SEN(t * 6.5), 7 * SEN(t * 6.5), vai(t, .95, 1.10, 20, -2)); es.location = (.23, .10, .60 + .055 * f); es.rotation_euler = (0, R(-34), 0); pt.location = (.20 - .05 * SEN(t * 2), -.20, .30 + .008 * SEN(t * 7)); pt.rotation_euler = (0, R(6 * SEN(t * 5)), R(20))
        for e in gm['olhos']: e.scale = (1, 1, max(.08, 1 - max(0, 1 - abs(t - 1.25) / .10)) if t > .95 else .25)
        for i, o in enumerate(BO): u = (t * .55 + i / 7) % 1; o.location = (-.28 + i * .095 + .04 * SEN(u * 9 + i), -.1, .42 + .75 * u); o.hide_render = u > .93
    return pose


@cena('09', 12.40)
def c09():
    dentro_de_casa(janela=(.62, 1.86)); v = vo((-.05, .35, .02), 0, (0, -.6), (16, 0, 0), {1: [(.34, -.12, .64), (.32, -.30, .62), (.20, -.42, .68)], -1: [(-.34, -.12, .64), (-.32, -.30, .62), (-.20, -.42, .68)]}, 'reta'); p, L = pote((0, 0, .60), 0, 1.35, agua=False); p.rotation_euler = (R(38), 0, 0); tijolo('mesa', (0, -.32, .42), (2.6, .62, .10), massa('#A9623F'), .03); prato('bacia', (0, -.34, .53), .30, .14, massa('#2D7FC1', digital=0, brilho=.7), r2=.38, chanfro=.02); rd = random.Random(5); ES = liso('#FFFFFF', .25, coat=1)
    B = [bola('espuma', (CO(a) * r, -.34 + SI(a) * r * .8, .60 + rd.uniform(0, .05)), rd.uniform(.04, .07), ES, seg=14) for a, r in ((rd.uniform(0, 6.28), rd.uniform(.0, .32)) for _ in range(38))]; esp = tijolo('esponja', (0, 0, 0), (.13, .08, .06), massa('#F4D03E', digital=0, brilho=.1), .015); BO = [bola('bolhas', (0, 0, -9), .034 + .008 * (i % 3), liso('#EAF8FF', .05, coat=1), seg=14) for i in range(8)]
    cl = vazio('calend', (-.62, 1.40, 1.72)); tijolo('clb', (0, .02, -.02), (.66, .03, .80), massa('#FFF6E4'), .01, pai=cl); tijolo('clt', (0, -.01, .33), (.66, .05, .16), massa('#D8343B', digital=0), .015, pai=cl); PG = []
    for i in range(5): q = vazio('pag', (0, -.02 - .030 * (5 - i), .25), cl); PG.append(q); tijolo('pg', (0, 0, -.29), (.58, .008, .56), massa('#FFFFFF' if i % 2 else '#FFF9EC', digital=0), .003, pai=q, torto=0, cortes=2); letras(str(i + 1), (0, -.008, -.28), .46, massa(('#D8343B', '#1C1A24', '#12A5A0', '#1C1A24', '#D8343B')[i], digital=0), FONTE, (90, 0, 0), .004, q)
    C = Cam((0, (0, -4.6, 1.35), (0, 0, .98), 66, (0, -.1, .8)), (1.28, (-.55, -2.6, 1.55), (-.62, 1.4, 1.60), 92, (-.62, 1.4, 1.7)))
    def pose(t):
        C(t); f = SEN(t * 19); esp.location = (.03 + .07 * f, -.50, .76 + .02 * M.cos(t * 19)); p.location = (.01 * f, -.28, .60); v['bracos'][1].rotation_euler = (0, 0, R(7 * f)); v['bracos'][-1].rotation_euler = (0, 0, R(3 * f)); cab(v, 16 + 2 * f, 0, 3 * f); rosto(v, 0, -.6, pisca(t, (.6,), .42))
        for i, o in enumerate(BO): u = (t * .7 + i / 8) % 1; o.location = (-.40 + i * .11 + .05 * SEN(u * 8 + i), -.30, .68 + .85 * u); o.hide_render = u > .93
        for i, q in enumerate(PG):
            u = max(0, t - 1.42 - i * .27) if i < 4 else 0; q.rotation_euler = (R(-min(75, u * 420)), R(24 * SEN(u * 7) * (u > .1)), 0); q.location = (.18 * SEN(u * 5) * (1 if i % 2 else -1), -.02 - .030 * (5 - i) - .5 * min(.5, u), .25 - 3.2 * u * u); esconde(q, u > .8)
    return pose


@cena('10', 15.02)
def c10():
    dentro_de_casa(azulejo=(.70, 1.30)); tijolo('mesa', (0, .10, .60), (2.4, .85, .08), massa('#FFF6E4', brilho=.6), .03); [bolha('toalha', [((x, -.34, .60), (x + .01, -.35, .16), .060, .070)], massa(('#D8343B', '#FFF6E4')[k % 2]), .016, 4) for k, x in enumerate([-1.0 + j * .125 for j in range(17)])]
    prato('band', (0, -.02, .655), .34, .030, inox(), r2=.38, chanfro=.01); p, L = pote((0, -.02, .672), 0, 1.45); O = onda((0, 0, .100), .10, 2, p); cl = vazio('cloche', (0, -.02, .68)); I = inox(); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=.33); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, -1), clear_outer=True)
    from massinha import _obj
    me = bpy.data.meshes.new('clo'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); _obj('clo', me, I, cl); bola('clob', (0, 0, .36), .045, ouro(), cl); rolinho('clor', [(CO(a) * .335, SI(a) * .335, .01) for a in [k * M.tau / 20 for k in range(20)]], .018, I, cl, fechado=True)
    gt = gato((-.0, .56, .54), 0, palp=.56); gt['raiz'].scale = (1.2,) * 3; guardanapo(gt['raiz']); L_ = apelido('ÁGUA DO|DIA', 1.76, -.05, .36); C = Cam((0, (0, -5.6, 1.35), (0, 0, 1.12), 70, (0, -.1, .9)))
    def pose(t):
        C(t); mexe(O, t); k = cai(t, .06, .34); cl.location = (.0, -.02 - .1 * k, .68 + 1.9 * k); esconde(cl, t > .30); cair(L_, t, .30, .035); rosto(gt, 0, vai(t, .3, .4, -.6, 0), pisca(t, (.35, 1.05), .58)); cab(gt, vai(t, .28, .42, 16, 0), vai(t, .85, 1.0, 0, 8), 0); rabo_g(gt, t)
    return pose


@cena('11', 16.50)
def c11():
    cozinha_pia(jan=None, extra=False); tijolo('mesa', (0, .10, PZ - .04), (2.4, .85, .10), massa('#A9623F'), .03); p, L = pote((.10, -.02, PZ + .02), -8, 1.75); O = onda((0, 0, .100), .10, 2, p); gt = gato((-.40, .20, PZ + .02), 34, palp=.36); gt['raiz'].scale = (1.12,) * 3
    et = vazio('etiq', (.27, -.20, PZ + .30)); rolinho('etc', [(-.04, .02, .02), (.02, 0, .03), (.05, 0, -.03)], .006, massa('#F4F1E8', digital=0), et); pl = vazio('etp', (.05, 0, -.03), et); tijolo('etq', (0, 0, -.13), (.30, .018, .21), massa('#F4B92E', digital=0), .01, pai=pl); letras('1,99', (0, -.016, -.13), .125, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .004, pl)
    pa = bolha('patag', [((0, 0, 0), (.0, .16, -.02), .040, .042), ((0, -.03, 0), (.046, .058, .038))], massa('#FBF3E6'), .008, 5); C = Cam((0, (.05, -4.1, 1.35), (.05, .1, .98), 68, (0, 0, .9)))
    def pose(t):
        C(t); mexe(O, t); k = max(0, 1 - ((t * 3.4) % 1) * 2.2) if t < 1.15 else 0; toca = SEN(M.pi * ((t * 3.4) % 1)) if t < 1.15 else 0; pa.location = (-.24 + .10 * toca, -.06, PZ + .20); pa.rotation_euler = (R(-6), 0, R(56)); p.rotation_euler = (0, R(3.5 * k), R(-8 + 2 * k)); pl.rotation_euler = (0, R(26 * SEN(t * 9) * M.exp(-t * .9)), 0); e = cai(t, .62, .3); et.scale = (max(.001, e),) * 3; cab(gt, 14, vai(t, 1.15, 1.3, 0, -10), -10); rosto(gt, .3 if t < 1.2 else 0, -.5 if t < 1.2 else 0, pisca(t, (.5, 1.2), .36 if t < 1.2 else .56)); orelhas_g(gt, vai(t, 1.15, 1.3, 0, .6))
    return pose


@cena('12', 18.14)
def c12():
    dentro_de_casa(azulejo=(.70, 1.30)); [tijolo('prateleira', (x, .15, .62), (w, .50, .09), massa('#A9623F'), .03) for x, w in ((0, 2.0),)]; [tijolo('mao_f', (x, .33, .48), (.07, .14, .22), massa('#6E4630'), .02) for x in (-.75, .75)]; p, L = pote((-.42, -.02, .665), 0, 1.30); xi = xicara((.10, .02, .665), 1.35, -28); co = vazio('copo', (.60, .0, .665)); VI = liso('#BFE9F7', .05, coat=1); prato('cv', (0, 0, .15), .095, .30, VI, co, r2=.125, chanfro=.012); prato('cvf', (0, 0, .275), .108, .06, agua_m(), co, r2=.112); rolinho('cvb', [(CO(a) * .122, SI(a) * .122, .30) for a in [k * M.tau / 16 for k in range(16)]], .012, massa('#FFFFFF', digital=0, brilho=.9), co, fechado=True)
    gt = gato((-.10, .46, .665), 0, palp=.40); gt['raiz'].scale = (1.05,) * 3; pa = bolha('patag', [((0, .0, 0), (.10, .20, .06), .042, .046), ((-.015, -.02, 0), (.052, .056, .042))], massa('#FBF3E6'), .008, 5); D = respingo(10, (-1.0, -.1, .7), .5, .024); BR = [vazio('bri', (x, -.18, z)) for x, z in ((.26, .98), (.72, .97), (-.02, .80))]; [[tijolo('br', (0, 0, 0), (.13, .012, .026), emissao('#FFFFFF', 1.4), .005, (0, r, 0), b, torto=0, cortes=0) for r in (0, 90)] for b in BR]; C = Cam((0, (.07, -5.2, 1.30), (.07, 0, .88), 77, (0, 0, .85)))
    def pose(t):
        C(t); E = .92; x = -.42 - .055 * sum(vai(t, a, a + .12, 0, 1) for a in (.18, .46, .72)); u = max(0, t - E); x -= vai(t, E - .08, E + .05, 0, .24) + .55 * u; p.location = (x, -.02, .665 - (3.4 * u * u)); p.rotation_euler = (0, R(-min(150, 330 * u)), 0); pa.location = (min(x, -.42 - .20) + .21, -.02, .80); pa.location.x = x + .24 if t < E + .04 else vai(t, E + .1, E + .35, -.42, -.24); pa.location.z = .80 - .04 * (t > E + .3)
        rosto(gt, vai(t, .0, .1, -.4, -.7) if t < 1.35 else vai(t, 1.35, 1.45, -.7, .45) if t < 2.05 else vai(t, 2.05, 2.15, .45, 0), -.4 if t < 2.0 else 0, pisca(t, (.12, 1.4, 2.1), .46)); cab(gt, 8, 0, vai(t, 1.35, 1.5, -20, 18) - vai(t, 2.05, 2.2, 0, 18)); [setattr(b, 'scale', (max(.001, SEN(M.pi * min(1, max(0, (t - 1.40 - i * .16) / .42)))) * 1.25,) * 3) for i, b in enumerate(BR)]; [setattr(b, 'rotation_euler', (0, t * 2, 0)) for b in BR]; rabo_g(gt, t)
    return pose


@cena('13', 20.65)
def c13():
    dentro_de_casa(noite=True); g, D = cristaleira((0, .75, .02)); l = bpy.data.lights[g['luz']]; v = vo((-.10, -1.05, .02), 180, pose='alto'); q = bpy.data.lights.new('ouro', 'AREA'); q.size = 1.0; q.energy = 0; q.color = (1, .78, .36); o = bpy.data.objects.new('ouro', q); bpy.context.scene.collection.objects.link(o); o.location = (0, .3, 1.2); olhar(o, (0, -2, .9)); xi = xicara((0, .70, 1.32), 1.0, -28); RA = [tijolo('raio', (0, 0, 0), (.05, .01, 1.5), emissao('#FFE7A0', .9), .004, cortes=0, torto=0) for _ in range(9)]
    q2 = area((0, -1.5, 2.3), (0, .1, 1.1), .8, 0, '#ffc95e'); v2 = vo((.0, .15, .02), 0, (0, .3), (-6, 0, 0), 'solto', 'feliz'); C = Cam((0, (.25, -5.6, 1.45), (0, 0, 1.02), 62, (0, .6, 1.0)), (1.42, (.0, -2.6, 1.30), (0, 0, 1.16), 84, (0, -.1, 1.1)))
    def pose(t):
        C(t); k = cai(t, .45, .6); D[0].rotation_euler = (0, 0, R(-108 * k)); D[1].rotation_euler = (0, 0, R(108 * k)); l.energy = 70 * min(1, k); esconde(v, t > 1.41); esconde(v2, t <= 1.41); q.energy = 26 * (t > 1.41); q2.data.energy = 38 * (t > 1.41); some_c = t > 1.41; esconde(g, some_c); esconde(xi, some_c)
        for i, r in enumerate(RA): a = R(-80 + i * 20 + 5 * SEN(t * 3)); r.location = (SEN(a) * .95, 1.12, 1.10 + M.cos(a) * .95 * .9); r.rotation_euler = (0, a, 0); r.scale = (1, 1, max(.001, min(1, k) if t < 1.41 else 1)); r.hide_render = k <= .05
        cab(v2, vai(t, 1.45, 1.7, 0, -8), 0, 0); rosto(v2, 0, .3, pisca(t, (1.95,), .12)); v['cabeca'].rotation_euler = (R(-8 * k), 0, 0)
    return pose


@cena('14', 23.0)
def c14():
    dentro_de_casa(noite=True); prato('ped', (0, .10, .35), .30, .70, massa('#F2EAD8'), chanfro=.03); prato('pedt', (0, .10, .72), .36, .06, massa('#FFF6E4')); bolha('almof', [((0, .10, .79), (.31, .29, .060))], massa('#C9242F', brilho=.3), .014, 5, mao=.01); [bola('borla', (s * .30, -.12, .79), .035, ouro()) for s in (-1, 1)]; xi = xicara((0, .10, .845), 1.45, -28)
    pl = vazio('placan', (0, -.275, .46)); tijolo('plq', (0, 0, 0), (.62, .03, .20), massa('#FFF6E4', digital=0), .012, (0, 2, 0), pl); letras('NÃO MEXE', (0, -.022, 0), .118, massa('#D8343B', digital=0), FONTE, (90, 2, 0), .005, pl); area((0, -1.2, 2.6), (0, .1, .9), .6, 40, '#ffe9b0')
    LZ = [rolinho('laser', [(-1.2, y, a), (0, y, (a + b) / 2), (1.2, y, b)], .010, emissao('#FF2E3E', 1.8)) for y, a, b in ((-.42, .95, 1.42), (-.40, 1.52, 1.08), (-.44, .78, 1.02), (-.38, 1.30, 1.72))]; m = braco_vo((0, 0, 0)); C = Cam((0, (0, -4.5, 1.45), (0, .1, .98), 76, (0, .1, 1.0)))
    def pose(t):
        C(t); k = vai(t, .02, .72, 0, 1); s = vai(t, 1.15, 1.62, 0, 1); tr = forca(t, 70, .006) * (.3 < t < 1.1); m.location = (.62 - .30 * k + .5 * s + tr, -1.05 + .92 * k - .7 * s, 1.24 - .13 * k + .42 * s + .05 * SEN(k * 6)); m.rotation_euler = (R(-8 + 6 * SEN(k * 7)), R(40 + 20 * SEN(k * 5)), R(24)); xi.location = (.5 * s, .10 - .7 * s, .845 + .42 * s + .02 * (t > 1.05)); xi.rotation_euler = (0, R(-10 * s), R(-28)); [setattr(o, 'hide_render', int(t * 12) % 7 == i) for i, o in enumerate(LZ)]
    return pose


@cena('15', 24.78)
def c15():
    dentro_de_casa(azulejo=(.70, 1.30)); prato('mesr', (0, -.05, .60), .80, .06, massa('#A9623F'), chanfro=.02); prato('mesp', (0, -.05, .30), .08, .56, massa('#6E4630')); CR = massa('#FFF6E4', digital=0); prato('renda', (0, -.05, .638), .62, .014, CR, chanfro=.004); [bola('rendab', (CO(k * M.tau / 26) * .63, -.05 + SI(k * M.tau / 26) * .63, .638), (.075, .075, .010), CR, seg=14) for k in range(26)]; xi = xicara((.10, -.34, .648), 1.25, -40); fio_ = [fumaca((0, 0, 0), .5) for _ in range(0)]
    gt = gato((-.36, .22, .50), 10, palp=.40, mira=(.3, -.5)); gt['raiz'].scale = (1.05,) * 3; guardanapo(gt['raiz']); v = vo((.42, .62, .02), -10, (-.2, -.3), (4, 0, 0), 'cintura', 'feliz'); L = apelido('LOUÇA DE|VISITA', 1.98, -.10, .30); C = Cam((0, (0, -5.9, 1.55), (0, 0, 1.14), 60, (0, 0, .9)))
    def pose(t):
        C(t); cair(L, t, .42, .035); rosto(gt, .25, vai(t, .9, 1.0, -.5, 0), pisca(t, (.3, .95), .44)); cab(gt, 8, 0, 6 + 6 * SEN(t * 3)); cab(v, 4 + 5 * SEN(t * 8) * (t < .8), 0, 6); rosto(v, -.2, -.3, pisca(t, (.6,), .36)); amassa(xi, t, .08, .10, .3, 1.35); rabo_g(gt, t)
    return pose


# ---------- 26 a 48 s: a xícara, a piscina, o divórcio ----------
@cena('16', 26.39)
def c16():
    """De dentro da xícara, olhando para cima: um poço de louça com a cara do gato lá no alto."""
    dentro_de_casa(janela=None, piso=False); m = massa('#FFFDF6', digital=0, brilho=.85, mancha=.01, calombo=.3); N_ = 48; bm = bmesh.new(); an = [[bm.verts.new((CO(j * M.tau / N_) * r, SI(j * M.tau / N_) * r - 1.2, z)) for j in range(N_)] for r, z in ((.30, .0), (.46, .10), (.56, .50), (.62, 1.1), (.67, 1.75), (.73, 1.77), (.75, 1.72), (.70, 1.1), (.62, .4))]
    for A, B in zip(an, an[1:]): [bm.faces.new((A[j], A[(j + 1) % N_], B[(j + 1) % N_], B[j])) for j in range(N_)]
    from massinha import _obj
    me = bpy.data.meshes.new('poco'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); _obj('poco', me, m); [rolinho('anelx', [(CO(a) * r, SI(a) * r - 1.2, z) for a in [k * M.tau / 24 for k in range(24)]], w, ouro(), fechado=True) for r, z, w in ((.69, 1.76, .030),)]
    gt = gato((0, -1.2, 2.05), 0, palp=.12); esconde(gt['corpo']); h = gt['cabeca']; gt['raiz'].scale = (1.75,) * 3; [esconde(o) for o in gt['raiz'].children if o is not h]; gm = gamba((.20, -.92, .52), -160, .1); gm['raiz'].scale = (.52,) * 3; mk = vazio('mask', (0, -.085, .036), gm['cabeca']); bolha('mkb', [((-.034, 0, 0), (.034, .020, .034)), ((.034, 0, 0), (.034, .020, .034))], liso('#BFE9F7', .05, coat=1), .006, 4, mk, mao=0); rolinho('mkr', [(CO(a) * .078, .004, SI(a) * .044) for a in [k * M.tau / 16 for k in range(16)]], .011, massa('#E0563C', digital=0), mk, fechado=True); rolinho('snk', [(.075, .0, -.03), (.105, .0, .04), (.105, .0, .16)], .012, massa('#F4B92E', digital=0), mk)
    te = tijolo('teto', (0, -1.2, 4.3), (9, 9, .05), emissao('#FFCF85', .75), cortes=0, torto=0); te.visible_shadow = False; area((0, -1.2, 3.4), (0, -1.2, 0), 1.0, 14, '#fff2dc'); area((0, -1.2, .10), (0, -1.2, 2), .5, 7, '#ffe9cf'); C = Cam((0, (0, -1.32, .06), (0, -1.16, 2.0), 27, (0, -1.2, 2.1)), f=8)
    def pose(t):
        C(t); k = vai(t, .0, .45, 0, 1); f = SEN(t * 3); gt['raiz'].location = (0, 0, 0); h.parent = None; h.scale = (1.9,) * 3; h.location = (.05 * f, -1.26, 2.62 - .34 * k); h.rotation_euler = (R(86 + 4 * f), R(0), R(5 * f)); rosto(gt, .3 * SEN(t * 5), .1, pisca(t, (.75,), .10)); gm['raiz'].location = (.16 - .08 * t, -.93, .62 + .12 * t); cab(gm, -30, 0, 20 * SEN(t * 5)); gm['raiz'].rotation_euler = (R(-30), R(8 * SEN(t * 4)), R(-165))
    return pose


@cena('17', 27.97)
def c17():
    dentro_de_casa(azulejo=(.70, 1.30)); tijolo('mesa', (0, .10, PZ - .04), (2.4, .95, .10), massa('#A9623F'), .03); xi = xicara((0, -.10, PZ + .02), 1.62, -90, pires=False, agua=False); gt = gato((0, .36, PZ + .0), 0, palp=.30); gt['raiz'].scale = (1.16,) * 3; bg = [o for o in gt['cabeca'].children if o.name.startswith('bigodeg')]; ES = [vazio('estr', (0, 0, 0)) for _ in range(4)]
    for e in ES: [tijolo('es', (0, 0, 0), (.11, .012, .024), emissao('#FFD23F', 1.2), .005, (0, r, 0), e, torto=0, cortes=0) for r in (0, 60, 120)]
    C = Cam((0, (0, -4.0, 1.66), (0, 0, 1.12), 80, (0, .0, 1.1)), (1.55, (.0, -2.7, 1.42), (0, 0, 1.15), 92, (0, .1, 1.1)))
    def pose(t):
        C(t); k = cai(t, .22, .38) if t < .95 else 1; em = pulo(t, .95, .40, .10) if t < 1.5 else 0; tr = forca(t, 66, .006) if t > .7 else 0; h = gt['cabeca']; h.location = (tr, -.035 - .330 * k, .475 - .045 * k + em); h.rotation_euler = (R(26 * k), 0, R(10 * SEN(t * 13) * (.65 < t))); xi.location = (tr + .0, -.10 + (0 if t < .6 else .01 * SEN(t * 40)), PZ + .02 + em * 1.1)
        b = vai(t, .30, .5, 0, 1); f = 14 * SEN(t * 52) * (t > .5)
        for i, o in enumerate(bg): o.rotation_euler = (R(-38 * b), R((1 if i < 3 else -1) * (-34 * b + f)), 0)
        rosto(gt, 0, vai(t, .1, .3, -.5, .3), pisca(t, (.6, 2.2), .04 if t > .5 else .30)); orelhas_g(gt, vai(t, .5, .65, 0, 1)); rabo_g(gt, t, 20, 9)
        for i, e in enumerate(ES): u = ((t - 1.55) * 2.4 + i * .5) % 1; s = 1 if i % 2 else -1; e.location = (s * (.30 + .14 * u), -.34, 1.10 + (.10 if i > 1 else -.02) + .12 * u); e.scale = (max(.001, SEN(u * M.pi)) * 1.0 if t > 1.55 else .001,) * 3; e.rotation_euler = (0, t * 3 + i, 0)
    return pose


@cena('18', 30.97)
def c18():
    dentro_de_casa(janela=(-.55, 1.86)); gt = gato((.12, -.35, .02), 0); gt['raiz'].scale = (1.35,) * 3; xi = xicara((0, 0, 0), 1.10, 200, pires=False, agua=False, pai=gt['cabeca']); xi.location = (0, -.035, .245); xi.rotation_euler = (R(180 + 8), 0, R(200)); d = caramelo((-1.2, .35, .02), 62, palp=(.05, .05), boca='feliz', pose='empe', mira=(.4, -.3)); d['raiz'].scale = (1.05,) * 3; tr_ = [bola('suor', (0, 0, -9), .02, agua_m(), seg=10) for _ in range(3)]
    C = Cam((0, (0, -5.4, 1.30), (0, 0, .80), 66, (0, -.3, .7)))
    def pose(t):
        C(t); x = vai(t, -.1, .85, -1.45, -.52); an = t < .85; d['raiz'].location = (x, .22, .02 + .03 * abs(SEN(t * 9)) * an); andar(d, t * 9, 30 * an); d['raiz'].rotation_euler = (0, 0, R(58)); cab(d, 6 + 5 * SEN(t * 22) * (t > .85), 0, 0); rosto(d, .5, -.3 if t < 1.1 else -.5, pisca(t, (.3,), .05)); rabo(d, t, 22, 20)
        s = pulo(t, 1.12, .40, .30); gt['raiz'].location = (.12 + .10 * vai(t, 1.12, 1.4, 0, 1), -.35, .02 + s); cab(gt, 0, 0, 30 * SEN(t * 4.4) if t < 1.05 else 0); gt['raiz'].scale = (1.35 * (1 - .12 * (s > .03)), 1.35 * (1 - .12 * (s > .03)), 1.35 * (1 + .16 * (s > .03))); xi.location.z = .245 + .10 * (s > .1); rabo_g(gt, t, 24 if t > 1.1 else 5, 12)
        for i, o in enumerate(tr_): u = max(0, t - 1.14) * 2.6; o.location = (.12 + (-.34, 0, .34)[i] * (1 + u * .5), -.5, 1.02 + .30 * u); o.hide_render = not (0 < u < 1)
    return pose


@cena('19', 32.60)
def c19():
    dentro_de_casa(janela=(0, 1.90)); g = travessa((0, -.45, .02), 1.55); ag = bpy.data.objects[g['agua']]; ag.hide_render = True; v = vo((-.42, .45, .02), 10, (.2, -.6), (14, 0, 0), FRENTE, 'feliz'); gt = gato((.62, .10, .02), -18, palp=.1, mira=(-.4, -.4)); gt['raiz'].scale = (1.1,) * 3; P = poeira(((-.42, -.6), (.42, -.6), (-.5, -.3), (.5, -.3)))
    ft = vazio('fita', (0, -1.02, .16)); tijolo('ftm', (0, 0, 0), (1.10, .008, .075), massa('#F4B92E', digital=0), .003, pai=ft, torto=0); [tijolo('ftr', (-.52 + k * .08, -.006, .018 if k % 2 else .010), (.008, .006, .028 if k % 2 else .046), massa(ESC, digital=0), .001, pai=ft, torto=0, cortes=0) for k in range(14)]; cx = vazio('ftc', (0, 0, 0)); prato('ftcx', (0, 0, 0), .085, .07, massa('#D8343B', digital=0, brilho=.7), cx, rot=(90, 0, 0), chanfro=.012); prato('ftcb', (0, -.04, 0), .035, .01, ouro(), cx, rot=(90, 0, 0))
    C = Cam((0, (0, -5.6, 1.75), (0, 0, .80), 64, (0, -.3, .5)))
    def pose(t):
        C(t); q = max(0, .34 - t); g.location.z = .02 + 5.4 * q; amassa(g, t, .34, .22, .45, 1.55); sobe_po(P, t, .34, 1.3, .06); gt['raiz'].location.z = .02 + pulo(t, .36, .36, .22); rosto(gt, -.6, -.5 if t < 1.6 else -.2, pisca(t, (.4, 1.5), .10)); cab(gt, 8, 0, -10); v['raiz'].location.z = .02 + pulo(t, .38, .28, .05); cab(v, 14, 0, 5 * SEN(t * 6) * (t > 1)); rosto(v, .2, -.6, pisca(t, (.42, 1.7), .34))
        k = cai(t, 1.0, .45); ft.scale = (max(.001, k), 1, 1); ft.location.x = -.55 + .55 * k; esconde(ft, k <= .02); cx.location = (-.55 + 1.12 * k, -1.03, .16); esconde(cx, k <= .02)
    return pose


@cena('20', 35.0)
def c20():
    dentro_de_casa(janela=None); tijolo('mesa', (0, -.2, .30), (3.0, 1.6, .10), massa('#A9623F'), .03); g = travessa((0, -.30, .36), 1.7); ag = bpy.data.objects[g['agua']]; J_ = vazio('jarra', (.42, -.10, 1.28)); mj = liso('#BFE9F7', .05, coat=1); bolha('jrr', [((0, 0, -.10), (.150, .150, .16)), ((0, 0, .10), (0, 0, .20), .125, .135)], mj, .012, 5, J_, mao=0); rolinho('jrb', [(CO(a) * .142, SI(a) * .142, .23) for a in [k * M.tau / 16 for k in range(16)]], .018, massa('#FFFFFF', digital=0, brilho=.9), J_, fechado=True); rolinho('jra', [(.13, 0, .17), (.26, 0, .14), (.25, 0, -.06), (.13, 0, -.12)], .022, mj, J_)
    F = fio((.13, -.22, 1.30), (.05, -.28, .50), .045, abre=1.7); D = respingo(12, (.05, -.28, .52), .5, .022, 3, .5); O = onda((.02, .02, .092), .18, 3, g); bj = bolha('barriga', [((0, 0, 0), (.330, .330, .050))], agua_m(), .014, 5, g, mao=.004); gts = [gota(None, (0, 0, 0), .034) for _ in range(2)]; gt = gato((-.0, .72, .22), 0, palp=.1); gt['raiz'].scale = (1.15,) * 3
    C = Cam((0, (0, -3.6, 1.42), (0, 0, .74), 76, (0, -.4, .6)))
    def pose(t):
        C(t); on = t < .98; J_.rotation_euler = (0, R(-64 + vai(t, .9, 1.1, 0, 50)), R(20)); corre(F, t, on); espirra(D, t % .4, 0, .48); D and [setattr(o[0], 'hide_render', o[0].hide_render or not on) for o in D]; k = vai(t, -.1, 1.0, .030, .082); ag.location.z = k; bj.location.z = .060 + .030 * vai(t, .7, 1.1, 0, 1); esconde(bj, t < .7); bj.scale = (1, 1, 1 + .10 * SEN(t * 26) * (t > .7)); [setattr(o.location, 'z', k + .012) for o in O]; mexe(O, t, 2); [setattr(o, 'hide_render', t > .85) for o in O]
        for i, o in enumerate(gts): u = max(0, t - .92 - i * .22); o.location = ((-.42, .36)[i], -.80, .50 - 2.4 * u * u); o.hide_render = not (0 < u < .36)
        rosto(gt, 0, -.6, pisca(t, (.5,), .06)); cab(gt, 12, 0, 0)
    return pose


@cena('21', 36.55)
def c21():
    quintal(roupa=False, xf=2.0); g = travessa((.02, -.55, .02), 2.15, cheia=.004); O = onda((0, 0, .090), .28, 3, g); gs = vazio('gsol', (-.50, .22, .02), rot=(0, -6, 0)); rolinho('gsc', [(0, 0, 0), (0, 0, .6), (0, 0, 1.18)], .022, massa('#FFF6E4', digital=0), gs)
    for k in range(8): a = k * M.tau / 8; bm = bmesh.new(); v_ = [bm.verts.new(c) for c in ((0, 0, .24), (CO(a) * .52, SI(a) * .52, 0), (CO(a + .3927) * .55, SI(a + .3927) * .55, -.03), (CO(a + .7854) * .52, SI(a + .7854) * .52, 0))]; bm.faces.new(v_); me = bpy.data.meshes.new('gs'); bm.to_mesh(me); bm.free(); from massinha import _obj; o = _obj('gspano', me, massa(('#E8506A', '#FFF6E4')[k % 2], digital=0), gs); o.location = (0, 0, 1.14); w = o.modifiers.new('s', 'SOLIDIFY'); w.thickness = .02
    gt = gato((-.62, -.02, .16), 24, palp=.5); gt['raiz'].scale = (1.05,) * 3; oculos_sol(gt['cabeca']); tijolo('esp', (-.62, .05, .10), (.52, .55, .09), massa('#F4B92E'), .03, (0, 0, 24)); boi = vazio('boia', (.30, -.62, .21)); rolinho('boi', [(CO(a) * .16, SI(a) * .16, 0) for a in [k * M.tau / 16 for k in range(16)]], .062, massa('#FF8A3D', digital=0, brilho=.7), boi, fechado=True); [rolinho('boif', [(CO(a) * (.16 + .062 * CO(b)), SI(a) * (.16 + .062 * CO(b)), .064 * SI(b)) for b in [j * M.tau / 8 for j in range(8)]], .012, massa('#FFFFFF', digital=0), boi, fechado=True) for a in (0, 1.57, 3.14, 4.71)]
    gm = gamba((0, 0, .06), 0, .2); gm['raiz'].parent = boi; gm['raiz'].scale = (.85,) * 3; esconde(gm['rabo']); D = respingo(16, (.30, -.62, .24), .75, .03); L = apelido('PISCINA', 1.70, -.35, .42); C = Cam((0, (0, -6.2, 1.85), (0, 0, .88), 66, (0, -.4, .5)))
    def pose(t):
        C(t); mexe(O, t, 1.4); cair(L, t, .22, .045); q = max(0, .20 - t); boi.location = (.30 - .06 * max(0, t - .3), -.62, .21 + 5 * q + .012 * SEN(t * 8) * (t > .2)); boi.rotation_euler = (R(4 * SEN(t * 6)), R(5 * SEN(t * 5)), 0); espirra(D, t, .20, .16); cab(gm, -6, 0, 24 * SEN(t * 3)); cab(gt, -6 + 2 * SEN(t * 4), 0, -10 + vai(t, .5, .7, 0, -14)); amassa(g, t, .2, .10, .35, 2.15)
    return pose


@cena('22', 37.80)
def c22():
    dentro_de_casa(janela=(.10, 1.90)); g = travessa((-.35, -.40, .02), 1.5, cheia=.002); O = onda((0, 0, .090), .25, 3, g); tg = tigela((.33, -.36, .02), 1.4); gt = gato((1.3, -.72, .02), -90, palp=.35, pose='empe'); gt['raiz'].scale = (1.12,) * 3; v = vo((-.18, .62, .02), 0, (.2, -.5), (10, 0, 0), {1: [(.33, -.10, .72), (.24, -.22, .82), (.10, -.24, .84)], -1: [(-.33, -.10, .72), (-.24, -.22, .82), (-.10, -.24, .84)]}, 'reta'); C = Cam((0, (0, -6.0, 1.6), (0, 0, .86), 62, (0, -.4, .5)))
    bf, bt = rolinho('bf', [(-.085, -.200, -.098), (-.040, -.234, -.136), (.040, -.234, -.136), (.085, -.200, -.098)], .0125, massa('#B8344A', digital=0), v['cabeca']), filho(v, 'bocav')
    def pose(t):
        C(t); mexe(O, t); x = vai(t, -.45, .95, 1.55, .14) + vai(t, 1.32, 2.4, 0, 1.55); an = t < .92 or t > 1.36; gz = vai(t, 1.05, 1.36, -90, -270); gt['raiz'].location = (x, -.80, .02); gt['raiz'].rotation_euler = (0, 0, R(gz)); pas_gato(gt, t, 15, 26, an); s = vai(t, .85, 1.0, 0, 1) * (t < 1.25); cab(gt, 22 * s, 0, 0); rosto(gt, 0, -.4 * s, .35 + .15 * s); k = t < 1.2; bf.hide_render = not k; bt.hide_render = k; cab(v, 10 + vai(t, 1.2, 1.5, 0, 12), 0, vai(t, 0, .9, -16, -4) - vai(t, 1.4, 2.0, 0, 16)); rosto(v, vai(t, 0, .9, .6, .2) + vai(t, 1.4, 2.0, 0, .4), -.5, pisca(t, (.5, 1.25), .10 if k else .42)); v['bracos'][1].location.z = .77 + vai(t, 1.2, 1.4, 0, -.05)
    return pose


@cena('23', 39.95)
def c23():
    dentro_de_casa(janela=None); g = travessa((-.40, -.30, .02), 2.0, cheia=.004); O = onda((.22, -.02, .092), .10, 3, g); tg = tigela((.42, -.24, .02), 2.3, graos=30); G = [grao((0, 0, 0), None, i * 40, e=3.8) for i in range(5)]; D = [respingo(8, (.10 - .10 * i, -.32, .20), .34, .018, i, .55) for i in range(5)]; tr = tijolo('tramp', (.33, -.34, .30), (.40, .13, .025), massa('#12A5A0', digital=0), .008, (0, 0, 8)); [bola('olg', (0, 0, 0), .001, massa(ESC))]
    for g_ in G:
        for s in (-1, 1): bola('olgr', (.006 + s * .009, -.024 * .5, .012), .0052, liso('#FFFFFF', .2), g_, seg=8); bola('olgr', (.006 + s * .009, -.017, .014), .0026, massa('#120A08', digital=0), g_, seg=8)
    C = Cam((0, (.14, -3.6, 1.25), (.14, -.2, .36), 92, (.1, -.3, .3)))
    def pose(t):
        C(t); mexe(O, t, 2)
        for i, o in enumerate(G):
            u = (t - .10 - i * .34) / .46
            if u < 0: o.location = (.42 + .05 * i, -.30, .40 + .03 * SEN(t * 9 + i)); o.rotation_euler = (R(70), 0, R(180))
            elif u < 1: x1 = .10 - .10 * i; o.location = (.36 + (x1 - .36) * u, -.33, .36 + .95 * u - 1.13 * u * u); o.rotation_euler = (R(70), R(-330 * u), R(180))
            else: o.location = (.10 - .10 * i, -.32, .19 + .014 * SEN(t * 8 + i)); o.rotation_euler = (R(20), R(8 * SEN(t * 6 + i)), i)
            espirra(D[i], t, .56 + i * .34, .17)
        tr.rotation_euler = (0, R(5 * SEN(t * 18)), R(8))
    return pose


@cena('24', 42.0)
def c24():
    dentro_de_casa(janela=(0, 1.92)); g = travessa((-.40, -.75, .02), 1.35, cheia=.002); O = onda((0, 0, .090), .25, 3, g); tg = tigela((.32, -.75, .02), 1.75); gt = gato((-.02, -.10, .02), 0, palp=.45); gt['raiz'].scale = (1.45,) * 3
    pr = vazio('pregador', (0, -.182, -.004), gt['cabeca'], (0, 0, 0)); [tijolo('prg', (s * .020, -.03, .012), (.018, .11, .030), massa('#E9B65B', digital=0), .006, (0, 0, s * 9), pr) for s in (-1, 1)]; rolinho('prm', [(-.030, -.035, .012), (0, -.035, .032), (.030, -.035, .012)], .007, inox(), pr)
    FE = [rolinho('cheiro', [(.05 * SEN(k * 1.3), 0, k * .075) for k in range(7)], .022, massa('#9CC94A', digital=0, brilho=.5), raios=[.2, .8, 1, 1.05, 1, .7, .15]) for _ in range(3)]; C = Cam((0, (0, -5.0, 1.5), (0, 0, .80), 70, (0, -.3, .7)))
    def pose(t):
        C(t); mexe(O, t)
        for i, o in enumerate(FE): u = (t * .75 + i / 3) % 1; o.location = (.22 + i * .10, -.74, .26 + .42 * u); o.scale = (SEN(t * 9 + i) * .3 + 1, 1, max(.001, SEN(u * M.pi))); o.rotation_euler = (0, R(-8 + 8 * SEN(t * 5 + i)), 0)
        k = cai(t, .95, .28); pr.scale = (max(.001, k),) * 3; esconde(pr, k <= 0); x = vai(t, .15, .3, 0, .8) if t < .7 else vai(t, .7, .85, .8, -.8) if t < 1.3 else vai(t, 1.3, 1.45, -.8, 0); rosto(gt, x, -.6 if t < 1.35 else 0, pisca(t, (.20, .75, 1.35), .45)); cab(gt, 10 if t < 1.3 else 0, 0, -22 * x); orelhas_g(gt, .2 + .7 * max(0, 1 - abs(t - 1.0) / .25)); rabo_g(gt, t)
    return pose


@cena('25', 44.5)
def c25():
    dentro_de_casa(janela=(0, 1.86)); g = vazio('gA', (-.3, 0, 0)); h = vazio('gB', (.3, 0, 0)); tv = travessa((0, 0, .20), 1.15, pai=g, cheia=.002); tg = tigela((0, 0, .20), 1.85, pai=h); PS = []
    for q, c in ((g, '#FFFDF6'), (h, '#E8506A')):
        for s in (-1, 1): p_ = vazio('perninha', (s * .10, 0, .22), q); PS.append((p_, s)); rolinho('pn', [(0, 0, 0), (0, -.01, -.09), (0, 0, -.17)], .024, massa(c, digital=0), p_); bolha('pnp', [((0, -.035, -.19), (.036, .062, .026))], massa('#3A231C', digital=0), .008, 4, p_)
    def rostinho(q, y, z, e=1): return [olho('oz%d' % s, (s * .078 * e, y, z), .056 * e, q, (0, -.4)) for s in (-1, 1)]
    oa, ob = rostinho(g, -.37, .36), rostinho(h, -.27, .31); [PARES.append((a, palpebra('pzz', tuple(a.location), (.056, .052, .064), massa(c), a.parent, .35, s * 14))) for L_, c in ((oa, '#9FC4E6'), (ob, '#E8506A')) for a, s in zip(L_, (-1, 1))]
    for q, x, c in ((g, -.44, '#8A5A3C'), (h, .40, '#2D7FC1')): m = vazio('mala', (x, -.05, .20), q); tijolo('ml', (0, 0, -.02), (.19, .11, .16), massa(c), .025, pai=m); rolinho('mla', [(-.045, 0, .06), (0, 0, .105), (.045, 0, .06)], .012, ouro(), m); [tijolo('mlc', (s * .055, 0, -.02), (.018, .118, .166), massa('#F4B92E', digital=0), .004, pai=m, cortes=0) for s in (-1, 1)]
    ch = chapeu(h, .43, .85, '#5B3B3A', '#F4B92E', 0); lc = fita('lenco', [(0, 0, 0), (.05, 0, .05), (.09, 0, .02), (.15, 0, .06)], .10, .012, massa('#FFFFFF', digital=0), g, (-.36, -.10, .42)); gt = gato((0, .55, .02), 0, palp=.42); gt['raiz'].scale = (1.25,) * 3; C = Cam((0, (0, -5.6, 1.35), (0, 0, .74), 62, (0, -.1, .5)))
    def pose(t):
        C(t); an = SEN(t * 15); a = vai(t, .35, 1.95, 0, 1); g.location = (-.30 - .62 * a, -.55, .02 + .02 * abs(an) * (t > .35)); h.location = (.32 + .58 * a, -.55, .02 + .02 * abs(an) * (t > .35)); on = t > .35; g.rotation_euler = (0, R(4 * an * on), R(-24 * vai(t, .2, .4, 0, 1))); h.rotation_euler = (0, R(-4 * an * on), R(24 * vai(t, .2, .4, 0, 1)))
        for p_, s in PS: p_.rotation_euler = (R(30 * SEN(t * 15 + (0 if s > 0 else M.pi)) * on), 0, 0)
        lc.rotation_euler = (0, R(28 * SEN(t * 12)), 0); rosto(gt, vai(t, .4, .5, 0, -.7) + vai(t, .95, 1.05, 0, 1.4) - vai(t, 1.5, 1.6, 0, .7), -.3 if t < 1.5 else 0, pisca(t, (.45, 1.0, 1.55), .44)); cab(gt, 6, 0, vai(t, .4, .55, 0, 16) - vai(t, .95, 1.1, 0, 32) + vai(t, 1.5, 1.65, 0, 16)); [mirar(e, (.9 if t < .6 else -.2), -.3) for e in oa]; [mirar(e, (-.9 if t < .6 else .2), -.3) for e in ob]
    return pose


def peruca(cab_, z=.045, e=1.0):
    g = vazio('peruca', (0, .01, z), cab_, esc=e); B_ = massa('#F7F3EA', digital=0, brilho=.5); bolha('per', [((0, .01, .045), (.095, .090, .050)), ((0, .06, -.01), (.09, .05, .07))], B_, .009, 4, g)
    for s in (-1, 1): [rolinho('perc', [(s * (.105 + .012 * CO(a)), -.02 + .022 * SI(a) + .0, .035 - k * .045 + .012 * SI(a)) for a in [j * M.tau / 8 for j in range(8)]], .015, B_, g, fechado=True) for k in range(4)]
    [rolinho('pert', [(-.075 + k * .05, -.070, .055), (-.075 + k * .05, -.090, .075), (-.075 + k * .05, -.060, .098)], .016, B_, g) for k in range(4)]; return g


@cena('26', 46.45)
def c26():
    dentro_de_casa(cor_='#F6B79A'); MAD = massa('#8A4B32'); tijolo('trib', (0, .25, .42), (1.25, .50, .84), MAD, .04); tijolo('tribt', (0, .22, .86), (1.42, .60, .08), massa('#A9623F'), .025); [tijolo('tribp', (s * .30, -.01, .42), (.46, .03, .58), massa('#A9623F'), .02) for s in (-1, 1)]; gm = gamba((0, .30, 1.20), 0, .3); gm['raiz'].scale = (1.35,) * 3; peruca(gm['cabeca']); bolha('beca', [((0, .30, 1.02), (.19, .16, .16))], massa('#26232E'), .013, 5); bolha('babad', [((0, .125, 1.10), (.05, .03, .075))], massa('#FFFFFF', digital=0), .008, 4)
    ml = martelo(None, (0, 0, 0)); prato('base', (.34, .05, .92), .10, .05, massa('#5B3B3A')); tv = travessa((-.46, -.62, .02), .82, cheia=.002); tg = tigela((.48, -.62, .02), 1.35); co = coracao((0, -.70, .30), 1.7); c2 = [vazio('metade', (0, -.70, .30)) for _ in range(2)]; rai = rolinho('racha', [(.0, -.80, .47), (-.035, -.80, .40), (.03, -.80, .33), (-.03, -.80, .26), (.01, -.80, .12)], .012, massa('#5A1420', digital=0)); L = apelido('DIVÓRCIO', 1.86, -.10, .335); C = Cam((0, (0, -5.6, 1.55), (0, 0, .98), 62, (0, 0, 1.0)))
    def pose(t):
        C(t); cair(L, t, .18, .035); b = max(0, 1 - abs(t - .16) / .14) + max(0, 1 - abs(t - .52) / .14); ml.location = (.34, .02, 1.02 + .02); ml.rotation_euler = (0, R(-10 - 62 * (1 - min(1, b))), 0); ml.location = (.10, .05, .98); cab(gm, 6 * b, 0, 10 * SEN(t * 4)); [setattr(e, 'scale', (1, 1, .35)) for e in gm['olhos']]; k = t > .16; co.scale = (1.7 * (1 + .12 * SEN(t * 14) * (not k)),) * 3; rai.hide_render = not k; co.rotation_euler = (0, R(forca(t, 60, 5) * k * M.exp(-(t - .16) * 4) if k else 0), 0); tv.location.x = -.46 - .06 * vai(t, .16, .5, 0, 1); tg.location.x = .48 + .06 * vai(t, .16, .5, 0, 1)
    return pose


@cena('27', 47.68)
def c27():
    varanda(); mq, tb = maquina((.42, .95, .02)); J = juninho((-.9, -.35, .02), 0, (0, .1), (0, 0, 0), {1: [(.30, -.12, .86), (.26, -.30, .84), (.16, -.42, .86)], -1: [(-.30, -.12, .86), (-.26, -.30, .84), (-.16, -.42, .86)]}, 'feliz', .28); tv = travessa((0, -.50, .90), 1.0, pai=J['raiz'], cheia=.002); ag = bpy.data.objects[tv['agua']]; D = respingo(10, (0, 0, 0), .45, .024, 4, .6); P = poeira(((.35, -.4), (.0, -.4)))
    C = Cam((0, (-.15, -3.4, 1.55), (-.15, 0, 1.30), 78, (-.15, -.5, 1.3)), (1.47, (.10, -6.0, 1.6), (.10, 0, .92), 62, (0, .1, .8)))
    def pose(t):
        C(t); q = t < 1.47; f = SEN(t * 11)
        if q: x = -.15 - .9 * (1 - min(1, cai(t, 0, .35))); J['raiz'].location = (x, -.35, .02 + .015 * abs(f)); J['raiz'].rotation_euler = (0, 0, R(4)); cab(J, -4, vai(t, .55, .75, 0, 12), 0); rosto(J, 0, 0, (.28, pisca(t, (1.05,), .28, .16)) if t > .5 else .28); tv.rotation_euler = (0, R(5 * f), 0)
        else: u = t - 1.47; x = vai(u, -.2, .95, -.85, -.12); an = u < .95; J['raiz'].location = (x, -.30 + .25 * vai(u, .2, .95, 0, 1), .02 + .02 * abs(f) * an); J['raiz'].rotation_euler = (0, 0, R(vai(u, 0, .2, 50, 40) - vai(u, .85, 1.1, 0, 36))); anda_vo(J, t, 12, 26 * an); b = vai(u, 1.0, 1.35, 0, 1); cab(J, 14 * b, 0, 0); rosto(J, .3, -.4 * b, .24); tv.location = (0, -.50, .90 - .86 * b); J['raiz'].rotation_euler[0] = R(20 * b); tv.rotation_euler = (R(-20 * b), R(7 * f * an), 0)
        [setattr(o[0], 'hide_render', True) for o in D]; tb.rotation_euler = (0, t * 4, 0)
        if t < 2.4: espirra([(o, (J['raiz'].location.x, -.85, .98), a, v, vz) for o, c, a, v, vz in D], (t * 1.0) % .45, 0, .3)
    return pose


def varanda():
    """Área de serviço: cobogó, tanque e varal."""
    dentro_de_casa(cor_='#BFE3DA', azulejo=(.0, .96)); cobogo(-.55, 1.47, 1.78, 4, 3); varal(-1.9, 1.9, 1.10, 2.42)
    tijolo('tanque', (-.72, 1.18, .52), (.70, .52, .34), massa('#D9D2C6', digital=.8), .05); tijolo('tanqp', (-.72, 1.22, .18), (.44, .36, .36), massa('#C4BBAC'), .03); [tijolo('tanqr', (-.60, .98 + k * .07, .70), (.34, .025, .02), massa('#C4BBAC'), .006, cortes=0) for k in range(5)]


@cena('28', 51.02)
def c28():
    varanda(); mq, tb = maquina((.30, .85, .02)); tv = travessa((-.42, -.05, .02), 1.25, cheia=.002); D = respingo(14, (-.42, -.05, .14), .5, .024, 4, .9); gt = gato((-.42, -.62, .02), 180, palp=.05); gt['raiz'].scale = (1.15,) * 3; X = xis((.0, -.8, 1.45), .62); ES = [bola('espuma', (0, 0, -9), .05 + .012 * (i % 3), liso('#FFFFFF', .25, coat=1), seg=14) for i in range(12)]; tp = vazio('sabao', (.30, .85, .99)); tijolo('sbc', (0, 0, .13), (.20, .11, .26), massa('#F0701F', digital=0), .015, pai=tp); bola('sbb', (0, -.06, .15), (.06, .012, .06), massa('#FFF6E4', digital=0), tp)
    C = Cam((0, (0, -5.4, 1.5), (0, 0, .92), 64, (0, .3, .6)))
    def pose(t):
        C(t); k = cai(t, .06, .26); on = t < .56; X.scale = (max(.001, .62 * (2 - min(1, k))) if on and k > 0 else .001,) * 3; esconde(X, not on); b = vai(t, .55, .8, 0, 1); f = SEN(t * 46); mq.location = (.30 + .035 * f * b, .85, .02 + .045 * abs(SEN(t * 23)) * b); mq.rotation_euler = (0, R(4.5 * f * b), R(4 * SEN(t * 31) * b)); tb.rotation_euler = (0, t * (4 + 14 * b), 0); tp.location = (.30 + .05 * f * b, .85, .99 + .16 * abs(SEN(t * 19)) * b); tp.rotation_euler = (0, R(12 * SEN(t * 27) * b), 0)
        espirra(D, (t - .7) % .5 if t > .7 else -1, 0, .06); tv.location.z = .02 + .03 * abs(SEN(t * 23)) * b; gt['raiz'].location = (-.42 + .01 * f * b, -.62 - .22 * cai(t, .62, .3), .02 + pulo(t, .60, .34, .34)); gt['raiz'].scale = (1.15 * (1 + .10 * b),) * 3; orelhas_g(gt, b); cab(gt, 0, 0, vai(t, .95, 1.1, 0, 150)); rosto(gt, 0, 0, .02); rabo_g(gt, t, 30, 10 * b)
        for i, o in enumerate(ES): u = (t * 1.3 + i / 12) % 1; o.location = (.30 + (-.35 + i * .06), .48 - .10 * u, .82 + .10 * SEN(i) + .35 * u); o.hide_render = b < .5 or u > .9
    return pose


@cena('29', 52.90)
def c29():
    dentro_de_casa(noite=True, porta=.30, cor_='#BFE3DA'); tijolo('breu', (.30, 2.6, 1.2), (3, .05, 3.4), massa('#1B1838', digital=0, brilho=.1, sss=0), cortes=0, torto=0); tijolo('breuc', (.30, 2.1, .0), (1.6, 1.2, .05), massa('#2A2550', digital=0), cortes=0, torto=0); OLH = []
    for x, z, r in ((.12, 1.22, .062), (.50, .92, .050), (.22, .52, .040)):
        q = vazio('olhar', (x, 1.95, z)); OLH.append(q); [(bola('eob', (s * r * 1.35, 0, 0), (r, r * .5, r * 1.15), emissao('#FFF6C8', 1.1), q), bola('eop', (s * r * 1.35 - r * .12, -r * .45, -r * .1), (r * .42, r * .2, r * .52), massa('#120A08', digital=0), q)) for s in (-1, 1)]
    fl = vazio('folhap', (-.12, 1.42, .0)); tijolo('porta', (.41, 0, .95), (.82, .05, 1.88), massa(PAL['porta']), .02, pai=fl); [tijolo('alm', (.41, -.03, z), (.56, .03, .56), massa('#3F83C9'), .02, pai=fl) for z in (.52, 1.36)]; bola('mac', (.74, -.06, .92), .038, ouro(), fl); tv = travessa((-.10, -.98, .02), 1.15, cheia=.002); O = onda((0, 0, .09), .25, 3, tv); gt = gato((-.10, -.38, .02), 0, palp=.4); gt['raiz'].scale = (1.35,) * 3; li = linguinha(gt); su = [gota(gt['cabeca'], (s * .15, -.09, .10), .020) for s in (-1, 1)]
    C = Cam((0, (0, -5.0, 1.30), (.08, 0, .88), 64, (0, -.4, .6)))
    def pose(t):
        C(t); mexe(O, t, 2); a = vai(t, .30, 1.05, 0, 1); fl.rotation_euler = (0, 0, R(96 * a)); be = 1 - vai(t, 1.10, 1.25, 0, 1); baixa(gt, be); lambe(li, t, 17, be > .9); rosto(gt, 0 if t < 1.3 else vai(t, 1.3, 1.4, 0, .9) - vai(t, 1.75, 1.85, 0, 1.8), -.4 * be, .55 if t < 1.1 else .02); orelhas_g(gt, vai(t, 1.05, 1.2, 0, 1)); gt['raiz'].location.x = -.10 + forca(t, 70, .006) * (t > 1.4)
        for i, q in enumerate(OLH): k = cai(t, .85 + i * .22, .2); s = max(.001, k) * (1 if abs(t - 1.65 - i * .15) > .06 else .1); q.scale = (max(.001, k), 1, s); esconde(q, k <= 0)
        for i, o in enumerate(su): u = ((t - 1.3) * 1.4 + i * .5) % 1; o.location = (0, 0, -.20 * u); o.scale = (min(1, u * 4) if t > 1.3 and u < .9 else .001,) * 3
        rabo_g(gt, t, 26 if t > 1.1 else 4, 8)
    return pose


@cena('30', 55.33)
def c30():
    dentro_de_casa(janela=(.45, 1.88), cor_='#CFE6B8'); v = vo((-.35, -.10, .02), 40, (0, 0), (0, 0, 0), {1: [(.30, -.16, .74), (.20, -.34, .80), (.05, -.42, .86)], -1: [(-.30, -.14, .70), (-.22, -.32, .66), (-.12, -.44, .68)]}, 'reta'); tv = travessa((-.12, -.56, .74), .72, pai=v['raiz'], cheia=.002); lata((1.02, 1.05, .02), 'espada', '#E8506A'); vio = vazio('passar', (.80, .85, 2.02)); bolha('psc', [((0, 0, 0), (.075, .10, .07)), ((0, -.07, .06), .055)], massa('#F4B92E'), .009, 5, vio); bolha('psb', [((0, -.13, .055), (.018, .03, .014))], massa('#F0701F', digital=0), .005, 3, vio); [bola('pso', (s * .03, -.11, .078), .010, massa(ESC, digital=0, brilho=.9), vio, seg=8) for s in (-1, 1)]; d = caramelo((.72, .55, .02), -20, palp=(.95, .95), boca='feliz', pose='deitado'); d['raiz'].scale = (.8,) * 3; Z = zzz((0, 0, 0), 3, .13); C = Cam((0, (0, -6.0, 1.45), (0, 0, .96), 63, (0, -.2, .9)))
    def pose(t):
        C(t); x = vai(t, -.2, 1.35, -1.1, -.10); an = t < 1.3; v['raiz'].location = (x, -.35, .02 + .035 * abs(SEN(t * 6.5)) * an); v['raiz'].rotation_euler = (0, R(3 * SEN(t * 6.5)), R(44 - vai(t, 1.2, 1.5, 0, 30))); anda_vo(v, t, 6.5, 26 * an); cab(v, 4, 0, -30 + vai(t, .55, .75, 0, 12)); rosto(v, vai(t, .5, .6, .6, -.1), 0, pisca(t, (.55, 1.4), .30)); respira(d, t, 3, .05); sobe_z(Z, t, (.78, .1, .62), .5, .5); vio.location = (.80, .85, 2.06 + pulo(t, .4, .3, .10) + pulo(t, 1.2, .3, .10)); vio.rotation_euler = (0, R(-10 * SEN(t * 9)), R(30))
    return pose


@cena('31', 57.20)
def c31():
    """De cima: o gato no meio, e um radar varrendo a sala inteira."""
    limpar(); PARES.clear(); caquinho(-2.6, 2.6, -2.9, 2.9, ['#F3E4C8', '#E9B65B', '#F3E4C8', '#D9C3A0'], PAL['rejunte']); luz(); VD = massa('#3FB56B', digital=0, brilho=.6); [rolinho('radar', [(CO(a) * r, SI(a) * r, .035) for a in [k * M.tau / 40 for k in range(40)]], .016, VD, fechado=True) for r in (.62, 1.05, 1.48)]; var = vazio('varre', (0, 0, .03)); [tijolo('vr', (.74, 0, .0), (1.44, .022, .012), emissao('#5CF08C', .9), .004, pai=vazio('vq', (0, 0, 0), var, (0, 0, -k * 4)), torto=0, cortes=0) for k in range(9)]
    tv = travessa((0, -.42, .04), .95, cheia=.002); gt = gato((0, .05, .04), 0, palp=.4); gt['raiz'].scale = (1.05,) * 3; d = caramelo((-.72, 1.02, .02), -36, pose='deitado', palp=(.2, .2)); d['raiz'].scale = (.62,) * 3; J = juninho((.78, .95, .02), -40); J['raiz'].scale = (.62,) * 3; v = vo((-.80, -.90, .02), 140); v['raiz'].scale = (.66,) * 3; gm = gamba((.78, -.95, .28), 220, .2); AL = []
    for i, (x, y) in enumerate(((-.72, 1.02), (.78, .95), (-.80, -.90), (.78, -.95))): AL.append((rolinho('alvo', [(x + CO(a) * .30, y + SI(a) * .30, .05) for a in [k * M.tau / 20 for k in range(20)]], .022, emissao('#FF5A4E', .9), fechado=True), M.degrees(M.atan2(y, x)) % 360))
    C = Cam((0, (0, -2.1, 6.4), (0, -.10, 0), 62, (0, 0, .4)), f=6)
    def pose(t):
        C(t); a = 100 - t * 260; var.rotation_euler = (0, 0, R(a))
        for o, g_ in AL: u = ((g_ - a) % 360) / 260; o.hide_render = u > .55 or t * 260 < ((100 - g_) % 360); 
        cab(gt, 0, 0, 40 * SEN(t * 3.4)); orelhas_g(gt, .25 * SEN(t * 7)); rabo_g(gt, t); cab(d, 0, 0, 14 * SEN(t * 3)); cab(gm, 0, 0, 20 * SEN(t * 5))
    return pose


# ---------- 60 a 91 s: chefão, reserva, chafariz, prejuízo ----------
def toalha_xadrez(loc, r=.62, h=.50):
    """Mesinha redonda com toalha xadrez até o chão."""
    g = vazio('mesax', loc); V_, B_ = massa('#D8343B'), massa('#FFF6E4'); prato('mxt', (0, 0, h), r, .035, B_, g, chanfro=.012)
    [tijolo('mxq', (x, y, h + .019), (r * .19, r * .19, .006), V_, .002, pai=g, torto=0, cortes=0) for i in range(-5, 6) for j in range(-5, 6) for x, y in ((i * r * .19, j * r * .19),) if (i + j) % 2 and math.hypot(x, y) < r * .90]
    for k in range(26): a = k * M.tau / 26; bolha('mxs', [((CO(a) * r * .97, SI(a) * r * .97, h - .01), (CO(a) * r * 1.04, SI(a) * r * 1.04, .05), .050, .072)], V_ if k % 2 else B_, .018, 3, g)
    return g


@cena('32', 59.82)
def c32():
    dentro_de_casa(cor_='#D96C5A', azulejo=(None, None)); toalha_xadrez((0, -.30, .02), .62, .50); tv = travessa((0, -.40, .54), 1.10, cheia=.002); O = onda((0, 0, .09), .25, 3, tv); tijolo('encosto', (0, .52, .80), (.72, .12, 1.10), massa('#6B2230'), .09); [bola('botao', (x, .45, z), .024, ouro(), seg=12) for x in (-.20, 0, .20) for z in (.72, .98, 1.22)]
    gt = gato((0, .18, .52), 0, palp=.5); gt['raiz'].scale = (1.12,) * 3; oculos_sol(gt['cabeca']); chapeu(gt['cabeca'], .125, .95); tijolo('grav', (0, 0, 0), (.001,) * 3, massa(ESC), cortes=0, torto=0); G = []
    for x, vr in ((-.66, 14), (.66, -14)): q = gamba((x, -.10, .52), vr, .3); q['raiz'].scale = (1.25,) * 3; oculos_sol(q['cabeca'], -.098, .036, .62); chapeu(q['cabeca'], .072, .56, '#3E3A5E', '#F4B92E', .01); prato('banq', (x, -.08, .12), .16, .22, massa('#5B3B3A')); G.append(q)
    lp = vazio('lustre', (0, -.20, 1.62)); L = apelido('MESA DO|CHEFÃO', 1.86, -.20, .32); C = Cam((0, (0, -5.7, 1.45), (0, 0, 1.05), 62, (0, 0, .9)))
    def pose(t):
        C(t); mexe(O, t); cair(L, t, .26, .035); cab(gt, 2, 0, -14 + vai(t, .3, .6, 0, 14)); [cab(q, 0, 0, s * (10 + 16 * SEN(t * 3.4))) for q, s in zip(G, (1, -1))]; rabo_g(gt, t); gt['cabeca'].location.z = .475 + .008 * SEN(t * 5)
    return pose


@cena('33', 61.45)
def c33():
    dentro_de_casa(cor_='#D96C5A'); toalha_xadrez((0, -.05, .02), .62, .50); tv = travessa((0, -.18, .54), 1.10, cheia=.002); O = onda((0, 0, .09), .25, 3, tv); gt = gato((.46, .52, .50), -16, palp=.4); gt['raiz'].scale = (1.05,) * 3; oc = oculos_sol(gt['cabeca']); chapeu(gt['cabeca'], .125, .95); d = caramelo((-1.5, .30, .22), 30, palp=(.03, .03), boca='feliz'); d['raiz'].scale = (1.10,) * 3; li = lingua(d['cabeca']); P = poeira(((-.6, -.6), (-.9, -.5))); C = Cam((0, (0, -5.4, 1.45), (0, 0, .92), 64, (0, 0, .8)))
    def pose(t):
        C(t); mexe(O, t); k = cai(t, .10, .55); d['raiz'].location = (-1.55 + 1.22 * k, .42, .22 + pulo(t, .1, .35, .18) + pulo(t, 1.45, .3, .10) + pulo(t, 1.85, .3, .10)); cab(d, vai(t, 1.0, 1.25, 0, 20), 14 * SEN(t * 5) * (t < 1.0), vai(t, .9, 1.1, -20, 6)); rosto(d, .5, -.7 if t > .95 else -.1, pisca(t, (.7,), .03)); rabo(d, t, 24, 26); li.rotation_euler = (R(8 * SEN(t * 20)), 0, 0); oc.rotation_euler = (R(vai(t, .5, .65, 0, -26)), 0, 0); oc.location.z = .030 + .045 * vai(t, .5, .65, 0, 1); rosto(gt, -.8, -.1, pisca(t, (1.2,), .10 if t > .5 else .4)); cab(gt, 0, 0, vai(t, .3, .5, 0, -34)); gt['raiz'].location.x = .46 + .10 * vai(t, .45, .6, 0, 1); sobe_po(P, t, .30, 1.2, .1)
    return pose


@cena('34', 64.0)
def c34():
    dentro_de_casa(); g = travessa((0, -.62, .02), 1.85); ag = bpy.data.objects[g['agua']]; O = onda((0, 0, .09), .25, 2, g); d = caramelo((0, .10, .02), 0, pose='empe', palp=(.80, .80), boca='feliz'); d['raiz'].scale = (1.12,) * 3; li = bolha('lingua', [((0, -.285, -.12), (0, -.36, -.26), .040, .046)], massa('#F0788A', brilho=.6), .007, 5, d['cabeca'], mao=0); D = [respingo(12, (0, -.70, .16), .75, .030, i, .8) for i in range(2)]; C = Cam((0, (.0, -3.9, 1.15), (0, 0, .50), 74, (0, -.5, .4)))
    def pose(t):
        C(t); f = SEN(t * 26); k = vai(t, .05, .72, .076, .030); ag.location.z = k; ag.hide_render = t > .74; [setattr(o.location, 'z', k + .012) for o in O]; [setattr(o, 'hide_render', t > .7) for o in O]; mexe(O, t, 3); d['cabeca'].location = (0, -.30, .44 + .035 * f); cab(d, 30 + 4 * f, 0, 3 * f); li.scale = (1, 1, 1 + .25 * f); rosto(d, 0, -.6, vai(t, .72, .85, .85, .05)); [espirra(q, (t + i * .16) % .32, 0, .06) for i, q in enumerate(D)]; rabo(d, t, 26, 26)
    return pose


@cena('35', 65.0)
def c35():
    dentro_de_casa(janela=(.45, 1.90)); g = travessa((-.02, -.02, .02), 1.5, agua=False); prato('baba', (.0, -.05, .135), .26, .010, liso('#DFF6E4', .05, coat=1)); d = caramelo((-.02, -.72, .05), 10, pose='deitado', palp=(.95, .95), boca='feliz'); bolha('pancudo', [((0, .38, .20), (.29, .30, .20))], massa(CAR), .014, 8, d['raiz']); BA = [rolinho('babaf', [(s * .06, -.27, -.13), (s * .066, -.285, -.20), (s * .070, -.28, -.285)], .017, liso('#DFF6FF', .05, coat=1), d['cabeca'], raios=[.6, 1, 1.4]) for s in (-1, 1)]; gt = gato((.34, .55, .02), -10, palp=.5); gt['raiz'].scale = (1.35,) * 3; Z = zzz((0, 0, 0), 3, .14); G_ = [gota(None, (0, 0, 0), .035) for _ in range(3)]
    C = Cam((0, (0, -5.2, 1.40), (0, 0, .72), 68, (0, -.5, .5)))
    def pose(t):
        C(t); q = min(1, cai(t, .55, .4)); d['raiz'].location.z = .05 + .30 * (1 - q); d['raiz'].rotation_euler = (0, R(-9 * (1 - q)), R(10)); amassa(d['raiz'], t, .62, .12, .5); respira(d, t, 4, .05); cab(d, -4 + 2 * SEN(t * 4), 0, 4); [setattr(o, 'scale', (1, 1, 1 + .28 * SEN(t * 5 + i))) for i, o in enumerate(BA)]; sobe_z(Z, t, (-.34, -.80, .62), .5, .5); esconde_z = t < .8; [setattr(o, 'hide_render', esconde_z) for o in Z]
        for i, o in enumerate(G_): u = max(0, t - .06 - i * .16); o.location = (-.12 + i * .13, -.25, .62 - 3.0 * u * u); o.hide_render = not (0 < u < .38)
        rosto(gt, -.3 if t < 1.1 else 0, -.7 if t < 1.1 else 0, pisca(t, (1.1,), .52)); cab(gt, 14 if t < 1.1 else 2, vai(t, 1.1, 1.25, 0, 9), 0); rabo_g(gt, t, 8, 12)
    return pose


@cena('36', 66.98)
def c36():
    dentro_de_casa(janela=(0, 1.90)); a, b = travessa((-.50, -.60, .02), .95, cheia=.002), travessa((.50, -.60, .02), .95, cheia=.002); FT = tijolo('ftm', (0, 0, 0), (1, .010, .10), massa('#F4B92E', digital=0), .003, torto=0); MR = [tijolo('ftr', (0, 0, 0), (.010, .008, .07 if k % 2 else .045), massa(ESC, digital=0), .001, torto=0, cortes=0) for k in range(9)]; cx = vazio('ftc', (0, 0, 0)); prato('ftcx', (0, 0, 0), .10, .08, massa('#D8343B', digital=0, brilho=.7), cx, rot=(90, 0, 0), chanfro=.012); prato('ftcb', (0, -.045, 0), .045, .01, ouro(), cx, rot=(90, 0, 0)); v = vo((-.10, .30, .02), 0, (0, -.5), (10, 0, 0), {1: [(.42, -.06, .70), (.52, -.22, .62), (.56, -.40, .56)], -1: [(-.42, -.06, .70), (-.52, -.22, .62), (-.52, -.40, .56)]}, 'feliz')
    C = Cam((0, (0, -6.0, 1.45), (0, 0, .84), 60, (0, -.3, .6)))
    def pose(t):
        C(t)
        for g, t0 in ((a, .30), (b, .62)): q = max(0, t0 - t); g.location.z = .02 + 5 * q; amassa(g, t, t0, .22, .4, 1.05)
        k = cai(t, 1.45, .6); x1 = -.44 + .94 * k; FT.location = ((-.44 + x1) / 2, -.16, .60); FT.scale = (max(.001, x1 + .44), 1, 1); cx.location = (x1 + .02, -.17, .60); [setattr(o, 'hide_render', t < 1.3) for o in (FT, *cx.children)]
        for i, o in enumerate(MR): x = -.40 + i * .10; o.location = (x, -.168, .615 if i % 2 else .62); o.hide_render = x > x1 - .04 or t < 1.45
        cab(v, 8, 0, vai(t, .3, .45, 0, -18) + vai(t, .62, .8, 0, 36) - vai(t, 1.4, 1.6, 0, 18)); rosto(v, vai(t, .3, .4, 0, -.6) + vai(t, .62, .72, 0, 1.2) - vai(t, 1.4, 1.5, 0, .6), -.5 if t < 2 else 0, pisca(t, (.5, 1.4, 2.0), .34))
    return pose


@cena('37', 69.60)
def c37():
    dentro_de_casa(janela=(-.50, 1.92)); a, b = travessa((-.44, -.72, .02), 1.0, cheia=.002), travessa((.46, -.72, .02), 1.0, cheia=.002); gt = gato((-.44, -.15, .02), 6, palp=.42); gt['raiz'].scale = (1.35,) * 3; gm = gamba((1.3, -.15, .52), 0, .1); gm['raiz'].scale = (2.0,) * 3; ti = vazio('tiara', (0, 0, .055), gm['cabeca']); rolinho('tia', [(-.085, 0, -.01), (-.055, 0, .040), (0, 0, .058), (.055, 0, .040), (.085, 0, -.01)], .008, massa('#D8343B', digital=0), ti)
    for s in (-1, 1): bolha('tio', [((s * .055, 0, .035), (s * .066, 0, .125), .036, .006)], massa('#2A1B18'), .006, 3, ti, mao=0); bolha('tid', [((s * .056, -.022, .045), (s * .064, -.014, .098), .020, .005)], massa('#F2668B', digital=0), .005, 3, ti, mao=0); [rolinho('bigf', [(s * .035, -.120, -.012 + k * .012), (s * .10, -.130, -.016 + k * .020)], .0032, massa(ESC, digital=0), gm['cabeca']) for k in (-1, 0, 1)]
    C = Cam((0, (0, -5.4, 1.40), (0, 0, .78), 65, (0, -.2, .7)))
    def pose(t):
        C(t); k = min(1, cai(t, .72, .42)); gm['raiz'].location.x = 1.45 - .98 * k; gm['raiz'].rotation_euler = (0, R(7 * SEN(t * 16) * (t < 1.1)), R(-6)); cab(gm, 0, 0, vai(t, 1.15, 1.3, 26, -4)); [setattr(e, 'scale', (1, 1, max(.08, 1 - max(0, 1 - abs(t - 1.35) / .10)))) for e in gm['olhos']]; rosto(gt, 0 if t < .9 else vai(t, .9, 1.0, 0, .9) if t < 1.5 else 0, 0, pisca(t, (.3, .92, 1.5), .42 if t < .9 else .56)); cab(gt, 0, 0, 0 if t < .9 else vai(t, .9, 1.05, 0, 30)); rabo_g(gt, t); gm['rabo'].rotation_euler = (0, 0, R(12 * SEN(t * 7)))
    return pose


@cena('38', 71.46)
def c38():
    quintal(roupa=False, cob=False); [tijolo('grama', (0, -.8 + k * .5, .015), (5, .50, .06), massa(('#6FBF5A', '#5DAE4B')[k % 2]), .01, cortes=8) for k in range(5)]; AZ = massa('#2D7FC1'); tijolo('abt', (0, .72, 1.42), (1.9, .95, .07), AZ, .03, (9, 0, 0)); tijolo('abf', (0, 1.10, .76), (1.9, .06, 1.30), liso('#BFE3F2', .1, coat=1), .01); [tijolo('abl', (s * .93, .75, .72), (.07, .80, 1.40), AZ, .02) for s in (-1, 1)]; tijolo('banco', (0, .55, .42), (1.55, .36, .08), massa('#E9B65B'), .02); [tijolo('bancp', (s * .6, .55, .20), (.08, .28, .40), massa('#6E4630'), .015) for s in (-1, 1)]
    p, L_ = pote((.0, .46, .47), 0, 1.9); co = vazio('colete', (0, 0, 0), p); rolinho('faixa', [(CO(a) * .150, SI(a) * .150 , .100 - .012 * SI(a)) for a in [k * M.tau / 20 for k in range(20)]], .010, massa('#E4F23A', digital=0), p, fechado=True); [prato('num', (s * .56, .44, .56), .11, .20, massa('#FFF6E4'), chanfro=.02) for s in (-1, 1)]; [letras(n, (s * .56, .325, .56), .15, massa('#D8343B', digital=0), FONTE, (90, 0, 0), .005) for s, n in ((-1, '12'), (1, '13'))]; ap = vazio('apito', (.62, -.45, .02)); bol = vazio('bolaf', (-.62, -.50, .20)); bola('bf_', (0, 0, 0), .18, massa('#FFFFFF', digital=.3), bol); [bola('bfp', tuple(Vector(d_).normalized() * .165), .058, massa(ESC, digital=0), bol, seg=14) for d_ in ((0, -1, 0), (.9, -.4, .3), (-.9, -.4, .3), (0, -.4, 1), (.5, -.5, -.8), (-.5, -.5, -.8))]; L = apelido('RESERVA', 1.90, -.20, .37); C = Cam((0, (0, -6.0, 1.5), (0, 0, .98), 62, (0, .3, .7)))
    def pose(t):
        C(t); cair(L, t, .22, .04); p.location.z = .47 + .07 * abs(SEN(t * 7)) * (t > .5); bol.location = (-.62 + .16 * t, -.50, .20); bol.rotation_euler = (0, t * 1.2, 0); amassa(p, t, .05, .1, .3, 1.9)
    return pose


def telefone(loc, rot=(0, 0, 0), pai=None, e=1.0, tela='#8FE0FF'):
    g = vazio('fone', loc, pai, rot, e); tijolo('fnc', (0, 0, 0), (.30, .032, .58), massa('#26232E', digital=0, brilho=.7), .035, pai=g, torto=0); tijolo('fnt', (0, -.018, 0), (.265, .010, .53), emissao(tela, .95), .02, pai=g, torto=0, cortes=0); return g


@cena('39a', 72.82)
def c39a():
    dentro_de_casa(noite=True, janela=(.52, 1.98)); J = juninho((-.02, .10, .02), 0, (0, -.5), (14, 0, 0), {1: [(.30, -.14, .86), (.24, -.34, .88), (.13, -.44, .96)], -1: [(-.32, -.06, .82), (-.34, -.16, .70), (-.28, -.26, .60)]}, 'feliz', .10); f = telefone((.07, -.50, .93), (-30, 0, 180), None, .72); l = area((.03, -.62, 1.06), (0, .08, 1.32), .3, 9, '#8fe0ff'); LK = [coracao((0, 0, 0), .55, c) for c in ('#FF5A6E', '#FFD23F', '#FF8AE0', '#FF5A6E')]; C = Cam((0, (0, -4.6, 1.38), (0, 0, 1.20), 74, (0, -.2, 1.25)))
    def pose(t):
        C(t); l.data.energy = 9 + 2.5 * SEN(t * 9); k = SEN(t * 2.2); cab(J, 14 - vai(t, 1.1, 1.3, 0, 8), 4 * k, 0); rosto(J, .1 * SEN(t * 8), -.5, pisca(t, (.7,), vai(t, 1.05, 1.2, .16, .0))); boca(J, 'reta' if t < 1.05 else 'feliz'); [setattr(s_.location, 'z', vai(t, 1.05, 1.2, 0, .020)) for s_ in J['sobr']]
        for i, o in enumerate(LK): u = (t * .8 + i / 4) % 1; o.location = (.10 + .16 * SEN(u * 7 + i * 2), -.55, 1.30 + .62 * u); s = .55 * max(.001, SEN(u * M.pi)); o.scale = (s,) * 3
    return pose


@cena('39b', 74.55)
def c39b():
    """O vídeo dentro do telefone: um gambá guru de microfone vendendo água corrente."""
    dentro_de_casa(cor_='#7A63D8'); tijolo('moldt', (0, -.95, 1.74), (1.62, .06, .16), massa('#26232E', digital=0, brilho=.7), .03); tijolo('moldb', (0, -.95, .06), (1.62, .06, .16), massa('#26232E', digital=0, brilho=.7), .03); [tijolo('moldl', (s * .60, -.95, .90), (.10, .06, 1.8), massa('#26232E', digital=0, brilho=.7), .03) for s in (-1, 1)]; prato('camf', (0, -.99, 1.74), .025, .01, massa('#3A5A7E', digital=0, brilho=.9), rot=(90, 0, 0)); prato('palco', (0, .15, .06), .85, .12, massa('#F2668B'), chanfro=.03); rolinho('palcl', [(CO(a) * .84, .15 + SI(a) * .84, .10) for a in [k * M.tau / 24 for k in range(24)]], .020, emissao('#FFE27A', 1.1), fechado=True)
    gm = gamba((-.18, -.05, .60), 8, .1); gm['raiz'].scale = (2.25,) * 3; c = gm['cabeca']; rolinho('fone1', [(-.088, 0, .02), (-.075, 0, .085), (0, 0, .108), (.075, 0, .085), (.088, 0, .02)], .010, massa('#26232E', digital=0), c); bola('fone2', (.090, 0, .01), (.018, .026, .030), massa('#26232E', digital=0), c); rolinho('fone3', [(.090, -.01, .0), (.085, -.09, -.045), (.040, -.155, -.052)], .006, massa('#26232E', digital=0), c); bola('fone4', (.034, -.165, -.052), .014, massa('#D8343B', digital=0), c); bolha('camg', [((0, -.085, -.10), (.045, .035, .06))], massa('#FFFFFF', digital=0), .008, 3, gm['raiz'], mao=0); bolha('gravg', [((0, -.118, -.075), (0, -.118, -.135), .010, .020)], massa('#D8343B', digital=0), .005, 3, gm['raiz'], mao=0)
    tb = vazio('torneirao', (.38, .05, 0)); rolinho('tcano', [(0, .20, .10), (0, .20, .7), (0, .20, 1.10), (0, .12, 1.26), (0, -.02, 1.28), (0, -.10, 1.18)], .052, ouro(), tb); F = fio((.38, -.05, 1.16), (.38, -.05, .16), .050, abre=1.6); D = respingo(10, (.38, -.05, .20), .45, .022, 3, .6); SE = vazio('seta', (0, 0, 0)); BO = [coracao((0, 0, 0), .8) for _ in range(5)]; C = Cam((0, (.02, -5.0, 1.15), (.02, 0, .84), 74, (0, -.2, .8)))
    def pose(t):
        C(t); corre(F, t); espirra(D, t % .4, 0, .13); f = SEN(t * 9); cab(gm, -4 + 5 * f, 0, 18 * SEN(t * 4.5)); gm['raiz'].rotation_euler = (0, R(4 * f), R(8 + 8 * SEN(t * 4.5))); gm['raiz'].location.z = .60 + .035 * abs(f)
        for i, o in enumerate(BO): u = (t * .7 + i / 5) % 1; o.location = (.46 + .06 * SEN(u * 9 + i), -.80, .35 + 1.15 * u); s = .8 * max(.001, SEN(u * M.pi)); o.scale = (s,) * 3
    return pose


@cena('40', 76.36)
def c40():
    dentro_de_casa(azulejo=(.70, 1.30)); geladeira((-1.02, 1.12, .02)); p = pinguim((-1.02, 1.05, 1.59), 20, .95); g, V = chafariz((.12, .10, .02), .98); D = respingo(26, (.12, .0, .35), 1.5, .045, 4, 1.3); P = poeira(((-.7, -.5), (.9, -.5), (-.4, -.8), (.6, -.8))); v = vo((-.62, .55, .02), 20, (.5, 0), (0, 0, 0), 'cintura', 'reta'); J = juninho((.95, .45, .02), -22, (-.4, 0), (0, 0, 0), {1: [(.30, .0, 1.14), (.34, -.02, 1.34), (.34, -.03, 1.52)], -1: [(-.30, .0, 1.14), (-.34, -.02, 1.34), (-.34, -.03, 1.52)]}); v['raiz'].scale = J['raiz'].scale = (.88,) * 3; C = Cam((0, (0, -6.6, 1.75), (0, 0, .98), 58, (0, 0, .9)))
    def pose(t):
        C(t); q = max(0, .42 - t); g.location.z = .02 + 6 * q; amassa(g, t, .42, .16, .5, .98); [corre(V, t, t > .5)]; espirra(D, t, .42, .03); sobe_po(P, t, .42, 1.8); b = pulo(t, .44, .34, .14); v['raiz'].location.z = .02 + b; cab(v, vai(t, .1, .3, -14, 4), 0, -6 + 8 * SEN(t * 30) * (.5 < t < .9)); rosto(v, .5, vai(t, .1, .4, .8, 0), pisca(t, (.5, 1.1), .04 if t < 1.1 else .5)); J['raiz'].location.z = .02 + .08 * abs(SEN(t * 9)) * (t > .5); cab(J, 0, 0, 6 * SEN(t * 9)); rosto(J, -.4, .1, .06); p['raiz'].location.z = 1.59 + pulo(t, .44, .4, .22)
    return pose


def jaleco(p, e=1.0):
    g = p['raiz']; B_ = massa('#FFFFFF', digital=0); [bolha('jal', [((s * .075, -.045, .17), (.062, .070, .135)), ((s * .085, .03, .16), (.05, .08, .13))], B_, .010, 4, g) for s in (-1, 1)]; [rolinho('oc', [(s * .036 + CO(a) * .026, -.112, .372 + SI(a) * .026) for a in [k * M.tau / 8 for k in range(8)]], .005, massa(ESC, digital=0), g, fechado=True) for s in (-1, 1)]


@cena('41', 78.10)
def c41():
    """Dois estudos pequenos: dois cientistas minúsculos, em cima de uma pilha de livros para alcançar a jarra."""
    dentro_de_casa(cor_='#D7ECF5', azulejo=(.70, 1.30)); tijolo('banc', (0, .05, .52), (2.6, .9, .10), massa('#F7FBFA', brilho=.7), .03); P = [pinguim((-.42, -.05, .86), 12, .85), pinguim((.40, -.08, .58), -14, .85)]; [jaleco(p) for p in P]; [tijolo('livro', (-.42 + .012 * k, 0, .60 + k * .085), (.40, .30, .075), massa(('#D8343B', '#2D7FC1', '#F4B92E')[k]), .012, (0, 0, (k - 1) * 9)) for k in range(3)]
    for x, h in ((-.02, .16), (.78, .15)): j = vazio('proveta', (x, .02, .57)); prato('prv', (0, 0, .23), .095, .46, liso('#D9F1FA', .05, coat=1), j, chanfro=.01); prato('pra', (0, -.012, h), .092, .28, agua_m(), j, chanfro=.006); [tijolo('prr', (.02, -.100, .10 + k * .055), (.07, .008, .010), massa(ESC, digital=0), .002, pai=j, cortes=0, torto=0) for k in range(6)]
    lp = lupa((0, 0, 0), .10, pai=P[1]['raiz']); lp.location = (-.13, -.16, .34); lp.rotation_euler = (0, R(18), 0); pr = vazio('pranch', (.14, -.12, .24), P[0]['raiz'], (20, 0, 0)); tijolo('pra_', (0, 0, 0), (.16, .02, .20), massa('#C98544'), .01, pai=pr); tijolo('fol', (0, -.013, -.005), (.135, .008, .165), massa('#FFFDF5', digital=0), .004, pai=pr); [tijolo('lin', (0, -.019, .05 - k * .035), (.10, .004, .010), massa('#5B9BD5', digital=0), .001, pai=pr, cortes=0, torto=0) for k in range(4)]; gt = gato((.0, .62, .57), 0, palp=.45); gt['raiz'].scale = (1.35,) * 3; C = Cam((0, (0, -5.2, 1.40), (0, 0, 1.0), 72, (0, -.1, .9)))
    def pose(t):
        C(t); [setattr(p['raiz'], 'rotation_euler', (0, R(5 * SEN(t * 8 + i * 2)), R((14, -16)[i] + 16 * SEN(t * 4 + i * 2)))) for i, p in enumerate(P)]; P[0]['raiz'].location.z = .86 + .03 * abs(SEN(t * 8)); [setattr(a, 'rotation_euler', (0, R((1 if i == 0 else -1) * (18 + 16 * abs(SEN(t * 9)))), 0)) for p in P for i, a in enumerate(p['asas'])]; x = vai(t, .5, .6, -.8, .8) if t < 1.3 else vai(t, 1.3, 1.4, .8, 0); rosto(gt, x, -.5 if t < 1.3 else 0, pisca(t, (.55, 1.35), .46)); cab(gt, 6, 0, 16 * x); rabo_g(gt, t)
    return pose


@cena('42', 80.10)
def c42():
    dentro_de_casa(cor_='#F6B79A'); OU_ = ouro(); prato('bb', (0, .2, .08), .34, .12, massa('#8A4B32'), chanfro=.03); rolinho('bh', [(0, .2, .12), (0, .2, .8), (0, .2, 1.46)], .045, OU_); bola('bt', (0, .2, 1.52), .075, OU_); tr = vazio('trave', (0, .12, 1.40)); rolinho('btr', [(-.70, 0, 0), (0, 0, .03), (.70, 0, 0)], .034, OU_, tr); PR_ = []
    for s in (-1, 1): q = vazio('pratob', (s * .68, 0, 0), tr); PR_.append(q); [rolinho('bco', [(0, 0, 0), (dx, 0, -.62)], .009, OU_, q) for dx in (-.26, .26)]; prato('bpr', (0, 0, -.65), .30, .05, OU_, q, r2=.34, chanfro=.012)
    cf, V = chafariz((0, 0, -.62), .30, PR_[0]); p, L_ = pote((0, 0, -.62), 0, 1.45, pai=PR_[1]); gt = gato((0, -.62, .02), 0, palp=.45); gt['raiz'].scale = (1.05,) * 3; C = Cam((0, (0, -5.8, 1.45), (0, 0, .94), 62, (0, 0, .9)))
    def pose(t):
        C(t); corre(V, t); a = 17 * M.exp(-t * 1.15) * M.cos(t * 5.2) if t < 2.2 else 0; tr.rotation_euler = (0, R(a), 0); [setattr(q, 'rotation_euler', (0, R(-a), 0)) for q in PR_]; x = max(-.9, min(.9, a / 11)); rosto(gt, x if t < 2.15 else 0, .6 if t < 2.15 else 0, pisca(t, (.7, 1.5, 2.15), .40 if t < 2.15 else .62)); cab(gt, -8 if t < 2.15 else 4, 0, 14 * x if t < 2.15 else 0); rabo_g(gt, t)
    return pose


@cena('43', 82.90)
def c43():
    dentro_de_casa(azulejo=(.70, 1.30)); prato('poca', (0, -.3, .10), 3.2, .16, agua_m(), chanfro=.02); O = [onda((x, y, .19), r, 2) for x, y, r in ((-.5, -.9, .22), (.55, -1.1, .18), (0, -.6, .3))]; J = juninho((.24, .10, .02), -6, (-.3, -.5), (10, 0, 0), {1: [(.32, -.12, .84), (.26, -.32, .80), (.14, -.44, .86)], -1: [(-.32, -.12, .88), (-.26, -.32, .94), (-.16, -.44, 1.02)]}, 'triste', .10); nota = fita('nota', [(0, 0, .30), (0, -.03, .10), (0, .0, -.20), (0, -.05, -.48), (0, -.02, -.70), (.02, -.22, -.82), (.06, -.50, -.83)], .30, .010, massa('#FFFFFF', digital=0), None, (-.02, -.62, 1.02)); [tijolo('linn', (0, -.030, .20 - k * .075), (.20 if k % 3 else .24, .006, .018), massa('#D8343B' if k % 4 == 3 else '#7A7A88', digital=0), .002, pai=nota, cortes=0, torto=0) for k in range(9)]
    cf, V = chafariz((-.62, .85, .05), .62); gm = gamba((0, 0, .06), 0, .1); boi = vazio('boia', (-1.4, -.75, .24)); rolinho('boi', [(CO(a) * .16, SI(a) * .16, 0) for a in [k * M.tau / 16 for k in range(16)]], .062, massa('#F4B92E', digital=0, brilho=.7), boi, fechado=True); gm['raiz'].parent = boi; gm['raiz'].scale = (.95,) * 3; esconde(gm['rabo']); rem = vazio('remo', (.14, -.05, .10), boi); rolinho('rmc', [(0, 0, .26), (.03, 0, 0), (.07, 0, -.22)], .012, massa('#C98544', digital=0), rem); bolha('rmp', [((.08, 0, -.26), (.035, .012, .06))], massa('#C98544', digital=0), .007, 3, rem); GT_ = [gota(J['cabeca'], (x, -.16, .10), .022) for x in (-.12, .02, .13)]; L = apelido('PREJUÍZO', 1.98, -.15, .335); C = Cam((0, (0, -5.8, 1.6), (0, 0, 1.08), 61, (0, -.2, .9)))
    def pose(t):
        C(t); corre(V, t); [mexe(o, t + i * .3, 1.2) for i, o in enumerate(O)]; cair(L, t, .20, .035); boi.location = (-1.25 + .62 * t, -.95, .24 + .02 * SEN(t * 5)); boi.rotation_euler = (R(4 * SEN(t * 4)), R(5 * SEN(t * 5)), 0); rem.rotation_euler = (R(30 * SEN(t * 7)), 0, 0); cab(gm, 0, 0, 40 - 30 * t); cab(J, 12, 0, 10 * SEN(t * 9) * (t > .5)); rosto(J, -.3, -.6, pisca(t, (.7,), .04)); nota.rotation_euler = (0, 0, R(3 * SEN(t * 5)))
        for i, o in enumerate(GT_): u = (t * 1.2 + i / 3) % 1; o.location = (0, 0, -.34 * u); o.scale = (min(1, u * 5) if u < .9 else .001,) * 3
    return pose


@cena('44', 84.33)
def c44():
    dentro_de_casa(janela=None); v = vo((-.36, .20, .02), 8, (.1, -.3), (4, 0, 0), FRENTE, 'torta'); J = juninho((.36, .34, .02), -8, (-.1, -.3), (4, 0, 0), {1: [(.30, -.12, .92), (.24, -.28, 1.02), (.12, -.36, 1.12)], -1: [(-.30, -.12, .92), (-.24, -.28, 1.02), (-.12, -.36, 1.12)]}, 'reta', .04); d = caramelo((.0, -.35, .12), 0, palp=(.04, .04), boca='reta', mira=(0, -.3)); C = Cam((0, (0, -4.4, 1.35), (0, 0, 1.12), 78, (0, -.1, 1.1)))
    def pose(t):
        C(t); f = forca(t, 60, .006); v['raiz'].location.x = -.36 + f; J['raiz'].location.x = .36 - f; d['raiz'].location.x = f; k = vai(t, .05, .4, 0, 1); [cab(q, 4 + 4 * k, 0, 0) for q in (v, J)]; cab(d, 4 * k, 0, 0); [rosto(q, 0, -.5, .02) for q in (v, J)]; rosto(d, 0, -.5, .02)
    return pose


@cena('45', 85.20)
def c45():
    dentro_de_casa(janela=(-.42, 1.96)); g = travessa((0, -.86, .02), 1.55, cheia=.002); O = onda((0, 0, .09), .25, 3, g); gt = gato((0, -.18, .02), 0, palp=.30); gt['raiz'].scale = (1.45,) * 3; v = vo((.38, .75, .02), -8, (-.3, -.5), (10, 0, 0), FRENTE, 'feliz'); FA = [vazio('fareja', (0, 0, 0)) for _ in range(2)]; C = Cam((0, (0, -4.9, 1.25), (0, 0, .88), 70, (0, -.3, .7)))
    def pose(t):
        C(t); mexe(O, t, 1.2); a = vai(t, 1.22, 1.45, 0, 1); f = SEN(t * 24) * (t < 1.1); baixa(gt, .72 * (1 - a) * vai(t, .0, .3, .2, 1), 3 * f, 0); gt['cabeca'].rotation_euler[2] = R(62 * a); gt['cabeca'].rotation_euler[0] = R(20 * (1 - a) - 12 * a + 3 * f); rosto(gt, .3 * a, -.5 * (1 - a) + .5 * a, pisca(t, (1.25, 1.85), .30 + .18 * a)); orelhas_g(gt, .3 * a); rabo_g(gt, t); cab(v, 8, 0, 4 * SEN(t * 5)); rosto(v, -.3, -.6 if t < 1.5 else -.4, pisca(t, (.6, 1.6), .14))
    return pose


@cena('46', 87.45)
def c46():
    g = cozinha_pia(); tv = travessa((-.40, -.55, .02), 1.15, cheia=.002); gt = gato((-.15, -.25, .02), 0, palp=.35, pose='empe'); g2 = gato_na_pia(palp=.5); W = molhado(g2); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .33), .030); D = respingo(18, (0, 1.05, PZ + .10), .9, .032, 3, 1.1); P = poeira(((-.1, -.2), (.15, -.2))); C = Cam((0, (0, -4.9, 1.55), (0, .5, .88), 66, (0, .6, .8)))
    def pose(t):
        C(t); u = min(1, max(0, (t - .16) / .30)); q = t < .46; esconde(gt, not q); esconde(g2, q); gt['raiz'].location = (-.15 + .15 * u, -.25 + 1.40 * u, .02 + .55 * u + .75 * SEN(M.pi * min(1, u * .92))); gt['raiz'].rotation_euler = (R(-40 + 70 * u) if t > .16 else R(8), 0, R(180)); andar(gt, 1.2, 44 if t > .16 else 0); sobe_po(P, t, .16, 1.2); espirra(D, t, .46, PZ); corre(F, t, t > .52)
        [setattr(o, 'hide_render', True) for w in W for o in w.children_recursive] if t <= .60 else corre(W, t + .08); amassa(g2['raiz'], t, .46, .20, .4, .92); g2['raiz'].location.z = PZ - .19; rosto(g2, 0, 0, pisca(t, (.75,), .5)); orelhas_g(g2, .5)
        for o, x_, y_ in P: o.location.y += .0
    return pose


@cena('47a', 88.50)
def c47a():
    dentro_de_casa(janela=(0, 1.96)); J = juninho((0, .20, .02), 0, (0, .4), (-10, 0, 0), {1: [(.32, -.02, 1.10), (.30, -.06, 1.26), (.16, -.08, 1.38)], -1: [(-.32, -.02, 1.10), (-.30, -.06, 1.26), (-.16, -.08, 1.38)]}, 'triste', .10); P = poeira(((-.4, -.8), (.4, -.8), (0, -1.0), (-.6, -.5), (.6, -.5))); C = Cam((0, (0, -5.6, 1.35), (0, 0, .92), 62, (0, -.2, .8)))
    def pose(t):
        C(t); u = max(0, t - .36); a = min(86, 330 * u * u + 20 * u); b = pulo(t, .84, .2, .06); J['raiz'].rotation_euler = (R(a), 0, R(2)); J['raiz'].location = (0, .55, .02 + .10 * SEN(R(a)) + b); cab(J, -10, 8 * SEN(t * 16) * (t < .36), 0); rosto(J, 0, .4, .04 if t < .36 else .9); sobe_po(P, t, .84, 1.7, .08, .4)
    return pose


@cena('47b', 89.77)
def c47b():
    cozinha_pia(extra=False); g = bpy.data.objects['pia']; gt = gato_na_pia(palp=.60, e=.95); coroa(gt['cabeca'], .150, 1.05); al = [bolha('almof', [((s * .44, 1.05, PZ + .06), (.17, .16, .055))], massa('#C9242F', brilho=.3), .012, 5) for s in (-1, 1)]; [bola('borla', (s * (.44 + .16), .92, PZ + .06), .026, ouro()) for s in (-1, 1)]; lq = vazio('leque', (.40, .98, PZ + .20), esc=.60); folh = [bolha('folhal', [((0, 0, .10), (.0 + SI(R(a)) * .34, 0, .10 + CO(R(a)) * .40), .040, .055)], massa(('#4FA45A', '#5DB565')[k % 2]), .010, 4, lq) for k, a in enumerate((-40, -20, 0, 20, 40))]; rolinho('lqc', [(0, 0, .12), (.02, -.03, -.05), (.06, -.10, -.30)], .018, massa('#C98544', digital=0), lq); gm = gamba((.62, .98, PZ + .24), -30, .2); gm['raiz'].scale = (.95,) * 3; ch = vazio('taca', (-.42, .92, PZ + .11)); C = Cam((0, (.10, -3.6, 1.62), (.10, 1.0, 1.04), 82, (0, 1.0, 1.0)))
    prato('tcp', (0, 0, .01), .055, .02, liso('#BFE9F7', .05, coat=1), ch); rolinho('tcc', [(0, 0, 0), (0, 0, .06), (0, 0, .12)], .010, liso('#BFE9F7', .05, coat=1), ch); prato('tcb', (0, 0, .17), .03, .11, agua_m(), ch, r2=.085, chanfro=.008); rolinho('canud', [(.0, 0, .16), (.04, 0, .30), (.09, 0, .33)], .009, massa('#D8343B', digital=0), ch)
    def pose(t):
        C(t); lq.rotation_euler = (0, R(-26 + 20 * SEN(t * 9)), 0); lq.location.x = .46; cab(gt, vai(t, .15, .5, 0, -10), vai(t, .5, .8, 0, 6), -6); rosto(gt, 0, -.1, pisca(t, (.5,), .60)); gt['raiz'].location.z = PZ - .19 + .006 * SEN(t * 5); cab(gm, 0, 0, 12 * SEN(t * 9)); rabo_g(gt, t)
    return pose


# ---------- 91 a 108 s: a virada (a vó abaixa ele na altura do gato) ----------
@cena('48a', 91.12)
def c48a():
    dentro_de_casa(janela=(-.60, 1.96)); v = vo((0, .10, .02), 0, (0, 0), (0, 0, 0), {1: [(.36, -.06, .62), (.16, -.24, .60), (-.12, -.27, .64)], -1: [(-.36, -.06, .60), (-.16, -.26, .55), (.12, -.29, .57)]}, 'reta', sol=True); BR = [vazio('bri', (x, -.36, 1.165)) for x in (-.205, .055)]; [[tijolo('br', (0, 0, 0), (.13, .010, .022), emissao('#FFFFFF', 1.5), .004, (0, r, 0), b, torto=0, cortes=0) for r in (0, 90)] for b in BR]; C = Cam((0, (0, -5.2, 1.30), (0, 0, .98), 68, (0, -.1, 1.0)), (.70, (0, -3.0, 1.22), (0, 0, 1.12), 84, (0, -.2, 1.1)))
    def pose(t):
        C(t); cab(v, -2 + 5 * vai(t, .9, 1.1, 0, 1), 0, vai(t, .2, .6, 10, 0)); v['bracos'][1].rotation_euler = (0, 0, 0); v['pernas'][-1].rotation_euler[0] = R(-16 * abs(SEN(t * 8)) * (t < .7)); u = (t - 1.25) / .5
        for i, b in enumerate(BR): s = max(.001, SEN(M.pi * min(1, max(0, u - i * .25)))); b.scale = (s * .62,) * 3; b.rotation_euler = (0, t * 3, 0)
    return pose


@cena('48b', 93.47)
def c48b():
    g = cozinha_pia(extra=False); gt = gato_na_pia(palp=.5, vira=-20); W = molhado(gt); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .33), .030); J = juninho((.62, .10, .02), 130, (0, 0), (0, 0, 0), None, 'reta', .05); v = vo((-.52, -.10, .02), -128, (0, 0), (0, 0, 0), {1: [(.36, -.10, .80), (.44, -.34, .96), (.42, -.60, 1.16)], -1: [(-.30, -.02, .60), (-.32, -.06, .46), (-.31, -.10, .36)]}, 'reta', sol=True); C = Cam((0, (.05, -5.0, 1.45), (.05, .3, .98), 63, (0, .3, .9)))
    def pose(t):
        C(t); corre(F, t); corre(W, t + .08); k = min(1.06, cai(t, .50, .42)); J['raiz'].location = (.42, .22, .02 - .52 * k); J['raiz'].rotation_euler = (0, 0, R(152)); cab(J, -4, 6 * SEN(t * 30) * (.5 < t < .8), vai(t, 0, .4, 40, 0)); d = J['raiz'].location; br = v['bracos'][1]; br.rotation_euler = (R(vai(t, .1, .35, 40, -14) + 34 * k), 0, 0); v['raiz'].location = (-.47, -.26, .02); v['raiz'].rotation_euler = (0, 0, R(64)); rosto(gt, .3, 0, pisca(t, (.55, 1.4), .5)); orelhas_g(gt, .4)
    return pose


def raios_luz(y, z, n=11, r=1.7, hexa='#FFE7A0', x=0):
    return [tijolo('raio', (x, y, z), (.06, .01, r), emissao(hexa, .9), .004, cortes=0, torto=0) for _ in range(n)]
def gira_raios(L, t, x, y, z, r=1.7, k=1.0, v=.35):
    for i, o in enumerate(L): a = i * M.tau / len(L) + t * v; o.location = (x + SEN(a) * r * .62, y, z + M.cos(a) * r * .62); o.rotation_euler = (0, a, 0); o.scale = (max(.001, k), 1, max(.001, k)); o.hide_render = k <= .02


@cena('49', 95.30)
def c49():
    """Na altura do olho do gato: a pia vista de baixo, brilhando, e a cara do Juninho do lado."""
    g = cozinha_pia(jan=None, extra=False); RA = raios_luz(1.40, 1.12); b = g['bico']; F = fio(b, (b[0], b[1], PZ - .16), .030); J = juninho((-.37, .02, -.56), 100, (.6, .2), (0, 0, 0), None, 'reta', .0); C = Cam((0, (.10, -3.0, .98), (.02, .8, .98), 66, (0, .7, 1.0)))
    BR = [vazio('bri', c) for c in ((.38, .85, .80), (-.10, .88, 1.36), (.24, .92, 1.18))]; [[tijolo('br', (0, 0, 0), (.16, .010, .026), emissao('#FFFFFF', 1.5), .004, (0, r, 0), q, torto=0, cortes=0) for r in (0, 90)] for q in BR]
    def pose(t):
        C(t); corre(F, t); gira_raios(RA, t, 0, 1.40, 1.12, 1.7, min(1, cai(t, .10, .4))); cab(J, -2, 0, vai(t, .1, .4, 30, 6)); [setattr(q, 'scale', (max(.001, abs(SEN(t * 5 + i * 1.3))),) * 3) for i, q in enumerate(BR)]; rosto(J, .7, .2, 0)
    return pose


def tique(loc, e=.8): return certo(loc, e)
def pinga(o, t, t0, e=.8): k = cai(t, t0, .28); o.scale = (max(.001, e * k),) * 3; esconde(o, k <= 0)


@cena('50', 96.35)
def c50():
    g = cozinha_pia(extra=False); gt = gato_na_pia(palp=.42, e=1.0); ck = tique((.33, .70, 1.62), 1); SE = []
    for s in (-1, 1): q = vazio('seta', (0, .74, PZ + .14)); SE.append((q, s)); tijolo('sth', (s * .17, 0, 0), (.30, .03, .045), massa('#E0242C', digital=0, brilho=.7), .012, pai=q); prato('stp', (s * .34, 0, 0), .070, .035, massa('#E0242C', digital=0, brilho=.7), q, seg=3, rot=(90, 0, 180 if s < 0 else 0), chanfro=.008)
    bg = [o for o in gt['cabeca'].children if o.name.startswith('bigodeg')]; C = Cam((0, (0, -3.6, 1.42), (0, 1.0, 1.02), 84, (0, .95, 1.0)))
    def pose(t):
        C(t); k = cai(t, .12, .4); [setattr(q, 'scale', (max(.001, k * (1 + .05 * SEN(t * 9))), 1, 1)) for q, s in SE]; [esconde(q, k <= 0) for q, s in SE]; f = 9 * SEN(t * 30) * (.95 < t < 1.55); [setattr(o, 'rotation_euler', (0, R((1 if i < 3 else -1) * f), 0)) for i, o in enumerate(bg)]; pinga(ck, t, 1.60, 1.0); rosto(gt, vai(t, .9, 1.0, 0, .7) - vai(t, 1.25, 1.35, 0, 1.4) + vai(t, 1.65, 1.75, 0, .7), -.3 * (.9 < t < 1.6), pisca(t, (.92, 1.3, 1.7), .42)); cab(gt, 0, 0, vai(t, .95, 1.1, 0, 14) - vai(t, 1.25, 1.4, 0, 28) + vai(t, 1.6, 1.75, 0, 14)); rabo_g(gt, t)
    return pose


@cena('51', 98.58)
def c51():
    g = cozinha_pia(jan=None, extra=False); b = g['bico']; F = fio(b, (b[0], b[1], PZ - .17), .046, abre=1.8); D = [respingo(12, (0, 1.12, PZ - .10), .5, .022, i, .8) for i in range(2)]; q = [o for o in bpy.context.scene.objects if o.name.startswith('torn') and o.parent is g]; ck = tique((.27, .70, 1.46), .7); BR = [vazio('bri', c) for c in ((-.20, 1.0, 1.24), (.18, 1.0, 1.02))]; [[tijolo('br', (0, 0, 0), (.14, .010, .024), emissao('#FFFFFF', 1.5), .004, (0, r, 0), u, torto=0, cortes=0) for r in (0, 90)] for u in BR]; C = Cam((0, (0, -3.0, 1.55), (0, 1.1, 1.06), 92, (0, 1.1, 1.0)))
    def pose(t):
        C(t); [setattr(o, 'rotation_euler', (0, 0, vai(t, -.1, .25, 0, 3.0))) for o in q]; corre(F, t, t > .14); [espirra(d, (t + i * .2) % .42 if t > .25 else -1, 0, PZ - .16) for i, d in enumerate(D)]; pinga(ck, t, .60, .7); [setattr(u, 'scale', (max(.001, SEN(M.pi * ((t * 1.8 + i * .5) % 1))) if t > .2 else .001,) * 3) for i, u in enumerate(BR)]
    return pose


@cena('52', 99.65)
def c52():
    """De cima da pia, olhando para o chão: a ração lá longe, pequenininha, dando tchau."""
    dentro_de_casa(piso=True, y0=-3.4, xf=2.4); tijolo('tampo', (0, -2.15, 1.98), (1.6, .34, .10), massa('#EFE7DA', digital=.4, brilho=.7), .03); tg = tigela((.10, .55, .02), 1.7); OZ = [olho('oz%d' % s, (.10 + s * .10, .28, .20), .068, None, (0, .7)) for s in (-1, 1)]; br = vazio('bracinho', (.36, .50, .16)); rolinho('brc', [(0, 0, 0), (.10, -.02, .08), (.16, -.02, .22)], .026, massa('#E8506A', digital=0), br); bola('brm', (.165, -.02, .25), .050, massa('#E8506A', digital=0), br); ck = tique((.27, -1.2, 1.70), .5); pt = [bolha('patag', [((s * .13, -2.30, 2.05), (s * .115, -2.02, 2.05), .052, .058), ((s * .115, -1.98, 2.045), (.064, .055, .046))], massa('#FBF3E6'), .008, 5) for s in (-1, 1)]; [rolinho('dedo', [(s * .115 + dx, -1.918, 2.070), (s * .115 + dx, -1.945, 2.088), (s * .115 + dx, -1.985, 2.094)], .0052, massa('#3A231C', digital=0)) for s in (-1, 1) for dx in (-.020, .020)]; tijolo('tampf', (0, -1.985, 1.95), (1.6, .03, .13), massa('#D8D2C6', digital=0, brilho=.8), .012); C = Cam((0, (0, -3.0, 3.05), (.0, -.55, .95), 50, (0, .4, .3)), f=5)
    def pose(t):
        C(t); br.rotation_euler = (0, R(22 * SEN(t * 15)), 0); pinga(ck, t, .55, .5); tg.rotation_euler = (0, R(5 * SEN(t * 7)), 0)
    return pose


@cena('53', 100.70)
def c53():
    varanda(); mq, tb = maquina((0, .30, .02)); CO_ = massa('#C98544', digital=0); [rolinho('corda', [(-.45, -.06, z), (-.40, -.40, z + .01), (0, -.43, z - .02), (.40, -.40, z + .01), (.45, -.06, z), (.44, .66, z), (-.44, .66, z), (-.45, -.06, z)], .030, CO_, mq) for z in (.20, .66)]; bolha('no', [((-.05, -.45, .67), (.06, .04, .045)), ((.05, -.45, .67), (.06, .04, .045))], CO_, .010, 3, mq); ck = tique((.36, -.6, 1.46), .8); bolha('fitab', [((0, 0, 0), .001)], CO_, .01, 1); ES = [bola('espuma', (0, 0, -9), .045 + .012 * (i % 3), liso('#FFFFFF', .25, coat=1), seg=14) for i in range(6)]; gt = None; C = Cam((0, (0, -4.6, 1.30), (0, 0, .78), 70, (0, 0, .6)))
    def pose(t):
        C(t); f = SEN(t * 48); mq.location = (.022 * f, .30, .02 + .03 * abs(SEN(t * 24))); mq.rotation_euler = (0, R(3 * f), 0); tb.rotation_euler = (0, t * 16, 0); pinga(ck, t, .50, .8)
        for i, o in enumerate(ES): u = (t * 1.4 + i / 6) % 1; o.location = (-.3 + i * .12, -.10, .98 + .5 * u); o.hide_render = u > .85
    return pose


@cena('54', 101.76)
def c54():
    dentro_de_casa(porta=.0, azulejo=(None, None)); tijolo('jard', (0, 3.4, 1.2), (5, .05, 4), emissao('#BFE6FF', .8), cortes=0, torto=0); tijolo('jardc', (0, 2.5, .0), (3, 1.8, .06), massa('#6FBF5A')); d = caramelo((0, .55, .02), 0, pose='empe', palp=(.04, .04), boca='reta'); d['raiz'].scale = (1.0,) * 3; gm = gamba((-.02, .95, .98), 0, .05); gm['raiz'].scale = (1.2,) * 3; ck = tique((.46, -.6, 1.62), .8); tijolo('tampo', (0, -1.75, .60), (3, .5, .12), massa('#EFE7DA', digital=.4, brilho=.7), .03); gt = gato((-.33, -1.72, .645), 168); gt['raiz'].scale = (.86,) * 3; C = Cam((0, (0, -5.4, 1.50), (0, 0, .95), 64, (0, .5, .8)))
    def pose(t):
        C(t); x = vai(t, -.2, .42, -.42, 0); an = t < .42; d['raiz'].location = (x, .75 - .15 * vai(t, -.2, .42, 0, 1), .02); andar(d, t * 9, 26 * an + 24 * (not an)) if an else andar(d, .9, 24); gm['raiz'].location = (x - .02, .92, .98); rosto(d, 0, .1, .02 if t > .4 else .3); cab(d, 0, 0, 0); pinga(ck, t, .58, .8); orelhas_g(gt, 0); rabo_g(gt, t, 8, 12); cab(gt, 0, 0, 6 * SEN(t * 4))
    return pose


@cena('55', 102.90)
def c55():
    g = cozinha_pia(extra=False); gt = gato_na_pia(palp=.55, e=1.0); d = caramelo((-.16, .02, .0), 62, pose='empe', palp=(.03, .03), boca='feliz', mira=(.3, .8)); d['raiz'].scale = (.84,) * 3; ck = tique((.40, .10, 1.52), .8); li = lingua(d['cabeca']); P = poeira(((-.35, -.1), (.1, -.1))); C = Cam((0, (0, -4.6, 1.35), (0, .5, .84), 72, (0, .5, .8)))
    def pose(t):
        C(t); w = t * 7.4; f = abs(SEN(w)); d['raiz'].location = (-.20, .02, .02 + .20 * f); d['raiz'].rotation_euler = (0, R(-16 * f), R(58)); [setattr(q, 'rotation_euler', (R((1 if k == 'f' else -1) * (-34 * f + 6)), 0, 0)) for (s, k), q in d['pernas'].items()]; cab(d, -30, 0, -22); rosto(d, .3, .8, .03); rabo(d, t, 26, 30); li.rotation_euler = (R(16 * SEN(w * 2)), 0, 0)
        rosto(gt, -.2, -.7 if t < 1.0 else 0, pisca(t, (.5, 1.05), .50)); cab(gt, 16 if t < 1.0 else 0, 0, -8 + 4 * SEN(t * 3)); pinga(ck, t, .67, .8); rabo_g(gt, t)
    return pose


@cena('56', 104.52)
def c56():
    """A virada: a pia ganha orelhinha e nome. Ela era o pote."""
    g = cozinha_pia(jan=None, extra=False); RA = raios_luz(1.44, 1.25, 13, 2.0); m = massa('#B24BC4', digital=0, brilho=.65); fr = tijolo('capap', (0, .85, .45), (1.50, .13, .62), m, .09); bo = rolinho('bordap', [(-.60, .80, 0), (-.60, .80, 0), (.60, .80, 0), (.60, .80, 0)], .056, massa('#F4D03A', digital=0, brilho=.7), loc=(0, 0, PZ + .03)); OR = []
    for s in (-1, 1): q = vazio('orp', (s * .50, 1.42, PZ + .0)); OR.append(q); bolha('orp_', [((0, 0, 0), (s * .05, 0, .42), .17, .035)], m, .016, 5, q, mao=0); bolha('orpd', [((s * .004, -.125, .07), (s * .046, -.052, .30), .082, .016)], massa('#E59BEF', digital=0), .012, 4, q, mao=0)
    L = [letras(c, (-.54 + i * .18, .772, .44), .25, massa('#FFF6E4', digital=0), FONTE, (90, ((i * 53) % 9 - 4) * 1.4, 0), .012) for i, c in enumerate('PETISCO')]; gt = gato_na_pia(palp=.45, e=1.0); W = molhado(gt); b = g['bico']; F = fio(b, (b[0], b[1], PZ + .36), .032); D = respingo(14, (0, 1.0, PZ + .35), .6, .02, 3, .7); C = Cam((0, (0, -4.2, 1.42), (0, .9, .96), 72, (0, .9, .9)))
    def pose(t):
        C(t); corre(F, t); corre(W, t + .08); espirra(D, t % .45, 0, PZ); k = cai(t, .30, .36); fr.scale = (1, 1, max(.001, k)); fr.location.z = .14 + .31 * k; [setattr(o, 'hide_render', k <= 0) for o in (fr, bo)]; [setattr(q, 'scale', (max(.001, cai(t, .55 + i * .10, .34)),) * 3) for i, q in enumerate(OR)]; [esconde(q, t < .55 + i * .10) for i, q in enumerate(OR)]
        for i, o in enumerate(L): k_ = cai(t, .85 + i * .06, .26); o.scale = (max(.001, k_),) * 3; o.hide_render = k_ <= 0
        gira_raios(RA, t, 0, 1.44, 1.25, 2.0, min(1, cai(t, 1.15, .4))); rosto(gt, 0, 0, pisca(t, (.35, 1.4), vai(t, 1.4, 1.6, .45, .62))); cab(gt, 0, vai(t, 1.4, 1.6, 0, 7), 0); orelhas_g(gt, .4)
    return pose


# ---------- 107 a 137 s: um dia só, a carta na manga, o sachê ----------
@cena('57', 106.74)
def c57():
    """Não largou dela: mudou para dentro da pia. Dorme de gorro e cobertor; em "dela?" abre um olho só."""
    g = cozinha_pia(noite=True, extra=False); gt = gato_na_pia(palp=.95, e=1.02); h = gt['cabeca']; VM = massa('#E8506A'); BR_ = massa('#FFF6E4', digital=0); go = vazio('gorro', (0, .015, .105), h, (-6, 8, 0)); rolinho('gob', [(CO(a) * .100, SI(a) * .088, 0) for a in [k * M.tau / 18 for k in range(18)]], .026, BR_, go, fechado=True); bolha('goc', [((0, 0, .02), (.03, .01, .16), .092, .060), ((.03, .01, .16), (.13, .0, .22), .058, .034), ((.13, 0, .22), (.20, -.02, .13), .034, .022)], VM, .009, 6, go, mao=.003); bola('gop', (.205, -.025, .09), .042, BR_, go)
    CO1, CO2 = massa('#2D7FC1'), massa('#F4D03A', digital=0); cb = vazio('cob', (0, .90, PZ + .05)); bolha('coba', [((0, .02, .02), (.40, .16, .085)), ((-.20, -.05, .0), (.18, .13, .07)), ((.20, -.05, .0), (.18, .13, .07))], CO1, .014, 6, cb, mao=.004); bolha('cobb', [((-.36, -.10, -.02), (.36, -.10, -.02), .055, .055)], CO2, .012, 4, cb); [bolha('cobf', [((x, -.13, -.03), (x + .01, -.145, -.24), .070, .060)], CO1 if k % 2 else CO2, .011, 4, cb) for k, x in enumerate((-.30, -.18, -.06, .06, .18, .30))]; [bolha('patag', [((s * .13, -.09, .075), (.055, .055, .040))], massa('#FBF3E6'), .008, 4, cb) for s in (-1, 1)]
    Z = zzz((0, 0, 0), 3, .13); C = Cam((0, (0, -3.5, 1.40), (0, 1.0, 1.06), 80, (0, .9, 1.0)))
    def pose(t):
        C(t); f = SEN(t * 4.2); cb.scale = (1, 1, 1 + .10 * f); cab(gt, 6 + 2 * f, 13, 6); go.rotation_euler = (R(-6), R(8 + 3 * f), 0); sobe_z(Z, t, (-.40, .70, 1.10), .55, .55); k = vai(t, 1.05, 1.16, 0, 1); [setattr(o, 'hide_render', t > 1.1) for o in Z]; rosto(gt, .2 * k, 0, (.95 - .60 * k, .95)); orelhas_g(gt, .35)
    return pose


@cena('58', 108.45)
def c58():
    """Tudo rodando em volta do gato: um dia só, sete novidades."""
    dentro_de_casa(janela=None, cor_='#F6B79A'); gt = gato((0, .05, .02), 0, palp=.05); gt['raiz'].scale = (1.45,) * 3; OBJ = [vazio('orb', (0, 0, 0)) for _ in range(7)]; pote((0, 0, 0), 0, 1.1, pai=OBJ[0]); xicara((0, 0, 0), 1.0, 0, OBJ[1]); travessa((0, 0, 0), .66, pai=OBJ[2]); tigela((0, 0, 0), 1.0, OBJ[3]); chafariz((0, 0, 0), .24, OBJ[4], n=1); q = travessa((0, 0, 0), .5, pai=OBJ[5]); relo = vazio('rel', (0, 0, .12), OBJ[6]); prato('rlf', (0, 0, 0), .15, .06, massa('#FFF6E4', digital=0), relo, rot=(90, 0, 0), chanfro=.012); rolinho('rla', [(CO(a) * .15, -.02, SI(a) * .15) for a in [k * M.tau / 18 for k in range(18)]], .020, massa('#D8343B', digital=0, brilho=.7), relo, fechado=True); PT = vazio('pont', (0, -.04, 0), relo); tijolo('p1', (0, 0, .05), (.018, .010, .11), massa(ESC, digital=0), .003, pai=PT, cortes=0, torto=0); bola('xin', (0, 0, 0), .001, massa(ESC))
    EST = [vazio('estr', (0, 0, 0), gt['cabeca']) for _ in range(5)]; [bola('est_', (0, 0, 0), .026, emissao('#FFD23F', 1.1), e, seg=10) for e in EST]; C = Cam((0, (0, -5.6, 1.95), (0, 0, .80), 66, (0, -.2, .8)))
    def pose(t):
        C(t); w = t * 5.2
        for i, o in enumerate(OBJ): a = w + i * M.tau / 7; o.location = (.80 * CO(a), .05 + .78 * SI(a), .62 + .30 * SEN(a * 2 + i) + .1 * i % .3); o.rotation_euler = (R(14 * SEN(w + i)), R(16 * M.cos(w * 1.3 + i)), a)
        PT.rotation_euler = (0, t * 22, 0); cab(gt, 0, 9 * SEN(w), 16 * SEN(w)); rosto(gt, SEN(w), .3 * M.cos(w), .04); orelhas_g(gt, .7); rabo_g(gt, t, 24, 10)
        for i, e in enumerate(EST): a = -w * 1.2 + i * M.tau / 5; e.location = (.17 * CO(a), .02 + .15 * SI(a), .235 + .015 * SEN(a * 2))
    return pose


@cena('59', 110.35)
def c59():
    """Mudança… de caixa. O gato vai junto, de unha no chão."""
    dentro_de_casa(janela=(.40, 1.92)); ca = vazio('carr', (0, 0, 0)); PL = massa('#C98A4B', digital=.4, brilho=.2); tijolo('cb', (0, 0, .14), (1.05, .60, .06), massa('#2D7FC1'), .02, pai=ca); [prato('cr', (x, y, .06), .06, .05, massa('#3A231C', digital=0), ca, rot=(90, 0, 0), chanfro=.01) for x in (-.40, .40) for y in (-.26, .26)]
    for x, y, z, w, h, n in ((-.24, 0, .17, .50, .42, 1), (.28, .02, .17, .46, .36, 2)): tijolo('cxp', (x, y, z + h / 2), (w, .50, h), PL, .02, pai=ca, semente=n); tijolo('cxf', (x, y - .006, z + h / 2), (.07, .515, h + .012), massa('#E9CF9B', digital=0, brilho=.6), .004, pai=ca, cortes=0, torto=0)
    letras('MUDANÇA', (0, -.285, .37), .235, massa('#FFF6E4', digital=0), FONTE, (90, 0, 0), .010, ca); gt = gato((.02, .0, .60), 0, palp=.05); gt['raiz'].parent = ca; gt['raiz'].scale = (1.15,) * 3; ab = [vazio('abaj', (.44, .06, .53), ca)]; prato('ab1', (0, 0, .02), .08, .03, ouro(), ab[0]); rolinho('ab2', [(0, 0, .02), (0, 0, .15), (0, 0, .28)], .012, ouro(), ab[0]); prato('ab3', (0, 0, .33), .13, .16, massa('#F2668B'), ab[0], r2=.08, chanfro=.01); p = pinguim((0, 0, 0), 90, 1.35); g2 = gamba((0, 0, 0), 90, .2); g2['raiz'].scale = (1.25,) * 3; C = Cam((0, (0, -5.6, 1.35), (0, 0, .82), 63, (0, -.1, .7)))
    def pose(t):
        C(t); x = -.86 + .66 * t; f = SEN(t * 13); ca.location = (x + .012 * f, -.05, .02); ca.rotation_euler = (0, R(1.6 * f), 0); p['raiz'].location = (x - .80, -.10, .02 + .03 * abs(f)); p['raiz'].rotation_euler = (0, R(12 + 4 * f), R(90)); [setattr(a, 'rotation_euler', (R(-70), 0, 0)) for a in p['asas']]; g2['raiz'].location = (x + .92, -.12, .34 + .03 * abs(M.cos(t * 13))); g2['raiz'].rotation_euler = (0, R(8 * f), R(90)); rosto(gt, SEN(t * 9), 0, .04); cab(gt, 0, 0, 24 * SEN(t * 4.5)); orelhas_g(gt, .8); gt['raiz'].rotation_euler = (0, R(-4 * f), 0); rabo_g(gt, t, 26, 9); ab[0].rotation_euler = (0, R(9 * f), 0)
    return pose


@cena('60', 113.0)
def c60():
    dentro_de_casa(janela=(.0, 1.92)); tv = travessa((0, 0, 0), 1.45, cheia=.002); O = onda((0, 0, .09), .25, 3, tv); v = vo((-.26, .20, .02), 6, (.1, -.6), (18, 0, 0), {1: [(.32, -.16, .62), (.30, -.40, .50), (.24, -.60, .44)], -1: [(-.32, -.16, .62), (-.30, -.40, .50), (-.24, -.60, .44)]}, 'reta'); J = juninho((1.3, .10, .02), -40, (-.4, -.5), (14, 0, 0), {-1: [(-.28, -.18, .84), (-.30, -.42, .74), (-.26, -.66, .66)], 1: [(.28, .0, .84), (.30, -.04, .68), (.28, -.10, .56)]}, 'feliz'); C = Cam((0, (0, -5.6, 1.45), (0, 0, .84), 62, (0, -.4, .6)))
    ES = vazio('estalo', (.34, -.66, .70)); [tijolo('es', (0, 0, 0), (.20, .012, .036), emissao('#FFD23F', 1.2), .006, (0, r, 0), ES, torto=0, cortes=0) for r in (0, 60, 120)]
    def pose(t):
        C(t); k = vai(t, 0, .70, 0, 1); tv.location = (-.06, -.62, .42 - .40 * k); v['raiz'].rotation_euler = (R(22 * vai(t, 0, .7, 0, 1) - 22 * vai(t, .85, 1.1, 0, 1)), 0, R(6)); mexe(O, t, 1.5 * (t > .7)); [setattr(q, 'rotation_euler', (R(-10 * vai(t, .85, 1.1, 0, 1)), 0, 0)) for q in v['bracos'].values()]
        x = 1.35 - .72 * vai(t, 1.0, 1.4, 0, 1) + .22 * vai(t, 1.86, 2.0, 0, 1); J['raiz'].location = (x, .18, .02); J['raiz'].rotation_euler = (R(12), 0, R(-42)); tapa = SEN(M.pi * min(1, max(0, (t - 1.68) / .30))); v['bracos'][1].rotation_euler = (R(-10 - 24 * tapa), R(-34 * tapa), R(-34 * tapa)); J['bracos'][-1].rotation_euler = (R(-30 * vai(t, 1.84, 1.95, 0, 1)), 0, 0); on = 1.80 < t < 2.05; ES.scale = ((1 if on else .001),) * 3; esconde(ES, not on); boca(J, 'feliz' if t < 1.84 else 'triste'); rosto(J, -.4, -.5, .18 if t < 1.84 else .02); cab(v, 14, 0, vai(t, 1.45, 1.6, 0, 26)); rosto(v, .1 + vai(t, 1.45, 1.55, 0, .7), -.5 + vai(t, 1.45, 1.55, 0, .4), pisca(t, (.8, 1.5), .40)); cab(J, 14, 0, 0)
    return pose


@cena('61', 115.65)
def c61():
    dentro_de_casa(janela=(.40, 1.90)); tv = travessa((.30, -.70, .02), 1.25, cheia=.002); v = vo((-.38, .10, .34), 16, (.3, -.5), (12, 0, 0), {1: [(.30, -.14, .64), (.22, -.30, .62), (.10, -.38, .64)], -1: [(-.30, -.14, .64), (-.22, -.30, .62), (-.10, -.38, .64)]}, 'reta'); cd = vazio('cadeira', (-.38, .16, .02), rot=(0, 0, 16)); MD = massa('#8A4B32'); tijolo('cda', (0, 0, .52), (.68, .56, .07), MD, .02, pai=cd); tijolo('cdb', (0, .30, 1.0), (.66, .07, .95), MD, .05, (-8, 0, 0), cd); [rolinho('cdr', [(s * .30, -.42, .06), (s * .30, -.10, .02), (s * .30, .20, .02), (s * .30, .48, .09)], .030, MD, cd) for s in (-1, 1)]; [rolinho('cdp', [(s * .30, y, .03), (s * .30, y, .28), (s * .30, y, .52)], .028, MD, cd) for s in (-1, 1) for y in (-.2, .22)]
    for zp in v['pernas'].values(): zp.rotation_euler = (R(-62), 0, 0)
    nv = bola('novelo', (-.52, -.66, .13), .11, massa('#E8506A')); [rolinho('nvl', [(-.52 + CO(a) * .112, -.66 + SI(a) * .112 * CO(b), .13 + SI(a) * .112 * SI(b)) for a in [k * M.tau / 14 for k in range(14)]], .010, massa('#F2768C'), fechado=True) for b in (.3, 1.2, 2.2)]; tr = tijolo('trico', (-.30, -.34, .86), (.30, .030, .20), massa('#E8506A'), .015, (20, 0, 16)); AG = [rolinho('agu', [(-.30 + s * .16, -.32, 1.0), (-.30, -.36, .93), (-.30 - s * .16, -.38, .86)], .009, inox()) for s in (-1, 1)]; ls = bola('lua2', (0, 0, -9), (.12, .03, .12), emissao('#FFF3C4', .95)); so = bola('sol2', (0, 0, -9), (.13, .03, .13), emissao('#FFC43A', .95)); C = Cam((0, (0, -5.6, 1.45), (0, 0, .96), 62, (0, -.1, .8)))
    def pose(t):
        C(t); u = (t / .85) * 2; k = u % 1; a = so if int(u) % 2 == 0 else ls; b = ls if a is so else so; a.location = (.40 - .55 + 1.1 * k, 2.9, 1.92 + .26 * SEN(k * M.pi)); b.location.z = -9; f = SEN(t * 16); cd.rotation_euler = (R(4 * SEN(t * 6)), 0, R(16)); v['raiz'].rotation_euler = (R(4 * SEN(t * 6)), 0, R(16)); cab(v, 14, 0, 0); rosto(v, .3, -.5, .42); [setattr(o, 'location', (.02 * f * (1 if i else -1), 0, .02 * f)) for i, o in enumerate(AG)]
    return pose


@cena('62', 116.50)
def c62():
    dentro_de_casa(janela=(-.35, 1.96)); tv = travessa((-.26, -.72, .02), 1.4, cheia=.002); O = onda((0, 0, .09), .25, 3, tv); gt = gato((-1.4, -.05, .02), 0, palp=.42, pose='empe'); gt['raiz'].scale = (1.3,) * 3; gs = gato((-.26, -.08, .02), 0, palp=.5); gs['raiz'].scale = (1.3,) * 3; li = linguinha(gs); tijolo('quina', (.98, .35, 1.7), (.62, .30, 3.4), massa('#F7CF86', digital=.8, escala=.6), .03); J = juninho((.66, .75, .06), -18, (-.6, -.4), (0, 14, 0), None, 'reta', .05); v = vo((.58, .72, -.10), -16, (-.6, -.4), (0, 14, 0), 'solto', 'reta'); d = caramelo((.56, .66, .0), -20, palp=(.05, .05), boca='reta', mira=(-.6, -.2)); J['raiz'].location = (.78, 1.02, .22); C = Cam((0, (.06, -5.6, 1.40), (.06, 0, .88), 62, (0, -.2, .7)))
    def pose(t):
        C(t); q = t < 1.14; esconde(gt, not q); esconde(gs, q); x = vai(t, -.15, .95, -1.35, -.50); an = t < .95; gt['raiz'].location = (x, -.55, .02); gt['raiz'].rotation_euler = (0, 0, R(90)); pas_gato(gt, t, 14, 26, an); rosto(gt, 0, -.2, .42); cab(gt, 10, 0, 0); mexe(O, t, 2.4 * (t > 1.3)); b = vai(t, 1.14, 1.42, .3, 1); baixa(gs, b); lambe(li, t, 17, b > .9); rosto(gs, 0, -.5, .60); rabo_g(gs, t); s = t > 1.6; [cab(k, 0, 14 + 2 * SEN(t * 3 + i), 0) for i, k in enumerate((J, v, d))]; [rosto(k, -.6, -.4, p_) for k, p_ in ((J, .04), (v, .16 if s else .3), (d, (.05, .05)))]; boca(J, 'feliz' if s else 'reta'); boca(d, 'feliz' if s else 'reta')
    return pose


@cena('63', 119.0)
def c63():
    dentro_de_casa(janela=(.60, 1.96)); v = vo((-.10, .20, .02), 0, (.4, 0), (0, 0, 0), {1: [(.40, -.04, .84), (.56, -.10, .90), (.72, -.14, .96)], -1: [(-.40, .02, .66), (-.40, -.06, .54), (-.265, -.14, .53)]}, 'torta'); IT = []
    q = vazio('it', (0, 0, 0)); IT.append(q); tijolo('carta', (0, 0, 0), (.20, .012, .28), massa('#FFFFFF', digital=0), .012, pai=q, torto=0); coracao((0, -.012, .0), .55).parent = q
    q = vazio('it', (0, 0, 0)); IT.append(q); rolinho('rolo', [(-.13, 0, 0), (0, 0, 0), (.13, 0, 0)], .055, massa('#E9B65B'), q); [rolinho('roloc', [(s * .13, 0, 0), (s * .17, 0, 0), (s * .21, 0, 0)], .022, massa('#8A5A3C'), q) for s in (-1, 1)]
    q = vazio('it', (0, 0, 0)); IT.append(q); prato('fri', (0, 0, 0), .13, .04, massa('#3A3440', digital=0, brilho=.7), q, r2=.15); rolinho('fric', [(.14, 0, .0), (.24, 0, .01), (.34, 0, .02)], .018, massa('#D8343B', digital=0), q)
    q = vazio('it', (0, 0, 0)); IT.append(q); patinho((0, 0, -.06), 1.3, q); sc = sache((0, 0, -9), 1.25); RA = raios_luz(.60, 1.2, 11, 1.0); C = Cam((0, (.12, -5.4, 1.30), (.12, 0, .98), 63, (0, -.1, .9)), (1.52, (.42, -3.4, 1.20), (.42, 0, 1.06), 74, (.42, -.2, 1.0)))
    def pose(t):
        C(t); f = SEN(t * 24) * (t < 1.25); v['bracos'][1].rotation_euler = (0, R(5 * f), R(5 * f)); x0, z0 = .42 + .0, .74
        for i, o in enumerate(IT): u = t - .12 - i * .27; on = 0 < u < .75 and t < 1.52; esconde(o, not on); o.location = (.36 + (.10, -.12, .16, -.02)[i] * u * 2, -.22 - .3 * u, .80 + .5 * u - 3.4 * u * u); o.rotation_euler = (R(60 * u), R((200, -240, 160, -120)[i] * u), R(20))
        k = cai(t, 1.30, .45); u = max(0, t - 1.30); sc.location = (.44, -.34, .80 + .16 * min(1, k)); sc.scale = (max(.001, 1.25 * k),) * 3; sc.rotation_euler = (0, R(8 * SEN(t * 5)), R(10 * SEN(t * 3))); esconde(sc, k <= 0); gira_raios(RA, t, .44, .62, 1.12, 1.1, min(1, cai(t, 1.55, .3))); cab(v, 0, 0, vai(t, .1, .3, -10, 20)); rosto(v, .7, -.1, pisca(t, (.5, 1.3), .30))
    return pose


def rato_vidro(loc, e=1.0):
    """O bicho que o gato caça, em vidro, com água até 70%."""
    g = vazio('ratov', loc, esc=e); V_ = liso('#DDF1F8', .06, coat=1); P = [((0, 0, .34), (.30, .20, .34)), ((0, -.02, .72), (.20, .17, .18)), ((0, -.16, .70), (0, -.26, .68), .10, .055)]
    return g


@cena('64', 121.33)
def c64():
    dentro_de_casa(cor_='#D7ECF5'); g = vazio('ratov', (0, 0, .02)); m = massa('#D9DCE6', digital=0, brilho=.8); prato('rbase', (0, 0, .04), .46, .08, massa('#8A4B32'), g, chanfro=.02)
    corpo = [((0, 0, .46), (.33, .22, .38)), ((0, -.01, .88), (.23, .19, .20)), ((0, -.14, .86), (0, -.27, .83), .12, .055)]; cz = bolha('ratoc', corpo, m, .014, 7, g, mao=0); vz = lambda p: (.86 - abs(((p.x) / .245) ** 2 + ((p.z - .50) / .345) ** 2) ) * (1 if p.y < .02 else -1)
    mancha('vitrine', cz, lambda p: (1 - ((p.x / .235) ** 2 + ((p.z - .48) / .33) ** 2)) * (1 if p.y < -.02 else -1), liso('#F4FCFF', .05, coat=1), g, .010); [bola('rato_or', (s * .20, .02, 1.08), (.13, .045, .13), m, g) for s in (-1, 1)]; [bola('rato_od', (s * .20, -.025, 1.08), (.085, .02, .085), massa('#F29AA6', digital=0), g) for s in (-1, 1)]; bola('rnar', (0, -.325, .83), .034, massa('#F2808F', digital=0, brilho=.8), g); OZ = [olho('oz%d' % s, (s * .085, -.165, .945), .050, g, (0, 0), iris='#120A08') for s in (-1, 1)]; [rolinho('rbig', [(s * .05, -.27, .82), (s * .16, -.30, .82 + k * .03), (s * .26, -.28, .80 + k * .055)], .005, massa(ESC, digital=0), g) for s in (-1, 1) for k in (-1, 0, 1)]; [bolha('rpe', [((s * .16, -.14, .10), (.08, .12, .04))], massa('#F29AA6', digital=0), .010, 4, g) for s in (-1, 1)]; rolinho('rrab', [(0, .20, .16), (.25, .24, .10), (.46, .10, .10), (.52, -.12, .10), (.44, -.26, .12)], .026, massa('#F29AA6', digital=0), g, raios=[1.2, 1.1, 1, .8, .2])
    NIV = []
    for k in range(9): f_ = k / 8 * .70; z0, z1 = .16, .80; zt = z0 + (z1 - z0) * f_ + .012; NIV.append(mancha('nivel', cz, lambda p, zt=zt: min((1 - ((p.x / .228) ** 2 + ((p.z - .48) / .322) ** 2)), (zt + .010 * SEN(p.x * 26) - p.z) * 6) * (1 if p.y < -.02 else -1), agua_m(), g, .018))
    N7 = apelido('70%', 1.66, -.10, .44); RG = [tijolo('reg', (.42, -.10, .16 + .064 * k), (.10 if k % 5 == 0 else .06, .02, .014), massa(ESC, digital=0), .003, cortes=0, torto=0) for k in range(11)]; J_ = vazio('jarra', (-.30, -.02, 1.50)); C = Cam((0, (0, -5.0, 1.35), (0, 0, .96), 68, (0, -.1, .8))); gt = gato((-.62, .42, .02), 22, palp=.3); gt['raiz'].scale = (1.05,) * 3
    def pose(t):
        C(t); k = vai(t, .85, 2.05, 0, 8); n = int(round(k)); [setattr(o, 'hide_render', i != n or t < .6) for i, o in enumerate(NIV)]; cair(N7, t, 1.90, .06); [mirar(e, .3 * SEN(t * 3), -.5 if .8 < t < 2.1 else 0) for e in OZ]; rosto(gt, .7, .1, pisca(t, (.6, 2.0), .30)); cab(gt, -4, 0, 14 + vai(t, 2.0, 2.2, 0, -10)); rabo_g(gt, t, 9, 12); g.rotation_euler = (0, R(1.5 * SEN(t * 7) * (.8 < t < 2.1)), 0)
    return pose


@cena('65', 124.42)
def c65():
    dentro_de_casa(cor_='#D7ECF5'); gt = gato((-.40, -.05, .02), 24, palp=.42); gt['raiz'].scale = (1.50,) * 3; guardanapo(gt['raiz']); [((rolinho('tal', [(x, 0, .0), (x, 0, .12), (x, 0, .24)], .016, inox(), q), rolinho('tal', [(x - .03, 0, .34), (x - .03, 0, .26), (x + .03, 0, .26), (x + .03, 0, .34)], .010, inox(), q) if x < 0 else tijolo('tal', (x, 0, .32), (.045, .012, .16), inox(), .005, pai=q)) if True else 0) for q, x in ((vazio('garfo', (-.62, -.42, .30)), -.02), (vazio('faca', (-.18, -.46, .30)), .02))]
    gm = gamba((.36, -.25, .60), -6, .05); gm['raiz'].scale = (2.15,) * 3; m = vazio('mala', (.22, -.03, -.17), gm['raiz']); tijolo('ml', (0, 0, -.02), (.13, .07, .11), massa('#8A5A3C'), .018, pai=m); rolinho('mla', [(-.03, 0, .035), (0, 0, .068), (.03, 0, .035)], .008, ouro(), m); ft = rolinho('fitac', [(CO(a) * .128, .01 + SI(a) * .118, -.105) for a in [k * M.tau / 20 for k in range(20)]], .014, massa('#F4B92E', digital=0), gm['raiz'], fechado=True); SU = [gota(gm['cabeca'], (s * .070, -.055, .070), .013) for s in (-1, 1)]; C = Cam((0, (0, -5.2, 1.30), (0, 0, .78), 66, (0, -.2, .7)))
    def pose(t):
        C(t); foge = vai(t, 1.12, 2.0, 0, 1); f = SEN(t * 17); gm['raiz'].location = (.36 + .95 * foge, -.25, .60 + .035 * abs(f) * (t > 1.12)); gm['raiz'].rotation_euler = (0, R(5 * f * (t > 1.12)), R(-6 + 30 * vai(t, 1.0, 1.2, 0, 1))); cab(gm, 0, 0, vai(t, .25, .4, 0, -44) + vai(t, .75, .9, 0, 46) - vai(t, 1.15, 1.3, 0, 30)); m.scale = (max(.001, cai(t, .95, .25)),) * 3
        for i, o in enumerate(SU): u = (t * 1.5 + i * .5) % 1; o.location = (0, 0, -.10 * u); o.scale = (min(1, u * 4) if u < .9 else .001,) * 3
        rosto(gt, .8, -.05, pisca(t, (.55,), .42)); cab(gt, 0, 0, 14 + 12 * foge); lz = SEN(t * 9); rabo_g(gt, t, 10, 14); [setattr(e, 'scale', (1, 1, max(.1, 1 - max(0, 1 - abs(t - .85) / .09)))) for e in gm['olhos']]
    return pose


@cena('66', 126.42)
def c66():
    """Ração seca: um deserto dentro da tigela."""
    limpar(); PARES.clear(); ceu('#ffe0a8', '#ff9d5c', 1.0); sol((40, 8, -30), 3.4, '#ffd08a', 7); area((-2, -3, 2.4), (0, 0, .5), 2.2, 60, '#ffe2b8'); bpy.context.view_layer.update(); m = massa('#E8506A', digital=0, brilho=.65); prato('tgb', (0, .2, .06), 1.02, .36, m, r2=.96, chanfro=.05); rolinho('tgr', [(CO(a) * .92, .2 + SI(a) * .92, .24) for a in [k * M.tau / 30 for k in range(30)]], .085, m, fechado=True); tijolo('mesad', (0, 0, -.18), (8, 8, .12), massa('#A9623F'), .01)
    rd = random.Random(4); GR = [massa(c, digital=0) for c in ('#C08A4E', '#A8703C', '#B47C42')]; bolha('duna', [((-.35, .45, .20), (.55, .42, .22)), ((.40, .35, .18), (.50, .40, .17)), ((0, -.05, .14), (.75, .45, .12))], GR[0], .03, 5, mao=.02); [grao((rd.uniform(-.75, .75), rd.uniform(-.50, .30), .285 + rd.uniform(0, .03)), None, rd.uniform(0, 360), GR[k % 3], 2.0) for k in range(24)]
    ca = vazio('cacto', (-.48, .20, .30)); V_ = massa('#4FA45A'); bolha('cac', [((0, 0, 0), (0, 0, .52), .095, .085), ((0, 0, .22), (-.17, 0, .24), .05, .05), ((-.17, 0, .24), (-.17, 0, .40), .052, .046), ((0, 0, .14), (.16, 0, .16), .045, .045), ((.16, 0, .16), (.16, 0, .30), .047, .042)], V_, .012, 5, ca); bola('flc', (0, -.02, .61), .045, massa('#F2668B', digital=0), ca); s, ra = _solzao((.50, 1.6, 1.98), .29); gt = gato((.24, .10, .30), -6, palp=.60); gt['raiz'].scale = (.98,) * 3; li = bolha('lingua', [((0, -.150, -.062), (.01, -.175, -.150), .020, .024)], massa('#F0788A', brilho=.6), .005, 4, gt['cabeca'], mao=0); gt_ = gota(None, (0, 0, 0), .055); N1 = apelido('10%', 1.33, -.30, .40); F = fumaca((0, 0, 0), 1); C = Cam((0, (0, -5.0, 1.55), (0, 0, .80), 64, (0, 0, .6)))
    def pose(t):
        C(t); ra.rotation_euler = (0, R(t * 60), 0); f = SEN(t * 13); cab(gt, -4 + 3 * f, 8, 0); rosto(gt, 0, .1, pisca(t, (.8,), .62)); orelhas_g(gt, .7); cair(N1, t, .78, .06); u = t - .10; gt_.location = (-.16, -.28, 1.5 - 3.4 * u * u); gt_.hide_render = not (0 < u < .58); k = (t - .68) / .7; F.location = (-.16, -.28, .36 + .40 * max(0, k)); F.scale = (max(.001, SEN(M.pi * min(1, max(0, k)))) * 1.3,) * 3; ca.rotation_euler = (0, R(3 * SEN(t * 5)), 0)
    return pose


def _solzao(loc, r):
    from caramelo import solzao
    return solzao(loc, r)


@cena('67', 128.54)
def c67():
    dentro_de_casa(cor_='#BFE3DA', azulejo=(None, None)); COR_ = liso('#EAF7FC', .06, coat=1); BA = []
    for x, h, c in ((-.42, .10, '#A8703C'), (.36, .80, '#7CC75B')):
        prato('tub', (x, .25, .10), .27, .14, massa(c, digital=0, brilho=.7), chanfro=.03); fd = prato('tubf', (x, .32, .80), .215, 1.30, COR_, chanfro=.03); a = prato('tuba', (x, .22, .5), .200, 1.0, agua_m(), chanfro=.01); [rolinho('tubr', [(x + CO(q) * .222, .30 + SI(q) * .222, z) for q in [k * M.tau / 18 for k in range(18)]], .018, massa('#FFFFFF', digital=0, brilho=.8), fechado=True) for z in (1.45,)]; [tijolo('reg', (x + .17, .05, .17 + 1.25 * k / 10), (.09 if k % 5 == 0 else .05, .012, .014), massa(ESC, digital=0), .003, cortes=0, torto=0) for k in range(11)]; BA.append((a, h, x))
    tg = tigela((-.42, -.42, .02), 1.25); sc = sache((.36, -.42, .04), 1.15); N8 = apelido('80%', 2.12, -.10, .42); gt = gato((0, 0, -9), 0, palp=.1); gt['raiz'].scale = (.95,) * 3; boi = vazio('boia', (.36, .06, 0)); D = respingo(12, (.36, .1, 1.25), .7, .028, 3, 1.0); v = None; C = Cam((0, (0, -5.6, 1.50), (0, 0, 1.0), 62, (0, 0, .9)))
    def pose(t):
        C(t); k1 = vai(t, .05, .30, 0, 1); k2 = min(1.05, cai(t, .55, .85))
        for (a, h, x), k in zip(BA, (k1, k2)): H_ = max(.01, 1.25 * h * k); a.scale = (1, 1, H_); a.location.z = .17 + H_ / 2
        amassa(sc, t, .50, .25, .5, 1.15); sc.rotation_euler = (0, R(7 * SEN(t * 13) * (.5 < t < 1.4)), 0); cair(N8, t, 1.10, .06); esconde(gt, k2 <= .2); gt['raiz'].location = (.36, .20, .10 + 1.25 * .80 * k2 - .02 + .015 * SEN(t * 9)); rosto(gt, 0, vai(t, 1.3, 1.45, -.4, 0), pisca(t, (1.4,), vai(t, 1.6, 1.75, .08, .5))); espirra(D, t, 1.05, .3); rabo_g(gt, t)
    return pose


@cena('68', 131.0)
def c68():
    dentro_de_casa(janela=(-.50, 1.94)); prato('pratinho', (-.05, -.78, .04), .30, .04, massa('#FFFDF6', digital=0, brilho=.85), r2=.36, chanfro=.01); sc = sache((.52, -.55, .03), 1.15, (0, 14, -14)); gt = gato((-.05, -.10, .02), 0, palp=.45); gt['raiz'].scale = (1.42,) * 3; bar = bolha('barri', [((0, -.060, .165), (.150, .135, .145))], massa('#FBF3E6'), .010, 8, gt['raiz']); guardanapo(gt['raiz'], (0, -.175, .335)); li = bolha('lingua', [((0, -.150, -.055), (.030, -.180, -.040), .019, .017)], massa('#F0788A', brilho=.6), .005, 4, gt['cabeca'], mao=0); BO = [bola('bolhas', (0, 0, -9), .03, agua_m(), seg=12) for _ in range(5)]; v = vo((.52, .62, .02), -12, (-.3, -.4), (8, 0, 0), 'cintura', 'feliz'); C = Cam((0, (0, -5.0, 1.30), (0, 0, .84), 68, (0, -.3, .7)))
    def pose(t):
        C(t); f = SEN(t * 10); k = 1 + .30 * vai(t, .1, .6, 0, 1); bar.scale = (k * (1 + .03 * f), k * (1 + .03 * f), k * (1 - .03 * f)); a = t * 7; li.location = (.02 * M.cos(a), 0, .010 * SEN(a)); rosto(gt, 0, 0, pisca(t, (.5,), vai(t, .7, .9, .45, .95))); cab(gt, -4, 6 * SEN(t * 5), 0); cab(v, 8 + 3 * f, 0, 0); rosto(v, -.3, -.4, pisca(t, (.8,), .30)); rabo_g(gt, t)
        for i, o in enumerate(BO): u = (t * 1.1 + i / 5) % 1; o.location = (-.05 + .10 * SEN(i * 2.4), -.40, .30 + .10 * SEN(u * 6)); o.hide_render = True
    return pose


@cena('69', 132.66)
def c69():
    cozinha_pia(jan=(0, 1.90)); p, L = pote((-.20, -.30, .02), 8, 1.75); O = onda((0, 0, .100), .10, 3, p); gt = gato((.30, -.12, .02), -34, palp=.95); gt['raiz'].scale = (1.42,) * 3; H = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.6, 1.20), (0, 0, .70), 70, (0, -.2, .6)))
    def pose(t):
        C(t); mexe(O, t, 1.2); f = SEN(t * 6); gt['raiz'].rotation_euler = (0, R(-7 - 2 * f), R(-34)); cab(gt, 12, 18 + 6 * f, -14); rosto(gt, 0, 0, .95 if t < 1.35 else vai(t, 1.35, 1.5, .95, .40)); p.rotation_euler = (0, R(-2.5 * f), R(8)); rabo_g(gt, t); orelhas_g(gt, .3)
        for i, o in enumerate(H): u = (t * .7 + i / 3) % 1; o.location = (-.02 + .05 * SEN(u * 8 + i), -.45, .92 + .60 * u); s = max(.001, SEN(u * M.pi)) * 1.1; o.scale = (s,) * 3
    return pose


@cena('70', 134.72)
def c70():
    """O professor. A turma inteira na carteira."""
    dentro_de_casa(cor_='#FFDFA0'); lo = vazio('lousa', (.10, 1.36, 1.42)); tijolo('lom', (0, .02, 0), (1.62, .06, 1.10), massa('#8A5A3C'), .03, pai=lo); tijolo('loq', (0, -.02, 0), (1.48, .03, .96), massa('#2F6B4F', digital=.3, brilho=.2), .01, pai=lo); GZ = massa('#FFFFFF', digital=0, brilho=.1); R_ = lambda n, pts, r=.016: rolinho(n, [(x, -.045, z) for x, z in pts], r, GZ, lo)
    R_('giz', [(-.02, -.16), (-.02, -.16), (.04, -.30), (.04, -.30), (.50, -.30), (.50, -.30), (.56, -.16), (.56, -.16)]); R_('giz', [(-.10, -.16), (.20, -.155), (.64, -.16)]); R_('giz', [(.50, -.15), (.50, .10), (.48, .26), (.36, .30), (.28, .22), (.28, .14)]); [R_('giz', [(.28, .08 - k * .075), (.28, .05 - k * .075), (.28, .03 - k * .075)], .012) for k in range(3)]; R_('giz', [(-.62, .26), (-.55, .34), (-.42, .34), (-.36, .24), (-.40, .14), (-.50, .13), (-.60, .16), (-.62, .26)], .012); [R_('giz', [(-.60 + s, .30), (-.57 + s, .42), (-.50 + s, .335)], .012) for s in (0, .15)]; R_('giz', [(-.28, .22), (-.14, .22), (-.02, .16)], .012); R_('giz', [(-.08, .22), (-.02, .16), (-.09, .12)], .012)
    gt = gato((-.42, .72, .46), 12, palp=.45); gt['raiz'].scale = (1.12,) * 3; prato('tabl', (-.42, .76, .25), .32, .44, massa('#A9623F'), chanfro=.03); oc = vazio('ocp', (0, -.145, .028), gt['cabeca']); [rolinho('ocr', [(s * .064 + CO(a) * .054, 0, SI(a) * .052) for a in [k * M.tau / 14 for k in range(14)]], .0085, massa('#D8343B', digital=0, brilho=.7), oc, fechado=True) for s in (-1, 1)]; cp_ = vazio('capelo', (0, .02, .150), gt['cabeca'], (-4, 0, 0)); prato('cpb', (0, 0, .0), .10, .06, massa('#26232E'), cp_, chanfro=.01); tijolo('cpt', (0, 0, .045), (.30, .30, .022), massa('#26232E'), .008, (0, 0, 45), cp_); rolinho('cpf', [(0, 0, .06), (.10, -.10, .055), (.115, -.115, -.05)], .007, ouro(), cp_); va = rolinho('vara', [(0, 0, 0), (.25, .10, .14), (.50, .20, .28)], .013, massa('#C98544', digital=0))
    TU = [vo((-.50, -.75, -.58), 180, pose='solto'), juninho((.44, -.68, -.50), 180), caramelo((0, -1.02, -.28), 180)]; TU[2]['raiz'].scale = (.82,) * 3; C = Cam((0, (0, -5.6, 1.62), (0, 0, 1.06), 62, (0, .7, 1.0)))
    def pose(t):
        C(t); f = SEN(t * 9); va.location = (-.32, .60, 1.02 + .02 * f); va.rotation_euler = (0, R(-6 + 7 * f), 0); cab(gt, 0, 0, vai(t, .8, 1.0, 26, -6)); rosto(gt, vai(t, .8, .9, .7, 0), vai(t, .8, .9, .3, -.2), pisca(t, (.85,), .45)); rabo_g(gt, t); s = vai(t, 1.0, 1.15, 0, 1); [cab(q, -6 + (10 * SEN(t * 13)) * s, 0, 4 * SEN(t * 3 + i)) for i, q in enumerate(TU)]
    return pose


@cena('71', 136.88)
def c71():
    dentro_de_casa(janela=(-.45, 1.92), cor_='#CFE0EC', azulejo=(.70, 1.30)); caixa_areia((.0, -.45, .02), 1.25); gt = gato((0, -.38, .14), 0, palp=.5); gt['raiz'].scale = (1.35,) * 3; su = [gota(gt['cabeca'], (s * .15, -.09, .09), .020) for s in (-1, 1)]; v = vo((.40, .62, .02), -10, (-.3, -.5), (12, 0, 0), FRENTE, 'reta'); [setattr(o, 'rotation_euler', (0, 0, 0)) for o in ()]; bt = rolinho('bt', [(-.055, -.232, -.140), (-.02, -.242, -.122), (.02, -.242, -.122), (.055, -.232, -.140)], .0115, massa('#B8344A', digital=0), v['cabeca']); filho(v, 'bocav').hide_render = True; C = Cam((0, (0, -5.0, 1.35), (0, 0, .82), 67, (0, -.3, .7)), (1.60, (0, -3.2, 1.10), (0, -.2, .80), 78, (0, -.5, .8)))
    def pose(t):
        C(t); k = .5 + .5 * SEN(t * 5.5); tr = forca(t, 60, .005) * (k > .5); gt['raiz'].location = (tr, -.38, .14 - .035 * k); gt['raiz'].scale = (1.35 * (1 + .04 * k), 1.35 * (1 + .04 * k), 1.35 * (1 - .07 * k)); cab(gt, 10 * k, 0, 0); rosto(gt, 0, -.2, .60 + .38 * k if t < 1.6 else .30 + .3 * k); orelhas_g(gt, .5 + .4 * k); cab(v, 14, 0, 0); rosto(v, -.3, -.6, pisca(t, (.7, 1.3), .10))
        for i, o in enumerate(su): u = (t * 1.0 + i * .5) % 1; o.location = (0, 0, -.20 * u); o.scale = (min(1, u * 4) if u < .9 else .001,) * 3
    return pose


@cena('72', 139.90)
def c72():
    quintal(roupa=False, cob=False, xf=2.4); v = vo((0, -.10, .02), 62, (0, 0), (0, 0, 0), {1: [(.30, -.20, .62), (.30, -.42, .56), (.26, -.62, .60)], -1: [(-.30, -.20, .62), (-.30, -.42, .56), (-.26, -.62, .60)]}, 'reta'); cx = vazio('transp', (0, -.74, .44), v['raiz']); M1, M2 = massa('#12A5A0', digital=.3, brilho=.6), massa('#F4F7FA', digital=.3, brilho=.6); tijolo('tpb', (0, 0, .07), (.62, .42, .16), M1, .04, pai=cx); tijolo('tpt', (0, 0, .40), (.62, .42, .08), M2, .035, pai=cx); [tijolo('tpp', (sx * .28, sy * .18, .24), (.05, .05, .30), M2, .012, pai=cx) for sx in (-1, 1) for sy in (-1, 1)]; [rolinho('tpg', [(-.22 + k * .11, -.20, .14), (-.22 + k * .11, -.20, .25), (-.22 + k * .11, -.20, .37)], .010, inox(), cx) for k in range(5)]; rolinho('tpa', [(-.12, 0, .43), (0, 0, .53), (.12, 0, .43)], .022, M1, cx); gt = gato((0, .02, .0), 0, palp=.15); gt['raiz'].parent = cx; gt['raiz'].scale = (.52,) * 3; gt['raiz'].location = (0, .02, .11); d = caramelo((-1.0, .25, .02), 90, pose='empe', palp=(.05, .05), boca='triste'); d['raiz'].scale = (.85,) * 3
    pl = vazio('placav', (.80, .85, .02)); rolinho('pvc', [(0, 0, 0), (0, 0, .6), (0, 0, 1.2)], .035, massa('#8A5A3C'), pl); tijolo('pvt', (0, -.04, 1.42), (.62, .06, .52), massa('#FFFFFF'), .03, pai=pl); [tijolo('pvx', (0, -.085, 1.42), (w, .03, h), massa('#D8242F', digital=0), .01, pai=pl, cortes=0) for w, h in ((.34, .11), (.11, .34))]; P = poeira(((0, 0), (0, .1), (0, -.1))); V_ = [tijolo('vel', (0, 0, 0), (.42, .012, .020), massa('#FFFFFF', digital=0), .004, cortes=0, torto=0) for _ in range(6)]; em = area((.8, -1.8, 2.2), (0, 0, .6), .6, 0, '#ff5040'); C = Cam((0, (0, -5.8, 1.35), (0, 0, .92), 60, (0, -.2, .8)))
    def pose(t):
        C(t); f = SEN(t * 17); x = -.72 + .30 * t; v['raiz'].location = (x, -.15, .02 + .06 * abs(f)); v['raiz'].rotation_euler = (R(0), R(9), R(68)); anda_vo(v, t, 17, 44); cab(v, -4, 0, -16); rosto(v, .4, 0, .04); cx.rotation_euler = (R(4 * f), 0, 0); d['raiz'].location = (x - .72, .25, .02 + .05 * abs(M.cos(t * 17))); andar(d, t * 17, 42); em.data.energy = 60 * (int(t * 5) % 2); pl.rotation_euler = (0, 0, 0)
        for i, o in enumerate(V_): u = (t * 2.6 + i / 6) % 1; o.location = (1.0 - 2.4 * u, .62, .34 + .27 * i); 
        for i, (o, x_, y_) in enumerate(P): u = (t * 3 + i / 3) % 1; o.location = (x - .30 - .45 * u, -.30 + y_, .08 + .14 * u); o.scale = (max(.001, SEN(u * M.pi)) * 1.3,) * 3
        rosto(gt, 0, 0, .12)
    return pose


@cena('73', 142.30)
def c73():
    dentro_de_casa(azulejo=(.70, 1.30)); CR_ = ('#F2668B', '#12A5A0', '#F4B92E'); [tijolo('ped', (x, -.42, h / 2), (.58, .56, h), massa(c), .035) for x, h, c in ((-.60, .34, CR_[0]), (0, .52, CR_[1]), (.60, .34, CR_[2]))]; p, L = pote((-.60, -.46, .355), 0, 1.35); mp = vazio('minipia', (0, -.50, .53), esc=1.22); [bolha('mpc', [((x, -.19, .035), (x, -.19, .105), .034, .034)], massa(('#F2668B', '#E8506A')[k % 2]), .006, 3, mp) for k, x in enumerate((-.19, -.127, -.063, 0, .063, .127, .19))]; I = inox(); tijolo('mpb', (0, 0, .07), (.46, .36, .14), massa('#EFE7DA', digital=.4, brilho=.7), .03, pai=mp); prato('mpa', (0, -.01, .142), .14, .012, agua_m(), mp); rolinho('mpt', [(0, .14, .14), (0, .14, .30), (0, .10, .40), (0, .01, .40), (0, -.01, .34)], .030, ouro(), mp); F = fio((0, -.01, .33), (0, -.01, .15), .022, pai=mp); co = vazio('copo', (.60, -.44, .355)); VI = liso('#BFE9F7', .05, coat=1); prato('cv', (0, 0, .15), .10, .30, VI, co, r2=.13, chanfro=.012); prato('cvf', (0, 0, .275), .113, .06, agua_m(), co, r2=.117); rolinho('cvb', [(CO(a) * .127, SI(a) * .127, .30) for a in [k * M.tau / 16 for k in range(16)]], .012, massa('#FFFFFF', digital=0, brilho=.9), co, fechado=True)
    gt = gato((0, .34, .62), 0, palp=.40); gt['raiz'].scale = (1.30,) * 3; IN = letras('?', (0, -.3, 1.90), .50, massa('#D8343B', digital=.3, brilho=.6), FONTE, (84, 0, 0), .05); C = Cam((0, (0, -5.8, 1.45), (0, 0, .94), 62, (0, -.2, .8)))
    def pose(t):
        C(t); corre(F, t); k = cai(t, .05, .35); IN.scale = (max(.001, k),) * 3; IN.rotation_euler = (R(84), R(12 * SEN(t * 5)), 0); p.location.z = .355 + pulo(t, 1.35, .32, .16) + pulo(t, 1.75, .28, .10); x = 0 if t < 1.25 else vai(t, 1.25, 1.35, 0, -.8); rosto(gt, x, -.4 * (t > 1.25), pisca(t, (.5, 1.28), .40)); cab(gt, 6 * (t > 1.25), 0, 22 * x); rabo_g(gt, t)
    return pose


@cena('74', 144.60)
def c74():
    dentro_de_casa(janela=(-.50, 1.94), azulejo=(None, None)); tijolo('mesa', (0, .05, .60), (2.6, .95, .09), massa('#A9623F'), .03); co = vazio('copo', (.20, -.14, .645)); VI = liso('#CDEFFB', .05, coat=1); prato('cv', (0, 0, .20), .150, .40, VI, co, r2=.20, chanfro=.016); prato('cvf', (0, 0, .392), .185, .03, agua_m(), co); rolinho('cvb', [(CO(a) * .198, SI(a) * .198, .40) for a in [k * M.tau / 20 for k in range(20)]], .016, massa('#FFFFFF', digital=0, brilho=.9), co, fechado=True); gt = gato((.20, .34, .62), 0, palp=.45); gt['raiz'].scale = (1.18,) * 3; li = linguinha(gt); v = vo((-.42, .42, -.02), 18, (.7, 0), (0, 0, 0), 'solto', 'reta'); D = respingo(8, (.20, -.16, 1.05), .4, .016, 3, .5); C = Cam((0, (0, -4.7, 1.48), (0, 0, 1.10), 70, (0, 0, 1.0)))
    def pose(t):
        C(t); a = vai(t, .62, .95, 0, 1); gt['cabeca'].location = (0, -.035 - .25 * a, .475 + .0 * a); gt['cabeca'].rotation_euler = (R(36 * a), 0, 0); lambe(li, t, 17, a > .9); espirra(D, t % .36 if a > .9 else -1, 0, .65); rosto(gt, vai(t, 1.2, 1.3, 0, -.9), 0, pisca(t, (.6,), .42)); cab(v, 0, 0, vai(t, .95, 1.15, -34, 14)); rosto(v, vai(t, 1.0, 1.1, -.6, .7), -.1, .42 if t < 1.0 else .04); rabo_g(gt, t); v['raiz'].location.z = -.02 + pulo(t, 1.12, .3, .06)
    return pose


D75 = 146.20
@cena('75', D75)
def c75():
    """"Porque…" = a mesma pia da cena 01, um instante antes: o pote ainda vem caindo do céu. O quadro seguinte ao último deste plano é o primeiro do vídeo."""
    pose = _pia01(); d = round(FIM * FPS) / FPS - round(D75 * FPS) / FPS; return lambda t: pose(t - d)
