"""bv009 "O hamster que fugiu de novo" — uma função por cena, no tempo exato da fala (projetos/bv009_hamster/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do relatorio.py. Farofa = o hamster de gorro listrado."""
from lagartixa import *
from pecas_hamster import *
from pecas_beija import brilhinho, cintila, mala, caixinha
from pecas_relatorio import folhao, risco, sofa, bracinho, bocao_g, luminaria, controle, _circ
from gato_agua import telefone, raios_luz, gira_raios, tique, patinho, rabo_g, orelhas_g
from coelho import so, voa, treme, relogio_parede, cadeira, celular, lascas
from pecas_beija import _some
from pecas_hamster import _dentro
from galinha import mesona
from beija import surge, UP, SEG, CINT, notas
from caramelo import coracao, zzz, sobe_z
from peixe import noite

CENAS, FIM, INTEIRAS = [], 116.25, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c):
    import bpy
    pose = next(x[2] for x in CENAS if x[0] == c)(); bpy.context.scene.cycles.transparent_max_bounces = 24
    return pose


# ---------- jeitos ----------
CINZA_H = '#A9B2C4'
def dia(jan=(-.62, 2.32), **k): return sala(jan, None, False, **k)
def G(loc, vira=0, e=1.2, **k): T = gato(loc, vira, **k); T['raiz'].scale = (e,) * 3; return T
def H(loc, vira=0, e=1.5, **k): return hamster(loc, vira, e=e, **k)
def amigo(loc, vira=0, e=1.5, **k): return hamster(loc, vira, e=e, cor_=CINZA_H, preso=False, **k)
def respira(T, t, v=5, a=.02): s = T['raiz']; b = s.get('e0') or s.scale[0]; s['e0'] = b; s.scale = (b * (1 - a * .5 * SEN(t * v)), b, b * (1 + a * SEN(t * v)))
def corda(x, y, z0, z1, n=6, r=.036, cores=('#FFFDF7', '#F4B92E', '#F2668B', '#7EC8F2')):
    """Teresa de pano amarrado, do alto até embaixo."""
    g = vazio('teresa', (x, y, 0)); h = (z1 - z0) / n
    for k in range(n):
        a, b = z1 - k * h, z1 - (k + 1) * h; m = massa(cores[k % len(cores)], digital=.4, sss=.2); rolinho('tep', [(0, 0, a), (.012 * (-1) ** k, 0, a - h * .3), (.012 * (-1) ** k, 0, a - h * .7), (0, 0, b)], r, m, g, raios=[.55, 1.25, 1.25, .55]); bola('tek', (0, 0, b), (r * 1.25, r * 1.2, r * .95), m, g, seg=16); [bolha('teo', [((0, 0, b), (s * .070, -.012, b - .034), .018, .026)], m, .008, 3, g, mao=0).__setattr__('scale', (1, .6, 1)) for s in (1, -1)]
    return g
def trouxa(pai, loc=(.16, .06, .40), e=1.0, rot=(0, 30, 0)):
    """Trouxinha de fugitivo: cabo e pano de bolinha."""
    g = vazio('trouxa', loc, pai, rot, e); rolinho('trc', [(0, 0, -.22), (0, 0, .05), (0, 0, .30)], .014, massa('#8A5A3C', digital=.3), g); m = massa('#D8343B', digital=.4); bolha('trp', [((0, 0, .36), (.095, .090, .085)), ((-.03, 0, .27), (-.07, 0, .22), .022, .010), ((.03, 0, .27), (.07, 0, .22), .022, .010)], m, .009, 5, g, mao=.004); W_ = massa('#FFFFFF', digital=0); [bola('trb', (.090 * CO(a) * CO(b), -.088 * SI(a) * CO(b) if SI(a) > 0 else -.09 * SI(a) * CO(b), .36 + .083 * SI(b)), (.016, .016, .016), W_, g, seg=10) for a in (.4, 1.2, 2.0, 2.8) for b in (-.4, .35)]; return g
def grades(y, z0, z1, xs, r=.022, m=None): m = m or liso('#B9C4D2', .25, .7); return [rolinho('grd', [(x, y, z0), (x, y, (z0 + z1) / 2), (x, y, z1)], r, m) for x in xs]
def nhec(n=3, tam=.20, txt='NHEC'): return [letras(txt, (0, 0, 0), tam, massa(c, digital=0), FONTE, (86, 0, 0), .025) for c in ('#E0243C', '#F4B92E', '#12A5A0')[:n]]
def solta(L, t, pts, a=.10, passo=.34, d=.75, sobe=.34):
    """Palavras que pulam e somem."""
    for i, o in enumerate(L):
        n = len(L); u = ((t - a - passo * i) % (passo * n)) / d if t > a + passo * i else -1; w = 0 < u < 1; x, y, z = pts[i]; o.location = (x, y, z + sobe * max(0, u)); s = (.5 + .6 * min(1, max(0, u) * 2.4)) * (1 - max(0, u - .8) * 4); o.scale = (max(.001, s if w else 0),) * 3; o.rotation_euler = (R(86), R((-12, 12, -5)[i % 3]), 0); _some(o, not w)
def oculos_h(T, hexa='#E0243C', escuro=False):
    """Óculos no hamster."""
    h = T['cabeca']; m = massa(hexa, digital=0, brilho=.7); [rolinho('ohc', [(s * .072 + CO(a) * .058, -.158 + .010 * abs(CO(a)), .032 + SI(a) * .056) for a in [k * M.tau / 18 for k in range(18)]], .0095, m, h, fechado=True) for s in (1, -1)]; rolinho('ohp', [(-.016, -.160, .036), (0, -.164, .042), (.016, -.160, .036)], .008, m, h)
    if escuro: [bola('ohl', (s * .072, -.158, .032), (.054, .012, .052), massa('#1E1B26', digital=0, brilho=1), h, seg=24) for s in (1, -1)]
def fundo_grade(): dia(None)


# ---------- 0 a 11 s: a fuga e o suspeito ----------
def _fuga01():
    """A fuga: o Farofa descendo pela teresa de pano, de trouxinha; o holofote pega e ele congela olhando para você. Abre e fecha o vídeo."""
    dia(None); ho = prato('holo', (0, 1.455, 1.42), .74, .012, massa('#FFFDEB', digital=0, brilho=.1), rot=(90, 0, 0)); corda(0, -.18, .16, 3.0, 7); h = H((0, -.36, .80), 0, 1.75, palp=.05, boca='reta', maos={s: [(s * .205, -.02, .36), (s * .185, -.01, .52), (s * .035, .075, .665)] for s in (1, -1)}); trouxa(h['raiz'], (.175, .10, .30), .98, (0, 20, 0)); C = Cam((0, (0, -4.8, 1.50), (0, 0, 1.32), 60, (0, -.4, 1.3)))
    lz = area((.6, -3.2, 1.7), (0, -.3, 1.3), .5, 0, '#fff3cf')
    def pose(t):
        C(t); on = .74 <= t < 1.92; q = min(1, max(0, t / .74)); k = t if t < 0 else 0; z = .98 - .20 * q - .40 * k; z -= (vai(t, 1.62, 2.13, 0, 1) ** 2) * 1.35; b = SEN(t * 13); par = .74 <= t < 1.62
        h['raiz'].location = (.012 * b * (not par), -.36, z); h['raiz'].rotation_euler = (0, R((5 * b) if not par else 0), 0); [setattr(o, 'rotation_euler', (R((22 * b * s) if not par else (-30 if s > 0 else 8)), 0, R(s * 8))) for s, o in h['pernas'].items()]
        _some(ho, not on); lz.data.energy = 46 if on else 0; m = 0 if t < .74 else (-.9 if 1.06 < t < 1.30 else (.9 if 1.30 <= t < 1.56 else 0)); rosto(h, (.6 * (1 if int(t * 3) % 2 else -1)) if t < .74 else m, -.3 if t < .74 else 0, .30 if t < .74 else .0); cab(h, 6 if t < .74 else -2, 0, (8 * b) if t < .74 else 0); [setattr(b_, 'rotation_euler', (0, 0, 0)) for b_ in h['bracos'].values()]
    return pose
@cena('01', 0)
def c01(): return _fuga01()


@cena('02', 2.20)
def c02():
    """Terceira vez: um cartaz por fuga, batendo na parede."""
    dia(None); K = [cartaz((x, .92, z), 1.28, (-4, g, 0)) for x, z, g in ((-.40, 1.62, -7), (.40, 1.50, 6), (0, 1.36, -2))]; [setattr(q, 'location', (q.location.x, .95 - .06 * i, q.location.z)) for i, q in enumerate(K)]; L = letras('3 VEZES', (0, -.10, .78), .34, massa('#E0243C', digital=0), FONTE, (88, 0, 0), .035); C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.36), 60, (0, .8, 1.4)))
    T0 = (.02, .34, .66)
    def pose(t):
        C(t)
        for q, a in zip(K, T0): u = min(1, max(0, (t - a) / .12)); q.scale = (1.28 * (1.5 - .5 * u),) * 3; _some(q, t < a)
        surge(L, t, .92, .22)
    return pose


@cena('03', 3.74)
def c03():
    """O suspeito: foto de fichado do Petisco."""
    dia(None, cor_='#DCE6EC'); [(tijolo('lin', (0, 1.40, z), (2.6, .01, .014), massa('#2B2733', digital=0), 0, torto=0, cortes=0), letras('%d' % n, (.66, 1.37, z + .055), .11, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .006)) for z, n in ((.80, 30), (1.12, 40), (1.44, 50), (1.76, 60), (2.08, 70))]; gt = G((0, -.10, .10), 0, 1.95, palp=.50); pl = placa('SUSPEITO', (0, -.62, .66), .175, .98, .30, '#2B2733', '#FFFFFF', (-6, 0, 0)); [bracinho(gt, s, (s * .16, -.20, .22), (s * .20, -.285, .30)) for s in (1, -1)]; fl = tijolo('fl', (0, -2.2, 1.3), (4, .01, 5), emissao('#FFFFFF', 1.0), 0, torto=0, cortes=0); C = Cam((0, (0, -4.8, 1.42), (0, 0, 1.20), 60, (0, -.2, 1.1)))
    F_ = (.30, 1.10)
    def pose(t):
        C(t); fl.hide_render = not any(a <= t < a + .07 for a in F_); d = t >= 1.17; gt['raiz'].rotation_euler = (0, 0, R(62 if d else 0)); _some(pl, d); rabo_g(gt, t, 3); rosto(gt, 0, 0, .50 if not d else .42); cab(gt, 0, 0, 0)
    return pose


@cena('04', 5.74)
def c04():
    """Revistaram: o Juninho sacode o gato de cabeça para baixo e cai de tudo, menos o hamster."""
    dia((-.62, 2.36)); J = juninho((-.52, .16, .02), 62, (.2, .1), (0, 0, 0), {s: [(s * .27, -.22, 1.10), (s * .20, -.44, 1.30), (s * .10, -.62, 1.52)] for s in (1, -1)}, 'reta', .16); gt = G((.22, -.28, 1.98), 0, 1.30, palp=.40); gt['raiz'].rotation_euler = (0, R(180), 0); I_ = [osso((0, 0, 0), 1.3, '#FFF6E4'), patinho((0, 0, 0), 1.2), controle((0, 0, 0), (0, 40, 0), .80), rolo_papel((0, 0, 0), .55), bola('nov', (0, 0, 0), .085, massa('#7A5BD0', digital=.8)), vazio('q')]; I_[2] = I_[2][0] if isinstance(I_[2], tuple) else I_[2]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.18), 60, (0, -.1, 1.1)))
    PX = (.10, .42, .26, -.04, .52)
    def pose(t):
        C(t); s = SEN(t * 26) * (t < 1.12); gt['raiz'].location = (.22, -.28, 1.98 + .05 * s); gt['raiz'].rotation_euler = (0, R(180 + 3 * s), 0); cab(gt, 0, 4 * s, 0); rosto(gt, .3 * s, 0, .40 if t > 1.12 else .20); [setattr(o, 'rotation_euler', (R(3 * s), 0, 0)) for o in J['bracos'].values()]; rosto(J, .3 if t < 1.12 else 0, -.2, pisca(t, (1.4,), .16)); cab(J, 0, 0, 0 if t < 1.12 else -34)
        for i, o in enumerate(I_[:5]): a = .10 + .19 * i; u = t - a; z = max(.12, 1.10 - 5.2 * u * u); b = .10 * abs(SEN((u - .44) * 9)) * M.exp(-(u - .44) * 6) if u > .44 else 0; o.location = (PX[i], -.62 - .06 * (i % 2), z + b); o.rotation_euler = (0, R(min(u, .55) * 260 + 30 * i), R(20 * i)); _some(o, u < 0)
    return pose


def pantufao(loc=(0, 0, 0), e=1.0, vira=0):
    """Pantufa gigante, com a boca aberta para quem olha."""
    g = vazio('pantufao', loc, None, (0, 0, vira), e); m = massa('#F2668B', digital=.6); bolha('pgb', [((.30, 0, .24), (.42, .34, .24)), ((.02, .06, .20), (.38, .30, .18)), ((-.34, .16, .22), (.16, .20, .22))], m, .018, 9, g, mao=.014); tijolo('pgs', (0, .02, .03), (1.34, .66, .07), massa('#FFF6E4', digital=.2), .03, pai=g, torto=0); W_ = massa('#FFFDF7', digital=.9)
    bolha('pgf', [((-.13 + .30 * CO(a), -.12 + .16 * SI(a), .40 + .05 * CO(a * 2) + .03 * SI(a)), .078) for a in [k * M.tau / 16 for k in range(16)]], W_, .016, 5, g, mao=.018); bola('pgi', (-.13, -.10, .385), (.27, .15, .05), massa('#8A2F4A', digital=0), g, seg=28); [bola('pgo', (.52 + .02 * s, -.24, .36 + 0 * s), .05, massa('#FFFFFF', digital=0), g) for s in ()]
    bolha('pgpom', [((.46, -.24, .44), .085)], W_, .012, 4, g, mao=.02); return g
@cena('05', 7.53)
def c05():
    """Dentro da pantufa da vó: o gorro listrado aparecendo na borda."""
    dia((-.60, 2.34)); pantufao((-.06, -.30, .02), 1.12); h = H((-.20, -.34, .20), 0, 1.05, palp=1.0, boca='feliz'); [_some(o, True) for o in h['pernas'].values()]; sm = [semente_g((x, -.86, .05), 1.7, (0, 0, g)) for x, g in ((-.62, 30), (-.44, -40), (.50, 70))]; C = Cam((0, (0, -4.9, 1.30), (0, 0, .94), 60, (0, -.4, .6)), (1.10, (-.10, -3.2, 1.10), (-.14, 0, .78), 60, (-.1, -.5, .6)))
    v = vo((.44, .62, .02), -14, (-.4, -.9), (16, 0, 8), 'cintura', 'reta')
    def pose(t):
        C(t); s = SEN(t * 5); h['raiz'].location.z = .20 + .012 * s; respira(h, t, 5, .03); cab(h, 10, 8, 0); rosto(h, 0, 0, 1.0); rosto(v, -.4, -.9, pisca(t, (.6,), .20))
    return pose


@cena('06', 9.75)
def c06():
    """Dormindo: roncando de boca aberta."""
    dia(None, cor_='#F6B8C8'); pantufao((.12, .10, -.10), 2.1); h = H((-.12, -.42, .36), 0, 1.9, palp=1.0, boca='aberta'); [_some(o, True) for o in h['pernas'].values()]; Z = zzz((0, 0, 0), 3, .22); C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.16), 60, (0, -.5, 1.1)))
    def pose(t): C(t); respira(h, t, 9, .035); cab(h, 6, 10, 0); rosto(h, 0, 0, 1.0); h['bocas']['aberta'].scale = (1, 1, .7 + .5 * max(0, SEN(t * 9))); sobe_z(Z, t + .3, (.34, -.8, 1.60), .9, .6)
    return pose


# ---------- 11 a 24 s: a cela ----------
@cena('07', 10.54)
def c07():
    """A vó investigadora: a lupa e o olhão."""
    dia((-.62, 2.36)); mesona(-.34, .56, 2.0); gg = gaiola((.36, -.34, .575), .46, .36, .42, porta=False, n=7); gg = gg[0] if isinstance(gg, tuple) else gg; h = H((.36, -.34, .625), -18, .58, palp=.2, boca='reta', cheia=.2); v = vo((-.22, .26, .02), 22, (0, 0), (8, 0, 0), {1: [(.30, -.20, .82), (.24, -.42, .96), (.13, -.50, 1.06)], -1: CINT[-1]}, 'reta'); v['raiz'].scale = (1.12,) * 3; lp = vazio('lup', (.0, -.50, 1.195), v['raiz'], (0, 0, -8), 1.45); lupa((0, 0, 0), 1.0, (0, 0, 0), lp); ol = olho('olup', (0, .03, .0), .092, lp, (.3, -.2), iris='#3B2418', pupila=.55); pp = palpebra('plup', (0, .03, 0), (.092, .080, .100), massa(PELE_VO, sss=.2), lp, .25); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.20), 60, (0, -.3, 1.1)))
    def pose(t):
        C(t); k = SEN(t * 4); lp.location.x = .02 + .035 * k; mirar(ol, .5 + .3 * k, -.35); piscar(pp, pisca(t, (.75,), .25)); cab(v, 8, 0, 4 * k); rosto(v, .3 * k, -.2, .36); rosto(h, -.6, .5, pisca(t, (1.1,), .15)); respira(h, t)
    return pose


@cena('08', 12.13)
def c08():
    """Do tamanho de uma caixa de sapato: lado a lado, igualzinha."""
    dia(None); mesona(-.34, .56, 2.1); L_, P_ = .62, .42; gg = gaiola((-.37, -.34, .575), L_, P_, .46, porta=False, n=8); h = H((-.37, -.36, .625), 0, .66, palp=.30, boca='triste', cheia=.1); cx = vazio('sap', (.36, -.34, .575)); tijolo('sab', (0, 0, .13), (L_ + .06, P_ + .06, .26), massa('#C98F5A', digital=.4), .012, pai=cx); tijolo('sat', (0, 0, .29), (L_ + .11, P_ + .11, .09), massa('#E0243C', digital=.3), .014, pai=cx); letras('SAPATO', (0, -(P_ + .06) / 2 - .012, .125), .135, massa('#5A3420', digital=0), FONTE, (90, 0, 0), .008, cx); ig = letras('=', (0, -.50, 1.42), .60, massa('#E0243C', digital=0), FONTE, (88, 0, 0), .04); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.12), 58, (0, -.4, .9)))
    def pose(t):
        C(t); k = cai(t, .42, .34); cx.location.z = .575 + (1 - k) * 1.7; _some(cx, t < .42); surge(ig, t, 1.02, .24); rosto(h, .7 if t > .5 else 0, .1, pisca(t, (.3, 1.5), .28)); respira(h, t)
    return pose


@cena('09', 14.27)
def c09():
    """De noite: roendo a grade como milho."""
    noite((-.62, 2.36)); h = H((0, -.36, .20), 0, 1.95, palp=.30, boca='aberta', maos={s: [(s * .15, -.16, .30), (s * .115, -.225, .36)] for s in (1, -1)}); A = liso('#C6D0DD', .22, .7); grades(-.83, .20, 2.7, (-.66, -.44, -.22, .22, .44, .66), .024, A); b0 = rolinho('gsm', [(-.9, -.84, 1.42), (0, -.84, 1.42), (.9, -.84, 1.42)], .026, A) if 0 else None; q = vazio('gc', (0, -.83, 0)); rolinho('gc1', [(0, 0, 1.06), (.0, 0, 1.9), (0, 0, 2.7)], .024, A, q); rolinho('gc2', [(0, 0, .20), (0, 0, .5), (0, 0, .82)], .024, A, q); rolinho('gc3', [(0, 0, .80), (.012, 0, .94), (0, 0, 1.08)], .015, A, q); P_ = lascas(12, ('#C6D0DD', '#FFFFFF'), .016); L = nhec(3, .22); C = Cam((0, (0, -4.6, 1.42), (0, 0, 1.24), 62, (0, -.7, 1.1)))
    def pose(t):
        C(t); s = SEN(t * 44); h['raiz'].location.z = .20 + .014 * s; cab(h, 4 * s, 0, 5 * SEN(t * 9)); h['bocas']['aberta'].scale = (1.2, 1.1, .5 + .6 * abs(s)); rosto(h, 0, .1, .28); voa(P_, (t * 2.2) % .8, (0, -.95, .92), .75, 1.6); solta(L, t, ((-.24, -1.0, 1.66), (.26, -1.0, 1.58), (-.10, -1.0, 1.72)), .06, .30, .60, .20)
    return pose


@cena('10', 15.78)
def c10():
    """A consulta: o dente-doutor e o paciente de paninho amarrado."""
    dia(None, cor_='#8FD0C6'); h = H((-.32, -.42, .02), 14, 1.72, palp=.40, boca='triste', cheia=.35); cb_ = h['cabeca']; pn = massa('#FFFDF7', digital=.4); rolinho('fxd', [(CO(a) * .205, -.045 - .02 * abs(CO(a)), .010 + SI(a) * .176) for a in [k * M.tau / 28 for k in range(28)]], .021, pn, cb_, fechado=True); [bolha('fxl', [((0, -.045, .190), (s * .085, -.045, .250), .014, .030)], pn, .008, 3, cb_, mao=0) for s in (1, -1)]; _some(h['gorro'], True); D = dentinho((.42, -.10, .30), .62, 1.18, 1.0, cara=True, oculos=True); Q = letras('?', (.40, -.45, 1.86), .42, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .04); lz = [bola('dor', (0, 0, 0), .03, massa('#E0243C', digital=0), seg=10) for _ in ()]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.10), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); D['raiz'].rotation_euler = (0, R(5 * SEN(t * 5)), R(-16)); rosto(D, -.7, -.3, pisca(t, (.9,), .22)); surge(Q, t, 1.02, .24); rosto(h, .6, .3, .42 + .3 * max(0, SEN(t * 3))); cab(h, 0, 6 * SEN(t * 5), 0); respira(h, t)
    return pose


@cena('11', 17.74)
def c11():
    """Mediram: a folha do estudo, um risquinho por mordida."""
    dia(None); F = folhao('ESTUDO', (0, .1, 1.24), 1.06); q1, q2 = vazio('d1', (0, 0, 0), F), vazio('d2', (0, 0, 0), F); risco([(-.48, .14), (-.20, .14), (-.20, .36), (-.48, .36)], q1, .014, '#2D5FA8', True); [risco([(x, .14), (x, .36)], q1, .009, '#2D5FA8') for x in (-.41, -.34, -.27)]; risco([(-.52, -.52), (.02, -.52), (.02, -.14), (-.52, -.14)], q2, .014, '#2D5FA8', True); [risco([(x, -.52), (x, -.14)], q2, .009, '#2D5FA8') for x in (-.43, -.34, -.25, -.16, -.07)]
    R1 = [risco([(-.08 + .052 * k + .03 * (k // 5), .17 + .15 * j), (-.08 + .052 * k + .03 * (k // 5), .28 + .15 * j)], F, .011, '#E0243C') for j in range(2) for k in range(11)]; R2 = [risco([(.14 + .06 * k, -.39), (.14 + .06 * k, -.27)], F, .011, '#E0243C') for k in range(4)]; C = Cam((0, (0, -4.6, 1.30), (0, 0, 1.24), 62, (0, .05, 1.2)))
    def pose(t):
        C(t); _des(q1, t, .0, .30); _des(q2, t, .35, .75); [_some(o, t < .80 + .042 * i) for i, o in enumerate(R1)]; [_some(o, t < .80 + .23 * i) for i, o in enumerate(R2)]
    return pose
def _des(g, t, a, b):
    L = [o for o in g.children_recursive if o.type in ('MESH', 'CURVE')]; n = max(0, min(1, (t - a) / (b - a))) * len(L)
    for i, o in enumerate(L): o.hide_render = i >= n


@cena('12', 19.69)
def c12():
    """Gaiola pequena × grande: um surtando, o outro de boa."""
    dia(None); gaiola((-.42, -.42, .02), .50, .42, .66, porta=False, n=7); a = H((-.42, -.44, .11), 0, .80, palp=.0, boca='aberta'); mt = tijolo('mt', (.0, .3, 1.0), (.03, .6, 2.6), massa('#E0243C', digital=0), .01, torto=0) if 0 else None; gaiola((.40, .26, .02), 1.02, .66, .78, porta=False, n=11); b = amigo((.42, .28, .11), 0, .74, palp=.95, boca='feliz'); L = nhec(3, .19); Z = zzz((0, 0, 0), 2, .14); L2 = letras('MUITO MAIS', (0, -.5, 2.02), .235, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 58, (0, -.3, .8)))
    def pose(t):
        C(t); s = SEN(t * 48); a['raiz'].location = (-.42 + .012 * s, -.44, .11 + .02 * abs(s)); cab(a, 6 * s, 0, 14 * SEN(t * 13)); a['bocas']['aberta'].scale = (1.2, 1, .4 + .8 * abs(s)); rosto(a, .5 * SEN(t * 13), 0, 0); respira(b, t, 4, .02); rosto(b, 0, 0, .95); solta(L, t, ((-.36, -.9, 1.02), (-.22, -.9, 1.14), (-.34, -.9, 1.26)), 0, .24, .5, .26); sobe_z(Z, t, (.52, -.3, 1.10), .4, .5); surge(L2, t, .52, .24)
    return pose


@cena('13', 21.25)
def c13():
    """Um metro por cinquenta: a régua corre pela frente e pelo lado."""
    dia(None); g = vazio('girag', (0, -.20, .02), None, (0, 0, 0)); gg = gaiola((0, 0, 0), 1.24, .62, .52, porta=False, n=13); gg = gg[0] if isinstance(gg, tuple) else gg; gg.parent = g; h = H((.0, -.20, .11), 0, .62, palp=.05, boca='feliz'); v = vo((-.02, .52, .02), 0, (0, -.5), (12, 0, 0), {s: [(s * .36, -.10, .86), (s * .42, -.16, 1.04), (s * .40, -.18, 1.22)] for s in (1, -1)}, 'feliz'); v['raiz'].scale = (1.12,) * 3
    rg = vazio('rg1', (-.62, -.62, .13)); tijolo('rga', (.62, 0, 0), (1.24, .022, .15), massa('#F4B92E', digital=.2), .006, pai=rg, torto=0); [tijolo('rgt', (.0 + 1.24 * k / 20, -.013, .050), (.008, .004, .05 if k % 5 else .08), massa('#2B2733', digital=0), 0, pai=rg, torto=0, cortes=0) for k in range(1, 20)]; L1 = letras('1 METRO', (0, -.30, 2.08), .30, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03); L2 = letras('× 50 CM', (.0, -.30, 1.80), .25, massa('#12A5A0', digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.06), 57, (0, -.3, .8)))
    def pose(t):
        C(t); rg.scale = (max(.02, vai(t, .85, 1.30, .02, 1)), 1, 1); surge(L1, t, 1.12, .22); surge(L2, t, 1.80, .22); u = (t * .9) % 2; x = -.42 + .84 * (u if u < 1 else 2 - u); h['raiz'].location = (x, -.20, .11 + .03 * abs(SEN(t * 16))); h['raiz'].rotation_euler = (0, 0, R(50 if u < 1 else -50)); rosto(h, 0, 0, .05); rosto(v, .5 * (x / .42), -.6, pisca(t, (.6, 2.0), .20)); cab(v, 12, 0, 14 * x)
    return pose


@cena('14', 24.00)
def c14():
    dia(None); L = apelido('O MÍNIMO', 2.10, -.30, .262); gaiola((0, -.10, .02), 1.42, .70, .80, porta=False, n=13); tapete((0, -.12, .14), 0).__class__; h = H((0, -.14, .14), 0, .98, palp=.45, boca='feliz'); oculos_h(h, '#F4B92E', True); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.14), 60, (0, -.2, .8)))
    def pose(t): C(t); cair(L, t, .02, .030); cab(h, -4, 6 * SEN(t * 6), 0); respira(h, t, 6)
    return pose


# ---------- 25 a 39 s: andares e rodinha ----------
@cena('15', 25.07)
def c15():
    """Três andares: a câmera sobe com ele."""
    dia(None); g, Z_ = gaiola_torre((0, -.10, .02), .96, .56, 2.02); h = H((.0, -.18, .13), 0, .60, palp=.05, boca='feliz'); N_ = [letras(str(k + 1), (-.565, -.42, Z_[k] + .30), .28, massa(c, digital=0), FONTE, (88, 0, 0), .03) for k, c in enumerate(('#12A5A0', '#F4B92E', '#E0243C'))]; C = Cam((0, (0, -5.1, 1.35), (0, 0, 1.16), 57, (0, -.2, 1.0)))
    PT = [(0, .20, .14), (.36, .20, .14), (-.02, .20, .14)]; A_ = [(.28, Z_[0] + .03), (-.34, Z_[0] + .03), (-.05, Z_[1] + .04), (.34, Z_[1] + .04), (.05, Z_[2] + .04), (.12, Z_[2] + .04)]; TT = (0, .30, .62, .92, 1.24, 1.60)
    def pose(t):
        C(t); i = max(0, min(4, next((k for k in range(5) if t < TT[k + 1]), 4))); u = min(1, max(0, (t - TT[i]) / (TT[i + 1] - TT[i]))); a, b = A_[i], A_[i + 1]; h['raiz'].location = (a[0] + (b[0] - a[0]) * u, -.24, .02 + a[1] + (b[1] - a[1]) * u + .025 * abs(SEN(t * 22))); h['raiz'].rotation_euler = (0, 0, R(58 if b[0] > a[0] else -58) if t < 1.60 else 0); [surge(o, t, a_, .18, 1.0) for o, a_ in zip(N_, (.75, 1.02, 1.30))]; rosto(h, 0, 0, .05)
    return pose


@cena('16', 26.96)
def c16():
    """Enxerga mal: o exame de vista na beirada."""
    dia(None, cor_='#DDEFF2'); tijolo('qdr', (.36, 1.30, 1.72), (.86, .04, 1.10), massa('#FFFFFF', digital=0), .01, torto=0); [letras(t_, (.36, 1.26, z), s, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .006) for t_, z, s in (('E', 2.02, .42), ('F P', 1.68, .27), ('T O Z', 1.42, .17))]; tijolo('pran', (-.55, -.30, .62), (1.10, .60, .07), massa('#F4B92E', digital=.2), .02); h = H((-.36, -.34, .66), 38, 1.35, palp=.62, boca='reta', pose='pe', maos={1: [(.17, -.13, .34), (.12, -.24, .43)], -1: [(-.12, -.12, .27), (-.05, -.165, .275)]}); oculos_h(h, '#7A5BD0'); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.18), 60, (0, -.3, 1.1)))
    def pose(t): C(t); h['raiz'].location.x = -.40 + .16 * t; [setattr(o, 'rotation_euler', (R(16 * SEN(t * 14) * s), 0, 0)) for s, o in h['pernas'].items()]; cab(h, 6, 0, 4 * SEN(t * 8)); rosto(h, .3, .4, .64 + .14 * SEN(t * 9)); h['bracos'][1].rotation_euler = (R(8 * SEN(t * 10)), 0, 0)
    return pose


@cena('17', 28.27)
def c17():
    """E despenca: passa reto por todos os andares."""
    dia(None); g, Z_ = gaiola_torre((-.28, .30, .02), .90, .56, 2.02); h = H((.44, -.40, 2.2), 0, 1.10, palp=.0, boca='aberta', maos={s: [(s * .20, -.06, .42), (s * .26, -.06, .56)] for s in (1, -1)}); oc = vazio('ocs', (0, 0, 0)); al = bolha('almof', [((.44, -.40, .10), (.40, .32, .10))], massa('#7A5BD0', digital=.7), .018, 6, mao=.012); E_ = [estrela((0, 0, 0), .5) for _ in range(4)]; W_ = [rolinho('ven', [(x, -.30, 0), (x, -.30, .16), (x, -.30, .34)], .009, massa('#FFFFFF', digital=0)) for x in (.18, .70, .30)]; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.14), 57, (.3, -.4, 1.0)))
    def pose(t):
        C(t); u = min(1, t / .46); z = 2.05 - 1.88 * u * u; q = 1; d = t - .46
        if d >= 0: q = 1 - .42 * M.exp(-d * 9) * abs(M.cos(d * 22))
        h['raiz'].location = (.44, -.40, z); h['raiz'].scale = (1.10 * (2 - q), 1.10 * (2 - q), 1.10 * q); al.scale = (1 + .10 * (1 - q), 1, 1 - .5 * (1 - q)); rosto(h, 0, 0, .0 if d < 0 else .5); cab(h, -10 if d < 0 else 6, 0, 0 if d < 0 else 10 * SEN(t * 9)); [setattr(o, 'rotation_euler', (0, 0, 0)) for o in h['bracos'].values()]
        for i, o in enumerate(W_): o.location.z = z + .75 + .10 * i; _some(o, d >= 0)
        for i, o in enumerate(E_): a = t * 6 + i * M.tau / 4; o.location = (.44 + .34 * CO(a), -.44 + .20 * SI(a), .17 + 1.10 * .74); _some(o, d < .05)
    return pose


@cena('18', 29.07)
def c18():
    """Casa térrea: telhadinho, caixa de correio e cerquinha."""
    dia((-.62, 2.36)); L = apelido('TÉRREA', 2.14, -.30, .330); gaiola((0, .0, .02), 1.36, .62, .70, porta=False, n=13); [tijolo('telh', (s * .36, .0, .92), (.84, .80, .06), massa('#E8506A', digital=.4), .02, (0, s * 24, 0)) for s in (1, -1)]; [tijolo('cerc', (x, -.62, .14), (.07, .03, .26), massa('#FFFFFF', digital=.2), .012) for x in [-.72 + .16 * k for k in range(10)]]; tijolo('cerh', (0, -.605, .16), (1.56, .02, .04), massa('#FFFFFF', digital=.2), .008); h = H((.0, -.10, .12), 0, .78, palp=.25, boca='feliz', maos={1: [(.18, -.10, .38), (.20, -.13, .52)], -1: [(-.12, -.12, .27), (-.05, -.165, .275)]}); lata((-.70, -.86, .02), 'espada', '#F4B92E'); C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.10), 59, (0, -.2, .8)))
    def pose(t): C(t); cair(L, t, .30, .032); h['bracos'][1].rotation_euler = (0, R(18 * SEN(t * 14)), 0); rosto(h, 0, .1, pisca(t, (.8,), .22)); respira(h, t)
    return pose


@cena('19', 30.63)
def c19():
    """O Juninho encaixa a rodinha, todo orgulhoso."""
    dia((-.62, 2.36)); gaiola((.20, -.36, .02), 1.10, .56, .50, porta=False, n=11); g, W = rodinha((.34, -.38, .70), .20, .16, 1.0, hexa='#F4B92E', furada=True, vira=60); J = juninho((-.36, .22, .02), 34, (.4, -.6), (12, 0, 0), {s: [(s * .30, -.18, .86), (s * .28, -.38, .80), (s * .16, -.52, .76)] for s in (1, -1)}, 'feliz', .22); h = H((-.06, -.40, .11), 40, .62, palp=.05, boca='feliz'); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.06), 58, (0, -.2, .8)))
    def pose(t):
        C(t); k = vai(t, .30, .95, 0, 1); g.location.z = .74 - .62 * k; [setattr(o, 'rotation_euler', (R(-8 + 14 * k), 0, 0)) for o in J['bracos'].values()]; W.rotation_euler = (0, R(t * 160), 0); cab(J, 12 + 8 * k, 0, 0); rosto(J, .4, -.6, pisca(t, (1.1,), .22)); rosto(h, .4, .8 - 1.0 * k, .05); respira(h, t)
    return pose


@cena('20', 32.27)
def c20():
    """Rodinha pequena: coluna torta, feito banana."""
    dia(None); g, W = rodinha((0, -.10, .10), .54, .30, 1.0, hexa='#F4B92E', furada=True); cu = vazio('dobra', (0, -.16, .30)); h = H((-.02, 0, 0), 90, 1.32, palp=.10, boca='triste', pose='quatro', pai=None); h['raiz'].parent = cu; h['cabeca'].location = (0, -.165, .300); h['cabeca'].rotation_euler = (R(-46), 0, 0); C_ = rolinho('col', [(-.40, -.44, .86), (-.20, -.46, .62), (.04, -.46, .56), (.26, -.46, .66), (.40, -.44, .92)], .024, massa('#E0243C', digital=0, brilho=.6)); PQ = [bola('ver', p, (.034, .02, .034), massa('#FFFFFF', digital=0), seg=12) for p in ((-.38, -.47, .82), (-.20, -.49, .62), (.04, -.49, .56), (.26, -.49, .66), (.39, -.47, .88))]; AI = letras('AI', (.46, -.6, 1.56), .34, massa('#E0243C', digital=0), FONTE, (86, 8, 0), .03); C = Cam((0, (0, -4.6, 1.15), (0, 0, .96), 60, (0, -.2, .8)))
    def pose(t):
        C(t); W.rotation_euler = (0, R(-t * 420), 0); corre_h(h, t, 30, 40); s = SEN(t * 30); cu.location = (0, -.16, .30 + .012 * s); rosto(h, 0, .4, .20 + .3 * max(0, SEN(t * 5))); on = t > .95; [_some(o, not on or int(t * 6) % 2 == 1 and t < 1.3) for o in (C_, *PQ)]; surge(AI, t, 1.30, .2)
    return pose


@cena('21', 34.41)
def c21():
    """Trinta centímetros: a roda grande e a régua do lado."""
    dia(None); g, W = rodinha((.15, -.06, .06), .70, .36, 1.0); h = H((.15, -.20, .20), 90, 1.10, palp=.10, boca='feliz', pose='quatro'); rg = regua((-.70, -.40, .06), 1.46, 10, w=.17); L = letras('30 CM', (.12, -.62, 2.02), .36, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .035); C = Cam((0, (0, -5.0, 1.25), (0, 0, 1.12), 57, (0, -.2, 1.0)))
    def pose(t): C(t); W.rotation_euler = (0, R(-t * 300), 0); corre_h(h, t, 26, 36); h['raiz'].location.z = .185 + .014 * abs(SEN(t * 26)); rosto(h, 0, .1, .10); cab(h, 0, 0, 0); surge(L, t, .96, .24)
    return pose


@cena('22', 36.53)
def c22():
    """Chão fechado × chão de arame: a patinha que passa."""
    dia(None); m2 = massa('#F6E3BE', digital=.3); A = liso('#B9C4D2', .25, .7); tijolo('dv', (0, -.1, 1.2), (.03, .4, 3.0), massa('#FFFFFF', digital=0), .01, torto=0); [rolinho('arm', [(-.78 + .135 * k, -.55, .84), (-.78 + .135 * k, -.2, .84), (-.78 + .135 * k, .3, .84)], .018, A) for k in range(6)]; tijolo('tab', (.42, -.12, .82), (.72, .86, .07), massa('#12A5A0', digital=.3), .015); [tijolo('tb2', (.12 + .12 * k, -.12, .86), (.10, .84, .02), m2, .006) for k in range(6)]
    a = H((-.40, -.20, .82), 40, .98, palp=.0, boca='triste', pose='quatro'); b = H((.42, -.20, .87), -40, .98, palp=.35, boca='feliz', pose='quatro'); X = xis((-.40, -.62, 1.80), .30); ok = certo((.42, -.62, 1.80), 1.55); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.24), 60, (0, -.2, 1.0)))
    def pose(t):
        C(t); k = vai(t, .10, .26, 0, 1); a['raiz'].location = (-.40, -.20, .82 - .15 * k + .01 * SEN(t * 20)); a['raiz'].rotation_euler = (0, R(-9 * k), R(40)); [setattr(o, 'rotation_euler', (0, 0, 0)) for o in a['pernas'].values()]; cab(a, -14 * k, 0, 0); rosto(a, .2, .5, 0); corre_h(b, t, 16, 20); rosto(b, -.2, 0, .35); surge(X, t, .30, .2, .30); surge(ok, t, .62, .2, 1.55)
    return pose


@cena('23', 37.64)
def c23():
    dia(None, cor_='#C9E6EE'); L = apelido('A ACADEMIA', 2.10, -.30, .225); g, W = rodinha((.42, .30, .02), .56, .30); h = H((-.24, -.42, .02), 0, 1.50, palp=.30, boca='feliz', preso=False, maos={s: [(s * .25, -.06, .36), (s * .25, -.09, .60)] for s in (1, -1)}); cb_ = h['cabeca']; rolinho('test', [(CO(a) * .150, .008 + SI(a) * .136, .098 - .012 * SI(a)) for a in [k * M.tau / 28 for k in range(28)]], .020, massa('#E0243C', digital=.2), cb_, fechado=True); ha = vazio('halt', (0, -.09, .625), h['raiz']); rolinho('hab', [(-.42, 0, 0), (0, 0, 0), (.42, 0, 0)], .014, inox(), ha); [prato('hap', (s * x, 0, 0), r, .05, massa('#2B2733', digital=0, brilho=.6), ha, rot=(0, 90, 0)) for s in (1, -1) for x, r in ((.34, .095), (.40, .070))]; C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.12), 60, (0, -.3, 1.0)))
    def pose(t):
        C(t); cair(L, t, .26, .026); s = SEN(t * 9); [setattr(o, 'location', (o.location.x, o.location.y, .315 + .030 * s)) for o in h['bracos'].values()]; ha.location.z = .625 + .030 * s; W.rotation_euler = (0, R(-t * 200), 0); rosto(h, 0, 0, .22 + .30 * max(0, s)); cab(h, 0, 0, 0)
    return pose


@cena('24', 38.99)
def c24():
    """Abre às três da manhã: relógio, letreiro aceso e a rodinha roncando."""
    noite(None); rl, PH, PM, FQ = relogio_parede((-.40, 1.36, 1.98), .92); g, W = rodinha((.16, -.10, .02), .60, .30); h = H((.16, -.24, .13), 90, .92, palp=.0, boca='feliz', pose='quatro'); pl = placa('ABERTO', (.42, 1.30, 1.98), .165, .72, .27, '#241F3A', '#FF5C7A'); brl = area((.42, .6, 1.98), (.42, 1.4, 1.98), .3, 5, '#ff6f8a'); R_ = nhec(3, .20, 'RRRR'); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.22), 59, (0, -.1, .9)))
    [esconde(o) for o in FQ]
    def pose(t): C(t); PH.rotation_euler = (0, R(90), 0); PM.rotation_euler = (0, R(vai(t, 0, .9, -120, 0)), 0); W.rotation_euler = (0, R(-t * 640), 0); corre_h(h, t, 40, 46); h['raiz'].location.z = .125 + .02 * abs(SEN(t * 40)); rosto(h, 0, 0, 0); cab(h, 0, 0, 0); k = int(t * 5) % 6 != 0; brl.data.energy = 6 if k else 0; solta(R_, t, ((-.44, -.8, 1.10), (-.36, -.8, .76), (-.46, -.8, 1.30)), .30, .30, .62, .24)
    return pose


@cena('25', 41.21)
def c25():
    """Dorme de dia: sol na cara e máscara de dormir."""
    dia((.0, 1.96)); pp = papel_picado((0, -.40, .02), (.62, .42), .30, 90, semente=4); h = H((0, -.52, .16), 0, 1.35, palp=1.0, boca='feliz'); cb_ = h['cabeca']; bolha('masc', [((s * .070, -.150, .034), (.062, .020, .048)) for s in (1, -1)] + [((0, -.156, .040), (.030, .016, .026))], massa('#7A5BD0', digital=.3), .008, 4, cb_, mao=.002); rolinho('mscf', [(-.158, -.02, .060), (-.120, -.110, .050), (.120, -.110, .050), (.158, -.02, .060)], .010, massa('#5A3FB0', digital=0), cb_); Z = zzz((0, 0, 0), 3, .19); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.06), 60, (0, -.5, .8)))
    def pose(t): C(t); respira(h, t, 6, .03); cab(h, 8, 6, 0); sobe_z(Z, t + .3, (.34, -.8, 1.22), .8, .6)
    return pose


# ---------- 42 a 58 s: a noite, o algodão e o papel ----------
def deserto(noite_=True):
    """Estepe seca de onde ele veio: duna, lua, estrela."""
    limpar(); PARES.clear(); de_noite(noite_); tijolo('parede', (0, 2.4, 1.9), (7, .2, 5.4), massa('#33428F' if noite_ else '#A5E0F5', digital=.25, escala=.5, mancha=.05, brilho=.3), .02, torto=.004, cortes=6); A_ = '#B99A6A' if noite_ else '#EBCF9A'; tijolo('chao', (0, -.6, -.04), (6.4, 6.0, .08), massa(A_, digital=.8, brilho=.15), .01, torto=.004, cortes=6); [bolha('duna', [((x, 1.7, z), (r, .25, h))], massa(c, digital=.6, brilho=.15), .04, 4, None, mao=.02) for x, z, r, h, c in ((-.9, .05, 1.1, .42, '#8F7A6A' if noite_ else '#E3BE84'), (.9, .0, 1.2, .56, '#7C6A66' if noite_ else '#D9AE70'))]; luz(noite_)
    if noite_:
        bola('lua', (.62, 2.2, 2.45), (.19, .04, .19), emissao('#FFF3C4', .95)); rd = random.Random(5); [bola('est', (rd.uniform(-1.2, 1.2), 2.25, rd.uniform(1.5, 3.1)), .014, emissao('#FFFFFF', 1.2), seg=8) for _ in range(16)]
@cena('26', 42.28)
def c26():
    """Oito quilômetros numa noite: maratonista de deserto."""
    deserto(); h = H((-.05, -.35, .02), 78, 1.55, palp=.12, boca='aberta', pose='quatro'); nu = placa('8', (.0, .0, .0), .16, .20, .20, '#FFFFFF', '#E0243C'); nu.parent = h['raiz']; nu.location = (.150, .10, .19); nu.rotation_euler = (0, 0, R(90)); M_ = [placa('%d KM' % k, (0, 1.10, .62), .19, .52, .26, '#FFF1D6', '#E0243C') for k in (1, 3, 5, 8)]; [rolinho('mst', [(0, .02, -.60), (0, .02, -.10)], .022, massa('#8A5A3C', digital=0), m) for m in M_]; P_ = poeira_h(5); C = Cam((0, (0, -4.8, 1.20), (0, 0, 1.00), 60, (0, -.3, .8)))
    def pose(t):
        C(t); corre_h(h, t, 34, 50); h['raiz'].location = (-.05 + .06 * SEN(t * 3), -.35, .03 + .07 * abs(SEN(t * 17))); h['raiz'].rotation_euler = (R(5 * SEN(t * 34)), 0, R(78)); cab(h, 0, 0, -14); rosto(h, -.1, .1, .12 if t < 2.2 else .30)
        for i, m in enumerate(M_): x = 1.6 - 3.0 * (t - .62 * i) / .95; w = -1.6 < x < 1.6; m.location.x = x if i < 3 else max(.40, x); _some(m, not w)
        solta_po(P_, t, (-.55, -.45, .08))
    return pose
def poeira_h(n=5): return [bolha('pox', [((0, 0, 0), (.09, .06, .07)), ((.07, 0, .02), (.06, .05, .05))], massa('#F3E6D2', digital=.3, sss=.3), .014, 3, None, mao=.004) for _ in range(n)]
def solta_po(P, t, c, v=2.2, anda=-.55):
    for i, o in enumerate(P): u = (t * v + i / len(P)) % 1; o.location = (c[0] + anda * u, c[1] + .05 * (i % 2), c[2] + .10 * u); s = 1.1 * SEN(u * M.pi); o.scale = (max(.001, s),) * 3


def olheira(J, e=1.0): [bola('olh', (s * .058, -.158, -.004), (.040 * e, .010, .018), massa('#7E5A78', digital=0, mancha=0, calombo=0), J['cabeca'], rot=(10, 0, s * 8), seg=18) for s in (1, -1)]
@cena('27', 45.38)
def c27():
    """A gaiola muda de quarto, com ele correndo dentro; o Juninho empurra de olheira."""
    noite(None); placa('QUARTO DO|JUNINHO', (-.30, 1.42, 2.02), .15, .98, .42, '#FFF1D6', '#E0243C'); g = vazio('carr', (0, 0, 0)); gg = gaiola((0, 0, .16), .92, .56, .72, porta=False, n=9); gg = gg[0] if isinstance(gg, tuple) else gg; gg.parent = g; RD = [prato('rod', (x, -.24, .08), .08, .05, massa('#2B2733', digital=0), g, rot=(90, 0, 0)) for x in (-.34, .34)]; r_, W = rodinha((.05, .05, .24), .26, .20, 1.0, g); h = H((.05, -.02, .32), 90, .46, palp=.0, boca='feliz', pose='quatro'); h['raiz'].parent = g; J = juninho((-.62, .10, .02), 78, (.2, 0), (6, 0, 0), {s: [(s * .24, -.20, .92), (s * .20, -.40, .84), (s * .16, -.58, .80)] for s in (1, -1)}, 'triste', .66); olheira(J); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.12), 58, (0, -.1, .9)))
    def pose(t):
        C(t); k = int(t * 6) / 6; x = -.30 + .52 * k; g.location = (x + .42, -.30, 0); J['raiz'].location = (x - .40, -.22, .02 + .015 * (int(t * 6) % 2)); [setattr(q, 'rotation_euler', (R(20 * (1 if (int(t * 6) + (s == 1)) % 2 else -1)), 0, 0)) for s, q in J['pernas'].items()]; W.rotation_euler = (0, R(-t * 500), 0); corre_h(h, t, 36, 46); rosto(h, 0, 0, 0); rosto(J, .1, -.1, .62 + .14 * SEN(t * 5)); [setattr(o, 'rotation_euler', (0, R(t * 260), 0)) for o in ()]
    return pose


@cena('28', 47.68)
def c28():
    """Agradeceu: dormindo em pé, de travesseiro."""
    noite((-.62, 2.36)); J = juninho((0, -.10, -.42), 0, (0, 0), (0, 0, 0), {s: [(s * .27, -.10, .82), (s * .20, -.24, .86), (s * .055, -.27, .98)] for s in (1, -1)}, 'feliz', 1.0); J['raiz'].scale = (1.42,) * 3; tv = bolha('trv', [((0, 0, 0), (.30, .09, .20))], massa('#FFFFFF', digital=.5, sss=.3), .014, 6, J['cabeca'], loc=(.17, .10, -.05), rot=(0, 14, 0), mao=.01); Z = zzz((0, 0, 0), 3, .20); C = Cam((0, (0, -4.6, 1.50), (0, 0, 1.36), 62, (0, -.2, 1.4)))
    def pose(t): C(t); cab(J, 6 + 2 * SEN(t * 5), 13, 0); rosto(J, 0, 0, 1.0); sobe_z(Z, t + .25, (.40, -.7, 1.80), .8, .55); [setattr(o, 'rotation_euler', (R(2 * SEN(t * 5)), 0, 0)) for o in J['bracos'].values()]
    return pose


def nuvem_algodao(loc=(0, 0, 0), e=1.0, pai=None):
    """Caminha de algodão, fofa."""
    g = vazio('algd', loc, pai, esc=e); rd = random.Random(3); bolha('alb', [*[((.30 * CO(a), .20 * SI(a), .12 + .02 * CO(a * 3)), (.115, .105, .11)) for a in [k * M.tau / 11 for k in range(11)]], ((0, 0, .06), (.28, .19, .06))], massa('#FFFFFF', digital=.9, brilho=.1, sss=.3), .016, 5, g, mao=.03); return g
@cena('29', 48.84)
def c29():
    """Com dó: o Juninho entrega a caminha de algodão, com laço."""
    dia((-.62, 2.36)); J = juninho((-.14, .34, .02), 6, (0, -.6), (10, 0, 0), {s: [(s * .31, -.18, .90), (s * .30, -.40, .86), (s * .25, -.56, .86)] for s in (1, -1)}, 'triste', .10); mesona(-.42, .52, 2.0); al = nuvem_algodao((0, -.46, .56), 1.15); la = vazio('lac', (0, -.75, .66)); lz_ = lacinho(la, (0, 0, 0), '#F2668B', 1.5); h = H((.52, -.60, .54), -30, .80, palp=.05, boca='feliz'); H_ = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.9, 1.50), (0, 0, 1.20), 59, (0, -.3, 1.0)))
    def pose(t):
        C(t); k = cai(t, .35, .40); al.location.z = .56 + (1 - k) * .62; la.location.z = .66 + (1 - k) * .62; [setattr(o, 'rotation_euler', (R(-34 * (1 - k)), 0, 0)) for o in J['bracos'].values()]; j = vai(t, 1.30, 1.72, 0, 1); h['raiz'].location = (.54 - .52 * j, -.62 + .10 * j, .54 + .14 * j + .42 * 4 * j * (1 - j) * .6); h['raiz'].rotation_euler = (0, 0, R(-34 * (1 - j))); rosto(h, 0, 0, .05 if t < 1.8 else .95); rosto(J, .1, -.6, pisca(t, (1.0, 2.2), .10)); cab(J, 10, 0, 5 * SEN(t * 4))
        for i, o in enumerate(H_): u = ((t - 1.7) * .9 + i / 3) % 1; o.location = (-.16 + .16 * i, -.8, 1.22 + .42 * u); s = 1.1 * SEN(u * M.pi) * (t > 1.7); o.scale = (max(.001, s),) * 3
    return pose


@cena('30', 51.50)
def c30():
    """TIRA!: a cara da vó tomando a tela."""
    dia(None, cor_='#F6A08F'); v = vo((0, -.20, -.86), 0, (0, 0), (0, 0, 0), 'alto', 'aberta'); v['raiz'].scale = (1.92,) * 3; L = letras('TIRA!', (0, -1.10, .70), .46, massa('#FFFFFF', digital=0), FONTE, (86, 0, 0), .04); C = Cam((0, (0, -4.6, 1.40), (0, 0, 1.30), 60, (0, -.6, 1.3)))
    def pose(t): C(t); s = SEN(t * 50); v['raiz'].location.x = .012 * s; cab(v, -4, 3 * s, 0); rosto(v, 0, 0, .0); surge(L, t, .02, .16)
    return pose


@cena('31', 51.99)
def c31():
    """Enrola na perninha: pulando num pé só."""
    dia(None); nuvem_algodao((.46, -.10, .02), 1.0); h = H((-.16, -.42, .02), 10, 1.80, palp=.0, boca='triste', maos={s: [(s * .20, -.06, .40), (s * .27, -.07, .50)] for s in (1, -1)}); AL = massa('#FFFFFF', digital=.8, brilho=.1); q = h['pernas'][1]; [rolinho('alp', [(CO(a) * .060, -.035 + SI(a) * .055, -.004 + .017 * k + .010 * CO(a)) for a in [j * M.tau / 12 for j in range(12)]], .014, AL, q, fechado=True) for k in range(4)]; fi = rolinho('alf', [(.02, -.42, .10), (.16, -.36, .16), (.30, -.24, .10), (.42, -.14, .14)], .018, AL); C = Cam((0, (0, -4.7, 1.25), (0, 0, 1.02), 60, (0, -.4, .9)))
    def pose(t): C(t); u = (t / .34) % 1; z = .20 * 4 * u * (1 - u); h['raiz'].location.z = .02 + z; h['raiz'].rotation_euler = (0, R(-8), R(10)); q.rotation_euler = (R(-38 - 14 * SEN(t * 18)), R(-14), 0); cab(h, 16, 0, 8); rosto(h, .2, -.6, 0); [setattr(o, 'rotation_euler', (0, R(16 * SEN(t * 22 + s)), 0)) for s, o in h['bracos'].items()]
    return pose


@cena('32', 53.06)
def c32():
    """Entope: barrigão e o desentupidor de pia."""
    dia(None, cor_='#CFE8F2'); h = H((0, -.10, .02), 0, 1.85, palp=.34, boca='triste', maos={s: [(s * .19, -.08, .26), (s * .245, -.05, .16)] for s in (1, -1)}); bg = bola('brg', (0, -.080, .205), (.165, .150, .155), feltro(BRANCO_H), h['raiz']); D = vazio('des', (0, -.62, .42), None, (0, 0, 0)); bolha('dsc', [((0, 0, 0), (0, -.10, 0), .125, .055), ((0, .02, 0), (.150, .030, .150))], massa('#D8343B', digital=0, brilho=.7), .010, 5, D, mao=0); rolinho('dsp', [(0, -.10, 0), (.10, -.34, .06), (.26, -.66, .14)], .026, massa('#C98544', digital=.2), D); L = letras('ENTOPE', (0, -.60, 2.02), .34, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .035); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.12), 60, (0, -.3, 1.0)))
    def pose(t): C(t); k = vai(t, 0, .5, 0, 1); s = SEN(t * 17) * (t > .55); bg.scale = (.165 * (.8 + .30 * k + .06 * s), .150 * (.8 + .5 * k - .10 * s), .155 * (.8 + .28 * k + .05 * s)); D.location.y = -.66 - .06 * s - (1 - vai(t, .30, .55, 0, 1)) * 1.2; _some(D, t < .30); surge(L, t, 1.03, .20); cab(h, 0, 0, 5 * s); rosto(h, 0, .3 - .5 * (t > .5), .30 + .10 * s)
    return pose


@cena('33', 54.64)
def c33():
    """Papel higiênico sem cheiro: ele equilibrado no rolo."""
    dia((-.62, 2.36)); q = vazio('rlx', (.02, -.36, .34)); rl = rolo_papel((0, 0, 0), 2.5, (0, 0, 90), q, ponta=0); rl.rotation_euler = (0, 0, R(90)); fita('cauda', [(.02, -.36, .035), (-.40, -.36, .040), (-.9, -.40, .035), (-1.6, -.44, .035)], .58, .014, massa('#FFFDF7', digital=.5, sss=.3)); h = H((.02, -.36, .66), 40, 1.20, palp=.10, boca='feliz', maos={s: [(s * .22, -.05, .36), (s * .30, -.05, .42)] for s in (1, -1)}); pl = placa('SEM CHEIRO', (.0, -.72, 1.94), .20, 1.06, .32, '#FFFFFF', '#12A5A0'); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.16), 59, (0, -.4, 1.0)))
    def pose(t): C(t); q.rotation_euler = (0, R(t * 200), 0); s = SEN(t * 15); h['raiz'].rotation_euler = (0, R(5 * SEN(t * 7)), R(40)); [setattr(o, 'rotation_euler', (R(26 * s * k), 0, 0)) for k, o in h['pernas'].items()]; [setattr(o, 'rotation_euler', (0, R(14 * SEN(t * 9) * 1), 0)) for o in h['bracos'].values()]; rosto(h, .1, -.2, pisca(t, (.8,), .10)); surge(pl, t, .96, .22)
    return pose


@cena('34', 56.25)
def c34():
    """Picado: chuva de papel e mergulho."""
    dia(None); pp = papel_picado((0, -.30, .02), (.74, .42), .42, 130, semente=6); h = H((0, -.36, 1.6), 0, 1.30, palp=.0, boca='aberta', maos={s: [(s * .20, -.06, .42), (s * .26, -.06, .56)] for s in (1, -1)}); rd = random.Random(8); F_ = [fita('chv', [(-.05, 0, 0), (0, -.012, .014), (.05, 0, 0)], .040, .008, massa('#FFFDF7', digital=.3, sss=.3)) for _ in range(26)]; PX = [(rd.uniform(-.75, .75), rd.uniform(-.8, .1), rd.random(), rd.uniform(0, 6)) for _ in F_]; C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.08), 59, (0, -.3, .9)))
    def pose(t):
        C(t); u = min(1, t / .55); a = R(180 * u); z = 1.9 - 1.35 * u * u; d = t - .55; h['raiz'].location = (0, -.36, z + .9 * u if d < 0 else 1.32 - .16 * min(1, d * 3)); h['raiz'].rotation_euler = (0, a, 0); s = SEN(t * 26) * (d > 0); [setattr(o, 'rotation_euler', (R(30 * s * k), 0, 0)) for k, o in h['pernas'].items()]; h['raiz'].rotation_euler = (0, a + R(5 * s), 0); pp.scale = (1, 1, 1 + .16 * SEN(min(1, max(0, d) / .3) * M.pi))
        for o, (x, y, f, g) in zip(F_, PX): v = (t * .62 + f) % 1; o.location = (x + .07 * SEN(v * 9 + g), y, 2.7 - 2.35 * v); o.rotation_euler = (R(60 * SEN(v * 8 + g)), R(50 * CO(v * 7 + g)), g)
    return pose


@cena('35', 57.82)
def c35():
    dia((.0, 1.90), cor_='#F3D9E6'); L = apelido('CAMA|DE HOTEL', 2.02, -.60, .270); g = vazio('leito', (0, -.36, .02)); tijolo('lea', (0, .34, .52), (1.30, .08, .95), massa('#A9623F', digital=.4), .06, pai=g); tijolo('leb', (0, -.02, .16), (1.26, .72, .26), massa('#C98544', digital=.3), .03, pai=g); papel_picado((0, .02, .28), (.60, .34), .20, 80, g, semente=5); h = H((0, -.36, .34), 0, 1.02, palp=1.0, boca='feliz'); bolha('cobh', [((0, -.18, .22), (.44, .24, .18)), ((0, -.36, .10), (.46, .10, .16))], massa('#7A5BD0', digital=.7), .018, 7, g, loc=(0, .02, .10), mao=.012); si = vazio('sineta', (.60, -.70, .02)); prato('sib', (0, 0, .03), .10, .04, massa('#2B2733', digital=0), si); bolha('sic', [((0, 0, .06), (.085, .085, .075))], ouro(), .007, 4, si, mao=0); bola('sip', (0, 0, .145), .018, ouro(), si, seg=12); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.16), 60, (0, -.4, .9)))
    def pose(t): C(t); cair(L, t, .50, .024); respira(h, t, 5, .02); cab(h, 6, 4 * SEN(t * 5), 0); rosto(h, 0, 0, 1.0 if t > .3 else .4)
    return pose


# ---------- 59 a 69 s: o amigo ----------
@cena('36', 59.27)
def c36():
    """Um amigo de laço no pescoço."""
    dia((-.62, 2.36)); a = H((-.40, -.42, .02), 32, 1.42, palp=.20, boca='feliz'); b = amigo((1.3, -.42, .02), -32, 1.42, palp=.10, boca='feliz'); lacinho(b['raiz'], (0, -.17, .36), '#E0243C', 1.15); E_ = [brilhinho((x, -.9, z), .12) for x, z in ((.30, 1.50), (.70, 1.36))]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.04), 60, (0, -.4, .9)))
    def pose(t): C(t); k = min(5, int(t * 9)); b['raiz'].location = (1.25 - .16 * k, -.42, .02 + .05 * (k % 2) * (k < 5)); rosto(a, .5, 0, pisca(t, (.9,), .20)); rosto(b, -.5, 0, .10); respira(a, t); cintila(E_, t, 1.8, .13 if t > .6 else .001); cab(a, 0, 0, 0); cab(b, 0, 6 * SEN(t * 7), 0)
    return pose


def ringue(y=0, z=.30):
    tijolo('rlo', (0, y, z / 2), (1.72, 1.1, z), massa('#2D5FA8', digital=.3), .03); tijolo('rln', (0, y, z + .01), (1.66, 1.04, .03), massa('#FFF6E4', digital=.4), .01); [prato('rps', (s * .80, y + d, z + .38), .035, .76, massa('#E0243C', digital=0), chanfro=.01) for s in (1, -1) for d in (.46,)]; [rolinho('rco', [(-.80, y + .46, z + h), (0, y + .47, z + h - .015), (.80, y + .46, z + h)], .017, massa(c, digital=0)) for h, c in ((.24, '#FFFFFF'), (.46, '#E0243C'), (.68, '#2D7FC1'))]
@cena('37', 60.66)
def c37():
    """Dois minutos depois: ringue, máscara e sino."""
    dia(None, cor_='#C9B9F0'); ringue(-.10, .34); a = H((-.36, -.26, .36), 34, 1.15, palp=.38, boca='aberta', preso=False, mascara='#E0243C', maos={s: [(s * .21, -.10, .36), (s * .14, -.22, .46)] for s in (1, -1)}); b = amigo((.36, -.26, .36), -34, 1.15, palp=.38, boca='aberta', mascara='#12A5A0', maos={s: [(s * .21, -.10, .36), (s * .14, -.22, .46)] for s in (1, -1)}); L = apelido('LUTA LIVRE', 2.12, -.40, .275); rl = placa('2 MIN', (0, 1.30, 1.70), .24, .66, .36, '#2B2733', '#FF5C7A'); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.16), 59, (0, -.3, 1.0)))
    def pose(t):
        C(t); cair(L, t, 1.20, .022); s = SEN(t * 14); k = vai(t, .75, .95, 0, 1); d = .10 * k * abs(SEN((t - .95) * 11)) if t > .95 else 0
        for T, q in ((a, -1), (b, 1)): T['raiz'].location = (q * (.40 - .12 * k + d), -.26, .36 + .04 * abs(SEN(t * 12 + q))); T['raiz'].rotation_euler = (0, R(q * -5 * k + 3 * s), R(-34 * q)); rosto(T, -.5 * q, 0, .36); [setattr(o, 'rotation_euler', (R(18 * SEN(t * 16 + e * 2)), 0, 0)) for e, o in T['bracos'].items()]; T['bocas']['aberta'].scale = (1.3, 1, .9 + .4 * s)
    return pose


@cena('38', 62.80)
def c38():
    """Mora sozinho: portão com placa e ele de perna para cima."""
    dia((-.62, 2.36)); gaiola((0, .10, .02), 1.40, .70, 1.0, porta=False, n=13); sf = sofa((0, .02, .12), .62, '#E8506A', 1.35, False); h = H((0, -.12, .36), 0, .80, palp=.45, boca='feliz', maos={s: [(s * .20, .0, .40), (s * .13, .04, .52)] for s in (1, -1)}); [setattr(q, 'rotation_euler', (R(-34), 0, 0)) for q in h['pernas'].values()]; pl = placa('SÓ 1|MORADOR', (.30, -.46, 1.46), .20, .86, .52, '#FFF1D6', '#E0243C', (0, 6, 0), prego=True); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.08), 59, (0, -.1, .8)))
    def pose(t): C(t); surge(pl, t, .75, .26); h['pernas'][1].rotation_euler = (R(-40 + 14 * SEN(t * 9)), 0, 0); respira(h, t, 5); rosto(h, 0, 0, pisca(t, (1.2,), .45)); cab(h, -6, 0, 5 * SEN(t * 4.5))
    return pose


@cena('39', 64.78)
def c39():
    """Não é solidão: chuva na janela e violino triste."""
    noite((0, 1.86)); h = H((-.04, -.42, .02), 0, 1.62, palp=.45, boca='triste', maos={1: [(.20, -.14, .34), (.10, -.27, .40)], -1: [(-.20, -.14, .34), (-.20, -.26, .44)]}); vl = vazio('viol', (-.13, -.235, .425), h['raiz'], (0, 58, 10), .92); bolha('vlb', [((0, 0, -.075), (.070, .022, .070)), ((0, 0, .045), (.055, .020, .055)), ((0, 0, -.01), (.044, .020, .050))], massa('#B5562A', digital=0, brilho=.7), .007, 4, vl, mao=0); rolinho('vlc', [(0, -.012, .08), (0, -.012, .16), (0, -.008, .26)], .011, massa('#4A2A1C', digital=0), vl); ar = vazio('arco', (.05, -.31, .43), h['raiz'], (0, -30, 0), 1.0); rolinho('arc', [(-.20, 0, 0), (0, 0, .012), (.20, 0, 0)], .007, massa('#4A2A1C', digital=0), ar); CH = [rolinho('chu', [(0, 0, 0), (.01, 0, .09)], .008, vidro('#BFE6FF', .5, .7)) for _ in range(26)]; rd = random.Random(2); PX = [(rd.uniform(-.40, .40), rd.random()) for _ in CH]; N_ = notas(2); C = Cam((0, (0, -4.7, 1.30), (0, 0, 1.10), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); s = SEN(t * 8); ar.location.x = .05 + .06 * s; h['bracos'][1].rotation_euler = (0, R(8 * s), 0); cab(h, 4, -14, 4 * s); rosto(h, 0, -.3, .52)
        for o, (x, f) in zip(CH, PX): u = (t * 1.6 + f) % 1; o.location = (x, 1.40, 2.32 - .92 * u)
        for i, o in enumerate(N_): u = (t * .9 + i / 2) % 1; o.location = (-.52 - .10 * i, -.7, 1.30 + .45 * u); o.scale = (max(.001, .8 * SEN(u * M.pi)),) * 3
    return pose


@cena('40', 65.70)
def c40():
    """É sossego: rede, óculos escuros e canudinho."""
    dia(None, cor_='#A5E0F5'); [rolinho('pal', [(s * .78, .1, .02), (s * .80, .1, .8), (s * .74, .1, 1.5)], .055, massa('#8A5A3C', digital=.6), None, raios=[1.2, 1, .8]) for s in (1, -1)]; [folha((s * .74 + .16 * CO(a), .05, 1.52 + .12 * SI(a)), math.degrees(a), 2.4) for s in (1, -1) for a in (.3, 1.2, 2.0, 2.8)]; rd_ = vazio('rede', (0, -.10, 1.10)); fita('red', [(-.76, 0, .10), (-.40, 0, -.38), (0, 0, -.52), (.40, 0, -.38), (.76, 0, .10)], .52, .016, massa('#F2668B', digital=.6), rd_); [rolinho('rdl', [(-.76, y, .11), (-.40, y, -.365), (0, y, -.505), (.40, y, -.365), (.76, y, .11)], .013, massa('#FFFFFF', digital=0), rd_) for y in (-.20, .20)]; h = hamster((0, -.14, -.50), 0, e=1.12, palp=.5, boca='feliz', maos={s: [(s * .20, .0, .40), (s * .13, .04, .52)] for s in (1, -1)}); h['raiz'].parent = rd_; oculos_h(h, '#2B2733', True); [setattr(q, 'rotation_euler', (R(-50), 0, 0)) for q in h['pernas'].values()]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.05), 60, (0, -.2, 1.0)))
    def pose(t): C(t); rd_.rotation_euler = (R(4 * SEN(t * 4)), R(5 * SEN(t * 4)), 0); cab(h, -6, 0, 0); h['raiz'].scale = (1.12, 1.12, 1.12 * (1 + .02 * SEN(t * 6)))
    return pose
def folha(loc, giro=0, e=1.0):
    from pecas_beija import folha as f; return f(loc, giro, e, None, '#3FA45A')


@cena('41', 66.65)
def c41():
    """Casa grande, academia, cama: três vistos."""
    dia((-.62, 2.40)); gaiola((0, .0, .02), 1.50, .72, 1.06, porta=False, n=14); r_, W = rodinha((-.36, -.02, .12), .27, .20); caminha_h((.40, -.10, .12), .86); papel_picado((.42, -.10, .22), (.17, .12), .09, 26); h = H((.02, -.20, .12), 0, .70, palp=.30, boca='feliz'); V_ = [certo((x, -.62, z), 1.35) for x, z in ((0, 1.52), (-.40, .98), (.44, .82))]; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.04), 57, (0, -.2, .8)))
    def pose(t): C(t); [surge(o, t, a, .22, 1.35) for o, a in zip(V_, (.30, 1.02, 1.95))]; W.rotation_euler = (0, R(-t * 90), 0); rosto(h, 0 if t < .85 else (-.8 if t < 1.7 else .8), .4 if t < .85 else 0, .28); respira(h, t, 5); cab(h, 0, 0, 0 if t < .85 else (-20 if t < 1.7 else 20))
    return pose


def _leito(vazio_=False):
    dia((-.60, 2.36)); mesona(-.40, .50, 2.0, '#FFF6E4'); c = caminha_h((.0, -.44, .53), 2.05); return c
@cena('42', 69.16)
def c42():
    """E de manhã: o Juninho traz café na cama; tem um volume debaixo da coberta."""
    _leito(); bola_ = bolha('cob', [((.08, -.44, .84), (.42, .28, .17)), ((.34, -.44, .80), (.20, .28, .12))], massa('#7A5BD0', digital=.7), .018, 7, mao=.012); gorro_preso(None, (-.33, -.46, .97), 1.55, (0, -30, 0)); J = juninho((.18, .30, .02), -6, (-.2, -.5), (8, 0, 0), {s: [(s * .31, -.18, 1.00), (s * .30, -.38, 1.08), (s * .22, -.50, 1.14)] for s in (1, -1)}, 'feliz', .20); bd = vazio('band', (0, -.52, 1.16), J['raiz']); tijolo('bdt', (0, 0, 0), (.52, .34, .035), massa('#C98544', digital=.3), .012, pai=bd, torto=0); [semente_g((x, y, .035), 2.2, (0, 0, 40 * i), bd) for i, (x, y) in enumerate(((-.12, -.06), (-.05, .04), (.02, -.08)))]; caneca(bd, (.14, 0, .02), (0, 0, 0), .8); C = Cam((0, (0, -4.9, 1.55), (0, 0, 1.24), 60, (0, -.4, 1.0)))
    def pose(t): C(t); J['raiz'].location.z = .02 + .03 * abs(SEN(t * 9)); cab(J, 8, 6 * SEN(t * 6), 0); rosto(J, -.3, -.5, .20)
    return pose


@cena('43', 70.03)
def c43():
    """Vazia: era uma laranja de rosto desenhado."""
    dia(None); g = caminha_h((.0, -.30, .30), 3.0); q = vazio('fake', (-.10, -.62, 1.06)); bola('frt', (0, 0, 0), (.36, .34, .34), massa('#F28A1C', digital=1.0), q); [bola('fro', (s * .13, -.315, .06), (.040, .016, .050), massa('#2B2733', digital=0), q, seg=14) for s in (1, -1)]; rolinho('frb', [(-.14, -.305, -.08), (0, -.335, -.13), (.14, -.305, -.08)], .014, massa('#2B2733', digital=0), q); [rolinho('frg', [(s * .19, -.29, -.02 + d), (s * .33, -.24, -.02 + d * 2.2)], .007, massa('#2B2733', digital=0), q) for s in (1, -1) for d in (-.03, .03)]; gorro_preso(q, (0, .02, .26), 2.3, (-8, 0, 8)); C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.24), 60, (0, -.7, 1.1)))
    def pose(t): C(t); q.rotation_euler = (0, R(10 * SEN(t * 16) * M.exp(-t * 3)), 0)
    return pose


# ---------- 71 a 87 s: a trilha e o motivo ----------
@cena('44', 70.74)
def c44():
    """A trilha de sementes: vó de lupa, Biscoito de nariz no chão."""
    dia((-.60, 2.36)); [semente_g((-.95 + .17 * k, -.86 + .06 * SEN(k * 1.7), .05), 1.9, (0, 0, 60 * k)) for k in range(12)]; v = vo((-.40, .22, .02), 58, (.2, -.5), (18, 0, 0), {1: [(.32, -.18, .74), (.26, -.38, .72), (.14, -.54, .74)], -1: [(-.38, .02, .66), (-.38, -.02, .52), (-.24, -.10, .50)]}, 'reta'); lp = lupa((.10, -.60, .86), 1.35, (0, 0, 0), v['raiz']); d = caramelo((.42, -.36, .02), 74, pose='empe', palp=(.30, .30), boca='reta'); d['cabeca'].location = (0, -.36, .50); C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 57, (0, -.2, .8)))
    def pose(t):
        C(t); k = int(t * 5); v['raiz'].location = (-.72 + .060 * k, .22, .02 + .02 * (k % 2)); anda_vo_(v, k); d['raiz'].location = (.16 + .050 * k, -.36, .02); [setattr(q, 'rotation_euler', (R(18 * (1 if (k + (s == 1) + (p == 't')) % 2 else -1)), 0, 0)) for (s, p), q in d['pernas'].items()] if isinstance(d.get('pernas'), dict) else None; d['cabeca'].rotation_euler = (R(38 + 5 * SEN(t * 24)), 0, R(6 * SEN(t * 7))); rosto(v, .1, -.8, .22); cab(v, 20, 0, 0)
    return pose
def anda_vo_(v, k): [setattr(q, 'rotation_euler', (R(18 * (1 if (k + (s == 1)) % 2 else -1)), 0, 0)) for s, q in v['pernas'].items()]


@cena('45', 72.55)
def c45():
    """O vaso da samambaia tremendo sozinho."""
    dia((-.62, 2.36)); g, L = samambaia((.0, -.20, .02), 1.75, n=13); T_ = lascas(14, ('#6B4530', '#8A5A3C'), .026); [semente_g((-.95 + .16 * k, -.80 + .03 * k, .05), 1.8, (0, 0, 60 * k)) for k in range(5)]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.08), 59, (0, -.3, 1.0)))
    def pose(t): C(t); on = (t % .62) < .40; s = SEN(t * 42) * on; g.location.x = .014 * s; [setattr(q, 'rotation_euler', (0, R(4 * SEN(t * 38 + i) * on), q.rotation_euler[2])) for i, q in enumerate(L)]; voa(T_, (t % .62), (0, -.42, .78), .9, 1.7)
    return pose


@cena('46', 74.08)
def c46():
    """Só o bumbum: a vó, o Juninho e ele enterrado até a metade."""
    dia(None); g, L = samambaia((.0, .22, -.52), 2.6, n=13, semente=5, cavada=True); h = H((.0, -.36, .95), 180, 1.75, pose='quatro', preso=False); h['raiz'].rotation_euler = (R(-62), 0, 0); T_ = lascas(12, ('#6B4530', '#8A5A3C'), .030); C = Cam((0, (0, -4.6, 1.55), (0, 0, 1.24), 60, (0, -.5, 1.1)))
    def pose(t): C(t); s = SEN(t * 13); h['raiz'].rotation_euler = (R(-58), R(7 * s), 0); h['raiz'].location = (.03 * s, -.10, .74); [setattr(o, 'rotation_euler', (R(30 * SEN(t * 26) * k), 0, 0)) for k, o in h['pernas'].items()]; voa(T_, (t * 1.8) % .8, (0, -.30, .98), 1.0, 1.9)
    return pose


def solo(regiao, tunel, salas, r=.075, x0=-1.05, x1=1.05, z0=-.1, z1=2.2, hexa='#8A5A3C', fundo='#4A2E20', y=-.12, passo=.115, tr=.13, semente=4, voxel=.024):
    """Terra cortada ao meio, com túnel e quarto por dentro."""
    rd = random.Random(semente); P_ = []
    for a in range(int((x1 - x0) / passo) + 1):
        for b in range(int((z1 - z0) / passo) + 1):
            x, z = x0 + a * passo + rd.uniform(-.02, .02), z0 + b * passo + rd.uniform(-.02, .02)
            if regiao(x, z) and not _dentro(x, z, .045, tunel, salas, tr): P_.append(((x, y, z), (rd.uniform(.078, .092), .12, rd.uniform(.074, .088))))
    o = bolha('solo', P_, massa(hexa, digital=1.2, escala=.8), voxel, 5, None, mao=.016); return o
@cena('47', 75.83)
def c47():
    """Cavando: o vaso cortado ao meio, ele de lanterninha na testa."""
    dia(None); tn = [((-.02, 1.70), (-.02, 1.20)), ((-.02, 1.20), (.22, .86))]; sl = dict(a=(.20, .84, .30, .27)); lat = lambda z: .56 + .16 * z; tijolo('vfu', (0, .16, .80), (1.10, .10, 1.45), massa('#4A2E20', digital=1.0), .02); solo(lambda x, z: .16 < z < 1.60 and abs(x) < lat(z) - .06, tn, sl, z0=.1, z1=1.65); m = massa('#E07B45'); rolinho('vsp', [(-lat(1.62), -.12, 1.62), (-lat(.9), -.12, .9), (-lat(.14), -.12, .14), (-.40, -.12, .07), (.40, -.12, .07), (lat(.14), -.12, .14), (lat(.9), -.12, .9), (lat(1.62), -.12, 1.62)], .060, m); [rolinho('vsr', [(s * .74, -.12, 1.66), (s * .84, -.12, 1.66), (s * .90, -.12, 1.66)], .085, m) for s in (1, -1)]; g, L = samambaia((.0, .30, 1.0), 1.7, n=11, semente=7); [_some(o, True) for o in g.children if o.name.startswith('vs')]; h = H((.16, -.16, .60), 62, 1.02, palp=.18, boca='reta', pose='quatro'); lt = bola('lnt', (0, -.15, .115), (.030, .018, .030), emissao('#FFF3C4', 2.0), h['cabeca'], seg=16); T_ = lascas(16, ('#8A5A3C', '#6B4530'), .028); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.06), 60, (0, -.3, .9)))
    def pose(t): C(t); cava_h(h, t, 34, 44); cab(h, 10 + 5 * SEN(t * 17), 0, 0); rosto(h, .2, -.3, .18); h['raiz'].location.x = .15 + .015 * SEN(t * 17); voa(T_, (t * 2.3) % .7, (.40, -.26, .66), .8, 1.7)
    return pose


@cena('48', 76.98)
def c48():
    """Nunca quis ir embora: a seta da rua recebe um não com a cabeça."""
    dia((-.60, 2.36)); ps = vazio('poste', (.40, -.05, 0)); rolinho('psp', [(0, .03, .02), (0, .03, .9), (0, .03, 1.75)], .030, massa('#8A5A3C', digital=.4), ps); s1 = vazio('seta', (0, 0, 1.52), ps); tijolo('ps1', (.02, 0, 0), (.62, .05, .30), massa('#FFF1D6', digital=.3), .02, pai=s1); bolha('ps2', [((.33, 0, 0), (.48, 0, 0), .15, .02)], massa('#FFF1D6', digital=.3), .010, 3, s1, mao=0).scale = (1, .17, 1); letras('RUA', (.02, -.032, 0), .22, massa('#2D5FA8', digital=0), FONTE, (90, 0, 0), .010, s1); h = H((-.26, -.44, .02), 0, 1.62, palp=.30, boca='reta', maos={1: [(.17, -.12, .30), (.02, -.185, .30)], -1: [(-.17, -.12, .27), (-.02, -.19, .265)]}); ml = mala((.44, -.62, .02), 1.7); X = xis((.42, -.42, 1.52), .36); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.14), 59, (0, -.3, 1.0)))
    def pose(t): C(t); k = SEN(t * 12) * (.35 < t < 1.55); cab(h, 0, 0, 26 * k); rosto(h, 0, 0, .34); surge(X, t, 1.05, .22, .36); respira(h, t, 5)
    return pose


@cena('49', 78.93)
def c49():
    """Ele queria ir pra baixo."""
    dia(None); L = apelido('PRA BAIXO', 2.12, -.30, .310); st = vazio('setab', (.46, -.40, 1.10)); m = massa('#E0243C', digital=.2, brilho=.6); tijolo('stc', (0, 0, .28), (.20, .10, .52), m, .03, pai=st, torto=0); bolha('stp', [((0, 0, .02), (0, 0, -.22), .27, .02)], m, .012, 4, st, mao=0).scale = (1, .30, 1); h = H((-.24, -.44, .02), 0, 1.55, palp=.05, boca='feliz', maos={s: [(s * .20, -.12, .28), (s * .15, -.20, .16)] for s in (1, -1)}); cp = capacete(h['cabeca'], (0, .0, .070), (-6, 0, 0), 1.02); _some(h['gorro'], True); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.14), 60, (0, -.4, 1.0)))
    def pose(t): C(t); cair(L, t, .66, .028); st.location.z = 1.02 + .12 * abs(SEN(t * 8)); [setattr(o, 'rotation_euler', (R(14 * SEN(t * 16)), 0, 0)) for o in h['bracos'].values()]; rosto(h, .1, -.5 if t < .7 else 0, .05); cab(h, 12 if t < .7 else 0, 0, 0)
    return pose


@cena('50', 80.28)
def c50():
    """Meio metro para baixo: ele desce como elevador, com a régua do lado."""
    limpar(); PARES.clear(); de_noite(False); tijolo('parede', (0, 2.4, 1.9), (7, .2, 5.4), massa('#A5E0F5', digital=.25, escala=.5, mancha=.05, brilho=.3), .02, torto=.004, cortes=6); luz(False); nuvem(-.62, 2.2, 2.60, .6); tijolo('fund', (0, .20, .60), (3.2, .10, 2.60), massa('#5A3826', digital=1.0), .02); tn = [((.12, 2.1), (.12, .62)), ((.12, .62), (.06, .46))]; sl = dict(q=(.04, .42, .42, .25)); solo(lambda x, z: z < 1.92, tn, sl, z0=-.25, z1=2.0, hexa='#B07A4E'); [bolha('capi', [((x, -.12, 1.98), (.13, .10, .045))], massa('#E3BE84', digital=.8), .02, 4, None, mao=.02) for x in [-1.0 + .2 * k for k in range(11)] if abs(x - .12) > .16]; rg = regua((-.60, -.34, .42), 1.52, 10, w=.18); L = letras('50 CM', (-.36, -.50, .82), .24, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03); h = H((.12, -.16, 1.9), 0, .60, palp=.05, boca='feliz', maos={s: [(s * .15, -.06, .40), (s * .13, -.06, .52)] for s in (1, -1)}); papel_picado((.04, -.16, .22), (.30, .14), .10, 40, cores=('#E9C98A', '#D9AE60', '#F0DBA0')); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.12), 57, (0, -.2, 1.0)))
    def pose(t): C(t); u = vai(t, .55, 2.05, 0, 1); z = 1.86 - 1.56 * u; h['raiz'].location = (.12 - .06 * max(0, u - .8) * 5, -.16, z + .02 * abs(SEN(t * 18)) * (u < 1)); rosto(h, 0, -.5 if u < 1 else 0, .05); surge(L, t, 1.72, .24); cab(h, 8 if u < 1 else 0, 0, 0)
    return pose


def _estudo(fase):
    """Os dois aquários do estudo: pouca forração × muita."""
    dia(None, cor_='#DDEFF2'); Q = []
    for s, nv in ((-1, .10), (1, .62)):
        q = terreno((s * .40, -.20, .30), .70, .44, 1.0, nivel=nv, toca=False, luzes=False, semente=5 + s, hexa='#7A5BD0' if s > 0 else '#E0243C'); Q.append(q)
    grades(-.45, .42, 1.30, (-.70, -.60, -.50, -.40, -.30, -.20, -.10), .010); tijolo('ban', (0, -.20, .14), (1.7, .62, .26), massa('#FFFFFF', digital=.2), .02); L1, L2 = letras('POUCA', (-.40, -.52, 1.55), .22, massa('#E0243C', digital=0), FONTE, (88, 0, 0), .025), letras('MUITA', (.40, -.52, 1.55), .22, massa('#7A5BD0', digital=0), FONTE, (88, 0, 0), .025); return Q, L1, L2
@cena('51', 83.50)
def c51():
    Q, L1, L2 = _estudo(0); a = H((-.40, -.26, .42), 0, .78, palp=.42, boca='triste'); b = amigo((.40, -.24, .94), 0, .70, palp=.10, boca='feliz'); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.10), 57, (0, -.3, .9)))
    def pose(t): C(t); surge(L1, t, 1.30, .2); surge(L2, t, 1.62, .2); k = vai(t, .95, 1.75, 0, 1); b['raiz'].location.z = .92 - .36 * k; b['raiz'].rotation_euler = (0, 0, R(14 * SEN(t * 24) * (k > 0) * (k < 1))); rosto(b, 0, -.5, .10); rosto(a, .8, .3, .40); cab(a, 0, 0, 18); respira(a, t)
    return pose
@cena('52', 85.69)
def c52():
    Q, L1, L2 = _estudo(1); a = H((-.40, -.24, .42), 0, .92, palp=.0, boca='aberta'); L = nhec(3, .17); b = amigo((.40, -.24, .52), 0, .70, palp=1.0, boca='feliz'); Z = zzz((0, 0, 0), 2, .13); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.10), 57, (0, -.3, .9)))
    def pose(t): C(t); s = SEN(t * 48); a['raiz'].location = (-.40 + .012 * s, -.25, .42 + .02 * abs(s)); cab(a, 5 * s, 0, 14 * SEN(t * 12)); a['bocas']['aberta'].scale = (1.2, 1, .4 + .8 * abs(s)); rosto(a, .5 * SEN(t * 12), 0, 0); rosto(b, 0, 0, 1.0); respira(b, t, 4); solta(L, t, ((-.52, -.8, 1.10), (-.28, -.8, 1.00), (-.44, -.8, 1.22)), 0, .22, .48, .22); sobe_z(Z, t, (.56, -.5, 1.02), .4, .4)
    return pose


# ---------- 87 a 94 s: o terreno ----------
def aq_vazio(loc=(0, 0, 0), L=1.34, P=.50, H_=.66, pai=None):
    g = vazio('aqv', loc, pai); moldura(g, L, P, H_, '#2C6FB8'); tijolo('aqvf', (0, 0, .012), (L - .02, P - .02, .03), massa('#D9F2F8', digital=0), .006, pai=g, torto=0, cortes=0); [lamina('aqvv', (0, y, H_ / 2), (L - .03, .004, H_ - .03), vidro('#E4F8FF', .05, .95), g) for y in (-P / 2, P / 2)]; [lamina('aqvb', (x, -P / 2 - .012, H_ * .55), (w, .003, H_ * .5), vidro('#FFFFFF', .30, 1), g, (0, 24, 0)) for x, w in ((.42, .05), (.50, .018))]; return g
@cena('53', 87.29)
def c53():
    """A vó traz o aquário velho na cabeça, com pato dentro."""
    dia((-.60, 2.30)); v = vo((-1.0, .02, .02), 26, (0, 0), (0, 0, 0), {s: [(s * .40, -.02, .90), (s * .46, -.02, 1.14), (s * .42, -.02, 1.30)] for s in (1, -1)}, 'feliz'); v['raiz'].scale = (1.04,) * 3; q = aq_vazio((0, 0, 1.38), 1.36, .50, .62, v['raiz']); patinho((.30, 0, .035), 1.6, q); P_ = poeira_h(4); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.18), 57, (0, -.1, 1.1)))
    def pose(t):
        C(t); k = min(8, int(t * 5.4)); v['raiz'].location = (-.92 + .115 * k, .02, .02 + .025 * (k % 2)); v['raiz'].rotation_euler = (0, R(2.4 * (1 if k % 2 else -1)), R(26 * (1 - k / 8))); anda_vo_(v, k) if k < 8 else [setattr(o, 'rotation_euler', (0, 0, 0)) for o in v['pernas'].values()]; rosto(v, .2, .2, pisca(t, (.8, 1.9), .20)); solta_po(P_, t, (-.70 + .115 * k, -.3, .06), 1.6, -.30)
    return pose


@cena('54', 89.75)
def c54():
    """Encheu de papel picado: o nível subindo."""
    dia((-.62, 2.42)); A = terreno((0, -.34, .02), 1.42, .50, .98, .64, toca=False); nv = vazio('nivel', (0, -.34, .02)); [setattr(o, 'parent', nv) for o in list(A['raiz'].children) if o.name[:4] in ('tepa', 'tefi', 'teft', 'tefu')]; J = juninho((0, .30, .02), 0, (0, -.5), (12, 0, 0), {s: [(s * .34, -.14, 1.12), (s * .36, -.34, 1.34), (s * .30, -.46, 1.52)] for s in (1, -1)}, 'feliz', .15); rd = random.Random(8); F_ = [fita('chv', [(-.05, 0, 0), (0, -.012, .014), (.05, 0, 0)], .040, .008, massa('#FFFDF7', digital=.3, sss=.3)) for _ in range(30)]; PX = [(rd.uniform(-.60, .60), rd.uniform(-.52, -.20), rd.random(), rd.uniform(0, 6)) for _ in F_]; C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.10), 57, (0, -.4, .8)))
    def pose(t):
        C(t); k = vai(t, .05, 1.35, .06, 1); nv.scale = (1, 1, k); [setattr(o, 'rotation_euler', (R(9 * SEN(t * 14)), 0, 0)) for o in J['bracos'].values()]; rosto(J, 0, -.5, pisca(t, (.7,), .15))
        for o, (x, y, f, g) in zip(F_, PX): v = (t * 1.15 + f) % 1; zb = .05 + .62 * k; o.location = (x + .05 * SEN(v * 9 + g), y, 1.85 - (1.85 - zb) * v); o.rotation_euler = (R(60 * SEN(v * 8 + g)), R(50 * CO(v * 7 + g)), g); o.hide_render = t > 1.40
    return pose


def mao_palmo(loc=(0, 0, 0), h=.50, e=1.0):
    """A mão da vó aberta, medindo um palmo de pé (do dedão ao mindinho)."""
    g = vazio('palmo', loc, None, (0, 0, 0), e); m = massa(PELE_VO, sss=.2); U = massa('#D8202E', digital=0, brilho=.8); D_ = [((.02, 0, -.10), (-.05, -.01, -.20), (-.02, -.02, -h / 2 + .01)), ((-.10, 0, -.04), (-.22, -.01, -.07), (-.30, -.02, -.08)), ((-.11, 0, .03), (-.24, -.01, .05), (-.33, -.02, .07)), ((-.10, 0, .09), (-.21, -.01, .15), (-.28, -.02, .19)), ((-.03, 0, .12), (-.09, -.01, .20), (-.10, -.02, h / 2 - .01))]; bolha('mpa', [((0, 0, 0), (.125, .060, .130)), ((.04, 0, 0), (.34, .02, .02), .085, .075), ((.34, .02, .02), (.90, .04, .06), .075, .080)], m, .012, 6, g, mao=.004); [rolinho('mpd', d, .036, m, g, raios=[1.15, 1, .85]) for d in D_]; [bola('mpu', (d[2][0] - .012, d[2][1] - .020, d[2][2]), (.022, .012, .022), U, g, seg=14) for d in D_]; return g
@cena('55', 91.39)
def c55():
    """Mais de um palmo: a mão da vó medindo no vidro."""
    dia(None); terreno((-.12, -.10, .30), 1.30, .50, 1.10, .80, toca=False); mp = mao_palmo((.24, -.56, .62), .56, 1.0); L = letras('+ DE 1 PALMO', (0, -.70, 1.72), .225, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03); [rolinho('mrk', [(-.62, -.40, z), (-.10, -.41, z), (.10, -.41, z)], .010, massa('#E0243C', digital=0)) for z in (.34, .90)]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.08), 58, (0, -.4, .8)))
    def pose(t): C(t); mp.location.x = .24 + (1 - vai(t, .05, .35, 0, 1)) * 1.1; mp.scale = (1, 1, 1 + .03 * SEN(t * 9) * (t < .7)); surge(L, t, .42, .24)
    return pose


@cena('56', 92.98)
def c56():
    dia((-.62, 2.42)); L = apelido('O TERRENO', 2.12, -.30, .300); terreno((0, -.30, .02), 1.44, .50, .96, .66, toca=False); h = H((-.14, -.32, .70), 0, .92, palp=.15, boca='feliz', maos={1: [(.18, -.10, .38), (.20, -.12, .48)], -1: [(-.12, -.12, .27), (-.05, -.165, .275)]}); bd = vazio('bandeira', (.10, -.42, .68)); rolinho('bnh', [(0, 0, 0), (0, 0, .35), (0, 0, .72)], .014, massa('#8A5A3C', digital=0), bd); fb = fita('bnp', [(.012, 0, .60), (.14, -.03, .585), (.28, .02, .60), (.40, -.01, .59)], .24, .012, massa('#E0243C', digital=.3), bd, rot=(0, 0, 0)); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.12), 58, (0, -.3, .9)))
    def pose(t): C(t); cair(L, t, .24, .028); bd.rotation_euler = (0, R(5 * SEN(t * 9)), 0); respira(h, t, 6); rosto(h, 0, .2, pisca(t, (.6,), .15)); cab(h, -6, 0, 0)
    return pose


# ---------- 94 a 106 s: cadê o Farofa? ----------
@cena('57', 94.13)
def c57():
    """Cadê o Farofa? O terreno lisinho e o Juninho coçando a cabeça."""
    dia((-.62, 2.40)); terreno((0, -.42, .02), 1.44, .50, .90, .64, toca=False, semente=9); J = juninho((.08, .20, .02), 0, (0, -.8), (16, 0, 0), {1: [(.36, -.06, 1.10), (.36, -.10, 1.34), (.20, -.10, 1.46)], -1: [(-.30, -.12, .86), (-.30, -.30, .92), (-.26, -.42, .98)]}, 'triste', .10); Q = letras('?', (-.46, -.40, 1.78), .46, massa('#E0243C', digital=0), FONTE, (86, -8, 0), .04); gr = gorro_preso(None, (.34, -.50, .67), .95, (0, 16, 0)); C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.12), 57, (0, -.2, 1.0)))
    def pose(t): C(t); J['bracos'][1].rotation_euler = (0, R(5 * SEN(t * 18)), 0); surge(Q, t, .92, .24); rosto(J, -.7 if t % .8 < .4 else .7, -.7, .08); cab(J, 16, 0, -10 if t % .8 < .4 else 10)
    return pose


@cena('58', 95.98)
def c58():
    """Já ia gritar: enche o peito e a mão da vó tapa a boca."""
    dia(None, cor_='#F9D7A0'); J = juninho((0, -.10, -1.08), 0, (0, 0), (0, 0, 0), None, 'reta', .0); J['raiz'].scale = (1.85,) * 3; [_some(o, True) for o in J['bocas'].values()]; bc = bola('bja', (0, -.176, -.120), (.050, .024, .052), massa('#5A1420', digital=0), J['cabeca'], seg=22); BC = [bola('bjb', (s * .100, -.105, -.080), (.060, .055, .060), massa('#DDA27C', sss=.2), J['cabeca'], seg=22) for s in (1, -1)]; b = braco_vo((-1.2, -.60, 1.10), (0, 90, -90)); b.scale = (1.75,) * 3; C = Cam((0, (0, -4.6, 1.45), (0, 0, 1.30), 60, (0, -.4, 1.3)))
    def pose(t): C(t); k = vai(t, 0, .80, 0, 1); q = vai(t, .88, 1.02, 0, 1); cab(J, -12 * k + 8 * q, 0, 0); bc.scale = (.050 * (.5 + .7 * k), .024, .052 * (.3 + 1.0 * k)); [setattr(o, 'scale', (.060 * (.8 + .5 * q), .055, .060 * (.8 + .5 * q))) for o in BC]; b.location = (-1.35 + 1.32 * q, -.62, 1.12); rosto(J, -.6 * q, .5 * k * (1 - q), .0); J['raiz'].location.z = -1.08 + .05 * k
    return pose


@cena('59', 97.46)
def c59():
    """Olhou pelo vidro: a cara dele colada, vista de dentro da toca."""
    dia(None, cor_='#FFE9B8'); J = juninho((0, .30, -1.62), 0, (0, -.1), (0, 0, 0), None, 'reta', .0); J['raiz'].scale = (2.15,) * 3; [bolha('mtd', [((s * .34, -.60, 1.12 - .12), (.070, .035, .070)), *[((s * (.34 - .02 * i), -.61, 1.12 + .0 + .02 * i), (s * (.36 + .05 * (i - 1.5)), -.61, 1.30 + .02 * i), .022, .020) for i in range(4)]], massa('#DDA27C', sss=.2), .010, 4, None, loc=(s * .30, 0, -.30), mao=0) for s in (1, -1)]; rd = random.Random(4); bolha('moldp', [((.86 * CO(a) * rd.uniform(.96, 1.06), -1.25, 1.22 + 1.22 * SI(a) * rd.uniform(.96, 1.06)), (.24, .10, .26)) for a in [k * M.tau / 24 for k in range(24)]], massa('#FFF8EA', digital=1.1, sss=.3), .030, 5, None, mao=.03); lamina('vd', (0, -.80, 1.2), (2.4, .004, 3.2), vidro('#E4F8FF', .03, .96)); [lamina('vdb', (x, -.82, 1.5), (w, .003, 1.2), vidro('#FFFFFF', .22, 1), None, (0, 24, 0)) for x, w in ((.38, .10), (.54, .03))]; C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.20), 60, (0, -.1, 1.2)))
    def pose(t): C(t); rosto(J, -.7 if t < .55 else .7, -.3 if t < .55 else -.6, pisca(t, (.5,), 0)); cab(J, 0, 0, -5 if t < .55 else 5); J['raiz'].location.z = -1.62 + .015 * SEN(t * 5)
    return pose


ET = 1.62
def _toca():
    """O corte da toca, de perto: corredor, quarto e despensa com plaquinha."""
    dia(None); A = terreno((0, -.10, .10), 1.50, .50, 1.10, .74, e=ET, luzes=False); g = A['raiz']; caminha_h((-.30, -.17, .222), .44, g); [semente_g((.30 + .042 * (k % 5) - .085, -.19 + .02 * (k % 2), .135 + .026 * (k // 5)), .95, (0, 0, 50 * k), g) for k in range(14)]; pl = lambda x, z, w, t_: placa(t_, (x, -.262, z), .062, w, .092, '#FFF1D6', '#E0243C', pai=g); P_ = [pl(.30, .66, .42, 'CORREDOR'), pl(-.50, .475, .34, 'QUARTO'), pl(.44, .375, .42, 'DESPENSA')]; return A, g, P_
@cena('60', 98.73)
def c60():
    A, g, P_ = _toca(); h = H((.02, -.17, .60), 0, .30, palp=.05, boca='feliz'); h['raiz'].parent = g; C = Cam((0, (0, -4.4, 1.35), (.02, 0, 1.12), 64, (0, -.5, 1.1)))
    def pose(t): C(t); u = vai(t, .05, .95, 0, 1); h['raiz'].location = (.02, -.17, .72 - .28 * u + .010 * abs(SEN(t * 22))); h['raiz'].rotation_euler = (0, 0, R(10 * SEN(t * 11))); rosto(h, 0, -.4, .05); surge(P_[0], t, .20, .2); _some(P_[1], True); _some(P_[2], True)
    return pose
@cena('61', 99.69)
def c61():
    A, g, P_ = _toca(); h = H((.10, -.17, .20), -60, .30, palp=.05, boca='feliz', pose='quatro'); h['raiz'].parent = g; C = Cam((0, (-.40, -3.6, .95), (-.46, 0, .72), 66, (-.4, -.5, .6)), (.58, (.44, -3.6, .75), (.46, 0, .55), 66, (.4, -.5, .5)))
    def pose(t):
        C(t); _some(P_[0], True); surge(P_[1], t, .02, .2); surge(P_[2], t, .66, .2); a = t < .58; u = t / .58 if a else (t - .58) / .8; h['raiz'].location = ((-.02 - .10 * u, -.17, .295 - .04 * u) if a else (.10 + .06 * u, -.17, .175)); h['raiz'].rotation_euler = (0, 0, R(-62 if a else 62)); corre_h(h, t, 30, 30); rosto(h, 0, 0, .05)
    return pose


@cena('62', 101.04)
def c62():
    """No meio, de bochecha cheia."""
    A, g, P_ = _toca(); [_some(p, True) for p in P_]; h = H((.0, -.195, .275), 0, .46, palp=.10, boca='reta'); h['raiz'].parent = g; C = Cam((0, (0, -3.9, 1.05), (0, 0, .84), 64, (0, -.5, .8)))
    def pose(t): C(t); k = vai(t, .85, 1.30, .15, 1.45); enche(h, k + .05 * SEN(t * 18)); rosto(h, 0, 0, pisca(t, (.5, 1.6), .08)); cab(h, 0, 4 * SEN(t * 9) * (t > .9), 0); respira(h, t, 6)
    return pose


@cena('63', 103.15)
def c63():
    """Metade do peso em comida: as sementes entrando e a bochecha crescendo."""
    dia(None, cor_='#BFE6F2'); L = apelido('METADE|DO PESO', 2.06, -.30, .270); h = H((0, -.30, .02), 0, 1.72, palp=.05, boca='aberta'); SM = [semente_g((0, 0, 0), 2.6) for _ in range(12)]; C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.12), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); cair(L, t, .92, .024); k = vai(t, .10, 1.80, .1, 1.95); enche(h, k); fim = t > 2.0; h['bocas']['aberta'].scale = (1.1, 1, .8 + .5 * SEN(t * 22)) if not fim else (.001,) * 3; rosto(h, 0, 0 if not fim else 0, .05 if not fim else .42)
        for i, o in enumerate(SM): u = (t - .02 - .15 * i) / .36; w = 0 < u < 1; s = -1 if i % 2 else 1; o.location = (s * .95 * (1 - u), -.90 + .10 * u, .62 + .90 * u * (2 - u) * .28 + .34 * SEN(min(1, max(0, u)) * M.pi)); o.rotation_euler = (R(70), R(u * 400), 0); _some(o, not w)
    return pose


@cena('64', 105.86)
def c64():
    """A plateia: a vó puxa a cadeira, o resto já está de pipoca."""
    dia((-.62, 2.42)); cadeira((0, .10, .02), (0, 0, 0), '#2D7FC1', 1.0); v = vo((0, -.04, .10), 0, (0, -.3), (4, 0, 0), {s: [(s * .34, -.14, .66), (s * .30, -.32, .60), (s * .12, -.40, .60)] for s in (1, -1)}, 'feliz'); [setattr(q, 'rotation_euler', (R(-72), 0, 0)) for q in v['pernas'].values()]; pc = vazio('pipo', (0, -.44, .60), v['raiz']); prato('ppc', (0, 0, .07), .10, .16, massa('#E0243C', digital=.2), pc, r2=.13); [bola('ppp', (.085 * CO(a) * q, .085 * SI(a) * q, .165 + .03 * (1 - q)), .036, massa('#FFFBEF', digital=.8), pc, seg=12) for a, q in [(k * M.tau / 7, 1) for k in range(7)] + [(0, 0)]]; J = juninho((-.60, .30, .02), 12, (.2, -.3), (4, 0, 0), None, 'feliz', .10); gt = G((.52, .02, .02), -12, 1.25, palp=.25); d = caramelo((-.46, -.62, .02), 14, pose='sentado', palp=(.30, .30), boca='feliz'); d['raiz'].scale = (.66,) * 3; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 57, (0, -.1, 1.0)))
    lz = area((0, -2.4, .6), (0, 0, 1.0), 1.0, 20, '#CFEFFF')
    def pose(t): C(t); k = vai(t, .15, .55, 0, 1); v['raiz'].location = (0, -.04, .02 + .30 * (1 - k)); [setattr(q, 'rotation_euler', (R(-72 * k), 0, 0)) for q in v['pernas'].values()]; [rosto(T, x + .2 * SEN(t * 5), -.3, None if T is d else pisca(t, (a,), .10)) for T, x, a in ((v, 0, .9), (J, .3, .6), (gt, -.3, 1.1))]; rabo_g(gt, t, 5); lz.data.energy = 20 + 8 * SEN(t * 21)
    return pose


@cena('65', 107.27)
def c65():
    """Melhor que a novela: o aquário de antena, cortina, e o galã de rosa na boca."""
    dia(None, cor_='#C98FB8'); terreno((0, -.10, .30), 1.36, .50, 1.12, .52, toca=False, luzes=True); tijolo('ban', (0, -.10, .14), (1.6, .62, .28), massa('#8A5A3C', digital=.4), .03); [rolinho('ant', [(s * .06, -.1, 1.46), (s * .22, -.1, 1.72), (s * .36, -.1, 1.96)], .011, inox()) for s in (1, -1)]; [bola('anb', (s * .36, -.1, 1.97), .028, massa('#E0243C', digital=0), seg=12) for s in (1, -1)]; [bolha('crt', [((s * (.62 - .10 * k), -.42, .32), (s * (.62 - .115 * k), -.42, 1.40), .062, .050) for k in range(3)], massa('#C9242F', digital=.4), .014, 5, None, mao=.006) for s in (1, -1)]; h = H((0, -.16, .80), 0, .92, palp=.52, boca='reta'); rs = vazio('rosa', (0, -.165, -.060), h['cabeca'], (0, 0, 0), 1.0); rolinho('rsc', [(-.15, 0, -.01), (0, -.01, 0), (.14, 0, .02)], .007, massa('#3FA45A', digital=0), rs); bolha('rsf', [((.17, 0, .03), (.040, .034, .040)), ((.19, -.02, .045), (.024, .02, .024))], massa('#E0243C', digital=0), .006, 3, rs, mao=0); H_ = [coracao((0, 0, 0), 1) for _ in range(3)]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.12), 58, (0, -.2, 1.0)))
    def pose(t):
        C(t); k = SEN(t * 5); h['raiz'].rotation_euler = (0, R(3 * k), R(14 * k)); rosto(h, 0, 0, .50); T = h; [setattr(o, 'rotation_euler', (0, 0, 0)) for o in ()]
        for i, o in enumerate(H_): u = (t * .9 + i / 3) % 1; o.location = (-.34 + .34 * i, -.75, 1.36 + .36 * u); s = 1.0 * SEN(u * M.pi); o.scale = (max(.001, s),) * 3
    return pose


# ---------- 108 s ao fim ----------
@cena('66', 108.46)
def c66():
    """Só faltou uma coisa: o gorro subindo na beirada aberta."""
    dia((-.62, 2.42)); terreno((0, -.10, -.22), 1.70, .60, 1.12, .90, toca=False); h = H((.10, -.16, .10), 0, 1.35, palp=.30, boca='feliz', maos={s: [(s * .15, -.12, .37), (s * .125, -.19, .385)] for s in (1, -1)}); C = Cam((0, (0, -4.7, 1.55), (0, 0, 1.20), 60, (0, -.2, 1.1)))
    def pose(t): C(t); k = vai(t, .10, .55, 0, 1); h['raiz'].location.z = .12 + .30 * k; rosto(h, 0 if t < .62 else (-.9 if t < .88 else .9), 0, .28); cab(h, 0, 0, 0)
    return pose


@cena('67', 109.77)
def c67():
    """Cadê a tampa? Virou bandeja de lanche."""
    dia((-.60, 2.42)); v = vo((-.42, .20, .02), 34, (.3, 0), (0, 0, 0), 'cintura', 'reta'); J = juninho((.42, .10, .02), -16, (0, 0), (0, 0, 0), {s: [(s * .32, -.18, .90), (s * .32, -.38, .92), (s * .30, -.48, .98)] for s in (1, -1)}, 'feliz', .10); tp = tampa_tela(J['raiz'], (0, -.52, 1.02), 1.04, .52); [paozinho((x, y, .05), .80, (0, 0, g), tp) for x, y, g in ((-.32, -.04, 10), (-.10, .06, -20), (.14, -.05, 30))]; caneca(tp, (.36, 0, .02), (0, 0, 0), .95); C = Cam((0, (-.30, -3.7, 1.40), (-.30, 0, 1.22), 64, (-.4, 0, 1.1)), (.70, (0, -5.0, 1.45), (0, 0, 1.12), 57, (0, -.1, 1.0)))
    def pose(t): C(t); cab(v, 0, 0, -20 + 26 * vai(t, .1, .5, 0, 1)); rosto(v, .9, 0, .34); rosto(J, -.8 if t > 1.0 else 0, 0, .10 if t < 1.0 else 0); s = SEN(t * 40) * (t > 1.0); J['raiz'].location.x = .42 + .006 * s; cab(J, 0, 0, 0 if t < 1.0 else -12)
    return pose


@cena('68', 111.39)
def c68():
    """O que você levava na bochecha? Controle, biscoito, escova… e ele encara você."""
    dia((-.62, 2.42)); h = H((0, -.36, .02), 0, 1.72, palp=.05, boca='aberta'); bs = vazio('bsc', (0, 0, 0)); prato('bs1', (0, 0, 0), .15, .05, massa('#E3A85A', digital=.2), bs, rot=(90, 0, 0)); [bola('bs2', (.09 * CO(a), -.03, .09 * SI(a)), .022, massa('#5A2E18', digital=0), bs, seg=10) for a in (.3, 1.6, 2.7, 4.1, 5.3)]; ct = controle((0, 0, 0), (0, 0, 0), .9); ct = ct[0] if isinstance(ct, tuple) else ct; I_ = [ct, bs, osso((0, 0, 0), 1.5, '#FFF6E4'), pantufa(None, (0, 0, 0), 1.3)]; Q = letras('?', (.50, -.80, 1.86), .50, massa('#E0243C', digital=0), FONTE, (86, 8, 0), .045); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.14), 60, (0, -.5, 1.0)))
    T0 = (.30, .72, 1.14, 1.56)
    def pose(t):
        C(t); n = sum(1 for a in T0 if t > a + .34); enche(h, .10 + .46 * n + (.10 * SEN(t * 24) if any(.30 < t - a < .50 for a in T0) else 0)); fim = t > 1.98; h['bocas']['aberta'].scale = (1.3, 1, 1.2) if not fim else (.001,) * 3
        for i, (o, a) in enumerate(zip(I_, T0)): u = (t - a) / .36; w = 0 <= u < 1; s = -1 if i % 2 else 1; o.location = (s * .72 * (1 - u), -.95, 1.55 - .78 * u + .26 * SEN(min(1, max(0, u)) * M.pi)); e = {0: .9, 1: 1, 2: 1.5, 3: 1.3}[i] * (1 - .55 * max(0, u)); o.scale = (max(.001, e),) * 3; o.rotation_euler = (0, R(s * 160 * u), 0); _some(o, not w)
        rosto(h, 0, 0, .05 if not fim else pisca(t, (2.6,), .16)); cab(h, 0, 0 if not fim else 7 * SEN((t - 2.0) * 5), 0); surge(Q, t, 2.05, .26); respira(h, t, 6)
    return pose


@cena('69', 114.45)
def c69():
    """Comenta aí, porque… lá vem ele de novo pela teresa: emenda no começo."""
    p = _fuga01(); d = FIM - 114.45; bt = botao_insc((0, -1.15, .98), .92, 'COMENTA AÍ')
    def pose(t): p(t - d); surge(bt, t, .02, .24, .92); _some(bt, t > 1.12)
    return pose
