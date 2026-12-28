"""bv007 "O BEIJA-FLOR que amanheceu duro" — uma função por cena, no tempo exato da fala (projetos/bv007_beija_flor/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do peixe.py."""
from lagartixa import *
from pecas_beija import *
from pecas_beija import _some
from gato_agua import telefone, raios_luz, gira_raios, tique, pinga, _solzao, lambe
from coelho import so, lascas, voa, treme, pilha, relogio_parede, pantufa, cadeira, estrela, caneca, paozinho
from galinha import placa, _parede_fila, mesona, elmo
from caramelo import guarda_chuva, coracao
from personagens import lingua
from gato_agua import linguinha

CENAS, FIM, INTEIRAS = [], 125.0, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c):
    import bpy
    pose = next(x[2] for x in CENAS if x[0] == c)(); bpy.context.scene.cycles.transparent_max_bounces = 24
    return pose


# ---------- jeitos ----------
UP = {s: [(s * .36, -.06, 1.12), (s * .42, -.12, 1.34), (s * .38, -.14, 1.56)] for s in (1, -1)}
SEG = {s: [(s * .32, -.18, .88), (s * .28, -.40, .90), (s * .16, -.52, .96)] for s in (1, -1)}
CINT = {1: [(.36, -.02, .66), (.38, -.10, .54), (.27, -.16, .53)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}
def dia(jan=(-.62, 2.32), **k): return sala(jan, None, False, **k)
def fora(noite=False): return quintal(noite, roupa=False)
def surge(o, t, a, d=.28, e=1.0): k = cai(t, a, d); o.scale = (max(.001, e * k),) * 3; _some(o, k <= 0)
def acende(T, on=True):
    """Mostra ou esconde o beija-flor inteiro (olho junto). Chamar ANTES do bate_b/pousa_b."""
    for e in T['olhos']: e['oculto'] = int(not on)
    _some(T['raiz'], not on)
def mato(noite=False, frio=False, folhas_=True):
    """Jardim aberto: céu, morro, moita, sem a parede da casa. frio=True = manhã azulada."""
    limpar(); PARES.clear(); de_noite(noite); c = '#33428F' if noite else '#CFE4F0' if frio else '#A5E0F5'; tijolo('parede', (0, 2.4, 1.9), (7, .2, 5.4), massa(c, digital=.25, escala=.5, mancha=.05, brilho=.3), .02, torto=.004, cortes=6); tijolo('chao', (0, -.6, -.04), (6.4, 6.0, .08), massa('#3F7F5A' if noite else '#8CCB8A' if frio else '#7CC75B', digital=.6, brilho=.15), .01, torto=.004, cortes=6)
    for x, z, r, h in ((-1.0, .05, .95, '#5DB565'), (.95, .0, 1.05, '#4FA45A')): bolha('morro', [((x, 2.0, z), (r, .22, r * .62))], massa('#2F6A4A' if noite else '#7FBF93' if frio else h, digital=.6, brilho=.15), .04, 4, None, mao=.02)
    if folhas_:
        rd = random.Random(6)
        for x in (-.95, -.62, .66, 1.0): bolha('moita', [((x + rd.uniform(-.1, .1), 1.2 + rd.uniform(-.15, .15), .12 + rd.uniform(0, .10)), (.26, .20, .22)) for _ in range(3)], massa('#2C7A4E' if noite else '#6DB07F' if frio else ('#3F9A56', '#5DB565')[int(x > 0)], digital=.7, brilho=.2), .03, 4, None, mao=.03)
    luz(noite)
    if not noite: nuvem(-.62, 2.2, 2.35, .8); nuvem(.70, 2.2, 2.72, .62)
    else: bola('lua', (.52, 2.1, 2.42), (.20, .05, .20), emissao('#FFF3C4', .95)); rd = random.Random(5); [bola('est', (rd.uniform(-1.1, 1.1), 2.2, rd.uniform(1.5, 2.9)), .014, emissao('#FFFFFF', 1.2), seg=8) for _ in range(16)]
def pouso(x, y, zg, e): return (x, y, zg + .045 + .232 * e)
def voando(T, t, x=0, y=0, z=0, a=.03, f=0):
    """Paira no lugar: sobe, desce e balança."""
    T['raiz'].location = (x + a * SEN(t * 2.6 + f), y, z + a * SEN(t * 5.2 + f)); bate_b(T, t + f)
def toldo(loc=(0, 0, 0), larg=1.3, e=1.0, nome='BOTECO'):
    """Toldo listrado de bar com a placa em cima."""
    g = vazio('toldo', loc, esc=e); n = 8; w = larg / n
    for i in range(n): m = massa('#E0243C' if i % 2 == 0 else '#FFF6E4', digital=.3); x = -larg / 2 + w * (i + .5); tijolo('tdl', (x, 0, 0), (w, .46, .035), m, .008, (24, 0, 0), g, torto=0, cortes=0); bola('tdb', (x, -.215, -.10), (w * .5, .020, .055), m, g, seg=16)
    if nome: placa(nome, (0, -.10, .26), .19, .92 if len(nome) > 5 else .80, .28, '#F4B92E', '#8A1E1E', pai=g)
    return g
def copo(loc=(0, 0, 0), e=1.0, liquido='#F3FBFF', pai=None, canudo=True, flor=False):
    """Copinho de suco: vidro, líquido, canudo listrado."""
    g = vazio('copo', loc, pai, esc=e); prato('cpl', (0, 0, .13), .098, .22, massa(liquido, digital=0, brilho=.95, mancha=0), g, r2=.118, chanfro=.012); v = prato('cpv', (0, 0, .165), .118, .33, vidro('#E6F7FF', .06, .93), g, r2=.146, chanfro=.012); v.visible_shadow = False; rolinho('cpb', [(.144 * CO(k * M.tau / 20), .144 * SEN(k * M.tau / 20), .328) for k in range(20)], .007, vidro('#FFFFFF', .55, .95), g, fechado=True)
    if canudo: rolinho('cpc', [(.02, 0, .10), (.07, 0, .38), (.16, -.01, .42)], .016, massa('#E0243C', digital=0), g)
    if flor: flor_plast((-.13, -.05, .33), .95, g, '#F2668B', miolo='#F4B92E')
    return g
def notas(n=3, hexa='#2B2733'):
    L = []
    for i in range(n): g = vazio('nota', (0, 0, 0)); m = massa((hexa, '#E0243C', '#7A5BD0')[i % 3], digital=0); bola('ntb', (0, 0, 0), (.050, .024, .038), m, g, rot=(0, -20, 0), seg=16); rolinho('nth', [(.042, 0, .01), (.042, 0, .19), (.10, 0, .14)], .012, m, g); L.append(g)
    return L
def sobe_notas(L, t, x, y, z, v=1.0, dx=.45, liga=True):
    for i, g in enumerate(L): u = (t * v + i / len(L)) % 1; g.location = (x + dx * u, y - .1 * u, z + .45 * u + .05 * SEN(u * 9)); g.rotation_euler = (0, R(14 * SEN(u * 8 + i)), 0); k = SEN(u * M.pi) if liga else 0; g.scale = (max(.001, 1.1 * k),) * 3; _some(g, k <= .03)
def bafo(n=4): return [bola('bafo', (0, 0, 0), .06, vidro('#FFFFFF', .42, .9), seg=16) for _ in range(n)]
def sai_bafo(B, t, x, y, z, v=.7, dx=-.28):
    for i, o in enumerate(B): u = (t * v + i / len(B)) % 1; o.location = (x + dx * u, y - .05, z + .14 * u); s = (.03 + .07 * u) * min(1, u * 5) * min(1, (1 - u) * 3); o.scale = (max(.001, s),) * 3; o.visible_shadow = False


# ---------- 0 a 5,3 s: duro no galho ----------
def _duro(volta=0):
    """Primeira cena e última (a mesma, um instante antes): o Ligeirinho duro de gelo no galho e o Juninho de queixo caído.
    volta = quantos segundos antes do começo do vídeo a cena está. Na volta ele está verde, conversa, e congela na hora."""
    mato(frio=True); galho((0, -.25, .78), 2.0, semente=2); e = 1.95; p = pouso(-.20, -.25, .78, e); F = beija(p, 0, cor_='frio', e=e, pes=True, palp=1.0); gelado(F, 9); K = None
    J = juninho((.56, .55, .02), -26, (-.6, .1), (4, 0, 0), {1: [(.34, -.10, .92), (.36, -.24, 1.02), (.28, -.32, 1.14)], -1: CINT[-1]}, 'triste', .02); pa((.28, -.33, 1.12), .95, J['raiz'], (0, 0, 20)); Bf = bafo(3)
    if volta: K = beija(p, 0, cor_='verde', e=e, pes=True, palp=.16); PG = lascas(10, ('#EAF8FF', '#FFFFFF'), .022, 5)
    C = Cam((0, (0, -5.0, 1.42), (0, 0, 1.22), 62, (0, -.4, 1.3)))
    def pose(t):
        u = t - volta; C(t); f = u >= -.93; acende(F, f); pousa_b(F); F['tronco'].rotation_euler = (0, R(1.6 * SEN(u * 5)) if u < 1.4 else 0, 0)
        if K:
            acende(K, not f); pousa_b(K, .8)
            if not f: w = SEN(t * 16); mao_j(K, 1, 0, -112 + 8 * w, -30); cab(K, 0, 8 * SEN(t * 5), 0); rosto(K, 0, 0, pisca(t, (.35,), .16)); bico_b(K, 22 * abs(SEN(t * 11)) * (t < .8)); K['tronco'].rotation_euler = (0, R(3 * SEN(t * 5)), 0)
            voa(PG, u + .93, (p[0], -.75, p[2] + .20), 1.0, 2.2, u > -.93); J['raiz'].location.x = .56 + 1.0 * (1 - vai(u, -.62, -.18, 0, 1))
        cab(J, 4 - 4 * vai(u, .1, .5, 0, 1), 0, 5 * SEN(u * 3) * (u > 0)); rosto(J, -.6, .1, pisca(u, (1.05,), .02)); sai_bafo(Bf, u + 6, .34, -.3, 1.16)
    return pose


@cena('01', 0)
def c01(): return _duro()


@cena('02', 1.80)
def c02():
    """Gelado: ele tomba duro e fica pendurado de cabeça para baixo, igual picolé."""
    mato(frio=True); galho((0, -.20, 1.42), 2.0, semente=5); pv = vazio('eixo', (0, -.22, 1.44)); e = 1.95; T = beija((0, 0, .022 + .232 * e), 0, cor_='frio', e=e, pes=True, palp=1.0, pai=pv); gelado(T, 9); pousa_b(T); E_ = estrela((.36, -.75, .62), .001, '#EAF8FF', 9); ic = [bolha('ping', [((0, 0, 0), (0, 0, -r), .030, .004)], massa('#EAF8FF', digital=0, brilho=.95), .007, 3, None, mao=0) for r in (.16, .22, .13, .18)]; [setattr(o, 'location', (x, -.25, 1.40)) for o, x in zip(ic, (-.62, -.44, .50, .72))]; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.20), 62, (0, -.4, 1.2)))
    def pose(t): C(t); k = cai(t, .16, .46); b = 9 * SEN((t - .5) * 15) * M.exp(-(t - .5) * 4.5) if t > .5 else 0; pv.rotation_euler = (0, R(180 * k + b), 0); surge(E_, t, .46, .16, .22 * (1 - vai(t, .62, .8, 0, 1)) + .001)
    return pose


@cena('03', 3.16)
def c03():
    """O Juninho cavando a cova, com placa e flor."""
    fora(); cova((.05, -.62, .02), 1.25); placa('LIGEIRINHO', (.42, -.02, .52), .120, .78, .24, rot=(0, 5, 0)); rolinho('est', [(.42, .0, .40), (.42, .0, .02)], .022, massa('#8A5A3C', digital=.2)); J = juninho((-.36, -.05, .02), 24, (.2, -.7), (16, 0, 0), {1: [(.32, -.18, .88), (.26, -.38, .92), (.10, -.46, .98)], -1: [(-.32, -.18, .84), (-.22, -.38, .78), (.04, -.48, .74)]}, 'triste', .10); P = pa((.08, -.48, 1.02), 1.08, J['raiz'], (12, 0, 0)); tr = lascas(14, ('#7A4B30', '#8E5A3B', '#5E3822'), .038, 4); flor_plast((.72, -.30, .30), 1.6, hexa='#F2668B'); rolinho('hst', [(.72, -.28, .26), (.72, -.27, .02)], .012, massa('#4FA45A', digital=0)); C = Cam((0, (0, -4.9, 1.45), (0, 0, .98), 62, (0, -.4, .8)))
    def pose(t): C(t); a = SEN(t * 9); s = max(0, a); J['raiz'].rotation_euler = (0, 0, R(24)); P.rotation_euler = (R(12 - 26 * s), 0, R(6 * s)); P.location.z = 1.02 + .16 * s; [setattr(q, 'rotation_euler', (R(-16 * s), 0, 0)) for q in J['bracos'].values()]; cab(J, 16 - 8 * s, 0, 0); rosto(J, .3, -.7, pisca(t, (1.1,), .10)); voa(tr, (t * 1.43 - .25) % 1, (.05, -.70, .30), 1.3, 1.2, t > .2)
    return pose


# ---------- 5,3 a 16,7 s: o boteco abre, o mel ----------
@cena('04', 5.28)
def c04():
    mato(); L = apelido('UMA SEMANA|ANTES', 2.12, -.30, .225); T = beija((0, -.25, 1.05), 0, e=1.75, palp=.14); FO = [folha((0, 0, 0), 40 * i, .8) for i in range(5)]; C = Cam((0, (0, -4.9, 1.35), (0, 0, 1.18), 62, (0, -.4, 1.1)))
    def pose(t):
        C(t); cair(L, t, .02, .020); k = vai(t, .30, .85, 0, 1); voando(T, t, -1.5 + 1.5 * k, -.25, 1.0 + .3 * SEN(k * M.pi)); T['raiz'].rotation_euler = (0, 0, R(60 * (1 - k))); rosto(T, 0, 0, (.14, .14) if not 1.25 < t < 1.55 else (1, .14)); cab(T, 0, 10 * (t > 1.2), 0); mao = t > 1.2; mao and mao_j(T, 1, 0, -100 + 12 * SEN(t * 18), -20)
        for i, o in enumerate(FO): u = (t * .45 + i * .2) % 1; o.location = (-.9 + .45 * i + .1 * SEN(u * 9), .3, 2.6 - 2.4 * u); o.rotation_euler = (0, R(200 * u + 70 * i), 0)
    return pose


@cena('05', 7.18)
def c05():
    fora(); v = vo((-.10, .20, .02), 8, (.3, .8), (-14, 0, 0), {1: [(.36, -.08, 1.10), (.40, -.18, 1.34), (.30, -.24, 1.58)], -1: [(-.36, -.08, 1.10), (-.30, -.20, 1.36), (-.02, -.26, 1.56)]}, 'feliz'); B = bebedouro((.12, -.30, 1.66), .92, fio=1.0); T = beija((.62, .20, 1.70), -40, e=.80, palp=.10); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.28), 60, (0, -.2, 1.3)))
    def pose(t): C(t); k = cai(t, .20, .34); B['raiz'].location.z = 1.66 - .16 * (1 - k); B['raiz'].rotation_euler = (0, R(7 * SEN(t * 7) * M.exp(-t * .9)), 0); [setattr(q, 'rotation_euler', (R(6 * (1 - k)), 0, 0)) for q in v['bracos'].values()]; cab(v, -14, 0, 4 * SEN(t * 4)); rosto(v, .3, .8, pisca(t, (1.1,), .30)); voando(T, t, .60, .30, 1.62 + .1 * SEN(t * 3)); rosto(T, -.6, .2, .06)
    return pose


@cena('06', 9.20)
def c06():
    fora(); td = toldo((0, .35, 1.92), 1.36); B = bebedouro((0, -.10, .98), 1.05, fio=1.3); S_ = [beija((s * .52, -.30, 1.10), -s * 58, e=.95, cor_=c, palp=.14) for s, c in ((-1, 'verde'), (1, 'roxo'))]; C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.30), 62, (0, -.2, 1.2)))
    def pose(t): C(t); k = cai(t, .04, .30); td.location.z = 1.92 + 1.0 * (1 - k); [(voando(q, t, s * (.55 + .8 * (1 - vai(t, .30, .62, 0, 1))), -.30, 1.10, .02, i), rosto(q, .3 * -s, 0, .14)) for i, (q, s) in enumerate(zip(S_, (-1, 1)))]
    return pose


@cena('07', 10.22)
def c07():
    """O Juninho de bigode e bandeja, dono de bar."""
    dia((-.62, 2.32)); mesona(-.30, .62, 2.0); J = juninho((0, .22, .02), 0, (0, 0), (0, 0, 0), {1: [(.34, -.10, .92), (.36, -.26, 1.12), (.30, -.34, 1.34)], -1: [(-.34, -.18, .86), (-.30, -.36, .80), (-.16, -.46, .78)]}, 'feliz', .14); ch = chapeu(J['cabeca'], .225, 1.15, '#FFFFFF', '#E0243C'); gr = vazio('gb', (0, -.235, .78), J['raiz']); [bolha('gbl', [((s * .015, 0, 0), (s * .085, 0, 0), .016, .050)], massa('#E0243C', digital=0), .008, 4, gr, mao=0) for s in (1, -1)]; bn = vazio('band', (.30, -.36, 1.40), J['raiz']); prato('bnd', (0, 0, 0), .20, .025, inox(), bn, chanfro=.008); copo((0, 0, .015), .95, '#F2A31C', bn, flor=True); vidro_mel((-.52, -.36, .64), 1.15); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 60, (0, -.2, 1.1)))
    def pose(t): C(t); s = SEN(t * 5); bn.location.z = 1.40 + .02 * s; bn.rotation_euler = (0, R(5 * s), 0); J['bracos'][1].rotation_euler = (R(-2 * s), 0, 0); k = 1.05 < t < 1.6; rosto(J, 0, 0, (.14, .14) if not k else (1, .10)); cab(J, -3, 8 * SEN(t * 4), 0)
    return pose


@cena('08', 12.30)
def c08():
    """O mel escorre para dentro do bebedouro."""
    fora(); B = bebedouro((-.05, -.10, .62), 1.55, fio=0, liquido='#F2A31C', nivel=.35); B['tampa'].hide_render = True; m = vidro_mel((.33, -.16, 2.10), 1.35); m.rotation_euler = (0, R(-118), 0); fi = rolinho('fio', [(0, 0, 0), (-.02, 0, -.26), (0, 0, -.52)], .034, massa('#F7B32B', digital=0, brilho=.95), loc=(-.045, -.12, 2.06), raios=[1.5, .8, 1]); fi.scale.z = 1.12; C = Cam((0, (0, -4.7, 1.50), (0, 0, 1.32), 60, (0, -.2, 1.3)))
    def pose(t): C(t); k = vai(t, .0, .8, .3, 1); nivel_b(B, k); m.rotation_euler = (0, R(-112 - 10 * vai(t, 0, .3, 0, 1)), 0); fi.scale = (1 + .12 * SEN(t * 20), 1, 1.12)
    return pose


@cena('09', 13.15)
def c09():
    """Mel faz mal: ele tonto, cor de enjoo, bico grudado."""
    mato(); T = beija((0, -.25, 1.05), 0, e=1.95, palp=(.30, .62)); fm = rolinho('melb', [(0, 0, 0), (.01, -.01, -.13), (-.01, -.01, -.27)], .020, massa('#F7B32B', digital=0, brilho=.95), T['bico']['baixo'], raios=[1.4, .7, 1.1], loc=(0, -.330, -.045)); mel2 = bolha('melt', [((0, -.16, -.006), (0, -.35, -.040), .026, .022)], massa('#F7B32B', digital=0, brilho=.95), .007, 4, T['bico']['cima'], mao=0); go = bola('melg', (-.01, -.34, -.33), (.032, .032, .042), massa('#F7B32B', digital=0, brilho=.95), T['bico']['baixo'], seg=16); E_ = [estrela((0, 0, 0), .10, '#FFD23C', 5) for _ in range(4)]; bc = [bola('verd', (s * .135, -.055, .000), (.030, .020, .022), massa('#8FBF3F', digital=0), T['cabeca'], seg=14) for s in (1, -1)]; X = xis((.40, -.75, .60), .46); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.18), 62, (0, -.4, 1.1)))
    def pose(t):
        C(t); voando(T, t, .05 * SEN(t * 4), -.25, 1.05, .04); T['raiz'].rotation_euler = (0, R(14 * SEN(t * 4.5)), 0); cab(T, 6 * SEN(t * 7), 9 * SEN(t * 5), 0); a = t * 9; rosto(T, .7 * CO(a), .7 * SEN(a), (.30, .62)); s = 1 + .25 * SEN(t * 8); fm.scale = (1, 1, s); go.location.z = -.045 - .28 * s; sobr_j(T, (.3, .3), (-22, 22))
        for i, o in enumerate(E_): b = t * 4 + i * M.tau / 4; o.location = (.42 * CO(b) + T['raiz'].location.x, -.30 + .30 * SEN(b), 1.78 + .03 * SEN(b * 2))
        surge(X, t, .62, .24, .46)
    return pose


@cena('10', 15.07)
def c10():
    dia(None); L = apelido('DRINQUE|BATIZADO', 2.10, -.30, .290); mesona(-.30, .62, 2.0); c = copo((0, -.36, .64), 2.10, '#F2A31C', flor=True); gc = guarda_chuva(None, (.20, -.40, 1.46), .55, '#7A5BD0'); gc.rotation_euler = (0, R(16), 0); m = vidro_mel((-.58, -.28, .64), 1.0); T = beija((.62, .05, 1.10), -34, e=1.0, palp=.46); ab = [bola('blh', (0, 0, 0), .03, massa('#FFD87A', digital=0, brilho=.9), seg=12) for _ in range(5)]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.22), 62, (0, -.3, 1.1)))
    def pose(t): C(t); cair(L, t, .42, .030); voando(T, t, .54, .05, 1.16); rosto(T, -.7, -.3, .46); cab(T, 0, 0, -14); sobr_j(T, (-.3, -.3), (14, -14)); gc.rotation_euler = (0, R(16 + 5 * SEN(t * 5)), 0); [(setattr(o, 'location', (-.14 + .07 * i, -.58, .74 + .42 * ((t * .8 + i * .23) % 1)))) for i, o in enumerate(ab)]
    return pose


# ---------- 16,7 a 26,9 s: o corante ----------
@cena('11', 16.73)
def c11():
    """Cientista maluco: óculos, frasquinho vermelho, o líquido tinge."""
    dia((-.62, 2.34)); mesona(-.28, .62, 2.0); J = juninho((-.26, .22, .02), 16, (.4, -.2), (6, 0, 0), {1: [(.36, -.14, 1.10), (.50, -.28, 1.38), (.62, -.36, 1.66)], -1: SEG[-1]}, 'feliz', .06); oc = [(rolinho('ocr', [(s * .062 + CO(a) * .062, -.215, .045 + SI(a) * .062) for a in [k * M.tau / 16 for k in range(16)]], .014, massa('#2B2733', digital=0), J['cabeca'], fechado=True)) for s in (1, -1)]; B = bebedouro((.34, -.36, .72), 1.18, fio=0, nivel=.8); nivel_b(B, .8, massa('#FBE3E6', digital=0, brilho=.95, mancha=0)); B['tampa'].hide_render = True; F = frasquinho((.37, -.40, 1.76), 1.10, rot=(0, 172, 0)); g = [bola('gt', (0, 0, 0), (.030, .030, .044), massa('#E0162C', digital=0, brilho=.95), seg=14) for _ in range(3)]; cs = [massa(h, digital=0, brilho=.95, mancha=0) for h in ('#FBE3E6', '#F7A3AC', '#EF5A6A', '#E0162C')]; po = [bola('pum', (0, 0, 0), .06, vidro('#FF8E9A', .5, .9), seg=14) for _ in range(4)]; C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.18), 60, (0, -.2, 1.1)))
    def pose(t):
        C(t); F.location.z = 1.76 + .03 * SEN(t * 14)
        for i, o in enumerate(g): u = (t * 1.6 + i / 3) % 1; o.location = (.36, -.36, 1.45 - .12 * u - .20 * u * u); o.scale = (.030, .030, .044) if u < .9 else (.001,) * 3
        nivel_b(B, .8, cs[min(3, int(max(0, t - .25) / .36))]); k = vai(t, 1.3, 1.6, 0, 1); cab(J, 6 - 10 * k, 5 * SEN(t * 9), 0); rosto(J, .4, -.2 + .5 * k, .06)
        for i, o in enumerate(po): u = max(0, t - 1.15 - .1 * i) * 1.4; o.location = (.34 + .12 * SEN(i * 2 + u * 3), -.45, 1.45 + .7 * u); s = .09 * min(1, u * 4) * max(0, 1 - u); o.scale = (max(.001, s),) * 3
    return pose


@cena('12', 18.74)
def c12():
    """Chamar a clientela: letreiro de seta piscando."""
    fora(True); B = bebedouro((0, -.10, .92), 1.10, liquido='#E0162C', fio=1.4); st = vazio('neon', (0, .30, 1.98)); tijolo('nea', (0, .03, 0), (1.10, .06, .34), massa('#2B2733', digital=0), .05, pai=st, torto=0, cortes=0); letras('ABERTO', (0, -.02, 0), .230, emissao('#FF4F6E', 1.5), FONTE, (90, 0, 0), .010, st); LA = [bola('lamp', ((-.50 + 1.0 * (i % 9) / 8), -.01, .145 if i < 9 else -.145), .022, emissao('#FFE27A', 1.6), st, seg=12) for i in range(18)]; A = [beija((0, 0, 0), 0, e=.92, cor_=c, palp=.05, leve=True) for c in ('verde', 'azul', 'roxo')]; C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.32), 60, (0, -.2, 1.2)))
    P0 = ((-1.4, -.30, 1.50, -.55, 1.20, 55), (1.4, -.35, 1.30, .56, 1.02, -55), (1.3, .10, 2.0, .50, 1.55, -40))
    def pose(t):
        C(t); [setattr(o, 'hide_render', (i + int(t * 8)) % 2 == 0) for i, o in enumerate(LA)]
        for i, (q, p) in enumerate(zip(A, P0)): k = vai(t, .05 + .12 * i, .55 + .12 * i, 0, 1); voando(q, t, p[0] + (p[3] - p[0]) * k, p[1], p[2] + (p[4] - p[2]) * k, .02, i); q['raiz'].rotation_euler = (0, 0, R(p[5])); rosto(q, .2 if p[5] < 0 else -.2, .1, .05)
    return pose


@cena('13', 19.96)
def c13():
    """Corante pode fazer mal: barriga vermelha, bigode vermelho, soluço."""
    mato(); galho((0, -.20, .62), 2.0, semente=4); e = 1.95; T = beija(pouso(0, -.22, .62, e), 0, e=e, palp=(.46, .46), pes=True); pousa_b(T, .5); bb = bola('mancha', (0, -.108, -.080), (.074, .034, .088), massa('#E0162C', digital=0, brilho=.7), T['tronco'], seg=22); [bola('bgd', (s * .050, -.150, -.035), (.052, .022, .020), massa('#E0162C', digital=0), T['cabeca'], rot=(0, s * 14, 0), seg=14) for s in (1, -1)]; bo = [bola('sol', (0, 0, 0), .05, vidro('#FF6E80', .62, .85), seg=18) for _ in range(3)]; L = letras('IC!', (.50, -.62, 1.86), .26, massa('#E0243C', digital=0), FONTE, (86, 10, 0), .02); C = Cam((0, (0, -4.8, 1.42), (0, 0, 1.20), 62, (0, -.4, 1.2)))
    def pose(t):
        C(t); h = [.55, 1.35]; k = max(max(0, 1 - abs(t - a) / .10) for a in h); T['raiz'].location.z = pouso(0, 0, .62, e)[2] + .07 * k; cab(T, -14 * k, 0, 0); bico_b(T, 34 * k); rosto(T, .15, .1, .46 if k < .3 else .02); sobr_j(T, (.2 + k, .2 + k), (-20, 20)); w = 1 + .06 * SEN(t * 9); bb.scale = (.074 * w, .034, .088 * w); mao_j(T, -1, -40, -20, 60); mao_j(T, 1, -40, 20, -60)
        for i, o in enumerate(bo): u = max(0, t - .58 - .8 * (i // 2) - .06 * (i % 2)); s = (.050 + .02 * i) * min(1, u * 6) * (u < 1.1); o.location = (.02 + .20 * u * (1 if i % 2 else -1), -.80, 1.42 + .75 * u); o.scale = (max(.001, s),) * 3
        surge(L, t, .56, .2)
        if t > 1.15: surge(L, t, 1.36, .2)
    return pose


@cena('14', 22.17)
def c14():
    """O néctar da flor é transparente: a flor, o bico, a gota de vidro."""
    mato(); H = hibisco((-.30, -.10, 1.30), 1.45, rot=(0, 0, 32)); rolinho('hst', [(-.36, .06, 1.24), (-.44, .10, .70), (-.40, .12, .0)], .030, massa('#4FA45A', digital=.2)); [folha((-.44, .08, .60 + .24 * i), (66, -70)[i], 1.6) for i in range(2)]; T = beija((.44, -.30, 1.22), -74, e=1.45, palp=.12); g = bola('gota', (0, 0, 0), .15, vidro('#DDF6FF', .16, .55), seg=30); gl = [bola('glu', (0, 0, 0), (.030, .010, .045), massa('#FFFFFF', digital=0, brilho=.9), seg=14), bola('glv', (0, 0, 0), (.014, .008, .018), massa('#FFFFFF', digital=0, brilho=.9), seg=12)]; BR_ = [brilhinho((x, -.9, z), .1) for x, z in ((-.26, 1.70), (.30, 1.66), (.36, 1.10))]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 60, (0, -.3, 1.2)), (1.55, (.02, -3.3, 1.40), (.02, 0, 1.33), 60, (0, -.85, 1.36)))
    def pose(t):
        C(t); b = t > 1.55; voando(T, t, .46 - .03 * SEN(t * 9), -.30, 1.20, .012); rosto(T, -.1, 0, pisca(t, (.7,), .12)); acende(T, not b); b or bate_b(T, t); k = cai(t, 1.62, .32); s = .20 * k; g.location = (.02, -.90, 1.36 + .012 * SEN(t * 6)); g.scale = (max(.001, s * (1 + .03 * SEN(t * 9))), max(.001, s), max(.001, s * (1.12 + .03 * CO(t * 9)))); g.hide_render = k <= 0
        for o, dx, dz in zip(gl, (-.09, .08), (.09, -.08)): o.location = (.02 + dx * k, -1.09, 1.36 + dz * k); o.hide_render = k < .6
        cintila(BR_, t, 1.8, .13); [_some(q, not b) for q in BR_ if not b]
    return pose


@cena('15', 25.12)
def c15():
    """O frasquinho na parede dos suspeitos."""
    _parede_fila(); L = apelido('SUQUINHO|SUSPEITO', 2.12, -.30, .270); F = frasquinho((.0, -.10, .42), 2.35, nome='CORANTE'); pl = placa('Nº 171', (0, -.46, .34), .150, .62, .24, '#2B2733', '#FFFFFF'); fl = area((0, -3.2, 1.4), (0, .2, .8), 1.2, 0, '#ffffff'); O_ = []
    for s in (1, -1): ex = (s * .030, -.058, .212); ol = olho('oz%d' % s, ex, .026, F, (0, 0), iris='#4A1420', pupila=.6); pp = palpebra('pz%d' % s, ex, (.0265, .025, .0295), massa('#E0162C', digital=0, brilho=.9), F, .40, s * 6); PARES.append((ol, pp)); O_.append((ol, pp))
    C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.20), 62, (0, -.2, 1.0)))
    def pose(t): C(t); cair(L, t, .62, .024); fl.data.energy = 110 * max(0, 1 - abs(t - .28) * 12) + 110 * max(0, 1 - abs(t - 1.50) * 12); m = .8 * SEN(t * 6) if t < 1.0 else 0; [mirar(o, m, 0) for o, _ in O_]; F.rotation_euler = (0, R(2 * SEN(t * 9)), 0)
    return pose


# ---------- 26,9 a 42,2 s: a receita da vó, o copo limpo ----------
@cena('16', 26.87)
def c16():
    dia((-.62, 2.34)); mesona(-.32, .62, 2.0); v = vo((0, .24, .02), 0, (.2, -.6), (10, 0, 0), {1: [(.34, -.14, .92), (.34, -.34, 1.08), (.24, -.44, 1.20)], -1: [(-.34, -.14, .84), (-.30, -.34, .76), (-.16, -.44, .74)]}, 'feliz'); x = xicara((.18, -.46, 1.26), .95, pires=False, agua=False); mt = bolha('acu', [((0, 0, .15), (.095, .095, .05))], massa('#FFFFFF', digital=.6, brilho=.2), .010, 3, x, mao=.01); j = jarro((-.05, -.40, .64), None, 1.25); gr = lascas(16, ('#FFFFFF',), .014, 6); N_ = letras('1', (.56, -.45, 1.84), .50, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.18), 60, (0, -.3, 1.0)))
    def pose(t):
        C(t); k = vai(t, .30, .62, 0, 1); x.location = (.18 - .10 * k, -.46, 1.26 + .10 * k); x.rotation_euler = (0, R(-78 * k), 0); surge(N_, t, .52, .22); cab(v, 10, 0, 4 * SEN(t * 5)); rosto(v, .1, -.7, pisca(t, (.9,), .34))
        for i, (o, a, b, c, f) in enumerate(gr): u = (f + t * 2.0) % 1; o.hide_render = k < .8 or t > 1.5; o.location = (.0 + a * .035, -.42 + b * .03, 1.34 - .30 * u)
    return pose


@cena('17', 28.60)
def c17():
    """Uma branca, quatro azuis: a conta na bancada."""
    dia(None); mesona(-.30, .56, 2.0); X = [copo((x, y, .58 + dz), 1.05, h, canudo=False) for x, y, dz, h in ((-.52, -.40, 0, '#FFFFFF'), (.10, -.42, 0, '#3FA9DC'), (.46, -.42, 0, '#3FA9DC'), (.12, -.10, .22, '#3FA9DC'), (.48, -.10, .22, '#3FA9DC'))]; tijolo('degr', (.30, -.10, .68), (.80, .34, .20), massa('#C98544', digital=.3), .02); [placa(tx, (px, -.68, .42), .105, w, .18, '#FFF6E4', '#8A1E1E') for tx, px, w in (('AÇÚCAR', -.50, .56), ('ÁGUA', .30, .48))]; N1 = letras('1', (-.52, -.40, 1.32), .48, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03); N4 = letras('4', (.30, -.36, 1.60), .56, massa('#2D7FC1', digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.04), 60, (0, -.3, .9)))
    def pose(t): C(t); [surge(g, t, (.04, .78, .92, 1.06, 1.20)[i], .22, 1.05) for i, g in enumerate(X)]; surge(N1, t, .16, .22); surge(N4, t, 1.18, .24)
    return pose


@cena('18', 30.65)
def c18():
    dia(None); L = apelido('DRINQUE|DA CASA', 2.12, -.30, .290); v = vo((-.12, .10, .02), 6, (0, 0), (0, 0, 0), {1: [(.36, -.10, .94), (.40, -.26, 1.10), (.36, -.36, 1.24)], -1: CINT[-1]}, 'feliz'); bn = vazio('band', (.40, -.40, 1.28), v['raiz']); prato('bnd', (0, 0, 0), .22, .025, inox(), bn, chanfro=.008); copo((0, 0, .015), 1.15, '#F3FBFF', bn, flor=True); T = beija((-.62, -.20, 1.45), 40, e=.85, palp=.06); BR_ = [brilhinho((x, -.8, z), .1) for x, z in ((.62, 1.66), (.14, 1.60), (.66, 1.22))]; C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.16), 62, (0, -.2, 1.0)))
    def pose(t): C(t); cair(L, t, .98, .028); s = SEN(t * 5); bn.location.z = 1.28 + .015 * s; cab(v, -3, 6 * SEN(t * 4), 0); rosto(v, 0, 0, pisca(t, (.5, 1.5), .34)); voando(T, t, -.62, -.20, 1.32); rosto(T, .7, -.2, .06); cintila(BR_, t, 1.6, .13)
    return pose


@cena('19', 32.92)
def c19():
    """No calor: o solzão de óculos em cima do bebedouro."""
    mato(folhas_=True); s_, ra = _solzao((.0, .60, 1.92), .44); B = bebedouro((0, -.30, .48), 1.10, fio=0); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 60, (0, -.1, 1.2)))
    def pose(t): C(t); ra.rotation_euler = (0, t * .8, 0); k = cai(t, 0, .24); s_.scale = (.75 + .25 * k,) * 3; s_.location.z = 1.92 + .02 * SEN(t * 9); B['raiz'].rotation_euler = (0, R(3 * SEN(t * 22)), 0)
    return pose


@cena('20', 33.82)
def c20():
    """Estraga em dois dias: o líquido turva, sai cheiro, o freguês tampa o nariz."""
    mato(); B = bebedouro((-.26, -.20, .62), 1.35, fio=0); ds = [massa(h, digital=.1, brilho=.6, mancha=.1) for h in ('#F3FBFF', '#E6E8C0', '#C3CC86', '#94A552')]; T = beija((.52, -.25, 1.10), -40, e=1.20, palp=.20); P_ = [pum((0, 0, 0), 1, forte=.8, semente=i + 1, cara=i == 1) for i in range(3)]; mf = [bola('mof', (-.26 + x, -.41, z), .030, massa('#6E8A3A', digital=0), seg=12) for x, z in ((-.06, .98), (.05, 1.12), (.02, .86), (-.10, 1.16), (.10, .98))]; pl = placa('2 DIAS', (.27, -.45, 1.86), .16, .66, .27, '#FFF6E4', '#E0243C'); C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.18), 60, (0, -.3, 1.1)))
    def pose(t):
        C(t); nivel_b(B, .82, ds[min(3, int(max(0, t - .15) / .25))]); [setattr(o, 'hide_render', t < .60 + .07 * i) for i, o in enumerate(mf)]; surge(pl, t, .52, .24); k = vai(t, .9, 1.1, 0, 1); voando(T, t, .52 + .08 * k, -.25, 1.04, .02); rosto(T, -.7, 0, .20 + .3 * k); cab(T, 0, 0, 18 * k); sobr_j(T, (.2, .2), (-18 * k, 18 * k)); k > .5 and mao_j(T, -1, -60, -30, 96)
        for i, g in enumerate(P_): u = max(0, t - .75 - .22 * i); g.location = ((-.44, -.10, -.30)[i], -.50, 1.05 + .55 * u); q = min(1, u * 3); g.scale = (max(.001, 1.5 * q),) * 3; _some(g, u <= 0)
    return pose


@cena('21', 35.65)
def c21():
    fora(); v = vo((-.44, .14, .02), 22, (.4, .3), (-6, 0, 0), {1: [(.36, -.12, 1.10), (.42, -.28, 1.34), (.40, -.36, 1.58)], -1: CINT[-1]}, 'feliz'); g = guarda_chuva(None, (.24, -.32, 1.88), 1.70, '#7A5BD0'); B = bebedouro((.28, -.30, .72), 1.10, fio=.35); so_ = lamina('sombra', (.28, .1, .08), (.9, .8, .004), vidro('#2A3A5A', .30, 1), None); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.20), 60, (0, -.2, 1.1)))
    def pose(t): C(t); k = cai(t, .24, .34); g.scale = (1.70 * (.25 + .75 * k), 1.70 * (.25 + .75 * k), 1.70 * (1.3 - .3 * k)); so_.hide_render = k < .5; cab(v, -6, 0, 4 * SEN(t * 5)); rosto(v, .4, .4 if t < .8 else 0, pisca(t, (.9,), .34)); B['raiz'].rotation_euler = (0, R(3 * SEN(t * 6)), 0)
    return pose


@cena('22', 37.01)
def c22():
    """Troca dia sim, dia não: os quadradinhos da semana."""
    fora(); B = bebedouro((0, -.10, 1.16), 1.05, fio=1.0); D = [vazio('dia', (-.50 + .25 * k, -.55, .62), esc=1.18) for k in range(5)]; [(tijolo('dqa', (0, 0, 0), (.19, .04, .26), massa('#FFFFFF' if k % 2 == 0 else '#B9C4CF', digital=0), .02, pai=d, torto=0, cortes=0), letras('S T Q Q S'.split()[k], (0, -.024, .072), .085, massa('#2B2733', digital=0), FONTE, (90, 0, 0), .004, d)) for k, d in enumerate(D)]; CK = [certo((-.50 + .25 * k, -.62, .58), .44) for k in (0, 2, 4)]; NA = [rolinho('nao', [(-.50 + .25 * k - .05, -.62, .58), (-.50 + .25 * k + .05, -.62, .58)], .015, massa('#6B7784', digital=0)) for k in (1, 3)]; T = beija((.60, -.20, 1.34), -50, e=.9, palp=.10); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.12), 60, (0, -.3, 1.0)))
    def pose(t):
        C(t); a = (.02, .28, .50, .72, .94); [surge(q, t, a[i * 2], .18, .44) for i, q in enumerate(CK)]; [esconde(q, t < a[i * 2 + 1]) for i, q in enumerate(NA)]; w = min(1, max(0, (t % .47) / .16)); nivel_b(B, .10 + .75 * w); voando(T, t, .58, -.20, 1.28); rosto(T, -.5, 0, .10)
    return pose


@cena('23', 38.34)
def c23():
    """Lava com água quente; o detergente é barrado na porta."""
    dia((.62, 2.34)); mesona(-.25, .60, 2.0); v = vo((-.18, .26, .02), 6, (.1, -.6), (12, 0, 0), {1: [(.34, -.16, .92), (.30, -.38, .94), (.20, -.52, .98)], -1: [(-.34, -.16, .92), (-.26, -.38, .92), (-.12, -.50, .94)]}, 'feliz'); B = bebedouro((.0, -.48, .72), .84, fio=0, liquido='#BFEAF7', nivel=.4); ch = vazio('chal', (.02, -.42, 1.62)); bolha('chc', [((0, 0, 0), (.17, .15, .13)), ((-.10, 0, .02), (-.27, 0, .09), .045, .028)], massa('#E0243C', digital=.1, brilho=.85), .010, 5, ch, mao=0); bola('cht', (0, 0, .14), .030, massa('#FFF6E4', digital=0), ch); rolinho('cha', [(.10, 0, .10), (.20, 0, .20), (.24, 0, .02), (.15, 0, -.06)], .020, massa('#2B2733', digital=0), ch); ch.scale = (1.15,) * 3; ch.rotation_euler = (0, R(-34), 0); ag = rolinho('ag', [(0, 0, 0), (-.03, 0, -.10), (-.03, 0, -.32)], .024, agua_m(), loc=(-.30, -.44, 1.52)); V_ = [bola('vap', (0, 0, 0), .06, vidro('#FFFFFF', .45, .9), seg=14) for _ in range(6)]; dt = vazio('det', (.56, -.44, .62)); bolha('dtc', [((0, 0, .06), (0, 0, .30), .098, .080), ((0, 0, .34), (0, 0, .42), .034, .026)], massa('#7CC75B', digital=0, brilho=.9), .009, 5, dt, mao=0); placa('DETERGENTE', (0, -.100, .17), .040, .22, .10, '#FFFFFF', '#2F7A3A', pai=dt); X = xis((.56, -.70, .86), .46); C = Cam((0, (0, -4.8, 1.50), (0, 0, 1.18), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); [(setattr(o, 'location', (-.10 + .10 * SEN(i * 2 + t * 3) + .04 * i, -.62, .95 + .75 * ((t * .8 + i / 6) % 1))), setattr(o, 'scale', (.05 + .06 * ((t * .8 + i / 6) % 1),) * 3), setattr(o, 'visible_shadow', False)) for i, o in enumerate(V_)]; ch.location.z = 1.62 + .012 * SEN(t * 9); ag.scale = (1 + .15 * SEN(t * 22), 1, 1); cab(v, 12, 0, 4 * SEN(t * 5)); k = vai(t, 1.25, 1.45, 0, 1); rosto(v, .1 + .6 * k, -.6 + .3 * k, pisca(t, (.8,), .34)); surge(X, t, 1.42, .22, .46); dt.rotation_euler = (0, R(12 * k * SEN(t * 26) * (t < 1.9)), 0)
    return pose


@cena('24', 40.66)
def c24():
    fora(); L = apelido('COPO|LIMPO', 2.16, -.30, .300); B = bebedouro((-.16, -.20, .60), 1.45, fio=0); T = beija((.54, -.35, 1.12), -66, e=1.05, palp=.06); BR_ = [brilhinho((x, -.8, z), .1) for x, z in ((-.40, 1.42), (.06, 1.52), (-.42, .86), (.12, .80), (-.60, 1.14))]; C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.18), 62, (0, -.3, 1.1)))
    def pose(t): C(t); cair(L, t, .52, .034); voando(T, t, .56, -.35, 1.10, .02); rosto(T, -.2, 0, pisca(t, (.6,), .06)); sobr_j(T, (.8, .8), (0, 0)); mao_j(T, 1, 0, -96 + 10 * SEN(t * 15), -20) if t > .7 else None; cintila(BR_, t, 1.8, .17)
    return pose


# ---------- 42,2 a 50,9 s: as formigas ----------
@cena('25', 42.21)
def c25():
    """Uma formiga descobre: gigante na tela, de mapa na mão, o bebedouro brilhando no olho."""
    mato(); galho((0, -.30, .50), 2.2, semente=7); F = formiga((-.10, -.36, .53), 0, 3.4, palp=.02, bone='#2D7FC1', mapa=True); B = bebedouro((.58, .60, 1.55), .60, fio=1.0); br = raios_luz(.95, 1.70, 9, .8, x=.58); C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.12), 62, (0, -.4, 1.0)))
    def pose(t): C(t); k = vai(t, .30, .46, 0, 1); anda_f(F, t, 22, 22, float(t < .32)); F['raiz'].location.x = -.10 - .5 * (1 - vai(t, 0, .32, 0, 1)); F['cabeca'].rotation_euler = (R(-8 * k), R(-14 * k), R(16 * k)); rosto(F, .8 * k, .5 * k, .02); F['tronco'].location.z = pulo(t, .46, .24, .05); gira_raios(br, t, .58, .95, 1.70, .8, k)
    return pose


@cena('26', 43.87)
def c26():
    """Contou pra outra, virou excursão: a fila com guia e bandeirinha."""
    fora(); H = ((-1.0, '#E0243C', dict(bone='#F4B92E')), (-.55, '#2D7FC1', dict(camera_=True)), (-.10, '#F28A1C', dict(mapa=True)), (.35, '#7A5BD0', dict(bone='#E0243C')), (.80, '#12A5A0', dict(camera_=True))); A = [formiga((0, -.78, .02), 0, 1.25, mochila=c, palp=.08, **k) for x, c, k in H]; A2 = [formiga((0, -.10, .56), 0, .95, mochila=c, palp=.08) for c in ('#F2668B', '#3FB56B', '#F4B92E', '#2D7FC1')]; tijolo('mur', (0, .05, .28), (3.6, .44, .54), massa('#F2B66B', digital=.5), .03); G = formiga((.34, -1.15, .02), 0, 1.75, mochila='#E0243C', palp=.06, bone='#2D7FC1'); bd = vazio('ban', (.09, -.02, .30), G['tronco']); rolinho('bdp', [(0, 0, -.14), (0, 0, .46)], .009, massa('#8A5A3C', digital=0), bd); placa('EXCURSÃO', (.0, 0, .50), .062, .36, .12, '#F4B92E', '#8A1E1E', pai=bd); C = Cam((0, (0, -4.8, 1.05), (0, 0, .72), 58, (0, -.9, .4)))
    def pose(t):
        C(t)
        for i, (f, h) in enumerate(zip(A, H)): f['raiz'].location.x = (h[0] + .42 * t + 1.35) % 2.7 - 1.35; anda_f(f, t + i * .13, 20, 26); rosto(f, .3, .1, pisca(t, (.5 + .3 * i,), .08))
        for i, f in enumerate(A2): f['raiz'].location.x = (-1.1 + .62 * i + .36 * t + 1.35) % 2.7 - 1.35; anda_f(f, t + i * .2, 20, 26)
        G['raiz'].location.x = -.62 + .52 * t; anda_f(G, t, 20, 26); bd.rotation_euler = (0, R(10 * SEN(t * 8)), 0); rosto(G, .2, .2, pisca(t, (.8,), .06))
    return pose


@cena('27', 45.88)
def c27():
    fora(); v = vo((-.30, .22, .02), 14, (.4, .7), (-10, 0, 0), {1: [(.36, -.12, 1.10), (.44, -.26, 1.36), (.40, -.32, 1.62)], -1: CINT[-1]}, 'feliz'); B = bebedouro((.30, -.28, .78), .98, fio=1.8); c = copinho((.30, -.28, 1.72), 1.35); D = respingo(10, (.30, -.28, 1.80), .5, .018, 4, .9); fz = [formiga((.30, -.36, 2.10 + .22 * i), 0, .52, mochila=h, palp=.04) for i, h in enumerate(('#E0243C', '#2D7FC1'))]; [setattr(f['raiz'], 'rotation_euler', (0, R(90), 0)) for f in fz]; C = Cam((0, (0, -4.9, 1.50), (0, 0, 1.30), 60, (0, -.2, 1.3)))
    def pose(t): C(t); k = cai(t, .70, .30); u = vai(t, .0, .55, 0, 1); c.location.z = 1.72 + .10 * (1 - k); c.location.x = .30 - .16 * (1 - u); espirra(D, t, .86, .5); [setattr(q, 'rotation_euler', (R(-5 * (1 - k)), 0, 0)) for s, q in v['bracos'].items() if s == 1]; cab(v, -10, 0, 3 * SEN(t * 5)); rosto(v, .4, .7 if t < 1.3 else 0, pisca(t, (1.2,), .32)); [(setattr(f['raiz'].location, 'z', 2.16 + .22 * i - .05 * t), anda_f(f, t, 20, 24, float(t < 1.0))) for i, f in enumerate(fz)]
    return pose


@cena('28', 47.82)
def c28():
    """De cima do fio: as formigas freiam na beira da água."""
    mato(); rolinho('fg', [(-.02, 0, 3.4), (0, 0, 1.0), (0, 0, -.2)], .026, massa('#6B7784', digital=0)); c = copinho((0, 0, .72), 4.6); F = [formiga((0, 0, 0), 0, 1.30, mochila=h, palp=p, **k) for h, p, k in (('#E0243C', 0, dict(bone='#2D7FC1')), ('#2D7FC1', 0, dict(camera_=True)), ('#F28A1C', .06, dict(mapa=True)))]; [setattr(f['raiz'], 'rotation_euler', (0, R(90), 0)) for f in F]; su = [bola('suor', (0, 0, 0), .020, agua_m(), seg=12) for _ in range(3)]; C = Cam((0, (0, -4.6, 1.55), (0, 0, 1.36), 60, (0, -.2, 1.3)))
    def pose(t):
        C(t)
        for i, f in enumerate(F): k = vai(t, 0, .34 + .10 * i, 0, 1); f['raiz'].location = ((-.10, .16, -.16)[i], -.14, 1.36 + .44 * i + .55 * (1 - k) - .05 * max(0, 1 - abs(t - .44 - .1 * i) / .12)); anda_f(f, t, 26, 26, float(k < 1)); rosto(f, .3, -.3, 0); f['cabeca'].rotation_euler = (0, R(-10 * (k >= 1)), 0)
        for i, o in enumerate(su): u = max(0, t - .5 - .08 * i) * 1.6; o.location = (.16 + .16 * u + .04 * i, -.40, 1.45 + .35 * u - .5 * u * u); o.hide_render = not 0 < u < .9
    return pose


@cena('29', 49.06)
def c29():
    """O fosso do castelo: o copinho é a muralha, água em volta, a formiga na boia."""
    mato(); L = apelido('FOSSO DO|CASTELO', 2.16, -.30, .270); prato('foss', (0, -.35, .05), 1.02, .08, massa('#3FA9DC', digital=.2, brilho=.95), r2=1.04, chanfro=.01); prato('ilha', (0, -.10, .10), .52, .10, massa('#7CC75B', digital=.5), chanfro=.03); castelo((0, .05, .14), 1.50); B = bebedouro((0, -.42, .30), .46, fio=0, flores=3); bo = vazio('boia', (-.52, -.98, .12)); rolinho('boi', [(CO(a) * .13, SI(a) * .13, .03) for a in [k * M.tau / 20 for k in range(20)]], .045, massa('#F2668B', digital=0, brilho=.8), bo, fechado=True); f = formiga((.02, 0, .0), 0, .95, bo, mochila='#E0243C', palp=.04, bone='#F4B92E'); F2 = [formiga((x, -1.22, .10), -20, .95, mochila=h, palp=.04) for x, h in ((.52, '#2D7FC1'), (.84, '#F28A1C'))]; w = placa('PROIBIDO|FORMIGA', (.47, -.62, .60), .082, .50, .26, '#FFF6E4', '#E0243C'); rolinho('plp', [(.47, -.60, .48), (.47, -.60, .05)], .018, massa('#8A5A3C', digital=0)); C = Cam((0, (0, -4.9, 1.50), (0, 0, 1.08), 62, (0, -.6, .7)))
    def pose(t): C(t); cair(L, t, .60, .026); bo.location = (-.55 + .05 * SEN(t * 3), -.98, .12 + .018 * SEN(t * 6)); bo.rotation_euler = (R(4 * SEN(t * 5)), R(5 * SEN(t * 4)), 0); rosto(f, .5, .4, pisca(t, (.9,), .04)); [(rosto(q, -.4, .5, .04), setattr(q['tronco'].location, 'z', pulo(t, .7 + .2 * i, .26, .07))) for i, q in enumerate(F2)]
    return pose


# ---------- 50,9 a 61,3 s: o Vigia e a filial ----------
@cena('30', 50.91)
def c30():
    """Beija-flor é bravo: esgrima de bico."""
    mato(); A = beija((-.52, -.25, 1.10), 62, e=1.45, palp=.34); B = beija((.52, -.25, 1.10), -62, e=1.45, cor_='vigia', palp=.44); E_ = estrela((0, -.80, 1.06), .001, '#FFD23C', 9); C = Cam((0, (0, -4.8, 1.30), (0, 0, 1.14), 60, (0, -.4, 1.1)))
    def pose(t):
        C(t); c = SEN(t * 17); k = max(0, c); g = 1 - vai(t, 0, .26, 0, 1)
        for q, s, f in ((A, -1, 0), (B, 1, .5)): voando(q, t, s * (.60 + .7 * g - .07 * k), -.25, 1.08 + .05 * SEN(t * 9 + f * 6), .01, f); q['raiz'].rotation_euler = (R(6 * SEN(t * 13 + f)), 0, R(-s * 62)); sobr_j(q, (-.5, -.5), (24, -24)); rosto(q, 0, 0, .34)
        E_.scale = (.24 * k + .001,) * 3; E_.location.z = 1.06 + .10 * SEN(t * 9); esconde(E_, k < .35)
    return pose


@cena('31', 52.46)
def c31():
    """O Vigia no galho: óculos escuro, crachá, ponto na orelha."""
    fora(); galho((0, -.20, .74), 2.0, semente=9); e = 1.75; T = beija(pouso(0, -.22, .74, e), 0, e=e, cor_='vigia', palp=.40, pes=True); pousa_b(T, .55); oc = oculos_sol(T['cabeca'], -.158, .072, 1.12) or None; cr = vazio('crc', (0, -.150, -.090), T['tronco'], esc=.52); tijolo('cra', (0, 0, 0), (.40, .02, .24), massa('#FFFFFF', digital=0), .02, pai=cr, torto=0, cortes=0); letras('SEGURANÇA', (0, -.014, 0), .075, massa('#E0243C', digital=0), FONTE, (90, 0, 0), .006, cr); rolinho('pto', [(.150, .02, .08), (.175, -.03, .02), (.160, -.05, -.06), (.170, -.03, -.12)], .009, massa('#FFF6E4', digital=0), T['cabeca']); B = bebedouro((-.58, .35, 1.42), .62, fio=1.2); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.24), 62, (0, -.4, 1.2)))
    def pose(t): C(t); m = -34 * vai(t, .25, .42, 0, 1) + 68 * vai(t, .95, 1.12, 0, 1) - 34 * vai(t, 1.55, 1.70, 0, 1); cab(T, 0, 0, m); T['raiz'].scale = (e, e, e * (1 + .02 * SEN(t * 6))); mao_j(T, -1, -60 + 4 * SEN(t * 6), -24, 74); mao_j(T, 1, -60 + 4 * SEN(t * 6), 24, -74)
    return pose


@cena('32', 54.48)
def c32():
    """Todo mundo correndo: três voando de um lado para o outro e o Vigia atrás."""
    fora(); B = bebedouro((0, .30, 1.05), .95, fio=1.2); A = [beija((0, 0, 0), 0, e=.95, cor_=c, palp=0, leve=True) for c in ('verde', 'azul', 'roxo')]; V = beija((0, 0, 0), 0, e=1.30, cor_='vigia', palp=.44, leve=True); po = poeira([(0, 0), (0, 0), (0, 0)]); PN_ = lascas(8, ('#19B07F', '#1FA8D8', '#8A4FD0'), .030, 8); C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.18), 58, (0, -.4, 1.2)))
    def pose(t):
        C(t); v = t < .92; u = t / .92 if v else (t - .92) / .86; d = 1 if v else -1
        for i, q in enumerate(A): x = d * (-1.0 - .1 * i + 3.4 * u - .34 * i); voando(q, t, x, -.30 - .14 * i, (1.62, 1.26, .92)[i] + .10 * SEN(t * 16 + i * 2), 0, i); q['raiz'].rotation_euler = (0, R(d * 14), R(d * 58)); rosto(q, -.4 * d, .1, 0); bico_b(q, 26)
        x = d * (-2.1 + 3.4 * u); voando(V, t, x, -.36, 1.26, .02); V['raiz'].rotation_euler = (0, R(d * 18), R(d * 58)); sobr_j(V, (-.6, -.6), (26, -26)); voa(PN_, t, (x + d * .5, -.6, 1.3), 1.4, 1.6, True); [setattr(q[0], 'location', Vector((x - d * (.3 + .2 * i), -.36, 1.2 + .1 * SEN(t * 20 + i)))) or setattr(q[0], 'scale', (.9 * abs(SEN(t * 12 + i)) + .001,) * 3) for i, q in enumerate(po)]
    return pose


@cena('33', 56.26)
def c33():
    """A vó na ponta do pé, escondida, com o segundo bebedouro."""
    fora(); v = vo((-.6, .10, .02), 40, (.5, .1), (0, 0, 0), {1: [(.34, -.18, .92), (.30, -.42, 1.04), (.20, -.54, 1.16)], -1: [(-.32, -.18, .92), (-.22, -.42, 1.02), (-.02, -.54, 1.12)]}, 'reta'); B = bebedouro((.10, -.62, 1.04), .85, v['raiz'], fio=0, base='#7A5BD0'); X = [beija((x, .40, z), v_, e=.75, cor_=c, palp=.10, leve=True) for x, z, v_, c in ((.62, 1.80, -40, 'azul'), (.30, 2.02, -20, 'roxo'))]; mt = bolha('moita', [((x, -.95, .12 + dz), (.24, .16, .20)) for x, dz in ((-.75, 0), (-.40, .04), (.0, -.02), (.42, .05), (.78, 0))], massa('#4FA45A', digital=.7, brilho=.2), .024, 5, None, mao=.03); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.14), 60, (0, -.2, 1.1)))
    def pose(t): C(t); s = int(t * 5.5); v['raiz'].location = (-.72 + .075 * s, .10, .02 + .035 * (s % 2)); anda_vo(v, t, 17, 20); cab(v, 0, 0, -46 if .75 < t < 1.25 else 0); rosto(v, -.6 if .75 < t < 1.25 else .3, 0, pisca(t, (1.5,), .30)); [voando(q, t, x, .40, z, .03, i) for i, (q, (x, z)) in enumerate(zip(X, ((.60, 1.80), (.26, 2.04))))]; B['raiz'].rotation_euler = (0, R(5 * SEN(t * 9)), 0)
    return pose


@cena('34', 58.24)
def c34():
    """A quina da casa no meio: de um lado o Vigia, do outro a festa."""
    mato(); q = vazio('quina', (0, -.15, 0)); tijolo('qp', (0, .2, 1.10), (.30, 1.1, 2.24), massa('#FFE3A3', digital=.7), .03, pai=q); tijolo('qb', (0, .2, .30), (.32, 1.12, .62), massa('#1F8FA3', digital=.6), .02, pai=q); [tijolo('qt', (0, .15, 2.28 + .06 * i), (.52 - .10 * i, 1.25, .08), massa(('#C8603A', '#D9764C')[i % 2], digital=.4), .02, pai=q) for i in range(2)]; galho((-.66, -.30, .98), .9, semente=3, folhas_=3); V = beija(pouso(-.52, -.32, .98, 1.15), 0, e=1.15, cor_='vigia', palp=.40, pes=True); pousa_b(V, .6); B = bebedouro((.56, -.20, .95), .85, base='#7A5BD0', fio=1.4); F_ = [beija((0, 0, 0), v_, e=.66, cor_=c, palp=.04, leve=True) for v_, c in ((50, 'verde'), (-50, 'azul'), (-20, 'roxo'))]; hh = [chapeu(f['cabeca'], .19, .60, c) for f, c in zip(F_, ('#F4B92E', '#F2668B', '#12A5A0'))]; NT = notas(3); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.20), 58, (0, -.3, 1.1)))
    def pose(t): C(t); cab(V, 0, 0, -30 + 26 * (int(t * 2.2) % 2)); rosto(V, -.5, 0, pisca(t, (.7,), .40)); sobr_j(V, (-.3, .4), (10, 10)); [voando(f, t, x, -.40, z + .06 * abs(SEN(t * 9 + i)), .02, i) for i, (f, (x, z)) in enumerate(zip(F_, ((.30, 1.02), (.80, 1.06), (.58, 1.78))))]; sobe_notas(NT, t, .42, -.6, 1.85, .7, .35)
    return pose


@cena('35', 60.22)
def c35():
    fora(); L = apelido('FILIAL', 2.18, -.30, .380); B = bebedouro((0, -.10, .82), 1.15, base='#7A5BD0', fio=0); ft = [rolinho('fita', [(s * .02, -.50, .98), (s * .40, -.52, 1.00), (s * .95, -.50, 1.10)], .040, massa('#E0243C', digital=0, brilho=.7)) for s in (1, -1)]; T = beija((.40, -.55, 1.40), -30, e=.95, palp=.06); cf = particulas(26, [massa(h, digital=0) for h in ('#F4B92E', '#F2668B', '#12A5A0', '#7A5BD0', '#FFFFFF')], (.030, .008, .020), ((-.9, .9), (-.9, 0), (0, 1)), 5); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.24), 62, (0, -.3, 1.1)))
    def pose(t):
        C(t); cair(L, t, .06, .030); k = vai(t, .45, .75, 0, 1); [setattr(o, 'rotation_euler', (0, R(s * 58 * k), 0)) for o, s in zip(ft, (1, -1))]; [setattr(o.location, 'z', -.40 * k) for o in ft]; voando(T, t, .44, -.55, 1.38, .02); rosto(T, -.2, -.1, .06)
        for i, (o, x, y, z, f) in enumerate(cf): u = max(0, t - .45); o.location = (x, y - .2, 2.5 - 1.6 * u - .9 * f); o.rotation_euler = (t * 8 + f * 6, t * 6, f * 5); o.hide_render = t < .45
    return pose


# ---------- 61,3 a 78,8 s: o gato, o camarote, o tira-gosto ----------
@cena('36', 61.33)
def c36():
    """O Petisco sobe do rodapé da tela, olho grudado lá em cima."""
    fora(); g = gato((0, -.35, -.9), 0, (0, .8), (-12, 0, 0), palp=.10); g['raiz'].scale = (2.25,) * 3; T = [beija((0, 0, 0), 30, e=.62, cor_=c, palp=.12, leve=True) for c in ('verde', 'azul')]; ln = linguinha(g); mr = tijolo('mure', (0, -.95, .16), (3.4, .30, .62), massa('#F2B66B', digital=.5), .03); C = Cam((0, (0, -4.7, 1.40), (0, 0, 1.16), 60, (0, -.5, 1.1)))
    def pose(t):
        C(t); k = cai(t, .10, .5); g['raiz'].location.z = -1.30 + .78 * k; [voando(q, t, (-.35, .40)[i] + .20 * SEN(t * 3 + i * 2), -.2, (2.12, 1.96)[i], .03, i) for i, q in enumerate(T)]; x = SEN(t * 3); cab(g, -10, 0, -14 * x); rosto(g, .55 * x, .75, pisca(t, (1.5,), .08)); orelhas_g(g, .1); ln.hide_render = not 1.05 < t < 1.75; ln.scale = (1, 1, 1 + .2 * SEN(t * 18))
    return pose


@cena('37', 63.33)
def c37():
    """De guardanapo no pescoço, garfo e faca, embaixo do bebedouro."""
    fora(); g = gato((0, -.20, .02), 0, (0, .7), (-14, 0, 0), palp=.16); g['raiz'].scale = (1.75,) * 3; guardanapo(g['raiz'], (0, -.120, .395), 1.35); B = bebedouro((0, -.10, 1.62), .78, fio=.9); T = beija((.46, -.15, 1.78), -40, e=.66, palp=.04); ga = vazio('garf', (-.40, -.62, .40), esc=1.5); rolinho('gfc', [(0, 0, -.12), (0, 0, .12)], .015, inox(), ga); rolinho('gfb', [(-.036, 0, .17), (-.030, 0, .12), (.030, 0, .12), (.036, 0, .17)], .011, inox(), ga); [rolinho('gfd', [(x, 0, .12), (x, 0, .24)], .009, inox(), ga) for x in (-.036, 0, .036)]; fc = vazio('faca', (.40, -.62, .40), esc=1.5); rolinho('fcc', [(0, 0, -.12), (0, 0, .04)], .016, massa('#E0243C', digital=0), fc); bolha('fcl', [((0, 0, .06), (.01, 0, .24), .026, .014)], inox(), .007, 3, fc, mao=0).scale = (1, .3, 1); prato('ptg', (0, -.78, .05), .26, .03, massa('#FFFFFF', digital=0, brilho=.8), r2=.30, chanfro=.008); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.10), 60, (0, -.3, 1.0)))
    def pose(t): C(t); b = abs(SEN(t * 8)); [setattr(o.location, 'z', .40 + .09 * b) for o in (ga, fc)]; ga.rotation_euler = (0, R(8), 0); fc.rotation_euler = (0, R(-8), 0); voando(T, t, .46, -.15, 1.72, .03); rosto(T, -.2, -.7, .04); cab(g, -12 + 4 * SEN(t * 5), 0, 0); rosto(g, .2 * SEN(t * 2.5), .7 if t < 1.5 else 0, pisca(t, (1.45,), .16) if t < 1.6 else (.16, .75)); rabo_gt(g, t, 6, 12)
    return pose


@cena('38', 65.92)
def c38():
    """A vó puxa a corda e o boteco sobe; o gato acompanha com a cabeça."""
    fora(); v = vo((-.52, .22, .02), 26, (.4, .6), (-8, 0, 0), {1: [(.34, -.16, 1.04), (.32, -.36, 1.18), (.20, -.46, 1.34)], -1: [(-.30, -.18, .96), (-.18, -.40, .96), (.08, -.50, 1.02)]}, 'reta'); cd = rolinho('cord', [(-.40, -.22, 1.0), (-.34, -.20, 1.6), (-.05, -.1, 2.75), (.38, -.1, 2.75)], .014, massa('#C98544', digital=0)); B = bebedouro((.38, -.20, 1.05), .90, fio=1.8); g = gato((.42, -.62, .02), -12, (0, .8), (-10, 0, 0), palp=.10); g['raiz'].scale = (1.20,) * 3; guardanapo(g['raiz'], (0, -.120, .395), 1.1); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.18), 60, (0, -.2, 1.0)))
    def pose(t): C(t); s = min(3, int(t / .30)) + min(1, (t % .30) / .16) if t < 1.2 else 4; z = 1.00 + .235 * s; B['raiz'].location.z = z; B['raiz'].rotation_euler = (0, R(4 * SEN(t * 11)), 0); a = max(0, SEN(t * M.tau / .30)); [setattr(q, 'rotation_euler', (R(14 * a), 0, 0)) for q in v['bracos'].values()]; cab(v, -8, 0, 0); rosto(v, .4, .6, .30); cab(g, -8 - 9 * s, 0, 0); rosto(g, 0, .8, .06); g['raiz'].location.z = .02 + .02 * s
    return pose


@cena('39', 67.29)
def c39():
    """Longe do muro, longe da janela: o bebedouro anda e as setas abrem distância."""
    fora(); mu = tijolo('muro', (-.86, -.10, .55), (.40, 1.0, 1.10), massa('#C98A6A', digital=.7), .03); [tijolo('mtj', (-.86, -.62, .14 + .19 * k), (.38, .02, .16), massa('#B5714F', digital=.4), .012, torto=0, cortes=0) for k in range(5)]; jw = vazio('jan', (.80, -.10, 1.30)); tijolo('jmo', (0, 0, 0), (.62, .10, .86), massa('#FFFFFF', digital=.2), .03, pai=jw); tijolo('jvi', (0, -.04, 0), (.50, .04, .74), massa('#A9E0F5', digital=0, brilho=.95), .01, pai=jw, torto=0, cortes=0); tijolo('jcr', (0, -.07, 0), (.04, .02, .74), massa('#FFFFFF', digital=0), .004, pai=jw, torto=0, cortes=0); jw.rotation_euler = (0, 0, R(-24)); B = bebedouro((0, -.30, 1.30), .90, fio=1.6); S_ = []
    for s in (1, -1): q = vazio('seta', (s * .30, -.55, 1.02)); m = massa('#E0243C', digital=0); rolinho('stc', [(-s * .10, 0, 0), (s * .06, 0, 0)], .026, m, q); prato('stp', (s * .11, 0, 0), .065, .11, m, q, r2=.003, rot=(0, s * 90, 0), chanfro=.003); S_.append(q)
    g = gato((-.40, -.80, .02), 24, (.2, .7), (-10, 0, 0), palp=.40); g['raiz'].scale = (1.0,) * 3; C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.16), 58, (0, -.3, 1.1)))
    def pose(t): C(t); x = -.36 + .36 * vai(t, .05, .35, 0, 1) + .34 * vai(t, .72, .95, 0, 1) - .34 * vai(t, 1.10, 1.40, 0, 1); B['raiz'].location.x = x; B['raiz'].rotation_euler = (0, R(5 * SEN(t * 9)), 0); surge(S_[1], t, .22, .2); surge(S_[0], t, 1.22, .2); cab(g, -12, 0, 26 * x); rosto(g, .6 * x + .3, .7, .40)
    return pose


@cena('40', 69.14)
def c40():
    """Passarinho não vê vidro: a cara achatada na janela, escorregando."""
    mato(); jw = vazio('jan', (0, -.95, 1.20)); [tijolo('jmo', p, s, massa('#FFFFFF', digital=.2), .03, pai=jw, torto=0, cortes=0) for p, s in (((-.80, 0, 0), (.14, .10, 2.6)), ((.80, 0, 0), (.14, .10, 2.6)), ((0, 0, .98), (1.7, .10, .14)), ((0, 0, -.92), (1.7, .10, .14)))]; [lamina('ref', (x, -.03, z), (w, .004, 1.1), vidro('#FFFFFF', .30, 1), jw, (0, 22, 0)) for x, z, w in ((-.42, .30, .11), (-.22, .30, .045))]; T = beija((0, -.30, 1.2), 0, e=1.7, palp=.05); E_ = estrela((0, -.72, 1.30), .001, '#FFD23C', 9); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.18), 60, (0, -.7, 1.2)))
    def pose(t):
        C(t); b = t > .52; k = min(1, t / .52); T['raiz'].location = (0, 1.1 - 1.35 * k, 1.18 + .10 * SEN(k * M.pi)) if not b else (.02, -.40, 1.18 - .30 * max(0, t - .80)); s = .55 + 1.15 * k if not b else 1.72; T['raiz'].scale = (s * (1.10 if b else 1), s * (.42 if b else 1), s * (.96 if b else 1)); bate_b(T, t, not b)
        if b: mao_j(T, 1, 0, -14, 0); mao_j(T, -1, 0, 14, 0); a = t * 8; rosto(T, .6 * CO(a), .6 * SEN(a), .10); cab(T, 0, 12, 0); T['bico']['cima'].rotation_euler = (0, 0, R(70)); T['bico']['baixo'].rotation_euler = (0, 0, R(70))
        else: rosto(T, 0, 0, .02); cab(T, 0, 0, 0); bico_b(T, 0)
        surge(E_, t, .52, .14, .34 * (1 - vai(t, .70, .90, 0, 1)) + .001)
    return pose


@cena('41', 70.85)
def c41():
    mato(); L = apelido('CAMAROTE', 2.26, -.30, .290); B = bebedouro((0, -.20, 1.20), .95, fio=0); prato('pal', (0, -.25, 1.05), .92, .08, massa('#E0243C', digital=.3), r2=.95, chanfro=.02); rolinho('pc', [(0, -.25, 1.0), (0, -.25, 0)], .07, massa('#8A5A3C', digital=.4)); PO = [prato('ptc', (x, -.95, 1.24), .020, .34, ouro(), chanfro=.004) for x in (-.62, -.20, .20, .62)]; [bola('pbo', (x, -.95, 1.43), .036, ouro(), seg=14) for x in (-.62, -.20, .20, .62)]; [rolinho('pcd', [(a, -.95, 1.37), ((a + b) / 2, -.98, 1.27), (b, -.95, 1.37)], .022, massa('#8A1E3A', digital=0)) for a, b in ((-.62, -.20), (-.20, .20), (.20, .62))]; F_ = [beija((s * .52, -.35, 1.42), -s * 16, e=1.0, cor_=c, palp=.2) for s, c in ((-1, 'verde'), (1, 'azul'))]; [oculos_sol(f['cabeca'], -.158, .072, 1.10) for f in F_]; g = gato((0, -.75, .02), 0, (0, .8), (-16, 0, 0), palp=.24); g['raiz'].scale = (.95,) * 3; C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.22), 60, (0, -.4, 1.2)))
    def pose(t): C(t); cair(L, t, .40, .028); [(voando(f, t, s * .54, -.35, 1.46, .02, i), cab(f, 0, 0, 10 * SEN(t * 4 + i))) for i, (f, s) in enumerate(zip(F_, (-1, 1)))]; cab(g, -18, 6 * SEN(t * 4), 0); rosto(g, 0, .8, .24); rabo_gt(g, t, 4, 10)
    return pose


@cena('42', 72.32)
def c42():
    """E o tira-gosto? O freguês com o pratinho vazio."""
    fora(); T = beija((0, -.20, 1.05), 0, e=1.85, palp=(.10, .34)); pr = vazio('prv', (.34, -.62, .74)); prato('prt', (0, 0, 0), .19, .03, massa('#FFFFFF', digital=0, brilho=.8), pr, r2=.22, chanfro=.008); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.16), 62, (0, -.4, 1.1)))
    def pose(t): C(t); voando(T, t, -.05, -.20, 1.05, .02); mao_j(T, 1, -40, 26 + 8 * SEN(t * 14), -40); T['borrao'][0].hide_render = True; rosto(T, 0, 0, (.10, .34)); sobr_j(T, (1.2, -.2), (0, 0)); cab(T, 0, 12, 0); pr.location.z = .74 + .03 * SEN(t * 14); pr.rotation_euler = (R(24), R(8 * SEN(t * 14)), 0)
    return pose


@cena('43', 73.35)
def c43():
    """Mosquitinho no ar, bico certeiro."""
    mato(); T = beija((-.34, -.25, 1.10), 44, e=1.55, palp=.10); Q = [mosquito_b((0, 0, 0), 2.1) for _ in range(3)]; E_ = estrela((0, 0, 0), .001, '#FFD23C', 7); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.16), 60, (0, -.4, 1.1)))
    H = ((.46, 1.55, .46), (.52, 1.10, .92), (.40, .82, 1.32))
    def pose(t):
        C(t); i0 = next((i for i, h in enumerate(H) if t < h[2]), 2); h = H[i0]; k = max(0, 1 - abs(t - h[2]) / .12); voando(T, t, -.36 + .22 * k, -.30, 1.06 + (h[1] - 1.12) * .7 * vai(t, h[2] - .36, h[2] - .08, 0, 1), .01); rosto(T, .4, (h[1] - 1.1) * 1.4, .10 if k < .4 else .5); bico_b(T, 24 * k); e_ = 0
        for i, (q, g) in enumerate(zip(Q, H)): q.location = (g[0] + .06 * SEN(t * 9 + i * 2), -.55, g[1] + .05 * SEN(t * 13 + i)); q.rotation_euler = (0, 0, R(-30 + 20 * SEN(t * 7 + i))); _some(q, t >= g[2]); a = 1 - abs(t - g[2] - .04) / .10; e_ = max(e_, a); a > 0 and setattr(E_, 'location', (g[0] - .06, -.72, g[1]))
        E_.scale = (max(.001, .20 * e_),) * 3; esconde(E_, e_ <= .05)
    return pose


@cena('44', 74.99)
def c44():
    """O veneno aposentado: mala, chapéu, bengala e tchau."""
    fora(); Z = spray((.12, -.55, .02), 1.75); chapeu(Z['raiz'], .50, .62, '#8A5A3C', '#F4B92E', y=.0); ml = mala((-.44, -.62, .02), 1.05); bg = rolinho('beng', [(.42, -.70, .02), (.42, -.70, .52), (.46, -.70, .60), (.53, -.70, .56)], .020, massa('#8A5A3C', digital=0)); rl = placa('APOSENTADO', (-.40, 1.44, 1.72), .125, .92, .24, '#F4B92E', '#8A1E1E', prego=True); v = vo((.56, .42, .02), -20, (-.4, -.3), (6, 0, 0), {1: CINT[1], -1: [(-.36, -.10, .94), (-.44, -.20, 1.16), (-.42, -.24, 1.36)]}, 'feliz'); F_ = [beija((x, .2, z), 20, e=.62, cor_=c, palp=0, leve=True) for x, z, c in ((-.55, 1.42, 'verde'), (-.20, 1.62, 'azul'))]; C = Cam((0, (0, -5.0, 1.35), (0, 0, 1.02), 60, (0, -.3, .8)))
    def pose(t): C(t); w = -.16 * max(0, t - .9); s = .03 * abs(SEN(t * 9)) * (t > .9); Z['raiz'].location = (.12 + w, -.55, .02 + s); Z['raiz'].rotation_euler = (0, R(4 * SEN(t * 9) * (t > .9)), 0); ml.location = (-.44 + w, -.62, .02 + s); bg.location.x = w; bg.rotation_euler = (0, 0, 0); rosto(Z, -.4 if t > .9 else 0, 0, pisca(t, (.6, 1.5), .50)); v['bracos'][-1].rotation_euler = (0, R(14 * SEN(t * 11)), 0); cab(v, 6, 0, 0); rosto(v, -.4, -.4, pisca(t, (1.2,), .32)); [voando(f, t, (-.55, -.18)[i], .2, (1.36, 1.58)[i], .03, i) for i, f in enumerate(F_)]
    return pose


@cena('45', 77.15)
def c45():
    dia(None); L = apelido('PORÇÃO|DA CASA', 2.14, -.30, .285); mesona(-.30, .62, 2.0); g = vazio('porc', (0, -.42, .64)); prato('pfa', (0, 0, .02), .38, .04, massa('#FFFFFF', digital=0, brilho=.8), g, r2=.46, chanfro=.012); [bolha('alf', [((CO(a) * .30, SI(a) * .26, .055), (.13, .11, .028))], massa(('#7CC75B', '#8FD46B')[i % 2], digital=0), .014, 3, g, mao=0) for i, a in enumerate([k * M.tau / 7 for k in range(7)])]; Q = []
    for i, (x, y) in enumerate(((-.20, -.06), (.0, -.12), (.20, -.06), (-.10, .10), (.11, .10))): q = vazio('esp', (x, y, .09), g); mosquito_b((0, 0, .06), 1.75, q); rolinho('pal', [(0, .02, 0), (0, .02, .30)], .006, massa('#E9C08A', digital=0), q); bola('aze', (0, .02, .26), .030, massa('#7FA83B', digital=0, brilho=.85), q, seg=14); Q.append(q)
    T = beija((0, .20, 1.36), 0, e=1.10, palp=.04); guardanapo(T['tronco'], (0, -.110, .010), .9); C = Cam((0, (0, -4.8, 1.70), (0, 0, 1.24), 60, (0, -.3, 1.0)))
    def pose(t): C(t); cair(L, t, .40, .026); [surge(q, t, .03 + .05 * i, .2) for i, q in enumerate(Q)]; voando(T, t, 0, .20, 1.36, .02); rosto(T, .4 * SEN(t * 6), -.7, .04); bico_b(T, 16 * abs(SEN(t * 7)))
    return pose


@cena('46', 78.82)
def c46():
    """Boteco cheio."""
    fora(True); toldo((0, .55, 2.06), 1.45); B = bebedouro((0, -.10, 1.02), 1.0, fio=0); prato('bal', (0, -.15, .80), .90, .08, massa('#A9623F', digital=.4), r2=.94, chanfro=.02); prato('bab', (0, -.15, .42), .70, .72, massa('#E0243C', digital=.3), r2=.86, chanfro=.03); A = [beija((x, y, z), v_, e=.80, cor_=c, palp=p, leve=True) for x, y, z, v_, c, p in ((-.58, -.45, 1.12, 46, 'verde', .06), (.58, -.45, 1.12, -46, 'roxo', .06), (-.34, -.70, 1.62, 20, 'azul', .10), (.36, -.70, 1.66, -20, 'vigia', .30))]; LZ = [bola('lz', (-.80 + .2 * i, -.05, 1.98 - .06 * SEN(i / 8 * M.pi)), .034, emissao(('#FFE27A', '#FF7E9A', '#7FE3C0', '#8FC8FF')[i % 4], 1.7), seg=12) for i in range(9)]; F2 = [formiga((x, -1.0, .02), v_, .95, mochila=h, palp=.06) for x, v_, h in ((-.45, 10, '#2D7FC1'), (.42, 170, '#F28A1C'))]; NT = notas(3, '#FFFFFF'); C = Cam((0, (0, -5.0, 1.50), (0, 0, 1.24), 58, (0, -.3, 1.1)))
    def pose(t): C(t); P_ = ((-.58, 1.12), (.58, 1.12), (-.34, 1.60), (.36, 1.64)); [(voando(q, t, P_[i][0], q['raiz'].location.y, P_[i][1] + .05 * abs(SEN(t * 8 + i)), .02, i), cab(q, 0, 10 * SEN(t * 8 + i), 0)) for i, q in enumerate(A)]; [setattr(o, 'hide_render', (i + int(t * 5)) % 3 == 0) for i, o in enumerate(LZ)]; sobe_notas(NT, t, -.10, -.9, 1.85, .8, .4); [setattr(f['tronco'].location, 'z', .06 * abs(SEN(t * 9 + i))) for i, f in enumerate(F2)]
    return pose


@cena('47', 80.22)
def c47():
    """Ninguém brigando: o Ligeirinho e o Vigia brindam, asa no ombro."""
    fora(True); A = beija((-.34, -.25, 1.05), 16, e=1.40, palp=.10); B = beija((.36, -.25, 1.05), -16, e=1.40, cor_='vigia', palp=.24); ca = [copo((0, 0, 0), .72, h, canudo=False) for h in ('#F3FBFF', '#F3FBFF')]; E_ = estrela((0, -.92, 1.05), .001, '#FFFFFF', 7); HE = coracao((0, -.5, 1.98), .001); C = Cam((0, (0, -4.8, 1.35), (0, 0, 1.18), 62, (0, -.4, 1.1)))
    def pose(t): C(t); k = vai(t, .10, .38, 0, 1); [(voando(q, t, s * .36, -.25, 1.05, .02, i), mao_j(q, -s, -46, s * 10, s * 70 * k)) for i, (q, s) in enumerate(((A, -1), (B, 1)))]; [setattr(q, 'hide_render', True) for q in (A['borrao'][0], B['borrao'][1])]; [setattr(c, 'location', (s * (.20 - .10 * k), -.86, .84 + .10 * k)) for c, s in zip(ca, (-1, 1))]; [setattr(c, 'rotation_euler', (0, R(-s * 12 * k), 0)) for c, s in zip(ca, (-1, 1))]; surge(E_, t, .38, .14, .16 * (1 - vai(t, .52, .70, 0, 1)) + .001); HE.scale = (max(.001, 1.5 * cai(t, .45, .24)),) * 3; _some(HE, t < .45); rosto(A, .4, 0, .10); rosto(B, -.4, 0, .24); sobr_j(B, (.3, .3), (-10, 10))
    return pose


# ---------- 81,4 a 94,4 s: a noite gelada, o enterro ----------
@cena('48', 81.44)
def c48():
    """Noite gelada: gorro, bafo, tremedeira no galho."""
    mato(True); galho((0, -.20, .70), 2.0, semente=6); e = 1.85; T = beija(pouso(0, -.22, .70, e), 0, e=e, palp=.24, pes=True); pousa_b(T, .8); gr = gorro(T['cabeca'], 1.20); gr.location = (0, .02, .105); Bf = bafo(4); N_ = particulas(18, [massa('#FFFFFF', digital=0)], .014, ((-1, 1), (-1.2, .3), (0, 1)), 7); tm = placa('5°', (-.46, -.45, 1.96), .20, .44, .30, '#DDEFFF', '#2D7FC1'); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 26, '#ffcf9e'); C = Cam((0, (0, -4.8, 1.42), (0, 0, 1.24), 62, (0, -.4, 1.2)))
    def pose(t): C(t); T['raiz'].location.x = .008 * SEN(t * 70); mao_j(T, -1, -58, -18, 80); mao_j(T, 1, -58, 18, -80); cab(T, 4, 3 * SEN(t * 40), 0); rosto(T, .3 * SEN(t * 2), .1, pisca(t, (.6, 1.3), .24) + .2 * vai(t, .9, 1.6, 0, 1)); sobr_j(T, (.3, .3), (-18, 18)); sai_bafo(Bf, t + 3, .16, -.85, 1.52, .8, .38); surge(tm, t, .18, .24); [setattr(o, 'location', (x + .06 * SEN(t * 3 + f * 9), y, 2.6 - ((t * .35 + z) % 1) * 2.7)) for o, x, y, z, f in N_]
    return pose


@cena('49', 83.15)
def c49():
    """De manhã: o Juninho de caneca na mão dá de cara com ele."""
    mato(frio=True); galho((.42, -.30, .86), 1.5, semente=2); T = beija(pouso(.44, -.32, .86, 1.45), -8, cor_='frio', e=1.45, palp=1.0, pes=True); gelado(T, 8); pousa_b(T); J = juninho((-1.0, .15, .02), 30, (.5, .1), (0, 0, 0), {1: [(.32, -.18, .92), (.26, -.36, 1.04), (.12, -.42, 1.16)], -1: CINT[-1]}, 'feliz', .40); cn = caneca(J['raiz'], (.12, -.46, 1.10)); C = Cam((0, (0, -5.0, 1.42), (0, 0, 1.18), 60, (0, -.3, 1.2)))
    def pose(t): C(t); k = vai(t, 0, .80, 0, 1); J['raiz'].location = (-1.25 + .80 * k, .15, .02 + .03 * abs(SEN(t * 12)) * (k < 1)); [setattr(q, 'rotation_euler', (R(20 * SEN(t * 12 + (0 if s == 1 else M.pi)) * (k < 1)), 0, 0)) for s, q in J['pernas'].items()]; s = t > 1.05; rosto(J, .6 * s, .1, .40 if not s else 0); boca(J, 'feliz' if not s else 'triste'); cab(J, 0, 0, 0 if not s else 14); T['tronco'].rotation_euler = (0, R(1.5 * SEN(t * 5)), 0)
    return pose


@cena('50', 85.16)
def c50():
    """Duro (bate no galho e nem treme), frio (gelo), olho fechado (de pertinho)."""
    mato(frio=True); galho((0, -.25, .60), 2.0, semente=2); e = 2.0; T = beija(pouso(0, -.25, .60, e), 0, cor_='frio', e=e, palp=1.0, pes=True); gelado(T, 11); pousa_b(T); BR_ = [brilhinho((x, -.8, z), .1) for x, z in ((.34, 1.72), (-.36, 1.44))]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 62, (0, -.4, 1.2)), (.62, (0, -3.6, 1.40), (0, 0, 1.32), 62, (0, -.6, 1.4)), (1.16, (.10, -2.7, 1.52), (.10, 0, 1.45), 62, (0, -.6, 1.5)))
    def pose(t): C(t); T['tronco'].rotation_euler = (0, R(8 * SEN(t * 26) * M.exp(-t * 7)), 0); cintila(BR_, t, 1.6, .12)
    return pose


@cena('51', 87.39)
def c51():
    """Chamou, assobiou."""
    mato(frio=True); galho((.44, -.30, .84), 1.5, semente=2); T = beija(pouso(.46, -.32, .84, 1.35), -10, cor_='frio', e=1.35, palp=1.0, pes=True); gelado(T, 8); pousa_b(T); J = juninho((-.36, .10, .02), 34, (.5, .1), (0, 0, 0), {1: [(.30, -.18, 1.06), (.22, -.34, 1.20), (.10, -.38, 1.27)], -1: [(-.30, -.18, 1.06), (-.22, -.34, 1.20), (-.08, -.38, 1.27)]}, 'reta', .10); NT = notas(3); od = [rolinho('onda', [(.02 + r * CO(a), -.55, 1.30 + r * SI(a)) for a in [R(-34 + 17 * i) for i in range(5)]], .014, massa('#FFFFFF', digital=0)) for r in (.14, .24, .34)]; C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.18), 60, (0, -.3, 1.2)))
    def pose(t): C(t); a = t < .95; cab(J, -6 + 5 * SEN(t * 14) if a else -10, 0, 0); rosto(J, .5, .1, pisca(t, (.9,), .10)); [setattr(o, 'hide_render', not a or int(t * 9) % 4 <= i) for i, o in enumerate(od)]; sobe_notas(NT, t - .95, -.06, -.6, 1.42, 1.1, .45, not a); boca(J, 'reta')
    return pose


@cena('52', 89.24)
def c52():
    """E nada: folha seca passa rolando."""
    mato(frio=True); galho((0, -.25, .60), 2.0, semente=2); e = 2.0; T = beija(pouso(0, -.25, .60, e), 0, cor_='frio', e=e, palp=1.0, pes=True); gelado(T, 11); pousa_b(T); f = folha((0, 0, 0), 0, 1.5, None, '#C98A3C'); C = Cam((0, (0, -4.4, 1.40), (0, 0, 1.26), 62, (0, -.4, 1.2)))
    def pose(t): C(t); f.location = (-.95 + 2.9 * t, -.95, .88 + .10 * abs(SEN(t * 9))); f.rotation_euler = (0, t * 9, 0)
    return pose


@cena('53', 89.93)
def c53():
    """Arrumou uma caixinha, com algodão e fita."""
    dia((-.62, 2.34)); mesona(-.30, .62, 2.0); X = caixinha((.0, -.42, .64), 1.45, furos=False); J = juninho((0, .28, .02), 0, (0, -.6), (14, 0, 0), {s: [(s * .34, -.18, .90), (s * .40, -.42, .88), (s * .36, -.60, .84)] for s in (1, -1)}, 'triste', .16); fv = flor_plast((.30, -.72, .92), 1.3, hexa='#F2668B'); lt = [gota(J['cabeca'], (s * .085, -.17, .0), .018) for s in (1, -1)]; C = Cam((0, (0, -4.8, 1.55), (0, 0, 1.12), 60, (0, -.3, 1.0)))
    def pose(t): C(t); k = cai(t, .06, .3); X.location.z = .64 + .45 * (1 - k); cab(J, 14, 6 * SEN(t * 4), 0); rosto(J, 0, -.6, pisca(t, (.8,), .16)); surge(fv, t, .50, .24, 1.3); [setattr(o.location, 'z', .02 - .10 * ((t * .9 + i * .5) % 1)) for i, o in enumerate(lt)]
    return pose


@cena('54', 91.10)
def c54():
    """O discurso: caixote, papel na mão, gato de gravata, formiga chorando."""
    mato(frio=True); tijolo('cxt', (.08, .35, .17), (.70, .46, .34), massa('#C98544', digital=.4), .02); J = juninho((.08, .32, .34), -4, (-.2, -.4), (6, 0, 0), {1: [(.32, -.18, .94), (.28, -.38, 1.00), (.16, -.46, 1.04)], -1: [(-.34, -.10, .92), (-.36, -.24, .98), (-.14, -.26, .98)]}, 'triste', .34); pp = tijolo('papel', (.14, -.50, 1.08), (.22, .012, .30), massa('#FFFDF5', digital=0), .004, (14, 0, 0), J['raiz'], torto=0, cortes=0); [tijolo('lin', (.14, -.512 + .01 * k * 0, 1.16 - .05 * k), (.15, .006, .010), massa('#6B7784', digital=0), .001, (14, 0, 0), J['raiz'], torto=0, cortes=0) for k in range(4)]; g = gato((-.52, -.62, .02), 156, palp=.6); g['raiz'].scale = (1.0,) * 3; A = [formiga((x, -.95, .02), 0 if x < .4 else 180, 1.15, mochila=None, palp=.45) for x in (.26, .66)]; X = caixinha((.62, -.40, .02), .80); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.06), 60, (0, -.1, 1.0)))
    def pose(t): C(t); s = SEN(t * 7); J['bracos'][-1].rotation_euler = (R(4 * s), 0, R(6 * s)); cab(J, 6 + 3 * s, 4 * SEN(t * 5), 0); rosto(J, .2, -.5 if t < .8 else .3, pisca(t, (.8,), .34)); cab(g, 14, 0, 6 * SEN(t * 3)); [(f['cabeca'].__setattr__('rotation_euler', (R(12), R(8 * SEN(t * 6 + i)), 0)), rosto(f, 0, -.4, .45)) for i, f in enumerate(A)]
    return pose


@cena('55', 92.46)
def c55():
    """NÃO ENTERRA! A vó vem voando de chinelo na mão."""
    fora(); L = apelido('NÃO|ENTERRA!', 2.14, -.30, .275); v = vo((0, .9, .02), 0, (0, 0), (-4, 0, 0), {1: [(.40, -.08, 1.06), (.50, -.20, 1.26), (.50, -.34, 1.46)], -1: [(-.40, -.08, 1.04), (-.50, -.22, 1.18), (-.48, -.40, 1.30)]}, 'aberta'); po = poeira([(-.3, -.1), (.3, -.1), (0, 0)]); C = Cam((0, (0, -5.0, 1.40), (0, 0, 1.14), 60, (0, -.3, 1.0)))
    def pose(t): C(t); k = vai(t, 0, .85, 0, 1); v['raiz'].location = (0, 1.0 - 1.55 * k, .02 + .08 * abs(SEN(t * 13)) * (k < 1)); anda_vo(v, t, 13, 34 * (k < 1)); cair(L, t, .92, .022); [setattr(q, 'rotation_euler', (0, R(s * 8 * SEN(t * 13)), 0)) for s, q in v['bracos'].items()]; cab(v, -4, 5 * SEN(t * 13), 0); rosto(v, 0, 0, 0); sobe_po(po, (t * 2) % 1 * .5 if k < 1 else 1, 0, 1.3, .06)
    return pose


# ---------- 94,4 a 106 s: ele desligou, o modo avião ----------
@cena('56', 94.44)
def c56():
    """Não morreu: desligou. Botão na barriga e a luzinha vermelha."""
    mato(frio=True); galho((0, -.20, .56), 2.0, semente=4); e = 2.05; T = beija(pouso(0, -.22, .56, e), 0, cor_='frio', e=e, palp=1.0, pes=True); gelado(T, 8); pousa_b(T, .55); L = apelido('DESLIGOU', 2.24, -.30, .270); bt = vazio('bt', (0, -.150, -.075), T['tronco'], esc=1); prato('btb', (0, 0, 0), .062, .024, massa('#FFFFFF', digital=0, brilho=.8), bt, rot=(90, 0, 0), chanfro=.006); rolinho('bta', [(CO(a) * .032, -.017, SI(a) * .032 - .004) for a in [R(130 + 280 * k / 12) for k in range(13)]], .0068, massa('#E0243C', digital=0), bt); rolinho('btl', [(0, -.017, .006), (0, -.017, .042)], .0068, massa('#E0243C', digital=0), bt); xn = xis((.46, -.80, 1.86), .001); Z = zzz((0, 0, 0), 3, .17); C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.20), 62, (0, -.4, 1.2)), (1.02, (0, -4.3, 1.42), (0, 0, 1.30), 60, (0, -.5, 1.2)))
    def pose(t): C(t); cair(L, t, 1.10, .030); k = max(0, 1 - abs(t - 1.16) / .14); bt.location.y = -.150 + .02 * k; bt.scale = (1 + .25 * k,) * 3; T['raiz'].scale = (e, e, e * (1 + .012 * SEN(t * 4))); sobe_z(Z, t, (.36, -.6, 1.62), .6, .5); [setattr(q, 'hide_render', q.hide_render or t < .3) for q in Z]
    return pose


@cena('57', 96.52)
def c57():
    """Noite fria, economia: a bateria do bichinho caindo; ele apaga a própria luz."""
    mato(True); galho((-.05, -.20, .58), 2.0, semente=6); e = 1.70; T = beija(pouso(-.22, -.22, .58, e), 6, e=e, palp=.30, pes=True); F = beija(pouso(-.22, -.22, .58, e), 6, cor_='frio', e=e, palp=1.0, pes=True); pousa_b(T, .9); pousa_b(F, .9); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 30, '#ffcf9e'); bg = vazio('bat', (.46, -.45, 1.56)); W_ = massa('#FFFFFF', digital=0); rolinho('btc', [(-.17, 0, -.30), (.17, 0, -.30), (.17, 0, .30), (-.17, 0, .30)], .030, W_, bg, fechado=True); tijolo('btt', (0, 0, .37), (.14, .05, .07), W_, .012, pai=bg, torto=0, cortes=0); NV = [tijolo('btn', (0, 0, -.21 + .14 * k), (.25, .04, .11), massa(('#E0243C', '#F28A1C', '#7CC75B', '#3FB56B')[k], digital=0, brilho=.8), .015, pai=bg, torto=0, cortes=0) for k in range(4)]; L = apelido('ECONOMIA', 2.28, -.30, .265); Z = zzz((0, 0, 0), 3, .15); C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.22), 62, (0, -.4, 1.2)))
    def pose(t):
        C(t); cair(L, t, 1.42, .028); n = 4 - min(3, int(max(0, t - .30) / .42)); [setattr(o, 'hide_render', k >= n or (n == 1 and k == 0 and int(t * 5) % 2 == 1)) for k, o in enumerate(NV)]; f = t > 1.62; acende(T, not f); acende(F, f); (pousa_b(F, .9) if f else pousa_b(T, .9)); rosto(T, 0, 0, min(1, .30 + .70 * vai(t, .7, 1.55, 0, 1))); T['raiz'].location.x = -.22 + .005 * SEN(t * 70); sobe_z(Z, t, (.0, -.6, 1.42), .55, .42); [setattr(q, 'hide_render', q.hide_render or not f) for q in Z]
    return pose


@cena('58', 99.39)
def c58():
    """O corpo esfria: o termômetro despenca e o gelo pega."""
    mato(True, folhas_=False); T = beija((-.22, -.20, 1.05), 0, cor_='frio', e=1.75, palp=1.0); gelado(T, 9); pousa_b(T, .9); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 30, '#ffcf9e'); tg = vazio('term', (.46, -.45, .74)); bola('tmb', (0, 0, 0), .115, massa('#E0243C', digital=0, brilho=.9), tg); prato('tmt', (0, .02, .48), .070, .86, massa('#FFFFFF', digital=0, brilho=.8), tg, chanfro=.02); me = prato('tmm', (0, -.055, .08), .032, 1.0, massa('#E0243C', digital=0, brilho=.9), tg, chanfro=.002); [tijolo('tmr', (.075, -.02, .24 + .12 * k), (.045, .03, .014), massa('#2B2733', digital=0), .002, pai=tg, torto=0, cortes=0) for k in range(6)]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 62, (0, -.4, 1.2)))
    def pose(t): C(t); k = .74 - .56 * vai(t, .08, .74, 0, 1); me.scale = (1, 1, k); me.location.z = .08 + k / 2; T['raiz'].location.x = -.22 + .006 * SEN(t * 70) * (t < .5)
    return pose


@cena('59', 100.35)
def c59():
    """Mais de mil batidas: o coração na bateria, o número disparando."""
    limpar(); PARES.clear(); tijolo('parede', (0, 1.6, 1.4), (6, .2, 5), massa('#FFC9D4', digital=.4), .02, torto=0, cortes=4); tijolo('chao', (0, -.6, -.04), (6, 5, .08), massa('#F29AAE', digital=.4), .01, torto=0, cortes=0); luz(False); H = coracao_b((0, -.15, 1.24), 2.35); BO = [rolinho('brc', [(s * .36, -.25, 1.18), (s * .56, -.45, 1.02), (s * .46, -.66, .86)], .040, massa('#E0243C', digital=.2, brilho=.8)) for s in (1, -1)]; tb = [prato('tam', (s * .36, -.70, .52), .25, .26, massa(h, digital=.1, brilho=.7), chanfro=.02) for s, h in ((1, '#2D7FC1'), (-1, '#F4B92E'))]; [prato('tap', (s * .36, -.70, .665), .235, .03, massa('#FFF6E4', digital=0), chanfro=.006) for s in (1, -1)]; bq = [vazio('baq', (s * .46, -.68, .88)) for s in (1, -1)]; [rolinho('bqc', [(0, 0, 0), (-s * .10, -.02, -.20)], .016, massa('#C98544', digital=0), b) for b, s in zip(bq, (1, -1))]; NN = [letras(x, (0, -.60, 2.12), .34, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .03) for x in ('300', '700', '1.000', '+1.000')]; EC = [estrela((s * .30, -.86, .74), .001, '#FFFFFF', 7) for s in (1, -1)]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.22), 60, (0, -.5, 1.1)))
    def pose(t):
        C(t); b = abs(SEN(t * 26)); H['raiz'].scale = (2.35 * (1 + .09 * b),) * 3; H['raiz'].rotation_euler = (0, R(4 * SEN(t * 13)), 0); rosto(H, .3 * SEN(t * 13), -.4, .0)
        for i, (q, s) in enumerate(zip(bq, (1, -1))): k = max(0, SEN(t * 26 + i * M.pi)); q.rotation_euler = (0, R(s * 40 * (1 - k)), 0); EC[i].scale = (.13 * (k > .7) + .001,) * 3; esconde(EC[i], k <= .7); BO[i].location.z = .10 * (1 - k); q.location.z = .88 + .10 * (1 - k)
        n = min(3, int(max(0, t - .20) / .36)); [setattr(o, 'hide_render', i != n) for i, o in enumerate(NN)]; NN[n].scale = (1 + .06 * SEN(t * 30),) * 3
    return pose


@cena('60', 103.01)
def c60():
    """Quarenta: o mesmo coração, de touca, dormindo na nuvem."""
    limpar(); PARES.clear(); tijolo('parede', (0, 1.6, 1.4), (6, .2, 5), massa('#4A5AA8', digital=.4), .02, torto=0, cortes=4); tijolo('chao', (0, -.6, -.04), (6, 5, .08), massa('#3B4A92', digital=.4), .01, torto=0, cortes=0); luz(True); area((.4, -3.0, 1.9), (0, .2, 1.1), 1.5, 34, '#ffcf9e'); nv = bolha('nuv', [((x, -.15, .60 + dz), (r, .26, r * .72)) for x, dz, r in ((-.46, 0, .26), (-.16, .05, .32), (.18, .04, .32), (.48, 0, .26))], massa('#FFFFFF', digital=.3), .022, 6, None, mao=.01); H = coracao_b((0, -.22, 1.12), 2.0, None, '#C76A86'); bolha('tou', [((-.02, 0, .155), (.03, .01, .24), .085, .055), ((.03, .01, .24), (.15, 0, .23), .050, .022)], massa('#2D7FC1', digital=.3), .010, 5, H['raiz'], mao=0); bola('tob', (.175, 0, .215), .032, massa('#FFFFFF', digital=.4), H['raiz'], seg=16); N_ = letras('40', (0, -.55, 2.06), .50, massa('#8FE3FF', digital=0), FONTE, (86, 0, 0), .03); Z = zzz((0, 0, 0), 3, .17); C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.18), 60, (0, -.4, 1.1)))
    def pose(t): C(t); b = max(0, SEN(t * M.tau / .95)) ** 3; H['raiz'].scale = (2.0 * (1 + .05 * b),) * 3; rosto(H, 0, 0, .98); H['raiz'].rotation_euler = (0, R(9), 0); surge(N_, t, .48, .28); sobe_z(Z, t, (.34, -.5, 1.42), .5, .5)
    return pose


@cena('61', 104.57)
def c61():
    """Modo avião: ele duro de asa aberta, quepe de piloto, sobrevoando as nuvens."""
    limpar(); PARES.clear(); tijolo('parede', (0, 2.4, 1.6), (8, .2, 7), massa('#7CCBF2', digital=.25, escala=.5), .02, torto=0, cortes=4); luz(False); L = apelido('MODO|AVIÃO', 2.12, -.30, .300); T = beija((0, -.20, 1.02), 0, cor_='frio', e=1.55, palp=1.0); q = quepe(T['cabeca'], (0, .012, .135)); q.scale = (1.30,) * 3; NV = [bolha('nuv', [((dx * .22, 0, dz * .06), (.20, .12, .11)) for dx, dz in ((-1, 0), (0, 1), (1, 0))], massa('#FFFFFF', digital=.2), .02, 5, None, mao=0) for _ in range(5)]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.18), 62, (0, -.4, 1.1)))
    def pose(t):
        C(t); cair(L, t, .46, .030); T['raiz'].rotation_euler = (R(-8), R(5 * SEN(t * 3)), 0); T['raiz'].location.z = 1.02 + .03 * SEN(t * 5); [mao_j(T, s, 0, s * 6, 0) for s in (1, -1)]
        for i, o in enumerate(NV): u = (t * .55 + i * .2) % 1; o.location = ((-.72, .66, -.30, .80, .10)[i], (.8, .9, -.75, -.4, 1.1)[i], 2.7 - 3.0 * u)
    return pose


# ---------- 106 a 120 s: ligar de novo, o que fazer ----------
@cena('62', 106.05)
def c62():
    """Treme, treme: o gelo voa, ele descongela pela metade."""
    mato(frio=True); galho((0, -.20, .56), 2.0, semente=2); e = 2.05; p = pouso(0, -.22, .56, e); F = beija(p, 0, cor_='frio', e=e, palp=1.0, pes=True); gelado(F, 9); T = beija(p, 0, e=e, palp=.86, pes=True); GL = lascas(16, ('#EAF8FF', '#FFFFFF'), .026, 6); LN = [rolinho('lnh', [(s * (.50 + .10 * k), -.40, 1.10 - .06 * k), (s * (.54 + .10 * k), -.40, 1.24), (s * (.50 + .10 * k), -.40, 1.38 + .06 * k)], .016, massa('#FFFFFF', digital=0)) for s in (1, -1) for k in (0, 1)]; C = Cam((0, (0, -4.8, 1.40), (0, 0, 1.18), 62, (0, -.4, 1.2)), (1.68, (0, -3.7, 1.42), (0, 0, 1.30), 62, (0, -.6, 1.3)))
    def pose(t): C(t); f = t < 1.68; acende(F, f); acende(T, not f); Q = F if f else T; pousa_b(Q, .8); on = t > 1.00; a = .012 + .010 * vai(t, 1.0, 1.7, 0, 1); Q['raiz'].location = (p[0] + a * SEN(t * 75) * on, p[1], p[2] + .5 * a * SEN(t * 61) * on); Q['tronco'].rotation_euler = (0, R(3.0 * SEN(t * 68) * on), 0); voa(GL, t, (0, -.70, 1.40), 1.5, 1.8, on); [setattr(o, 'hide_render', not on or int(t * 12 + i) % 2 == 0) for i, o in enumerate(LN)]; not f and rosto(T, 0, 0, .86 - .10 * abs(SEN(t * 9)))
    return pose


@cena('63', 108.64)
def c63():
    """Até meia hora: o relógio corre, ele no meio do caminho."""
    mato(frio=True); T = beija((-.30, -.22, .96), 8, e=1.60, palp=.62, pes=True); galho((-.2, -.20, .50), 1.8, semente=2); pousa_b(T, .7); rl, PH, PM, FQ = relogio_parede((.35, -.40, 1.66), .62); [esconde(o) for o in FQ]; N_ = letras('30 MIN', (.31, -.55, 1.14), .195, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .02); C = Cam((0, (0, -4.8, 1.42), (0, 0, 1.18), 62, (0, -.4, 1.1)))
    def pose(t): C(t); PM.rotation_euler = (0, R(180 * vai(t, .05, 1.1, 0, 1)), 0); surge(N_, t, .62, .24); T['raiz'].location.x = -.30 + .008 * SEN(t * 70); rosto(T, 0, .3, .62 - .16 * vai(t, .2, 1.2, 0, 1)); T['tronco'].rotation_euler = (0, R(2 * SEN(t * 64)), 0)
    return pose


@cena('64', 110.19)
def c64():
    """No galho ninguém encosta: o dedo do Juninho e a pantufa da vó."""
    fora(); galho((.36, -.30, .86), 1.5, semente=2); T = beija(pouso(.40, -.32, .86, 1.35), -8, cor_='frio', e=1.35, palp=1.0, pes=True); gelado(T, 8); pousa_b(T); J = juninho((-.50, .16, .02), 30, (.6, .1), (0, 0, 0), {1: [(.32, -.20, 1.00), (.32, -.44, 1.10), (.24, -.62, 1.16)], -1: CINT[-1]}, 'reta', .06); pf = pantufa(None, (-.05, -.70, 2.4), 1.25, '#F2668B'); pf.rotation_euler = (0, R(90), 0); X = xis((.0, -.85, 1.84), .60); E_ = estrela((-.10, -.80, 1.22), .001, '#FFD23C', 9); C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.18), 60, (0, -.3, 1.1)))
    def pose(t): C(t); k = vai(t, .05, .55, 0, 1); h = vai(t, .56, .68, 0, 1); b = vai(t, .68, .84, 0, 1); J['raiz'].location.x = -.62 + .14 * k - .16 * b; J['bracos'][1].rotation_euler = (R(26 * b), 0, R(20 * b)); pf.location = (-.02, -.70, 2.5 - 1.25 * h + .3 * vai(t, .74, .95, 0, 1)); surge(E_, t, .66, .14, .24 * (1 - vai(t, .82, .98, 0, 1)) + .001); surge(X, t, .84, .24, .60); boca(J, 'reta' if t < .68 else 'triste'); rosto(J, .6 if t < .7 else .2, .1 if t < .7 else .7, .06 if t < .7 else 0)
    return pose


@cena('65', 111.83)
def c65():
    """Achou no chão: caixinha com furo."""
    mato(); X = caixinha((.0, -.62, .02), 1.90, furos=True); T = beija((0, -.60, .44), 0, cor_='frio', e=1.25, palp=1.0, gravata=True); gelado(T, 6); pousa_b(T); T['tronco'].rotation_euler = (R(-52), 0, 0); tp = tijolo('tampa', (0, -.62, 1.5), (1.18, .80, .11), massa('#D9A26C', digital=.15, brilho=.15), .016, torto=0, cortes=0); fu = [prato('fur', (x, 0, .06), .034, .008, massa('#3A2418', digital=0), tp, chanfro=.001) for x in (-.36, -.12, .12, .36)]; sx = seta_b((.62, -1.2, .86), 1.0, 215); BR_ = []; C = Cam((0, (0, -4.6, 1.90), (0, 0, .62), 60, (0, -.6, .5)))
    def pose(t): C(t); k = vai(t, .95, 1.25, 0, 1); tp.location = (.9 * (1 - k), -.62, .47 + .75 * (1 - k)); tp.rotation_euler = (0, R(30 * (1 - k)), 0); T['raiz'].location.z = .44 + .5 * (1 - cai(t, .05, .32)); t > 1.22 and acende(T, False); t <= 1.22 and acende(T, True); surge(sx, t, 1.34, .22); sx.location.x = .62 + .04 * SEN(t * 12)
    return pose
def seta_b(loc, e=1.0, rot=0):
    """Seta vermelha gordinha. rot = para onde aponta (0 = direita, 90 = cima)."""
    g = vazio('seta', loc, esc=e); q = vazio('stq', (0, 0, 0), g, (0, -rot, 0)); m = massa('#E0243C', digital=0, brilho=.7); rolinho('stc', [(-.24, 0, 0), (-.02, 0, 0)], .040, m, q); prato('stp', (.06, 0, 0), .10, .16, m, q, r2=.003, rot=(0, 90, 0), chanfro=.003); return g


@cena('66', 113.70)
def c66():
    """Lugar morno e quieto: a caixinha de cobertor e a vó pedindo silêncio."""
    dia((.62, 2.34)); mesona(-.30, .56, 2.0); X = caixinha((.34, -.38, .58), 1.25, furos=True, tampa_=True); mt = bolha('mant', [((.34, -.20, .72), (.46, .26, .12)), ((.34, -.34, .86), (.40, .22, .06))], massa('#F28A1C', digital=.5), .018, 5, None, mao=.012); v = vo((-.36, .20, .02), 14, (0, 0), (0, 0, 0), {1: [(.36, -.16, .70), (.27, -.32, .80), (.10, -.35, .90)], -1: CINT[-1]}, 'reta'); rolinho('dedo', [(.055, -.365, .915), (.030, -.350, .970), (.028, -.335, 1.030)], .017, massa(PELE_VO, sss=.2), v['raiz'], raios=[1.1, 1, .9]); L = letras('PSIU...', (-.30, -.45, 1.94), .230, massa('#E0243C', digital=0), FONTE, (86, 0, 0), .025); Z = zzz((0, 0, 0), 2, .12); C = Cam((0, (0, -4.8, 1.45), (0, 0, 1.16), 60, (0, -.2, 1.0)))
    def pose(t): C(t); surge(L, t, .30, .24); cab(v, 0, 5 * SEN(t * 5), 0); rosto(v, 0, 0, pisca(t, (.8,), .30)); sobe_z(Z, t, (.40, -.5, 1.00), .6, .4)
    return pose


@cena('67', 114.98)
def c67():
    """Chama o resgate: telefone gigante e a ambulância de brinquedo chegando."""
    fora(); g = telefone((.30, -.40, 1.28), (0, 0, -8), None, 1.75, '#BFF0D0'); placa('RESGATE', (0, -.040, .16), .050, .24, .09, '#FFFFFF', '#E0243C', pai=g); bola('tb', (0, -.030, -.12), (.052, .010, .052), massa('#3FB56B', digital=0, brilho=.8), g, seg=20); X = caixinha((-.46, -.72, .02), 1.15, furos=True, tampa_=True); v = vo((-.40, .26, .02), 16, (.4, .0), (0, 0, 0), {1: [(.34, -.16, .96), (.40, -.36, 1.04), (.44, -.52, 1.14)], -1: CINT[-1]}, 'feliz'); od = [rolinho('tq', [(.30 + s * (.36 + .08 * k), -.45, 1.62), (.30 + s * (.42 + .08 * k), -.45, 1.74), (.30 + s * (.40 + .08 * k), -.45, 1.88)], .016, massa('#FFFFFF', digital=0)) for s in (1, -1) for k in (0, 1)]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.12), 60, (0, -.3, 1.0)))
    def pose(t): C(t); s = SEN(t * 46) * (int(t * 3) % 2 == 0); g.rotation_euler = (0, R(5 * s), R(-8)); [setattr(o, 'hide_render', int(t * 3) % 2 == 1) for o in od]; cab(v, 0, 4 * SEN(t * 6), 0); rosto(v, .5, 0, pisca(t, (.7,), .30))
    return pose


@cena('68', 116.16)
def c68():
    """Bateu o sol: o raio sobe pelo corpo dele e o gelo escorre."""
    mato(); s_, ra = _solzao((.46, .85, 2.02), .36); br = raios_luz(.60, 2.02, 12, 2.2, x=.46); galho((-.1, -.20, .62), 2.0, semente=2); e = 1.85; p = pouso(-.20, -.22, .62, e); F = beija(p, 0, cor_='frio', e=e, palp=1.0, pes=True); T = beija(p, 0, e=e, palp=1.0, pes=True); go = [bola('gt', (0, 0, 0), (.020, .020, .032), agua_m(), seg=12) for _ in range(6)]; C = Cam((0, (0, -4.9, 1.42), (0, 0, 1.22), 62, (0, -.4, 1.2)))
    def pose(t): C(t); k = cai(t, .02, .34); s_.location.z = 2.02 - .8 * (1 - k); ra.rotation_euler = (0, t * .8, 0); gira_raios(br, t, .46, .60, 2.02, 2.2, vai(t, .15, .5, 0, 1), .5); f = t < .58; acende(F, f); acende(T, not f); pousa_b(F if f else T, .9); [(setattr(o, 'location', (-.42 + .09 * i, -.62, 1.55 - 1.0 * ((t * 1.3 + i * .37) % 1) ** 1.6)), setattr(o, 'hide_render', t < .3)) for i, o in enumerate(go)]
    return pose


@cena('69', 117.27)
def c69():
    """Abriu um olho. A cara inteira na tela."""
    mato(); e = 3.3; T = beija((0, -.10, .72), 0, e=e, palp=1.0, gravata=True); pousa_b(T, .9); C = Cam((0, (0, -4.8, 1.38), (0, 0, 1.24), 62, (0, -.6, 1.3)))
    def pose(t): C(t); k = cai(t, .22, .18); rosto(T, .5 * vai(t, .55, .64, 0, 1) - .9 * vai(t, .72, .80, 0, 1), 0, (max(0, 1 - .96 * k), 1.0)); sobr_j(T, (1.2 * k, 0), (0, 0)); cab(T, 0, 5 * k, 0)
    return pose


@cena('70', 118.22)
def c70():
    """Voltou direto pro boteco: sai feito foguete e deixa o Juninho com a pá."""
    fora(); B = bebedouro((.46, -.15, 1.34), .82, fio=1.2); J = juninho((-.36, .25, .02), 14, (.3, .3), (0, 0, 0), {1: [(.34, -.10, .92), (.36, -.24, 1.02), (.28, -.32, 1.14)], -1: CINT[-1]}, 'triste', .02); pa((.28, -.33, 1.12), .95, J['raiz'], (0, 0, 20)); T = beija((0, 0, 0), 0, e=1.05, palp=.06); PN_ = lascas(8, ('#19B07F', '#8FD4F2'), .028, 8); po = poeira([(-.6, -.5), (-.4, -.5)]); cb = vazio('ven', (0, 0, 0)); C = Cam((0, (0, -5.0, 1.42), (0, 0, 1.18), 60, (0, -.3, 1.1)))
    def pose(t): C(t); k = vai(t, .10, .42, 0, 1); x = -1.2 + 1.34 * k; voando(T, t, x, -.60, .80 + .42 * k + .16 * SEN(k * M.pi), .02 * (k >= 1)); T['raiz'].rotation_euler = (R(16 * (k < 1)), 0, R(62)); rosto(T, .3 if t < 1.0 else -.5, 0, .06); voa(PN_, t, (x - .3, -.6, 1.0), 1.2, 1.6, t < .7); m = vai(t, .14, .42, -.8, .6); rosto(J, m, .1 if t > .2 else -.2, 0); cab(J, 0, 0, 24 * m); sobe_po(po, t, .08, 1.5, .5); J['raiz'].rotation_euler = (0, R(-6 * max(0, 1 - abs(t - .30) / .16)), R(14))
    return pose


# ---------- 120 a 125 s: a pergunta e a volta ----------
@cena('71', 119.96)
def c71():
    """Já quase enterrou alguém dormindo? O Biscoito de patas para cima, duro; o Juninho chega de caixinha e ele abre um olho."""
    dia((-.62, 2.34)); tapete((.18, -.35, .02), 4); d = caramelo((.26, -.30, .62), 0, pose='empe', palp=(1.0, 1.0), boca='feliz'); d['raiz'].rotation_euler = (0, R(180), R(-24)); d['cabeca'].location = (0, -.37, .36); d['cabeca'].rotation_euler = (R(24), 0, 0); J = juninho((-.72, .10, .02), 38, (.5, -.4), (8, 0, 0), {s: [(s * .32, -.18, .88), (s * .30, -.40, .88), (s * .24, -.54, .92)] for s in (1, -1)}, 'triste', .10); X = caixinha((0, -.62, .90), .95, J['raiz'], furos=False); Z = zzz((0, 0, 0), 3, .17); C = Cam((0, (0, -5.0, 1.45), (0, 0, 1.02), 60, (0, -.1, 1.0)), (2.06, (.12, -3.4, .62), (.16, 0, .52), 60, (.2, -.7, .4)))
    def pose(t):
        C(t); b = t > 2.32; r = SEN(t * 5); d['raiz'].scale = (1, 1, 1 + .025 * r * (not b)); rosto(d, .5 * b, 0, (1.0, 1.0) if not b else (1.0, .20)); sobe_z(Z, t, (.40, -.6, .95), .55, .55); [setattr(q, 'hide_render', q.hide_render or b) for q in Z]; [setattr(q, 'rotation_euler', (R(5 * SEN(t * 5 + i)), 0, 0)) for i, q in enumerate((d.get('pernas') or {}).values() if isinstance(d.get('pernas'), dict) else ())]
        k = min(5, int(t * 4.5)); J['raiz'].location = (-.95 + .070 * k, .10, .02 + .03 * (k % 2)); [setattr(q, 'rotation_euler', (R(16 * (1 if (k + (s_ == 1)) % 2 else -1) * (k < 5)), 0, 0)) for s_, q in J['pernas'].items()]; rosto(J, .5, -.4, .10 if not b else 0)
    return pose


@cena('72', 122.96)
def c72(): return _duro(FIM - 122.96)
