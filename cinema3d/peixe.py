"""bv006 "O AQUÁRIO limpo demais" — uma função por cena, no tempo exato da fala (projetos/bv006_peixe/palavras.json).
@cena(nome, começo no vídeo). A duração é até o começo da próxima. Mesmo jeito do galinha.py."""
from lagartixa import *
from pecas_peixe import *
from pecas_peixe import _some
from gato_agua import telefone, raios_luz, gira_raios, tique, pinga
from coelho import so, lascas, voa, treme

CENAS, FIM, INTEIRAS = [], 112.45, ()
def cena(n, t): return lambda f: (CENAS.append((n, t, f)), f)[1]
def quadro_ini(i): return round(CENAS[i][1] * FPS) if i < len(CENAS) else round(FIM * FPS)
def duracao(c): i = next(k for k, x in enumerate(CENAS) if x[0] == c); return (quadro_ini(i + 1) - quadro_ini(i)) / FPS
def montar(c): return next(x[2] for x in CENAS if x[0] == c)()


# ---------- jeitos ----------
UP = {s: [(s * .36, -.06, 1.12), (s * .42, -.12, 1.34), (s * .38, -.14, 1.56)] for s in (1, -1)}
SEG = {s: [(s * .32, -.18, .88), (s * .28, -.40, .90), (s * .16, -.52, .96)] for s in (1, -1)}
CINT = {1: [(.36, -.02, .66), (.38, -.10, .54), (.27, -.16, .53)], -1: [(-.36, -.02, .66), (-.38, -.10, .54), (-.27, -.16, .53)]}
def dia(jan=(-.62, 2.32), **k): return sala(jan, None, False, **k)
def noite(jan=(-.62, 2.32), **k): W = sala(jan, None, True, **k); area((0, -2.8, 1.2), (0, 0, .8), 1.0, 26, '#ffe2c0'); return W
def pos(T, x, y, z): T['raiz'].location = (x, y, z)
def surge(o, t, a, d=.28, e=1.0): k = cai(t, a, d); o.scale = (max(.001, e * k),) * 3; _some(o, k <= 0)
def fraco(T, t, v=1.6): T['tronco'].scale = (1 + .02 * SEN(t * v * 3), 1, 1 - .03 * SEN(t * v * 3))
def bolha_boca(B, t, x, y, z, n0=.0, per=.9):
    for i, b in enumerate(B): u = ((t - n0) / per - i * .5); on = 0 < u < 1.6; b.location = (x + .05 * SEN(u * 6), y, z + .75 * u); _some(b, not on); b.scale = (min(1, .3 + u),) * 3 if on else (.001,) * 3
def gelo(pai, loc=(0, 0, .15), e=1.0):
    g = vazio('gelo', loc, pai, esc=e); bolha('glb', [((0, 0, .05), (.115, .100, .062))], massa('#5BC6E8', digital=.3), .010, 5, g, mao=.010); prato('glt', (0, 0, .125), .040, .05, massa('#FFFFFF', digital=0), g, chanfro=.010); return g
def termometro(pai, loc, rot=(0, 0, 0), e=1.0):
    g = vazio('term', loc, pai, rot, e); rolinho('tmv', [(0, 0, 0), (0, -.20, .03)], .016, massa('#FFFFFF', digital=0, brilho=.9), g); rolinho('tmr', [(0, -.02, .012), (0, -.19, .040)], .007, massa('#E0242C', digital=0), g); bola('tmb', (0, -.21, .032), .026, massa('#E0242C', digital=0, brilho=.8), g, seg=16); return g


# ---------- 0 a 14,7 s: o aquário brilhando, o peixe mal ----------
def _lava(volta=0):
    """Primeira cena e última (a mesma, um instante antes): a cara gigante do Juninho atrás do vidro, esfregando; o Galã largado no fundo.
    volta = quantos segundos antes do começo do vídeo a cena está."""
    dia(None); J = juninho((.10, 1.05, -1.62), 0, (0, -.5), (8, 0, 0), {1: [(.36, -.10, 1.00), (.40, -.28, 1.12), (.30, -.36, 1.24)], -1: [(-.36, -.10, .96), (-.42, -.26, .92), (-.40, -.36, 1.00)]}, 'feliz', .02); J['raiz'].scale = (2.0,) * 3; A = aquario((0, 0, -.02), 1.76, .74, 2.05, .93, fundo=False, pedras=False, plantas=False); T = betta((-.06, -.10, .30), 10, e=1.36, cor_='doente', palp=.52, boca='triste', deitado=-64); fecha_cauda(T, .8); ES = esponja((.4, .43, 1.2), 1.5); B = [brilhinho((x, -.44, z), .1) for x, z in ((-.62, 1.66), (.60, 1.30), (-.56, .92), (.36, 1.78), (.66, .50))]; bb = [bolhinha((0, 0, 0), r) for r in (.040, .028)]; sb = [bola('sab', (0, .40, 0), r, massa('#FFFFFF', digital=0, brilho=.9), seg=14) for r in (.05, .035, .042, .03, .038, .046)]; C = Cam((0, (0, -5.0, 1.22), (0, 0, 1.03), 66, (0, -.2, .8)))
    def pose(t):
        u = t - volta; C(t); a = u * 9; x, z_ = .46 + .22 * SEN(a), 1.12 + .30 * SEN(a * .5 + .4); ES.location = (x, .44, z_); ES.rotation_euler = (0, R(18 * SEN(a + .6)), 0); J['bracos'][1].rotation_euler = (R(-(z_ - 1.12) * 34), 0, R(-(x - .46) * 60)); cab(J, 8 + 3 * SEN(a * .5), 5 * SEN(a), 0); rosto(J, .5 * SEN(a), -.35 + .4 * (z_ - 1.1), .02); [setattr(o, 'location', (x + .24 * SEN(i * 1.7 + a * .4), .40, z_ + .22 * CO(i * 1.7))) for i, o in enumerate(sb)]
        cintila(B, u + 4, 1.4, .15); fraco(T, u); cab(T, 4 * SEN(u * 3), 0, 0); rosto(T, -.2 if u < 1.05 else 0, .5 if u < 1.05 else 0, .52 if not 1.0 < u < 1.12 else 1); mao_b(T, 1, 0, -96 + 5 * SEN(u * 3), -30); mao_b(T, -1, 0, 20, 0); bolha_boca(bb, u, .20, -.34, .46, .15, 1.0)
    return pose


@cena('01', 0)
def c01(): return _lava()


@cena('02', 2.06)
def c02():
    W = fundo_do_mar(limpo=True); T = betta((0, -.35, .78), 0, e=2.3, cor_='doente', palp=(.62, .50), boca='triste', cabeca=(-4, 12, 0)); fecha_cauda(T, .8); gl = gelo(T['cabeca'], (.02, -.01, .165), 1.0); tm = termometro(T['cabeca'], (.03, -.13, -.055), (-6, 0, 24), 1.0); esconde(T['topete']); L_ = lencol((0, -.62, .0)); C = Cam((0, (0, -4.7, 1.20), (0, 0, .88), 60, (0, -.7, .9)))
    def pose(t): C(t); mar(W, t); fraco(T, t); k = cai(t, .25, .3); gl.location.z = .165 + .5 * (1 - k); _some(gl, k <= 0); sobr_b(T, (0, 0), (-16, 16)); cab(T, -4 + 2 * SEN(t * 5), 12, 0); rosto(T, .1, .3 if t < 1.0 else 0, pisca(t, (.8, 1.6), .56)); tm.rotation_euler = (R(-6), 0, R(24 + 4 * SEN(t * 16)))
    return pose


def lencol(loc, hexa='#F2668B'):
    g = vazio('len', loc); bolha('lnc', [((-.62, 0, .20), (.62, 0, .20), .26, .26), ((-.70, .05, .06), (.70, .05, .06), .20, .20), ((-.30, -.06, .30), (.10, -.05, .34), .16, .14)], massa(hexa, digital=.4, brilho=.1), .022, 8, g, mao=.02); rolinho('lnd', [(-.80, -.14, .40), (-.3, -.22, .47), (.3, -.22, .46), (.80, -.14, .40)], .055, massa('#FFF6E4', digital=.3), g); return g


@cena('03', 4.02)
def c03():
    dia((-.62, 2.34)); mesinha(.62, 2.3, .9, -.35, '#C3CDD8'); tr = torneira_g((-.52, .55, 1.02), .95); J = juninho((.20, .20, .02), -6, (0, 0), (0, 0, 0), {1: UP[1], -1: [(-.36, -.14, .98), (-.42, -.34, 1.06), (-.38, -.46, 1.14)]}, 'feliz', .08); ES = esponja((-.36, -.52, 1.20), 1.0, (0, 0, 10), J['raiz']); ag = rolinho('jato', [(-.52, .24, 1.08), (-.52, .22, .62)], .045, agua_m()); sb = bolhas(12, (-.45, -.30, .66), .06, (.45, .22, .16)); C = Cam((0, (0, -4.9, 1.50), (0, 0, 1.18), 60, (0, -.3, 1.2)))
    def pose(t): C(t); k = cai(t, .06, .30); J['raiz'].location.z = .02 - .9 * (1 - k); cab(J, -4, 7 * SEN(t * 8), 0); rosto(J, 0, 0, pisca(t, (1.1,), .08)); J['bracos'][1].rotation_euler = (0, R(8 * SEN(t * 13)), 0); ES.location.x = -.36 + .03 * SEN(t * 13); [(setattr(o, 'location', (x, y, z + .10 * ((t * .8 + f) % 1))), setattr(o, 'scale', (q * (.4 + .6 * SEN(M.pi * ((t * .8 + f) % 1))),) * 3)) for o, x, y, z, f, q in sb]
    return pose


@cena('04', 6.62)
def c04():
    """O varal da faxina: vidro brilhando, pedrinhas penduradas uma a uma, e a esponja."""
    quintal(False, roupa=False); rolinho('corda', [(-1.5, -.1, 1.92), (0, -.1, 1.80), (1.5, -.1, 1.92)], .014, massa('#FFF6E4', digital=0)); I = []
    def preg(x, z, hexa='#F4B92E'): g = vazio('preg', (x, -.12, z)); tijolo('pgc', (0, 0, .02), (.035, .04, .12), massa(hexa, digital=0), .008, pai=g, torto=0, cortes=0); return g
    g = preg(-.46, 1.84); lamina('vd', (0, 0, -.28), (.46, .012, .46), vidro('#BFEFFF', .22, .80), g); [rolinho('vdm', p, .016, massa('#2C6FB8', digital=0), g) for p in ([(-.23, 0, -.05), (.23, 0, -.05)], [(-.23, 0, -.51), (.23, 0, -.51)], [(-.23, 0, -.05), (-.23, 0, -.51)], [(.23, 0, -.05), (.23, 0, -.51)])]; lamina('vdb', (.06, -.02, -.26), (.05, .004, .34), vidro('#FFFFFF', .5, 1), g, (0, 26, 0)); I.append((g, .05))
    for k in range(6): q = preg(-.02 + .105 * k, 1.815 + .004 * k, '#E8506A'); bola('pdr', (0, 0, -.085), (.045, .036, .038), massa(('#F2668B', '#F4B92E', '#7A5BD0', '#FFF6E4', '#12A5A0', '#E8506A')[k], digital=0, brilho=.7), q, seg=16); [bola('pdg', (0, 0, -.15), (.008, .008, .014), agua_m(), q, seg=10)]; I.append((q, .70 + .10 * k))
    g = preg(.26, 1.40); esconde(g); q = preg(0, 0); q.parent = vazio('pe', (.30, -.16, 1.48)); ES = esponja((0, 0, -.22), 1.35, (0, 0, 0), q); I.append((q.parent, 1.72)); J = juninho((-.40, -.55, .02), 24, (.4, .6), (-10, 0, 0), {1: [(.34, -.12, 1.08), (.36, -.26, 1.24), (.30, -.32, 1.40)], -1: CINT[-1]}, 'feliz', .16); B = [brilhinho((x, -.3, z), .1) for x, z in ((-.30, 1.72), (.32, 1.66), (.50, 1.34))]; esconde(J['raiz']); C = Cam((0, (0, -4.4, 1.45), (0, 0, 1.42), 60, (0, -.1, 1.6)))
    rolinho('fioe', [(.30, -.12, 1.80), (.30, -.14, 1.50)], .008, massa('#FFF6E4', digital=0))
    F = [faxineira((.14 + .32 * i, -.40, .86), .95, 0, boca='triste', palp=.2, mira=(0, .9)) for i in range(2)]; [esconde(f['raiz']) for f in F]
    def pose(t):
        C(t); [(surge(o, t, a, .26), setattr(o, 'rotation_euler', (0, R(9 * SEN(t * 5 + i) * (t > a)), 0))) for i, (o, a) in enumerate(I)]; cintila(B, t, 1.5, .13)
    return pose


@cena('05', 9.68)
def c05():
    dia((0, 2.12)); mesinha(.62, 2.3, .9, -.1); A = aquario((0, -.15, .62), 1.30, .60, .82, pedras=False, plantas=False); T = betta((-.06, -.15, .82), 14, e=.92, cor_='doente', palp=.62, boca='triste', deitado=-60); fecha_cauda(T, .9); so_ = vazio('sol', (0, 1.42, 2.0)); bola('sold', (0, 0, 0), (.15, .03, .15), emissao('#FFD23C', 1.0), so_); [tijolo('solr', (SEN(a) * .22, 0, CO(a) * .22), (.03, .02, .09), emissao('#FFB52E', 1.0), .008, (0, math.degrees(a), 0), so_, torto=0, cortes=0) for a in [k * M.tau / 10 for k in range(10)]]; B = [brilhinho((x, -.52, z), .1) for x, z in ((-.5, 1.32), (.5, 1.10), (.38, .78))]; C = Cam((0, (0, -4.7, 1.55), (0, 0, 1.28), 60, (0, -.3, 1.0)))
    def pose(t): C(t); so_.location.z = 1.62 + .62 * vai(t, 0, .9, 0, 1); so_.rotation_euler = (0, t * 1.5, 0); cintila(B, t); fraco(T, t); rosto(T, 0, 0, pisca(t, (.7,), .62))
    return pose


@cena('06', 11.15)
def c06():
    W = fundo_do_mar(limpo=True); T = betta((-.05, -.35, .40), 12, e=1.95, cor_='doente', palp=.5, boca='triste', deitado=-66); fecha_cauda(T, .9); R_ = racao((0, 0, 0), .085); po = lascas(5, ('#C8642E',), .012); C = Cam((0, (0, -4.6, 1.15), (0, 0, .82), 58, (0, -.6, .6)))
    def pose(t):
        C(t); mar(W, t); fraco(T, t); q = min(1, t / .62); v = max(0, t - .62); R_.location = (.30 + .55 * v, -.62, max(.08, 2.2 - 1.32 * q * q + (1.5 * v - 3.6 * v * v) * (v > 0))) ; R_.rotation_euler = (t * 5, t * 4, 0); k = max(0, 1 - abs(t - .66) * 6); cab(T, 0, -10 * k, 0); rosto(T, .5 * (t > .7), .7 * (t < .6), .5 + .5 * k); mao_b(T, 1, 0, -70 * vai(t, 1.15, 1.4, 0, 1), -20)
    return pose


@cena('07', 13.10)
def c07():
    dia(None); L = apelido('BANHO|DE LOJA', 2.06, -.30, .285); mesinha(.50, 2.3, .8, 0); T = betta((0, -.15, 1.02), 0, e=1.72, cor_='doente', palp=(.60, .44), boca='reta'); esconde(T['topete']); [bolha('tch', [((0, .02, .17), (.150, .135, .062)), ((0, .03, .24), (.105, .105, .07)), ((.03, -.03, .29), (-.05, -.05, .27), .045, .040)], massa('#F2668B', digital=.5, brilho=.1), .011, 6, T['cabeca'], mao=.010)]; rl = [rolinho('bob', [(s * .16, -.02, .06), (s * .16, -.02, -.02)], .030, massa('#7A5BD0', digital=0), T['cabeca']) for s in (1, -1)]; J = juninho((-.66, .55, .02), 34, (.4, -.1), (4, 0, 0), {1: [(.34, -.16, .98), (.32, -.36, 1.08), (.24, -.46, 1.16)], -1: CINT[-1]}, 'feliz', .10); sc = vazio('sec', (.20, -.56, 1.20), J['raiz'], (0, 0, 24), 1.1); bolha('scc', [((0, .05, 0), .085), ((0, 0, 0), (0, -.20, 0), .060, .050)], massa('#12A5A0', digital=0, brilho=.7), .010, 4, sc, mao=0); rolinho('scp', [(0, .05, -.05), (0, .07, -.20)], .035, massa('#12A5A0', digital=0, brilho=.7), sc); ar = [rolinho('ar', [(0, 0, 0), (.09, 0, .02), (.18, 0, -.01), (.27, 0, .02)], .012, massa('#FFFFFF', digital=0), raios=[.4, 1, 1, .3]) for _ in range(3)]; B = [brilhinho((x, -.7, z), .1) for x, z in ((.55, 1.5), (-.38, .74), (.60, .82))]; C = Cam((0, (0, -4.9, 1.40), (0, 0, 1.20), 62, (0, -.3, 1.1)))
    def pose(t): C(t); cair(L, t, .42, .030); nada(T, t, 12, 5, 0); cab(T, 0, 6 * SEN(t * 18), 0); rosto(T, 0, 0, pisca(t, (.8,), (.60, .44)) if not .72 < t < .88 else 1); sobr_b(T, (0, .5), (-10, 10)); cintila(B, t, 1.6, .13); [setattr(o, 'location', (-.30 + .16 * ((t * 3 + i / 3) % 1), -.42, 1.24 + .09 * (i - 1))) for i, o in enumerate(ar)]; cab(J, 4, 5 * SEN(t * 9), 0)
    return pose


# ---------- 14,7 a 23,5 s: o veneno que ninguém vê ----------
@cena('08', 14.72)
def c08():
    dia(None); mesinha(.60, 2.3, .8, 0); A = aquario((0, -.10, .60), 1.40, .60, 1.02, pedras=False, plantas=False, fundo=False); T = betta((0, -.10, 1.10), 0, e=1.10, cor_='doente', palp=.5, boca='reta'); fecha_cauda(T, .6); J = juninho((0, .62, .02), 0, (0, -.2), (6, 0, 0), {s: [(s * .40, -.12, 1.00), (s * .50, -.20, 1.16), (s * .46, -.16, 1.30)] for s in (1, -1)}, 'feliz', .02); lp = lupa((-.30, -.62, 1.15), .30, (0, 0, 18)); B = [brilhinho((x, -.5, z), .1) for x, z in ((-.60, 1.56), (.60, 1.46), (.56, .80), (-.58, .86))]; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.16), 62, (0, -.4, 1.1)))
    def pose(t): C(t); lp.location.x = -.55 + 1.05 * vai(t, .1, 1.3, 0, 1); lp.location.z = 1.12 + .10 * SEN(t * 4); nada(T, t, 3, 4, .01); rosto(T, -.6 + 1.2 * vai(t, .1, 1.3, 0, 1), 0, .5); cintila(B, t, 1.8, .16); cab(J, 6, 6 * SEN(t * 6), 0)
    return pose


@cena('09', 16.25)
def c09():
    W = fundo_do_mar(); T = betta((.10, -.25, 1.02), 34, e=1.95, cor_='doente', palp=.46, boca='o'); fecha_cauda(T, .5); P_ = [pum((0, 0, 0), 1, forte=.7, semente=i + 1, cara=i % 2 == 0) for i in range(6)]; C = Cam((0, (0, -4.9, 1.22), (0, 0, 1.08), 60, (0, -.4, 1.0)))
    def pose(t):
        C(t); mar(W, t); nada(T, t, 4, 6); cab(T, 0, 0, -8); rosto(T, .4, .1, pisca(t, (.5, 1.5), .46))
        for i, g in enumerate(P_): u = t * 1.15 - .30 * i; on = u > 0; k = min(1, u * 1.6) if on else 0; a = (-1, 1)[i % 2]; g.location = (.12 + a * (.36 + .30 * min(1.4, u) + .04 * i), -.55 - .02 * i, .98 + .42 * min(2, max(0, u)) + .05 * SEN(t * 5 + i)); g.scale = (max(.001, 1.5 * k),) * 3; _some(g, not on); g.rotation_euler = (0, R(10 * SEN(t * 4 + i)), 0)
    return pose


@cena('10', 18.52)
def c10():
    """A guelra de perto: a portinha abre e solta o veneno."""
    W = fundo_do_mar(plantas=False, pedras=False, bolhas_=False); T = betta((.62, .25, .52), 58, e=4.2, cor_='doente', palp=.4, boca='reta', topete=False); fecha_cauda(T, .3); g = vazio('gue', (-.02, -.40, 1.12), None, (0, 0, 0), 1.0); P_ = [pum((0, 0, 0), 1, forte=.8, semente=i + 3) for i in range(4)]; se = seta_v((-.62, -.9, 1.62)); C = Cam((0, (0, -4.6, 1.20), (0, 0, 1.02), 62, (0, -.5, 1.0))); bt = [o for o in T['raiz'].children_recursive if o.name.startswith('btgu')]
    def pose(t): C(t); k = abs(SEN(t * 9)); [setattr(o, 'rotation_euler', (0, 0, R((1 if o.location.x > 0 else -1) * (8 + 34 * k)))) for o in bt]; [(setattr(q, 'location', (-.02 - .5 * u, -.62, 1.02 + .55 * u)), setattr(q, 'scale', (max(.001, 1.7 * min(1, u * 2)),) * 3)) for q, u in ((q, (t * 1.3 + i * .25) % 1) for i, q in enumerate(P_))]; se.location.x = -.62 + .05 * SEN(t * 14); rosto(T, -.6, 0, .4)
    return pose


def seta_v(loc, e=1.0, rot=0):
    g = vazio('seta', loc, None, (0, rot, 0), e); m = massa('#E0242C', digital=.2, brilho=.6); rolinho('stc', [(-.24, 0, .16), (-.10, 0, .10), (.05, 0, -.02)], .038, m, g); bolha('stp', [((.03, 0, -.02), (.14, 0, -.13), .095, .012)], m, .010, 3, g, mao=0); return g


@cena('11', 19.36)
def c11():
    dia((-.62, 2.34)); mesinha(.56, 2.3, .8, -.1); A = aquario((0, -.15, .56), 1.36, .60, .78, pedras=False, plantas=False); T = betta((.34, -.15, .84), -22, e=.80, cor_='doente', palp=.5, boca='reta'); fecha_cauda(T, .6); J = juninho((-.36, .48, .02), 10, (.2, -.8), (26, 0, 0), {s: [(s * .34, -.14, 1.00), (s * .40, -.32, 1.02), (s * .36, -.46, 1.06)] for s in (1, -1)}, 'reta', .16); v = vo((.46, .55, .02), -12, (-.2, -.7), (14, 0, 0), {1: [(.36, -.02, .90), (.34, -.14, 1.06), (.16, -.24, 1.14)], -1: CINT[-1]}, 'torta'); P_ = [pum((x, -.18, .95), 1.15, forte=.55, semente=i + 5) for i, x in enumerate((-.42, 0, -.14))]; itr = letras('?', (0, -.42, 1.02), .42, massa(AMA, digital=0), FONTE, (86, 0, 0), .03); C = Cam((0, (0, -4.9, 1.55), (0, 0, 1.18), 60, (0, 0, 1.1)))
    def pose(t):
        C(t); s = 1 if t < 1.15 else 0; cab(J, 26 * s + 3 * SEN(t * 22) * s - 4 * (1 - s), 0, 0); rosto(J, .2, -.8 * s, .16 if s else (.02, .30)); boca(J, 'reta'); cab(v, 14 - 10 * (1 - s), 0, 10 * SEN(t * 5) * (1 - s)); rosto(v, -.2, -.7, .36); [(_some(q, t < .55 or int(t * 8) % 2 == 0), setattr(q.location, 'z', .92 + .10 * SEN(t * 3 + i))) for i, q in enumerate(P_)]; surge(itr, t, 1.20, .24); itr.location = (0, -.42, 1.92 + .02 * SEN(t * 8)); nada(T, t, 4, 5, .008)
    return pose


@cena('12', 21.68)
def c12():
    W = fundo_do_mar(bolhas_=False); L = apelido('PUM|INVISÍVEL', 2.02, -.30, .285); T = betta((0, -.20, .86), 0, e=1.85, palp=.30, boca='o', cor_='doente'); g = pum((0, 0, 0), 2.6, forte=.9, cara=True); C = Cam((0, (0, -4.9, 1.30), (0, 0, 1.12), 62, (0, -.3, .9)))
    def pose(t): C(t); mar(W, t); cair(L, t, .48, .026); nada(T, t, 5, 6); k = vai(t, .05, .5, 0, 1); T['tronco'].rotation_euler = (0, R(-10 * SEN(M.pi * min(1, t / .4))), 0); rosto(T, (-.8 if t < 1.0 else .8), .2, pisca(t, (.95,), .30)); boca(T, 'o' if t > .4 else 'reta'); sobr_b(T, (1, 1), (-6, 6)); mao_b(T, 1, 0, -30 - 20 * SEN(t * 20), 0); g.location = (-.55 - .05 * SEN(t * 3), -.55, .62 + .28 * k); g.scale = (max(.001, 2.3 * cai(t, .10, .34)),) * 3; _some(g, t < .10)
    return pose


# ---------- 23,5 a 35,7 s: as faxineiras ----------
@cena('13', 23.50)
def c13():
    W = fundo_do_mar(pedras=True); g, Jn, Q = predio_esp((0, .10, .02), 3, 4, 1.06, acesas=()); P_ = [pum((0, 0, 0), 1, forte=.8, semente=i + 2, cara=True) for i in range(3)]; se = seta_v((-.80, -.8, 1.62), 1.1); C = Cam((0, (0, -5.0, 1.25), (0, 0, .92), 62, (0, -.2, .9)))
    def pose(t):
        C(t); mar(W, t); [(setattr(q, 'location', (1.3 - 1.0 * min(1, u * 1.1) - .1 * i, -.45, 1.3 + .3 * SEN(i * 2 + t * 2) - .9 * max(0, u - .3) * (u > .3))), setattr(q, 'scale', (max(.001, 1.5 * (1 - max(0, u - .7) / .3)),) * 3), _some(q, u >= .98)) for i, (q, u) in enumerate((q, min(1, max(0, t * .62 - i * .12))) for i, q in enumerate(P_))]; ks = [(1, 3), (0, 2), (2, 1), (1, 1), (0, 0), (2, 3), (0, 3), (1, 2), (2, 0), (2, 2), (0, 1), (1, 0)]; [janela_on(Jn, k, t > .85 + .09 * i) for i, k in enumerate(ks)]; surge(se, t, 1.05, .22, 1.1); se.location.x = -.80 + .04 * SEN(t * 12)
    return pose


@cena('14', 25.85)
def c14():
    W = fundo_do_mar(); cs = ('#E0243C', '#2D7FC1', '#F28A1C', '#7A5BD0'); g, Jn, Q = predio_esp((0, .10, -.30), 3, 4, 1.16, quem={(x, z): dict(lenco=cs[(x + z) % 4], boca='feliz') for x in range(3) for z in range(4)}, porta=True); C = Cam((0, (0, -4.6, 1.15), (0, 0, .98), 62, (0, -.2, .9)))
    def pose(t): C(t); mar(W, t); [(setattr(f['tronco'].location, 'z', .15 - .22 * (1 - cai(t, .06 + .055 * i, .26))), aceno_f(f, t + i * .3, 16, 26, (1, -1)[i % 2], 64)) for i, f in enumerate(Q.values())]
    return pose


@cena('15', 27.68)
def c15():
    W = fundo_do_mar(); L = apelido('FAXINEIRAS', 1.98, -.30, .255); F = [faxineira((x, y, .02), 2.35, v, lenco=c, **k) for x, y, v, c, k in ((-.60, .10, 12, '#2D7FC1', dict(balde_=True)), (.60, .10, -12, '#F28A1C', dict(vassoura_=True)), (0, -.45, 0, '#E0243C', dict(vassoura_=True)))]; C = Cam((0, (0, -4.9, 1.20), (0, 0, 1.06), 62, (0, -.5, .8)))
    def pose(t): C(t); mar(W, t); cair(L, t, .16, .026); [(setattr(f['raiz'].location, 'z', .02 + .16 * max(0, SEN(t * 9 + i))), f['tronco'].__setattr__('rotation_euler', (0, R(7 * SEN(t * 9 + i)), 0)), aceno_f(f, t, 18, 20, -1, 80) if i == 2 else None) for i, f in enumerate(F)]
    return pose


@cena('16', 28.88)
def c16():
    """O redemoinho do ralo, visto de cima e de lado: as faxineiras rodam e somem."""
    limpar(); PARES.clear(); prato('pia', (0, 0, -.05), 2.4, .1, massa('#D9E6EE', digital=.3, brilho=.6)); tijolo('parede', (0, 2.2, 1.9), (6.4, .2, 4.4), massa('#BFE3EC', digital=.3, escala=.5), .02, torto=.004, cortes=6); luz(False); rolinho('ralo', [(CO(a) * .30, SI(a) * .30 - .2, .03) for a in [k * M.tau / 28 for k in range(28)]], .045, inox(), fechado=True); prato('ralob', (0, -.2, .012), .28, .02, massa('#1A2430', digital=0)); [rolinho('esp', [((.32 + .030 * k) * CO(k * .33 + b), (.32 + .030 * k) * SI(k * .33 + b) - .2, .03 + .006 * k) for k in range(26)], .050, massa('#7CD0EA' if i % 2 else '#FFFFFF', digital=0, brilho=.9), raios=[.3 + .035 * k for k in range(26)]) for i, b in enumerate((0, 1.57, 3.14, 4.71))]
    gp = vazio('giro', (0, -.2, 0)); [setattr(o, 'parent', gp) or setattr(o, 'location', (0, .2, 0)) for o in bpy.data.objects if o.name.startswith('esp')]; F = [faxineira((0, 0, 0), 1.25, 0, lenco=c, boca='o', palp=0, mira=(0, .4)) for c in ('#E0243C', '#2D7FC1', '#F28A1C', '#7A5BD0', '#F2668B')]; vs = vassoura((0, 0, 0), (0, 0, 0), .5); C = Cam((0, (0, -3.6, 3.0), (0, -.1, .22), 58, (0, -.3, .3)))
    def pose(t):
        C(t); gp.rotation_euler = (0, 0, t * 5)
        for i, f in enumerate(F): u = min(1, max(0, t / 2.3 + .10 * (i - 1))); a = t * 5.2 + i * 1.256; q = 1.02 * (1 - u) ** .8; f['raiz'].location = (q * CO(a), q * SEN(a) - .2, .20 * (1 - u) - .55 * max(0, u - .80) / .2); f['raiz'].rotation_euler = (R(10), R(26 * SEN(a)), R(math.degrees(a) * .3)); f['raiz'].scale = (1.25 * (1 - .5 * u),) * 3; [aceno_f(f, t + i, 26, 40, s, 80) for s in (1, -1)]; esconde(f['raiz'], u >= .99)
        vs.location = (.75 * CO(t * 5 + 2), .75 * SEN(t * 5 + 2) - .2, .25); vs.rotation_euler = (R(70), 0, t * 6); esconde(vs, t > 1.7)
    return pose


@cena('17', 31.30)
def c17():
    dia(None, cor_='#CFEAF2'); tr = torneira_g((0, .55, 1.70), 1.5); G = [gota_cloro((x, -.10, 0), .95 if i else 1.45, txt=i == 0) for i, x in enumerate((0, -.52, .52))]; f = faxineira((0, -.75, .02), 1.75, 0, boca='triste', palp=0, mira=(0, .9)); gc = guarda_chuva(f['tronco'], (.0, .0, .22), .62) if False else None; C = Cam((0, (0, -4.9, 1.45), (0, 0, 1.22), 60, (0, -.4, 1.0)), (1.45, (0, -3.9, .75), (0, 0, .62), 62, (0, -.7, .5)))
    def pose(t):
        C(t); b = t > 1.45; k = cai(t, .10, .5)
        for i, q in enumerate(G):
            if not b: q.location.z = 1.95 - (.62 if i == 0 else .50) * cai(t, .10 + .22 * i, .4) - .30 * max(0, t - 1.1); surge(q, t, .10 + .22 * i, .3, 1.35 if i == 0 else .9)
            else: q.location = ((0, -.42, .42)[i], .10 if i == 0 else -.20, 1.12 + .05 * SEN(t * 9 + i)); q.scale = ((1.5 if i == 0 else 1.0),) * 3; q.rotation_euler = (R(16), R(6 * SEN(t * 8 + i)), 0)
        f['tronco'].location.x = .012 * SEN(t * 60); [f['bracos'][s].__setattr__('rotation_euler', (0, R(-s * (70 + 6 * SEN(t * 40))), R(s * 40))) for s in (1, -1)]; boca(f, 'o' if b else 'triste'); rosto(f, .6 * SEN(t * 9), .9, 0)
    return pose


@cena('18', 34.20)
def c18():
    dia(None); L = apelido('DESPEJO', 2.02, -.30, .33); g, Jn, Q = predio_esp((.22, .55, .02), 3, 3, .86, acesas=(), porta=True); [tijolo('tabx', (.22, .36, .20), (.42, .03, .06), massa('#A9623F', digital=.4), .008, (0, a, 0), torto=0, cortes=0) for a in (28, -28)]; F = [faxineira((x, -.62, .02), 1.55, v, lenco=c, boca='triste', palp=.30) for x, v, c in ((-.50, 14, '#E0243C'), (.02, 0, '#2D7FC1'))]
    def mala(x, y, hexa, e=1.0): g_ = vazio('mala', (x, y, .02), esc=e); tijolo('mlc', (0, 0, .13), (.34, .14, .25), massa(hexa, digital=.4), .03, pai=g_); rolinho('mla', [(-.06, 0, .26), (-.05, 0, .31), (.05, 0, .31), (.06, 0, .26)], .012, massa('#4A2A1A', digital=0), g_); [tijolo('mlt', (s * .10, -.072, .13), (.03, .01, .25), massa('#4A2A1A', digital=0), .003, pai=g_, torto=0, cortes=0) for s in (1, -1)]; return g_
    M_ = [mala(-.24, -.85, '#F28A1C'), mala(.52, -.72, '#7A5BD0', 1.3), mala(.50, -.74, '#E8506A', .9)]; M_[2].location.z = .35; ge = vazio('sofa', (-.72, -.05, .02)); tijolo('sfa', (0, 0, .14), (.50, .26, .16), massa('#12A5A0'), .05, pai=ge); tijolo('sfb', (0, .10, .28), (.50, .10, .26), massa('#12A5A0'), .05, pai=ge); C = Cam((0, (0, -5.0, 1.30), (0, 0, 1.08), 62, (0, -.6, .8)))
    def pose(t): C(t); cair(L, t, .42, .032); [(f['tronco'].__setattr__('rotation_euler', (0, R(5 * SEN(t * 4 + i)), 0)), rosto(f, .3, -.2 if t < .7 else 0, pisca(t, (.7 + .2 * i,), .30))) for i, f in enumerate(F)]; [surge(m, t, .02 + .08 * i, .22, (1, 1.3, .9)[i]) for i, m in enumerate(M_)]; aceno_f(F[0], t, 14, 16, -1, 60)
    return pose
